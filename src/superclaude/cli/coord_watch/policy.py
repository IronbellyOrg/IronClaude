"""The argv the watcher may run: one send and two reads (issue 1347, Task 9; DA-7).

``WATCH_SEND`` is the single template of the wake send, checked before any process starts. A Run id is
the only target; subject, body and payload are free text; ``--from`` is the fixed name ``coord-watch``.
The owner's X-006 live check (the runbook, docs/developer-guide/sweep-engine-runbook.md) showed that
Orca refuses a send from cron without ``--from``, so the template carries it.

The two reads find the coordinator Run named ``COORD-<RepoName>``: ``WATCH_READ_ORCA``
(``orchestration run-list``, one call per page) and ``WATCH_READ_GIT`` (``git -C <root> remote get-url origin``).
``WATCH_ORCA`` is the send plus the Orca read, the module's whole Orca allowlist.

``send_runner`` and ``read_runner`` each check the argv against their own policy, then call
``orca.orca_runner`` as that module names it at the moment of the call (so a test that patches
``ORCA_TIMEOUT_SECONDS`` or ``orca_binary_path`` lands).
"""

from __future__ import annotations

from superclaude.cli.asks.policy import checked_runner
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import RUN_LIST, Policy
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

# The watcher finds the coordinator Run itself (issue 1347, follow-up): two reads, no more.
# ``WATCH_READ_ORCA`` lists the Runs; ``WATCH_READ_GIT`` (the arguments after ``git``) reads the origin
# remote of the checkout, whose absolute path is the one placeholder. Neither sends or changes anything.
WATCH_READ_ORCA = RUN_LIST  # every page of the Run list (issue 1735)
WATCH_READ_GIT = Policy(
    (("-C", "<root>", "remote", "get-url", "origin"),),
    {"<root>": r"/[^\x00]*"},
)

# The module's whole Orca allowlist: the send plus the one read, with the placeholders of both;
# ``read_runner`` and ``send_runner`` each check against their own, narrower policy.
WATCH_ORCA = Policy(
    (*WATCH_SEND.templates, *WATCH_READ_ORCA.templates),
    {**WATCH_SEND.placeholders, **WATCH_READ_ORCA.placeholders},
)

read_runner = checked_runner(WATCH_READ_ORCA, lambda: orca.orca_runner)
