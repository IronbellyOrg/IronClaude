"""Throwaway reproduction for issue 1153 (diagnosis only; never part of the suite).

Observation 1: the head-binding helper accepts a merged PR whose head branch was deleted,
because `gh pr view --json headRefName,headRefOid,isCrossRepository` still returns both
fields for it and carries no state.
Observation 2: with `--merge-guard off` the protocol's Pre-push step makes no read at all,
so a MERGED PR passes it (the driver mirrors SKILL.md line 339: draft mode only).
"""

from superclaude.pr_submit import merge_guard as mg
from superclaude.pr_submit.fsm import pr_head_ok
from tests.pr_submit.test_merge_guard_scenarios import Guarded
from tests.pr_submit.test_set_draft_state import FakeGh  # noqa: F401
from tests.pr_submit.test_set_draft_state import fake_gh  # noqa: F401

SHA = "a" * 40


def test_head_guard_accepts_merged_pr_with_deleted_branch_inputs():
    # a merged PR keeps headRefName and headRefOid after its branch is deleted
    assert pr_head_ok("fix/x", SHA, "fix/x", SHA, False) is True


def test_mode_off_pre_push_passes_a_merged_pr(fake_gh, tmp_path):  # noqa: F811
    run = Guarded(tmp_path, fake_gh, mode=mg.GuardMode.OFF, ordinal=3, state="MERGED")
    assert run.pre_push() is True  # no read, no halt: the push would go ahead
    assert run.of_type("terminal_halted") == []
    assert run.script_calls == []  # the PR was never read


def test_draft_mode_pre_push_halts_a_merged_pr(fake_gh, tmp_path):  # noqa: F811
    run = Guarded(tmp_path, fake_gh, mode=mg.GuardMode.DRAFT, ordinal=3, state="MERGED")
    assert run.pre_push() is False
    assert run.of_type("terminal_halted")[0]["reason"] == "pr_not_open"
