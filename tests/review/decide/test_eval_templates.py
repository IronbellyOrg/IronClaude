"""The four decide-eval panel templates: they validate and resolve to the expected models.

`panel validate` and `panel resolve` read local files only and make no model call. The resolve tests pass
`--template` and `--tiers` explicitly (the packaged tier file), so a project or home tier file or the
SUPERCLAUDE_REVIEW_* variables cannot change the result.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main

DATA = Path(__file__).resolve().parents[3] / "src/superclaude/cli/review/data"
TIERS = DATA / "review-tiers.default.json"
NAMES = ("solo-t1b", "solo-t3", "small3", "small2")
EXCLUDE = (
    "--strict-distinct",
    "--hard-exclude-class",
    "gpt",
    "--hard-exclude-class",
    "muse",
)


def _file(name: str) -> Path:
    return DATA / f"review-panel.decide-eval-{name}.json"


@pytest.fixture(autouse=True)
def _clean_env(monkeypatch):
    for var in (
        "SUPERCLAUDE_REVIEW_PANEL",
        "SUPERCLAUDE_REVIEW_TIERS",
        "SUPERCLAUDE_REVIEW_ENV",
    ):
        monkeypatch.delenv(var, raising=False)


def _resolve(name: str, *extra: str) -> list[dict]:
    res = CliRunner().invoke(
        main,
        ["review", "panel", "resolve", "--env", "gateway", "--run-id", "owner30-s1",
         "--template", str(_file(name)), "--tiers", str(TIERS), *extra],
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    return json.loads(res.output)["reviewers"]


@pytest.mark.parametrize("name", NAMES)
def test_template_validates(name):
    res = CliRunner().invoke(main, ["review", "panel", "validate", str(_file(name))])
    assert res.exit_code == 0, res.output


@pytest.mark.parametrize("name", NAMES)
def test_template_ids_are_distinct_and_one_slot_is_fixed(name):
    obj = json.loads(_file(name).read_text(encoding="utf-8"))
    assert obj["schema"] == "review-panel/1"
    assert obj["template_id"] == f"decide-eval-{name}"
    assert sum(s["strategy"] == "fixed" for s in obj["slots"]) == 1


def test_template_ids_and_versions_are_unique_per_file():
    ids = [
        json.loads(_file(n).read_text(encoding="utf-8"))["template_id"] for n in NAMES
    ]
    assert len(set(ids)) == len(NAMES)


def test_solo_t1b_resolves_to_sonnet():
    assert [r["model"] for r in _resolve("solo-t1b")] == ["claude-sonnet-5-6"]


def test_solo_t3_resolves_to_qwen_because_glm_is_never_seated():
    assert [r["model"] for r in _resolve("solo-t3")] == ["qwen4-max"]


def test_small3_holds_three_distinct_models_outside_gpt_and_muse():
    models = [r["model"] for r in _resolve("small3", *EXCLUDE)]
    classes = json.loads(TIERS.read_text(encoding="utf-8"))["classes"]
    assert len(models) == 3 and len(set(models)) == 3
    assert not {classes[m] for m in models} & {"gpt", "muse"}


def test_small2_holds_two_distinct_tier3_models():
    models = [r["model"] for r in _resolve("small2")]
    stand_ins = json.loads(TIERS.read_text(encoding="utf-8"))["environments"][
        "gateway"
    ]["stand_ins"]["tier3"]
    assert models[0] == "qwen4-max" and models[1] in stand_ins
