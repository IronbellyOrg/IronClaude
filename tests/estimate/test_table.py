import json
import re
import shutil
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

import pytest

from superclaude.cli.estimate import build_dataset as bd
from superclaude.cli.estimate import table as tb

REPO_ROOT = Path(__file__).resolve().parents[2]
ESTIMATION = REPO_ROOT / ".dev" / "estimation"
POLICY = json.loads((ESTIMATION / "policy.json").read_text())
THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]
SID = "abc123def456"


def dec(x):
    return Decimal(x).quantize(tb.Q)


def stamp(hours):
    return (datetime(2026, 1, 1) + timedelta(hours=float(hours))).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )


def rec(
    n,
    itype="Feature",
    word="simple",
    merge=None,
    close=1,
    active=None,
    wait=0,
    intr=0,
    down=0,
):
    """A record that starts at hour 0; ``merge`` None makes it a close-only record; ``active`` None is partial coverage."""
    complete = active is not None

    def per(field, value):
        return [
            {"idle_seconds": T, field: dec(value) if complete else None}
            for T in THRESHOLDS
        ]

    return {
        "record_key": f"ironbellyorg/ironclaude#{n}",
        "issue_url": f"https://github.com/IronbellyOrg/IronClaude/issues/{n}",
        "issue_number": n,
        "issue_type": itype,
        "claim_complexity": word,
        "start_at": stamp(0),
        "closed_at": stamp(close),
        "end_at": stamp(close if merge is None else merge),
        "end_kind": "close" if merge is None else "last-linked-pr-merge",
        "elapsed_hours": dec(close if merge is None else merge),
        "active_coverage": "complete" if complete else "partial",
        "active_hours_by_threshold": [
            {
                "idle_seconds": T,
                "union_hours": dec(active) if complete else None,
                "summed_hours": dec(active) if complete else None,
            }
            for T in THRESHOLDS
        ],
        "human_wait_hours_by_threshold": per("hours", wait),
        "interruption_hours_by_threshold": per("hours", intr),
        "downtime_hours_by_threshold": per("hours", down),
    }


def population():
    """Five simple and five medium Feature records with complete coverage (hand-computed below), three others."""
    recs = []
    for i in range(
        1, 6
    ):  # simple: merge i, close i + 0.5, active i, wait 25 %, interruption 10 %, downtime 5 %
        recs.append(
            rec(
                i,
                word="simple",
                merge=i,
                close=i + 0.5,
                active=i,
                wait=0.25 * i,
                intr=0.1 * i,
                down=0.05 * i,
            )
        )
    for i in range(
        1, 6
    ):  # medium: merge 2i, close 2i + 1, active 3i, wait 50 %, interruption 10 %, downtime 0
        recs.append(
            rec(
                5 + i,
                word="medium",
                merge=2 * i,
                close=2 * i + 1,
                active=3 * i,
                wait=1.5 * i,
                intr=0.3 * i,
            )
        )
    recs.append(rec(11, "Bug", "simple", merge=7, close=8))
    recs.append(rec(12, None, "complex", merge=None, close=9))
    recs.append(rec(13, "Feature", "complex", merge=3, close=4))
    return recs


def snapshot(tmp_path, recs, non_public=4):
    root = tmp_path / "estimation"
    folder = root / "dataset" / SID
    folder.mkdir(parents=True)
    shutil.copy(ESTIMATION / "policy.json", root / "policy.json")
    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
    manifest = {
        "snapshot_id": SID,
        "policy_sha256": digest,
        "repositories": [
            {"repository": "o/pub", "visibility": "public", "included": len(recs)},
            {
                "repository": "o/priv",
                "visibility": "non_public",
                "included": non_public,
            },
        ],
    }
    (folder / "manifest.json").write_text(json.dumps(manifest))
    (folder / "dataset.jsonl").write_text(bd.jsonl(recs))
    return folder


def built(tmp_path, recs=None, **kw):
    folder = snapshot(tmp_path, recs if recs is not None else population())
    return folder, tb.run(folder, **kw)


def classes(table, family=0):
    return {
        (c["issue_type"], c["complexity"]): c
        for c in table["families"][family]["classes"]
    }


def at_idle(c, idle):
    return next(e for e in c["by_threshold"] if e["idle_seconds"] == idle)


def section(text, heading):
    body = text.split(f"\n{heading}\n", 1)[1]
    return re.split(r"\n## ", body, 1)[0]


def rows(text):
    return [
        [c.strip() for c in ln.strip("|").split("|")]
        for ln in text.splitlines()
        if ln.startswith("| ")
        and not ln.startswith("| ---")
        and not ln.startswith("| Class")
        and not ln.startswith("| Complexity")
    ]


# ---- quantiles ----


def test_quantiles_are_the_nearest_rank_elements_of_a_fixed_list():
    s = tb.stats(
        [17, 3, 9, 1, 13, 5, 11, 7, 15]
    )  # sorted 1, 3, ..., 17; indices floor(8 * 0.25), floor(8 * 0.5), floor(8 * 0.75)
    assert s == {"n": 9, "min": 1, "p25": 5, "p50": 9, "p75": 13, "max": 17}
    s = tb.stats(
        [60, 10, 50, 20, 40, 30]
    )  # n 6: indices floor(5 * 0.25) = 1, floor(2.5) = 2, floor(3.75) = 3
    assert (s["p25"], s["p50"], s["p75"]) == (20, 30, 40)


def test_n_of_zero_one_and_two():
    assert tb.stats([]) == {
        "n": 0,
        "min": None,
        "max": None,
        "p25": None,
        "p50": None,
        "p75": None,
    }
    assert tb.stats([8]) == {"n": 1, "min": 8, "max": 8, "p25": 8, "p50": 8, "p75": 8}
    # n 2: floor(0.25) = floor(0.5) = floor(0.75) = 0, so every quantile is the smaller value
    assert tb.stats([8, 4]) == {
        "n": 2,
        "min": 4,
        "max": 8,
        "p25": 4,
        "p50": 4,
        "p75": 4,
    }


def test_a_class_with_all_values_equal():
    s = tb.stats([Decimal("2.500000")] * 7)
    assert s["n"] == 7 and {s["min"], s["p25"], s["p50"], s["p75"], s["max"]} == {
        Decimal("2.500000")
    }


def test_the_quantile_names_come_from_the_policy():
    assert [q for q, _ in tb.QUANTILES] == POLICY["range_quantiles"]["illustration"]
    changed = json.loads(json.dumps(POLICY))
    changed["range_quantiles"]["illustration"] = ["p10", "p50"]
    with pytest.raises(tb.TableError):
        tb.build_table([], changed, {"snapshot_id": SID, "repositories": []})


# ---- figures per class ----


def test_class_figures_equal_hand_computed_values(tmp_path):
    _, table = built(tmp_path)
    simple, medium = (
        classes(table)[("Feature", "simple")],
        classes(table)[("Feature", "medium")],
    )
    assert simple["n_records"] == 5
    assert simple["elapsed_merge_hours"] == {
        "n": 5,
        "min": dec(1),
        "p25": dec(2),
        "p50": dec(3),
        "p75": dec(4),
        "max": dec(5),
    }
    assert simple["elapsed_close_hours"]["p50"] == dec("3.5") and medium[
        "elapsed_close_hours"
    ]["p50"] == dec(7)
    assert at_idle(simple, 900)["active_hours"] == {
        "n": 5,
        "min": dec(1),
        "p25": dec(2),
        "p50": dec(3),
        "p75": dec(4),
        "max": dec(5),
    }
    assert at_idle(medium, 900)["active_hours"]["p50"] == dec(9)


def test_the_class_to_class_p50_ratio_with_both_n(tmp_path):
    _, table = built(tmp_path)
    found = {
        (r["complexity"], r["figure"], r["idle_seconds"]): r
        for r in table["families"][0]["ratios"]
        if r["issue_type"] == "Feature"
    }
    merge = found[("medium", "elapsed_merge_hours", None)]  # 6 / 3
    assert merge["ratio"] == dec(2) and (
        merge["n"],
        merge["n_lower"],
        merge["lower_complexity"],
    ) == (5, 5, "simple")
    assert found[("medium", "elapsed_close_hours", None)]["ratio"] == dec(2)  # 7 / 3.5
    for idle in THRESHOLDS:
        assert found[("medium", "active_hours", idle)]["ratio"] == dec(3)  # 9 / 3
    top = found[
        ("complex", "elapsed_merge_hours", None)
    ]  # Feature / complex holds one record: 3 / 6, with n 1 beside n 5
    assert top["ratio"] == dec("0.5") and (
        top["n"],
        top["n_lower"],
        top["lower_complexity"],
    ) == (1, 5, "medium")
    assert not any(
        r["complexity"] == "simple" for r in table["families"][0]["ratios"]
    )  # the lowest word has no lower class


def test_a_ratio_to_an_empty_or_zero_lower_p50_is_null(tmp_path):
    recs = [
        rec(1, word="simple", merge=0, close=1),
        rec(2, word="medium", merge=4, close=5),
    ]
    _, table = built(tmp_path, recs)
    merge = next(
        r
        for r in table["families"][0]["ratios"]
        if r["figure"] == "elapsed_merge_hours"
    )
    assert merge["ratio"] is None and (merge["n"], merge["n_lower"]) == (1, 1)
    active = next(
        r for r in table["families"][0]["ratios"] if r["figure"] == "active_hours"
    )
    assert active["ratio"] is None and (active["n"], active["n_lower"]) == (0, 0)


def test_overhead_share_is_overhead_hours_over_active_hours(tmp_path):
    _, table = built(tmp_path)
    simple, medium = (
        classes(table)[("Feature", "simple")],
        classes(table)[("Feature", "medium")],
    )
    e = at_idle(simple, 1800)
    assert e["overhead_hours"]["p50"] == dec(
        "1.2"
    )  # (0.75 + 0.3 + 0.15) for the record with 3 active hours
    assert e["overhead_share"] == {
        "n": 5,
        "min": dec("0.4"),
        "p25": dec("0.4"),
        "p50": dec("0.4"),
        "p75": dec("0.4"),
        "max": dec("0.4"),
    }
    assert (
        e["human_wait_share"]["p50"],
        e["interruption_share"]["p50"],
        e["downtime_share"]["p50"],
    ) == (dec("0.25"), dec("0.1"), dec("0.05"))
    assert (
        at_idle(medium, 300)["overhead_share"]["p50"] == dec("0.6")
        and at_idle(medium, 300)["downtime_hours"]["p50"] == 0
    )


def test_share_is_computed_in_whole_seconds_and_a_zero_active_record_has_none():
    assert tb.share(dec("0.333333"), dec(1)) == dec("0.333333")
    assert tb.share(dec(1), dec(0)) is None
    zero = tb.figures(rec(1, merge=1, close=1, active=0, wait=0), THRESHOLDS)[
        "by_threshold"
    ][900]
    assert (
        "overhead_share" not in zero
        and zero["overhead_hours"] == 0
        and zero["active_hours"] == 0
    )


def test_only_complete_records_enter_the_active_and_overhead_figures(tmp_path):
    _, table = built(tmp_path)
    bug = classes(table)[("Bug", "simple")]
    assert (
        bug["n_records"] == 1
        and bug["elapsed_merge_hours"]["n"] == 1
        and at_idle(bug, 900)["active_hours"]["n"] == 0
    )
    assert at_idle(bug, 900)["overhead_share"]["p50"] is None


def test_close_only_records_have_the_close_end_but_not_the_merge_end(tmp_path):
    _, table = built(tmp_path)
    c = classes(table)[(tb.NO_TYPE, "complex")]
    assert c["elapsed_merge_hours"]["n"] == 0 and c["elapsed_close_hours"][
        "p50"
    ] == dec(9)
    assert table["counts"] == {
        "records": 13,
        "active_authoritative": 10,
        "elapsed_only": 3,
        "elapsed_merge": 12,
        "elapsed_close": 13,
        "non_public_records_not_included": 4,
    }


def test_class_order_is_fixed_with_no_type_last_and_complexity_words_in_order(tmp_path):
    recs = [
        rec(1, None, "simple"),
        rec(2, "Feature", "complex"),
        rec(3, "Bug", "medium"),
        rec(4, "Feature", "simple"),
        rec(5, "Bug", "simple"),
        rec(6, "Feature", None),
    ]
    _, table = built(tmp_path, recs)
    assert [
        (c["issue_type"], c["complexity"]) for c in table["families"][0]["classes"]
    ] == [
        ("Bug", "simple"),
        ("Bug", "medium"),
        ("Feature", "simple"),
        ("Feature", "complex"),
        ("Feature", None),
        (tb.NO_TYPE, "simple"),  # the records with no type: after the typed classes
        (None, "simple"),  # then the pooled rows, one per complexity word
        (None, "medium"),
        (None, "complex"),
    ]


def test_the_no_type_key_cannot_collide_with_any_issue_type_name(tmp_path):
    # a real type that happens to be spelled like a placeholder is a class of its own
    recs = [
        rec(1, "(no type)", "simple"),
        rec(2, "no type", "simple"),
        rec(3, None, "simple"),
        rec(4, "Bug", "simple"),
    ]
    _, table = built(tmp_path, recs)
    by = classes(table)
    assert tb.NO_TYPE is False  # JSON false: not a string, not null
    assert by[("(no type)", "simple")]["n_records"] == 1
    assert by[("no type", "simple")]["n_records"] == 1
    assert by[(tb.NO_TYPE, "simple")]["n_records"] == 1  # only the untyped record
    assert by[(None, "simple")]["n_records"] == 4  # the pooled row holds all four
    assert tb.type_label(tb.NO_TYPE) == "no type" and tb.type_label(None) == "all types"
    assert tb.type_label("(no type)") == "(no type)"


def test_the_pooled_row_of_a_word_holds_every_record_of_it_and_no_type_is_a_class(
    tmp_path,
):
    # two Feature, two Bug and one untyped record of the same word: five eligible records
    recs = [
        rec(1, "Feature", "simple"),
        rec(2, "Feature", "simple"),
        rec(3, "Bug", "simple"),
        rec(4, "Bug", "simple"),
        rec(5, None, "simple"),
        rec(6, "Feature", "medium"),
    ]
    folder, table = built(tmp_path, recs)
    by = classes(table)
    assert by[(None, "simple")]["n_records"] == 5  # the all-types row
    assert by[(tb.NO_TYPE, "simple")]["n_records"] == 1  # only the untyped record
    assert by[("Feature", "simple")]["n_records"] == 2
    assert by[(None, "medium")]["n_records"] == 1
    # the pooled rows take part in the ratios, so the lookup's pooled step ratio exists
    ratios = {
        (r["issue_type"], r["complexity"]) for r in table["families"][0]["ratios"]
    }
    assert (None, "medium") in ratios
    report = (folder / "table-report.md").read_text()
    assert "all types / simple" in report and "no type / simple" in report


# ---- the allowance illustration ----


def test_the_allowance_illustration_follows_the_stored_rule(tmp_path):
    _, table = built(tmp_path)
    a = table["allowance_illustration"]
    # 10 complete records at the middle threshold; sorted shares, element floor(9 * 0.5) = 4
    assert (a["idle_seconds"], a["n"]) == (900, 10) and a["rule"] == POLICY[
        "standard_allowance"
    ]["illustration_rule"]
    assert a["percent"] == {
        "human_wait": 25,
        "interruption": 10,
        "downtime": 0,
        "overhead": 40,
    }
    assert a["median_share"]["overhead"] == dec("0.4")


def test_fewer_than_five_qualifying_records_give_no_illustration(tmp_path):
    folder, table = built(tmp_path, population()[:4] + population()[10:])
    assert (
        table["allowance_illustration"]["text"]
        == "no illustration: fewer than 5 records"
    )
    assert "percent" not in table["allowance_illustration"]
    assert "no illustration: fewer than 5 records" in section(
        (folder / "table-report.md").read_text(), "## Overhead on top of working time"
    )


def test_the_constants_match_the_stored_rule():
    assert (
        f"fewer than {tb.MIN_ILLUSTRATION} records"
        in POLICY["standard_allowance"]["illustration_rule"]
    )
    assert (
        tb.NO_ILLUSTRATION
        == f"no illustration: fewer than {tb.MIN_ILLUSTRATION} records"
    )


def test_percent_rounds_to_the_nearest_five_points_halves_up():
    assert [
        tb.round_percent(Decimal(x))
        for x in ("0.12", "0.125", "0.13", "0", "1.2", "0.024", "0.026")
    ] == [10, 15, 15, 0, 120, 0, 5]


# ---- files ----


def test_table_json_holds_no_issue_number_and_no_record_key(tmp_path):
    folder, _ = built(tmp_path)
    text = (folder / "table.json").read_text()
    assert (
        not re.search(r"#\d", text)
        and "record_key" not in text
        and "issues/" not in text
    )
    assert '"thin"' not in text
    assert text.endswith("}\n") and text.count("\n") == 1


def test_two_builds_are_byte_identical(tmp_path):
    folder, _ = built(tmp_path)
    first = {n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")}
    for n in first:
        (folder / n).unlink()
    tb.run(folder)
    assert {n: (folder / n).read_bytes() for n in first} == first
    assert first["table-report.md"].endswith(b"\n") and not first[
        "table-report.md"
    ].endswith(b"\n\n")
    assert not any(
        line != line.rstrip() for line in first["table-report.md"].decode().splitlines()
    )
    assert not re.search(
        r"20\d\d-\d\d-\d\dT", first["table.json"].decode()
    )  # no run timestamp


def test_the_first_paragraph_states_the_counts_and_the_public_only_rule(tmp_path):
    folder, _ = built(tmp_path)
    first = (folder / "table-report.md").read_text().split("\n\n")[1]
    assert (
        "13 records of public repositories" in first
        and "4 records of non-public repositories are not in it" in first
    )
    assert (
        "10 records have authoritative active hours" in first
        and "3 have elapsed time only" in first
    )
    assert (
        "at merge" in first
        and "at close" in first
        and "n 12" in first
        and "n 13" in first
    )


def test_the_report_states_n_for_every_class_and_both_clock_ends(tmp_path):
    folder, table = built(tmp_path)
    text = (folder / "table-report.md").read_text()
    sizes = rows(section(text, "## Sample sizes and thin classes"))
    assert len(sizes) == len(table["families"][0]["classes"]) and all(
        r[1].isdigit() for r in sizes
    )
    figs = rows(section(text, "## Elapsed hours and active hours per class"))
    assert all(r[2].isdigit() for r in figs)
    names = {r[1] for r in figs}
    assert {
        "elapsed hours at merge",
        "elapsed hours at close",
        "active hours, idle 900 s",
    } <= names


def test_thin_lists_for_each_floor_and_n_only(tmp_path):
    folder, _ = built(tmp_path)
    text = section(
        (folder / "table-report.md").read_text(), "## Sample sizes and thin classes"
    )
    lines = text.splitlines()

    def active_line(header):
        return next(lines[i + 1] for i, ln in enumerate(lines) if ln.startswith(header))

    t5, t10, t15 = (active_line(f"- Thin at floor {f}") for f in (5, 10, 15))
    assert (
        "Feature / simple" not in t5
        and "Bug / simple" in t5
        and "Feature / complex" in t5
    )  # n 5 is not below 5
    assert "Feature / simple" in t10 and "Feature / medium" in t15
    only = active_line("- Classes named `n only`")
    assert "Bug / simple (n 0)" in only and "Feature / simple" not in only
    merge_only = next(
        ln
        for ln in lines
        if ln.startswith("  - by n of elapsed hours at merge") and "n 1" in ln
    )
    assert (
        "Bug / simple (n 1)" in merge_only and "Feature / complex (n 1)" in merge_only
    )


def test_how_time_varies_with_complexity_states_n_ratio_and_thin_flags(tmp_path):
    folder, _ = built(tmp_path)
    text = section(
        (folder / "table-report.md").read_text(), "## How time varies with complexity"
    )
    table_rows = rows(text)
    assert table_rows and all(r[2].isdigit() for r in table_rows)
    feature = text.split("#### Feature\n", 1)[1].split("\n#### ", 1)[0]
    medium = next(
        r
        for r in rows(feature)
        if r[0] == "medium" and r[1] == "active hours, idle 900 s"
    )
    assert medium[2:] == [
        "5",
        "9.000",
        "12.000",
        "simple",
        "5",
        "3.000",
        "thin at 10, 15",
    ]
    merge = next(
        r
        for r in rows(feature)
        if r[0] == "medium" and r[1] == "elapsed hours at merge"
    )
    assert merge[3:8] == ["6.000", "8.000", "simple", "5", "2.000"]
    complex_row = next(
        r
        for r in rows(feature)
        if r[0] == "complex" and r[1] == "elapsed hours at merge"
    )
    assert complex_row[3] == "n only" and complex_row[5:8] == [
        "medium",
        "5",
        "n only",
    ]  # n 1 beside a lower class with n 5
    assert "#### no type" in text and "#### Bug" in text


def test_the_overhead_section_states_n_beside_each_figure_and_the_illustration(
    tmp_path,
):
    folder, _ = built(tmp_path)
    text = section(
        (folder / "table-report.md").read_text(), "## Overhead on top of working time"
    )
    body = rows(text.split("### Illustration")[0])
    assert body and all(r[3].isdigit() for r in body)
    assert {r[2] for r in body} >= {
        "human wait hours",
        "interruption hours",
        "downtime hours",
        "overhead hours",
        "overhead share (overhead / active hours)",
    }
    share_row = next(
        r
        for r in body
        if r[0] == "Feature / simple"
        and r[1] == "900"
        and r[2].startswith("overhead share")
    )
    assert share_row[3:7] == ["5", "0.400", "0.400", "0.400"]
    assert "No record with complete coverage (n 0): Bug / simple; " in text
    assert (
        "human wait 25 percent, interruption 10 percent, downtime 0 percent, all overhead 40 percent"
        in text
    )
    assert POLICY["standard_allowance"]["illustration_rule"] in text


def test_a_second_class_key_family_gets_the_same_figures_and_sections(tmp_path):
    def word(r):
        return (
            "complex"
            if r["claim_complexity"] == "complex" or r["issue_number"] % 2 == 0
            else "not-complex"
        )

    registry = {
        "name": "draft_registry",
        "words": ("not-complex", "complex"),
        "class_of": lambda r: (r["issue_type"], word(r)),
    }
    folder, table = built(tmp_path, families=(*tb.FAMILIES, registry))
    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
    second = classes(table, 1)
    assert (
        second[("Feature", "complex")]["n_records"]
        + second[("Feature", "not-complex")]["n_records"]
        == 11
    )
    assert at_idle(second[("Feature", "complex")], 900)["overhead_share"]["n"] > 0
    ratio = next(
        r
        for r in table["families"][1]["ratios"]
        if r["figure"] == "elapsed_merge_hours"
    )
    assert (ratio["complexity"], ratio["lower_complexity"]) == (
        "complex",
        "not-complex",
    )
    text = (folder / "table-report.md").read_text()
    assert (
        text.count("### issue type plus complex or not complex") == 4
    )  # one per section
    assert not re.search(r"#\d", (folder / "table.json").read_text())


def test_a_manifest_that_does_not_match_the_folder_or_the_policy_is_refused(tmp_path):
    folder = snapshot(tmp_path, population())
    manifest = json.loads((folder / "manifest.json").read_text())
    (folder / "manifest.json").write_text(
        json.dumps({**manifest, "snapshot_id": "other"})
    )
    with pytest.raises(tb.TableError):
        tb.run(folder)
    (folder / "manifest.json").write_text(
        json.dumps({**manifest, "policy_sha256": "0" * 64})
    )
    with pytest.raises(tb.TableError):
        tb.run(folder)


def test_floors_and_thresholds_come_from_the_policy(tmp_path):
    _, table = built(tmp_path)
    assert table["floors"] == POLICY["sample_floor"]["illustration"] == [5, 10, 15]
    assert table["idle_thresholds_seconds"] == THRESHOLDS


# ---- Task 11: the draft_registry family (issue type plus complex or not complex) ----


def sub(entries, flags=(), basis="paths"):
    from superclaude.cli.estimate import classify_paths as cp

    word = (
        cp.COMPLEX
        if flags and basis == "no-linked-pr"
        else None
        if basis == "no-linked-pr"
        else cp.structural_word(entries, bool(flags))
    )
    return {
        "basis": basis,
        "entry_count": entries,
        "flag_labels": list(flags),
        "structural": word,
    }


def with_subsystems(recs, plan):
    """``plan`` gives the (entry count, flags, basis) of each record in order; a record keeps all else."""
    return [{**r, "subsystems": sub(n, f, b)} for r, (n, f, b) in zip(recs, plan)]


def registry_population():
    recs = population()
    plan = (
        [(1, (), "paths")] * 3
        + [(2, (), "paths")] * 2
        + [(3, (), "paths")] * 5
        + [(1, (), "paths"), (0, (), "no-linked-pr"), (1, ("security",), "paths")]
    )
    return with_subsystems(recs, plan)


def test_the_registry_family_is_added_only_when_every_record_carries_subsystems(
    tmp_path,
):
    _, plain = built(tmp_path)
    assert [f["name"] for f in plain["families"]] == [
        "evidence_only"
    ]  # the first snapshot has no subsystems
    _, table = built(tmp_path / "again", registry_population())
    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
    assert table["families"][1]["class_key"] == POLICY["class_keys"]["draft_registry"]
    mixed = registry_population()
    mixed[0]["subsystems"] = None
    _, table = built(tmp_path / "mixed", mixed)
    assert [f["name"] for f in table["families"]] == ["evidence_only"]


def test_the_registry_rows_hold_n_and_the_same_figures_as_the_other_family(tmp_path):
    folder, table = built(tmp_path, registry_population())
    by = classes(table, 1)
    assert set(by) == {
        ("Feature", "not-complex"),
        ("Feature", "complex"),
        ("Bug", "not-complex"),
        (tb.NO_TYPE, "no-paths"),
        (None, "not-complex"),  # the pooled rows: every record of the word
        (None, "complex"),
    }
    simple = by[
        ("Feature", "not-complex")
    ]  # records 1 to 3 (merge 1, 2, 3) have one entry
    assert simple["n_records"] == 3 and simple["elapsed_merge_hours"] == {
        "n": 3,
        "min": dec(1),
        "p25": dec(1),
        "p50": dec(2),
        "p75": dec(2),
        "max": dec(3),
    }
    assert at_idle(simple, 900)["active_hours"]["n"] == 3 and at_idle(simple, 900)[
        "overhead_share"
    ]["p50"] == dec("0.4")
    assert at_idle(by[("Feature", "complex")], 900)["downtime_hours"]["n"] > 0
    text = (folder / "table-report.md").read_text()
    assert (
        text.count("### issue type plus complex or not complex") == 4
    )  # one per section
    assert (
        not re.search(r"#\d", (folder / "table.json").read_text())
        and "record_key" not in (folder / "table.json").read_text()
    )


def test_a_claim_with_no_pull_request_and_no_flag_is_its_own_class_and_a_flag_alone_is_complex(
    tmp_path,
):
    _, table = built(tmp_path, registry_population())
    by = classes(table, 1)
    assert (
        by[(tb.NO_TYPE, "no-paths")]["n_records"] == 1
    )  # record 12: no linked pull request, no flag
    assert (
        by[("Feature", "complex")]["n_records"] == 8
    )  # records 4 to 10 by two or more entries, record 13 by the flag alone
    ratios = {
        (r["issue_type"], r["complexity"]) for r in table["families"][1]["ratios"]
    }
    assert (tb.NO_TYPE, "no-paths") not in ratios and (None, "no-paths") not in ratios
    assert (
        "Feature",
        "complex",
    ) in ratios  # the extra class takes no ratio and no pooled row
    flagged = registry_population()
    flagged[11]["subsystems"] = sub(
        0, ("security",), "no-linked-pr"
    )  # a flag alone is complex even with no pull request
    _, table = built(tmp_path / "other", flagged)
    assert classes(table, 1)[(tb.NO_TYPE, "complex")]["n_records"] == 1 and (
        tb.NO_TYPE,
        "no-paths",
    ) not in classes(table, 1)


def test_a_stored_structural_word_that_the_rule_does_not_give_stops_the_table(tmp_path):
    recs = registry_population()
    recs[0]["subsystems"]["structural"] = (
        "complex"  # one entry and no flag cannot be complex
    )
    folder = snapshot(tmp_path, recs)
    with pytest.raises(tb.TableError, match="differs from the rule"):
        tb.run(folder)


def test_the_registry_class_order_puts_not_complex_before_complex_with_a_ratio(
    tmp_path,
):
    _, table = built(tmp_path, registry_population())
    ratio = next(
        r
        for r in table["families"][1]["ratios"]
        if r["issue_type"] == "Feature" and r["figure"] == "elapsed_merge_hours"
    )
    assert (
        ratio["complexity"],
        ratio["lower_complexity"],
        ratio["n"],
        ratio["n_lower"],
    ) == ("complex", "not-complex", 8, 3)
    assert [
        c["complexity"]
        for c in table["families"][1]["classes"]
        if c["issue_type"] == "Feature"
    ] == ["not-complex", "complex"]


def test_the_table_refuses_a_snapshot_whose_registry_file_changed(tmp_path):
    folder = snapshot(tmp_path, registry_population())
    root = folder.parents[1]
    (root / "subsystems.json").write_text("{}\n")
    manifest = json.loads((folder / "manifest.json").read_text())
    (folder / "manifest.json").write_text(
        json.dumps({**manifest, "registry_sha256": "0" * 64})
    )
    with pytest.raises(tb.TableError, match="subsystems.json"):
        tb.run(folder)
    (folder / "manifest.json").write_text(
        json.dumps(
            {**manifest, "registry_sha256": bd.file_hash(root / "subsystems.json")}
        )
    )
    assert tb.run(folder)["families"][1]["name"] == "draft_registry"


def test_two_builds_of_a_registry_table_are_byte_identical(tmp_path):
    folder, _ = built(tmp_path, registry_population())
    first = {n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")}
    for n in first:
        (folder / n).unlink()
    tb.run(folder)
    assert {n: (folder / n).read_bytes() for n in first} == first


# ---- the stored snapshot ----

STORED_SNAPSHOT = ESTIMATION / "dataset" / "941292874988"


def test_the_promoted_table_rebuilds_the_stored_snapshot_files_byte_for_byte(tmp_path):
    if not (STORED_SNAPSHOT / "dataset.jsonl").is_file():
        pytest.skip("the snapshot 941292874988 is not in this checkout")
    root = tmp_path / "estimation"
    folder = root / "dataset" / STORED_SNAPSHOT.name
    folder.mkdir(parents=True)
    for name in ("policy.json", "policy-hash.txt", "subsystems.json"):
        shutil.copy(ESTIMATION / name, root / name)
    for name in ("manifest.json", "dataset.jsonl"):
        shutil.copy(STORED_SNAPSHOT / name, folder / name)
    tb.run(folder)
    for name in ("table.json", "table-report.md"):
        assert (folder / name).read_bytes() == (STORED_SNAPSHOT / name).read_bytes(), (
            name
        )


@pytest.mark.parametrize("stored", [None, "not-complex"])
def test_a_cut_file_list_is_class_no_paths_in_the_table(stored):
    """C-0504: a new cut record and one stored before the change both group there."""
    record = {
        "record_key": "k",
        "issue_type": "bug",
        "subsystems": {
            "basis": "files-truncated",
            "entry_count": 1,
            "flag_labels": [],
            "structural": stored,
        },
    }
    assert tb.structural_class(record) == ("bug", tb.NO_PATHS)
