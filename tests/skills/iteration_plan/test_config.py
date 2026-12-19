"""Team file loader tests: one test per kept behaviour."""

import copy
import json
import sys
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import config  # noqa: E402

SAMPLE = json.loads(
    (Path(__file__).parent / "fixtures" / "team-sample.json").read_text()
)


def sample():
    return copy.deepcopy(SAMPLE)


def refused(mut, path_part, code="E-ITER-CONFIG-INVALID"):
    cfg = sample()
    mut(cfg)
    with pytest.raises(config.ConfigError) as ei:
        config.validate(cfg)
    assert ei.value.code == code
    assert path_part in ei.value.key_path, (ei.value.key_path, ei.value.message)


def test_a_valid_file_loads_with_its_defaults_filled(tmp_path):
    p = tmp_path / "team.json"
    p.write_text(json.dumps(sample()))
    loaded = config.load(str(p))
    cfg = loaded["config"]
    assert cfg["organization"] == "sample-org" and len(loaded["sha256"]) == 64
    assert cfg["clickup_skill"] == config.DEFAULT_CLICKUP_SKILL
    assert cfg["run_root"] == config.DEFAULT_RUN_ROOT
    assert cfg["writes"]["blocked-by"] is False and cfg["writes"]["board-add"] is True
    assert cfg["people"][0]["share"] == 1 and cfg["people"][0]["launch"] == "watcher"
    assert (
        config.approver(cfg)["id"] == "kim"
        and config.task_id("payments", "kim") == "payments-kim"
    )


def test_a_missing_file_is_config_missing_and_bad_json_is_invalid(tmp_path):
    with pytest.raises(config.ConfigError) as ei:
        config.load(str(tmp_path / "nope.json"))
    assert ei.value.code == "E-ITER-CONFIG-MISSING"
    (tmp_path / "bad.json").write_text("{not json")
    with pytest.raises(config.ConfigError) as ei:
        config.load(str(tmp_path / "bad.json"))
    assert ei.value.code == "E-ITER-CONFIG-INVALID"


def test_the_shipped_example_is_refused_as_a_leftover_placeholder():
    with pytest.raises(config.ConfigError) as ei:
        config.load(str(SKILL / "templates" / "team.example.json"))
    assert "placeholder" in ei.value.message


def test_a_wrong_schema_a_token_and_a_bad_login_are_refused():
    refused(lambda c: c.update(schema="other/1"), "schema")
    refused(
        lambda c: c["areas"][0].update(meaning="ghp_" + "a" * 36), "areas[0].meaning"
    )
    refused(lambda c: c["people"][0].update(login="not a login!"), "people[0].login")
    refused(lambda c: c.update(surprise=1), "surprise")
