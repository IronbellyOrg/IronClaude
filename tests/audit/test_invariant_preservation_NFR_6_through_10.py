# ruff: noqa: N801, N999  # intentional: class names encode INV-1/2/3/4/5 invariant identifiers; filename encodes NFR-6 through NFR-10 cross-reference
"""Composite gate for four retained invariant detectors.

The tests exercise the self-contained item schema (NFR-CONV.6), evidence-bound
items (NFR-CONV.7), QA verdict definitions (NFR-CONV.9), and parallel research
(NFR-CONV.10), using their existing test-owned fixtures and source definitions.

The former persistent-artifact check (NFR-CONV.8) asserted that accumulated task
records happened to contain five directory names. It tested archive retention,
not a surviving artifact constructor, so it is deliberately absent from both the
standalone checks and aggregate. No historical working record is required.

Run: ``uv run pytest tests/audit/test_invariant_preservation_NFR_6_through_10.py -v``
"""

from __future__ import annotations

import pytest

from tests.audit.test_dnsp_does_not_serialize_cohort import (
    SYM_COHORT_SERIALIZATION,
    build_canonical_overlap_spawn_log,
    build_serialized_spawn_log,
    check_inv_021_n_minus_1_concurrency,
)
from tests.audit.test_evidence_bound_tb_add_8 import (
    BARE_PATH_FIXTURE,
    FILE_LINE_FIXTURE,
    JUSTIFIED_ABSENCE_FIXTURE,
    tb_add_8,
)
from tests.audit.test_nfr_conv_6_self_contained import (
    FULL_FIELDS_FIXTURE,
    SCHEMA_FIELDS,
    STRIPPED_FIXTURE,
    _aggregate,
    run_all_tb_add,
    tb_add_1,
)
from tests.audit.test_nfr_conv_9_zero_trust import (
    FAIL_BULLET,
    FIX_ONE_LOW,
    PASS_BULLET,
    RF_QA_SRC,
    SEVERITY_TRIPLE,
    _score_rf_qa_verdict,
)

# Retained NFR-CONV labels covered by current detectors.
INVARIANTS = (
    ("NFR-CONV.6", "self-contained-item"),
    ("NFR-CONV.7", "evidence-bound-item"),
    ("NFR-CONV.9", "zero-trust QA"),
    ("NFR-CONV.10", "parallel-research"),
)


# ---------------------------------------------------------------------------
# Composite-fixture wiring sanity. The four detector imports above ARE the
# composite fixture: each invariant's source-of-truth detector is loaded into
# one test module so a single pytest run exercises every surface.
# ---------------------------------------------------------------------------


class TestCompositeFixtureWiring:
    """The composite gate must wire ALL four invariants. A regression that
    drops a wire (e.g., an import lost during refactor) is the failure mode
    this class guards against."""

    def test_four_invariants_enumerated(self):
        assert len(INVARIANTS) == 4, (
            f"composite gate must cover exactly 4 retained invariants; "
            f"INVARIANTS list has {len(INVARIANTS)}"
        )
        labels = {label for label, _ in INVARIANTS}
        expected = {
            "NFR-CONV.6",
            "NFR-CONV.7",
            "NFR-CONV.9",
            "NFR-CONV.10",
        }
        assert labels == expected, (
            f"composite must name retained invariants; got {labels}"
        )

    def test_all_detector_fixtures_resolvable(self):
        """Each invariant's source-of-truth fixture path exists on disk."""
        for fixture in (
            FULL_FIELDS_FIXTURE,
            STRIPPED_FIXTURE,
            BARE_PATH_FIXTURE,
            FILE_LINE_FIXTURE,
            JUSTIFIED_ABSENCE_FIXTURE,
            FIX_ONE_LOW,
            RF_QA_SRC,
        ):
            assert fixture.is_file(), f"missing detector fixture: {fixture}"


# ---------------------------------------------------------------------------
# Invariant 1 — NFR-CONV.6 self-contained-item.
# Re-exercise: full-fields fixture passes TB-Add-1..8; stripped fixture
# FAILs TB-Add-1 naming the stripped field.
# ---------------------------------------------------------------------------


class TestInvariant1_SelfContainedItem:
    """NFR-CONV.6 — Q-DM-1 five-field schema preservation."""

    INVARIANT_LABEL = "NFR-CONV.6 self-contained-item"

    def test_full_fields_fixture_all_tb_add_pass(self):
        results = run_all_tb_add(FULL_FIELDS_FIXTURE.read_text(encoding="utf-8"))
        aggregate = {check: _aggregate(results[check]) for check in results}
        fails = {k: v for k, v in aggregate.items() if v == "FAIL"}
        assert not fails, (
            f"{self.INVARIANT_LABEL}: full-fields fixture must produce zero "
            f"FAIL verdicts across TB-Add-1..8; got {fails}"
        )

    def test_stripped_fixture_fails_tb_add_1_with_named_field(self):
        results = tb_add_1(STRIPPED_FIXTURE.read_text(encoding="utf-8"))
        fails = [r for r in results if r.verdict == "FAIL"]
        assert fails, (
            f"{self.INVARIANT_LABEL}: stripped fixture must yield ≥1 "
            f"TB-Add-1 FAIL (got {[r.detail for r in results]})"
        )
        named = [r for r in fails if "1.1" in r.detail and "Output" in r.detail]
        assert named, (
            f"{self.INVARIANT_LABEL}: TB-Add-1 FAIL must name item-ID '1.1' "
            f"AND stripped field 'Output'; got {[r.detail for r in fails]}"
        )

    def test_q_dm_1_schema_field_count(self):
        """The five-field schema names the invariant — confirm the
        composite fixture sees all five labels."""
        assert len(SCHEMA_FIELDS) == 5, (
            f"{self.INVARIANT_LABEL}: Q-DM-1 schema must have 5 fields; "
            f"got {SCHEMA_FIELDS}"
        )


# ---------------------------------------------------------------------------
# Invariant 2 — NFR-CONV.7 evidence-bound-item.
# Re-exercise: TB-Add-8 verdict matrix (bare=FAIL / file-line=PASS /
# justified-absence=PASS).
# ---------------------------------------------------------------------------


class TestInvariant2_EvidenceBoundItem:
    """NFR-CONV.7 — per-item Context evidence binding."""

    INVARIANT_LABEL = "NFR-CONV.7 evidence-bound-item"

    def test_bare_path_fixture_fails_tb_add_8(self):
        results = tb_add_8(BARE_PATH_FIXTURE.read_text(encoding="utf-8"))
        fails = [r for r in results if r.verdict == "FAIL"]
        assert fails, (
            f"{self.INVARIANT_LABEL}: bare-path fixture must produce ≥1 "
            f"TB-Add-8 FAIL (got {[(r.item_id, r.verdict, r.reason) for r in results]})"
        )

    def test_file_line_fixture_all_pass(self):
        results = tb_add_8(FILE_LINE_FIXTURE.read_text(encoding="utf-8"))
        assert results, (
            f"{self.INVARIANT_LABEL}: file:line fixture must contain ≥1 Context item"
        )
        assert all(r.verdict == "PASS" for r in results), (
            f"{self.INVARIANT_LABEL}: file:line fixture must produce only PASS "
            f"(got {[(r.item_id, r.verdict, r.reason) for r in results]})"
        )

    def test_justified_absence_fixture_all_pass(self):
        results = tb_add_8(JUSTIFIED_ABSENCE_FIXTURE.read_text(encoding="utf-8"))
        assert results, (
            f"{self.INVARIANT_LABEL}: justified-absence fixture must contain "
            f"≥1 Context item"
        )
        assert all(r.verdict == "PASS" for r in results), (
            f"{self.INVARIANT_LABEL}: justified-absence fixture must produce "
            f"only PASS (got {[(r.item_id, r.verdict, r.reason) for r in results]})"
        )


# ---------------------------------------------------------------------------
# Invariant 4 — NFR-CONV.9 zero-trust QA.
# Re-exercise: PASS/FAIL bullet strings are byte-identical in rf-qa.md;
# 1-LOW-finding fixture scores PASS (MINOR gaps are notes).
# ---------------------------------------------------------------------------


class TestInvariant4_ZeroTrustQA:
    """NFR-CONV.9 — rf-qa.md PASS/FAIL definitions + 1-LOW gate."""

    INVARIANT_LABEL = "NFR-CONV.9 zero-trust QA"

    @pytest.fixture(scope="class")
    def rf_qa_text(self) -> str:
        return RF_QA_SRC.read_text(encoding="utf-8")

    def test_pass_bullet_byte_identical(self, rf_qa_text: str):
        assert PASS_BULLET in rf_qa_text, (
            f"{self.INVARIANT_LABEL}: PASS bullet drifted from frozen baseline"
        )

    def test_fail_bullet_byte_identical(self, rf_qa_text: str):
        assert FAIL_BULLET in rf_qa_text, (
            f"{self.INVARIANT_LABEL}: FAIL bullet drifted from frozen baseline"
        )

    def test_severity_triple_intact(self, rf_qa_text: str):
        for label in SEVERITY_TRIPLE:
            assert label in rf_qa_text, (
                f"{self.INVARIANT_LABEL}: severity label {label!r} missing"
            )

    def test_one_low_finding_scores_pass(self):
        report = FIX_ONE_LOW.read_text(encoding="utf-8")
        verdict = _score_rf_qa_verdict(report)
        assert verdict == "PASS", (
            f"{self.INVARIANT_LABEL}: 1-LOW-finding fixture must score PASS "
            f"(MINOR gaps are notes under the review severity rule); got {verdict}"
        )


# ---------------------------------------------------------------------------
# Invariant 5 — NFR-CONV.10 parallel-research.
# Re-exercise: cohort-concurrency checker rejects serialized spawn-logs and
# accepts concurrent ones (INV-021 / R-125).
# ---------------------------------------------------------------------------


class TestInvariant5_ParallelResearch:
    """NFR-CONV.10 — cohort never serialises behind synthesis."""

    INVARIANT_LABEL = "NFR-CONV.10 parallel-research"

    def test_concurrent_spawn_log_accepted(self):
        cohort, exhausted_id = build_canonical_overlap_spawn_log(n_siblings=3)
        result = check_inv_021_n_minus_1_concurrency(cohort, exhausted_id)
        assert result.ok, (
            f"{self.INVARIANT_LABEL}: canonical overlap spawn-log rejected: "
            f"symbol={result.symbol} detail={result.detail}"
        )
        assert len(result.overlapping_siblings) == 3, (
            f"{self.INVARIANT_LABEL}: expected 3 overlapping siblings; "
            f"got {result.overlapping_siblings}"
        )
        assert not result.serialized_siblings

    def test_serialized_spawn_log_rejected(self):
        cohort, exhausted_id = build_serialized_spawn_log(n_siblings=3)
        result = check_inv_021_n_minus_1_concurrency(cohort, exhausted_id)
        assert not result.ok, (
            f"{self.INVARIANT_LABEL}: serialized spawn-log must be rejected"
        )
        assert result.symbol == SYM_COHORT_SERIALIZATION, (
            f"{self.INVARIANT_LABEL}: rejection symbol must be "
            f"{SYM_COHORT_SERIALIZATION!r}; got {result.symbol!r}"
        )
        assert len(result.serialized_siblings) == 3, (
            f"{self.INVARIANT_LABEL}: all 3 siblings should be flagged "
            f"serialized; got {result.serialized_siblings}"
        )


# ---------------------------------------------------------------------------
# Composite verdict — the gate's headline assertion. If every invariant
# class above passed, the composite gate emits a single aggregated PASS
# trace listing each invariant by name. If any class FAILed pytest will
# have already stopped this test from running.
# ---------------------------------------------------------------------------


class TestCompositeAggregateVerdict:
    """Single aggregated assertion that names each invariant. When this
    test PASSes, all 4 retained invariants are preserved at the per-surface
    detector level."""

    def test_all_four_invariants_pass(self):
        verdicts = {}

        # NFR-CONV.6 — full-fields fixture has zero FAILs across TB-Add-1..8.
        r6 = run_all_tb_add(FULL_FIELDS_FIXTURE.read_text(encoding="utf-8"))
        v6 = "PASS" if all(_aggregate(r6[c]) == "PASS" for c in r6) else "FAIL"
        verdicts["NFR-CONV.6"] = v6

        # NFR-CONV.7 — bare/file-line/absence verdict matrix.
        bare = (
            "FAIL"
            if any(
                r.verdict == "FAIL"
                for r in tb_add_8(BARE_PATH_FIXTURE.read_text(encoding="utf-8"))
            )
            else "PASS"
        )
        fl = (
            "PASS"
            if all(
                r.verdict == "PASS"
                for r in tb_add_8(FILE_LINE_FIXTURE.read_text(encoding="utf-8"))
            )
            else "FAIL"
        )
        absc = (
            "PASS"
            if all(
                r.verdict == "PASS"
                for r in tb_add_8(JUSTIFIED_ABSENCE_FIXTURE.read_text(encoding="utf-8"))
            )
            else "FAIL"
        )
        v7 = "PASS" if (bare, fl, absc) == ("FAIL", "PASS", "PASS") else "FAIL"
        verdicts["NFR-CONV.7"] = v7

        # NFR-CONV.9 — PASS/FAIL bullets byte-identical + 1-LOW scores PASS.
        rf_qa_text = RF_QA_SRC.read_text(encoding="utf-8")
        bullets_ok = PASS_BULLET in rf_qa_text and FAIL_BULLET in rf_qa_text
        one_low = _score_rf_qa_verdict(FIX_ONE_LOW.read_text(encoding="utf-8"))
        verdicts["NFR-CONV.9"] = (
            "PASS" if (bullets_ok and one_low == "PASS") else "FAIL"
        )

        # NFR-CONV.10 — concurrent accepts AND serialized rejects.
        cohort_ok, ex_ok = build_canonical_overlap_spawn_log(n_siblings=3)
        ok_res = check_inv_021_n_minus_1_concurrency(cohort_ok, ex_ok)
        cohort_bad, ex_bad = build_serialized_spawn_log(n_siblings=3)
        bad_res = check_inv_021_n_minus_1_concurrency(cohort_bad, ex_bad)
        verdicts["NFR-CONV.10"] = (
            "PASS"
            if (
                ok_res.ok
                and not bad_res.ok
                and bad_res.symbol == SYM_COHORT_SERIALIZATION
            )
            else "FAIL"
        )

        expected = {label: "PASS" for label, _ in INVARIANTS}
        assert verdicts == expected, (
            f"composite invariant-preservation gate failed: {verdicts}; "
            f"expected all PASS"
        )
