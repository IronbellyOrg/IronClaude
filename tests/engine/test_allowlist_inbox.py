"""The non-consuming inbox read of the engine allowlist (issue 1347, stage 2, Task 12).

``orchestration check`` needs a calling terminal, which the cron tick does not have, and without
``--peek`` it also marks the batch it returns as handled. The one template is the listing of one
coordinator mailbox (``inbox --terminal run:<run>``, "peek": it marks nothing read), and every other
argv is rejected before any process starts.
"""

from __future__ import annotations

import pytest

from superclaude.cli.engine import allowlist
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
MAILBOX = f"run:{RUN}"
HEAD = ("orchestration", "inbox")
GOOD = (*HEAD, "--terminal", MAILBOX, "--limit", "200", "--json")

REJECTED = {
    "the old peek": ("orchestration", "check", "--peek", "--run", RUN, "--json"),
    "consuming check": ("orchestration", "check", "--run", RUN, "--json"),
    "check by terminal": ("orchestration", "check", "--terminal", MAILBOX, "--json"),
    "no --terminal": (*HEAD, "--limit", "200", "--json"),
    "--run": (*HEAD, "--run", RUN, "--limit", "200", "--json"),
    "--run added": (*GOOD[:-1], "--run", RUN, "--json"),
    "--full": (*GOOD, "--full"),
    "another limit": (*GOOD[:5], "500", "--json"),
    "no limit": (*GOOD[:4], "--json"),
    "a terminal mailbox": (*GOOD[:3], "term_1", *GOOD[4:]),
    "a bare Run id": (*GOOD[:3], RUN, *GOOD[4:]),
    "a bad Run id": (*GOOD[:3], "run:run_XYZ", *GOOD[4:]),
    "a Run id with a newline": (*GOOD[:3], f"{MAILBOX}\n", *GOOD[4:]),
    "--ack": (*GOOD, "--ack", "dlv_1"),
    "--ack as the mailbox": (*GOOD[:3], "--ack", *GOOD[4:]),
    "no --json": GOOD[:-1],
    "reordered": (*HEAD, "--limit", "200", "--terminal", MAILBOX, "--json"),
    "another verb": ("orchestration", "send", *GOOD[2:]),
    "remote": (*GOOD, "--include-remote"),
    "empty": (),
    "not text": (*GOOD[:5], 200, "--json"),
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
    assert template == (*HEAD, "--terminal", "<mailbox>", "--limit", "200", "--json")
    assert allowlist.INBOX_ROW_LIMIT == 200
    assert "check" not in template and "--ack" not in template
    # a token that is refused in any position, over the policy default
    assert "--ack" in ORCA_INBOX_PEEK.forbidden
    assert FORBIDDEN_TOKENS <= ORCA_INBOX_PEEK.forbidden


def test_the_run_id_pattern_is_the_sweeps():
    assert RUN_ID == probes.RUN_ID_RE
    assert ORCA_INBOX_PEEK.placeholders == {"<mailbox>": "run:" + RUN_ID}


def test_the_sweep_spec_names_the_peek_after_its_own_reads():
    orca = sweep_module.SPEC.allowlist.orca
    assert orca[: len(probes.ALLOWED_ORCA)] == probes.ALLOWED_ORCA
    assert orca[len(probes.ALLOWED_ORCA) :] == ORCA_INBOX_PEEK.templates
    # the sweep's own thirteen reads are not widened, and none of them is this listing
    assert len(probes.ALLOWED_ORCA) == 13
    with pytest.raises(ValueError):
        probes.check_orca_argv(GOOD)
