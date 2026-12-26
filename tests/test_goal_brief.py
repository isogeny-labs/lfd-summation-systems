"""Controls for the rendered brief (tools/goal_brief.py).

The cap used to be applied to a list whose whole docs/ACTIVE.md block was a
single element with embedded newlines, so `len(lines)` counted it as one and
the brief printed 557 lines against a stated 120. These tests hold the caps
to real output, against a fixture queue and against this repository's own
docs/ACTIVE.md, which is what the SessionStart hook actually renders.
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import goal_brief as B  # noqa: E402

BRIEF = ROOT / "tools" / "goal_brief.py"


def run(root: Path, *args: str) -> str:
    out = subprocess.run([sys.executable, str(BRIEF), *args], capture_output=True,
                         text=True, timeout=120, check=True,
                         env={"CLAUDE_PROJECT_DIR": str(root), "PATH": "/usr/bin:/bin"})
    return out.stdout


@pytest.fixture
def lab(tmp_path: Path) -> Path:
    docs = tmp_path / "docs"
    (docs / "session-logs").mkdir(parents=True)
    items = "\n".join(f"- [{' ' if n % 2 else 'x'}] Item {n} {'padding ' * 40}"
                      for n in range(200))
    (docs / "ACTIVE.md").write_text(
        "# Active goal and items\n\npreamble that the brief skips\n\n"
        "## Current goal\n\nFind the thing.\n\n## Active items\n" + items + "\n")
    (docs / "session-logs" / "2026-12-26.md").write_text(
        "## Entry\n\n### Open threads\n- A thread " + "padding " * 40 + "\n")
    return tmp_path


# --- the caps bind ----------------------------------------------------

def test_default_brief_respects_both_caps(lab: Path):
    text = run(lab)
    assert len(text.splitlines()) <= 120
    assert len(text) <= 24000


@pytest.mark.parametrize("cap", [3, 17, 60, 120, 400])
def test_line_cap_binds_at_every_size(lab: Path, cap: int):
    text = run(lab, "--max-lines", str(cap), "--max-chars", "0")
    assert len(text.splitlines()) <= cap


@pytest.mark.parametrize("cap", [800, 4000, 24000])
def test_char_cap_binds_above_the_fixed_protocol(lab: Path, cap: int):
    # The protocol and the notices are never dropped for size, so the shortest
    # possible brief is the floor the size cap works down to, not zero.
    floor = len(run(lab, "--max-lines", "0", "--max-chars", "1"))
    text = run(lab, "--max-lines", "0", "--max-chars", str(cap))
    assert len(text) <= max(cap, floor)
    assert floor < 2000


def test_caps_bind_on_this_repositorys_own_queue():
    text = run(ROOT)
    assert len(text.splitlines()) <= 120
    assert len(text) <= 24000
    assert "## Current goal" in text


def test_uncapped_prints_everything(lab: Path):
    text = run(lab, "--max-lines", "0", "--max-chars", "0")
    assert len(text.splitlines()) > 200
    assert "DROPPED" not in text


# --- what survives truncation ----------------------------------------

def test_truncated_brief_keeps_the_goal_the_head_of_the_queue_and_the_protocol(lab: Path):
    text = run(lab)
    assert "Find the thing." in text
    assert "- [ ] Item 1 " in text          # newest-first head is kept
    assert "- [ ] Item 199 " not in text    # the tail is what goes
    assert text.rstrip().endswith(B.PROTOCOL[-1])


def test_truncation_notice_counts_the_dropped_items(lab: Path):
    text = run(lab)
    notice = [l for l in text.splitlines() if l.startswith("... DROPPED")]
    assert len(notice) == 1
    shown = sum(1 for l in text.splitlines() if l.startswith("- [ ] Item"))
    assert f"{100 - shown} unchecked items" in notice[0]
    assert "docs/ACTIVE.md" in notice[0]


def test_open_threads_report_what_was_not_shown(lab: Path):
    status = [l for l in run(lab).splitlines() if l.startswith("Open threads:")]
    assert len(status) == 1 and "1 recent entry" in status[0]


def test_hook_json_is_valid_and_carries_the_same_text(lab: Path):
    payload = json.loads(run(lab, "--hook-json"))
    assert payload["hookSpecificOutput"]["hookEventName"] == "SessionStart"
    assert payload["hookSpecificOutput"]["additionalContext"] == run(lab).rstrip("\n")


# --- the brief never blocks a session start ---------------------------

def test_missing_files_are_not_fatal(tmp_path: Path):
    text = run(tmp_path)
    assert "No docs/ACTIVE.md" in text and "Protocol" in text
