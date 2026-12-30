"""Task 7: the shipped reference table and the ``estimate build-table`` command."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
from decimal import Decimal
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.estimate import estimate_table as et
from superclaude.cli.main import main

REPO_ROOT = Path(__file__).resolve().parents[2]
ESTIMATION = REPO_ROOT / ".dev" / "estimation"
SNAPSHOT = ESTIMATION / "dataset" / "941292874988"
REGISTRY = ESTIMATION / "subsystems.json"
SKILL = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol"
DEFINITIONS = SKILL / "refs" / "estimate.md"
SHIPPED = SKILL / "data" / "estimate-table.json"
# The claim-side reader of the constants block: the oracle for the header policies.
_LOOKUP_SPEC = importlib.util.spec_from_file_location(
    "estimate_lookup_table_test", SKILL / "scripts" / "estimate_lookup.py"
)
lookup = importlib.util.module_from_spec(_LOOKUP_SPEC)
_LOOKUP_SPEC.loader.exec_module(lookup)
COMMIT = "0123456789abcdef0123456789abcdef01234567"
HEADER_FIELDS = {
    "schema_version",
    "snapshot_date",
    "source_commit",
    "dataset_sha256",
    "registry_sha256",
    "definitions_sha256",
    "repositories_covered",
    "policies",
    "adopted_arm",
}
POLICY_FIELDS = {
    "gap_rule",
    "idle_thresholds_s",
    "primary_idle_s",
    "clock_end",
    "range_quantiles",
}

needs_snapshot = pytest.mark.skipif(
    not (SNAPSHOT / "table.json").is_file() or not REGISTRY.is_file(),
    reason="snapshot folder or registry is absent",
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)


@pytest.fixture(scope="module")
def built(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("table") / "estimate-table.json"
    et.run(SNAPSHOT, COMMIT, out, DEFINITIONS)
    return out


# ---- the build ----


@needs_snapshot
def test_two_builds_are_byte_identical(tmp_path, built):
    again = tmp_path / "again.json"
    result = CliRunner().invoke(
        main,
        [
            "estimate",
            "build-table",
            "--snapshot",
            str(SNAPSHOT),
            "--source-commit",
            COMMIT,
            "--out",
            str(again),
            "--definitions",
            str(DEFINITIONS),
        ],
    )
    assert result.exit_code == 0, result.output
    assert again.read_bytes() == built.read_bytes()


@needs_snapshot
def test_every_figure_of_every_class_matches_the_snapshot_table(built):
    stored = load(SNAPSHOT / "table.json")
    ours = load(built)
    assert [f["name"] for f in ours["families"]] == [
        f["name"] for f in stored["families"]
    ]
    checked = 0
    for mine, theirs in zip(ours["families"], stored["families"]):
        assert mine["ratios"] == theirs["ratios"]
        assert mine["class_key"] == theirs["class_key"]
        assert len(mine["classes"]) == len(theirs["classes"])
        for a, b in zip(mine["classes"], theirs["classes"]):
            assert a == b
            checked += 1
    assert checked >= 5
    assert ours["header"]["policies"]["idle_thresholds_s"] == [
        int(t) for t in stored["idle_thresholds_seconds"]
    ]


@needs_snapshot
def test_header_has_exactly_the_listed_fields(built):
    header = load(built)["header"]
    assert set(header) == HEADER_FIELDS
    assert set(header["policies"]) == POLICY_FIELDS
    assert header["schema_version"] == "1"
    assert header["source_commit"] == COMMIT
    assert header["adopted_arm"] is None
    _, owner = lookup.load_constants(str(DEFINITIONS))
    for key in ("primary_idle_s", "clock_end", "range_quantiles"):
        assert header["policies"][key] == owner[key]  # KeyError if the block lacks it
    assert header["repositories_covered"] == ["IronbellyOrg/IronClaude"]
    manifest = json.loads((SNAPSHOT / "manifest.json").read_text())
    assert header["snapshot_date"] == manifest["raw_data_captured"]
    assert header["registry_sha256"] == manifest["registry_sha256"]
    assert header["dataset_sha256"] == sha((SNAPSHOT / "dataset.jsonl").read_bytes())


@needs_snapshot
def test_adopted_arm_option_is_recorded_in_the_header_and_defaults_to_null(
    tmp_path, built
):
    out = tmp_path / "adopted.json"
    args = ["estimate", "build-table", "--snapshot", str(SNAPSHOT)]
    args += ["--source-commit", COMMIT, "--out", str(out)]
    args += ["--definitions", str(DEFINITIONS)]
    result = CliRunner().invoke(main, args + ["--adopted-arm", "class-median"])
    assert result.exit_code == 0, result.output
    assert load(out)["header"]["adopted_arm"] == "class-median"
    # the option changes nothing but that one header value
    plain = load(built)
    plain["header"]["adopted_arm"] = "class-median"
    assert load(out) == plain
    # the API takes the same argument, and without it the header stays null
    assert et.build(SNAPSHOT, COMMIT, DEFINITIONS, "x")["header"]["adopted_arm"] == "x"
    assert et.build(SNAPSHOT, COMMIT, DEFINITIONS)["header"]["adopted_arm"] is None
    assert load(built)["header"]["adopted_arm"] is None


def _edited_definitions(tmp_path, change):
    text = DEFINITIONS.read_bytes().decode("utf-8")
    changed = change(text)
    assert changed != text
    copy = tmp_path / "estimate.md"
    copy.write_bytes(changed.encode("utf-8"))
    return copy


@needs_snapshot
def test_header_policies_follow_the_constants_block_of_the_definitions_file(tmp_path):
    copy = _edited_definitions(
        tmp_path,
        lambda t: t.replace('"primary_idle_s": 900', '"primary_idle_s": 300').replace(
            '"clock_end": "merge"', '"clock_end": "close"'
        ),
    )
    out = tmp_path / "out.json"
    et.run(SNAPSHOT, COMMIT, out, copy)
    header = load(out)["header"]
    assert header["policies"]["primary_idle_s"] == 300
    assert header["policies"]["clock_end"] == "close"
    # an owner edit of the block does not change the hash
    original = DEFINITIONS.read_bytes().decode("utf-8")
    assert header["definitions_sha256"] == et.definitions_hash(original)


@needs_snapshot
def test_build_copies_an_explicit_null(tmp_path):
    copy = _edited_definitions(
        tmp_path, lambda t: t.replace('"clock_end": "merge"', '"clock_end": null')
    )
    out = tmp_path / "out.json"
    et.run(SNAPSHOT, COMMIT, out, copy)
    assert load(out)["header"]["policies"]["clock_end"] is None


def _no_block(text):
    return text.replace('"estimate_constants"', '"estimate_constantz"')


def _two_blocks(text):
    return text + '\n```json\n{"estimate_constants": {}}\n```\n'


def _bad_json(text):
    return text.replace('"floor": 3,', '"floor": 3 3,')


def _no_object(text):
    return re.sub(
        r"```json\n.*?\n```",
        '```json\n{"estimate_constants": 5}\n```',
        text,
        count=1,
        flags=re.S,
    )


def _no_clock_end(text):
    return text.replace('    "clock_end": "merge",\n', "")


@needs_snapshot
@pytest.mark.parametrize(
    "change",
    [_no_block, _two_blocks, _bad_json, _no_object, _no_clock_end],
)
def test_build_refuses_a_bad_constants_block_and_writes_nothing(tmp_path, change):
    copy = _edited_definitions(tmp_path, change)
    out = tmp_path / "out.json"
    out.write_bytes(b"kept")
    with pytest.raises(et.EstimateTableError):
        et.run(SNAPSHOT, COMMIT, out, copy)
    assert out.read_bytes() == b"kept"


@needs_snapshot
def test_no_class_is_marked_thin(built):
    assert not re.search(r"thin", built.read_text(encoding="utf-8"))


FORBIDDEN = [
    r"#\d",
    "record_key",
    r"IronbellyOrg(?:/|__)(?!IronClaude(?![A-Za-z0-9_.-]))",  # any other repository
    r"\.dev/estimation/local",
]  # the shipped pattern is matched ignoring case


@needs_snapshot
@pytest.mark.parametrize("pattern", FORBIDDEN)
def test_written_file_holds_no_record_or_private_name(built, pattern):
    assert re.search(pattern, built.read_text(encoding="utf-8"), re.I) is None


def test_the_private_name_guard_ignores_case():
    assert et.FORBIDDEN.search("ironbellyorg/other-repo")
    assert et.FORBIDDEN.search("IRONBELLYORG__Secret")
    assert not et.FORBIDDEN.search("ironbellyorg/ironclaude")


@needs_snapshot
def test_build_refuses_a_missing_source_commit(tmp_path):
    result = CliRunner().invoke(
        main,
        ["estimate", "build-table", "--snapshot", str(SNAPSHOT)],
    )
    assert result.exit_code != 0
    assert "--source-commit" in result.output


# ---- definitions_sha256 ----


def test_constants_block_changes_leave_the_definitions_hash_unchanged():
    text = DEFINITIONS.read_bytes().decode("utf-8")
    changed = text.replace('"floor": 3', '"floor": 5')
    assert changed != text
    assert et.definitions_hash(changed) == et.definitions_hash(text)


def test_a_definition_sentence_change_changes_the_hash():
    text = DEFINITIONS.read_bytes().decode("utf-8")
    changed = text.replace("Definition: complexity.", "Definition: complexity!", 1)
    assert changed != text
    assert et.definitions_hash(changed) != et.definitions_hash(text)


def test_definitions_hash_rule_on_a_small_text():
    block = '```json\n{"estimate_constants": {"floor": null}}\n```\n'
    other = "```text\nkept\n```\n"
    text = f"head\n{other}{block}tail\n"
    assert et.definitions_hash(text) == sha(f"head\n{other}tail\n".encode())


@pytest.mark.parametrize(
    "text",
    [
        "no block\n",
        '```json\n{"estimate_constants": 1}\n```\n```json\n{"estimate_constants": 2}\n```\n',
    ],
)
def test_definitions_hash_needs_exactly_one_constants_block(text):
    with pytest.raises(et.EstimateTableError):
        et.definitions_hash(text)


# ---- the shipped table ----


def test_shipped_table_exists_and_is_valid_json():
    table = load(SHIPPED)
    assert set(table) == {"header", "families"}
    assert set(table["header"]) == HEADER_FIELDS


@pytest.mark.skipif(not REGISTRY.is_file(), reason="registry file is absent")
def test_shipped_table_matches_the_registry_and_the_definitions():
    header = load(SHIPPED)["header"]
    assert header["registry_sha256"] == sha(REGISTRY.read_bytes())
    assert header["definitions_sha256"] == et.definitions_hash(
        DEFINITIONS.read_bytes().decode("utf-8")
    )


def test_shipped_pooled_rows_hold_every_record_of_their_word():
    """The row with ``issue_type`` null is the lookup's all-types fallback: for each
    complexity word of a family its n is the sum of the typed rows and the no-type
    row of that word, never the no-type records alone."""
    for family in load(SHIPPED)["families"]:
        by_word = {}
        for c in family["classes"]:
            by_word.setdefault(c["complexity"], []).append(c)
        for word in family["words"]:
            rows = by_word[word]
            pooled = [c for c in rows if c["issue_type"] is None]
            others = [c for c in rows if c["issue_type"] is not None]
            assert len(pooled) == 1, (family["name"], word)
            assert pooled[0]["n_records"] == sum(c["n_records"] for c in others)
        # a word outside the family's words (no-paths) has no pooled row
        for word, rows in by_word.items():
            if word not in family["words"]:
                assert all(c["issue_type"] is not None for c in rows)


def test_shipped_table_passes_the_skill_folder_text_checks():
    text = SHIPPED.read_text(encoding="utf-8")
    assert "src/superclaude/" not in text
    assert "{owner}/{repo}" not in text
    for pattern in FORBIDDEN:
        assert re.search(pattern, text) is None
    assert not re.search(
        r"\b(?:git\s+(?:add|commit|push|merge|stash)|gh\s+(?:pr|api))(?![\w-])", text
    )
