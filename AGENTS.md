# Agent instructions

## Goal: what to work on next

Sessions should never need a prompt to find their work. `docs/ACTIVE.md`
holds the owner's pinned goal and ordered active items; the newest session
logs in `docs/session-logs/` (where they exist) hold the open threads.
`python3 tools/goal_brief.py` prints both, pinned items first, capped at 120
lines.

- **Claude** gets the brief from the SessionStart hook in
  `.claude/settings.json`. `/goal` (`.claude/commands/goal.md`) re-reads it
  and starts the next item; `/goal <text>` pins a new goal.
- **Codex and other runtimes** run `python3 tools/goal_brief.py` at session
  start (Codex gets it from `.codex/hooks.json` where that file exists) and
  treat a bare `goal` or `/goal` message like Claude's `/goal`.
- With no other instruction, take the first unchecked item in
  `docs/ACTIVE.md`; if there is none, the most recent open thread that no
  open draft PR already covers. State the choice in one line and start; ask
  only for decisions the brief marks as the owner's.

### First step of every task: record it, open a draft PR, then claim it

Owner instruction, 2026-11-16; the claim step added 2026-12-26. Before any
other work on a task, every session, skill and agent, in every runtime, does
these steps first:

1. Fetch the default branch and create the task branch.
2. Add one line for the task under "Active items" in `docs/ACTIVE.md`:
   `- [ ] <task> (<runtime>, started <YYYY-MM-DD>, branch <branch>)`. If the
   task is already listed, mark that line in progress instead.
3. Commit that change alone, push, and open a **draft** PR named after the
   task. Its body says what will be done and how it will be checked, and
   contains `<!-- goal-task:<task-id> -->`. Add `PR #<n>` to the line in the
   next commit.
4. **Claim the task before doing any of the work**:

   ```sh
   python3 tools/goal_tasks.py next                 # live claims and open PRs
   python3 tools/goal_tasks.py claim <id> --pr <n>  # after the draft PR exists
   ```

   Only `claimed` or `resume` permits starting. If another branch wins the
   race, leave your PR as a tracking-only draft, close it with the winner
   linked, and select again. Never force or delete another branch's claim;
   elapsed time never authorises a takeover.

   Why this exists: on 2026-12-26 two sessions each followed steps 1-3
   correctly and still rewrote the same engine loop in parallel (PR #721 and
   PR #725). Merging the second on top of the first left `main` unable to
   parse until PR #727. Recording a task does not reserve it; claiming does.

   A claim is an annotated tag under `refs/tags/goal-claims/<task-id>`, and
   the task id is a hash of the line's title, so **do not retitle a claimed
   line** — rewrite it only when finishing, after releasing. When the work is
   done and the PR is ready for review, run
   `python3 tools/goal_tasks.py release <id>`; an open PR continues to
   reserve the task either way.

   **If the claim cannot be created**, the command says so and names the
   cause; it never reports a task as claimed when it is not. Cloud sessions
   in this project currently hit this: the proxy allows branch pushes but
   refuses the claim ref, with `HTTP 403`, and refuses the equivalent
   GitHub API write. `next` still works, because it only reads. When that
   happens, do not proceed as though claimed: run
   `python3 tools/goal_tasks.py next`, check the open PRs it reports, say in
   one line that the task could not be claimed and why, and only then decide
   whether to start. Two sessions can still collide that way, so prefer
   leaving a contested task to the session that holds its PR.

The draft PR is the tracking record: push to it as the work goes and keep
the line current. When the work is finished and checked, tick the line
(`- [x]`) or remove it, then **mark the PR ready for review** and enable
auto-merge (`gh pr merge <n> --auto --merge`) where the repository allows it.
A task that stops unfinished keeps its draft and its unticked line, with the
blocker under "Blocked / questions". When `docs/ACTIVE.md` conflicts, merge
the default branch and keep every other session's line. A subagent working
inside the parent's task uses the parent's line and PR.
