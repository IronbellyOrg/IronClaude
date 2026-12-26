"""Which configurations a request made by hand may run (issue 917, q-095bec; issue 1720).

`v0`, `quick-t3`, `standard` and `deep` run; the other seven names are refused before any model
call. Invented text only.
"""

from __future__ import annotations

import json

import pytest
from click.testing import CliRunner
from test_contract_amendments import intake, make_request, write

from superclaude.cli.asks import decision_decide, decision_shadow
from superclaude.cli.main import main
from superclaude.cli.review.decide import contract

SWITCHED_OFF = (
    "quick-t4",
    "direct-t3",
    "direct-t4",
    "quick-worker-tier2",
    "quick-duo",
    "quick-trio",
    "deep-opus",
)
READY = ("quick-t3", "standard", "deep")
REFUSAL = "is switched off; these run: v0, quick-t3, standard, deep"


def test_exactly_seven_named_configurations_are_switched_off():
    assert contract.NOT_READY == SWITCHED_OFF
    assert set(contract.CONFIG_DEPTH) - set(contract.NOT_READY) == set(READY)
    # no switched-off name is what a bare `--depth` picks
    assert set(contract.DEPTH_CONFIG.values()) == set(READY)


def test_the_two_other_switches_are_still_off():
    """Building a deeper run for a worker's question, and the side-by-side trial, stay off."""
    assert decision_decide.DEPTHS_READY is False
    assert decision_shadow.SHADOW_ENABLED_DEFAULT is False


@pytest.mark.parametrize("config", SWITCHED_OFF)
def test_intake_refuses_a_switched_off_run_before_any_call(tmp_path, config):
    out = intake(tmp_path, make_request(tmp_path, config=config))
    assert out.exit_code == 2
    assert f"configuration {config} {REFUSAL}" in out.output
    # no run folder: no clock, no call ledger, nothing a later step could start from
    assert not (tmp_path / "run").exists()


@pytest.mark.parametrize(
    "over,runs",
    [
        ({}, ("standard", "standard")),  # neither `config` nor `depth`
        ({"config": "v0"}, ("v0", "standard")),
        ({"config": "v0", "depth": "deep"}, ("v0", "deep")),
        *(({"config": c}, (c, contract.CONFIG_DEPTH[c])) for c in READY),
        *(({"depth": d}, (contract.DEPTH_CONFIG[d], d)) for d in contract.DEPTHS),
    ],
    ids=str,
)
def test_intake_accepts_what_runs_and_it_resolves_as_asked(tmp_path, over, runs):
    request = make_request(tmp_path, **over)
    out = intake(tmp_path, request)
    assert out.exit_code == 0, out.output
    assert contract.resolve_config_depth(request) == runs
    assert contract.switched_off(request) is None


@pytest.mark.parametrize("over", [{"config": "v0"}, {"config": "v0", "depth": "deep"}])
def test_a_request_that_names_v0_still_writes_a_v0_result(tmp_path, over):
    request = make_request(tmp_path, **over)
    assert intake(tmp_path, request).exit_code == 0
    code, result = write(tmp_path, request)
    assert code == 0 and result["config"] == "v0"


def test_with_the_full_pipeline_refused_a_bare_request_runs_v0(tmp_path, monkeypatch):
    """The eval refuses the full pipeline (`eval/decide_arm.py`): its bare request is `v0`."""
    monkeypatch.setattr(contract, "NOT_READY", ("standard", "deep", "deep-opus"))
    request = make_request(tmp_path)
    assert contract.resolve_config_depth(request) == ("v0", "standard")
    assert contract.switched_off(request) is None
    refused = contract.switched_off({**request, "depth": "deep"})
    assert "configuration deep is switched off; these run: v0, quick-t3, " in refused


@pytest.mark.parametrize(
    "command,config",
    [
        (["preflight"], "direct-t3"),
        (["preflight"], "quick-duo"),
        (["preflight"], "deep-opus"),
        (["quick-run", "--prepare"], "direct-t3"),
        (["quick-run", "--prepare"], "quick-t4"),
    ],
    ids=str,
)
def test_the_later_steps_refuse_a_run_that_skipped_intake(tmp_path, command, config):
    """A session that skips `intake`, or resumes an old run folder, gets no call either."""
    path = tmp_path / "request.json"
    path.write_text(json.dumps(make_request(tmp_path, config=config)), encoding="utf-8")
    out = CliRunner().invoke(
        main, ["review", "decide", *command, "--request", str(path)]
    )
    assert out.exit_code == 2
    assert f"configuration {config} {REFUSAL}" in out.output
    assert not (tmp_path / "run").exists()
