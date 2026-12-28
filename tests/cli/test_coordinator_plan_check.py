"""`superclaude coordinator plan-check` passes only the caller's own review run.

Each case builds two separate git trees: `coord` stands for the coordinator's
checkout and `worker` for the worker's worktree that holds the plan.
"""

from __future__ import annotations

import hashlib
import os
import pkgutil
import subprocess
from pathlib import Path

import pytest
import yaml
from click.testing import CliRunner

from superclaude.cli.main import main

FLAGS = (
    "needs_human_decision",
    "user_decision_required",
    "cannot_validate_without_user_input",
    "input_drift_detected",
    "blocked_by_low_confidence",
)
MARKER = "marker-line-of-the-result-file"
PLAN_TEXT = "# plan\n"
PLAN_SHA = hashlib.sha256(PLAN_TEXT.encode()).hexdigest()


@pytest.fixture
def trees(tmp_path: Path) -> tuple[Path, Path, Path]:
    coord, worker = tmp_path / "coord", tmp_path / "worker"
    for tree in (coord, worker):
        tree.mkdir()
        subprocess.run(["git", "init", "-q", str(tree)], check=True)
    plan = worker / "plan.md"
    plan.write_text(PLAN_TEXT, encoding="utf-8")
    return coord, worker, plan


def sha(plan: Path) -> str:
    return hashlib.sha256(plan.read_bytes()).hexdigest()


def write_result(folder: Path, **changes: object) -> Path:
    """A passing result in `folder`; a change of `...` removes that key."""
    folder.mkdir(parents=True, exist_ok=True)
    data: dict[str, object] = {
        "contract_version": "1.9.0",
        "mode": "pre",
        "tier_reached": 2,
        "merge_method": "adversarial",
        "adversarial_convergence_score": 0.9,
        "status": "success",
        "evidence_validator_ran": True,
        "report_path": str(folder / "REPORT.md"),
        "audit_log_path": str(folder / "audit.log"),
        "finding_counts": {"blocking": 0, "label_high": 0, "medium": 0, "note": 0},
        "input_sha256": {"tasklist": PLAN_SHA, "spec": None},
        "citations_dropped": 0,
        "note": MARKER,
        **dict.fromkeys(FLAGS, False),
    }
    data.update(changes)
    data = {key: value for key, value in data.items() if value is not ...}
    result = folder / "return-contract.yaml"
    result.write_text(yaml.safe_dump(data), encoding="utf-8")
    return result


def check(
    monkeypatch: pytest.MonkeyPatch,
    cwd: Path,
    plan: Path,
    review: Path,
    plan_sha256: str | None = "",
) -> tuple[str, int]:
    """Run the command from `cwd`; '' means the plan's present sha256."""
    monkeypatch.chdir(cwd)
    args = ["coordinator", "plan-check", "--plan", str(plan), "--review", str(review)]
    if plan_sha256 == "":
        plan_sha256 = sha(plan)
    if plan_sha256 is not None:
        args += ["--plan-sha256", plan_sha256]
    done = CliRunner().invoke(main, args)
    assert done.exit_code == (0 if done.output == "pass\n" else 1), done.output
    assert MARKER not in done.output
    return done.output.strip(), done.exit_code


def test_worker_written_result_inside_its_worktree_is_refused(trees, monkeypatch):
    coord, worker, plan = trees
    result = write_result(worker / "review")
    assert check(monkeypatch, coord, plan, result) == ("review-in-plan-worktree", 1)


def test_worker_written_result_outside_both_trees_is_refused(
    trees, monkeypatch, tmp_path
):
    coord, _, plan = trees
    result = write_result(tmp_path / "elsewhere")
    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)


def test_result_naming_a_report_in_the_worker_worktree_is_refused(trees, monkeypatch):
    coord, worker, plan = trees
    result = write_result(
        coord / "review", report_path=str(worker / "review" / "REPORT.md")
    )
    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)


@pytest.mark.parametrize("key", ["report_path", "audit_log_path"])
def test_result_naming_a_path_with_a_nul_character_gives_a_word(
    trees, monkeypatch, key
):
    coord, _, plan = trees
    result = write_result(coord / "review", **{key: "REPORT\0.md"})
    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)


@pytest.mark.skipif(os.geteuid() == 0, reason="root may look into any folder")
def test_result_in_a_folder_that_may_not_be_read_gives_a_word(trees, monkeypatch):
    coord, _, plan = trees
    result = write_result(coord / "review")
    result.parent.chmod(0)
    try:
        assert check(monkeypatch, coord, plan, result) == ("review-unreadable", 1)
    finally:
        result.parent.chmod(0o700)


def test_run_from_a_deleted_folder_gives_a_word(trees, monkeypatch, tmp_path):
    coord, _, plan = trees
    result = write_result(coord / "review")
    gone = tmp_path / "gone"
    gone.mkdir()
    monkeypatch.chdir(gone)
    gone.rmdir()
    args = ["coordinator", "plan-check", "--plan", str(plan), "--review", str(result)]
    done = CliRunner().invoke(main, [*args, "--plan-sha256", sha(plan)])
    assert (done.output, done.exit_code) == ("review-not-own-run\n", 1)


class Unforeseen(Exception):
    """An error type the command does not know."""


@pytest.mark.parametrize(
    "error",
    [Unforeseen("x"), UnicodeDecodeError("utf-8", b"\xff", 0, 1, "x")],
    ids=["unforeseen", "decode"],
)
@pytest.mark.parametrize(
    ("target", "failing_call", "word"),
    [
        ("subprocess.run", 1, "plan-unreadable"),
        ("subprocess.run", 2, "review-not-own-run"),
        ("yaml.safe_load", 1, "review-unreadable"),
        ("_beside", 1, "review-not-own-run"),
        ("_is_count", 1, "review-broken"),
    ],
)
def test_any_error_in_any_step_gives_that_steps_word(
    trees, monkeypatch, target, failing_call, word, error
):
    coord, _, plan = trees
    result = write_result(coord / "review")
    owner, _, name = f"superclaude.cli.coordinator.{target}".rpartition(".")
    real = getattr(pkgutil.resolve_name(owner), name)
    calls = 0

    def fake(*args, **kwargs):
        nonlocal calls
        calls += 1
        if calls == failing_call:
            raise error
        return real(*args, **kwargs)

    monkeypatch.setattr(f"{owner}.{name}", fake)
    assert check(monkeypatch, coord, plan, result) == (word, 1)
    assert calls == failing_call


@pytest.mark.parametrize("odd_tree", ["coord", "worker"])
def test_tree_whose_path_is_not_utf8_still_passes(
    trees, monkeypatch, tmp_path, odd_tree
):
    coord, worker, _ = trees
    odd = tmp_path / os.fsdecode(b"odd\xff")
    try:
        (coord if odd_tree == "coord" else worker).rename(odd)
    except OSError:
        pytest.skip("this file system refuses such a name")
    if odd_tree == "coord":
        coord = odd
    else:
        worker = odd
    result = write_result(
        coord / "review", report_path="REPORT.md", audit_log_path="audit.log"
    )
    assert check(monkeypatch, coord, worker / "plan.md", result) == ("pass", 0)


def test_run_from_the_worker_worktree_is_refused(trees, monkeypatch):
    coord, worker, plan = trees
    result = write_result(coord / "review")
    assert check(monkeypatch, worker, plan, result) == ("review-not-own-run", 1)


def test_own_passing_result_for_the_unchanged_plan_passes(trees, monkeypatch):
    coord, _, plan = trees
    result = write_result(coord / "review")
    assert check(monkeypatch, coord, plan, result) == ("pass", 0)


@pytest.mark.parametrize(
    "hashes",
    [..., None, {"tasklist": None}, {"tasklist": "abc123"}, {"spec": PLAN_SHA}],
)
def test_result_that_does_not_record_the_plan_it_read_is_refused(
    trees, monkeypatch, hashes
):
    coord, _, plan = trees
    result = write_result(coord / "review", input_sha256=hashes)
    assert check(monkeypatch, coord, plan, result) == ("review-broken", 1)


@pytest.mark.parametrize("audit", [..., None])
def test_passing_result_without_an_audit_log_is_refused(trees, monkeypatch, audit):
    coord, _, plan = trees
    result = write_result(coord / "review", audit_log_path=audit)
    assert check(monkeypatch, coord, plan, result) == ("review-broken", 1)


@pytest.mark.parametrize(
    "changes",
    [
        # every second reviewer failed: the review falls back to one tier
        {"status": "partial", "tier_reached": 1, "merge_method": ...},
        {"status": "partial", "merge_method": ...},
        {"adversarial_unavailable": True},
        {"merge_method": "single-reviewer-fallback"},
        {"adversarial_convergence_score": None},
        {"adversarial_convergence_score": 0.5},
        {"degraded_components": ["evidence-validator"]},
        {"degraded_components": "evidence-validator"},
        {"contract_version": ...},
        # what the reflect wrapper halts on also needs a person
        {"regression_present": True},
        {"unauthorized_deviation_present": True},
        {"deviation_count_by_class": {"regression": 1}},
        {"deviation_count_by_class": {"drift": 1}},
        {"status": "partial", "regression_present": True},
        # a second tier counts only with its adversarial merge
        {"merge_method": ...},
        {"merge_method": "inline"},
        {"tier_reached": 1, "merge_method": "inline"},
        {"tier_reached": ...},
        {"tier_reached": 3},
        # YAML `true` equals 1 in Python and is not a tier
        {"tier_reached": True},
    ],
)
def test_degraded_review_is_not_a_pass(trees, monkeypatch, changes):
    coord, _, plan = trees
    result = write_result(coord / "review", **changes)
    assert check(monkeypatch, coord, plan, result) == ("review-needs-person", 1)


@pytest.mark.parametrize(
    "changes",
    [
        {"tier_reached": 1, "merge_method": ..., "adversarial_convergence_score": ...},
        {"t2_vendor_diversity": "single", "degraded_components": ["graph:stale"]},
        # a plan review has no verification stage
        {"verification_ran": False, "verification_skip_reason": None},
    ],
)
def test_full_one_tier_or_one_vendor_review_still_passes(trees, monkeypatch, changes):
    coord, _, plan = trees
    result = write_result(coord / "review", **changes)
    assert check(monkeypatch, coord, plan, result) == ("pass", 0)


def test_changed_plan_is_refused(trees, monkeypatch):
    coord, _, plan = trees
    result = write_result(coord / "review")
    before = sha(plan)
    plan.write_text("# plan!\n", encoding="utf-8")
    assert check(monkeypatch, coord, plan, result, before) == ("plan-changed", 1)


def test_result_for_another_plan_text_is_refused(trees, monkeypatch):
    coord, _, plan = trees
    result = write_result(
        coord / "review", input_sha256={"tasklist": "0" * 64, "spec": None}
    )
    assert check(monkeypatch, coord, plan, result) == ("plan-changed", 1)


@pytest.mark.parametrize("given", [None, "abc123"])
def test_missing_or_short_plan_hash_is_refused(trees, monkeypatch, given):
    coord, _, plan = trees
    result = write_result(coord / "review")
    assert check(monkeypatch, coord, plan, result, given) == ("plan-hash-invalid", 1)


@pytest.mark.parametrize("audit", ["beside", None])
def test_blocking_finding_is_not_a_pass(trees, monkeypatch, audit):
    coord, _, plan = trees
    changes: dict[str, object] = {"finding_counts": {"blocking": 1}}
    if audit is None:
        changes["audit_log_path"] = None
    result = write_result(coord / "review", **changes)
    assert check(monkeypatch, coord, plan, result) == ("review-not-pass", 1)


@pytest.mark.parametrize(
    "changes",
    [
        {"status": "failed"},
        {"evidence_validator_ran": False},
        {"mode": "post"},
        {"finding_counts": {"blocking": False}},
    ],
)
def test_broken_review_has_its_own_word(trees, monkeypatch, changes):
    coord, _, plan = trees
    result = write_result(coord / "review", **changes)
    assert check(monkeypatch, coord, plan, result) == ("review-broken", 1)


def test_missing_result(trees, monkeypatch):
    coord, _, plan = trees
    missing = coord / "review" / "return-contract.yaml"
    assert check(monkeypatch, coord, plan, missing) == ("review-missing", 1)


@pytest.mark.parametrize("text", ["key: [unclosed\n", "- a list\n"])
def test_unreadable_result(trees, monkeypatch, text):
    coord, _, plan = trees
    result = write_result(coord / "review")
    result.write_text(text, encoding="utf-8")
    assert check(monkeypatch, coord, plan, result) == ("review-unreadable", 1)


@pytest.mark.parametrize(
    "changes",
    [
        *({flag: True} for flag in FLAGS),
        {"needs_human_decision": ...},
        {"input_drift_detected": "false"},
        {"status": "partial", "citations_dropped": 1},
        {"status": "partial", "citations_dropped": ...},
    ],
)
def test_review_that_asks_for_a_person_is_not_a_pass(trees, monkeypatch, changes):
    coord, _, plan = trees
    result = write_result(coord / "review", **changes)
    assert check(monkeypatch, coord, plan, result) == ("review-needs-person", 1)


def test_partial_result_without_dropped_citations_passes(trees, monkeypatch):
    coord, _, plan = trees
    result = write_result(coord / "review", status="partial")
    assert check(monkeypatch, coord, plan, result) == ("pass", 0)


def write_cards(folder: Path, cards: dict[str, str]) -> None:
    (folder / "reviewer-cards").mkdir(parents=True, exist_ok=True)
    for name, text in cards.items():
        (folder / "reviewer-cards" / name).write_text(text, encoding="utf-8")


TWO_CARDS = {"reviewer-1-card.yaml": "one\n", "reviewer-2-card.md": "two\n"}
TWO_REVIEWERS = {"t2_model_class_diversity": "degraded"}


def test_merged_two_reviewer_result_passes(trees, monkeypatch):
    coord, _, plan = trees
    result = write_result(coord / "review", **TWO_REVIEWERS)
    write_cards(result.parent, TWO_CARDS)
    assert check(monkeypatch, coord, plan, result) == ("pass", 0)


@pytest.mark.parametrize(
    "changes",
    [
        {"regression_present": True},
        {"unauthorized_deviation_present": True},
        {"deviation_count_by_class": {"regression": 1}},
        {"deviation_count_by_class": {"drift": 1}},
        {"adversarial_unavailable": True},
        {"merge_method": "single-reviewer-fallback"},
        {"merge_method": ...},
        {"adversarial_convergence_score": 0.5},
        {"adversarial_convergence_score": None},
        {"degraded_components": ["evidence-validator"]},
        {"adversarial_subrun_status": "partial"},
        {"citations_dropped": 1},
        {"tier_reached": 1},
    ],
)
def test_two_reviewer_result_keeps_every_later_refusal(trees, monkeypatch, changes):
    coord, _, plan = trees
    result = write_result(coord / "review", **TWO_REVIEWERS, **changes)
    write_cards(result.parent, TWO_CARDS)
    assert check(monkeypatch, coord, plan, result) == ("review-needs-person", 1)


@pytest.mark.parametrize(
    "cards",
    [
        {},
        {"reviewer-1-card.yaml": "one\n"},
        {"reviewer-1-card.yaml": "one\n", "reviewer-2-card.yaml": "one\n"},
        {"reviewer-1-card.yaml": "one\n", "reviewer-1-card.first-parse.yaml": "two\n"},
        {"reviewer-1-card.yaml": "one\n", "reviewer-1-card.md": "two\n"},
        {"reviewer-1-card.yaml": "one\n", "reviewer-01-card.md": "two\n"},
        # an empty card is a reviewer that wrote nothing
        {"reviewer-1-card.yaml": "one\n", "reviewer-2-card.yaml": "\n"},
    ],
    ids=["none", "one", "identical", "first-parse", "yaml-and-md", "padded", "empty"],
)
def test_two_reviewer_result_needs_two_reviewers_cards(trees, monkeypatch, cards):
    coord, _, plan = trees
    result = write_result(coord / "review", **TWO_REVIEWERS)
    write_cards(result.parent, cards)
    assert check(monkeypatch, coord, plan, result) == ("review-needs-person", 1)


def test_card_that_links_out_of_the_review_folder_does_not_count(trees, monkeypatch):
    coord, _, plan = trees
    result = write_result(coord / "review", **TWO_REVIEWERS)
    write_cards(result.parent, {"reviewer-1-card.yaml": "one\n"})
    outside = coord / "other-card.yaml"
    outside.write_text("two\n", encoding="utf-8")
    (result.parent / "reviewer-cards" / "reviewer-2-card.yaml").symlink_to(outside)
    assert check(monkeypatch, coord, plan, result) == ("review-needs-person", 1)


@pytest.mark.parametrize("tasklist", ["abc123", PLAN_SHA[:12], 7])
def test_present_but_unusable_plan_fingerprint_is_refused(trees, monkeypatch, tasklist):
    coord, _, plan = trees
    result = write_result(coord / "review", input_sha256={"tasklist": tasklist})
    assert check(monkeypatch, coord, plan, result) == ("review-broken", 1)


@pytest.mark.parametrize("flag", FLAGS)
def test_flag_left_out_of_a_success_result_is_refused(trees, monkeypatch, flag):
    coord, _, plan = trees
    result = write_result(coord / "review", **{flag: ...})
    assert check(monkeypatch, coord, plan, result) == ("review-needs-person", 1)


def test_result_reached_through_a_link_into_the_worker_worktree_is_refused(
    trees, monkeypatch
):
    coord, worker, plan = trees
    write_result(worker / "review")
    (coord / "review").symlink_to(worker / "review", target_is_directory=True)
    linked = coord / "review" / "return-contract.yaml"
    assert check(monkeypatch, coord, plan, linked) == ("review-in-plan-worktree", 1)


def test_plan_that_does_not_exist(trees, monkeypatch):
    coord, worker, _ = trees
    result = write_result(coord / "review")
    assert check(monkeypatch, coord, worker / "gone.md", result, "0" * 64) == (
        "plan-unreadable",
        1,
    )


def test_audit_log_in_another_folder_is_refused(trees, monkeypatch):
    coord, _, plan = trees
    result = write_result(
        coord / "review", audit_log_path=str(coord / "other" / "audit.log")
    )
    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)


def test_help_states_the_one_account_limit():
    done = CliRunner().invoke(main, ["coordinator", "plan-check", "--help"])
    assert done.exit_code == 0
    text = " ".join(done.output.split())
    assert "all sessions run under one user account" in text
    assert "harder, not impossible" in text
