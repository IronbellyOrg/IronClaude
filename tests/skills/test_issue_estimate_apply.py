"""Behavior tests for ``apply`` of the /sc:issue estimate lookup script.

Enforcement type: EXECUTABLE (script behavior). The script is loaded by path, as
test_issue_estimate_lookup.py does, and the exit-code and stdout contract is also
checked through a real subprocess. Every fixture (table, registry, constants file,
summary) is built in ``tmp_path`` with correct hashes, so the tests do not depend
on the untracked ``.dev/estimation/`` folder; one test runs ``apply`` against the
shipped table and skips when the real registry is absent.
"""

import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.estimate import estimate_table
from superclaude.cli.issue_pipeline import brief

_REPO_ROOT = Path(__file__).resolve().parents[2]
_SKILL = _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol"
_SCRIPT = _SKILL / "scripts/estimate_lookup.py"
_SHIPPED_TABLE = _SKILL / "data/estimate-table.json"
_SHIPPED_CONSTANTS = _SKILL / "refs/estimate.md"
_REAL_REGISTRY = _REPO_ROOT / ".dev/estimation/subsystems.json"
_spec = importlib.util.spec_from_file_location("estimate_lookup_apply", _SCRIPT)
el = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(el)

# The write verbs of test_worker_contract.py (WRITE_VERB_RE), pinned here as a literal.
_WRITE_VERBS = re.compile(
    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref"
    r"|worktree\s+(?:add|remove))|gh\s+(?:pr|api))(?![\w-])"
)

REPO = "Owner/Repo"
DATE = "2026-11-30"
SHORT = "44e8773"
SOURCE_COMMIT = "44e87731900b9f092110659e434603a23dafc869"
SNAPSHOT = f"snapshot {DATE} {SHORT}"
RESULT_KEYS = {
    "status",
    "phase",
    "class_key",
    "thin",
    "working_time",
    "overhead",
    "step_ratio",
    "projected_hours",
    "allowance_state",
    "basis",
    "check",
    "headline",
    "level",
}
BEGIN, END = el.BEGIN_MARKER, el.END_MARKER

# Owner values with the floor, the idle threshold and the clock end set (illustration).
OWNERS = {
    "phase": 1,
    "floor": 3,
    "registry_path": "registry.json",
    "table_path": "data/estimate-table.json",
    "primary_idle_s": 900,
    "clock_end": "merge",
    "band_simple_medium_h": None,
    "range_quantiles": None,
    "allowance_form": None,
    "allowance": None,
}
NULL_OWNERS = dict(
    OWNERS,
    floor=None,
    primary_idle_s=None,
    clock_end=None,  # as shipped
)
SHARES = {"human_wait": 0.5, "interruption": 0.25, "downtime": 0.125}

SUMMARY = """# Summary: #1 a test issue

- Issue: https://example.test/1
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 6 hours
- spec-route: design - a reason

## What the issue asks for

Some words.
"""
PROSE = (
    "# Estimate definitions\n\nDefinition: subsystem. Some words.\n\n## Constants\n\n"
)
TAIL = "\n| Key | Meaning |\n|---|---|\n| `phase` | the phase |\n"


# --- fixture builders -------------------------------------------------------------


def _fig(n, p50=None, **stats):
    if not n:
        return {"n": 0, "min": None, "p25": None, "p50": None, "p75": None, "max": None}
    figure = {"n": n, "min": p50, "p25": p50, "p50": p50, "p75": p50, "max": p50}
    figure.update(stats)
    return figure


def _entry(idle, n, active):
    return {
        "idle_seconds": idle,
        "active_hours": active,
        "human_wait_hours": _fig(n, 1.0),
        "human_wait_share": _fig(n, 0.1),
        "interruption_hours": _fig(n, 2.0),
        "interruption_share": _fig(n, 0.2),
        "downtime_hours": _fig(n, 3.0),
        "downtime_share": _fig(n, 0.3),
        "overhead_hours": _fig(n, 6.0),
        "overhead_share": _fig(n, 0.6),
    }


def _class(issue_type, word, n, active, merge=48.0, close=72.0):
    decoy = _entry(300, n, _fig(n, 99.0))  # a wrong threshold must never be used
    return {
        "issue_type": issue_type,
        "complexity": word,
        "n_records": n,
        "by_threshold": [decoy, _entry(900, n, active)],
        "elapsed_merge_hours": _fig(n, merge),
        "elapsed_close_hours": _fig(n, close),
    }


def _ratio(issue_type, word, lower, n, n_lower, ratio, idle=900):
    return {
        "issue_type": issue_type,
        "complexity": word,
        "lower_complexity": lower,
        "figure": "active_hours",
        "idle_seconds": idle,
        "n": n,
        "n_lower": n_lower,
        "ratio": ratio,
    }


def _family():
    classes = [
        _class("Bug", "not-complex", 6, _fig(6, 2.0, min=1.0, max=3.0)),
        _class("Bug", "complex", 5, _fig(5, 6.0, min=3.0, p25=4.0, p75=9.0, max=10.0)),
        _class("Feature", "not-complex", 4, _fig(4, 3.0, min=1.0, max=5.0)),
        _class("Feature", "complex", 2, _fig(2, 9.0, min=8.0, max=10.0)),
        _class("Task", "complex", 1, _fig(1, 5.0)),
        _class("Docs", "not-complex", 2, _fig(2, 1.0)),
        _class("Docs", "complex", 5, _fig(5, 4.0)),
        # Pooled row (issue_type null): below the floor of 3, so it never serves; the
        # tests of the coarser level raise it with ``_pooled``.
        _class(None, "complex", 2, _fig(2, 4.5)),
    ]
    ratios = [
        _ratio("Bug", "complex", "not-complex", 5, 6, 3.0),
        _ratio("Bug", "complex", "not-complex", 5, 6, 9.0, idle=300),
        _ratio("Docs", "complex", "not-complex", 5, 2, 4.0),
    ]
    return {
        "name": "fixture",
        "class_key": ["issue_type", "complex_or_not_complex"],
        "words": ["not-complex", "complex"],
        "classes": classes,
        "ratios": ratios,
    }


def _breakdown(*hours):
    lines = [
        f"- p{i} | code | {h} hours | src/a.py | text" for i, h in enumerate(hours)
    ]
    total = sum(Decimal(str(h)) for h in hours)
    return "\n".join(["# Effort breakdown", *lines, f"- Total: {total} hours"]) + "\n"


def _write_env(tmp_path, owners=None, hours=(4, 3), word="complex", hint=None, **kw):
    """Write constants, registry, table, validated and classified files."""
    root = tmp_path
    root.mkdir(parents=True, exist_ok=True)
    owners = dict(OWNERS if owners is None else owners)
    registry = root / "registry.json"
    registry.write_text('{"repository": "Owner/Repo"}\n')
    constants = root / "estimate.md"
    constants.write_text(_with_block(owners))
    header = {
        "schema_version": "1",
        "snapshot_date": DATE,
        "source_commit": SOURCE_COMMIT,
        "dataset_sha256": "d" * 64,
        "registry_sha256": hashlib.sha256(registry.read_bytes()).hexdigest(),
        "definitions_sha256": estimate_table.definitions_hash(constants.read_text()),
        "repositories_covered": [REPO],
        "policies": {
            "gap_rule": "min(gap, T)",
            "idle_thresholds_s": [300, 900, 1800],
            "primary_idle_s": None,
            "clock_end": None,
            "range_quantiles": ["p25", "p50", "p75"],
        },
        "adopted_arm": kw.get("adopted_arm"),
    }
    table = root / "table.json"
    table.write_text(json.dumps({"header": header, "families": [_family()]}))
    out = root / "output.md"
    out.write_text(_breakdown(*hours))
    validated = root / "validated.json"
    validated.write_text(json.dumps(el.parse_breakdown(out.read_text())))
    classified = root / "classified.json"
    classified.write_text(json.dumps(_classified(word, hint)))
    summary = root / "summary.md"
    summary.write_text(kw.get("summary", SUMMARY))
    return SimpleNamespace(
        root=root,
        registry=registry,
        constants=constants,
        table=table,
        validated=validated,
        classified=classified,
        summary=summary,
    )


def _with_block(owners):
    block = json.dumps({"estimate_constants": owners}, indent=2)
    return f"{PROSE}```json\n{block}\n```\n{TAIL}"


def _classified(word, hint=None):
    entries = ["a", "b"] if word == "complex" else ["a"]
    return {
        "entries": entries if word else [],
        "count": len(entries) if word else 0,
        "complex": word == "complex",
        "word": word,
        "basis_hint": hint,
    }


def _apply(env, phase=None, repo=REPO):
    return el.apply_estimate(
        str(env.summary),
        str(env.validated),
        str(env.classified),
        str(env.table),
        str(env.constants),
        repo,
        str(env.root),
        phase,
    )


def _block_of(text):
    return text[text.index(BEGIN) : text.index(END) + len(END)]


def _line(text, label):
    found = [x for x in text.splitlines() if x.startswith(f"- {label}:")]
    assert len(found) == 1, found
    return found[0]


def _basis(env):
    return _line(env.summary.read_text(), "Estimate basis")[len("- Estimate basis: ") :]


def _edit_table(env, change):
    data = json.loads(env.table.read_text())
    change(data)
    env.table.write_text(json.dumps(data))


def _summary_with_type(type_text):
    return SUMMARY.replace("- Type: bug", f"- Type: {type_text}")


# --- the result and the block -----------------------------------------------------


def test_result_has_exactly_the_result_keys_and_prints_as_json(tmp_path):
    env = _write_env(tmp_path)
    result = _apply(env)
    assert set(result) == RESULT_KEYS
    assert json.loads(json.dumps(result)) == result


def test_phase_1_writes_the_block_and_leaves_both_headline_lines_byte_identical(
    tmp_path,
):
    env = _write_env(tmp_path)
    before = env.summary.read_text()
    result = _apply(env)
    after = env.summary.read_text()
    assert result["status"] == "ok" and result["phase"] == 1
    assert _line(after, "Effort estimate") == _line(before, "Effort estimate")
    assert _line(after, "Complexity") == _line(before, "Complexity")
    assert result["headline"] == {
        "source": "unchanged",
        "hours": None,
        "complexity": None,
    }
    # everything outside the block is the original text
    assert after.replace(_block_of(after), "").strip() == before.strip()
    block = _block_of(after)
    assert block.startswith(
        f"{BEGIN}\n## Effort breakdown (worker estimate, not measured"
    )
    assert "not used for routing)" in block
    assert block.endswith(END)
    assert "- p0 | code | 4 hours | src/a.py | text" in block
    assert "- Total: 7 hours" in block


def test_running_apply_twice_is_idempotent_in_every_phase(tmp_path):
    for phase in (1, 2, 3):
        owners = OWNERS | {"band_simple_medium_h": 5}
        env = _write_env(tmp_path / f"p{phase}", owners=owners, word="not-complex")
        first = _apply(env, phase)
        once = env.summary.read_bytes()
        second = _apply(env, phase)
        assert env.summary.read_bytes() == once
        assert first == second


def test_markers_present_are_replaced_in_place_and_text_around_is_kept(tmp_path):
    env = _write_env(tmp_path)
    env.summary.write_text(
        SUMMARY + f"\n{BEGIN}\nstale block\n{END}\n\n## After\n\nkept words\n"
    )
    _apply(env)
    text = env.summary.read_text()
    assert "stale block" not in text and text.count(BEGIN) == 1
    assert text.endswith(f"{END}\n\n## After\n\nkept words\n")
    assert text.startswith(SUMMARY)


@pytest.mark.parametrize(
    "marks", [BEGIN, END, f"{END}\n{BEGIN}", f"{BEGIN}\n{BEGIN}\n{END}"]
)
def test_broken_markers_are_refused_and_the_summary_is_untouched(tmp_path, marks):
    env = _write_env(tmp_path)
    env.summary.write_text(SUMMARY + f"\n{marks}\n")
    before = env.summary.read_bytes()
    result = _apply(env)
    assert result["status"] == "refused" and "marker" in result["cause"]
    assert env.summary.read_bytes() == before


@pytest.mark.parametrize(
    "label,line",
    [
        ("Effort estimate", "- Effort estimate: 9 hours"),
        ("Complexity", "- Complexity: simple"),
    ],
)
def test_two_headline_lines_are_refused_and_the_summary_is_untouched(
    tmp_path, label, line
):
    env = _write_env(tmp_path)
    env.summary.write_text(SUMMARY + f"\n{line}\n")
    before = env.summary.read_bytes()
    for phase in (1, 2, 3):
        assert _apply(env, phase) == {
            "status": "refused",
            "cause": f"two {label} lines",
        }
    assert env.summary.read_bytes() == before


def test_the_refusal_text_for_two_effort_estimate_lines(tmp_path):
    env = _write_env(tmp_path)
    env.summary.write_text(SUMMARY + "\n- Effort estimate: 9 hours\n")
    assert _apply(env) == {"status": "refused", "cause": "two Effort estimate lines"}


def test_unreadable_summary_is_a_result_and_nothing_is_written(tmp_path):
    env = _write_env(tmp_path)
    env.summary.unlink()
    result = _apply(env)
    assert (
        result["status"] == "failed"
        and result["basis"] == "no table: summary unreadable"
    )
    assert "cannot read the summary" in result["cause"]
    assert not env.summary.exists()
    env.summary.write_bytes(b"\xff\xfe not utf-8")
    assert _apply(env)["status"] == "failed"


def test_summary_without_the_headline_lines_gets_them_added_nowhere(tmp_path):
    env = _write_env(tmp_path, summary="# Summary\n\n- Type: bug\n")
    result = _apply(env, 2)
    text = env.summary.read_text()
    assert "- Effort estimate:" not in text and "- Complexity:" not in text
    assert (
        result["headline"]["hours"] is None and result["headline"]["complexity"] is None
    )


# --- no table: every cause --------------------------------------------------------


def _expect_no_table(env, cause, phase=None):
    before = env.summary.read_text()
    result = _apply(env, phase)
    text = env.summary.read_text()
    assert result["status"] == "ok"
    assert result["basis"] == f"no table: {cause}"
    assert _basis(env) == f"no table: {cause}"
    assert result["working_time"] is None and result["projected_hours"] is None
    assert result["thin"] is None and result["class_key"] is None
    assert "- Total: 7 hours" in text  # the breakdown is still written
    return before, text


def test_no_table_missing(tmp_path):
    env = _write_env(tmp_path)
    env.table.unlink()
    before, after = _expect_no_table(env, "missing")
    assert _line(after, "Effort estimate") == _line(before, "Effort estimate")


@pytest.mark.parametrize(
    "raw",
    [
        b"not json",
        b"\xff\xfe",
        b"[]",
        b'{"header": 1}',
        b'{"header": {"schema_version": "1"}, "families": []}',
        b'{"header": {"schema_version": "1"}, "families": [], "x": NaN}',
    ],
)
def test_no_table_invalid(tmp_path, raw):
    env = _write_env(tmp_path)
    env.table.write_bytes(raw)
    _expect_no_table(env, "invalid")


def test_no_table_invalid_when_the_header_misses_a_field(tmp_path):
    for field in el.HEADER_FIELDS:
        env = _write_env(tmp_path / field)
        _edit_table(env, lambda d, f=field: d["header"].pop(f))
        _expect_no_table(env, "invalid")


def test_no_table_invalid_when_the_header_has_an_extra_field(tmp_path):
    env = _write_env(tmp_path)
    _edit_table(env, lambda d: d["header"].update(extra="x"))
    _expect_no_table(env, "invalid")


def test_no_table_invalid_when_the_header_holds_a_wrong_type(tmp_path):
    for change in (
        lambda h: h.update(repositories_covered="Owner/Repo"),
        lambda h: h.update(snapshot_date=""),
        lambda h: h.update(policies={}),
        lambda h: h["policies"].update(idle_thresholds_s=["900"]),
    ):
        env = _write_env(tmp_path / str(id(change)))
        _edit_table(env, lambda d, c=change: c(d["header"]))
        _expect_no_table(env, "invalid")


def test_no_table_invalid_without_the_structural_family(tmp_path):
    env = _write_env(tmp_path)
    _edit_table(env, lambda d: d.update(families=[{"class_key": ["other"]}]))
    _expect_no_table(env, "invalid")


def test_no_table_invalid_when_a_used_figure_is_malformed(tmp_path):
    env = _write_env(tmp_path)

    def spoil(data):
        entry = data["families"][0]["classes"][1]["by_threshold"][1]
        entry["active_hours"] = {"n": 5, "p50": "six"}

    _edit_table(env, spoil)
    _expect_no_table(env, "invalid")


@pytest.mark.parametrize("version", ["2", "", 1])
def test_no_table_unsupported_schema(tmp_path, version):
    env = _write_env(tmp_path)
    _edit_table(env, lambda d: d["header"].update(schema_version=version))
    _expect_no_table(env, "unsupported schema")


def test_no_table_registry_changed_since_table(tmp_path):
    env = _write_env(tmp_path)
    env.registry.write_text('{"repository": "Owner/Repo", "changed": true}\n')
    _expect_no_table(env, f"registry changed since table {DATE}")


def test_no_table_registry_unreadable_counts_as_changed(tmp_path):
    env = _write_env(tmp_path)
    env.registry.unlink()
    _expect_no_table(env, f"registry changed since table {DATE}")


def test_no_table_definitions_changed_since_table(tmp_path):
    env = _write_env(tmp_path)
    env.constants.write_text(env.constants.read_text() + "\nA new sentence.\n")
    _expect_no_table(env, f"definitions changed since table {DATE}")


def test_no_table_definitions_unreadable_counts_as_changed(tmp_path):
    env = _write_env(tmp_path)
    env.constants.unlink()
    _expect_no_table(env, f"definitions changed since table {DATE}")


def test_no_table_repository_not_covered(tmp_path):
    env = _write_env(tmp_path)
    result = _apply(env, repo="Other/Repo")
    assert result["basis"] == "no table: repository not covered"
    assert result["class_key"] is None and result["working_time"] is None
    assert _basis(env) == "no table: repository not covered"


def test_repository_match_ignores_case(tmp_path):
    env = _write_env(tmp_path)
    assert not _apply(env, repo=REPO.upper())["basis"].startswith("no table")


def test_phase_1_no_table_leaves_the_headline_lines_alone(tmp_path):
    env = _write_env(tmp_path)
    env.table.unlink()
    before = env.summary.read_text()
    _apply(env, 1)
    after = env.summary.read_text()
    assert _line(after, "Effort estimate") == _line(before, "Effort estimate")
    assert _line(after, "Complexity") == _line(before, "Complexity")


def test_phase_2_and_3_no_table_use_the_total_as_the_fallback_headline(tmp_path):
    for phase in (2, 3):
        env = _write_env(
            tmp_path / f"p{phase}", owners=OWNERS | {"band_simple_medium_h": 5}
        )
        env.table.unlink()
        result = _apply(env, phase)
        text = env.summary.read_text()
        assert result["basis"] == "no table: missing"  # not replaced in phase 3
        assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
        assert _line(text, "Complexity") == "- Complexity: complex"
        assert result["headline"]["source"] == "total"


def test_an_owner_value_edit_alone_does_not_change_the_definitions_hash(tmp_path):
    env = _write_env(tmp_path)
    shipped = el.definitions_hash(env.constants.read_text())
    env.constants.write_text(
        _with_block(
            OWNERS | {"floor": 9, "allowance_form": "total_share", "allowance": 1}
        )
    )
    assert el.definitions_hash(env.constants.read_text()) == shipped
    result = _apply(env)
    assert not result["basis"].startswith("no table")
    assert "definitions changed" not in result["basis"]


def test_definitions_hash_is_the_rule_of_the_package_table_builder(tmp_path):
    texts = [
        _with_block(OWNERS),
        '```json\n{"estimate_constants": {}}\n```\nafter\n',
        'before\n  ```json\n{"estimate_constants": 1}\n  ```\nafter',
        '```text\nnote\n```\n```json\n{"estimate_constants": 1}\n```\n',
        _SHIPPED_CONSTANTS.read_text(encoding="utf-8"),
    ]
    for text in texts:
        assert el.definitions_hash(text) == estimate_table.definitions_hash(text)
    for bad in ("no block", "```\n{}\n```\n", texts[1] + texts[1]):
        assert el.definitions_hash(bad) is None
        with pytest.raises(estimate_table.EstimateTableError):
            estimate_table.definitions_hash(bad)


def test_shipped_table_hashes_match_the_shipped_definitions():
    header = json.loads(_SHIPPED_TABLE.read_text(encoding="utf-8"))["header"]
    text = _SHIPPED_CONSTANTS.read_text(encoding="utf-8")
    assert el.definitions_hash(text) == header["definitions_sha256"]


# --- thin evidence and no records -------------------------------------------------


def _class_basis(tmp_path, issue_type, word, owners=None):
    env = _write_env(
        tmp_path, owners=owners, word=word, summary=_summary_with_type(issue_type)
    )
    return _apply(env), env


def test_no_records_for_a_class_the_table_does_not_hold(tmp_path):
    result, env = _class_basis(tmp_path, "Epic", "complex")
    assert result["thin"] is True and result["working_time"] is None
    assert result["basis"].startswith("no records for class Epic, complex; ")
    assert _basis(env) == result["basis"]


def test_a_pooled_row_below_the_floor_does_not_serve_an_unknown_class(tmp_path):
    result, _env = _class_basis(tmp_path, "Epic", "complex")
    assert result["thin"] is True and "n=40" not in result["basis"]
    env = _write_env(tmp_path / "x", summary="# Summary\n\n- Type: <feature | bug>\n")
    result = _apply(env)
    assert result["basis"].startswith("no records for class unknown, complex")
    assert result["class_key"] == {"issue_type": None, "complexity": "complex"}


@pytest.mark.parametrize(
    "issue_type,word,n",
    [("Task", "complex", 1), ("Feature", "complex", 2), ("Docs", "not-complex", 2)],
)
def test_thin_with_n_of_one_or_two_shows_n_only(tmp_path, issue_type, word, n):
    result, env = _class_basis(tmp_path, issue_type, word)
    expected = f"thin evidence (class {issue_type}, {word}, n={n}, {SNAPSHOT})"
    assert result["thin"] is True
    assert result["basis"] == f"{expected}; allowance not set"
    for banned in ("p50", "range", "observed", "p25", "p75"):
        assert banned not in result["basis"]
    assert result["working_time"] is None and result["projected_hours"] is None
    assert result["overhead"] is None and result["step_ratio"] is None


def test_thin_with_n_of_three_or_more_shows_the_observed_minimum_and_maximum(tmp_path):
    result, _env = _class_basis(
        tmp_path, "Feature", "not-complex", OWNERS | {"floor": 5}
    )
    expected = (
        f"thin evidence (class Feature, not-complex, n=4, observed 1-5 h, {SNAPSHOT})"
    )
    assert result["thin"] is True
    assert result["basis"] == f"{expected}; allowance not set"
    assert "p50" not in result["basis"] and result["working_time"] is None


def test_a_class_with_n_equal_to_the_floor_is_not_thin(tmp_path):
    result, _env = _class_basis(
        tmp_path, "Feature", "not-complex", OWNERS | {"floor": 4}
    )
    assert result["thin"] is False
    assert result["basis"].startswith(
        f"reference class Feature, not-complex (n=4, p50 3, {SNAPSHOT})"
    )
    result, _env = _class_basis(
        tmp_path / "y", "Feature", "not-complex", OWNERS | {"floor": 5}
    )
    assert result["thin"] is True


def test_the_issue_type_is_matched_case_insensitively_and_shown_as_the_table_has_it(
    tmp_path,
):
    for text in ("bug", "Bug", "BUG"):
        env = _write_env(tmp_path / text, summary=_summary_with_type(text))
        result = _apply(env)
        assert result["thin"] is False
        assert result["class_key"]["complexity"] == "complex"
        assert result["basis"].startswith("reference class ")


def test_a_primary_idle_threshold_that_is_not_in_the_table_counts_as_not_set(tmp_path):
    result, _env = _class_basis(
        tmp_path, "Bug", "complex", OWNERS | {"primary_idle_s": 600}
    )
    assert result["thin"] is True and result["working_time"] is None
    assert (
        "owner values not set: primary_idle_s (600 is not one of the table's "
        "300, 900, 1800)"
    ) in result["basis"]


@pytest.mark.parametrize(
    "owners,named",
    [
        ({"floor": 0}, "floor (must be a whole number of 1 or more)"),
        ({"floor": 2.5}, "floor (must be a whole number of 1 or more)"),
        ({"clock_end": "never"}, "clock_end (must be merge or close)"),
        ({"floor": True}, "floor (must be a whole number of 1 or more)"),
    ],
)
def test_an_unusable_owner_value_is_named_with_its_cause(tmp_path, owners, named):
    result, _env = _class_basis(tmp_path, "Bug", "complex", OWNERS | owners)
    assert result["thin"] is True
    assert f"owner values not set: {named}" in result["basis"]


# --- shipped constants: every class is thin --------------------------------------


def test_with_every_owner_value_null_every_class_is_thin_and_nothing_is_shown(tmp_path):
    result, env = _class_basis(tmp_path, "Bug", "complex", NULL_OWNERS)
    assert result["thin"] is True
    assert result["working_time"] is None and result["projected_hours"] is None
    assert result["overhead"] is None and result["step_ratio"] is None
    assert result["check"] is None
    assert result["basis"] == (
        "thin evidence (class Bug, complex, n=5, "
        f"{SNAPSHOT}); owner values not set: floor, primary_idle_s, clock_end; "
        "allowance not set"
    )
    assert _basis(env) == result["basis"]
    text = env.summary.read_text()
    for banned in ("p50", "range ", "observed"):
        assert banned not in text


@pytest.mark.parametrize(
    "missing",
    [("floor",), ("primary_idle_s",), ("clock_end",), ("floor", "clock_end")],
)
def test_each_missing_owner_value_is_named_and_makes_every_class_thin(
    tmp_path, missing
):
    owners = OWNERS | {name: None for name in missing}
    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
    assert result["thin"] is True and result["working_time"] is None
    assert f"owner values not set: {', '.join(missing)};" in result["basis"]


@pytest.mark.skipif(
    not _REAL_REGISTRY.is_file(), reason="the real registry .dev/estimation is absent"
)
def test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants(
    tmp_path,
):
    table = json.loads(_SHIPPED_TABLE.read_text(encoding="utf-8"))
    header = table["header"]
    assert header["adopted_arm"] == "class-median"
    idle = el.load_constants(str(_SHIPPED_CONSTANTS))[1]["primary_idle_s"]
    snapshot = f"snapshot {header['snapshot_date']} {header['source_commit'][:7]}"
    family = next(
        f for f in table["families"] if f["class_key"] == el.STRUCTURAL_FAMILY
    )
    cases = [
        (c["issue_type"], c["complexity"])
        for c in family["classes"]
        if isinstance(c["issue_type"], str)
        and c["complexity"] in ("complex", "not-complex")
    ]
    assert cases
    out = tmp_path / "output.md"
    out.write_text(_breakdown(4, 3))
    validated = tmp_path / "validated.json"
    validated.write_text(json.dumps(el.parse_breakdown(out.read_text())))
    shown, thin = [], []
    for issue_type, word in cases:
        summary = tmp_path / "summary.md"
        summary.write_text(_summary_with_type(issue_type))
        classified = tmp_path / "classified.json"
        classified.write_text(json.dumps(_classified(word)))
        result = el.apply_estimate(
            str(summary),
            str(validated),
            str(classified),
            str(_SHIPPED_TABLE),
            str(_SHIPPED_CONSTANTS),
            "IronbellyOrg/IronClaude",
            str(_REPO_ROOT),
        )
        basis = result["basis"]
        text = summary.read_text()
        effort = _line(text, "Effort estimate")
        assert result["status"] == "ok" and result["phase"] == 3
        assert "owner values not set" not in basis, (issue_type, word)
        assert basis.endswith("; allowance total_share 0"), basis
        assert (result["projected_hours"] is None) == result["thin"], basis
        assert "- Total: 7 hours" in text  # the Total of the pieces is untouched
        rest = basis.removeprefix(
            "no adopted reference class: worker breakdown total; "
        )
        if result["thin"]:
            # no level reaches the floor: the headline is the Total of the pieces
            assert result["working_time"] is None and "p50" not in basis
            assert rest != basis, basis
            assert rest.startswith(("thin evidence ", "no records for class ")), basis
            assert effort == "- Effort estimate: 7 hours"
            assert result["headline"]["source"] == "total"
            thin.append((issue_type, word))
        else:
            # the p50 of active hours at the primary threshold of the level used,
            # read here from the table itself
            assert rest == basis and basis.startswith("reference class "), basis
            row_type = issue_type if result["level"] == "exact" else None
            row = next(
                c
                for c in family["classes"]
                if c["issue_type"] == row_type and c["complexity"] == word
            )
            entry = next(e for e in row["by_threshold"] if e["idle_seconds"] == idle)
            p50 = format(
                Decimal(str(entry["active_hours"]["p50"]))
                .quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                .normalize(),
                "f",
            )
            assert f"p50 {p50}" in basis
            assert effort == f"- Effort estimate: {p50} hours"
            assert result["headline"]["source"] == "class_p50"
            assert result["headline"]["hours"] == p50
            shown.append((issue_type, word))
        if not rest.startswith("no records"):
            assert snapshot in basis
    assert shown, "no class of the shipped table reaches the floor"
    assert thin, "every class of the shipped table reaches the floor"


# --- R2-1: complexity changes the projected time ----------------------------------


def test_two_classes_of_one_issue_type_give_different_working_time_and_a_step_ratio(
    tmp_path,
):
    complex_result, _env = _class_basis(tmp_path / "c", "Bug", "complex")
    simple_result, _env = _class_basis(tmp_path / "s", "Bug", "not-complex")
    complex_work, simple_work = (
        complex_result["working_time"],
        simple_result["working_time"],
    )
    assert complex_work["active_hours"] == {"p50": 6, "n": 5, "idle_s": 900}
    assert simple_work["active_hours"] == {"p50": 2, "n": 6, "idle_s": 900}
    assert complex_work != simple_work
    assert complex_work["elapsed_hours"] == {"p50": 48, "n": 5, "clock_end": "merge"}
    assert complex_result["step_ratio"] == {
        "ratio": 3,
        "n": 5,
        "n_lower": 6,
        "lower_complexity": "not-complex",
        "figure": "active_hours",
        "idle_s": 900,
    }
    assert simple_result["step_ratio"] is None  # no lower class exists
    assert (
        complex_result["projected_hours"] == 6 and simple_result["projected_hours"] == 2
    )
    assert complex_result["basis"].startswith(
        f"reference class Bug, complex (n=5, p50 6, {SNAPSHOT})"
    )


def test_the_chosen_clock_end_picks_the_elapsed_figure(tmp_path):
    result, _env = _class_basis(
        tmp_path, "Bug", "complex", OWNERS | {"clock_end": "close"}
    )
    assert result["working_time"]["elapsed_hours"] == {
        "p50": 72,
        "n": 5,
        "clock_end": "close",
    }
    assert result["working_time"]["active_hours"]["p50"] == 6  # active is unchanged


def test_the_primary_idle_threshold_picks_the_figures(tmp_path):
    result, _env = _class_basis(
        tmp_path, "Bug", "complex", OWNERS | {"primary_idle_s": 300}
    )
    assert result["working_time"]["active_hours"] == {"p50": 99, "n": 5, "idle_s": 300}
    assert result["step_ratio"]["ratio"] == 9  # the ratio entry of the same threshold


def test_overhead_keeps_the_three_components_apart_with_their_own_n(tmp_path):
    result, _env = _class_basis(tmp_path, "Bug", "complex")
    assert result["overhead"] == {
        "human_wait": {"hours": {"p50": 1, "n": 5}, "share": {"p50": 0.1, "n": 5}},
        "interruption": {"hours": {"p50": 2, "n": 5}, "share": {"p50": 0.2, "n": 5}},
        "downtime": {"hours": {"p50": 3, "n": 5}, "share": {"p50": 0.3, "n": 5}},
    }


def test_step_ratio_is_null_when_the_lower_class_is_thin_or_no_entry_exists(tmp_path):
    result, _env = _class_basis(tmp_path, "Docs", "complex")
    assert result["thin"] is False and result["step_ratio"] is None  # n_lower is 2
    result, _env = _class_basis(tmp_path / "f", "Feature", "not-complex")
    assert result["thin"] is False and result["step_ratio"] is None
    result, _env = _class_basis(tmp_path / "b", "Bug", "complex", OWNERS | {"floor": 6})
    assert result["thin"] is True and result["step_ratio"] is None  # the class is thin


# --- R2-2: the allowance ---------------------------------------------------------


def test_allowance_not_set_projects_the_active_p50_and_says_so(tmp_path):
    result, env = _class_basis(tmp_path, "Bug", "complex")
    assert (
        result["projected_hours"] == result["working_time"]["active_hours"]["p50"] == 6
    )
    assert result["allowance_state"] == {
        "state": "not set",
        "form": None,
        "value": None,
        "added_hours": None,
        "cause": None,
    }
    assert result["basis"].endswith("; allowance not set")
    assert _basis(env).endswith("; allowance not set")


@pytest.mark.parametrize(
    "form,value", [("share_per_component", None), (None, SHARES), (None, None)]
)
def test_one_allowance_value_alone_is_not_set(tmp_path, form, value):
    owners = OWNERS | {"allowance_form": form, "allowance": value}
    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
    assert result["allowance_state"]["state"] == "not set"
    assert result["projected_hours"] == 6 and "allowance not set" in result["basis"]


def test_share_per_component_adds_each_share_of_the_active_p50_apart(tmp_path):
    owners = OWNERS | {"allowance_form": "share_per_component", "allowance": SHARES}
    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
    state = result["allowance_state"]
    assert state["state"] == "set" and state["form"] == "share_per_component"
    assert state["added_hours"] == {
        "human_wait": 3,
        "interruption": 1.5,
        "downtime": 0.75,
    }
    assert result["projected_hours"] == 6 + 3 + 1.5 + 0.75 == 11.25
    assert result["working_time"]["active_hours"]["p50"] == 6  # not folded in
    assert result["basis"].endswith(
        '; allowance share_per_component {"downtime":0.125,"human_wait":0.5,'
        '"interruption":0.25}'
    )


def test_fixed_hours_per_day_uses_the_elapsed_p50_in_days(tmp_path):
    hours = {"human_wait": 1, "interruption": 0.5, "downtime": 0.25}
    owners = OWNERS | {
        "allowance_form": "fixed_hours_per_day_per_component",
        "allowance": hours,
    }
    result, _env = _class_basis(
        tmp_path, "Bug", "complex", owners
    )  # elapsed 48 h = 2 d
    assert result["allowance_state"]["added_hours"] == {
        "human_wait": 2,
        "interruption": 1,
        "downtime": 0.5,
    }
    assert result["projected_hours"] == 9.5


def test_total_share_adds_one_amount(tmp_path):
    owners = OWNERS | {"allowance_form": "total_share", "allowance": 0.5}
    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
    assert result["allowance_state"]["added_hours"] == {"total": 3}
    assert result["projected_hours"] == 9
    assert result["basis"].endswith("; allowance total_share 0.5")


def test_an_allowance_is_rounded_to_six_decimals_and_the_projection_is_their_sum(
    tmp_path,
):
    owners = OWNERS | {"allowance_form": "total_share", "allowance": 0.3333335}
    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
    assert result["allowance_state"]["added_hours"] == {"total": 2.000001}
    assert result["projected_hours"] == 8.000001


@pytest.mark.parametrize(
    "form,value",
    [
        ("per_week", 1),
        ("total_share", -1),
        ("total_share", {"human_wait": 1}),
        ("share_per_component", 0.5),
        ("share_per_component", {"human_wait": 1, "interruption": 1}),
        ("share_per_component", {**SHARES, "downtime": "x"}),
    ],
)
def test_an_allowance_that_does_not_fit_its_form_is_named_and_not_added(
    tmp_path, form, value
):
    owners = OWNERS | {"allowance_form": form, "allowance": value}
    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
    assert result["allowance_state"]["state"] == "invalid"
    assert result["allowance_state"]["added_hours"] is None
    assert result["projected_hours"] == 6
    assert "; allowance invalid (" in result["basis"]


def test_no_class_gets_an_allowance_figure_while_it_is_thin(tmp_path):
    owners = NULL_OWNERS | {"allowance_form": "total_share", "allowance": 0.5}
    result, _env = _class_basis(tmp_path, "Bug", "complex", owners)
    assert result["projected_hours"] is None
    assert result["allowance_state"]["added_hours"] is None


# --- FR-19: the Total and the pieces -----------------------------------------------


def _pieces_and_total(text):
    block = _block_of(text)
    pieces = [x for x in block.splitlines() if re.match(r"^- p\d+ \| ", x)]
    total = re.search(r"^- Total: (\S+) hours$", block, re.MULTILINE).group(1)
    return pieces, total


def test_total_is_the_exact_sum_of_the_pieces_and_never_scaled(tmp_path):
    env = _write_env(tmp_path, hours=("4.4", "5.7", "5.3", "0.6"))
    _apply(env)
    pieces, total = _pieces_and_total(env.summary.read_text())
    assert len(pieces) == 4 and total == "16"
    hours = [Decimal(re.search(r"\| (\S+) hours \|", p).group(1)) for p in pieces]
    assert sum(hours) == Decimal(total)


def test_a_table_only_change_leaves_every_piece_byte_identical(tmp_path):
    first = _write_env(tmp_path / "a", hours=("4.4", "5.7"))
    second = _write_env(tmp_path / "b", hours=("4.4", "5.7"))

    def other_numbers(data):
        for cls in data["families"][0]["classes"]:
            for entry in cls["by_threshold"]:
                entry["active_hours"] = _fig(cls["n_records"], 42.0)

    _edit_table(second, other_numbers)
    first_result, second_result = _apply(first), _apply(second)
    assert first_result["working_time"] != second_result["working_time"]
    one, two = first.summary.read_text(), second.summary.read_text()
    assert _pieces_and_total(one) == _pieces_and_total(two)
    until_basis = [_block_of(t).splitlines()[:-2] for t in (one, two)]
    assert until_basis[0] == until_basis[1]  # every line before the basis line


def test_a_validated_total_that_is_not_the_sum_is_never_written(tmp_path):
    env = _write_env(tmp_path)
    data = json.loads(env.validated.read_text())
    data["total"] = "9"
    env.validated.write_text(json.dumps(data))
    result = _apply(env)
    assert result["basis"].startswith("estimate job: validated total does not equal")
    block = _block_of(env.summary.read_text())
    assert "- Total:" not in block and "## Effort breakdown" not in block
    assert result["headline"]["source"] == "unchanged"


@pytest.mark.parametrize(
    "spoil",
    [
        lambda d: d.update(valid=False, cause="no pieces"),
        lambda d: d.update(pieces=[]),
        lambda d: d.update(pieces=[dict(d["pieces"][0], hours="0")]),
        lambda d: d.update(pieces=[dict(d["pieces"][0], hours=4)]),
        lambda d: d["pieces"][0].pop("text"),
        lambda d: d["pieces"][0].update(paths="src/a.py"),
    ],
)
def test_an_unusable_validated_result_gives_an_estimate_job_basis(tmp_path, spoil):
    env = _write_env(tmp_path)
    data = json.loads(env.validated.read_text())
    spoil(data)
    env.validated.write_text(json.dumps(data))
    before = env.summary.read_text()
    result = _apply(env, 2)
    after = env.summary.read_text()
    assert result["status"] == "ok" and result["basis"].startswith("estimate job: ")
    assert _basis(env) == result["basis"]
    assert _line(after, "Effort estimate") == _line(before, "Effort estimate")
    assert _line(after, "Complexity") == _line(before, "Complexity")


def test_a_missing_validated_or_classified_file_is_a_result(tmp_path):
    env = _write_env(tmp_path)
    env.validated.unlink()
    assert _apply(env)["basis"].startswith("estimate job: ")
    env = _write_env(tmp_path / "b")
    env.classified.write_text("[]")
    assert _apply(env)["basis"].startswith("estimate job: ")


def test_a_failed_scope_discovery_gives_its_hint_and_no_class(tmp_path):
    hint = f"no subsystem registry for {REPO}"
    env = _write_env(tmp_path, word=None, hint=hint)
    result = _apply(env)
    assert result["basis"] == hint and result["class_key"] is None
    assert result["thin"] is None and result["working_time"] is None
    assert _basis(env) == hint


def test_zero_predicted_paths_gives_its_basis_and_no_class(tmp_path):
    env = _write_env(tmp_path, word="not-complex", hint="no predicted paths")
    result = _apply(env)
    assert result["basis"] == "no predicted paths" and result["class_key"] is None
    assert result["working_time"] is None and result["projected_hours"] is None


# --- FR-22: the range check -------------------------------------------------------

RANGE = OWNERS | {"range_quantiles": ["p25", "p75"]}


def test_a_total_inside_the_range_adds_no_check_line(tmp_path):
    env = _write_env(tmp_path, owners=RANGE, hours=(4, 3))  # Total 7 in 4-9
    result = _apply(env)
    assert result["check"] is None
    assert "Estimate check" not in env.summary.read_text()
    assert result["basis"].startswith(
        f"reference class Bug, complex (n=5, p50 6, range 4-9 h, {SNAPSHOT})"
    )


@pytest.mark.parametrize("hours", [(1, 2), (8, 4)])
def test_a_total_outside_the_range_adds_exactly_one_check_line(tmp_path, hours):
    env = _write_env(tmp_path, owners=RANGE, hours=hours)
    result = _apply(env)
    text = env.summary.read_text()
    assert text.count("Estimate check:") == 1
    block = _block_of(text)
    assert block.splitlines()[-2] == f"- Estimate check: {result['check']}"
    total = sum(hours)
    assert result["check"] == (
        f"Total {total} hours is outside the class range 4-9 h "
        "(p25 to p75 of active hours at 900 s)"
    )
    _apply(env)  # a second run adds no second line
    assert env.summary.read_text().count("Estimate check:") == 1


def test_the_headline_is_the_same_with_or_without_the_check_line(tmp_path):
    for phase in (1, 2):
        with_check = _write_env(tmp_path / f"w{phase}", owners=RANGE, hours=(8, 4))
        without = _write_env(tmp_path / f"n{phase}", owners=OWNERS, hours=(8, 4))
        checked, plain = _apply(with_check, phase), _apply(without, phase)
        assert checked["check"] is not None and plain["check"] is None
        assert checked["headline"] == plain["headline"]
        for label in ("Effort estimate", "Complexity"):
            one = _line(with_check.summary.read_text(), label)
            two = _line(without.summary.read_text(), label)
            assert one == two


def test_with_the_quantiles_null_there_is_no_range_and_no_check_line(tmp_path):
    env = _write_env(tmp_path, owners=OWNERS, hours=(8, 4))
    result = _apply(env)
    assert result["check"] is None and "Estimate check" not in env.summary.read_text()
    assert "range" not in result["basis"]


def test_a_thin_class_has_no_range_and_no_check_line(tmp_path):
    env = _write_env(
        tmp_path, owners=RANGE, hours=(8, 4), summary=_summary_with_type("Feature")
    )
    result = _apply(env)
    assert result["thin"] is True and result["check"] is None
    assert "Estimate check" not in env.summary.read_text()


def test_range_quantiles_that_are_not_two_known_names_mean_no_range(tmp_path):
    for bad in (["p25"], ["p25", "p99"], "p25-p75", ["p25", "p50", "p75"]):
        env = _write_env(
            tmp_path / str(id(bad)),
            owners=OWNERS | {"range_quantiles": bad},
            hours=(8, 4),
        )
        result = _apply(env)
        assert result["check"] is None and "range" not in result["basis"]


# --- the table is read once -------------------------------------------------------


def test_the_table_bytes_are_read_once_and_a_change_during_the_run_is_ignored(
    tmp_path, monkeypatch
):
    env = _write_env(tmp_path / "plain")
    plain = _apply(env)
    env = _write_env(tmp_path / "moving")
    original = el.read_table_bytes
    calls = []

    def read_then_rewrite(path):
        raw = original(path)
        calls.append(path)
        Path(path).write_bytes(b"garbage after the read")
        return raw

    monkeypatch.setattr(el, "read_table_bytes", read_then_rewrite)
    moving = _apply(env)
    assert len(calls) == 1
    assert moving == plain
    assert env.table.read_bytes() == b"garbage after the read"
    # the next run reads the changed file, which is now an invalid table
    assert _apply(env)["basis"] == "no table: invalid"


def test_a_failed_check_still_read_the_table_only_once(tmp_path, monkeypatch):
    env = _write_env(tmp_path)
    env.registry.write_text("changed")
    original, calls = el.read_table_bytes, []
    monkeypatch.setattr(
        el, "read_table_bytes", lambda p: calls.append(p) or original(p)
    )
    _apply(env)
    assert len(calls) == 1


def test_an_unusable_breakdown_never_reads_the_table(tmp_path, monkeypatch):
    env = _write_env(tmp_path)
    env.validated.write_text("{}")
    monkeypatch.setattr(el, "read_table_bytes", lambda p: pytest.fail("read the table"))
    assert _apply(env)["basis"].startswith("estimate job: ")


# --- phases 2 and 3 ---------------------------------------------------------------


def test_the_phase_comes_from_the_constants_block_and_the_override_wins(tmp_path):
    env = _write_env(tmp_path / "a", owners=OWNERS | {"phase": 2})
    assert _apply(env)["phase"] == 2
    assert _apply(env, 1)["phase"] == 1
    for bad in (7, "2", None, True, 0):
        env = _write_env(tmp_path / str(bad), owners=OWNERS | {"phase": bad})
        assert _apply(env)["phase"] == 1


def test_phase_2_sets_the_total_and_a_complex_word(tmp_path):
    env = _write_env(tmp_path, summary=SUMMARY.replace("medium", "simple"))
    result = _apply(env, 2)
    text = env.summary.read_text()
    assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
    assert _line(text, "Complexity") == "- Complexity: complex"
    assert result["headline"] == {
        "source": "total",
        "hours": "7",
        "complexity": "complex",
    }
    assert re.fullmatch(
        r"- Effort estimate: [0-9]+(\.[0-9]+)? hours", _line(text, "Effort estimate")
    )
    assert "## Effort breakdown (worker estimate, not measured)" in text
    assert "not used for routing" not in text
    assert text.count("- spec-route:") == 1  # one line: raised in place, never added
    assert _line(text, "spec-route") == _raised("design - a reason")


@pytest.mark.parametrize(
    "band,expected", [(7, "simple"), (7.5, "simple"), (6.9, "medium"), (1, "medium")]
)
def test_phase_2_splits_a_not_complex_word_by_the_band_on_the_total(
    tmp_path, band, expected
):
    owners = OWNERS | {"band_simple_medium_h": band}
    env = _write_env(tmp_path, owners=owners, word="not-complex")  # Total 7
    result = _apply(env, 2)
    assert _line(env.summary.read_text(), "Complexity") == f"- Complexity: {expected}"
    assert result["headline"]["complexity"] == expected
    assert "band_simple_medium_h" not in result["basis"]


def test_phase_2_with_the_band_null_keeps_the_complexity_line_and_names_the_band(
    tmp_path,
):
    env = _write_env(tmp_path, word="not-complex")
    result = _apply(env, 2)
    text = env.summary.read_text()
    assert _line(text, "Complexity") == "- Complexity: medium (rubric: `refs/claim.md`)"
    assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
    assert "owner values not set: band_simple_medium_h" in result["basis"]
    assert result["headline"]["complexity"] is None
    # a complex word needs no band
    env = _write_env(tmp_path / "c", word="complex")
    assert "band_simple_medium_h" not in _apply(env, 2)["basis"]
    # and phase 1 never asks for it
    env = _write_env(tmp_path / "p1", word="not-complex")
    assert "band_simple_medium_h" not in _apply(env, 1)["basis"]


def test_phase_2_without_a_structural_word_keeps_the_complexity_line(tmp_path):
    env = _write_env(tmp_path, word=None, hint=f"no subsystem registry for {REPO}")
    result = _apply(env, 2)
    text = env.summary.read_text()
    assert _line(text, "Complexity") == "- Complexity: medium (rubric: `refs/claim.md`)"
    assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
    assert result["headline"] == {"source": "total", "hours": "7", "complexity": None}


# --- the spec-route raise (issue 1183, Task 1) -----------------------------------------

ROUTE_OLD = "- spec-route: design - a reason"


def _raised(old):
    return (
        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
        f" every Complex issue goes to brainstorm (the worker wrote: {old})"
    )


def _with_route(route_line, base=SUMMARY):
    return base.replace(ROUTE_OLD, route_line)


@pytest.mark.parametrize("phase", [2, 3])
@pytest.mark.parametrize("old", ["design - a reason", "design — a reason"])
def test_a_complex_word_raises_the_route_and_keeps_the_worker_text(
    tmp_path, phase, old
):
    env = _write_env(
        tmp_path, summary=_with_route(f"- spec-route: {old}"), word="complex"
    )
    _apply(env, phase)
    text = env.summary.read_text()
    assert _line(text, "spec-route") == _raised(old)
    assert text.count("- spec-route:") == 1
    assert "spec-route: design" not in text


def test_a_complex_word_leaves_a_brainstorm_route_byte_equal(tmp_path):
    route = "- spec-route: brainstorm - a reason"
    env = _write_env(tmp_path, summary=_with_route(route), word="complex")
    _apply(env, 3)
    assert _line(env.summary.read_text(), "spec-route") == route


@pytest.mark.parametrize("band,expected", [(7, "simple"), (1, "medium")])
@pytest.mark.parametrize("route", ["design - a reason", "brainstorm - a reason"])
def test_a_not_complex_word_never_changes_the_route(tmp_path, band, expected, route):
    owners = OWNERS | {"band_simple_medium_h": band}
    env = _write_env(
        tmp_path,
        owners=owners,
        word="not-complex",
        summary=_with_route(f"- spec-route: {route}"),
    )
    _apply(env, 2)
    text = env.summary.read_text()
    assert _line(text, "spec-route") == f"- spec-route: {route}"
    assert _line(text, "Complexity") == f"- Complexity: {expected}"


@pytest.mark.parametrize(
    "value",
    ["designer — x", "Brainstorm — r", "brainstorm-ish - r", "— no word", ""],
)
def test_an_unreadable_route_word_is_raised(tmp_path, value):
    route = f"- spec-route: {value}" if value else "- spec-route:"
    env = _write_env(tmp_path, summary=_with_route(route), word="complex")
    _apply(env, 3)
    assert _line(env.summary.read_text(), "spec-route") == _raised(value.strip(" \t"))


def test_the_route_is_left_alone_without_exactly_one_route_line(tmp_path):
    none = SUMMARY.replace(ROUTE_OLD + "\n", "")
    env = _write_env(tmp_path / "none", summary=none, word="complex")
    result = _apply(env, 3)
    text = env.summary.read_text()
    assert result["status"] == "ok" and "- spec-route:" not in text
    two = _with_route(ROUTE_OLD + "\n- spec-route: design - again")
    env = _write_env(tmp_path / "two", summary=two, word="complex")
    result = _apply(env, 3)
    text = env.summary.read_text()
    assert result["status"] == "ok"
    assert ROUTE_OLD in text and "- spec-route: design - again" in text
    assert "raised by the estimate" not in text
    assert _line(text, "Complexity") == "- Complexity: complex"


@pytest.mark.parametrize("case", ["phase-1", "failure-path"])
def test_phase_1_and_the_failure_path_never_change_the_route(tmp_path, case):
    env = _write_env(tmp_path, word="complex")
    before = env.summary.read_text()
    phase = 1
    if case == "failure-path":
        phase = 3
        env.validated.write_text(
            json.dumps({"valid": False, "pieces": [], "total": None, "cause": "x"})
        )
    _apply(env, phase)
    after = env.summary.read_text()
    assert _line(after, "spec-route") == ROUTE_OLD
    if case == "failure-path":
        for label in ("Complexity", "Effort estimate"):
            assert _line(after, label) == _line(before, label)


def test_an_already_complex_summary_with_a_design_route_is_raised(tmp_path):
    base = SUMMARY.replace("medium (rubric: `refs/claim.md`)", "complex")
    env = _write_env(tmp_path, summary=base, word="complex")
    _apply(env, 3)
    assert _line(env.summary.read_text(), "spec-route") == _raised("design - a reason")


def test_a_raised_route_is_stable_on_a_second_phase_3_run(tmp_path):
    env = _write_env(tmp_path, word="complex")
    _apply(env, 3)
    first = env.summary.read_bytes()
    _apply(env, 3)
    assert env.summary.read_bytes() == first
    assert env.summary.read_text().count("(the worker wrote:") == 1


def test_raise_route_is_a_pure_function():
    text = "# S\n- Complexity: complex\n- spec-route: design - r\n"
    raised = el._raise_route(text, "complex")
    assert raised != text and "- spec-route: brainstorm — raised by" in raised
    assert el._raise_route(text, "medium") == text
    assert el._raise_route(text, None) == text
    out = el._raise_route("- spec-route: design — r\r\n", "complex")
    assert out.endswith("(the worker wrote: design — r)\n")
    assert "\r" not in out


def test_the_raised_line_has_the_form_the_brief_accepts(tmp_path):
    """A format test, not consumer coverage.

    It proves the form of the raised line and that its first word is one the brief
    accepts. It does not prove that the coordinator or a model reads the line.
    """
    old = r"design — has spec-route: design, a \1 and \g<word>"
    env = _write_env(
        tmp_path, summary=_with_route(f"- spec-route: {old}"), word="complex"
    )
    _apply(env, 3)
    line = _line(env.summary.read_text(), "spec-route")
    assert line.startswith("- spec-route: brainstorm — raised by the estimate: ")
    assert line == _raised(old)  # the backslash text is copied unchanged
    word = re.match(r"- spec-route: ([A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)", line).group(1)
    assert word == "brainstorm"
    brief.build(1183, "spec", route=word)  # raises brief.BriefRefused otherwise


def test_phase_3_without_an_adopted_arm_falls_back_to_the_total(tmp_path):
    env = _write_env(tmp_path)  # adopted_arm null, class Bug complex not thin
    result = _apply(env, 3)
    text = env.summary.read_text()
    assert _line(text, "Effort estimate") == "- Effort estimate: 7 hours"
    assert result["headline"]["source"] == "total"
    assert result["basis"].startswith(
        "no adopted reference class: worker breakdown total; reference class Bug, complex"
    )
    assert "## Effort breakdown (worker estimate, not measured)" in text


def test_phase_3_with_an_adopted_arm_uses_the_class_p50_of_the_headline_figure(
    tmp_path,
):
    env = _write_env(tmp_path, adopted_arm="arm-a")
    result = _apply(env, 3)
    text = env.summary.read_text()
    assert _line(text, "Effort estimate") == "- Effort estimate: 6 hours"  # p50, not 7
    assert _line(text, "Complexity") == "- Complexity: complex"
    assert result["headline"] == {
        "source": "class_p50",
        "hours": "6",
        "complexity": "complex",
    }
    assert "no adopted reference class" not in result["basis"]
    assert result["basis"].startswith("reference class Bug, complex")
    assert "- Total: 7 hours" in text  # the Total of the pieces is untouched


def test_phase_3_headline_is_the_p50_at_the_primary_threshold_not_a_decoy(tmp_path):
    env = _write_env(
        tmp_path, owners=OWNERS | {"primary_idle_s": 300}, adopted_arm="arm-a"
    )
    _apply(env, 3)
    assert (
        _line(env.summary.read_text(), "Effort estimate")
        == "- Effort estimate: 99 hours"
    )


def test_phase_3_with_a_thin_class_falls_back_to_the_total(tmp_path):
    env = _write_env(
        tmp_path, adopted_arm="arm-a", summary=_summary_with_type("Feature")
    )
    result = _apply(env, 3)
    assert (
        _line(env.summary.read_text(), "Effort estimate")
        == "- Effort estimate: 7 hours"
    )
    assert result["headline"]["source"] == "total"
    assert result["basis"].startswith(
        "no adopted reference class: worker breakdown total; thin evidence ("
    )


def test_phase_3_with_a_non_integer_p50_prints_two_decimals(tmp_path):
    env = _write_env(tmp_path, adopted_arm="arm-a")

    def odd(data):
        entry = data["families"][0]["classes"][1]["by_threshold"][1]
        entry["active_hours"]["p50"] = 4.283611

    _edit_table(env, odd)
    _apply(env, 3)
    assert (
        _line(env.summary.read_text(), "Effort estimate")
        == "- Effort estimate: 4.28 hours"
    )


@pytest.mark.parametrize(
    "p50,expected",
    [
        (5.079722, "5.08"),
        (6.736667, "6.74"),
        (4.285, "4.29"),
        (2.005, "2.01"),
        (6, "6"),
        (4.5, "4.5"),
    ],
)
def test_the_class_p50_headline_is_rounded_like_the_basis_line(tmp_path, p50, expected):
    env = _write_env(tmp_path, adopted_arm="arm-a")

    def set_p50(data):
        entry = data["families"][0]["classes"][1]["by_threshold"][1]
        entry["active_hours"]["p50"] = p50

    _edit_table(env, set_p50)
    result = _apply(env, 3)
    text = env.summary.read_text()
    assert _line(text, "Effort estimate") == f"- Effort estimate: {expected} hours"
    assert result["headline"]["hours"] == expected
    assert f"p50 {expected}" in result["basis"]


def test_a_total_headline_is_never_rounded(tmp_path):
    env = _write_env(
        tmp_path,
        hours=(4.125, 3),
        adopted_arm="arm-a",
        summary=_summary_with_type("Feature"),
    )
    result = _apply(env, 3)
    text = env.summary.read_text()
    assert result["headline"]["source"] == "total"
    assert _line(text, "Effort estimate") == "- Effort estimate: 7.125 hours"
    assert "- Total: 7.125 hours" in text


def test_phase_3_with_the_owner_values_null_falls_back_to_the_total(tmp_path):
    env = _write_env(tmp_path, owners=NULL_OWNERS, adopted_arm="arm-a")
    result = _apply(env, 3)
    assert (
        _line(env.summary.read_text(), "Effort estimate")
        == "- Effort estimate: 7 hours"
    )
    assert result["thin"] is True and result["headline"]["source"] == "total"


# --- the coarser level: the pooled class of the same word ---------------------------

POOLED_STATS = {"min": 2.0, "p25": 3.0, "p75": 6.0, "max": 9.0}
POOLED_BASIS = f"reference class all types, complex (n=7, p50 4.5, {SNAPSHOT})"


def _pooled(env, n=7, p50=4.5, ratio=None, **stats):
    """Replace the pooled ``complex`` row (issue_type null) of the fixture table."""

    def change(data):
        family = data["families"][0]
        kept = [c for c in family["classes"] if c["issue_type"] is not None]
        row = _class(None, "complex", n, _fig(n, p50, **stats), merge=30.0, close=40.0)
        family["classes"] = [*kept, row]
        if ratio is not None:
            family["ratios"].append(ratio)

    _edit_table(env, change)


def test_a_class_below_the_floor_is_looked_up_at_the_pooled_level_of_its_word(
    tmp_path,
):
    # Feature, complex has n=2 (below the floor of 3); the pooled complex row has n=7.
    owners = OWNERS | {"range_quantiles": ["p25", "p75"]}
    env = _write_env(tmp_path, owners=owners, summary=_summary_with_type("Feature"))
    _pooled(
        env,
        ratio=_ratio(None, "complex", "not-complex", 7, 5, 2.5),
        **POOLED_STATS,
    )
    result = _apply(env)
    assert result["level"] == "pooled" and result["thin"] is False
    assert result["class_key"] == {"issue_type": "Feature", "complexity": "complex"}
    assert result["basis"].startswith(
        f"reference class all types, complex (n=7, p50 4.5, range 3-6 h, {SNAPSHOT})"
    )
    assert "Feature" not in result["basis"]
    assert result["working_time"] == {
        "active_hours": {"p50": 4.5, "n": 7, "idle_s": 900},  # not the decoy at 300
        "elapsed_hours": {"p50": 30, "n": 7, "clock_end": "merge"},
    }
    assert result["overhead"]["human_wait"]["hours"] == {"p50": 1, "n": 7}
    assert result["step_ratio"] == {
        "ratio": 2.5,
        "n": 7,
        "n_lower": 5,
        "lower_complexity": "not-complex",
        "figure": "active_hours",
        "idle_s": 900,
    }
    assert result["projected_hours"] == 4.5
    assert "outside the class range 3-6 h" in result["check"]  # the pooled range
    assert _basis(env) == result["basis"]


def test_the_pooled_step_ratio_is_the_pooled_entry_and_null_when_absent_or_thin(
    tmp_path,
):
    feature = _summary_with_type("Feature")
    # An entry of the exact type is never read for the pooled level.
    env = _write_env(tmp_path / "a", summary=feature)
    _pooled(
        env,
        ratio=_ratio("Feature", "complex", "not-complex", 9, 9, 99.0),
        **POOLED_STATS,
    )
    assert _apply(env)["level"] == "pooled"
    assert _apply(env)["step_ratio"] is None  # no pooled entry
    # A pooled entry whose lower side is below the floor of 3 gives null.
    env = _write_env(tmp_path / "b", summary=feature)
    _pooled(env, ratio=_ratio(None, "complex", "not-complex", 7, 2, 2.5))
    assert _apply(env)["step_ratio"] is None


def test_an_unknown_issue_type_is_served_by_the_pooled_level(tmp_path):
    env = _write_env(tmp_path, summary="# Summary\n\n- Type: <feature | bug>\n")
    _pooled(env)
    result = _apply(env)
    assert result["level"] == "pooled" and result["thin"] is False
    assert result["class_key"] == {"issue_type": None, "complexity": "complex"}
    assert result["basis"].startswith(POOLED_BASIS)


def test_a_class_that_reaches_the_floor_is_the_level_used_and_the_pooled_row_is_unused(
    tmp_path,
):
    env = _write_env(tmp_path, summary=_summary_with_type("Bug"))
    _pooled(env, p50=88.0)  # a pooled row that could be read, with another p50
    result = _apply(env)
    assert result["level"] == "exact" and result["thin"] is False
    assert result["basis"].startswith(
        f"reference class Bug, complex (n=5, p50 6, {SNAPSHOT})"
    )
    assert "all types" not in result["basis"] and "88" not in result["basis"]
    assert result["working_time"]["active_hours"] == {"p50": 6, "n": 5, "idle_s": 900}
    assert result["step_ratio"]["ratio"] == 3  # the Bug entry
    assert result["projected_hours"] == 6


@pytest.mark.parametrize(
    "issue_type,word,expected",
    [
        (
            "Feature",
            "complex",
            f"thin evidence (class Feature, complex, n=2, {SNAPSHOT})",
        ),
        ("Epic", "complex", "no records for class Epic, complex"),
        # a pooled complex row with n=7 is never borrowed by another word
        (
            "Docs",
            "not-complex",
            f"thin evidence (class Docs, not-complex, n=2, {SNAPSHOT})",
        ),
    ],
)
def test_when_no_level_reaches_the_floor_the_exact_class_is_reported_thin(
    tmp_path, issue_type, word, expected
):
    env = _write_env(tmp_path, word=word, summary=_summary_with_type(issue_type))
    _pooled(env, n=2 if word == "complex" else 7)  # n=7 is of the wrong word
    result = _apply(env)
    assert result["level"] is None and result["thin"] is True
    assert result["class_key"] == {"issue_type": issue_type, "complexity": word}
    assert result["working_time"] is None and result["projected_hours"] is None
    assert result["overhead"] is None and result["step_ratio"] is None
    assert result["basis"].startswith(expected)
    assert "all types" not in result["basis"]


def test_a_pooled_level_with_no_active_figure_at_the_threshold_does_not_serve(tmp_path):
    env = _write_env(tmp_path, summary=_summary_with_type("Feature"))
    _pooled(env)

    def drop_threshold(data):
        pooled = data["families"][0]["classes"][-1]
        pooled["by_threshold"] = [
            e for e in pooled["by_threshold"] if e["idle_seconds"] != 900
        ]

    _edit_table(env, drop_threshold)
    result = _apply(env)
    assert result["level"] is None and result["thin"] is True
    assert result["basis"].startswith("thin evidence (class Feature, complex, n=2,")


def test_with_an_owner_value_null_the_pooled_level_is_not_read_and_the_basis_is_exact(
    tmp_path,
):
    for missing in (("floor",), ("primary_idle_s",), ("clock_end",)):
        owners = OWNERS | {name: None for name in missing}
        env = _write_env(
            tmp_path / missing[0], owners=owners, summary=_summary_with_type("Feature")
        )
        _pooled(env, n=40)
        result = _apply(env)
        assert result["level"] is None and result["thin"] is True
        assert result["working_time"] is None and result["projected_hours"] is None
        assert result["basis"].startswith("thin evidence (class Feature, complex, ")
        assert "all types" not in result["basis"]


def test_the_shipped_constants_leave_every_level_unreached_with_the_same_basis(
    tmp_path,
):
    # Every owner value null, as shipped, and a pooled row that would reach any floor.
    env = _write_env(tmp_path, owners=NULL_OWNERS, summary=_summary_with_type("Bug"))
    _pooled(env, n=40)
    result = _apply(env)
    assert set(result) == RESULT_KEYS
    assert result["level"] is None and result["thin"] is True
    assert result["working_time"] is None and result["projected_hours"] is None
    assert result["overhead"] is None and result["step_ratio"] is None
    assert result["basis"] == (
        "thin evidence (class Bug, complex, n=5, "
        f"{SNAPSHOT}); owner values not set: floor, primary_idle_s, clock_end; "
        "allowance not set"
    )


def test_phase_3_with_a_pooled_level_uses_the_pooled_p50_when_an_arm_is_adopted(
    tmp_path,
):
    env = _write_env(
        tmp_path / "arm", adopted_arm="arm-a", summary=_summary_with_type("Feature")
    )
    _pooled(env)
    result = _apply(env, 3)
    text = env.summary.read_text()
    assert result["level"] == "pooled"
    assert _line(text, "Effort estimate") == "- Effort estimate: 4.5 hours"  # not 7
    assert result["headline"] == {
        "source": "class_p50",
        "hours": "4.5",
        "complexity": "complex",
    }
    assert "no adopted reference class" not in result["basis"]
    assert result["basis"].startswith(POOLED_BASIS)
    assert "- Total: 7 hours" in text  # the Total of the pieces is untouched
    # Without an adopted arm the headline is the Total, whatever the level.
    env = _write_env(tmp_path / "noarm", summary=_summary_with_type("Feature"))
    _pooled(env)
    result = _apply(env, 3)
    assert (
        _line(env.summary.read_text(), "Effort estimate")
        == "- Effort estimate: 7 hours"
    )
    assert result["headline"]["source"] == "total"
    assert result["basis"].startswith(
        f"no adopted reference class: worker breakdown total; {POOLED_BASIS}"
    )


def test_phase_3_with_no_level_reaching_the_floor_falls_back_to_the_total(tmp_path):
    env = _write_env(
        tmp_path, adopted_arm="arm-a", summary=_summary_with_type("Feature")
    )
    result = _apply(env, 3)  # the pooled row has n=2, below the floor
    assert result["level"] is None and result["thin"] is True
    assert (
        _line(env.summary.read_text(), "Effort estimate")
        == "- Effort estimate: 7 hours"
    )
    assert result["headline"]["source"] == "total"
    assert result["basis"].startswith(
        "no adopted reference class: worker breakdown total; thin evidence (class Feature"
    )


# --- the command line -------------------------------------------------------------


def _command():
    if shutil.which("uv"):
        return ["uv", "run", "--no-project", "python"]
    return [sys.executable]


def _run(tmp_path, *args):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [*_command(), str(_SCRIPT), *args],
        capture_output=True,
        text=True,
        cwd=tmp_path,
        env=env,
        check=False,
    )


def _cli_args(env, *extra):
    return [
        "apply",
        "--summary", str(env.summary),
        "--run", "run-1",
        "--validated", str(env.validated),
        "--classified", str(env.classified),
        "--table", str(env.table),
        "--constants", str(env.constants),
        "--repo", REPO,
        "--root", str(env.root),
        *extra,
    ]  # fmt: skip


def test_cli_apply_prints_one_json_line_and_exits_zero(tmp_path):
    env = _write_env(tmp_path)
    done = _run(tmp_path, *_cli_args(env))
    assert done.returncode == 0, done.stderr
    lines = done.stdout.strip().splitlines()
    assert len(lines) == 1
    assert set(json.loads(lines[0])) == RESULT_KEYS
    assert BEGIN in env.summary.read_text()


def test_cli_apply_data_problems_exit_zero(tmp_path):
    env = _write_env(tmp_path)
    env.table.unlink()
    done = _run(tmp_path, *_cli_args(env))
    assert done.returncode == 0
    assert json.loads(done.stdout)["basis"] == "no table: missing"
    env.summary.write_text(SUMMARY + "\n- Effort estimate: 1 hours\n")
    done = _run(tmp_path, *_cli_args(env))
    assert done.returncode == 0 and json.loads(done.stdout)["status"] == "refused"


def test_cli_phase_override_is_applied(tmp_path):
    env = _write_env(tmp_path)
    done = _run(tmp_path, *_cli_args(env, "--phase-override", "2"))
    assert json.loads(done.stdout)["phase"] == 2
    assert (
        _line(env.summary.read_text(), "Effort estimate")
        == "- Effort estimate: 7 hours"
    )


@pytest.mark.parametrize(
    "drop",
    ["--summary", "--run", "--validated", "--classified", "--table", "--constants",
     "--repo", "--root"],
)  # fmt: skip
def test_cli_apply_missing_argument_exits_nonzero(tmp_path, drop):
    env = _write_env(tmp_path)
    args = _cli_args(env)
    at = args.index(drop)
    del args[at : at + 2]
    assert _run(tmp_path, *args).returncode == 2


def test_cli_apply_bad_phase_override_exits_nonzero(tmp_path):
    env = _write_env(tmp_path)
    for bad in ("4", "x"):
        assert _run(tmp_path, *_cli_args(env, "--phase-override", bad)).returncode == 2


def test_cli_apply_against_the_shipped_files_when_the_real_registry_exists(tmp_path):
    if not _REAL_REGISTRY.is_file():
        pytest.skip("the real registry .dev/estimation is absent")
    env = _write_env(tmp_path)
    args = _cli_args(env)
    for flag, value in (
        ("--table", str(_SHIPPED_TABLE)),
        ("--constants", str(_SHIPPED_CONSTANTS)),
        ("--repo", "IronbellyOrg/IronClaude"),
        ("--root", str(_REPO_ROOT)),
    ):
        args[args.index(flag) + 1] = value
    header = json.loads(_SHIPPED_TABLE.read_text(encoding="utf-8"))["header"]
    result = json.loads(_run(tmp_path, *args).stdout)
    basis = result["basis"]
    assert result["status"] == "ok" and result["phase"] == 3
    rest = basis.removeprefix("no adopted reference class: worker breakdown total; ")
    assert rest.startswith(("reference class ", "thin evidence ")), basis
    assert f"snapshot {header['snapshot_date']} {header['source_commit'][:7]}" in basis
    assert "owner values not set" not in basis
    assert "allowance total_share 0" in basis
    assert (result["projected_hours"] is None) == result["thin"]
    effort = _line(env.summary.read_text(), "Effort estimate")
    if result["thin"]:  # phase 3: the Total only when no level reaches the floor
        assert rest != basis and effort == "- Effort estimate: 7 hours"
    else:
        assert rest == basis and result["headline"]["source"] == "class_p50"
        assert effort == f"- Effort estimate: {result['headline']['hours']} hours"


# --- static checks on the script text ---------------------------------------------


def test_script_has_no_write_verbs():
    text = _SCRIPT.read_text(encoding="utf-8")
    assert [m.group(0) for m in _WRITE_VERBS.finditer(text)] == []


def test_script_names_no_source_tree_path():
    assert "src/superclaude/" not in _SCRIPT.read_text(encoding="utf-8")


def test_script_imports_only_the_standard_library_and_no_network_module():
    text = _SCRIPT.read_text(encoding="utf-8")
    imported = set(re.findall(r"^(?:import|from)\s+(\w+)", text, re.MULTILINE))
    assert imported <= {
        "__future__",
        "argparse",
        "decimal",
        "hashlib",
        "json",
        "posixpath",
        "re",
        "sys",
        "tempfile",
        "pathlib",
    }
    for module in ("subprocess", "socket", "urllib", "http", "os"):
        assert module not in imported


def test_docstring_names_both_headline_fallbacks():
    doc = " ".join(el.__doc__.split())  # the docstring is wrapped: compare unwrapped
    assert "``adopted_arm`` is null" in doc
    assert "when this call sets the Complexity line to ``complex``" in doc


QUOTED = [
    f"The block starts with `{BEGIN}` and ends with `{END}`.",
    f"```\n{BEGIN}\n```",
    f"~~~\n{BEGIN}\nold\n{END}\n~~~",
    f"~~~\n```\n~~~\n```\n{END}\n```",
    f"````\n```\n{BEGIN}\n````",
    f"~~~~\n~~~\n{BEGIN}\n~~~~",
    f"```\n```python\n{BEGIN}\n```",
]


@pytest.mark.parametrize("quoted", QUOTED)
def test_quoted_markers_are_not_the_block(tmp_path, quoted):
    env = _write_env(tmp_path)
    env.summary.write_text(SUMMARY + f"\n{quoted}\n")
    assert _apply(env)["status"] == "ok"
    first = env.summary.read_text()
    assert first.startswith(SUMMARY + f"\n{quoted}\n\n{BEGIN}\n")
    assert _apply(env)["status"] == "ok"
    assert env.summary.read_text() == first


@pytest.mark.parametrize("quoted", QUOTED)
def test_the_real_block_is_replaced_beside_quoted_markers(tmp_path, quoted):
    env = _write_env(tmp_path)
    tail = "\n```\ncode\n```\n"
    env.summary.write_text(SUMMARY + f"\n{quoted}\n\n  {BEGIN}\nstale\n{END}\n{tail}")
    assert _apply(env)["status"] == "ok"
    text = env.summary.read_text()
    assert "stale\n" not in text
    assert text.startswith(SUMMARY + f"\n{quoted}\n\n{BEGIN}\n")
    assert text.endswith(f"{END}\n{tail}")


@pytest.mark.parametrize(
    "before", ["````\n```\n````", "~~~~\n~~~\n~~~~", "```x``` inline\n"]
)
def test_the_real_block_is_replaced_after_a_longer_fence(tmp_path, before):
    env = _write_env(tmp_path)
    tail = "```\ncode\n```\n"
    env.summary.write_text(SUMMARY + f"\n{before}\n{BEGIN}\nstale\n{END}\n{tail}")
    assert _apply(env)["status"] == "ok"
    text = env.summary.read_text()
    assert "stale\n" not in text and text.count(BEGIN) == 1


def test_the_summary_keeps_its_mode_and_no_planted_link_is_written(tmp_path):
    env = _write_env(tmp_path)
    env.summary.chmod(0o640)
    private = tmp_path / "private"
    private.write_text("untouched")
    planted = env.summary.with_name(env.summary.name + ".estimate-tmp")
    planted.symlink_to(private)
    before = sorted(p.name for p in tmp_path.iterdir())
    assert _apply(env)["status"] == "ok"
    assert private.read_text() == "untouched"
    assert not env.summary.is_symlink()
    assert env.summary.stat().st_mode & 0o777 == 0o640
    assert sorted(p.name for p in tmp_path.iterdir()) == before


@pytest.mark.parametrize(("umask", "mode"), [(0o022, 0o644), (0o077, 0o600)])
def test_a_new_record_follows_the_umask_and_leaves_no_scratch_file(
    tmp_path, umask, mode
):
    folder = tmp_path / "run"
    folder.mkdir()
    (folder / "result.json.tmp").symlink_to(tmp_path / "private")
    previous = os.umask(umask)
    try:
        assert el.write_record(str(folder), {"a": 1}) is None
    finally:
        os.umask(previous)
    assert not (tmp_path / "private").exists()
    assert (folder / "result.json").stat().st_mode & 0o777 == mode
    assert sorted(p.name for p in folder.iterdir()) == [
        "result.json",
        "result.json.tmp",
    ]
