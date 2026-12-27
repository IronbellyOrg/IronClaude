"""Monitor-arming tests (spec FR-1.5/FR-2.4).

T-109 `--monitor 1` → Monitor armed exactly once; T-110 explicit `--monitor 0` →
Monitor NEVER armed (the open-only opt-out guard, AC-1); T-230 session close mid-poll →
the state is rebuilt from the write-ahead JSONL run-log by ``recovery.resume``,
and ``--resume`` is accepted.
"""

from __future__ import annotations

from superclaude.pr_submit.fsm import RunConfig, parse_args, run_skill
from superclaude.pr_submit.models import MonitorState
from superclaude.pr_submit.recovery import resume
from superclaude.pr_submit.run_log import RunLog


class _ArmRecorder:
    """Stand-in for the ``mock_monitor`` fixture: records each arm call."""

    def __init__(self) -> None:
        self.calls = 0

    def __call__(self, *_args, **_kwargs) -> None:
        self.calls += 1


def test_t109_monitor_armed_exactly_once_at_l1():
    """T-109: `--monitor 1` arms the Monitor exactly once."""
    recorder = _ArmRecorder()
    run_skill(
        RunConfig(monitor_ordinal=1, arm_monitor=recorder, review_state="polling")
    )
    assert recorder.calls == 1


def test_t110_monitor_never_armed_at_l0():
    """T-110: explicit `--monitor 0` NEVER arms the Monitor (open-only opt-out, AC-1)."""
    recorder = _ArmRecorder()
    result = run_skill(
        RunConfig(monitor_ordinal=0, arm_monitor=recorder, review_state="polling")
    )
    assert recorder.calls == 0
    # L0 FSM never leaves S0_IDLE.
    assert result.state == MonitorState.S0_IDLE


def test_t230_session_close_midpoll_is_resumable(tmp_path):
    """T-230: a mid-poll interruption is rebuilt from the run log (FR-2.4).

    The Monitor is in-session ("session close = monitor lost"); durability comes
    from the write-ahead JSONL run-log and `--resume`.
    """
    mid_poll = run_skill(RunConfig(monitor_ordinal=1, review_state="polling"))
    assert mid_poll.state == MonitorState.S2_CLASSIFY  # armed, awaiting the review

    log = RunLog(42, tmp_path)
    written = log.append(
        {
            "event_type": "silence_rerequested",
            "state_after": mid_poll.state.value,
        }
    )
    path = log.jsonl_path
    del log  # the session is gone; only the file remains
    state = resume(path)
    assert state["state"] == MonitorState.S2_CLASSIFY.value
    assert state["last_event_id"] == written["event_id"]
    assert state["pr_number"] == 42
    # `--resume` is a first-class flag the recovery path consumes.
    assert parse_args(["--resume", "/abs/monitor-run-42.jsonl"]).resume.endswith(
        ".jsonl"
    )
