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


# --- rendering ---------------------------------------------------------
# Every block below is a list of single lines, never a block of text with
# embedded newlines: --max-lines counts list elements, so one multi-line
# string would count as one line and the cap would not bind.

UNCHECKED = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[ \]")
COMPLETED = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[[xX]\]")

PROTOCOL = [
    "## Protocol",
    "This brief is offline context. It does not establish that a task is free:",
    "run `python3 tools/goal_tasks.py next` for live claims and open PRs.",
    "Work the first unchecked item in docs/ACTIVE.md; if there is none, pick the",
    "most recent open thread in docs/session-logs/ (shown above where the",
    "budget allowed) that is not owned by another live session.",
    "State the choice in one line. First step, before any other work: add or mark",
    "the task's line in docs/ACTIVE.md, commit it alone, push, and open a draft PR",
    "named after the task, with `<!-- goal-task:<id> -->` in its body.",
    "Then claim it: `python3 tools/goal_tasks.py claim <id> --pr <n>`. Only",
    "`claimed` or `resume` permits starting the work; if the claim is lost, pick",
    "another task. Do not retitle a claimed line: the id is a hash of the title.",
    "Mark the PR ready when done, then `python3 tools/goal_tasks.py release <id>`.",
    "(AGENTS.md, \"First step of every task\".)",
]


def fit(head: list[str], body: list[str], limit: int | None, note) -> list[str]:
    """Head first, then as much of body as fits; `note` labels what was cut.

    The head (a section title and its summary) survives whole or not at all,
    and the body is cut from the tail, because both files this brief renders
    put the most relevant lines first. `note(dropped)` returns the one line
    that replaces everything dropped, so the result never exceeds `limit`.
    """
    if limit is None:
        return head + body
    if limit <= 0:
        return []
    if len(head) >= limit:
        return head[:limit]
    room = limit - len(head)
    if len(body) <= room:
        return head + body
    kept = body[:room - 1]
    return head + kept + [note(body[len(kept):])]


def active_section(root: Path) -> tuple[list[str], list[str], int, int]:
    """(head, body, unchecked, completed) for the docs/ACTIVE.md block."""
    active = root / "docs" / "ACTIVE.md"
    if not active.is_file():
        return ["No docs/ACTIVE.md: no pinned goal; falling back to open threads.",
                ""], [], 0, 0
    text = active.read_text(encoding="utf-8", errors="replace")
    # Skip the file's preamble; the brief needs only the goal and items.
    i = text.find("## Current goal")
    body = (text[i:] if i >= 0 else text).strip().splitlines()
    pending = sum(1 for line in body if UNCHECKED.match(line))
    done = sum(1 for line in body if COMPLETED.match(line))
    head = ["## Pinned goal and active items (docs/ACTIVE.md)", ""]
    if pending or done:
        head += [f"({pending} unchecked, {done} ticked; newest first, so the first"
                 " unchecked item below is the next one.)", ""]
    return head, body + [""], pending, done


def threads_section(root: Path, entries: int) -> tuple[list[str], list[str], int]:
    """(head, body, entries found) for the open-threads block."""
    by_date = dated_logs(root / "docs" / "session-logs")
    found: list[tuple[str, list[str]]] = []
    for date in sorted(by_date)[-2:]:  # oldest first, so the list tail is newest
        for f in by_date[date]:
            found += open_threads(f)
    if not found:
        return ["No open threads found in docs/session-logs/.", ""], [], 0
    recent = found[-entries:] if len(found) > entries else found
    dates = ", ".join(sorted(by_date, reverse=True)[:2])
    head = [f"## Open threads from the newest session logs ({dates})", ""]
    body: list[str] = []
    for title, lines in reversed(recent):
        body += [f"### {title}", *lines, ""]
    return head, body, len(found)


def plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


def active_note(dropped: list[str]) -> str:
    pending = sum(1 for line in dropped if UNCHECKED.match(line))
    return (f"... DROPPED: {plural(len(dropped), 'further line', 'further lines')}"
            f" of docs/ACTIVE.md, holding {plural(pending, 'unchecked item', 'unchecked items')},"
            " not shown. Read docs/ACTIVE.md for the whole queue, or rerun with"
            " --max-lines 0 --max-chars 0.")


def thread_note(dropped: list[str]) -> str:
    entries = sum(1 for line in dropped if line.startswith("### "))
    return (f"... DROPPED: {plural(len(dropped), 'further line', 'further lines')}"
            f" of open threads ({plural(entries, 'entry', 'entries')}) not shown;"
            " rerun with --max-lines 0 --max-chars 0.")


def thread_status(found: int, shown: int) -> str:
    if not found:
        return "Open threads: none in docs/session-logs/."
    if shown >= found:
        return f"Open threads: all {plural(found, 'recent entry', 'recent entries')} shown above."
    return (f"Open threads: {shown} of {plural(found, 'recent entry', 'recent entries')}"
            " shown above; read docs/session-logs/, or rerun with"
            " --max-lines 0 --max-chars 0.")


def size(lines: list[str]) -> int:
    return sum(map(len, lines)) + max(len(lines) - 1, 0)


def render(header, a_head, a_body, pending, t_head, t_body, found, room):
    """Assemble the brief with `room` lines for the two variable sections.

    The protocol, and the line saying what was left out, are what a session
    needs in order to act on a truncated brief, so they are budgeted first
    and printed whole. The queue is next: by AGENTS.md a session takes the
    first unchecked item in docs/ACTIVE.md, and only falls back to the open
    threads when there is none, so the threads get what the queue leaves.
    """
    if room is None or pending:
        active = fit(a_head, a_body, room, active_note)
        threads = fit(t_head, t_body, None if room is None else room - len(active),
                      thread_note)
    else:
        threads = fit(t_head, t_body, room, thread_note)
        active = fit(a_head, a_body, room - len(threads), active_note)
    shown = sum(1 for line in threads if line.startswith("### "))
    return header + active + threads + [thread_status(found, shown), ""] + PROTOCOL


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--entries", type=int, default=6,
                    help="most recent entries with open threads to show (default 6)")
    ap.add_argument("--max-lines", type=int, default=120,
                    help="cap on printed lines, to keep session context small "
                         "(default 120; 0 or less removes this cap)")
    ap.add_argument("--max-chars", type=int, default=24000,
                    help="cap on printed characters (default 24000; 0 or less "
                         "removes it). A queue line here averages several "
                         "hundred characters, so the line cap alone does not "
                         "bound how much context the brief costs.")
    ap.add_argument("--hook-json", action="store_true",
                    help="emit SessionStart hookSpecificOutput JSON (Codex hooks)")
    args = ap.parse_args()

    root = repo_root()
    header = ["# Goal brief (tools/goal_brief.py)", ""]
    a_head, a_body, pending, _done = active_section(root)
    t_head, t_body, found = threads_section(root, args.entries)

    cap = args.max_lines
    parts = (header, a_head, a_body, pending, t_head, t_body, found)
    full = len(a_head) + len(a_body) + len(t_head) + len(t_body)
    room = max(cap - len(header) - len(PROTOCOL) - 2, 0) if cap > 0 else full
    lines = render(*parts, room)
    # The two caps shrink the same tails and leave the same notices, so a brief
    # cut by either still says what was dropped and where the rest is. Lines
    # here run to hundreds of characters, so the size cap is what actually
    # bounds the context this brief costs a session.
    if args.max_chars > 0 and size(lines) > args.max_chars:
        low, high = 0, room          # size is non-decreasing in room
        while low < high:
            middle = (low + high + 1) // 2
            if size(render(*parts, middle)) <= args.max_chars:
                low = middle
            else:
                high = middle - 1
        lines = render(*parts, low)
    if cap <= 0 and args.max_chars <= 0:
        lines = render(*parts, None)
    if cap > 0 and len(lines) > cap:  # a cap too small even for the protocol
        lines = lines[:cap - 1] + [f"... (truncated at {cap} lines; rerun with --max-lines)"]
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
