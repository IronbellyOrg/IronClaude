"""The non-consuming inbox read of the engine allowlist (issue 1347, stage 2, Task 12).

``orchestration check`` without ``--peek`` marks the batch it returns as handled, so a script that only
watches the inbox would take mail the coordinator never sees. The one template is a peek, and every
other ``check`` argv is rejected before any process starts.
"""

from __future__ import annotations

import pytest

from superclaude.cli.engine.allowlist import (
    FORBIDDEN_TOKENS,
    ORCA_INBOX_PEEK,
    RUN_ID,
    ArgvRejected,
    check,
    check_inbox_peek,
)
from superclaude.cli.sweep import module as sweep_module
from superclaude.cli.sweep import probes

RUN = "run_0123456789ab"
GOOD = ("orchestration", "check", "--peek", "--run", RUN, "--json")

REJECTED = {
    "consuming: no --peek": ("orchestration", "check", "--run", RUN, "--json"),
    "consuming: --ack": (*GOOD, "--ack", "dlv_1"),
    "--ack with no --peek": ("orchestration", "check", "--ack", "dlv_1", "--run", RUN),
    "--peek with --ack": ("orchestration", "check", "--peek", "--ack", RUN, "--json"),
    "--ack as the Run": (
        "orchestration",
        "check",
        "--peek",
        "--run",
        "--ack",
        "--json",
    ),
    "--wait": (*GOOD, "--wait"),
    "--all": (*GOOD[:3], "--all", *GOOD[3:]),
    "--unread": (*GOOD[:3], "--unread", *GOOD[3:]),
    "no Run": ("orchestration", "check", "--peek", "--json"),
    "a terminal handle": (
        "orchestration",
        "check",
        "--peek",
        "--terminal",
        "term_1",
        "--json",
    ),
    "no --json": GOOD[:-1],
    "reordered": ("orchestration", "check", "--run", RUN, "--peek", "--json"),
    "a bad Run id": (*GOOD[:4], "run_XYZ", "--json"),
    "a Run id with a newline": (*GOOD[:4], f"{RUN}\n", "--json"),
    "another verb": ("orchestration", "send", "--peek", "--run", RUN, "--json"),
    "inbox verb": ("orchestration", "inbox", "--terminal", f"run:{RUN}", "--json"),
    "remote": (*GOOD, "--include-remote"),
    "empty": (),
    "not text": (*GOOD[:4], 7, "--json"),
}


def test_the_one_template_passes():
    check_inbox_peek(GOOD)
    check_inbox_peek(list(GOOD))  # any iterable
    check(ORCA_INBOX_PEEK, GOOD)


@pytest.mark.parametrize("argv", REJECTED.values(), ids=list(REJECTED))
def test_every_other_check_argv_is_rejected(argv):
    with pytest.raises(ArgvRejected):
        check_inbox_peek(argv)


def test_the_template_is_a_peek_and_never_a_consuming_read():
    [template] = ORCA_INBOX_PEEK.templates
    assert template == ("orchestration", "check", "--peek", "--run", "<run>", "--json")
    assert "--ack" not in template and "--wait" not in template
    # a token that is refused in any position, over the policy default
    assert "--ack" in ORCA_INBOX_PEEK.forbidden
    assert FORBIDDEN_TOKENS <= ORCA_INBOX_PEEK.forbidden


def test_the_run_id_pattern_is_the_sweeps():
    assert RUN_ID == probes.RUN_ID_RE
    assert ORCA_INBOX_PEEK.placeholders == {"<run>": RUN_ID}


def test_the_sweep_spec_names_the_peek_after_its_own_reads():
    orca = sweep_module.SPEC.allowlist.orca
    assert orca[: len(probes.ALLOWED_ORCA)] == probes.ALLOWED_ORCA
    assert orca[len(probes.ALLOWED_ORCA) :] == ORCA_INBOX_PEEK.templates
    # the sweep's own twelve reads are not widened, and none of them is a ``check``
    assert len(probes.ALLOWED_ORCA) == 12
    with pytest.raises(ValueError):
        probes.check_orca_argv(GOOD)
