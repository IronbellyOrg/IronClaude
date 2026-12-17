"""Before-and-after launch levels: one fixture dataset run through the real lookup script (no real repository named)."""

import hashlib
import json
from decimal import Decimal

import pytest

from tools import launch_before_after as lba

PUBLIC = "example/public-fixture"
HIDDEN = "example/hidden-fixture"
CONSTANTS = {
    "phase": 3,
    "floor": 3,
    "registry_path": "registry.json",
    "primary_idle_s": 900,
    "clock_end": "merge",
    "band_simple_medium_h": 4,
}
REBUILD_TEXT = "\n".join(
    [
        "`uv run superclaude estimate rebuild fixture` (fixture).",
        "superclaude.cli.estimate.rebuild.RebuildError: fixture refusal",
        "The owner's coordinator decided on a fixture build.",
        "Command: `uv run python -I fixture.py`.",
        "- Public records: 6 included.",
        "- Non-public records: 1 included.",
        "- All records: 7 included.",
    ]
)


def cls(issue_type, word, n, p50=None):
    value = p50 if n else None
    active = {
        "n": n,
        "min": value,
        "p25": value,
        "p50": value,
        "p75": value,
        "max": value,
    }
    return {
        "issue_type": issue_type,
        "complexity": word,
        "n_records": n,
        "by_threshold": [{"idle_seconds": 900, "active_hours": active}],
    }


# Feature, complex and pooled complex have a figure; Bug, complex is thin and falls to the
# pooled class; Feature, not-complex has a figure below the band (it sets the hours, never the
# word); Bug, not-complex is thin at both levels, so its rows rest on the recorded hours.
CLASSES = [
    cls("Feature", "complex", 3, 6),
    cls("Feature", "not-complex", 3, 3),
    cls("Bug", "complex", 1, 9),
    cls(None, "complex", 4, 5),
    cls("Bug", "not-complex", 1, 7),
    cls(None, "not-complex", 2, 7),
]


def record(
    number, issue_type, word, hours, structural, repo=PUBLIC, acquired=3, basis="paths"
):
    paths = {"acquired": acquired, "mapped": acquired, "ignored": 0, "unmapped": 0}
    sub = {
        "basis": basis,
        "structural": structural,
        "entry_count": 2 if structural == "complex" else 1,
        "entries": [],
        "flag_labels": [],
        "unmapped_labels": [],
        "prs": [{"check": "pass"}],
        "paths": paths,
    }
    return {
        "record_key": f"{repo}#{number}",
        "repo": repo,
        "issue_number": number,
        "issue_type": issue_type,
        "claim_complexity": word,
        "claim_estimate_hours": hours,
        "subsystems": sub,
    }


# 1 unchanged; 2 changed level (full to worktree); 3 band 4, recorded 8, class p50 3 gives
# medium and 3 hours; 4 thin exact class, pooled p50 5; 5 thin class, recorded hours 2, band
# gives simple; 6 zero paths, no class read; 7 no linked merged pull request, not a row.
RECORDS = [
    record(1, "Feature", "complex", 20, "complex"),
    record(2, "Feature", "medium", 8, "complex"),
    record(3, "Feature", "simple", 8, "not-complex"),
    record(4, "Bug", "complex", 10, "complex"),
    record(5, "Bug", "medium", 2, "not-complex"),
    record(6, "Feature", "complex", 6, "not-complex", acquired=0),
    record(7, "Feature", "complex", 6, None, basis="no-linked-pr"),
]
HIDDEN_RECORDS = [record(8, "Feature", "medium", 8, "complex", repo=HIDDEN)]


@pytest.fixture
def setup(tmp_path):
    lookup = lba.load_lookup()
    constants = tmp_path / "estimate.md"
    block = json.dumps({"estimate_constants": CONSTANTS}, indent=2)
    constants.write_text(f"# Constants\n\n```json\n{block}\n```\n", encoding="utf-8")
    registry = tmp_path / "registry.json"
    registry.write_text("{}", encoding="utf-8")
    header = {
        "schema_version": "1",
        "snapshot_date": "2026-01-01",
        "source_commit": "0" * 40,
        "dataset_sha256": "fixture",
        "registry_sha256": hashlib.sha256(registry.read_bytes()).hexdigest(),
        "definitions_sha256": lookup.definitions_hash(
            constants.read_text(encoding="utf-8")
        ),
        "repositories_covered": [PUBLIC],
        "policies": {"idle_thresholds_s": [900]},
        "adopted_arm": "class-median",
    }
    family = {
        "class_key": ["issue_type", "complex_or_not_complex"],
        "classes": CLASSES,
        "ratios": [],
    }
    raw = json.dumps({"header": header, "families": [family]}).encode("utf-8")
    return lookup, raw, constants, tmp_path


def rows(setup, records=RECORDS):
    lookup, raw, constants, root = setup
    return {r["number"]: r for r in lba.evaluate(lookup, records, raw, constants, root)}


def test_an_unchanged_row_keeps_its_level_and_chain(setup):
    r = rows(setup)[1]
    assert (r["word"], r["hours"], r["class_level"]) == ("complex", Decimal(6), "exact")
    assert r["level"] == r["old_level"] == ("worktree", "complex feature")
    assert r["chain"] == r["old_chain"] == "Feature, complex"
    assert not r["level_changed"] and not r["chain_changed"]


def test_a_structural_complex_word_changes_the_level_of_a_medium_feature(setup):
    r = rows(setup)[2]
    assert r["old_level"][0] == "full" and r["level"] == ("worktree", "complex feature")
    assert (
        r["level_changed"] and r["chain_changed"] and r["chain"] == "Feature, complex"
    )


def test_the_band_on_the_recorded_hours_gives_the_word_and_the_class_p50_gives_the_hours(
    setup,
):
    got = rows(setup)
    band = got[3]  # band 4, recorded 8, class p50 3
    assert (band["word"], band["hours"], band["source"]) == (
        "medium",
        Decimal(3),
        "class_p50",
    )
    assert (
        band["chain"] == "Feature, medium"
        and band["chain_changed"]
        and not band["level_changed"]
    )
    low = got[5]  # recorded 2: at most the band
    assert (low["word"], low["chain"]) == ("simple", "Bug, simple")
    assert all(
        r["word"] != "not-complex" and "simple or medium" not in r["chain"]
        for r in got.values()
    )


def test_a_thin_exact_class_falls_to_the_pooled_class(setup):
    r = rows(setup)[4]
    assert (r["class_level"], r["n"], r["hours"]) == ("pooled", 4, Decimal(5))
    assert "pooled class" in r["note"]


def test_a_thin_class_uses_the_recorded_hours_and_is_marked(setup):
    r = rows(setup)[5]
    assert r["thin"] and (r["n"], r["pooled_n"]) == (1, 2)
    assert (r["hours"], r["source"]) == (Decimal(2), "total") and lba.NO_FIGURE in r[
        "note"
    ]


def test_zero_paths_read_no_class_and_keep_the_recorded_hours(setup):
    r = rows(setup)[6]
    assert r["zero_paths"] and r["class_level"] is None and r["n"] is None
    # 6 hours, not the Feature, not-complex p50 of 3
    assert (r["word"], r["hours"]) == ("medium", Decimal(6))
    assert r["level"][0] == "full" and r["level_changed"]


def test_the_file_counts_rows_like_claim_row_and_names_no_hidden_repository(setup):
    lookup, raw, constants, root = setup
    public = rows(setup)
    hidden = lba.evaluate(lookup, HIDDEN_RECORDS, raw, constants, root)
    assert [r["refusal"] for r in hidden] == ["repository not covered"]
    facts = lba.facts_for(
        lookup, raw, constants, RECORDS, HIDDEN_RECORDS, REBUILD_TEXT, None, "fixture"
    )
    assert len(public) == facts["generator_count"] == 6
    text = lba.render(lookup, list(public.values()), hidden, facts)
    assert (
        "## What rests on thin data" in text
        and "## Input for the coordinator's report" in text
    )
    assert "Class `Bug, not-complex`: exact n 1, pooled n 2, both below 3." in text
    assert "> - Public records: 6 included." in text
    assert (
        "| Feature | complex | 3 | 6 |" in text
        and "| all types (pooled) | complex | 4 | 5 |" in text
    )
    assert HIDDEN not in text and "`repository not covered`: 1" in text
