"""The sweep engine runbook (issue 1347, Task 2) gives only options that ``engine tick`` really has.

The runbook is text for a person; this test ties the cron lines it quotes to the command in
``engine/cli.py`` so a renamed or removed option fails here, not at the live cutover.
"""

from __future__ import annotations

import json
import re
import shlex
import time
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch.policy import WATCH_SEND
from superclaude.cli.coord_watch.send import send_wake
from superclaude.cli.engine import orca, registry
from superclaude.cli.engine.allowlist import ArgvRejected, check
from superclaude.cli.engine.cli import tick_command
from superclaude.cli.engine.contract import ModuleContext

RUNBOOK = (
    Path(__file__).resolve().parents[2] / "docs/developer-guide/sweep-engine-runbook.md"
)


def fenced_block(text: str, info: str) -> str:
    """The body of the one fenced block whose info string is ``info``."""
    found = re.findall(rf"^```{re.escape(info)}\n(.*?)^```$", text, re.S | re.M)
    assert len(found) == 1, f"expected one {info!r} block, found {len(found)}"
    return found[0].strip()


def tick_options(line: str) -> list[str]:
    """The ``--option`` tokens that follow ``engine tick`` in one cron line."""
    after = line.split("engine tick", 1)[1]
    return re.findall(r"(?<!\S)(--[a-z][a-z-]*)", after.split(">>", 1)[0])


def command_options(command) -> set[str]:
    return {
        opt for param in command.params for opt in param.opts if opt.startswith("--")
    }


def unknown_options(line: str, available: set[str]) -> set[str]:
    return set(tick_options(line)) - available


def test_the_runbook_lines_use_only_options_engine_tick_has():
    text = RUNBOOK.read_text(encoding="utf-8")
    available = command_options(tick_command)
    for info in ("cron-stage-one", "cron-stage-two"):
        assert unknown_options(fenced_block(text, info), available) == set(), info


def test_stage_one_limits_the_tick_to_the_sweep_module_and_stage_two_does_not():
    text = RUNBOOK.read_text(encoding="utf-8")
    one = fenced_block(text, "cron-stage-one")
    two = fenced_block(text, "cron-stage-two")
    assert "--module sweep" in one
    assert "--module" not in two
    assert "--root" in tick_options(one) and "--root" in tick_options(two)


def test_the_module_named_in_stage_one_is_a_registered_tick_module():
    one = fenced_block(RUNBOOK.read_text(encoding="utf-8"), "cron-stage-one")
    name = re.search(r"--module (\S+)", one).group(1)
    ticking = {
        spec.name for spec in registry.modules() if spec.trigger == "engine-tick"
    }
    assert name in ticking


RUN_ID = "run_0123456789ab"


def runbook_argv(info: str) -> list[str]:
    """The argv words (without the ``orca`` command) of one fenced block, with a real-looking Run id."""
    block = fenced_block(RUNBOOK.read_text(encoding="utf-8"), info)
    words = shlex.split(block.replace("<scratch-run-id>", RUN_ID))
    assert words[0] == "orca"
    return words[1:]


def test_the_x006_send_block_is_the_wake_send_template():
    argv = runbook_argv("x006-send")

    check(WATCH_SEND, argv)  # raises when the block is not the one allowed template
    # the block names the fixed sender: without --from Orca refuses a send from cron (X-006)
    assert argv[argv.index("--from") + 1] == "coord-watch" and argv.count("--from") == 1
    payload = json.loads(argv[argv.index("--payload") + 1])
    assert payload["source"] == "coord-watch" and payload["version"] == 1
    assert argv[argv.index("--body") + 1].splitlines()[0].startswith("[SWEEP-CHANGE]")


def test_the_x006_wrong_handle_variant_is_outside_the_template(tmp_path):
    with pytest.raises(ArgvRejected):
        check(WATCH_SEND, runbook_argv("x006-wrong-from"))


def test_the_runbook_block_and_the_real_send_use_the_same_options(
    monkeypatch, tmp_path
):
    seen = []
    monkeypatch.setattr(
        orca, "orca_runner", lambda a: seen.append(a) or (0, '{"ok":true}')
    )
    ctx = ModuleContext(
        now=datetime.now(timezone.utc),
        deadline=time.monotonic() + 100,
        root=tmp_path,
        state_dir=tmp_path,
        params={},
    )

    send_wake(ctx, RUN_ID, "s", "[SWEEP-CHANGE] x", {"source": "coord-watch"})

    def options(argv):
        return [w for w in argv if w.startswith("--")]

    assert options(seen[0]) == options(runbook_argv("x006-send"))
    assert seen[0][:2] == runbook_argv("x006-send")[:2]
    block = runbook_argv(
        "x006-send"
    )  # the sender name is the same word in the block and the send
    assert seen[0][seen[0].index("--from") + 1] == block[block.index("--from") + 1]


def test_the_check_fails_when_the_module_option_is_removed_from_the_command():
    text = RUNBOOK.read_text(encoding="utf-8")
    without_module = command_options(tick_command) - {"--module"}
    assert unknown_options(fenced_block(text, "cron-stage-one"), without_module) == {
        "--module"
    }
