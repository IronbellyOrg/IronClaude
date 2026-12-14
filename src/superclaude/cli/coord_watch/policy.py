"""The one argv the watcher may run (issue 1347, Task 9; DA-7).

``WATCH_SEND`` is the single template of the wake send, checked before any process starts. A Run id is
the only target; subject, body and payload are free text. ``--from`` is not in the template: it is
added only if the owner's X-006 live check (the runbook, docs/developer-guide/sweep-engine-runbook.md)
shows that Orca needs it, and that change belongs to the owner's gate G1.

``send_runner`` checks the argv, then calls ``orca.orca_runner`` as that module names it at the
moment of the call (so a test that patches ``ORCA_TIMEOUT_SECONDS`` or ``orca_binary_path`` lands).
"""

from __future__ import annotations

from superclaude.cli.asks.policy import checked_runner
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import Policy
from superclaude.cli.sweep.ledger import RUN_ID_RE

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
