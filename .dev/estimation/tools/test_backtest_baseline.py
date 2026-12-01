import itertools
import json
import re
import shutil
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

import pytest

from tools import backtest_baseline as bb
from tools import build_dataset as bd
from tools import findings_figures as ff
from tools import table as tb

ESTIMATION = Path(__file__).resolve().parents[1]
POLICY = json.loads((ESTIMATION / "policy.json").read_text())
THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]
FLOORS = POLICY["sample_floor"]["illustration"]
SID = "abc123def456"
D = Decimal
EM_DASH = chr(0x2014)
MUTATIONS = itertools.count()


def dec(x):
    return D(str(x)).quantize(tb.Q)


def stamp(hours):
    return (datetime(2026, 1, 1) + timedelta(hours=float(hours))).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---- the measures, by hand ----

def test_log2_factor_on_hand_computed_pairs():
    assert bb.log2_factor(8, 2) == D("2.000000")      # a factor of 4 high
    assert bb.log2_factor(2, 8) == D("-2.000000")     # a factor of 4 low
    assert bb.log2_factor(1, 4) == D("-2.000000")
    assert bb.log2_factor(3, 3) == D("0.000000") and str(bb.log2_factor(3, 3)) == "0.000000"  # never "-0.000000"
    assert bb.log2_factor("0.5", 1) == D("-1.000000")
    assert bb.log2_factor(3, 2) == D("0.584963")      # log2(1.5)
    assert bb.log2_factor(1, 5) == D("-2.321928")     # log2(0.2)
    assert bb.log2_factor("0.25", 8) == D("-5.000000")


@pytest.mark.parametrize("estimate,actual", [(0, 1), (1, 0), (-1, 2), (2, "-3")])
def test_log2_factor_refuses_hours_that_are_not_above_zero(estimate, actual):
    with pytest.raises(ValueError):
        bb.log2_factor(estimate, actual)


def test_within_factor_is_inclusive_and_exact():
    assert bb.within_factor(2, 1, 2) and bb.within_factor(1, 2, 2)           # exactly a factor of two
    assert not bb.within_factor(D("2.000001"), 1, 2) and not bb.within_factor(1, D("2.000001"), 2)
    assert bb.within_factor(8, 2, 4) and bb.within_factor(2, 8, 4)           # exactly a factor of four
    assert not bb.within_factor(5, 1, 4)
    assert bb.within_factor(3, 3, 2)


def test_measures_on_five_hand_computed_pairs():
    # |log2|: 2, 2, 0, 0.584963, 2.321928 (sorted 0, 0.584963, 2, 2, 2.321928); signed sorted -2.321928, -2, 0, 0.584963, 2
    m = bb.measures([(8, 2), (2, 8), (3, 3), (3, 2), (1, 5)])
    assert m["n"] == 5
    assert m["median_abs_log2"] == D("2.000000")
    assert m["within_2"] == 2          # (3,3) and (3,2) only
    assert m["within_4"] == 4          # a ratio of exactly four counts; (1,5) is a factor of five
    assert m["median_signed_log2"] == D("0.000000")


def test_signed_bias_sign_and_even_n_takes_the_lower_middle_value():
    high = bb.measures([(8, 2), (4, 2), (2, 1)])               # always above the actual
    assert high["median_signed_log2"] == D("1.000000") and high["median_abs_log2"] == D("1.000000")
    low = bb.measures([(1, 4), (2, 4), (1, 2)])                # always below
    assert low["median_signed_log2"] == D("-1.000000") and low["median_abs_log2"] == D("1.000000")
    even = bb.measures([(2, 1), (4, 1)])                       # logs 1 and 2: nearest rank floor((2-1)*0.5) = element 0
    assert even["median_abs_log2"] == D("1.000000") and even["median_signed_log2"] == D("1.000000")


def test_measures_with_no_pairs():
    m = bb.measures([])
    assert m["n"] == 0 and m["median_abs_log2"] is None and m["within_2"] == 0 and m["median_signed_log2"] is None


def test_coverage_counts_actuals_inside_the_range_inclusive():
    rows = [(1, 3, 2), (1, 3, 3), (1, 3, "3.5"), (2, 2, 2), (5, 6, 4)]
    assert bb.coverage(rows) == {"n": 5, "inside": 3}
    assert bb.coverage([]) == {"n": 0, "inside": 0}
    with pytest.raises(ValueError):
        bb.coverage([(4, 2, 3)])


def test_launch_level_follows_todays_rule_in_whole_seconds():
    assert bb.launch_level("Feature", "complex", 1) == "worktree"
    assert bb.launch_level("Feature", "complex", 100) == "worktree"
    assert bb.launch_level("Feature", "simple", 16) == "full"           # at the line
    assert bb.launch_level("Feature", "medium", D("16.0001")) == "full"  # 57600.36 s floors to 57600
    assert bb.launch_level("Feature", "medium", D("16.000278")) == "worktree"
    assert bb.launch_level("Feature", "medium", 17) == "worktree"
    assert bb.launch_level("Bug", "simple", 1) is None and bb.launch_level(None, "simple", 1) is None
    assert bb.launch_level("Feature", "weird", 1) is None and bb.launch_level("Feature", "simple", None) is None


def test_predicted_word_maps_the_recorded_word_to_the_structural_key():
    assert [bb.predicted_word(w) for w in ("complex", "medium", "simple", "other", None)] == ["complex", "not-complex", "not-complex", None, None]


# ---- fixture snapshot ----

def rec(n, est=8, merge=2, close=3, active=None, wait=0, intr=0, down=0, itype="Feature", word="medium", entries=1, repo="o/pub"):
    """A record that starts at hour 0; ``merge`` None is a close-only record; ``active`` None is partial coverage."""
    complete = active is not None

    def per(field, value):
        return [{"idle_seconds": T, field: dec(value) if complete else None} for T in THRESHOLDS]

    return {
        "schema_version": "1", "record_key": f"{repo}#{n}", "repo": repo, "issue_number": n, "issue_type": itype, "claim_complexity": word,
        "claim_estimate_hours": None if est is None else dec(est), "start_at": stamp(0), "closed_at": stamp(close),
        "end_at": stamp(close if merge is None else merge), "end_kind": "close" if merge is None else "last-linked-pr-merge",
        "elapsed_hours": dec(close if merge is None else merge), "active_coverage": "complete" if complete else "partial",
        "active_hours_by_threshold": [{"idle_seconds": T, "union_hours": dec(active) if complete else None,
                                       "summed_hours": dec(active) if complete else None} for T in THRESHOLDS],
        "human_wait_hours_by_threshold": per("hours", wait), "interruption_hours_by_threshold": per("hours", intr),
        "downtime_hours_by_threshold": per("hours", down),
        "subsystems": {"basis": "paths", "entry_count": entries, "flag_labels": [], "structural": "complex" if entries >= 2 else "not-complex"},
    }


def population():
    """Five features with estimates 8, 2, 4, 6, 3 against merge hours 2, 8, 4, 3, 6 (hand-computed in the tests below)."""
    return [
        rec(1, est=8, merge=2, close=3, active=2, wait=1, intr=0, down=1, word="medium", entries=1),   # log2 = 2
        rec(2, est=2, merge=8, close=9, active=4, wait=0, intr=0, down=0, word="simple", entries=2),   # -2
        rec(3, est=4, merge=4, close=5, word="complex", entries=2),                                    # 0
        rec(4, est=6, merge=3, close=4, word="medium", entries=1),                                     # 1
        rec(5, est=3, merge=6, close=7, word="simple", entries=1),                                     # -1
        rec(6, est=5, merge=None, close=10, itype="Bug", word="simple", entries=1),                    # close-only
        rec(7, est=None, merge=2, close=3, itype=None, word="medium", entries=1),                      # a range: no numeric estimate
    ]


def reject_rows(repo, reasons):
    return "".join(json.dumps({"record_key": f"{repo}#{i}", "kind": "excluded", "reason": r, "detail": "", "locator": ""}) + "\n"
                   for i, r in enumerate(reasons, 1))


def make_root(tmp_path, recs=None, sid=SID, input_snapshot=None, local=True):
    recs = population() if recs is None else recs
    root = tmp_path / "estimation"
    folder = root / "dataset" / sid
    folder.mkdir(parents=True)
    shutil.copy(ESTIMATION / "policy.json", root / "policy.json")
    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
    manifest = {"snapshot_id": sid, "policy_sha256": digest, "raw_data_captured": "2026-01-02", "input_snapshot": input_snapshot,
                "queries": {"o/pub": {"issues": ["gh api repos/<repo>/issues --method GET"]}},
                "source_hashes": {"raw/o/pub": "aa", "raw/o/priv": "bb", "survey-local.json": "cc", "survey.json": "dd"},
                "repositories": [{"repository": "o/pub", "visibility": "public", "included": len(recs), "excluded": 3},
                                 {"repository": "o/priv", "visibility": "non_public", "included": 4, "excluded": 2}]}
    (folder / "manifest.json").write_text(json.dumps(manifest))
    (folder / "dataset.jsonl").write_text(bd.jsonl(recs))
    (folder / "rejects.jsonl").write_text(reject_rows("o/pub", ["no-claim-comment", "not-planned", "not-planned"]))
    if local:
        (root / "local" / sid).mkdir(parents=True)
        (root / "local" / sid / "rejects.jsonl").write_text(reject_rows("o/priv", ["no-claim-comment", "duplicate"]))
    return root


def drafted(tmp_path, **kw):
    root = make_root(tmp_path, **kw)
    assert bb.main(["draft"], root=root) == 0
    return root


# ---- the snapshot ----

def test_latest_snapshot_is_the_one_no_other_snapshot_names_as_input(tmp_path):
    root = make_root(tmp_path, sid="aaaaaaaaaaaa")
    second = root / "dataset" / "bbbbbbbbbbbb"
    second.mkdir()
    first = json.loads((root / "dataset" / "aaaaaaaaaaaa" / "manifest.json").read_text())
    (second / "manifest.json").write_text(json.dumps({**first, "snapshot_id": "bbbbbbbbbbbb", "input_snapshot": "aaaaaaaaaaaa"}))
    (second / "dataset.jsonl").write_text("")
    assert bb.latest_snapshot(root) == "bbbbbbbbbbbb"
    (root / "dataset" / "pending").mkdir()   # a folder without a manifest is not a snapshot
    assert bb.latest_snapshot(root) == "bbbbbbbbbbbb"


def test_latest_snapshot_without_any_snapshot_stops(tmp_path):
    (tmp_path / "dataset").mkdir()
    with pytest.raises(bb.BaselineError):
        bb.latest_snapshot(tmp_path)


def test_the_live_latest_snapshot_is_found():
    assert (ESTIMATION / "dataset" / bb.latest_snapshot(ESTIMATION) / "dataset.jsonl").is_file()


def test_pairs_skip_records_without_both_numbers_and_count_zero_hours():
    recs = [rec(1, est=8, merge=2), rec(2, est=None, merge=2), rec(3, est=4, merge=None), rec(4, est=4, merge=0, close=1), rec(5, est=1, merge=1)]
    figs = {r["record_key"]: tb.figures(r, THRESHOLDS) for r in recs}
    usable, zero = bb.pairs_of(recs, figs, "merge")
    assert [(e, a) for e, a, _ in usable] == [(D(8), dec(2)), (D(1), dec(1))]
    assert zero == 1                                          # record 4: merge at hour 0
    usable, _ = bb.pairs_of(recs, figs, "close")
    assert len(usable) == 4                                   # every record with a numeric estimate and a close


def test_overhead_basis_adds_exactly_the_three_components_and_not_other_idle():
    r = rec(1, est=8, merge=10, close=10, active=2, wait=1, intr="0.5", down="0.25")
    fig = tb.figures(r, THRESHOLDS)
    assert bb.actual_of(fig, "active", 900) == dec(2)
    assert bb.actual_of(fig, "overhead", 900) == dec("3.75")
    r["other_idle_hours_by_threshold"] = [{"idle_seconds": T, "hours": dec(99)} for T in THRESHOLDS]
    assert bb.actual_of(tb.figures(r, THRESHOLDS), "overhead", 900) == dec("3.75")
    assert bb.actual_of(tb.figures(rec(2, active=None), THRESHOLDS), "overhead", 900) is None


# ---- the draft pre-registration ----

def test_draft_acceptance_fields_are_owner_values_with_no_illustration_and_no_value(tmp_path):
    draft = bb.build_prereg(make_root(tmp_path))
    assert set(draft["acceptance_fields"]) == set(bb.ACCEPTANCE_FIELDS)
    for name, item in draft["acceptance_fields"].items():
        assert item["owner_value"] is True and item["illustration"] is None and item["value"] is None, name
        assert item["reason"] == "no source proposes a value"
    assert draft["status"] == "draft"


def test_draft_names_the_allowance_and_the_interruption_bound_as_the_policy_does(tmp_path):
    draft = bb.build_prereg(make_root(tmp_path))
    allowance = draft["standard_allowance"]
    assert allowance["id"] == "A-5" and allowance["owner_value"] is True and allowance["illustration"] is None
    assert allowance["value"] is None and allowance["illustration_rule"] == POLICY["standard_allowance"]["illustration_rule"]
    bound = draft["interruption_bound"]
    assert bound["id"] == "A-4" and bound["owner_value"] is True and bound["illustration"] == 7200
    assert bound == POLICY["interruption_bound_seconds"]
    assert draft["idle_thresholds"]["illustration"] == THRESHOLDS and draft["sample_floor"]["illustration"] == FLOORS


def test_draft_names_arms_measures_order_and_threshold_rule(tmp_path):
    draft = bb.build_prereg(make_root(tmp_path))
    assert [a["id"] for a in draft["arms"]] == ["arm_0_recorded_estimate", "arm_shipping_rule", "arm_class_median_alone"]
    assert draft["arms"][2]["can_ship"] is False and draft["arms"][2]["role"] == "reported only"
    assert [m["id"] for m in draft["measures"]] == [
        "median_abs_log2_error", "share_within_2x", "share_within_4x", "signed_log2_bias", "coverage_p25_p75", "launch_agreement",
        "confusion_complex_not_complex"]
    assert [(e["rank"], e["role"]) for e in draft["evaluation_order"]] == [(1, "primary"), (2, "secondary"), (3, "sensitivity row of the replay")]
    assert "threshold-sensitive" in draft["threshold_sensitivity_rule"]


def test_draft_exclusion_counts_per_reason_come_from_the_rejects_files(tmp_path):
    draft = bb.build_prereg(make_root(tmp_path))
    public = draft["exclusions"]["public_repositories"]["counts_by_reason"]
    assert public["no-claim-comment"] == 1 and public["not-planned"] == 2 and sum(public.values()) == 3
    assert list(public) == [*POLICY["exclusion_reasons"], *POLICY["rejection_reasons"]]    # the fixed list, zeros included
    other = draft["exclusions"]["non_public_repositories"]
    assert other["counts_only"] is True and other["counts_by_reason"]["duplicate"] == 1 and sum(other["counts_by_reason"].values()) == 2
    assert other["included"] == 4 and other["excluded"] == 2


def test_draft_holds_no_non_public_name_or_record_key(tmp_path):
    text = bb.json_text(bb.build_prereg(make_root(tmp_path)))
    assert "o/priv" not in text and "priv" not in text
    assert "o/pub#" not in text and "record_key" not in text


def test_draft_without_the_local_rejects_file_says_so_and_keeps_the_manifest_totals(tmp_path):
    other = bb.build_prereg(make_root(tmp_path, local=False))["exclusions"]["non_public_repositories"]
    assert other["excluded"] == 2 and isinstance(other["counts_by_reason"], str) and "not available" in other["counts_by_reason"]


def test_draft_refuses_a_reason_outside_the_fixed_list_and_a_non_public_key_in_the_public_file(tmp_path):
    root = make_root(tmp_path)
    folder = root / "dataset" / SID
    (folder / "rejects.jsonl").write_text(reject_rows("o/pub", ["no-claim-comment", "made-up", "not-planned"]))
    with pytest.raises(bb.BaselineError, match="fixed list"):
        bb.build_prereg(root)
    (folder / "rejects.jsonl").write_text(reject_rows("o/pub", ["no-claim-comment", "not-planned"]) + reject_rows("o/priv", ["duplicate"]))
    with pytest.raises(bb.BaselineError, match="not public"):
        bb.build_prereg(root)


def test_draft_refuses_counts_that_disagree_with_the_manifest(tmp_path):
    root = make_root(tmp_path)
    (root / "dataset" / SID / "rejects.jsonl").write_text(reject_rows("o/pub", ["no-claim-comment"]))
    with pytest.raises(bb.BaselineError, match="disagree"):
        bb.build_prereg(root)


def test_draft_is_byte_identical_on_two_runs(tmp_path):
    root = make_root(tmp_path)
    assert bb.main(["draft"], root=root) == 0
    first = (root / bb.PREREG_FILE).read_bytes()
    assert bb.main(["draft"], root=root) == 0
    assert (root / bb.PREREG_FILE).read_bytes() == first
    text = first.decode()
    assert text.endswith("\n") and not text.endswith("\n\n") and all(ln == ln.rstrip() for ln in text.splitlines()) and EM_DASH not in text


# ---- no verdict for a draft ----

def prereg_with(root, values=None, status="draft"):
    data = json.loads((root / bb.PREREG_FILE).read_text())
    data["status"] = status
    for name, value in (values or {}).items():
        data["acceptance_fields"][name]["value"] = value
    path = root / "prereg-variant.json"
    path.write_text(json.dumps(data))
    return path


def test_a_draft_prints_no_verdict_and_exits_without_a_pass_or_fail(tmp_path, capsys):
    root = drafted(tmp_path)
    capsys.readouterr()
    assert bb.main(["verdict", "--prereg", str(root / bb.PREREG_FILE)], root=root) == 0
    out = capsys.readouterr().out
    assert out.strip() == "draft: no verdict"
    assert "pass" not in out.lower() and "fail" not in out.lower()


@pytest.mark.parametrize("values,status", [
    ({}, "final"),                                                                      # nothing set
    ({"margin_m": 1, "confusion_cap": 1, "minimum_evaluable_coverage": 1}, "final"),    # the primary T is unset
    ({"margin_m": 1, "confusion_cap": 1, "minimum_evaluable_coverage": 1, "primary_t": 900}, "draft"),  # all set, still a draft
])
def test_unset_fields_or_a_draft_status_give_no_verdict(tmp_path, capsys, values, status):
    root = drafted(tmp_path)
    capsys.readouterr()
    assert bb.main(["verdict", "--prereg", str(prereg_with(root, values, status))], root=root) == 0
    assert capsys.readouterr().out.strip() == "draft: no verdict"


def test_a_complete_final_file_is_read_but_still_gives_neither_pass_nor_fail(tmp_path, capsys):
    root = drafted(tmp_path)
    capsys.readouterr()
    full = {"margin_m": 1, "confusion_cap": 1, "minimum_evaluable_coverage": 1, "primary_t": 900}
    assert bb.unset_fields(json.loads(prereg_with(root, full, "final").read_text())) == []
    assert bb.main(["verdict", "--prereg", str(prereg_with(root, full, "final"))], root=root) == 0
    out = capsys.readouterr().out
    assert out.strip() == bb.FINAL_NOTE and "pass" not in out.lower() and "fail" not in out.lower()


def test_a_missing_acceptance_field_counts_as_unset():
    assert bb.unset_fields({}) == list(bb.ACCEPTANCE_FIELDS)
    assert bb.unset_fields({"acceptance_fields": {"margin_m": {"value": 0}}})[0] == "confusion_cap"   # a value of zero is a value


def test_a_missing_pre_registration_stops_the_run(tmp_path, capsys):
    root = make_root(tmp_path)
    assert bb.main(["verdict"], root=root) == 2
    assert "refuses to run" in capsys.readouterr().out
    assert bb.main(["report"], root=root) == 2         # the report reads the draft state too
    assert not (root / "evidence" / bb.REPORT_FILE).exists()


# ---- the report ----

def report_text(root):
    return bb.render(bb.compute(root))


def test_report_command_ends_with_the_draft_line_and_writes_the_file(tmp_path, capsys):
    root = drafted(tmp_path)
    capsys.readouterr()
    (root / "evidence").mkdir()
    assert bb.main(["report"], root=root) == 0
    out = capsys.readouterr().out.strip().splitlines()
    assert out[-1] == "draft: no verdict" and (root / "evidence" / bb.REPORT_FILE).is_file()


def test_report_pooled_merge_row_matches_the_hand_computation(tmp_path):
    root = drafted(tmp_path)
    text = report_text(root)
    # estimates 8, 2, 4, 6, 3 against merge hours 2, 8, 4, 3, 6: |log2| 2, 2, 0, 1, 1 -> median 1; within 2x: 3 of 5; within 4x: 5 of 5; bias 0
    assert "| All records | elapsed hours at merge | 5 | thin at 10, 15 | 1.000 | 60.0 | 100.0 | 0.000 |" in text
    # close ends for the six records with a numeric estimate and a close: 8/3, 2/9, 4/5, 6/4, 3/7, 5/10
    assert "| All records | elapsed hours at close | 6 |" in text


def test_report_active_and_overhead_rows_sit_side_by_side_with_the_same_n(tmp_path):
    root = drafted(tmp_path)
    text = report_text(root)
    # records 1 and 2 have complete coverage: estimates 8 and 2; active 2 and 4; active plus overhead 4 and 4
    rows = [ln for ln in text.splitlines() if ln.startswith("| All records | 900 |")]
    assert rows == ["| All records | 900 | active hours | 2 | n only | n only | n only | n only | n only |",
                    "| All records | 900 | active hours plus overhead | 2 | n only | n only | n only | n only | n only |"]
    assert bb.measures([(8, 2), (2, 4)])["median_abs_log2"] == D("1.000000")       # |2|, |-1| -> the lower middle value of 1, 2
    assert bb.measures([(8, 4), (2, 4)])["median_abs_log2"] == D("1.000000")


def test_report_statuses_follow_table_flag_for_every_row(tmp_path):
    root = drafted(tmp_path)
    checked = 0
    for line in report_text(root).splitlines():
        if not line.startswith("| ") or line.startswith("| ---"):
            continue
        cells = ff.split_cells(line)
        header = [i for i, c in enumerate(cells) if c == "n"]
        if header:
            continue
        for i, c in enumerate(cells):
            if c.isdigit() and i + 1 < len(cells) and re.fullmatch(r"n only|not thin|thin at [\d, ]+", cells[i + 1]):
                assert cells[i + 1] == tb.flag(int(c), FLOORS), line
                checked += 1
    assert checked > 10


def test_report_is_byte_identical_on_two_runs(tmp_path):
    root = drafted(tmp_path)
    (root / "evidence").mkdir()
    assert bb.main(["report"], root=root) == 0
    first = (root / "evidence" / bb.REPORT_FILE).read_bytes()
    assert bb.main(["report"], root=root) == 0
    assert (root / "evidence" / bb.REPORT_FILE).read_bytes() == first
    assert report_text(root).encode() == first


def test_report_passes_the_machine_check_and_holds_no_non_public_data(tmp_path):
    root = drafted(tmp_path)
    figures = bb.compute(root)
    text = bb.render(figures)
    assert bb.check_report(text, figures) == []
    assert "o/priv" not in text and "record_key" not in text and "o/pub#" not in text
    assert EM_DASH not in text and all(ln == ln.rstrip() for ln in text.splitlines()) and text.endswith("\n") and not text.endswith("\n\n")
    assert "Records of non-public repositories, held back so that no figure of them is stored here: 4. n 4;" in text


def test_machine_check_command_passes_then_fails_on_a_hand_edit(tmp_path, capsys):
    root = drafted(tmp_path)
    (root / "evidence").mkdir()
    assert bb.main(["report"], root=root) == 0
    capsys.readouterr()
    assert bb.main(["check"], root=root) == 0 and "0 problems" in capsys.readouterr().out
    path = root / "evidence" / bb.REPORT_FILE
    path.write_text(path.read_text().replace("| 60.0 |", "| 61.0 |", 1))
    assert bb.main(["check"], root=root) == 1
    assert "problems" in capsys.readouterr().out


def mutated(tmp_path, old, new, count=1):
    root = drafted(tmp_path / f"m{next(MUTATIONS)}")
    figures = bb.compute(root)
    text = bb.render(figures)
    assert old in text, old
    return bb.check_report(text.replace(old, new, count), figures)


def test_check_fails_on_a_table_row_with_the_wrong_thin_status(tmp_path):
    problems = mutated(tmp_path, "| 5 | thin at 10, 15 |", "| 5 | not thin |")
    assert any("does not follow from n 5" in p for p in problems)


def test_check_fails_on_a_stated_figure_without_its_annotation(tmp_path):
    stripped = mutated(tmp_path, "Records of public repositories in this snapshot: 7. n 7; source dataset/abc123def456/dataset.jsonl; "
                       "thin status at the floors 5, 10 and 15: thin at 10, 15.", "Records of public repositories in this snapshot: 7.")
    assert any("has no n, source and thin status" in p for p in stripped)
    no_source = mutated(tmp_path, "n 7; source dataset/abc123def456/dataset.jsonl; thin status", "n 7; source dataset/abc123def456/dataset; thin status")
    assert any("is not a file" in p for p in no_source)


def test_check_fails_on_a_wrong_status_beside_a_stated_n(tmp_path):
    problems = mutated(tmp_path, "n 7; source dataset/abc123def456/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.",
                       "n 7; source dataset/abc123def456/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.")
    assert any("does not follow from n 7" in p for p in problems)


def test_check_fails_on_a_typed_number_and_on_a_table_without_n(tmp_path):
    problems = mutated(tmp_path, "Elapsed hours run from", "Elapsed hours of 777 run from")
    assert any("777" in p for p in problems)
    problems = mutated(tmp_path, "| Class | Basis | n | Thin status of n (floors 5, 10 and 15) |", "| Class | Basis | Count | Thin status of n (floors 5, 10 and 15) |")
    assert problems


def test_check_fails_when_the_file_differs_from_the_rendering(tmp_path):
    problems = mutated(tmp_path, "This file reports arm zero", "This file reports the arm zero")
    assert any("differs from the rendering" in p for p in problems)


def test_template_holds_no_typed_number():
    stripped = ff.PLACEHOLDER.sub("", bb.TEMPLATE)
    assert ff.number_tokens(ff.outside_fences(stripped)) == set()
    assert EM_DASH not in bb.TEMPLATE


def test_report_refuses_a_dataset_with_a_non_public_record(tmp_path):
    root = drafted(tmp_path)
    bad = population() + [rec(9, repo="o/priv")]
    (root / "dataset" / SID / "dataset.jsonl").write_text(bd.jsonl(bad))
    with pytest.raises(bb.BaselineError, match="not public"):
        bb.compute(root)


def test_report_checks_table_json_when_it_is_present(tmp_path):
    root = drafted(tmp_path)
    folder = root / "dataset" / SID
    policy = json.loads((root / "policy.json").read_text())
    manifest = json.loads((folder / "manifest.json").read_text())
    recs = tb.load(folder / "dataset.jsonl")
    (folder / "table.json").write_text(bd.dumps(tb.build_table(recs, policy, manifest)) + "\n")
    assert "- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes." in report_text(root)
    (folder / "table.json").write_text("{}\n")
    with pytest.raises(bb.BaselineError, match="table.json"):
        bb.compute(root)


def test_launch_and_confusion_tables_are_hand_computed(tmp_path):
    root = drafted(tmp_path)
    text = report_text(root)
    # features 1 to 5 (est 8, 2, 4, 6, 3; merge 2, 8, 4, 3, 6): all at or under 16 hours, so simple, medium and complex agree on both sides
    assert "| Feature / all words | elapsed hours at merge | none | 5 | thin at 10, 15 | 100.0 | 0 | 0 |" in text
    # predicted from the word (medium, simple, complex, medium, simple, simple, medium): complex only for record 3 (structural complex)
    # actual: records 2 and 3 complex (two entries), the others not-complex: 1 complex-complex, 0 complex/not, 1 not/complex, 5 not/not
    assert "| All issue types | 7 | thin at 10, 15 | 1 | 0 | 1 | 5 | 14.3 |" in text
