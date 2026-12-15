"""The wake send (issue 1347, Task 9): three outcomes told apart, through a fake Orca executable.

The fake is a small shell script found through ``ORCA_CLI_COMMAND``; it logs its argv and answers by
the mode in ``FAKE_ORCA_MODE``. The timeout case patches ``ORCA_TIMEOUT_SECONDS`` so no test waits 30 s.
"""

from __future__ import annotations

import json
import stat
import time
from datetime import datetime, timezone

import pytest

from superclaude.cli.coord_watch import pending, send
from superclaude.cli.coord_watch.policy import WATCH_SEND
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import check
from superclaude.cli.engine.contract import ModuleContext

RUN = "run_0123456789ab"
PAYLOAD = {
    "source": "coord-watch",
    "version": 1,
    "event_id": "abcd",
    "kinds": ["new_row"],
}

SCRIPT = """#!/bin/sh
printf '%s\\n' "$@" > "$FAKE_ORCA_LOG"
case "$FAKE_ORCA_MODE" in
  accept) echo '{"ok":true,"result":{"id":"msg_1"}}' ;;
  accept_bad_exit) echo '{"ok":true}'; exit 2 ;;
  refuse) echo '{"ok":false,"error":{"message":"no such run"}}'; exit 1 ;;
  refuse_exit_0) echo '{"ok":false}' ;;
  garbage) echo 'this is not json' ;;
  no_ok) echo '{"result":{}}' ;;
  crash) echo 'boom' >&2; exit 3 ;;
  hang) exec sleep 30 ;;
esac
"""


@pytest.fixture
def fake(tmp_path, monkeypatch):
    exe = tmp_path / "fake-orca"
    exe.write_text(SCRIPT)
    exe.chmod(exe.stat().st_mode | stat.S_IXUSR)
    log = tmp_path / "argv.log"
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
    monkeypatch.setenv("FAKE_ORCA_LOG", str(log))

    def mode(name):
        monkeypatch.setenv("FAKE_ORCA_MODE", name)
        return log

    return mode


def ctx(tmp_path, left=100.0) -> ModuleContext:
    return ModuleContext(
        now=datetime(2026, 12, 14, 10, 0, tzinfo=timezone.utc),
        deadline=time.monotonic() + left,
        root=tmp_path,
        state_dir=tmp_path,
        params={},
    )


def sent(tmp_path, subject="Sweep change abcd", body="[SWEEP-CHANGE] abcd"):
    return send.send_wake(ctx(tmp_path), RUN, subject, body, PAYLOAD)


def test_an_accepted_send_runs_the_one_template_with_the_event(fake, tmp_path):
    log = fake("accept")

    assert sent(tmp_path) == pending.ACCEPTED

    argv = log.read_text().splitlines()
    assert argv[:6] == [
        "orchestration",
        "send",
        "--to",
        f"run:{RUN}",
        "--type",
        "status",
    ]
    assert argv[6] == "--subject" and argv[7] == "Sweep change abcd"
    assert argv[8] == "--body" and argv[9] == "[SWEEP-CHANGE] abcd"
    assert argv[-5] == "--payload" and argv[-1] == "--json"
    assert json.loads(argv[-4]) == PAYLOAD
    # Orca refuses a send from cron without --from (X-006, 2026-12-14): the fixed name goes with it
    assert argv[-3:-1] == ["--from", "coord-watch"] and argv.count("--from") == 1
    check(WATCH_SEND, argv)  # the same shape the policy allows


def test_the_sender_name_of_the_send_is_the_one_of_the_policy_and_no_terminals_handle():
    from superclaude.cli.coord_watch.policy import WATCH_FROM

    assert WATCH_FROM == "coord-watch"
    assert "--from" in WATCH_SEND.templates[0]
    assert (
        WATCH_SEND.templates[0][WATCH_SEND.templates[0].index("--from") + 1]
        == WATCH_FROM
    )
    assert not WATCH_FROM.startswith(
        "term_"
    )  # a real terminal handle looks like term_<uuid>


@pytest.mark.parametrize("mode", ["refuse", "refuse_exit_0"])
def test_a_clear_no_from_orca_is_refused(fake, tmp_path, mode):
    fake(mode)

    assert sent(tmp_path) == pending.REFUSED


@pytest.mark.parametrize("mode", ["garbage", "no_ok", "crash", "accept_bad_exit"])
def test_no_answer_to_trust_is_uncertain(fake, tmp_path, mode):
    fake(mode)

    assert sent(tmp_path) == pending.UNCERTAIN


def test_a_send_that_outlives_the_fixed_timeout_is_uncertain(
    fake, tmp_path, monkeypatch
):
    fake("hang")
    monkeypatch.setattr(orca, "ORCA_TIMEOUT_SECONDS", 0.5)
    started = time.monotonic()

    assert sent(tmp_path) == pending.UNCERTAIN

    assert time.monotonic() - started < 10  # not the 30 s of the fake's sleep


def test_a_missing_orca_command_is_uncertain(tmp_path, monkeypatch):
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-such-orca"))

    assert sent(tmp_path) == pending.UNCERTAIN


def test_the_send_is_skipped_when_less_than_the_fixed_timeout_is_left(fake, tmp_path):
    log = fake("accept")

    result = send.send_wake(ctx(tmp_path, left=5.0), RUN, "s", "b", PAYLOAD)

    assert result == pending.SKIPPED
    assert not log.exists()  # no process was started


def test_a_skipped_send_keeps_the_slot_and_is_not_marked_as_possibly_stored(tmp_path):
    from superclaude.cli.coord_watch import state
    from tests.coord_watch.test_pending import RUN as RUN_ID  # noqa: F401
    from tests.coord_watch.test_pending import at, obs, row, seed, stored

    folder, root = tmp_path / "state", tmp_path / "root"
    folder.mkdir()
    seed(folder, root, row("orca:d1"))

    result = pending.tick(
        folder,
        root,
        obs(300, row("orca:d1"), row("orca:d2")),
        send=lambda *_: pending.SKIPPED,
        now=at(300),
    )

    slot = stored(folder).pending
    assert result.outcome == pending.SEND_UNCERTAIN
    assert slot["duplicate_possible"] is False and slot["attempts"] == 0
    assert state.load(folder).status == "ok"


def test_the_sender_binds_the_run_and_the_context(fake, tmp_path):
    log = fake("accept")

    result = send.sender(ctx(tmp_path), RUN)("s", "b", PAYLOAD)

    assert result == pending.ACCEPTED
    assert f"run:{RUN}" in log.read_text().splitlines()
