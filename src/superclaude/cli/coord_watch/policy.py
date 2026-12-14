"""The one argv the watcher may run (issue 1347, Task 9; DA-7).

``WATCH_SEND`` is the single template of the wake send, checked before any process starts. A Run id is
the only target; subject, body and payload are free text; ``--from`` is the fixed name ``coord-watch``.
The owner's X-006 live check (the runbook, docs/developer-guide/sweep-engine-runbook.md) showed that
Orca refuses a send from cron without ``--from``, so the template carries it.

``send_runner`` checks the argv, then calls ``orca.orca_runner`` as that module names it at the
moment of the call (so a test that patches ``ORCA_TIMEOUT_SECONDS`` or ``orca_binary_path`` lands).
"""

from __future__ import annotations

from superclaude.cli.asks.policy import checked_runner
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import Policy
from superclaude.cli.sweep.ledger import RUN_ID_RE

# The sender name of the wake. Orca refuses a send from a process that has no terminal
# (``no_active_sender_terminal``, X-006 of 2026-12-14) unless ``--from`` is given, and it accepts any
# name there (an unknown handle was stored as the sender). The name is fixed and is no terminal's
# handle, so the wake never acts on a real terminal's mailbox. ``send.py`` spells the same literal
# (the call-site tests read literals, not imported names), and a test keeps the two equal.
WATCH_FROM = "coord-watch"

WATCH_SEND = Policy(
    (
        (
            "orchestration",
            "send",
            "--to",
            "<to>",
            "--type",
            "status",
            "--subject",
            "<subject>",
            "--body",
            "<body>",
            "--payload",
            "<payload>",
            "--from",
            WATCH_FROM,
            "--json",
        ),
    ),
    {
        "<to>": f"run:{RUN_ID_RE}",
        "<subject>": r".*",
        "<body>": r".*",
        "<payload>": r".*",
    },
)

send_runner = checked_runner(WATCH_SEND, lambda: orca.orca_runner)
