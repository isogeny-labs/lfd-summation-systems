#!/usr/bin/env python3
"""Print what the next session should work on.

Sources, in priority order:
  1. docs/ACTIVE.md  - the owner's pinned goal and active items (optional).
  2. The "Open threads" sections of the newest dated session logs in
     docs/session-logs/ (YYYY-MM-DD.md and YYYY-MM-DD-<slug>.md).

Used by the SessionStart hook (so every Claude session starts with it in
context), the /goal command, and the Codex SessionStart hook (--hook-json). Read-only and never fatal: a missing file prints a
note and exits 0.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
import os
import re
import sys
from pathlib import Path

DATED = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:-[\w.-]+)?\.md$")
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
OPEN = re.compile(r"open threads", re.I)
STANDARD = re.compile(r"^(what was done|decisions made|open threads|errors)", re.I)

# --- task model, for tools/goal_tasks.py -------------------------------
# The render path above is what the SessionStart hook prints. Everything
# below is parsing only: it is imported by goal_tasks.py to identify tasks
# and is not used when rendering the brief.
ITEM = re.compile(r"^\s*(?:[-*+] |\d+[.)] )(?:(\[[ xX-]\])\s+)?(.+)$")
COMMENTS = re.compile(r"<!--.*?-->", re.S)
METADATA = re.compile(r"\s+\((?=[^()]*\b(?:started \d{4}-|branch |PR #|status:))[^()]*\)\s*$")
STATUS = re.compile(r"^\[(blocked|in progress|done)\]\s*", re.I)


def task_id(title: str) -> str:
    """A stable id for a task, from its normalised title."""
    normalized = " ".join(title.casefold().split())
    return hashlib.sha256(normalized.encode()).hexdigest()[:24]


@dataclass(frozen=True)
class Task:
    title: str
    state: str
    source: str
    branch: str = ""
    pr: int | None = None

    @property
    def id(self) -> str:
        return task_id(self.title)


def parse_task(line: str, source: str, blocked: bool = False) -> Task | None:
    match = ITEM.match(line)
    if not match:
        return None
    check, text = match.groups()
    state = "done" if check and check.lower() == "[x]" else "pending"
    if check == "[-]":
        state = "in progress"
    status = STATUS.match(text)
    if status:
        if state != "done":
            state = status.group(1).lower()
        text = text[status.end():]
    if blocked and state != "done":
        state = "blocked"
    meta = METADATA.search(text)
    metadata = meta.group() if meta else ""
    title = text[:meta.start()].strip() if meta else text.strip()
    # This repository writes "branch <name>; PR #n" as often as it writes
    # "branch <name>, PR #n", so ';' has to end the branch token too. The
    # isogeny-labs original stops only at ',', ')' and whitespace, which
    # would attach a trailing ';' to 116 of this queue's 332 branches and
    # make every one of them look like a different owner.
    branch = re.search(r"\bbranch ([^,);\s]+)", metadata)
    pr = re.search(r"\bPR #(\d+)", metadata)
    if not title or re.fullmatch(r"none\.?|n/a|-|no open threads\.?", title, re.I):
        return None
    return Task(title, state, source, branch.group(1) if branch else "",
                int(pr.group(1)) if pr else None)


def read_tasks(path: Path, *, active: bool = False) -> list[Task]:
    """Parse task bullets only in Active items/Blocked or Open threads sections."""
    tasks: list[Task] = []
    section = ""
    capture_level = 0
    fenced = False
    item_indent = None
    text = COMMENTS.sub(lambda m: "\n" * m.group().count("\n"),
                        path.read_text(encoding="utf-8", errors="replace"))
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        heading = HEADING.match(line)
        if heading:
            level, name = len(heading.group(1)), heading.group(2).casefold()
            if capture_level and level <= capture_level:
                section, capture_level = "", 0
                item_indent = None
            target = ("active items", "blocked / questions") if active else ("open threads",)
            if any(name.startswith(t) for t in target):
                section, capture_level = name, level
            continue
        if section:
            if ITEM.match(line):
                indent = len(line) - len(line.lstrip())
                if item_indent is None:
                    item_indent = indent
                if indent > item_indent:
                    continue
            task = parse_task(line, f"{path.name}:{number}", section.startswith("blocked"))
            if task:
                tasks.append(task)
    return tasks


def collect_tasks(root: Path) -> list[Task]:
    """Queue order first; newest log occurrence wins, including closed tombstones."""
    active = root / "docs/ACTIVE.md"
    queue = read_tasks(active, active=True) if active.is_file() else []
    # Preserve queue priority but let a later blocked/completed record override it.
    queue = list({task.id: task for task in queue}.values())
    latest: dict[str, Task] = {}
    log_dir = root / "docs/session-logs"
    paths = sorted((p for p in log_dir.glob("*.md") if DATED.match(p.name)),
                   key=lambda p: (p.name[:10], p.name == p.name[:10] + ".md", p.name))
    for path in paths:
        for task in read_tasks(path):
            latest.pop(task.id, None)
            latest[task.id] = task
    # Queue state is authoritative even when completed, blocked, or owned.
    queue_ids = {task.id for task in queue}
    return queue + [task for task in reversed(list(latest.values())) if task.id not in queue_ids]


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent.parent


def dated_logs(log_dir: Path) -> dict[str, list[Path]]:
    by_date: dict[str, list[Path]] = {}
    if not log_dir.is_dir():
        return by_date
    for p in log_dir.iterdir():
        m = DATED.match(p.name)
        if m and p.is_file():
            by_date.setdefault(m.group(1), []).append(p)
    for files in by_date.values():
        # Topic logs first, the shared daily file last, so its newest entries end the list.
        files.sort(key=lambda p: (p.name == f"{p.name[:10]}.md", p.name))
    return by_date


def open_threads(path: Path) -> list[tuple[str, list[str]]]:
    """Return (entry title, open-thread lines) for each entry in a log file."""
    out: list[tuple[str, list[str]]] = []
    entry = path.name
    capture_level = 0
    buf: list[str] = []

    def flush() -> None:
        nonlocal buf
        body = [l for l in buf if l.strip()]
        if body and not all(re.fullmatch(r"[-*]?\s*(none\.?|n/a|-)", l.strip(), re.I) for l in body):
            out.append((entry, body))
        buf = []

    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        h = HEADING.match(line)
        if h:
            level = len(h.group(1))
            if capture_level and level <= capture_level:
                flush()
                capture_level = 0
            if OPEN.search(h.group(2)):
                capture_level = level
                continue
            if level <= 3 and not STANDARD.match(h.group(2)):
                entry = f"{path.name} :: {h.group(2)}"
            continue
        if capture_level:
            buf.append(line.rstrip())
    if capture_level:
        flush()
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--entries", type=int, default=6,
                    help="most recent entries with open threads to show (default 6)")
    ap.add_argument("--max-lines", type=int, default=120,
                    help="cap on printed lines, to keep session context small (default 120)")
    ap.add_argument("--hook-json", action="store_true",
                    help="emit SessionStart hookSpecificOutput JSON (Codex hooks)")
    args = ap.parse_args()

    root = repo_root()
    lines: list[str] = ["# Goal brief (tools/goal_brief.py)", ""]

    active = root / "docs" / "ACTIVE.md"
    if active.is_file():
        text = active.read_text(encoding="utf-8", errors="replace")
        # Skip the file's preamble; the brief needs only the goal and items.
        i = text.find("## Current goal")
        text = (text[i:] if i >= 0 else text).strip()
        lines += ["## Pinned goal and active items (docs/ACTIVE.md)", "", text, ""]
    else:
        lines += ["No docs/ACTIVE.md: no pinned goal; falling back to open threads.", ""]

    by_date = dated_logs(root / "docs" / "session-logs")
    found: list[tuple[str, list[str]]] = []
    for date in sorted(by_date)[-2:]:  # oldest first, so the list tail is newest
        for f in by_date[date]:
            found += open_threads(f)
    recent = found[-args.entries:] if len(found) > args.entries else found
    if recent:
        dates = ", ".join(sorted(by_date, reverse=True)[:2])
        lines += [f"## Open threads from the newest session logs ({dates})", ""]
        for title, body in reversed(recent):
            lines += [f"### {title}", *body, ""]
    else:
        lines += ["No open threads found in docs/session-logs/.", ""]

    lines += [
        "## Protocol",
        "This brief is offline context. It does not establish that a task is free:",
        "run `python3 tools/goal_tasks.py next` for live claims and open PRs.",
        "Work the first unchecked item in docs/ACTIVE.md; if there is none, pick the",
        "open thread above that is most recent and not owned by another live session.",
        "State the choice in one line. First step, before any other work: add or mark",
        "the task's line in docs/ACTIVE.md, commit it alone, push, and open a draft PR",
        "named after the task, with `<!-- goal-task:<id> -->` in its body.",
        "Then claim it: `python3 tools/goal_tasks.py claim <id> --pr <n>`. Only",
        "`claimed` or `resume` permits starting the work; if the claim is lost, pick",
        "another task. Do not retitle a claimed line: the id is a hash of the title.",
        "Mark the PR ready when done, then `python3 tools/goal_tasks.py release <id>`.",
        "(AGENTS.md, \"First step of every task\".)",
    ]
    if len(lines) > args.max_lines:
        lines = lines[: args.max_lines - 1] + [f"... (truncated at {args.max_lines} lines; rerun with --max-lines)"]
    text = "\n".join(lines)
    if args.hook_json:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "SessionStart", "additionalContext": text}}))
    else:
        print(text)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # never block a session start
        print(f"goal_brief: {exc}", file=sys.stderr)
        sys.exit(0)
