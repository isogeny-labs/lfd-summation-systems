"""Controls for the shared claim mechanism (tools/goal_tasks.py).

The parser is exercised against this repository's own docs/ACTIVE.md, not a
clean fixture: that file has accumulated many line shapes, and a port from
another repository has to handle them rather than the shapes it was written
for. The arbitration logic is exercised through disposition()/select(), which
is where a second session is turned away.
"""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from goal_brief import (  # noqa: E402
    Task, collect_tasks, parse_task, read_tasks, repo_root, task_id,
)
import goal_tasks as G  # noqa: E402


# --- task identity ----------------------------------------------------

def test_task_id_is_stable_and_normalised():
    assert task_id("Do the thing") == task_id("  do   THE   thing  ")
    assert task_id("Do the thing") != task_id("Do the other thing")
    assert len(task_id("x")) == 24
    assert all(c in "0123456789abcdef" for c in task_id("x"))


# --- line shapes this repository actually uses ------------------------

@pytest.mark.parametrize("line,state,branch,pr", [
    ("- [ ] Do a thing (Claude, started 2026-12-26, branch feat/x, PR #12)",
     "pending", "feat/x", 12),
    ("- [x] Done thing (Codex, started 2026-12-01, branch codex/y, PR #3)",
     "done", "codex/y", 3),
    # This repository writes "branch <name>; PR #n" as often as with a comma.
    ("- [ ] Semi thing (GPT-6.2, started 2026-12-25, branch research/z-20261225; PR #9)",
     "pending", "research/z-20261225", 9),
    ("- [ ] No metadata at all", "pending", "", None),
])
def test_parse_task_handles_this_repos_shapes(line, state, branch, pr):
    task = parse_task(line, "ACTIVE.md:1")
    assert task is not None
    assert task.state == state
    assert task.branch == branch
    assert task.pr == pr


def test_branch_token_never_keeps_a_separator():
    """A trailing ';' would make a real owner look like a different branch."""
    task = parse_task("- [ ] T (started 2026-12-25, branch research/a-1; PR #2)", "s:1")
    assert task.branch == "research/a-1"
    assert not task.branch.endswith((";", ",", ")"))


def test_blocked_section_marks_state():
    assert parse_task("- [ ] T (branch b)", "s:1", blocked=True).state == "blocked"
    # a finished item stays finished even under Blocked
    assert parse_task("- [x] T (branch b)", "s:1", blocked=True).state == "done"


def test_placeholder_lines_are_not_tasks():
    for text in ("- none", "- n/a", "- -", "- No open threads."):
        assert parse_task(text, "s:1") is None


# --- section scoping --------------------------------------------------

def test_read_tasks_only_reads_the_right_sections(tmp_path):
    doc = tmp_path / "ACTIVE.md"
    doc.write_text(
        "# Title\n\n"
        "## Notes\n- not a task\n\n"
        "## Active items\n- [ ] real one (branch b, PR #1)\n"
        "  - [ ] nested, ignored\n\n"
        "## Blocked / questions for the owner\n- [ ] blocked one (branch c, PR #2)\n\n"
        "## Other\n- also not a task\n", encoding="utf-8")
    tasks = read_tasks(doc, active=True)
    assert [t.title for t in tasks] == ["real one", "blocked one"]
    assert [t.state for t in tasks] == ["pending", "blocked"]


def test_fenced_blocks_and_comments_are_skipped(tmp_path):
    doc = tmp_path / "ACTIVE.md"
    doc.write_text(
        "## Active items\n"
        "- [ ] kept (branch b, PR #1)\n"
        "```\n- [ ] inside a fence (branch z, PR #9)\n```\n"
        "<!--\n- [ ] inside a comment (branch z, PR #9)\n-->\n", encoding="utf-8")
    assert [t.title for t in read_tasks(doc, active=True)] == ["kept"]


def test_collect_tasks_on_the_real_queue():
    tasks = collect_tasks(repo_root())
    assert len(tasks) > 50
    ids = [t.id for t in tasks]
    assert len(ids) == len(set(ids)), "task ids must be unique"
    assert {t.state for t in tasks} <= {"pending", "done", "blocked", "in progress"}
    # the semicolon shape is common here; none may keep its separator
    assert not [t for t in tasks if t.branch.endswith((";", ",", ")"))]


# --- arbitration ------------------------------------------------------

def task(title="T", state="pending", branch="", pr=None):
    return Task(title, state, "ACTIVE.md:1", branch, pr)


def pull(number, head, draft=True, title="T", body=""):
    return {"number": number, "draft": draft, "title": title, "body": body,
            "head": {"ref": head, "sha": "deadbeef",
                     "repo": {"full_name": "o/r"}}}


def claim_of(t, branch, pr):
    return {t.id: {"version": 1, "task_id": t.id, "title": t.title,
                   "branch": branch, "pr": pr, "ref_sha": "abc"}}


def test_another_branchs_claim_turns_this_session_away():
    t = task()
    reason = G.disposition(t, "mine", claim_of(t, "theirs", 7),
                           [pull(7, "theirs")])
    assert "claimed by theirs" in reason


def test_own_claim_resumes():
    t = task()
    assert G.disposition(t, "mine", claim_of(t, "mine", 7),
                         [pull(7, "mine")]) == "resume"


def test_unclaimed_and_uncovered_is_available():
    assert G.disposition(task(), "mine", {}, []) == ""


def test_a_pr_on_another_branch_reserves_the_task():
    t = task(branch="", pr=5)
    reason = G.disposition(t, "mine", {}, [pull(5, "theirs")])
    assert "covered by PR #5" in reason


def test_a_ready_pr_is_awaiting_review_not_available():
    t = task(pr=5)
    reason = G.disposition(t, "mine", {}, [pull(5, "mine", draft=False)])
    assert "awaiting review" in reason


def test_done_and_blocked_are_skipped():
    assert G.disposition(task(state="done"), "mine", {}, []) == "done"
    assert G.disposition(task(state="blocked"), "mine", {}, []) == "blocked"


def test_a_claim_whose_pr_vanished_demands_a_handoff():
    t = task()
    reason = G.disposition(t, "mine", claim_of(t, "mine", 7), [])
    assert "closed or missing" in reason


def test_recorded_owner_elsewhere_needs_a_handoff():
    t = task(branch="theirs")
    reason = G.disposition(t, "mine", {}, [])
    assert "handoff" in reason


def test_select_takes_the_first_eligible_and_reports_the_rest():
    a = task("blocked one", state="blocked")
    b = task("free one")
    out = G.select([a, b], "mine", {}, [])
    assert out["action"] == "claim"
    assert out["title"] == "free one"
    assert [s["title"] for s in out["skipped"]] == ["blocked one"]


def test_select_is_idle_when_nothing_is_eligible():
    out = G.select([task(state="done")], "mine", {}, [])
    assert out["action"] == "idle" and out["task_id"] is None


# --- how the claim ref is published -----------------------------------

def test_claim_ref_is_pushed_without_force(monkeypatch):
    """The push must be plain: a ref that already exists has to be rejected,
    because that rejection is the whole arbitration."""
    calls = []

    def fake_run(args, root, data=None):
        calls.append(args)
        return ""

    monkeypatch.setattr(G, "run", fake_run)
    monkeypatch.setattr(G.subprocess, "run",
                        lambda *a, **k: type("R", (), {"returncode": 0})())
    github = type("GH", (), {"root": Path(".")})()
    G.create_claim_ref(github, "a" * 24, {"version": 1}, "headsha")

    tag = [c for c in calls if c[:2] == ["git", "tag"]]
    push = [c for c in calls if c[:2] == ["git", "push"]]
    assert tag and push, calls
    assert tag[0][-1] == "headsha"
    assert push[0] == ["git", "push", "origin",
                       f"refs/tags/goal-claims/{'a' * 24}:{G.PREFIX}{'a' * 24}"]
    # no force anywhere in the push: that is what makes the race safe
    assert not any(a.startswith("--force") or a == "-f" for a in push[0])
    assert not push[0][-1].startswith("+")


def test_release_uses_compare_and_delete(monkeypatch):
    """Release must not destroy a replacement claim created during a race."""
    ident = "b" * 24
    calls = []
    monkeypatch.setattr(G, "run", lambda args, root, data=None: calls.append(args))
    github = type("GH", (), {"root": Path("."), "branch": "mine"})()
    github.live = lambda: ({ident: {"branch": "mine", "pr": 1,
                                    "ref_sha": "oldsha"}}, [])
    G.release_task(github, ident)
    assert any("--force-with-lease=" in a for c in calls for a in c), calls
    assert any("oldsha" in a for c in calls for a in c), calls


# --- remote parsing ---------------------------------------------------

@pytest.mark.parametrize("url", [
    "https://github.com/isogeny-labs/lfd-summation-systems.git",
    "https://github.com/isogeny-labs/lfd-summation-systems",
    "git@github.com:isogeny-labs/lfd-summation-systems.git",
    "ssh://git@github.com/isogeny-labs/lfd-summation-systems",
])
def test_repo_from_url(url):
    assert G.repo_from_url(url) == "isogeny-labs/lfd-summation-systems"


def test_repo_from_url_rejects_nonsense():
    with pytest.raises(G.Unavailable):
        G.repo_from_url("not a url at all")
