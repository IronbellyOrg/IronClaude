"""Task 7: the shipped reference table and the ``estimate build-table`` command."""

from __future__ import annotations

import hashlib
import json
import re
from decimal import Decimal
from pathlib import Path

import pytest

from superclaude.cli.estimate import estimate_table as et

REPO_ROOT = Path(__file__).resolve().parents[2]
ESTIMATION = REPO_ROOT / ".dev" / "estimation"
SNAPSHOT = ESTIMATION / "dataset" / "4ee616f7a807"
REGISTRY = ESTIMATION / "subsystems.json"
SKILL = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol"
DEFINITIONS = SKILL / "refs" / "estimate.md"
SHIPPED = SKILL / "data" / "estimate-table.json"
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

# Historical builds and provenance run explicitly in acceptance/estimate/.


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)


# ---- the build ----


FORBIDDEN = [
    r"#\d",
    "record_key",
    r"IronbellyOrg(?:/|__)(?!IronClaude(?![A-Za-z0-9_.-]))",  # any other repository
    r"\.dev/estimation/local",
]


# ---- definitions_sha256 ----


def test_constants_block_changes_leave_the_definitions_hash_unchanged():
    text = DEFINITIONS.read_bytes().decode("utf-8")
    changed = text.replace('"floor": null', '"floor": 5')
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
