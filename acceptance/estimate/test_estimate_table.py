import json
import re
from pathlib import Path

import pytest
from click.testing import CliRunner

from acceptance.estimate.inputs import evidence_root
from superclaude.cli.estimate import estimate_table as et
from superclaude.cli.main import main
from tests.estimate.test_estimate_table import (
    COMMIT,
    DEFINITIONS,
    FORBIDDEN,
    HEADER_FIELDS,
    POLICY_FIELDS,
    SHIPPED,
    load,
    sha,
)

ESTIMATION = evidence_root()
SNAPSHOT = ESTIMATION / "dataset" / "941292874988"
REGISTRY = ESTIMATION / "subsystems.json"


@pytest.fixture(scope="module")
def built(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("table") / "estimate-table.json"
    et.run(SNAPSHOT, COMMIT, out, DEFINITIONS)
    return out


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


def test_header_has_exactly_the_listed_fields(built):
    header = load(built)["header"]
    assert set(header) == HEADER_FIELDS
    assert set(header["policies"]) == POLICY_FIELDS
    assert header["schema_version"] == "1"
    assert header["source_commit"] == COMMIT
    assert header["adopted_arm"] is None
    assert header["policies"]["primary_idle_s"] is None
    assert header["policies"]["clock_end"] is None
    assert header["policies"]["range_quantiles"] == ["p25", "p50", "p75"]
    assert header["repositories_covered"] == ["IronbellyOrg/IronClaude"]
    manifest = json.loads((SNAPSHOT / "manifest.json").read_text())
    assert header["snapshot_date"] == manifest["raw_data_captured"]
    assert header["registry_sha256"] == manifest["registry_sha256"]
    assert header["dataset_sha256"] == sha((SNAPSHOT / "dataset.jsonl").read_bytes())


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


def test_no_class_is_marked_thin(built):
    assert not re.search(r"thin", built.read_text(encoding="utf-8"))


@pytest.mark.parametrize("pattern", FORBIDDEN)
def test_written_file_holds_no_record_or_private_name(built, pattern):
    assert re.search(pattern, built.read_text(encoding="utf-8")) is None


def test_build_refuses_a_missing_source_commit(tmp_path):
    result = CliRunner().invoke(
        main,
        ["estimate", "build-table", "--snapshot", str(SNAPSHOT)],
    )
    assert result.exit_code != 0
    assert "--source-commit" in result.output


def test_shipped_table_matches_the_registry_and_the_definitions():
    header = load(SHIPPED)["header"]
    assert header["registry_sha256"] == sha(REGISTRY.read_bytes())
    assert header["definitions_sha256"] == et.definitions_hash(
        DEFINITIONS.read_bytes().decode("utf-8")
    )
