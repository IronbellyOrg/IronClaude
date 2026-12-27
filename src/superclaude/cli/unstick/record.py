"""What the sender did, written down once and told to the coordinator once (issue 1264).

Every final outcome, the first failed check per clause and a would-act of a switched-off job get one
line in ``outcomes.jsonl`` of the job's state folder; the sweep report lists them. A message is owed
only for an entry written while the switch was on: one for a final outcome and one for the first
failed check of an incident. It is taken off the list before it is sent and never sent again. No
entry, subject, body or payload holds log or screen text: every value is an id, a time, a count or
one of this package's fixed words.
"""

from __future__ import annotations

import json
import subprocess
from datetime import datetime

from superclaude.cli.coord_watch.target import find_coordinator_run
from superclaude.cli.engine.contract import ModuleContext, remaining_s

from . import policy
from .act import NOT_SENT, WOULD_ACT
from .state import SenderState

FILE_NAME = "outcomes.jsonl"  # ``sweep/report.py`` reads it under the same name
PREFIX = "[UNSTICK]"


def note(
    state: SenderState,
    key: str,
    outcome: str,
    now: datetime,
    *,
    clause: str | None = None,
    owe: bool,
) -> bool:
    """Write the entry of ``outcome`` unless the incident already has it. True when written."""
    final = outcome not in (NOT_SENT, WOULD_ACT)
    mark = outcome if final else f"{outcome}:{clause}"
    incident = state.incident(key)
    if mark in incident["noted"]:
        return False
    steps = incident["steps"]
    # a step with no answer (a crash) or an unknown one may or may not have reached the terminal
    results = [(s["step"], s.get("sent", "uncertain")) for s in steps]
    escapes = [sent for name, sent in results if name.startswith("escape")]
    typed = [sent for name, sent in results if name == "resume"]
    entry = {
        "at": now.isoformat(),
        "incident": key,
        "row_id": incident.get("row_id"),
        "kind": incident.get("kind"),
        "outcome": outcome,
        "clause": clause,
        "escapes": escapes.count("sent"),
        "escapes_unknown": escapes.count("uncertain"),
        # True, False, or None when it is not known
        "typed": None if "uncertain" in typed else "sent" in typed,
        "steps": steps,
    }
    with open(state.path.parent / FILE_NAME, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, sort_keys=True) + "\n")
    incident["noted"].append(mark)
    told = any(m.startswith(f"{NOT_SENT}:") for m in incident["noted"][:-1])
    if owe and outcome != WOULD_ACT and not (outcome == NOT_SENT and told):
        incident["owed"].append(entry)
    state.save()
    return True


def message(entry: dict) -> tuple[str, str, str]:
    """Subject, body and payload of one entry."""
    fields = (
        "row_id",
        "kind",
        "outcome",
        "clause",
        "escapes",
        "escapes_unknown",
        "typed",
    )
    facts = {name: entry.get(name) for name in fields}
    typed = {True: "was typed", False: "was not typed", None: "may have been typed"}[
        facts["typed"]
    ]
    unknown = facts["escapes_unknown"]
    more = f" (and {unknown} that may have been sent)" if unknown else ""
    reason = f", failed check {facts['clause']}" if facts["clause"] else ""
    subject = f"{PREFIX} {facts['outcome']} {facts['row_id']}"
    body = (
        f"{PREFIX} Session {facts['row_id']} (kind {facts['kind']}): outcome "
        f"{facts['outcome']}{reason}. Escapes sent: {facts['escapes']}{more}. The resume line {typed}."
    )
    return subject, body, json.dumps(facts, sort_keys=True, separators=(",", ":"))


def send_owed(ctx: ModuleContext, state: SenderState) -> None:
    """Send what is still owed, with the time left. With no Run found it stays in the record."""
    owed = state.owed()
    if not owed:
        return
    found = find_coordinator_run(
        ctx, policy.run_list_runner, policy.UNSTICK_CALL_TIMEOUT_S
    )
    if found.kind == "unreadable":
        return  # still owed: a later tick asks again
    for key, entry in owed:
        if found.kind == "found" and remaining_s(ctx) < policy.UNSTICK_CALL_TIMEOUT_S:
            return
        state.incident(key)["owed"].remove(entry)
        state.save()  # before the send: an unknown result is never sent again
        if found.kind != "found":
            continue
        subject, body, payload = message(entry)
        argv = [
            *("orchestration", "send", "--to", f"run:{found.run_id}"),
            *("--type", "status", "--subject", subject, "--body", body),
            *("--payload", payload, "--from", policy.UNSTICK_FROM, "--json"),
        ]
        try:
            policy.report_runner(argv)
        except subprocess.SubprocessError:
            pass
        except FileNotFoundError:
            pass  # no terminal program: nothing left to retry
