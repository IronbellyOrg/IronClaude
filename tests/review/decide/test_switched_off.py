"""Only `v0` and `quick-t3` run (issue 917, q-095bec; issue 1720). Invented text only."""

from __future__ import annotations

import json

import pytest
from click.testing import CliRunner
from test_contract_amendments import intake, make_request, write

from superclaude.cli.main import main
from superclaude.cli.review.decide import contract

SWITCHED_OFF = (
    "quick-t4",
    "quick-duo",
    "quick-trio",
    "direct-t3",
    "direct-t4",
    "quick-worker-tier2",
    "standard",
    "deep",
    "deep-opus",
)


def test_every_named_configuration_but_v0_and_quick_t3_is_switched_off():
    assert set(contract.NOT_READY) == set(SWITCHED_OFF)
    assert set(contract.CONFIG_DEPTH) - set(SWITCHED_OFF) == {"quick-t3"}


@pytest.mark.parametrize(
    "over",
    [
        *({"config": c} for c in SWITCHED_OFF),
        *({"depth": d} for d in ("standard", "deep")),
    ],
    ids=str,
)
def test_intake_refuses_a_switched_off_run_before_any_call(tmp_path, over):
    out = intake(tmp_path, make_request(tmp_path, **over))
    assert out.exit_code == 2
    assert "is switched off; these run: v0, quick-t3" in out.output
    # no run folder: no clock, no call ledger, nothing a later step could start from
    assert not (tmp_path / "run").exists()


@pytest.mark.parametrize(
    "over", [{}, {"config": "v0"}, {"config": "v0", "depth": "deep"}], ids=str
)
def test_the_normal_run_is_v0(tmp_path, over):
    request = make_request(tmp_path, **over)
    assert intake(tmp_path, request).exit_code == 0
    code, result = write(tmp_path, request)
    assert code == 0 and result["config"] == "v0"


@pytest.mark.parametrize("over", [{"config": "quick-t3"}, {"depth": "quick"}], ids=str)
def test_intake_accepts_quick_t3(tmp_path, over):
    request = make_request(tmp_path, **over)
    assert intake(tmp_path, request).exit_code == 0
    assert contract.resolve_config_depth(request) == ("quick-t3", "quick")


@pytest.mark.parametrize(
    "command,config",
    [
        (["preflight"], "quick-duo"),
        (["preflight"], "direct-t3"),
        (["preflight"], "standard"),  # `quick-run` refuses a full pipeline on its own
        (["quick-run", "--prepare"], "quick-t4"),
        (["quick-run", "--prepare"], "direct-t3"),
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
    assert "is switched off; these run: v0, quick-t3" in out.output
    assert not (tmp_path / "run").exists()
