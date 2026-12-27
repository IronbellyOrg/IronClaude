"""Unit tests for ``contract.derive_verdict`` -- the §6 verdict/exit matrix.

Calls ``derive_verdict`` directly against the fixture contracts and asserts the
exact ``Verdict`` and its ``.exit_code`` (==0/10/11/2, never just !=0), covering
the first-match-wins ordering blocked -> degraded -> halted -> pass.
"""

from __future__ import annotations

import pytest
import yaml

from superclaude.cli.reflect.contract import derive_verdict
from superclaude.cli.reflect.models import Verdict

from .conftest import FIXTURES_DIR


def _load(name: str) -> dict:
    return yaml.safe_load((FIXTURES_DIR / name).read_text(encoding="utf-8"))


def test_pass_full_tier2() -> None:
    """A clean full non-degraded Tier-2 contract -> pass / exit 0."""
    result = derive_verdict(
        _load("pass.yaml"), expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_pass_no_t2_fallback_fixture_matches_existing_pass_verdict() -> None:
    """A null fallback block is additive-only and preserves PASS / exit 0."""
    baseline = derive_verdict(
        _load("pass.yaml"), expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    with_null_fallback = derive_verdict(
        _load("pass_no_t2_fallback.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )

    assert with_null_fallback.verdict is baseline.verdict
    assert with_null_fallback.verdict.exit_code == baseline.verdict.exit_code
    assert with_null_fallback.reason == baseline.reason


def test_pass_with_t2_fallback_fixture_still_passes() -> None:
    """A PRESENT (populated) additive ``t2_fallback`` block preserves PASS / exit 0.

    The ``pass_with_t2_fallback.yaml`` fixture carries a fully-populated
    ``t2_fallback`` metadata block (engaged, certified_with_fallback, a 4-entry
    attempt ledger). Because the block is additive telemetry the verdict gate never
    reads, the contract must still route PASS / exit 0 -- proving the fallback
    metadata is verdict-inert even when populated (not just when null)."""
    result = derive_verdict(
        _load("pass_with_t2_fallback.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_degraded_tier1_first_match_precedes_single_reviewer_fallback() -> None:
    """F6: expected T2 but Tier 1 returns degraded-tier1 before T10."""
    contract = _load("degraded_tier1.yaml")
    contract["merge_method"] = "single-reviewer-fallback"

    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )

    assert contract["merge_method"] == "single-reviewer-fallback"
    assert result.verdict is Verdict.DEGRADED
    assert result.verdict.exit_code == 11
    assert result.reason == "degraded-tier1"


def test_halted_regression() -> None:
    """status partial + regression -> halted / exit 10."""
    result = derive_verdict(
        _load("halted_regression.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.HALTED
    assert result.verdict.exit_code == 10


def test_degraded_expected_t2_ran_t1() -> None:
    """status success but tier_reached 1 while expecting 2 -> degraded / 11."""
    result = derive_verdict(
        _load("degraded_tier1.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.DEGRADED
    assert result.verdict.exit_code == 11


def test_single_vendor_degraded_without_flag() -> None:
    """single vendor -> degraded / 11 when --allow-single-vendor is NOT set."""
    result = derive_verdict(
        _load("degraded_single_vendor.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.DEGRADED
    assert result.verdict.exit_code == 11


def test_single_vendor_pass_with_flag() -> None:
    """single vendor -> pass / 0 when --allow-single-vendor IS set."""
    result = derive_verdict(
        _load("degraded_single_vendor.yaml"),
        expected_tier=2,
        allow_single_vendor=True,
        child_rc=0,
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_blocked_missing_contract() -> None:
    """No contract (None) -> blocked / exit 2."""
    result = derive_verdict(
        None, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2


def test_blocked_timeout() -> None:
    """child rc 124 -> blocked (timeout) / exit 2, even with a usable contract."""
    result = derive_verdict(
        _load("pass.yaml"), expected_tier=2, allow_single_vendor=False, child_rc=124
    )
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2
    assert result.reason == "timeout"


def test_blocked_child_crash_no_contract() -> None:
    """Non-zero, non-124 rc with no usable contract -> blocked / exit 2."""
    result = derive_verdict(
        None, expected_tier=2, allow_single_vendor=False, child_rc=1
    )
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2


def test_blocked_unknown_major_version() -> None:
    """contract_version 2.0.0 -> blocked (fail-loud) / exit 2."""
    result = derive_verdict(
        _load("blocked_unknown_major.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2


def test_tolerant_unknown_field_1x() -> None:
    """1.9.0 + an unknown top-level field still maps to pass / 0 (NFR-8)."""
    result = derive_verdict(
        _load("tolerant_unknown_field.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_verification_skip_exemption_not_degraded() -> None:
    """verification_ran False with an exempted skip reason must NOT degrade."""
    contract = _load("pass.yaml")
    contract["verification_ran"] = False
    contract["verification_skip_reason"] = "read-only-project"
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_verification_not_run_unexempted_is_degraded() -> None:
    """verification_ran False with no exemption -> degraded / 11 (control)."""
    contract = _load("pass.yaml")
    contract["verification_ran"] = False
    contract["verification_skip_reason"] = None
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.DEGRADED
    assert result.verdict.exit_code == 11


def test_extrapolated_citations_do_not_gate() -> None:
    """citations_dropped_extrapolated > 0 (sample 0) must NOT degrade."""
    contract = _load("pass.yaml")
    contract["citations_dropped"] = 0
    contract["citations_dropped_extrapolated"] = 12
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_benign_degraded_component_does_not_over_halt() -> None:
    """A benign fail-open token must NOT route to degraded (exact membership)."""
    contract = _load("pass.yaml")
    contract["degraded_components"] = [
        "search_deps:lsp_unindexed",
        "neighbour-search:auggie_unavailable",
    ]
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_nonzero_child_exit_with_present_success_contract_blocks() -> None:
    """F0: a non-zero, non-124 child rc vetoes a PRESENT success contract.

    Pre-fix, ``child_rc=1`` + ``pass.yaml`` reached PASS (the fail-closed hole).
    Post-fix it routes BLOCKED / exit 2 / reason ``child-crash`` BEFORE the
    contract's success fields are trusted; the 124 timeout case remains a
    distinct labelled subset (proven by the companion assertion).
    """
    result = derive_verdict(
        _load("pass.yaml"), expected_tier=2, allow_single_vendor=False, child_rc=1
    )
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2
    assert result.reason == "child-crash"

    # Companion: rc 124 with the SAME contract is still timeout (a subset).
    timeout = derive_verdict(
        _load("pass.yaml"), expected_tier=2, allow_single_vendor=False, child_rc=124
    )
    assert timeout.verdict is Verdict.BLOCKED
    assert timeout.verdict.exit_code == 2
    assert timeout.reason == "timeout"


def test_malformed_truthy_load_bearing_boolean_blocks() -> None:
    """F2: a PRESENT load-bearing boolean that is truthy-but-not-bool BLOCKS.

    ``regression_present: "true"`` (str) and ``needs_human_decision: 1`` (int)
    are truthy but NOT ``is True``, so pre-fix they bypassed the halt triggers
    and a success contract leaked to PASS. Post-fix they route BLOCKED / exit 2
    / reason ``malformed-contract-boolean``. The control proves valid contracts
    are NOT over-blocked.
    """
    str_contract = _load("pass.yaml")
    str_contract["regression_present"] = "true"
    str_result = derive_verdict(
        str_contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert str_result.verdict is Verdict.BLOCKED
    assert str_result.verdict.exit_code == 2
    assert str_result.reason == "malformed-contract-boolean"

    int_contract = _load("pass.yaml")
    int_contract["needs_human_decision"] = 1
    int_result = derive_verdict(
        int_contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert int_result.verdict is Verdict.BLOCKED
    assert int_result.verdict.exit_code == 2
    assert int_result.reason == "malformed-contract-boolean"

    # Control: a proper-bool / absent-field contract still passes (no over-block).
    control = derive_verdict(
        _load("pass.yaml"), expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert control.verdict is Verdict.PASS
    assert control.verdict.exit_code == 0


def test_status_failed_halts_with_status_failed_reason() -> None:
    """F5: a ``status: failed`` contract halts with reason ``status-failed``.

    The exit code was already correct (10, halted); pre-fix the reason slug was
    the misleading ``tier-mismatch``. The fix is reason-slug-only.
    """
    contract = _load("pass.yaml")
    contract["status"] = "failed"
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.HALTED
    assert result.verdict.exit_code == 10
    assert result.reason == "status-failed"


def test_reachability_1_7_0_additive_fields_tolerated() -> None:
    """FR-RH1 R4/R7: a 1.7.0 contract carrying only the canonical R7 reachability block
    (gate ran, all clean) is tolerated by the consumer -> pass / 0."""
    result = derive_verdict(
        _load("reachability_1_7_0_gate_ran.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_reachability_no_reachability_skip_is_telemetry_only() -> None:
    """FR-RH1 R2: --no-reachability skip is telemetry-only -> pass / 0 (no degrade/halt)."""
    contract = _load("reachability_skip_no_reachability.yaml")
    assert contract["reachability_gate_ran"] is False
    assert contract["reachability_skip_reason"] == "--no-reachability"
    assert contract["reachability_ledger_path"] is None
    assert contract["needs_human_decision"] is False
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_reachability_spec_absent_skip_is_telemetry_only() -> None:
    """FR-RH1 R3: spec-and-tasklist-absent skip is telemetry-only -> pass / 0."""
    contract = _load("reachability_skip_spec_absent.yaml")
    assert contract["reachability_skip_reason"] == "spec-and-tasklist-absent"
    assert contract["reachability_gate_ran"] is False
    assert contract["needs_human_decision"] is False
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_reachability_semantic_fallback_advisory_does_not_gate() -> None:
    """FR-RH1 R9: semantic fallback without an explicit durable_sink:/@sink annotation is
    advisory-only -> does not route to DEGRADED/HALTED and does not increment unproven."""
    contract = _load("reachability_semantic_fallback_advisory.yaml")
    assert contract["reachability_unproven"] == 0
    assert contract["needs_human_decision"] is False
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_reachability_proxy_oracle_unproven_is_not_regression_but_halts() -> None:
    """FR-RH1 R1: proxy/oracle-only evidence (no real boot) can NEVER green a real-boot
    Regression. The unproven Grounding Gap halts for human decision (exit 10) while
    regression_present stays false and reachability_unreachable stays 0."""
    contract = _load("reachability_proxy_oracle_unproven.yaml")
    assert contract["reachability_unproven"] == 1
    assert contract["reachability_unreachable"] == 0
    assert contract["reachability_real_boot_ran"] is False
    assert contract["regression_present"] is False
    assert contract["needs_human_decision"] is True
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.HALTED
    assert result.verdict.exit_code == 10


def test_reachability_unwired_surface_real_boot_is_regression_not_degrade() -> None:
    """R5 §5.3 falsifier: an annotated contracted sink unobserved by a REAL boot
    (real_boot_ran true, unreachable>=1) resolves to Regression -> HALTED/10,
    NOT a degrade-only pass and NOT a clean pass. Together with the proxy-oracle
    unproven test this forms the complete B-vs-C discriminator: proxy-only ->
    unproven/HALT (not regression); real-boot-unobserved -> Regression/HALT."""
    contract = _load("reachability_unwired_surface_regression.yaml")
    assert contract["reachability_real_boot_ran"] is True
    assert contract["reachability_unreachable"] >= 1
    assert contract["regression_present"] is True
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.HALTED
    assert result.verdict.exit_code == 10


def test_adversarial_subrun_status_partial_degrades() -> None:
    """P0 DEGRADE trigger 5 (R-002 D-C2 item 5a): an adversarial ``partial`` sub-status
    at tier 2 with all-zero deviations degrades -> DEGRADED/11 via
    ``degraded-subrun-partial``. The gate keys on the adversarial child's status
    verbatim (not the worst-of telemetry). Pre-fix the field is ignored so
    ``derive_verdict`` returns PASS/0 (RED-by-wrong-verdict)."""
    contract = _load("pass.yaml")
    contract["adversarial_subrun_status"] = "partial"
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.DEGRADED
    assert result.verdict.exit_code == 11
    assert result.reason == "degraded-subrun-partial"


def test_adversarial_subrun_status_absent_still_passes() -> None:
    """Regression / over-degrade guard (NOT a falsifier -- PASSES pre- and post-fix):
    a clean or legacy contract with no ``adversarial_subrun_status`` (or an explicit
    ``success``) must stay PASS/0, proving trigger 5 never fires on a clean or legacy
    contract (fields read via ``.get()`` per R-002 D-C2 backward-compat)."""
    # Absent field (legacy fixture): no trigger.
    contract = _load("pass.yaml")
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0

    # Explicit success: still PASS.
    contract2 = _load("pass.yaml")
    contract2["adversarial_subrun_status"] = "success"
    result2 = derive_verdict(
        contract2, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result2.verdict is Verdict.PASS
    assert result2.verdict.exit_code == 0


def test_low_convergence_tier2_degrades() -> None:
    """P0 DEGRADE trigger 6 (R-002 D-C2 item 5b): a present-but-low adversarial
    convergence score at tier 2 (the incident 0.75 < 0.80) degrades -> DEGRADED/11
    via ``low-convergence``. Pre-fix only a NULL convergence degrades, so a present
    0.75 returns PASS/0 (RED-by-wrong-verdict)."""
    contract = _load("pass.yaml")
    contract["adversarial_convergence_score"] = 0.75
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.DEGRADED
    assert result.verdict.exit_code == 11
    assert result.reason == "low-convergence"


def test_convergence_at_or_above_threshold_passes() -> None:
    """Regression guard (NOT a falsifier -- PASSES pre- and post-fix): a healthy
    adversarial convergence score at/above the 0.80 threshold must NOT degrade, so
    trigger 6 is proven to fire only below threshold (R-002 D-C2: ``< 0.80``)."""
    contract = _load("pass.yaml")
    contract["adversarial_convergence_score"] = 0.86
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0


def test_nonfinite_convergence_tier2_degrades() -> None:
    """Augment PR #213 hardening: a non-finite adversarial convergence (NaN/Inf) at
    tier 2 must DEGRADE. ``float('nan')`` does not raise and ``nan < 0.80`` is False,
    and a NaN is not ``None``, so without the ``isfinite`` guard it would bypass BOTH
    the null-convergence and low-convergence triggers and wrongly stay PASS-eligible
    (the exact silent-PASS class this fix closes)."""
    # Non-finite (NaN/Inf) AND present-but-unparseable ("abc") all degrade.
    for bad in (float("nan"), float("inf"), "not-a-number", "NaN"):
        contract = _load("pass.yaml")
        contract["adversarial_convergence_score"] = bad
        result = derive_verdict(
            contract, expected_tier=2, allow_single_vendor=False, child_rc=0
        )
        assert result.verdict is Verdict.DEGRADED, f"{bad!r} should degrade"
        assert result.verdict.exit_code == 11
        assert result.reason == "low-convergence"


def test_promoting_drops_verification_exemption() -> None:
    """P1 promote-tightening (R-002 D-C1, CORRECTED): under promote, the verification
    exemption drops ONLY {tool-unavailable, read-only-project} -- the honest
    ``no-verification-stage`` slug STAYS exempt even under promote (the deliberate
    non-brick that keeps the POST gate usable).

    Block A pins the FIRST dropped slug (``tool-unavailable``), Block B the deliberate
    non-brick (``no-verification-stage`` stays exempt), and Block C pins the SECOND
    dropped slug (``read-only-project``) so a regression removing it from the
    promote-subtraction literal in contract.py is caught.

    All blocks share the SAME pre-fix RED-by-error: ``derive_verdict`` does not yet
    accept ``promoting`` (TypeError: unexpected keyword argument 'promoting')."""
    # Block A (MAIN RED -- the DROPPED branch): an unverified promoting audit carrying
    # the incident's actual skip reason ``tool-unavailable`` is NOT exempt -> DEGRADED/11.
    contract = _load("pass.yaml")
    contract["verification_ran"] = False
    contract["verification_skip_reason"] = "tool-unavailable"
    result = derive_verdict(
        contract,
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
        promoting=True,
    )
    assert result.verdict is Verdict.DEGRADED
    assert result.verdict.exit_code == 11

    # Block B (deliberate NON-BRICK PASS): the honest ensemble slug stays exempt even
    # under promote -- this keeps the task's own --promote --depth deep POST gate from
    # self-bricking (the ensemble has no verification stage).
    contract["verification_skip_reason"] = "no-verification-stage"
    result_b = derive_verdict(
        contract,
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
        promoting=True,
    )
    assert result_b.verdict is Verdict.PASS
    assert result_b.verdict.exit_code == 0

    # Block C (SECOND DROPPED branch): an unverified promoting audit carrying the OTHER
    # dropped skip reason ``read-only-project`` is NOT exempt under promote -> DEGRADED/11.
    # This pins the second literal in the promote-subtraction set so a regression removing
    # ``read-only-project`` from contract.py would be caught.
    contract["verification_ran"] = False
    contract["verification_skip_reason"] = "read-only-project"
    result_c = derive_verdict(
        contract,
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
        promoting=True,
    )
    assert result_c.verdict is Verdict.DEGRADED
    assert result_c.verdict.exit_code == 11


def test_not_promoting_preserves_verification_exemption() -> None:
    """Promote-scoping guard (labeled): advisory/stub NON-promote runs preserve the
    verification exemption for BOTH ``no-verification-stage`` AND the incident's real
    ``tool-unavailable`` skip reason -> PASS/0. Proves the un-exemption is promote-
    SCOPED (R-002 D-C1 item 2). Errors pre-fix on the ``promoting=`` kwarg like 3.1."""
    # no-verification-stage on the non-promote path -> PASS.
    contract = _load("pass.yaml")
    contract["verification_ran"] = False
    contract["verification_skip_reason"] = "no-verification-stage"
    result = derive_verdict(
        contract,
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
        promoting=False,
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0

    # tool-unavailable stays exempt on the non-promote path (advisory/stub) -> PASS.
    contract["verification_skip_reason"] = "tool-unavailable"
    result_b = derive_verdict(
        contract,
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
        promoting=False,
    )
    assert result_b.verdict is Verdict.PASS
    assert result_b.verdict.exit_code == 0


# --- FX7: additive-safety witnesses (visible accounting must NOT over-degrade) ---


def test_fx7_reviewer_shortfall_token_does_not_over_degrade() -> None:
    """FX7 additive-safety witness: the benign ``reviewer-shortfall`` token stays PASS.

    The ensemble builder surfaces a genuine shortfall via a VISIBLE
    ``reviewer-shortfall`` token in ``degraded_components``, but that token is
    intentionally NOT a ``_DEGRADED_COMPONENTS_HALT_SET`` member, so a 2-of-3 shortfall
    stays PASS-eligible per the deliberate FR-RH2.9 design (test_i3). The verdict-DEGRADE
    is a deferred needs_human_decision — NOT encoded here (that would contradict test_i3).
    The shortfall remains OBSERVABLE via the derived ``reviewers_verified`` flag.
    """
    result = derive_verdict(
        _load("degraded_reviewer_shortfall.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0
    assert result.reviewers_verified is False
    assert result.verification_verified is False


def test_fx7_vacuous_no_verify_stays_exempt_but_visible() -> None:
    """FX7: a verification-never-ran run with the EXEMPT skip reason stays PASS (R2-F2),
    but the vacuity is now OBSERVABLE via the derived ``verification_verified`` flag.
    """
    result = derive_verdict(
        _load("vacuous_no_verify.yaml"),
        expected_tier=2,
        allow_single_vendor=False,
        child_rc=0,
    )
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0
    assert result.verification_verified is False


def test_1_9_0_contract_with_finding_counts_parses_and_passes(tmp_path) -> None:
    """contract 1.9.0: ``finding_counts`` is an additive field; parse_contract and derive_verdict take it."""
    from superclaude.cli.reflect.contract import parse_contract

    contract = _load("pass.yaml")
    contract["contract_version"] = "1.9.0"
    contract["finding_counts"] = {
        "blocking": 0,
        "label_high": 1,
        "medium": 2,
        "note": 3,
    }
    path = tmp_path / "return-contract.yaml"
    path.write_text(yaml.safe_dump(contract), encoding="utf-8")
    parsed = parse_contract(path)
    assert parsed is not None and parsed["finding_counts"]["note"] == 3
    result = derive_verdict(
        parsed, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.PASS


def test_graph_tokens_do_not_halt() -> None:
    """P3-D7 (issue #323): ``graph:*`` codegraph tokens are informational telemetry.

    ``degraded_graph_absent.yaml`` is ``pass.yaml`` plus
    ``degraded_components: ["graph:absent", "graph:not_initialized"]``. Reflect falls
    back to its Grep/Read floor when codegraph is missing, so the tokens must map to
    exactly the verdict, exit code and reason of the same contract without them, and
    no ``graph:*`` token may join ``_DEGRADED_COMPONENTS_HALT_SET``.
    """
    from superclaude.cli.reflect.contract import _DEGRADED_COMPONENTS_HALT_SET

    with_tokens = _load("degraded_graph_absent.yaml")
    assert with_tokens["degraded_components"] == [
        "graph:absent",
        "graph:not_initialized",
    ]
    without_tokens = dict(with_tokens, degraded_components=[])
    assert without_tokens == _load("pass.yaml"), (
        "fixture must differ from pass.yaml only by the tokens"
    )

    kwargs = dict(expected_tier=2, allow_single_vendor=False, child_rc=0)
    result = derive_verdict(with_tokens, **kwargs)
    baseline = derive_verdict(without_tokens, **kwargs)

    assert result.verdict is baseline.verdict is Verdict.PASS
    assert result.verdict.exit_code == baseline.verdict.exit_code == 0
    assert result.reason == baseline.reason
    assert not [t for t in _DEGRADED_COMPONENTS_HALT_SET if t.startswith("graph:")]


def test_both_pointers_keep_the_plan_pointer_and_drop_the_retired_attribute() -> None:
    """The plan pointer survives; the write-only task pointer attribute is gone.

    ``autofixable_drift_both.yaml`` has ``status: partial`` and both pointer keys.
    """
    contract = _load("autofixable_drift_both.yaml")
    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=False, child_rc=0
    )
    assert result.verdict is Verdict.HALTED
    assert result.verdict.exit_code == 10
    assert result.remediation_plan_path == contract["remediation_plan_path"]
    assert not hasattr(result, "remediation_task_path")


@pytest.mark.parametrize("count", [float("inf"), float("nan"), "many"])
def test_unreadable_deviation_count_blocks(count) -> None:
    contract = {
        "contract_version": "1.9.0",
        "status": "success",
        "tier_reached": 2,
        "deviation_count_by_class": {"regression": count},
    }

    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=True, child_rc=0
    )

    assert result.verdict is Verdict.BLOCKED
    assert result.reason == "malformed-deviation-count"
    assert result.deviations["regression"] == 0


@pytest.mark.parametrize("counts", [["regression"], "regression: 1", 3, []])
def test_deviation_counts_that_are_not_a_mapping_block(counts) -> None:
    contract = {
        "contract_version": "1.9.0",
        "status": "success",
        "tier_reached": 2,
        "deviation_count_by_class": counts,
    }

    result = derive_verdict(
        contract, expected_tier=2, allow_single_vendor=True, child_rc=0
    )

    assert result.verdict is Verdict.BLOCKED
    assert result.reason == "malformed-deviation-count"
