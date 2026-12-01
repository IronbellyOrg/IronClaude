import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

import pytest

from tools import active_time
from tools import findings_figures as ff
from tools import table as tb

ESTIMATION = Path(__file__).resolve().parents[1]
D = Decimal


def rec(word="medium", estimate=2, claim="2026-01-01T00:00:00Z", close="2026-01-01T02:00:00Z", end=None, end_kind="close",
        start=None, itype="Feature"):
    """A record with only the fields the counting rules read; estimate None is a range."""
    return {"record_key": "r", "claim_complexity": word, "claim_estimate_hours": None if estimate is None else D(str(estimate)),
            "claim_created_at": claim, "closed_at": close, "end_at": end or close, "end_kind": end_kind,
            "start_at": start or claim, "issue_type": itype}


# ---- the wall-clock bound ----

def test_wall_seconds_kinds():
    r = rec(close="2026-01-01T03:00:00Z", end="2026-01-01T02:00:00Z", end_kind="last-linked-pr-merge", start="2025-12-31T23:00:00Z")
    assert ff.wall_seconds(r, "close") == 3 * 3600
    assert ff.wall_seconds(r, "merge") == 2 * 3600
    assert ff.wall_seconds(r, "start") == 3 * 3600  # 23:00 the day before to 02:00
    assert ff.wall_seconds(rec(), "merge") is None  # the end is the close, not a merge
    assert ff.wall_seconds(rec(end_kind="ambiguous-link") | {"end_at": None}, "start") is None


def test_estimate_above_window_is_decided_in_whole_seconds():
    window = 7200
    cases = {"2": False,          # equal to the window: not above
             "2.0001": False,     # 7200.36 s, floors to 7200 in whole seconds
             "2.000278": True,    # 7201.0008 s, 7201 s
             "3": True}
    for hours, expected in cases.items():
        counts, apart = ff.exceed_counts([rec(estimate=hours)], "close")
        assert counts["all"]["n"] == 1 and apart == {"no_estimate": 0, "no_end": 0, "not_positive": 0}
        assert (counts["all"]["above"] == 1) is expected, (hours, window)


def test_exceed_counts_by_word_twice_and_left_out_records():
    recs = [rec("simple", 3),                                   # 3 h over a 2 h window: above, not twice
            rec("simple", 2),                                   # equal: not above
            rec("complex", 5),                                  # 5 h over 2 h: above and twice (5 > 4)
            rec("complex", 4),                                  # 4 h over 2 h: above, not twice (4 = 4)
            rec("medium", None),                                # a range: counted apart
            rec("medium", 1, close="2026-01-01T00:00:00Z"),     # window of zero seconds: counted apart
            rec("medium", 1, close="2025-12-31T00:00:00Z")]     # close before the claim: counted apart
    counts, apart = ff.exceed_counts(recs, "close")
    assert counts["simple"] == {"n": 2, "above": 1, "twice": 0}
    assert counts["complex"] == {"n": 2, "above": 2, "twice": 1}
    assert counts["medium"] == {"n": 0, "above": 0, "twice": 0}
    assert counts["all"] == {"n": 4, "above": 3, "twice": 1}
    assert apart == {"no_estimate": 1, "no_end": 0, "not_positive": 2}


def test_merge_window_leaves_out_records_without_a_merge_end():
    merged = rec(estimate=3, end="2026-01-01T01:00:00Z", end_kind="last-linked-pr-merge")
    counts, apart = ff.exceed_counts([merged, rec(estimate=3)], "merge")
    assert counts["all"] == {"n": 1, "above": 1, "twice": 1} and apart["no_end"] == 1


# ---- clusters and the 16-hour table ----

def test_clusters_count_values_per_word_and_ranges_apart():
    recs = [rec("medium", "8"), rec("medium", "8.0"), rec("simple", "0.5"), rec("complex", 12), rec("medium", None), rec("weird", 12)]
    values, ranges = ff.clusters(recs)
    assert ranges == 1
    assert list(values) == [D("0.5"), D(8), D(12)]
    assert values[D(8)] == Counter({"all": 2, "medium": 2})
    assert values[D(12)] == Counter({"all": 2, "complex": 1, "other": 1})
    assert ff.plain(D("8.0")) == "8" and ff.plain(D("0.50")) == "0.5" and ff.plain(D(12)) == "12"


def test_side_of_the_line_is_whole_seconds():
    assert ff.side(D(16)) == "under"           # exactly at the line counts as at or under
    assert ff.side(D("16.0001")) == "under"    # 57600.36 s floors to 57600
    assert ff.side(D("16.000278")) == "over"   # 57601 s
    assert ff.side(D("15.9")) == "under"


def test_two_sided_table_counts_each_cell_and_skips_missing_numbers():
    rows = [{"e": 8, "m": 3}, {"e": 8, "m": 20}, {"e": 40, "m": 3}, {"e": 40, "m": 17}, {"e": 16, "m": 16}, {"e": None, "m": 5}, {"e": 8, "m": None}]
    cells = ff.two_sided(rows, lambda r: None if r["e"] is None else D(r["e"]), lambda r: None if r["m"] is None else D(r["m"]))
    assert cells == Counter({("under", "under"): 2, ("under", "over"): 1, ("over", "under"): 1, ("over", "over"): 1})
    assert ff.two_sided([], lambda r: r, lambda r: r) == Counter()


# ---- the identity check and overhead sums ----

def sec_hours(s):
    return active_time.hours(s)


def complete(span, union, human, interruption, downtime, other, cap=300):
    def entry(field, value):
        return [{"idle_seconds": cap, field: sec_hours(value) if value is not None else None}]
    return {"record_key": "x", "event_span_hours": None if span is None else sec_hours(span),
            "active_hours_by_threshold": [{"idle_seconds": cap, "union_hours": sec_hours(union), "summed_hours": sec_hours(union)}],
            "human_wait_hours_by_threshold": entry("hours", human), "interruption_hours_by_threshold": entry("hours", interruption),
            "downtime_hours_by_threshold": entry("hours", downtime), "other_idle_hours_by_threshold": entry("hours", other)}


def test_identity_check_holds_in_whole_seconds_despite_rounded_hours():
    # 1111 + 1234 + 2345 + 1311 + 321 = 6322 s; each hours value is rounded to six decimals, the comparison is in seconds
    good = complete(6322, 1111, 1234, 2345, 1311, 321)
    off_by_one = complete(6322, 1111, 1234, 2345, 1311, 322)
    null_span = complete(None, 1, 1, 1, 1, 1)
    out = ff.identity_check([good, off_by_one, null_span], [300])
    assert out["records"] == 3 and out["checked"] == 2 and out["null_span"] == 1 and out["failed_records"] == 1
    assert out["per_threshold"][300] == {"checked": 2, "failed": 1}
    assert ff.identity_check([good], [300])["failed_records"] == 0


def test_identity_check_fails_when_one_bucket_is_dropped():
    r = complete(6000, 1000, 2000, 1500, 1000, 500)
    assert ff.identity_check([r], [300])["failed_records"] == 0
    r["other_idle_hours_by_threshold"] = [{"idle_seconds": 300, "hours": sec_hours(0)}]
    assert ff.identity_check([r], [300])["failed_records"] == 1


def test_pooled_overhead_sums_in_seconds_and_counts_shares_above_one():
    a = complete(10000, 1000, 2000, 4000, 3000, 0)   # overhead 9000 over active 1000: share 9, interruption largest
    b = complete(6000, 4000, 1000, 500, 500, 0)      # overhead 2000 over active 4000: share 0.5, human wait largest
    out = ff.pooled_overhead([a, b], [300])[0]
    assert out["sums"]["active"] == 5000 and out["sums"]["overhead"] == 11000
    assert out["sums"]["human_wait"] == 3000 and out["sums"]["interruption"] == 4500 and out["sums"]["downtime"] == 3500
    assert out["above_active"] == 1 and out["interruption_largest"] == 1 and out["n_shares"] == 2
    assert out["shares"]["min"] == D("0.5") and out["shares"]["max"] == D(9)
    assert ff.pct(11000, 5000) == "220.0" and ff.pct(1, 3) == "33.3" and ff.pct(1, 0) == "-"


# ---- reading the local sample ----

SCOUT = """# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude

## Claim

- Issue: #339

### First guesses

- Complexity: Complex: reasons
- Type: feature
"""


def test_parse_scout_and_summary_and_pairing():
    sc = ff.parse_scout(SCOUT)
    assert sc == {"mode": "claim", "issue": 339, "guess": "complex", "marker": False}
    assert ff.parse_scout(SCOUT.replace("- Mode: claim", "- Mode: create"))["mode"] == "create"
    assert ff.parse_scout("- Mode: claim\n- Issue: #5\n### First guesses\n\n- Type: bug\n")["guess"] is None
    assert ff.parse_scout(SCOUT + "\nfile ob-442/T1.txt\n")["marker"] is True
    sm = ff.parse_summary("- Issue: https://github.com/IronbellyOrg/IronClaude/issues/339\n- Complexity: simple (rubric)\n")
    assert sm == {"issue": 339, "word": "simple", "marker": False}
    pairs = ff.pair_up([sc, dict(sc, issue=7, mode="create"), dict(sc, issue=8)], [sm, dict(sm, issue=7), dict(sm, issue=9)])
    assert pairs == [{"issue": 339, "guess": "complex", "word": "simple", "throwaway": False}]


def test_parse_scout_ignores_a_complexity_line_before_the_first_guesses():
    text = "- Mode: claim\n- Issue: #1\n- Complexity: simple\n### First guesses\n\n- Complexity: medium: x\n"
    assert ff.parse_scout(text)["guess"] == "medium"


# ---- quoted figures, number check and rendering ----

def test_quoted_numbers_are_read_from_the_phrase_and_the_phrase_must_exist():
    text = "table: complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24); #346 and #394"
    assert ff.quoted_numbers(text, "complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24)") == [D("16.2"), D("8.7"), D("43.8"), D("373.1"), D(24)]
    assert ff.quoted_numbers(text, "#346 and #394") == [D(346), D(394)]
    with pytest.raises(ValueError):
        ff.quoted_numbers(text, "medium 8.0 h")


def test_number_tokens_skip_names_dates_ranges_and_codes():
    tokens = ff.number_tokens("n 24, 3.5 hours, 1800 s, 5, 10 and 15. Date 2026-11-28, snapshot 4ee616f7a807, owner value O-3, E-10, p25, 16-hour, 3x")
    assert tokens == {"24", "3.5", "1800", "5", "10", "15"}


META = {"floors": [5, 10, 15], "thresholds": [300, 900, 1800], "line_hours": 16, "interruption_bound_seconds": 7200, "n_only": 2}
ANN = "n 24; source dataset/x/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin."


def test_check_reports_a_typed_number_and_form_faults():
    figures = {"meta": META, "text": {"a": f"Count 24 and share 0.213. {ANN}"}}
    assert ff.check(f"Count 24 and share 0.213. {ANN}\n", figures) == []
    assert ff.check(f"Count 25. {ANN}\n", figures) == ["number not in the figures output: 25"]
    assert ff.check(f"```text\nn 99\n```\nCount 24. {ANN}\n", figures) == []
    problems = ff.check("a — b \nline\n\n", figures)
    assert "an em dash" in problems and "trailing spaces" in problems
    assert "the file does not end with exactly one newline" in problems
    assert ff.check("{{open}}\n", figures) == ["an unfilled placeholder"]
    assert ff.check("fine\n", figures, template_text="prose with 7 typed {{a}}\n") == ["number typed in the template: 7"]


# ---- the figure constructor and the coverage lint (T12.AC1) ----

def test_fig_takes_a_population_not_a_number_and_states_n_source_and_thin_status():
    line = ff.fig("Simple or medium features with an estimate over 16 hours: 0 of 8", ["f"] * 8, "dataset/x/dataset.jsonl", [5, 10, 15])
    assert line == ("Simple or medium features with an estimate over 16 hours: 0 of 8. n 8; source dataset/x/dataset.jsonl; "
                    "thin status at the floors 5, 10 and 15: thin at 10, 15.")
    assert ff.n_cells(["a", "b"], [5, 10, 15]) == [2, "n only"] and ff.n_cells({1: 1, 2: 2, 3: 3}, [5, 10, 15]) == [3, "thin at 5, 10, 15"]
    for bad in (8, 8.0, D(8), "8"):
        with pytest.raises(TypeError):
            ff.fig("x", bad, "a.json", [5, 10, 15])
    with pytest.raises(ValueError):
        ff.fig("x", [], "not a file; either", [5, 10, 15])


def test_a_line_with_a_count_and_no_thin_status_fails_the_lint():
    assert ff.coverage_problems(f"Records with a window: 7. {ANN}\n", META) == []
    no_thin = "Records with a window: 7. n 7; source dataset/x/dataset.jsonl.\n"
    assert ff.coverage_problems(no_thin, META) == ["line 1: figure 7 has no n, source and thin status of its own"]
    assert ff.coverage_problems("Records with a window: 7.\n", META) == ["line 1: figure 7 has no n, source and thin status of its own"]
    # a second figure after the last annotation of a line is not covered by it
    assert ff.coverage_problems(f"First: 7. {ANN} Second: 9.\n", META) == ["line 1: figure 9 has no n, source and thin status of its own"]
    # an x of y must be followed by the n that is y, and the status must follow from the n
    assert ff.coverage_problems(f"Share: 7 of 55. {ANN}\n", META) == ["line 1: '7 of 55' is followed by n 24, not n 55"]
    wrong = ANN.replace("not thin", "thin at 15")
    assert ff.coverage_problems(f"Count: 7. {wrong}\n", META) == ["line 1: thin status 'thin at 15' does not follow from n 24"]
    # headings, dates, code spans, fenced blocks and policy phrases need nothing
    text = ("## Features at the 16-hour line\n\nOn 2026-11-28 `p25 7` at the floors 5, 10 and 15, thin at 10, 15, idle 300 s, "
            "(300, 900, 1800 seconds), 7200 seconds, 16 hours, n is 2 or less.\n\n```text\nn 99\n```\n")
    assert ff.coverage_problems(text, META) == []
    # a policy number outside its own phrase is a figure
    assert ff.coverage_problems("Idle 13 s and 16 files.\n", META) != []


def test_table_rows_with_figures_need_n_thin_status_and_a_source():
    good = ("Source: `dataset/x/dataset.jsonl`.\n\n| Class | n records | Equal | Thin status (floors 5, 10 and 15) |\n| --- | --- | --- | --- |\n"
            "| a | 7 | 3 | thin at 10, 15 |\n| b | 30 | 3 | not thin |\n")
    assert ff.coverage_problems(good, META) == []
    no_thin = "Source: `a.json`.\n\n| Class | n records | Equal |\n| --- | --- | --- |\n| a | 7 | 3 |\n"
    assert ff.coverage_problems(no_thin, META)[0].startswith("line 5: figure 7 in a table row")
    no_source = good.replace("Source: `dataset/x/dataset.jsonl`.\n\n", "")
    assert len(ff.coverage_problems(no_source, META)) == 2
    with_column = no_source.replace("| Thin status (floors 5, 10 and 15) |", "| Thin status (floors 5, 10 and 15) | Source |").replace(
        "| --- | --- | --- | --- |", "| --- | --- | --- | --- | --- |").replace("thin at 10, 15 |", "thin at 10, 15 | a.json |").replace("not thin |", "not thin | b.md |")
    assert ff.coverage_problems(with_column, META) == []
    wrong_status = good.replace("| a | 7 | 3 | thin at 10, 15 |", "| a | 7 | 3 | not thin |")
    assert ff.coverage_problems(wrong_status, META) == ["line 5: thin status 'not thin' does not follow from n 7"]
    # a row without a figure is left alone, and the policy table is not a figure table
    assert ff.coverage_problems("| Quoted | n |\n| --- | --- |\n| E-12 | - |\n", META) == []
    assert ff.coverage_problems("| Owner value | Stored as in policy.json |\n| --- | --- |\n| O-1 | [300, 900] |\n| O-5 | 4 |\n", META) == []


THIN_N = "Thin status of n (floors 5, 10 and 15)"
THIN_LOWER = "Thin status of n of lower class (floors 5, 10 and 15)"


def test_a_table_with_two_n_columns_and_one_thin_column_fails():
    two_n = ("Source: `a.json`.\n\n| Class | n | n of lower class | Thin status (floors 5, 10 and 15) |\n| --- | --- | --- | --- |\n"
             "| a | 16 | 3 | not thin |\n")
    problems = ff.coverage_problems(two_n, META)
    assert any("has no thin status column of its own" in p for p in problems)
    assert any("pairs with no single n column" in p for p in problems)
    # one Thin column per n column, each named after its n column, passes; a dash status sits only beside an n of a dash
    paired = (f"Source: `a.json`.\n\n| Class | n | {THIN_N} | n of lower class | {THIN_LOWER} |\n| --- | --- | --- | --- | --- |\n"
              "| a | 16 | not thin | 3 | thin at 5, 10, 15 |\n| b | 4 | thin at 5, 10, 15 | - | - |\n")
    assert ff.coverage_problems(paired, META) == []
    assert ff.coverage_problems(paired.replace("| 3 | thin at 5, 10, 15 |", "| 3 | n only |"), META) == [
        "line 5: thin status 'n only' does not follow from n 3"]
    assert ff.coverage_problems(paired.replace("| - | - |", "| - | thin at 15 |"), META) == ["line 6: thin status 'thin at 15' sits beside an n of '-'"]


def test_a_printed_p50_beside_the_status_n_only_fails():
    base = f"Source: `a.json`.\n\n| Class | n | {THIN_N} | p50 | p75 |\n| --- | --- | --- | --- | --- |\n| a | 16 | not thin | 15.301 | 27.293 |\n"
    assert ff.coverage_problems(base, META) == []
    problems = ff.coverage_problems(base.replace("| not thin |", "| n only |"), META)
    assert "line 5: thin status 'n only' does not follow from n 16" in problems
    assert sum("printed beside the status 'n only' of its n" in p for p in problems) == 2  # the p50 and the p75
    # a status that is right for its n still fails when a number is printed under it
    right_status = ff.coverage_problems(base.replace("| 16 | not thin |", "| 2 | n only |"), META)
    assert len(right_status) == 2 and all("printed beside the status 'n only' of its n" in p for p in right_status)
    assert ff.coverage_problems(base.replace("| 16 | not thin | 15.301 | 27.293 |", "| 2 | n only | n only | n only |"), META) == []


def test_a_row_with_n_10_and_the_status_thin_at_10_and_15_fails():
    base = f"Source: `a.json`.\n\n| Class | n | {THIN_N} |\n| --- | --- | --- |\n| a | 10 | thin at 15 |\n"
    assert ff.coverage_problems(base, META) == []
    assert ff.coverage_problems(base.replace("thin at 15", "thin at 10, 15"), META) == ["line 5: thin status 'thin at 10, 15' does not follow from n 10"]


def toy_table():
    def klass(word, merge, close, active):
        stats = lambda xs: tb.stats([D(str(x)) for x in xs])  # noqa: E731
        return {"issue_type": "Feature", "complexity": word, "elapsed_merge_hours": stats(merge), "elapsed_close_hours": stats(close),
                "by_threshold": [{"idle_seconds": 300, "active_hours": stats(active)}]}

    classes = [klass("simple", [1, 2], [1, 2], []), klass("medium", [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], [3]),
               klass("complex", list(range(1, 17)), list(range(1, 17)), [1, 2, 3])]
    family = {"name": "evidence_only", "class_key": ["issue_type", "recorded_complexity_word"], "words": ["simple", "medium", "complex"],
              "classes": classes, "ratios": tb.ratios(classes, ("simple", "medium", "complex"))}
    return {"families": [family], "floors": [5, 10, 15]}


def test_class_rows_give_each_n_its_own_status_and_equal_the_report():
    table = toy_table()
    rows = ff.class_rows(table, [5, 10, 15])
    report = "\n".join(tb.complexity_section(table))
    ff.check_class_rows(rows, report)
    new = {(r[2][0], r[2][1]): [str(x) for x in r[3]] for r in rows}
    # complexity, figure, n, status, p50, p75, lower class, n lower, status lower, n of ratio, ratio, status of ratio
    assert new[("simple", "elapsed hours at merge")][2:] == ["2", "n only", "n only", "n only", "-", "-", "-", "-", "-", "-"]
    medium = new[("medium", "elapsed hours at merge")]
    assert medium[2:4] == ["6", "thin at 10, 15"] and medium[4] != "n only" and medium[6:] == ["simple", "2", "n only", "2", "n only", "n only"]
    big = new[("complex", "elapsed hours at merge")]
    assert big[2:4] == ["16", "not thin"] and big[6:9] == ["medium", "6", "thin at 10, 15"] and big[9] == "6" and big[10] != "n only" and big[11] == "thin at 10, 15"
    # a changed cell of the stored report stops generation
    for old, changed in (("| medium | elapsed hours at merge | 6 |", "| medium | elapsed hours at merge | 7 |"),
                         ("| complex | elapsed hours at merge | 16 |", "| complex | elapsed hours at merge | 16 | 0.001 |")):
        with pytest.raises(ValueError):
            ff.check_class_rows(rows, report.replace(old, changed))
    with pytest.raises(ValueError):
        ff.check_class_rows(rows[:-1], report)
    # the tables built from the rows pass the coverage lint
    text = ff.class_tables_text(rows, lambda what: f"Thin status of {what} (floors 5, 10 and 15)", "Source: `a.json`.")
    assert ff.coverage_problems(text, META) == []


def test_the_simple_or_medium_over_16_hours_figure_has_n_8_and_is_thin_at_10_and_15():
    findings = FINDINGS.read_text(encoding="utf-8") if FINDINGS.is_file() else None
    if findings is None:
        pytest.skip("findings not generated yet")
    lines = [ln for ln in findings.splitlines() if ln.startswith("- Simple or medium features with an estimate over 16 hours")]
    assert len(lines) == 1
    assert "of 8 simple and medium features" in lines[0] and " n 8; source dataset/" in lines[0]
    assert lines[0].endswith("thin status at the floors 5, 10 and 15: thin at 10, 15.")


def test_render_fills_placeholders_and_refuses_unknown_ones():
    figures = {"text": {"a": "one", "b": "x\n\n\n\ny   "}}
    assert ff.render(figures, "{{a}} and {{b}}\n\n\n") == "one and x\n\ny\n"
    with pytest.raises(ValueError):
        ff.render(figures, "{{missing}}")


def test_strings_of_walks_text_and_numbers_but_not_booleans():
    got = list(ff.strings_of({"k": ["a", 5, D("1.5"), True, {"z": "q"}]}))
    assert got == ["k", "a", "5", "1.5", "z", "q"]


def test_section_of_and_trim():
    text = "## A\n\nx\n\n## B\n\ny\n\n"
    assert ff.trim(ff.section_of(text, "A")) == ["x"]
    assert ff.trim(ff.section_of(text, "B")) == ["y"]
    assert ff.top_folder("a/b/c.py") == "a" and ff.top_folder("README.md") == "(root)"


# ---- the committed files agree with each other ----

FINDINGS = ESTIMATION / "evidence" / ff.FINDINGS_FILE
FIGURES = ESTIMATION / "evidence" / ff.FIGURES_FILE
TEMPLATE = Path(ff.__file__).resolve().parent / ff.TEMPLATE


@pytest.mark.skipif(not (FINDINGS.is_file() and FIGURES.is_file()), reason="findings not generated yet")
def test_committed_findings_pass_the_machine_check_and_match_the_template():
    figures = json.loads(FIGURES.read_text(encoding="utf-8"))
    findings = FINDINGS.read_text(encoding="utf-8")
    assert ff.check(findings, figures, TEMPLATE.read_text(encoding="utf-8")) == []
    assert ff.render(figures, TEMPLATE.read_text(encoding="utf-8")) == findings
    assert "non-public" in findings and "Overhead on top of working time" in findings
    assert "How projected time varies with complexity" in findings


@pytest.mark.skipif(not (FINDINGS.is_file() and FIGURES.is_file()), reason="findings not generated yet")
def test_rendered_findings_pass_check_with_zero_problems_and_the_coverage_lint():
    figures = json.loads(FIGURES.read_text(encoding="utf-8"))
    findings = FINDINGS.read_text(encoding="utf-8")
    assert ff.coverage_problems(findings, figures["meta"]) == []
    assert len(ff.check(findings, figures, TEMPLATE.read_text(encoding="utf-8"))) == 0
    # the lint is not vacuous on the real file: removing the thin status of one figure makes it fail by line number
    broken = findings.replace("; thin status at the floors 5, 10 and 15: not thin.", ".", 1)
    assert ff.coverage_problems(broken, figures["meta"])


@pytest.mark.skipif(not FINDINGS.is_file(), reason="findings not generated yet")
def test_rendered_feature_row_shows_each_n_with_its_own_status():
    rows = [ln for ln in FINDINGS.read_text(encoding="utf-8").splitlines() if ln.startswith("| complex | elapsed hours at merge | 16 |")]
    assert len(rows) == 1
    cells = [c.strip() for c in rows[0].strip("|").split("|")]
    # n 16 is not thin; the lower class (n 2) and the ratio (smaller of 16 and 2, so n 2) are n only and print no ratio
    assert cells[2:4] == ["16", "not thin"]
    assert cells[6:] == ["not-complex", "2", "n only", "2", "n only", "n only"]


RAW_INDEX = ESTIMATION / "dataset" / "4af79006e845" / "raw" / ff.RAW_FOLDER / "index" / "index.json"


@pytest.mark.skipif(not (ESTIMATION / "local" / ff.SNAPSHOT / "dataset.jsonl").is_file(), reason="local files are not in this checkout")
@pytest.mark.skipif(not RAW_INDEX.is_file(), reason="the stored raw data is not present")
def test_saved_figures_equal_a_fresh_computation():
    fresh = ff.compute(ESTIMATION)
    saved = json.loads(FIGURES.read_text(encoding="utf-8"))
    assert json.loads(json.dumps(fresh, ensure_ascii=False)) == saved


def test_table_flag_text_is_the_one_the_findings_use():
    assert ff.status(2, [5, 10, 15]) == tb.flag(2, [5, 10, 15]) == "n only"
    assert ff.status(7, [5, 10, 15]) == "thin at 10, 15"
    assert ff.floors_text([5, 10, 15]) == "5, 10 and 15"
