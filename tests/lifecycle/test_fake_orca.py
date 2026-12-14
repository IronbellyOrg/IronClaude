"""Self-test of the strict fake Orca (``tests/lifecycle/fake_orca.py``)."""

from __future__ import annotations

import json
import subprocess
import sys

import pytest

from superclaude.cli.sweep import probes
from tests.lifecycle import fake_orca

SAMPLES = {
    "<run>": "run_0123456789ab",
    "<dispatch>": "ctx_0123456789ab",
    "<limit>": "50",
    "<cursor>": "abc",
}
REPLY = {"stdout": "served\n", "exit": 0}


def expand(template):
    return [SAMPLES.get(token, token) for token in template]


def call(tmp_path, state, argv):
    state_file = tmp_path / "state.json"
    state_file.write_text(json.dumps(state), encoding="utf-8")
    receipt = tmp_path / "receipt.jsonl"
    env = {"FAKE_ORCA_STATE": str(state_file), "LIFECYCLE_RECEIPT": str(receipt)}
    proc = subprocess.run(
        [sys.executable, "-B", fake_orca.__file__, *argv],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    lines = receipt.read_text().splitlines() if receipt.exists() else []
    return proc, [json.loads(line) for line in lines]


def configured(argv):
    if argv[:2] == ["orchestration", "run-current"]:
        return {"run_current": [REPLY]}
    if argv[:2] == ["orchestration", "run-list"]:
        return {"run_list": REPLY}
    if argv[:2] == ["orchestration", "send"]:
        return {"send": REPLY}
    return {"replies": {" ".join(argv): REPLY}}


def test_templates_cover_the_sweep_allowlist():
    assert set(fake_orca.TEMPLATES) >= set(probes.ALLOWED_ORCA)


@pytest.mark.parametrize("template", fake_orca.TEMPLATES, ids=" ".join)
def test_every_template_is_served_when_configured(tmp_path, template):
    argv = expand(template)
    if template[:2] == ("orchestration", "send"):
        argv = [t.replace("<text>", "hello") for t in argv]
        argv[3] = "run:run_0123456789ab"
    proc, receipt = call(tmp_path, configured(argv), argv)
    assert (proc.returncode, proc.stdout) == (0, "served\n")
    assert receipt[0]["accepted"] is True
    assert receipt[0]["argv"] == argv


@pytest.mark.parametrize(
    "argv",
    [
        ["orchestration", "delete-everything"],
        ["worktree", "ps", "--json", "--extra"],
        ["orchestration", "run-current", "extra"],
    ],
    ids=["invalid-verb", "extra-operand", "extra-operand-on-run-current"],
)
def test_unknown_or_extended_calls_exit_97_and_leave_a_rejected_line(tmp_path, argv):
    proc, receipt = call(tmp_path, {"replies": {" ".join(argv): REPLY}}, argv)
    assert proc.returncode == 97
    assert "unexpected fake call" in proc.stderr
    assert receipt[0]["accepted"] is False
    assert receipt[0]["why"].startswith("rejected")


def test_valid_verb_without_a_configured_reply_exits_97(tmp_path):
    argv = ["worktree", "ps", "--json"]
    proc, receipt = call(tmp_path, {}, argv)
    assert proc.returncode == 97
    assert receipt[0]["accepted"] is False


def test_run_current_serves_the_ordinal_list_and_repeats_the_last(tmp_path):
    state = {"run_current": [{"stdout": "A"}, {"stdout": "B"}]}
    argv = ["orchestration", "run-current"]
    outputs = [call(tmp_path, state, argv)[0].stdout for _ in range(3)]
    assert outputs == ["A", "B", "B"]
