"""Loop-guard fence-post tests (spec FR-6.3 / INV-001, AC-6) — the P0 surface.

T-620..T-629 the fence-post matrix; **T-626-OFF-BY-ONE** the canonical off-by-one
(`round_counter == 2` not 3 at `max_rounds=2`, and 2 reviewed pushes plus the final Medium one);
T-VANISHED-MONO monotonicity (a counted re-review that vanishes does NOT decrement).
The gate uses `>=` semantics (INV-5). This is the single most important behavioral
test — the spec's named P0 defect.
"""

from __future__ import annotations

import pytest

from superclaude.pr_submit import fsm, loop_guard
from superclaude.pr_submit.fsm import RunConfig, run_skill, should_retrigger
from superclaude.pr_submit.loop_guard import RoundCounter, should_halt, user_label
from superclaude.pr_submit.models import Finding, MonitorState


def _f(line: int) -> Finding:
    return Finding(
        path="src/a.py",
        line=line,
        body=f"bug{line}",
        in_diff=True,
        verification_status="verified",
        comment_id=1000 + line,
    )


def _run(max_rounds: int, residual_cycles: int):
    """Drive run_skill with `residual_cycles` re-reviews that each still carry a finding."""
    rereview = [[_f(100 + i)] for i in range(residual_cycles)]
    return run_skill(
        RunConfig(
            monitor_ordinal=3,
            max_rounds=max_rounds,
            findings=[_f(1)],
            rereview_findings=rereview,
        )
    )


@pytest.mark.loop_guard
@pytest.mark.p0
def test_t626_off_by_one_canonical(load_fixture):
    """T-626-OFF-BY-ONE: at max_rounds=2 with ≥3 residual re-reviews → counter==2, 2 reviewed pushes.

    Scenario mirrors round-sequence-residual-x3.json: three successive re-reviews
    each still carrying a residual finding. The `>=` gate fires at counter==2, so the
    third fix cycle never opens: counter exactly 2 (never 3). The residual is Medium,
    so the one final fix adds a third push outside the counter.
    """
    result = _run(
        max_rounds=2, residual_cycles=2
    )  # cycle0 + 2 residual re-reviews = 3 cycles
    assert result.round_counter == 2  # NOT 3 — the canonical off-by-one
    assert result.push_count == 3  # N reviewed pushes plus the final Medium push
    assert result.state == MonitorState.HALT_MAX_ROUNDS
    assert result.summary_posted is True

    # Parity: the dedicated fixture's expected block matches the computed result
    # (guards drift between the inline scenario and round-sequence-residual-x3.json).
    fixture = load_fixture("round-sequence-residual-x3.json")
    assert fixture["expected"]["round_counter"] == result.round_counter == 2
    assert fixture["expected"]["push_count"] == result.push_count == 3


@pytest.mark.loop_guard
@pytest.mark.p0
@pytest.mark.parametrize(
    "max_rounds,residual,exp_counter,exp_pushes",
    [
        (
            1,
            3,
            1,
            2,
        ),  # fence-post: max_rounds=1 with residuals → 1 push + final, counter==1
        (
            2,
            0,
            1,
            1,
        ),  # fence-post: clean fix before budget → 1 push then clean, counter==1
        (
            2,
            1,
            2,
            2,
        ),  # fence-post: max_rounds=2, one residual → exactly 2 pushes, counter==2
        (
            2,
            5,
            2,
            3,
        ),  # fence-post: max_rounds=2 with excess residuals → 2 pushes + final
        (
            3,
            5,
            3,
            4,
        ),  # fence-post: max_rounds=3 with excess residuals → 3 pushes + final
        (
            5,
            9,
            5,
            6,
        ),  # fence-post: explicit max_rounds=5 → 5 pushes + final, counter==5
        (
            6,
            9,
            6,
            7,
        ),  # fence-post: hard cap max_rounds=6 → 6 pushes + final, counter==6
    ],
)
def test_t620_629_fence_post_matrix(max_rounds, residual, exp_counter, exp_pushes):
    """T-620..T-629: the fence-post matrix — N reviewed pushes, counter==N, one final at most."""
    result = _run(max_rounds=max_rounds, residual_cycles=residual)
    assert result.round_counter == exp_counter
    assert result.push_count == exp_pushes


@pytest.mark.loop_guard
@pytest.mark.p0
def test_default_budget_is_four_rounds():
    """Issue 1102: with no explicit budget, excess residuals stop at 4 rounds and 4 reviewed pushes."""
    rereview = [[_f(100 + i)] for i in range(9)]
    result = run_skill(
        RunConfig(monitor_ordinal=3, findings=[_f(1)], rereview_findings=rereview)
    )
    assert result.round_counter == 4
    assert result.push_count == 5  # four rounds plus the final Medium push
    assert result.state == MonitorState.HALT_MAX_ROUNDS


@pytest.mark.loop_guard
def test_default_budget_clean_before_budget_is_spent():
    """Issue 1102: findings that clear on the third cycle end clean under the default budget."""
    rereview = [[_f(100)], [_f(101)]]  # two residual re-reviews, then a clean one
    result = run_skill(
        RunConfig(monitor_ordinal=3, findings=[_f(1)], rereview_findings=rereview)
    )
    assert result.push_count == 3
    assert result.round_counter == 3 < loop_guard.DEFAULT_MAX_ROUNDS
    assert result.state == MonitorState.TERMINAL_CLEAN


def test_round_budget_constants_agree_between_fsm_and_loop_guard():
    """The two independently declared copies of the budget constants cannot drift."""
    assert loop_guard.DEFAULT_MAX_ROUNDS == fsm.DEFAULT_MAX_ROUNDS
    assert loop_guard.HARD_CAP_MAX_ROUNDS == fsm.HARD_CAP_MAX_ROUNDS


@pytest.mark.loop_guard
def test_gate_uses_ge_not_gt():
    """INV-5: the HALT gate uses `>=` (fires AT max_rounds), never `>`."""
    assert should_halt(2, 2) is True  # >= fires at equality
    assert should_halt(1, 2) is False
    assert should_halt(3, 2) is True
    assert user_label(0) == 1  # user-facing label = counter + 1


@pytest.mark.loop_guard
@pytest.mark.p0
def test_t_vanished_mono_irrevocable():
    """T-VANISHED-MONO: a counted re-review that later vanishes does NOT decrement (INV-4)."""
    rc = RoundCounter(max_rounds=2)
    rc.on_rereview(review_observed=True, sha_attributed_to_our_push=True)
    rc.on_rereview(review_observed=True, sha_attributed_to_our_push=True)
    assert rc.value == 2
    rc.vanished_rereview()  # the re-review vanished
    assert rc.value == 2  # monotonic — no decrement
    # A non-attributed re-review never increments in the first place.
    assert (
        rc.on_rereview(review_observed=True, sha_attributed_to_our_push=False) is False
    )
    assert rc.value == 2


# --- V1.1 INV-R1/R3 + deferred increment + fallback cap-1 (addendum §5) -------
# These ADD to the file; the INV-001 fence-post tests above are LEFT UNCHANGED and
# still pass — guarding the verbatim INV-001 preservation.


@pytest.mark.inv
def test_deferred_increment_gated_on_attributed():
    """The relocated increment is gated on `"attributed"`, NOT optimistic: a push whose
    re-trigger poll times out does NOT advance `round_counter` (contrast the legacy
    optimistic tick). Reuses the scenario shape of
    ``rereview-then-decline.json``."""
    # timeout outcome → push happens, but no tick.
    timed_out = run_skill(
        RunConfig(
            monitor_ordinal=3,
            max_rounds=2,
            findings=[_f(1)],
            rereview_outcome=["timeout"],
        )
    )
    assert timed_out.push_count == 1 and timed_out.round_counter == 0
    # attributed outcome → tick.
    attributed = run_skill(
        RunConfig(
            monitor_ordinal=3,
            max_rounds=2,
            findings=[_f(1)],
            rereview_outcome=["attributed"],
        )
    )
    assert attributed.push_count == 1 and attributed.round_counter == 1


@pytest.mark.inv
def test_inv_r1_rereview_request_count_monotone_and_bounded():
    """INV-R1: `rereview_request_count` is monotone and `<= max_rounds`."""
    result = run_skill(
        RunConfig(
            monitor_ordinal=3,
            max_rounds=2,
            findings=[_f(1)],
            rereview_findings=[[_f(2)], [_f(3)], [_f(4)]],
        )
    )
    assert result.rereview_request_count <= 2  # <= max_rounds
    # One re-trigger per reviewed push; the final Medium push requests none.
    assert result.rereview_request_count == result.push_count - 1


@pytest.mark.inv
def test_inv_r3_clamp_monotone_and_counters_independent():
    """INV-R3: the fallback clamp is monotone non-increasing and the two counters
    (`round_counter`, `fallback_round_counter`) are INDEPENDENT — advancing one never
    moves the other."""
    result = run_skill(
        RunConfig(
            monitor_ordinal=3,
            max_rounds=5,
            findings=[_f(1)],
            rereview_findings=[[_f(2)]],
            rereview_outcome=["attributed", "declined"],
            fallback_findings=[_f(9)],
        )
    )
    # round_counter advanced once (the attributed Augment round) then FROZE.
    assert result.round_counter == 1
    # the fallback advanced only its own counter, and clamped the budget to 1.
    assert result.fallback_round_counter == 1
    assert result.effective_max_rounds == 1  # monotone clamp, 5 → 1


@pytest.mark.inv
def test_fallback_round_counter_cap_one():
    """The fallback counter is capped at 1: `should_halt(fallback_round_counter, 1)` halts
    after one fallback cycle (no second fallback remediation)."""
    assert should_halt(0, 1) is False  # the one fallback cycle may open
    assert should_halt(1, 1) is True  # ...and is the last (cap-1, >= gate)
    # End-to-end: the fallback never runs more than one remediation cycle.
    result = run_skill(
        RunConfig(
            monitor_ordinal=3,
            max_rounds=2,
            review_state="declined",
            fallback_findings=[_f(9)],
        )
    )
    assert result.fallback_round_counter == 1


@pytest.mark.loop_guard
@pytest.mark.parametrize("max_rounds", [1, 2, 5])
def test_should_retrigger_zero_edit_pair(max_rounds):
    """Issue #305 (P2, QA-3b): only a Tier 2 merge cycle re-triggers with zero edits.

    A zero-edit fix cycle never re-triggers, so `run_skill` (fix cycles only) keeps
    `rereview_request_count == 0` when nothing was applied.
    """
    assert should_retrigger(0, "merge") is True
    for kind in ("fix", None, "sync", "ci"):
        assert should_retrigger(0, kind) is False
    assert should_retrigger(1) is True
    # run_skill zero-edit rows: a verified finding outside the diff applies nothing
    # (the finding-ungroundable.json shape, T-ZERO-EDIT-NO-PUSH).
    ungroundable = Finding(
        path="src/legacy/helper.py",
        line=5,
        body="no applicable edit",
        in_diff=False,
        verification_status="verified",
        comment_id=4242,
    )
    result = run_skill(
        RunConfig(monitor_ordinal=3, max_rounds=max_rounds, findings=[ungroundable])
    )
    assert result.applied_edits == 0
    assert result.push_count == 0
    assert result.rereview_request_count == 0


# --- The one final Medium-only fix after the cap (issue 2103) ----------------


def _m(line: int, path: str = "src/a.py", severity: str | None = None, **kw) -> Finding:
    return Finding(
        path=path,
        line=line,
        body=f"bug{line}{path}",
        verification_status="verified",
        comment_id=2000 + line,
        severity_hint=severity,
        **kw,
    )


def _capped(residual: list[Finding], **kw):
    """One reviewed round, then ``residual`` arrives at the cap."""
    pushes, retriggers, resolved = [], [], []
    config = dict(
        monitor_ordinal=3,
        max_rounds=1,
        findings=[_m(1)],
        rereview_findings=[residual],
        do_push=lambda **_: pushes.append(1),
        do_retrigger=lambda **_: retriggers.append(1),
        do_resolve=lambda **k: resolved.append(k["findings"]),
    )
    config.update(kw)
    return run_skill(RunConfig(**config)), pushes, retriggers, resolved


@pytest.mark.loop_guard
def test_final_fix_is_one_push_with_no_rereview_and_no_tick():
    result, pushes, retriggers, resolved = _capped(
        [], rereview_findings=[[_m(2), _m(3, severity="low")], [_m(9)]]
    )
    assert result.state == MonitorState.HALT_MAX_ROUNDS
    assert (len(pushes), len(retriggers), len(resolved)) == (2, 1, 2)
    assert result.round_counter == 1
    assert result.final_fix_findings == ["src/a.py:2"]  # the second set never runs


@pytest.mark.loop_guard
@pytest.mark.parametrize(
    "residual",
    [
        [_m(2, severity="high")],
        [_m(2, severity="critical")],
        [_m(2), _m(3, severity="high")],
        [_m(2, category="security")],
    ],
)
def test_high_or_critical_left_halts_without_a_final_push(residual):
    result, pushes, _, _ = _capped(residual)
    assert result.state == MonitorState.HALT_MAX_ROUNDS
    assert len(pushes) == 1
    assert result.final_fix_findings == []


@pytest.mark.loop_guard
@pytest.mark.parametrize(
    "kwargs",
    [
        {"final_fix_used": True},
        {"max_rounds": 0, "findings": [_m(2)], "rereview_findings": []},
        {"monitor_ordinal": 2},
        {"verify": lambda f: f.line == 1},
    ],
)
def test_final_fix_refusals_push_nothing_extra(kwargs):
    result, _, _, _ = _capped([_m(2)], **kwargs)
    assert result.final_fix_findings == []
    assert result.push_count <= 1


def test_final_fix_refused_after_the_fallback_and_below_level_3():
    ask = dict(monitor_ordinal=3, max_rounds=1, used=False, verify=lambda f: True)
    assert fsm.final_fix_findings([_m(2)], fallback_engaged=False, **ask)
    assert not fsm.final_fix_findings([_m(2)], fallback_engaged=True, **ask)
    ask["monitor_ordinal"] = 2
    assert not fsm.final_fix_findings([_m(2)], fallback_engaged=False, **ask)


def test_human_decision_at_the_cap_halts_for_a_human():
    result, pushes, _, _ = _capped([_m(2, needs_human_decision=True)])
    assert result.state == MonitorState.HALT_HUMAN
    assert len(pushes) == 1


def test_one_edit_closes_the_whole_duplicate_group_and_unedited_stays_open():
    edited = []

    def apply_edits(group):
        edited.append(group)
        return 1 if group[0].line in (1, 2) else 0

    twin = _m(2)
    twin.body, twin.reviewer = "same defect", "codex"
    result, _, _, resolved = _capped([_m(2), twin, _m(5)], apply_edits=apply_edits)
    assert result.final_fix_findings == ["src/a.py:2", "src/a.py:2"]
    assert [f.line for f in resolved[-1]] == [2, 2]


@pytest.mark.parametrize("severity,final", [(None, True), ("high", False)])
def test_a_cut_short_last_round_becomes_the_final_fix(severity, final):
    second = [_m(2, "src/b.py"), _m(3, "src/c.py", severity)]
    result, pushes, retriggers, _ = _capped(second, max_rounds=2)
    assert len(pushes) == 2
    assert len(retriggers) == (1 if final else 2)
    assert bool(result.final_fix_findings) is final
    if final:
        assert result.state == MonitorState.HALT_MAX_ROUNDS
        assert result.round_counter == 1


def test_final_fix_report_names_the_fixes_and_the_review_state():
    report = fsm.final_fix_report(["src/a.py:2"], ["src/b.py:3"], "no")
    assert "src/a.py:2" in report and "src/b.py:3" in report
    assert "No re-review was requested" in report
    assert "No reviewer read that push" in report
    assert "did read" in fsm.final_fix_report(["src/a.py:2"], final_head_reviewed="yes")
    assert "unknown" in fsm.final_fix_report(["src/a.py:2"])
    assert fsm.final_fix_report([]) == ""
