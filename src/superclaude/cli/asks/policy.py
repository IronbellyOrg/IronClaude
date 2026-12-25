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

from superclaude.cli.engine.allowlist import RUN_LIST, Policy, check
from superclaude.cli.sweep.ledger import RUN_ID_RE

# Read: the project Run lookup and the origin remote name, both of ``relay``. ``orchestration
# run-current`` is not here: ``_resolve_run`` reaches it through ``probes.bind_run``, which the
# sweep's ``ALLOWED_ORCA`` checks. The git read is checked by the static test only, not at run time.
ASK_READ_ORCA = RUN_LIST  # every page of the Run list (issue 1735)
ASK_READ_GIT = Policy((("remote", "get-url", "origin"),))  # the arguments after ``git``
# The same read as the engine module makes it: a tick runs in ``/``, so the checkout is named with
# ``-C`` and is an absolute path. It is the template of ``coord_watch.policy.WATCH_READ_GIT`` (a test
# keeps the two equal); it is spelled here because ``coord_watch.policy`` imports this file.
ASK_ROOT_GIT = Policy(
    (("-C", "<root>", "remote", "get-url", "origin"),),
    {"<root>": r"/[^\x00]*"},
)

# The registered checkouts of the decision ledger (issue 989, requirements 6.1 and 6.2): the one new
# git read, ``decision_store.registered_sources``. The same ``-C <root>`` form, for the same reason.
ASK_WORKTREE_GIT = Policy(
    (("-C", "<root>", "worktree", "list", "--porcelain"),),
    {"<root>": r"/[^\x00]*"},
)

# Control plane: the ``automations`` calls of ``net.retire_net`` and ``net.net_status``: the list and the
# removal of one job by its id. Nothing creates the job any more (issue 1399). The removal carries no
# ``--json``, so it is not the argv of the paid harness's own removal (which adds ``--json`` and uses
# no policy).
ASK_CONTROL = Policy(
    (
        ("automations", "list", "--json"),
        ("automations", "remove", "<id>"),
    ),
    {"<id>": r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}"},
)

# The sender name of the relay. The ask module runs from the engine tick, a process with no terminal, and
# Orca refuses such a send without ``--from`` (``no_active_sender_terminal``, X-006 of 2026-12-14); it
# accepts any name. The name is fixed and is no terminal's handle. ``relay.orca_send`` spells the same
# literal (the call-site tests read literals, not imported names), and a test keeps the two equal.
ASK_FROM = "ask-relay"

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
            "--from",
            ASK_FROM,
            "--json",
        ),
    ),
    {"<to>": f"run:{RUN_ID_RE}", "<subject>": r".*", "<body>": r".*"},
)

TERMINAL_HANDLE_RE = r"term_[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}"

# ``asks decide type-answer``: the screen read of one worker terminal and the one line typed into it.
# The line starts with ``[coordinator]`` and holds no control character and nothing a shell would run.
ASK_TYPE = Policy(
    (
        ("terminal", "read", "--terminal", "<handle>", "--screen", "--json"),
        ("terminal", "send", "--terminal", "<handle>", "--text", "<line>", "--enter"),
    ),
    {
        "<handle>": TERMINAL_HANDLE_RE,
        "<line>": r"\[coordinator\] [^\x00-\x1f\x7f$`\\;|&<>!]*",
    },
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
