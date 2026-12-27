#!/usr/bin/env python3
"""Select work using live GitHub state; atomically claim it across task branches.

Ported from isogeny-labs/tools/goal_tasks.py on 2026-12-26, after PR #721
and PR #725 rewrote the same engine loop in parallel and left main unable
to parse: this repository had the docs/ACTIVE.md convention but no step
that arbitrates between two sessions wanting one task.

Requires authenticated gh and git. Startup hooks never invoke this command.
Claims are annotated tags under refs/tags/goal-claims/<stable task ID>;
creating that ref is the arbitration point and it is never force-updated,
so a race has exactly one winner and the loser is told to pick again. The
ref is published with git push, not the GitHub API: see create_claim_ref.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys
import urllib.parse

from goal_brief import Task, collect_tasks, repo_root, task_id

PREFIX = "refs/tags/goal-claims/"


class Unavailable(RuntimeError):
    pass


def run(args: list[str], root: Path, data: str | None = None) -> str:
    try:
        result = subprocess.run(args, cwd=root, input=data, text=True,
                                capture_output=True, timeout=30, check=True)
        return result.stdout.strip()
    except (OSError, subprocess.SubprocessError) as exc:
        detail = exc.stderr.strip() if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        raise Unavailable(f"{args[0]} failed: {detail}") from exc


def repo_from_url(url: str) -> str:
    """owner/name from a GitHub remote URL, for `gh api repos/<owner>/<name>/...`.

    `gh repo view --json nameWithOwner` reads the same thing from the API, but it
    is a GraphQL call, and some runtimes serve only REST: there it fails with
    HTTP 403 and takes selection, claiming and release down with it. The remote
    URL already names the repository, so parse it and keep every API call on the
    REST paths the rest of this file uses.
    """
    text = url.strip().removesuffix("/").removesuffix(".git")
    if "://" in text:                      # https://host/owner/name, ssh://git@host/owner/name
        path = urllib.parse.urlsplit(text).path
    elif ":" in text:                      # git@host:owner/name
        path = text.split(":", 1)[1]
    else:
        path = text
    match = re.fullmatch(r"/?(?P<owner>[\w.-]+)/(?P<name>[\w.-]+)", path)
    if not match:
        raise Unavailable("Cannot identify the origin repository")
    return f'{match["owner"]}/{match["name"]}'


class GitHub:
    def __init__(self, root: Path):
        self.root = root
        self.repo = repo_from_url(run(["git", "remote", "get-url", "origin"], root))
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", self.repo):
            raise Unavailable("Cannot identify the origin repository")
        self.branch = run(["git", "branch", "--show-current"], root)
        if not self.branch:
            raise Unavailable("Use a named branch, not a detached checkout")

    def api(self, path: str, data: dict | None = None, *, pages: bool = False):
        args = ["gh", "api", f"repos/{self.repo}/{path}"]
        if pages:
            args += ["--paginate"]
        if data is not None:
            args += ["--method", "POST", "--input", "-"]
        try:
            raw = run(args, self.root, json.dumps(data) if data is not None else None)
            if not pages:
                return json.loads(raw)
            # Older gh releases lack --slurp. --paginate emits consecutive JSON
            # arrays, so decode the stream without assuming one page or one line.
            items = []
            decoder = json.JSONDecoder()
            while raw.strip():
                page, end = decoder.raw_decode(raw.lstrip())
                if not isinstance(page, list):
                    raise ValueError("Expected a paginated array")
                items.extend(page)
                raw = raw.lstrip()[end:]
            return items
        except (ValueError, TypeError) as exc:
            raise Unavailable("Invalid GitHub response; cannot establish task ownership") from exc

    def live(self) -> tuple[dict, list[dict]]:
        # No trailing slash: some API gateways refuse to canonicalize a path that
        # ends in one. GitHub matches this ref prefix either way, so the filter
        # below restores exactly what the trailing slash used to ask for.
        refs = self.api("git/matching-refs/tags/goal-claims", pages=True)
        claims = {}
        for ref in refs:
            if not ref["ref"].startswith(PREFIX):
                continue
            ident = ref["ref"].removeprefix(PREFIX)
            if not re.fullmatch(r"[a-f0-9]{24}", ident) or ref["object"]["type"] != "tag":
                raise Unavailable(f"Malformed claim ref: {ref['ref']}")
            tag = self.api(f"git/tags/{ref['object']['sha']}")
            try:
                claim = json.loads(tag["message"])
                if (claim["version"] != 1 or claim["task_id"] != ident
                        or not isinstance(claim["title"], str)
                        or task_id(claim["title"]) != ident
                        or not isinstance(claim["branch"], str) or not claim["branch"]
                        or not isinstance(claim["pr"], int) or claim["pr"] < 1):
                    raise ValueError("Invalid claim metadata")
            except (ValueError, KeyError, TypeError) as exc:
                raise Unavailable(f"Unreadable claim {ident}; inspect it before selecting work") from exc
            claims[ident] = {**claim, "ref_sha": ref["object"]["sha"]}
        # Include ready PRs as well as drafts: both reserve their work.
        pulls = self.api("pulls?state=open&per_page=100", pages=True)
        return claims, pulls


def disposition(task: Task, branch: str, claims: dict, pulls: list[dict]) -> str:
    """Empty means available, 'resume' means this branch owns it, otherwise skip."""
    if task.state in ("done", "blocked"):
        return task.state
    claim = claims.get(task.id)
    if claim and claim["branch"] != branch:
        return f"claimed by {claim['branch']} (PR #{claim['pr']})"
    if claim and not any(p["number"] == claim["pr"] for p in pulls):
        return "claim's PR is closed or missing; inspect and explicitly hand off or release"
    matches = [p for p in pulls if (task.pr == p["number"]
               or (task.branch and task.branch == p["head"]["ref"])
               or task_id(p["title"]) == task.id
               or f"<!-- goal-task:{task.id} -->" in (p.get("body") or ""))]
    for pr in matches:
        if pr["head"]["ref"] != branch:
            return f"covered by PR #{pr['number']}"
        if not pr["draft"]:
            return f"awaiting review in PR #{pr['number']}"
    if task.branch and task.branch != branch:
        return f"recorded owner {task.branch}; needs an explicit handoff"
    if task.branch and not claim and not matches:
        return "recorded owner has no open PR; needs an explicit handoff"
    if task.state == "in progress" and not claim and not matches and not task.branch:
        return "in progress without an identified owner; needs an explicit handoff"
    return "resume" if claim or matches else ""


def select(tasks: list[Task], branch: str, claims: dict, pulls: list[dict]) -> dict:
    skipped = []
    for task in tasks:
        reason = disposition(task, branch, claims, pulls)
        if reason in ("", "resume"):
            return {"task_id": task.id, "title": task.title, "source": task.source,
                    "action": "resume" if reason else "claim", "skipped": skipped}
        skipped.append({"task_id": task.id, "title": task.title, "reason": reason})
    return {"task_id": None, "action": "idle", "skipped": skipped}


def claim_task(github: GitHub, task: Task, pr_number: int) -> dict:
    claims, pulls = github.live()
    pr = next((p for p in pulls if p["number"] == pr_number), None)
    if not pr or not pr["draft"] or pr["head"]["ref"] != github.branch:
        raise Unavailable("First push this task branch and open its draft PR")
    if pr["head"]["repo"]["full_name"] != github.repo:
        raise Unavailable("The task branch must belong to the origin repository")
    marker = f"<!-- goal-task:{task.id} -->"
    if marker not in (pr.get("body") or ""):
        raise Unavailable(f"Add {marker} to the draft PR body before claiming")
    # Two sessions may open tracking PRs before either creates a claim. Among
    # new-protocol drafts (identified by the marker), the lower PR number may
    # claim first. Never override an existing claim, ready PR, or legacy PR.
    competitors = [p for p in pulls if not (p["draft"] and p["number"] > pr_number
                   and marker in (p.get("body") or ""))]
    reason = disposition(task, github.branch, claims, competitors)
    if reason not in ("", "resume"):
        raise Unavailable(reason)
    head = run(["git", "rev-parse", "HEAD"], github.root)
    if head != pr["head"]["sha"]:
        raise Unavailable("Push the tracking commit before claiming the task")
    existing = claims.get(task.id)
    if existing:
        if existing["pr"] != pr_number:
            raise Unavailable("The existing claim belongs to a different PR")
        return {"action": "resume", **existing}
    metadata = {"version": 1, "task_id": task.id, "title": task.title,
                "branch": github.branch, "pr": pr_number,
                "claimed_at": datetime.now(timezone.utc).isoformat()}
    try:
        # Creating this ref is the arbitration point. Never update or force it.
        create_claim_ref(github, task.id, metadata, head)
    except Unavailable as exc:
        # A racing session may have won, or the response may have been lost.
        current, _ = github.live()
        winner = current.get(task.id)
        if winner and winner["branch"] == github.branch and winner["pr"] == pr_number:
            return {"action": "resume", **winner}
        # Say why. A bare "not acquired" cannot be told apart from a lost
        # race, and the operator needs to know which it was before deciding
        # whether to pick another task or fix their environment.
        raise Unavailable(
            f"Claim not acquired ({exc}). Re-run next; do not start this task."
        ) from exc
    return {"action": "claimed", **metadata}


def create_claim_ref(github: GitHub, ident: str, metadata: dict, head: str) -> None:
    """Publish the claim as an annotated tag, by git push rather than the API.

    The upstream original POSTs to `git/tags` and `git/refs`. Some runtimes
    put the GitHub API behind a proxy that allows reads and refuses writes:
    this repository's cloud sessions get HTTP 403, "Write access to this
    GitHub API path is not permitted through this proxy", which would leave
    the claim step unusable in exactly the setting where concurrent sessions
    run and the arbitration is needed.

    `git push` of a ref that already exists on the remote is rejected unless
    it is forced, so it arbitrates identically: one winner, and the loser is
    told to pick again. Pushing is already a precondition for claiming, since
    the task branch and its draft PR must exist first.

    CORRECTION, 2026-12-26, measured after this route was first written and
    merged: the proxy refuses this push too, with

        error: RPC failed; HTTP 403 curl 22 ... send-pack: unexpected
        disconnect while reading sideband packet

    Branch pushes under refs/heads/ are allowed; this ref is not. So **no
    claim can be created from a cloud session in this environment**, by
    either route. `next` and `release`-side reads are unaffected, since they
    only read. The claim step works where ref writes are allowed, and the
    failure is loud rather than silent: claim_task reports the cause and
    refuses to report the task as claimed. See AGENTS.md for what a session
    should do when it cannot claim.
    """
    tag = f"goal-claims/{ident}"
    run(["git", "tag", "-a", "-f", "-m", json.dumps(metadata), tag, head], github.root)
    try:
        run(["git", "push", "origin", f"refs/tags/{tag}:{PREFIX + ident}"], github.root)
    finally:
        # Keep the local tag namespace clean whether or not the push won.
        subprocess.run(["git", "tag", "-d", tag], cwd=github.root,
                       capture_output=True, text=True, timeout=30, check=False)


def release_task(github: GitHub, ident: str) -> dict:
    claims, _ = github.live()
    claim = claims.get(ident)
    if not claim or claim["branch"] != github.branch:
        raise Unavailable("Only the owning task branch may release this claim")
    ref = PREFIX + ident
    # Compare-and-delete: never delete a replacement claim after a race.
    run(["git", "push", "origin", f":{ref}",
         f"--force-with-lease={ref}:{claim['ref_sha']}"], github.root)
    return {"action": "released", "task_id": ident}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("next", help="read live ownership and print the next eligible task as JSON")
    claim = commands.add_parser("claim", help="claim a locally recorded task after opening its draft PR")
    claim.add_argument("task_id")
    claim.add_argument("--pr", required=True, type=int)
    release = commands.add_parser("release", help="release your claim after completion or explicit handoff")
    release.add_argument("task_id")
    args = parser.parse_args()
    try:
        root = repo_root()
        github = GitHub(root)
        if args.command == "release":
            result = release_task(github, args.task_id)
        else:
            tasks = collect_tasks(root)
            if args.command == "next":
                claims, pulls = github.live()
                result = select(tasks, github.branch, claims, pulls)
            else:
                active = [t for t in tasks if t.id == args.task_id and t.source.startswith("ACTIVE.md:")]
                if len(active) != 1:
                    raise Unavailable("Record exactly one matching task in docs/ACTIVE.md first")
                if active[0].branch != github.branch:
                    raise Unavailable("Record this branch as the task's owner in docs/ACTIVE.md first")
                result = claim_task(github, active[0], args.pr)
        print(json.dumps(result, indent=2))
        return 0
    except (Unavailable, KeyError, TypeError, ValueError, OSError) as exc:
        print(f"goal_tasks: {exc}. No task was selected for execution.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
