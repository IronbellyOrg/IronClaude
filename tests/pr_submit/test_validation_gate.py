"""Validation-gate tests (spec FR-5.1–FR-5.4, §10 / §10.1).

T-501 single-file change → targeted tests (not cross-cutting); T-502 cross-cutting
→ `make test` escalation; T-510 lint failure → push blocked; **T-511** format
failure with lint GREEN → push blocked (the VG-3≠VG-4 two-gate regression test);
T-520 test failure → no push AND `round_counter` NOT incremented; T-521 persistent
validation failure → HALT; T-522 partial-green (lint only) → `validation_status !=
"validated"` → push blocked.
"""

from __future__ import annotations

import pytest

from superclaude.pr_submit.fsm import (
    RunConfig,
    declared_validation_status,
    is_cross_cutting,
    parse_declared_checks,
    run_skill,
    run_validation_gates,
    select_declared_checks,
    validation_mode,
)
from superclaude.pr_submit.models import Finding, MonitorState


def _verified(path="src/superclaude/pr_submit/x.py") -> Finding:
    return Finding(
        path=path, line=1, body="bug", in_diff=True, verification_status="verified"
    )


def test_t501_single_file_targeted_not_crosscutting():
    """T-501: a single-file change is targeted (NOT cross-cutting → targeted pytest)."""
    assert is_cross_cutting(["src/superclaude/pr_submit/severity_router.py"]) is False


def test_t502_crosscutting_escalates_to_make_test():
    """T-502: a cross-cutting change (≥2 packages / shared infra) escalates to `make test`."""
    assert (
        is_cross_cutting(
            ["src/superclaude/pr_submit/fsm.py", "src/superclaude/cli/main.py"]
        )
        is True
    )
    # shared infra (hooks) also escalates
    assert (
        is_cross_cutting(["src/superclaude/hooks/scripts/reject-workspace-writes.sh"])
        is True
    )


def test_t510_lint_failure_blocks_push():
    """T-510: a lint (VG-3) failure → validation not validated → push blocked."""
    assert run_validation_gates({"VG-1": True, "VG-3": False, "VG-4": True}) == "failed"


def test_t511_format_failure_lint_green_blocks_push():
    """T-511: format (VG-4) failure with lint (VG-3) GREEN → push blocked (VG-3≠VG-4 split)."""
    # The load-bearing regression: green lint must NOT authorize a push when format fails.
    assert run_validation_gates({"VG-1": True, "VG-3": True, "VG-4": False}) == "failed"
    # And the inverse two-gate independence: format green + lint fail also blocks.
    assert run_validation_gates({"VG-1": True, "VG-3": False, "VG-4": True}) == "failed"
    # Both green → validated (proves they are SEPARATE gates, both required).
    assert (
        run_validation_gates({"VG-1": True, "VG-3": True, "VG-4": True}) == "validated"
    )


def test_t520_validation_failure_no_push_no_round_increment():
    """T-520: a validation failure → no push AND `round_counter` NOT incremented."""
    result = run_skill(
        RunConfig(
            monitor_ordinal=3,
            findings=[_verified()],
            run_validation=lambda **_: "failed",
        )
    )
    assert result.state == MonitorState.VALIDATION_FAIL
    assert result.push_count == 0
    assert result.round_counter == 0  # validation retry does NOT increment the round


def test_t521_persistent_validation_failure_halts():
    """T-521: persistent validation failure → HALT (VALIDATION_FAIL terminal)."""
    result = run_skill(
        RunConfig(
            monitor_ordinal=3,
            findings=[_verified()],
            run_validation=lambda **_: "failed",
        )
    )
    assert result.state == MonitorState.VALIDATION_FAIL
    assert result.push_count == 0


def test_t522_partial_green_never_validated():
    """T-522: partial-green (lint only, no format) → `validation_status != "validated"`."""
    status = run_validation_gates({"VG-3": True})
    assert status != "validated"
    assert status == "failed"


@pytest.mark.parametrize(
    "results,expected",
    [
        ({"VG-1": True, "VG-2": True, "VG-3": True, "VG-4": True}, "validated"),
        (
            {"VG-1": True, "VG-2": False, "VG-3": True, "VG-4": True},
            "failed",
        ),  # VG-2 escalation fails
    ],
)
def test_ordered_gate_aggregation(results, expected):
    """The ordered §10 aggregation: every gate that ran must be green; mandatory trio required."""
    assert run_validation_gates(results) == expected


# --------------------------------------------------------------------------- #
# Repository-declared checks (issue 1247)
# --------------------------------------------------------------------------- #

# Made-up check list. The four rules mirror examples reported for another
# repository; they are reported, not verified, and are tested only on made-up paths.
CONTRACT = "bash .github/contract-tests/run-all.sh"
SHELLCHECK = "shellcheck scripts/*.sh"
MARKDOWNLINT = "markdownlint ."
GUARD = "bash scripts/test-85"
DECLARED = f"""\
# checks for review fixes

.github/contract-tests/* => {CONTRACT}
*.sh => {SHELLCHECK}
*.md => {MARKDOWNLINT}
  scripts/guard/* =>   {GUARD}
"""


def test_declared_checks_parse_in_file_order():
    assert parse_declared_checks(DECLARED) == [
        (".github/contract-tests/*", CONTRACT),
        ("*.sh", SHELLCHECK),
        ("*.md", MARKDOWNLINT),
        ("scripts/guard/*", GUARD),
    ]
    assert parse_declared_checks("") == []
    assert parse_declared_checks("# only a comment\n\n") == []


def test_declared_checks_select_applicable_commands():
    rules = parse_declared_checks(DECLARED)
    # `*` also crosses `/`, so `*.sh` matches at any depth.
    assert select_declared_checks(rules, ["scripts/install.sh"]) == [SHELLCHECK]
    # Two rules match one path: each command once, in file order.
    assert select_declared_checks(rules, [".github/contract-tests/test-01.sh"]) == [
        CONTRACT,
        SHELLCHECK,
    ]
    assert select_declared_checks(rules, ["a.sh", "b/c.sh"]) == [SHELLCHECK]


def test_declared_checks_no_command_applies_is_validated_not_tests_passed():
    rules = parse_declared_checks(DECLARED)
    assert select_declared_checks(rules, ["LICENSE"]) == []
    assert declared_validation_status([], {}) == "validated"
    # The status string alone must never be read as "tests ran".
    assert "never means tests ran" in declared_validation_status.__doc__


def test_declared_checks_failure_or_missing_result_blocks():
    selected = [CONTRACT, SHELLCHECK]
    assert declared_validation_status(selected, {CONTRACT: True, SHELLCHECK: True}) == (
        "validated"
    )
    assert declared_validation_status(
        selected, {CONTRACT: True, SHELLCHECK: False}
    ) == ("failed")
    # Missing evidence: a selected command with no result at all.
    assert declared_validation_status(selected, {CONTRACT: True}) == "failed"


@pytest.mark.parametrize(
    "text,lineno",
    [
        ("*.sh shellcheck", 1),  # no ` => `
        ("# ok\n => shellcheck", 2),  # empty glob
        ("*.md => markdownlint .\n\n*.sh => ", 3),  # empty command
    ],
)
def test_declared_checks_malformed_line_names_its_number(text, lineno):
    with pytest.raises(ValueError, match=f"line {lineno}"):
        parse_declared_checks(text)


def test_validation_mode_choice():
    assert validation_mode(True, True) == "declared"
    assert validation_mode(True, False) == "declared"
    assert validation_mode(False, True) == "python_default"
    assert validation_mode(False, False) == "none"


@pytest.mark.parametrize("gate", ["VG-1", "VG-5"])
def test_a_truthy_non_boolean_gate_is_not_green(gate):
    results = {"VG-1": True, "VG-3": True, "VG-4": True, gate: "no"}
    assert run_validation_gates(results) == "failed"


@pytest.mark.parametrize(
    "files",
    [
        ["src/superclaude/pr_submit/ci.py", "tests/pr_submit/test_ci_classify.py"],
        ["src/superclaude/pr_submit/ci.py", "tests/review/test_other.py"],
        ["src/superclaude/pr_submit/ci.py", "tests/support/helpers.py"],
        ["scripts/x.sh", "tests/test_x.py"],
        [".github/workflows/x.yml", "tests/test_x.py"],
    ],
)
def test_one_group_plus_tests_is_not_cross_cutting(files):
    assert is_cross_cutting(files) is False


def test_two_groups_five_files_and_conftest_stay_cross_cutting():
    assert is_cross_cutting(
        ["src/superclaude/pr_submit/ci.py", "src/superclaude/cli/main.py"]
    )
    assert is_cross_cutting([f"tests/test_{i}.py" for i in range(5)])
    assert is_cross_cutting(["tests/pr_submit/conftest.py"])


def test_failed_validation_of_the_final_fix_pushes_nothing():
    """At the cap the final Medium fix runs the same validation; failed means no push."""
    statuses = iter(["validated", "failed"])
    result = run_skill(
        RunConfig(
            monitor_ordinal=3,
            max_rounds=1,
            findings=[_verified()],
            rereview_findings=[[_verified()]],
            run_validation=lambda **_: next(statuses),
        )
    )
    assert result.state == MonitorState.VALIDATION_FAIL
    assert result.push_count == 1
    assert result.final_fix_findings == []
