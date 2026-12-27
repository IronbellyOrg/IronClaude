"""Sweep outputs for the sender's tests, built by the sweep's own row builder."""

from __future__ import annotations

from dataclasses import replace
from datetime import timedelta

from superclaude.cli.sweep import report
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.sweep.models import TabMapEntry
from superclaude.cli.unstick import proof
from tests.sweep.test_classify import HOUR, entry, make_ctx, pane_row, sweep_input
from tests.sweep.test_request_loop_facts import T0, _record, _tail, request

#: the newest request of the standard log is at 2800 s; the scan is 60 s later
NOW = T0 + timedelta(seconds=2860)
SID = "s1"


def records(first: int = 100, last: int = 2800) -> list[dict]:
    return [_record("user", 0), *(request(s) for s in range(first, last + 1, 300))]


def log(rows: list[dict] | None = None, *, complete: bool = True, **changes):
    tail = _tail(records() if rows is None else rows, complete)
    return replace(tail, session_id=SID, **{"helpers_complete": True, **changes})


def terminals(*handles: str) -> list[TabMapEntry]:
    return [entry(SID, pane=f"p{n}", handle=h) for n, h in enumerate(handles)]


def scan(tail=None, *, tab_map=None, now=NOW, **inputs) -> dict:
    """The sweep's output for one log; a worker row when ``orca_rows`` is given."""
    tail = log() if tail is None else tail
    tab_map = terminals("term_1") if tab_map is None else tab_map
    inp = sweep_input(now, transcripts=[tail], tab_map=tab_map, **inputs)
    ctx = make_ctx(now, window=6 * HOUR)
    return report.to_json(classify_all(inp, ctx), ctx, "")


def worker_scan(tail=None, **kw) -> dict:
    """The same log joined to a worker attempt through its terminal record."""
    fields = {k: kw.pop(k) for k in ("agent_wait", "agent_wait_present") if k in kw}
    attempt = replace(pane_row("D1", T0), outcome="in_progress", task_id="t1", **fields)
    tab_map = [entry(SID, handle="term_1")]
    return scan(tail, tab_map=tab_map, orca_rows=[attempt], **kw)


def key_of(output: dict, row: int = 0) -> str:
    loop = output["rows"][row]["detail"]["request_loop"]
    return proof.incident_key(loop["session_id"], loop["first_request_at"])


def seen(output: dict, **changes) -> proof.Record:
    """The record of a previous tick that marked every row of ``output``."""
    empty = proof.Record({}, frozenset(), {}, frozenset())
    marks = {v.key: True for v in proof.decide(output, empty, NOW) if v.marked}
    return replace(empty, **{"marks": marks, **changes})
