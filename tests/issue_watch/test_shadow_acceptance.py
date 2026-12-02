"""Tests for ``cycle.shadow_acceptance``: the W6 shadow-run acceptance reducer.

Expected values are literals worked out from design 7.1 (the rule table, the
count keys and the closed code list); none is computed by the code under test.
"""

from __future__ import annotations

import json

import pytest

from superclaude.cli.issue_watch import cycle

PLANTED = (
    "PLANTED-TITLE",
    "PLANTED-BODY",
    "PLANTED-CRON-TEXT",
    "PLANTED-STDERR-HOST",
    "PLANTED-STDERR-REASON",
)


def _cycle(reason: str = "not_approved", *, dry_run: bool = True, **extra) -> dict:
    return {
        "kind": "cycle",
        "exit": 0,
        "reason": reason,
        "dry_run": dry_run,
        **extra,
    }


def _fallback(**over) -> str:
    """The one JSON line ``audit.stderr_fallback`` writes (exactly five keys)."""
    line = {
        "kind": "cycle",
        "ts": "2026-12-01T10:00:00Z",
        "host": "h",
        "exit": 2,
        "reason": "config_invalid",
    }
    line.update(over)
    return json.dumps(line)


CLEAN_AUDIT = [
    _cycle("not_approved"),
    {"kind": "decision", "reason": "not_approved", "dry_run": True},
    _cycle("day_cap"),
    _cycle("cycle_complete", dry_run=False),
]
CLEAN_CRON = ["2026-12-01 10:00 issue-watch: ok", "plain text", ""]


def test_a_clean_fixture_passes_with_exact_counts():
    verdict = cycle.shadow_acceptance(CLEAN_AUDIT, CLEAN_CRON)
    assert verdict.result == "pass"
    assert verdict.codes == ()
    assert verdict.coverage == {
        "audit_lines": 4,
        "cycle_lines": 3,
        "dry_run_cycle_lines": 2,
        "cron_lines": 3,
        "cron_fallback_lines": 0,
        "cron_other_lines": 3,
    }
    assert verdict.mismatches == {"unknown_reason": 0, "stderr_fallback": 0}


@pytest.mark.parametrize("reason", ["made_up_reason", None, 5, ["not_approved"]])
def test_a_cycle_line_with_an_unnamed_reason_fails(reason):
    lines = [_cycle("not_approved"), _cycle(reason)]
    verdict = cycle.shadow_acceptance(lines, CLEAN_CRON)
    assert verdict.result == "fail"
    assert verdict.codes == ("unknown_reason",)
    assert verdict.mismatches["unknown_reason"] == 1


def test_a_stderr_fallback_line_in_the_cron_log_fails():
    verdict = cycle.shadow_acceptance(CLEAN_AUDIT, ["ok", _fallback(), "ok"])
    assert verdict.result == "fail"
    assert verdict.codes == ("stderr_fallback_seen",)
    assert verdict.coverage["cron_fallback_lines"] == 1
    assert verdict.coverage["cron_other_lines"] == 2
    assert verdict.mismatches["stderr_fallback"] == 1


@pytest.mark.parametrize(
    "text",
    [
        json.dumps({"kind": "cycle", "ts": "t", "host": "h", "exit": 2}),  # a key short
        _fallback(extra="x"),  # a key more
        json.dumps(["kind", "ts", "host", "exit", "reason"]),  # not an object
        '{"kind": "cycle", "ts": "t", "host"',  # torn
        "[" * 20_000 + "]" * 20_000,  # too deep to parse
        "",
    ],
)
def test_other_cron_lines_are_not_stderr_fallbacks(text):
    verdict = cycle.shadow_acceptance(CLEAN_AUDIT, [text])
    assert verdict.result == "pass"
    assert verdict.coverage["cron_other_lines"] == 1


@pytest.mark.parametrize(
    ("lines", "cron", "complete", "code"),
    [
        (CLEAN_AUDIT, None, True, "no_cron_log"),
        ([], CLEAN_CRON, True, "empty_selection"),
        (
            [{"kind": "decision", "reason": "x", "dry_run": True}],
            [],
            True,
            "empty_selection",
        ),
        (CLEAN_AUDIT, CLEAN_CRON, False, "truncated_coverage"),
    ],
    ids=["no-cron-log", "empty-selection", "no-cycle-line", "truncated"],
)
def test_missing_evidence_is_inconclusive_and_never_a_pass(lines, cron, complete, code):
    verdict = cycle.shadow_acceptance(lines, cron, complete=complete)
    assert verdict.result == "inconclusive"
    assert verdict.codes == (code,)


def test_an_empty_cron_log_is_not_a_missing_one():
    assert cycle.shadow_acceptance(CLEAN_AUDIT, []).result == "pass"


def test_a_fail_outranks_every_inconclusive():
    verdict = cycle.shadow_acceptance([_cycle("made_up_reason")], None, complete=False)
    assert verdict.result == "fail"
    assert verdict.codes == ("unknown_reason", "no_cron_log", "truncated_coverage")


def test_every_code_comes_from_the_closed_list():
    assert cycle.SHADOW_CODES == (
        "unknown_reason",
        "stderr_fallback_seen",
        "no_cron_log",
        "empty_selection",
        "truncated_coverage",
    )
    verdict = cycle.shadow_acceptance([], None, complete=False)
    assert set(verdict.codes) <= set(cycle.SHADOW_CODES)


def test_planted_text_never_reaches_the_verdict():  # AC-17
    audit_lines = [
        _cycle("not_approved", title="PLANTED-TITLE", body="PLANTED-BODY"),
        _cycle("made_up_reason", title="PLANTED-TITLE"),
    ]
    cron = [
        "PLANTED-CRON-TEXT",
        _fallback(host="PLANTED-STDERR-HOST", reason="PLANTED-STDERR-REASON"),
    ]
    verdict = cycle.shadow_acceptance(audit_lines, cron)
    assert verdict.result == "fail"
    shown = repr(verdict)
    for secret in PLANTED:
        assert secret not in shown


def test_dry_run_cycle_lines_count_and_do_not_change_a_pass():
    lines = [_cycle("not_approved", dry_run=True) for _ in range(5)]
    verdict = cycle.shadow_acceptance(lines, CLEAN_CRON)
    assert verdict.result == "pass"
    assert verdict.coverage["cycle_lines"] == 5
    assert verdict.coverage["dry_run_cycle_lines"] == 5


def test_non_dict_lines_are_ignored_and_input_is_read_once():
    mixed = ["text", None, 5, _cycle("not_approved")]
    verdict = cycle.shadow_acceptance(iter(mixed), iter(CLEAN_CRON))
    assert verdict.result == "pass"
    assert verdict.coverage["audit_lines"] == 1
    assert verdict.coverage["cron_lines"] == 3


def test_a_dry_run_string_is_not_counted_as_a_dry_run():
    verdict = cycle.shadow_acceptance([_cycle("not_approved", dry_run="true")], [])
    assert verdict.coverage["dry_run_cycle_lines"] == 0


# -- issue 819: the W11 reasons a shadow run may now see ----------------------------

_RETRY_WRITTEN = (
    "retry_started",
    "retry_launched",
    "retry_unknown",
    "retry_refused",
    "retry_protocol_fault",
    "retry_spawn_error",
    "retry_not_attempted",
    "retry_due",  # the dry-run decision of a replay
    "retry_stage_changed",
    "implement_move_not_newer",
)


@pytest.mark.parametrize("reason", _RETRY_WRITTEN)
def test_every_retry_reason_the_pass_writes_is_a_named_reason(reason):
    verdict = cycle.shadow_acceptance([_cycle(reason)], CLEAN_CRON)
    assert verdict.result == "pass"
    assert verdict.mismatches["unknown_reason"] == 0


@pytest.mark.parametrize("reason", ["retry_no_prompt", "retry_id_unusable"])
def test_a_status_only_retry_reason_is_never_a_written_reason(reason):
    """These two are shown by ``status`` only; one in the audit log is a defect."""
    verdict = cycle.shadow_acceptance([_cycle(reason)], CLEAN_CRON)
    assert verdict.result == "fail" and verdict.codes == ("unknown_reason",)
