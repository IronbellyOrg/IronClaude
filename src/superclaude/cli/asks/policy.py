"""The ask policies and the checked runners built from them (issue 1210, design section 7).

Each ask caller has its own policy, and each Orca call it makes goes through a runner that checks
the argv first. A rejection is ``ArgvRejected``, an ``OSError``: the callers catch ``OSError``, so
a refused call on the ask path fails open. The runner is told how to find the unchecked runner and
reads it at call time, so a test that patches ``relay.orca_runner`` or ``commands.orca_runner`` still
lands. ``ledger.orca_runner`` itself stays unchecked (``sweep ledger`` and the paid harness use it).

This file imports no ask module that calls Orca, so ``relay`` and ``commands`` can import it.
"""

from __future__ import annotations

from collections.abc import Callable

from superclaude.cli.engine.allowlist import Policy, check
from superclaude.cli.sweep.ledger import RUN_ID_RE

from . import net

# Read: the project Run lookup and the origin remote name, both of ``relay``. ``orchestration
# run-current`` is not here: ``_resolve_run`` reaches it through ``probes.bind_run``, which the
# sweep's ``ALLOWED_ORCA`` checks. The git read is checked by the static test only, not at run time.
ASK_READ_ORCA = Policy((("orchestration", "run-list", "--json"),))
ASK_READ_GIT = Policy((("remote", "get-url", "origin"),))  # the arguments after ``git``

# Control plane: the two ``automations`` calls of ``net``. The create shape is built from
# ``net.create_args`` so the two cannot drift; the workspace is one token that is not a flag.
ASK_CONTROL = Policy(
    (("automations", "list", "--json"), tuple(net.create_args("<workspace>"))),
    {"<workspace>": r"[^-].*"},
)

# Send: ``relay.orca_send``. Subject and body are free text (newlines allowed); the target is one Run.
ASK_SEND = Policy(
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
            "--json",
        ),
    ),
    {"<to>": f"run:{RUN_ID_RE}", "<subject>": r".*", "<body>": r".*"},
)

Runner = Callable[[list[str]], tuple[int, str]]


def checked_runner(policy: Policy, lookup: Callable[[], Runner]) -> Runner:
    """A runner that checks the argv against ``policy`` and only then calls ``lookup()``.

    ``lookup`` returns the unchecked runner and is called for each argv, so the name it reads is
    looked up at call time. A rejected argv raises ``ArgvRejected`` before any process starts.
    """

    def run(argv: list[str]) -> tuple[int, str]:
        check(policy, argv)
        return lookup()(argv)

    return run
