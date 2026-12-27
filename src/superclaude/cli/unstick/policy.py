"""The argv the sender may run (issue 1264): two terminal reads, four sends and the report.

Every terminal form was observed on a throwaway session (``tests/skills/fixtures/unstick_probe``).
A send without ``--enter`` passes control bytes through. The typed text is one literal line, never
a pattern, and Enter goes in its own call: the line and Enter in one call took 8 to 10 s.
"""

from __future__ import annotations

import functools

from superclaude.cli.asks.policy import TERMINAL_HANDLE_RE, Runner, checked_runner
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import RUN_LIST, Policy
from superclaude.cli.sweep.ledger import RUN_ID_RE

UNSTICK_CALL_TIMEOUT_S = 4
UNSTICK_FROM = "unstick"
ESCAPE = "\x1b"
CLEAR_BOX = (
    "\x15" * 50
)  # Ctrl+U, one per line or paste block; emptied every box observed
RESUME_LINE = (
    "[coordinator automatic recovery] Your model request got no answer and was interrupted by a "
    "fixed rule, not by a person. Continue the task you were doing from the first unfinished step; "
    "check any uncertain tool effect before repeating it."
)

_HANDLE = {"<handle>": TERMINAL_HANDLE_RE}
_SEND = ("terminal", "send", "--terminal", "<handle>", "--text")

UNSTICK_READ_SCREEN = Policy(
    (("terminal", "read", "--terminal", "<handle>", "--screen", "--json"),), _HANDLE
)
# names the running program (``agentIdentity``), which check A requires to be the client
UNSTICK_SHOW = Policy(
    (("terminal", "show", "--terminal", "<handle>", "--json"),), _HANDLE
)
UNSTICK_ESCAPE = Policy(((*_SEND, ESCAPE, "--json"),), _HANDLE)
UNSTICK_CLEAR = Policy(((*_SEND, CLEAR_BOX, "--json"),), _HANDLE)
UNSTICK_TYPE = Policy(((*_SEND, RESUME_LINE, "--json"),), _HANDLE)
UNSTICK_ENTER = Policy(
    (("terminal", "send", "--terminal", "<handle>", "--enter", "--json"),), _HANDLE
)
UNSTICK_REPORT = Policy(
    (
        (
            *("orchestration", "send", "--to", "<to>", "--type", "status"),
            *("--subject", "<subject>", "--body", "<body>", "--payload", "<payload>"),
            *("--from", UNSTICK_FROM, "--json"),
        ),
    ),
    {
        "<to>": f"run:{RUN_ID_RE}",
        "<subject>": r".*",
        "<body>": r".*",
        "<payload>": r".*",
    },
)

_PARTS = (
    UNSTICK_READ_SCREEN,
    UNSTICK_SHOW,
    UNSTICK_ESCAPE,
    UNSTICK_CLEAR,
    UNSTICK_TYPE,
    UNSTICK_ENTER,
    UNSTICK_REPORT,
    RUN_LIST,  # the lookup of the coordinator Run, read only
)
# The whole allowlist of the job; each runner below checks against its own, narrower policy.
UNSTICK_ORCA = Policy(
    tuple(t for p in _PARTS for t in p.templates),
    {k: v for p in _PARTS for k, v in p.placeholders.items()},
)


def _runner() -> Runner:
    # looked up at call time, so a test that patches ``orca.orca_runner`` lands
    return functools.partial(orca.orca_runner, timeout=UNSTICK_CALL_TIMEOUT_S)


read_screen_runner = checked_runner(UNSTICK_READ_SCREEN, _runner)
show_runner = checked_runner(UNSTICK_SHOW, _runner)
escape_runner = checked_runner(UNSTICK_ESCAPE, _runner)
clear_runner = checked_runner(UNSTICK_CLEAR, _runner)
type_runner = checked_runner(UNSTICK_TYPE, _runner)
enter_runner = checked_runner(UNSTICK_ENTER, _runner)
report_runner = checked_runner(UNSTICK_REPORT, _runner)
run_list_runner = checked_runner(RUN_LIST, _runner)
