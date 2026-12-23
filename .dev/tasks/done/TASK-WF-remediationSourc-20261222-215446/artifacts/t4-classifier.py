"""Run the record classifiers of the answer path, the tick path and the sweep over a real slice of
the live coordinator transcript (issue 1628, Task 4). The live file is only read: a byte prefix of it
is copied to a temporary folder first and every read below is of the copy. Run from the repository
root: uv run python /tmp/impl-1628/classifier.py
"""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

from superclaude.cli.asks import decision_commands as dc
from superclaude.cli.asks import decision_match as dm
from superclaude.cli.sweep import asks as detector
from superclaude.cli.sweep.asks import _text_of
from tests.asks import test_decision_matching as tm

SESSION = "9d81e243-524f-42ae-b05c-865bfd363a0c"
LIVE = (
    Path.home()
    / ".claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator"
    / f"{SESSION}.jsonl"
)
OWNER_1 = "c95bbd15-661c-4c5b-87bc-c167135db75c"
OWNER_2 = "1058960e-2b57-458d-a4ae-31e1c47d5679"
failures: list[str] = []


def say(text: str = "") -> None:
    print(text, flush=True)


def check(ok: bool, what: str) -> None:
    say(f"  [{'ok' if ok else 'FAIL'}] {what}")
    if not ok:
        failures.append(what)


def kind_of(record: dict) -> str:
    if record.get("type") != "user":
        return "other"
    text = _text_of(record).strip()
    if dc._is_summary(record):
        return "summary record"
    if text.startswith("<task-notification>"):
        return "task-notification record"
    if dm.NOTICE_HEADER.match(text):
        return "orchestration notice"
    if any(b.get("type") == "tool_result" for b in detector._blocks(record)):
        return "tool_result record"
    if detector._is_human_reply(record) and not dm.refuse_machine_record(text):
        return "person-typed record"
    return "other machine record"


def answer_boundary(record: dict) -> bool:
    return dc._is_summary(record) or (
        detector._is_human_reply(record) and not dm.refuse_machine_record(_text_of(record))
    )


def owner_outcome(record: dict) -> str:
    if record.get("isSidechain") is True:
        return "refused: not_owner_record (sidechain_record)"
    if dc._is_summary(record):
        return "refused: not_owner_record (summary_record)"
    if not detector._is_human_reply(record) or dm.refuse_machine_record(_text_of(record)):
        return "refused: machine_record"
    return "accepted as the owner's record (the gate then decides)"


def settle_outcome(record: dict) -> str:
    events = tm.settle([tm.MADE_1, {**record, "uuid": "real-" + str(record.get("uuid"))}], [tm.ASK_1])
    if any(e["event"] in ("answered", "withdrawn", "corrected") for e in events):
        return "CLOSED (wrong)"
    reasons = sorted({str(e.get("reason")) for e in events})
    return "flag " + ", ".join(reasons) + "; closes nothing" if reasons else "no event; closes nothing"


def sweep_outcome(record: dict) -> str:
    return "accepted as a typed reply" if detector._is_human_reply(record) else "not a typed reply"


def main() -> int:
    say("# t4-classifier.log: the record classifiers over a real slice of the live coordinator transcript")
    say(f"date: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    say("")
    say("## 1. The live transcript (read only) and its copy")
    say(f"location: {LIVE}")
    check(LIVE.is_file(), "the live transcript exists")
    size = LIVE.stat().st_size
    with open(LIVE, "rb") as handle:
        data = handle.read(size)
    data = data[: data.rfind(b"\n") + 1]
    tmp = Path(tempfile.mkdtemp(prefix="classifier-1628-"))
    copy = tmp / f"{SESSION}.jsonl"
    copy.write_bytes(data)
    say(f"size at copy time: {size} bytes; prefix copied: {len(data)} bytes; sha256 of the prefix: {hashlib.sha256(data).hexdigest()}")
    say(f"copy: {copy}")
    lines = data.split(b"\n")
    positions: dict[str, int] = {}
    summaries: list[int] = []
    for i, raw in enumerate(lines):
        for uuid in (OWNER_1, OWNER_2):
            if uuid.encode() in raw and uuid not in positions:
                try:
                    if json.loads(raw).get("uuid") == uuid:
                        positions[uuid] = i
                except ValueError:
                    pass
        if b'"isCompactSummary":true' in raw:
            summaries.append(i)
    check(len(positions) == 2, f"both owner records are in the copy: {positions}")
    first, last = positions[OWNER_1], positions[OWNER_2]
    before = [s for s in summaries if s < first]
    start = before[-1] if before else max(first - 2000, 0)
    say(f"slice: raw lines {start + 1} to {last + 1} of the copy ({'from the nearest summary record before exchange 1' if before else 'from 2000 lines before exchange 1'}); both windows lie inside it")
    records = []
    for i in range(start, last + 1):
        try:
            rec = json.loads(lines[i])
        except ValueError:
            continue
        if isinstance(rec, dict) and rec.get("type") in ("user", "assistant"):
            rec["_line"] = i + 1
            records.append(rec)
    say(f"user and assistant records in the slice: {len(records)}")
    say("")
    say("## 2. Record kinds in the slice")
    kinds = Counter(kind_of(r) for r in records if r.get("type") == "user")
    for kind, n in sorted(kinds.items()):
        say(f"  {kind}: {n}")
    check(kinds["task-notification record"] > 0, "the slice holds <task-notification> records")
    check(kinds["orchestration notice"] > 0, "the slice holds orchestration notices")
    check(kinds["summary record"] > 0, "the slice holds a summary record")
    say("")
    say("## 3. One row per consumer per record kind (counts over the records of the slice)")
    consumers = [
        ("answer path: a window boundary?", lambda r: "yes, it cuts the window" if answer_boundary(r) else "no, it does not cut the window"),
        ("answer path: as the owner's record", owner_outcome),
        ("tick path _settle (decision_ingest.settle_records)", settle_outcome),
        ("sweep detector (sweep/asks.py _is_human_reply)", sweep_outcome),
    ]
    table: dict[tuple[str, str], Counter] = {}
    for kind in ("task-notification record", "orchestration notice", "summary record", "person-typed record"):
        say(f"{kind} ({kinds[kind]} in the slice):")
        for label, fn in consumers:
            counts = Counter(fn(r) for r in records if r.get("type") == "user" and kind_of(r) == kind)
            table[(kind, label)] = counts
            say(f"  - {label}: " + "; ".join(f"{v} x {k}" for k, v in sorted(counts.items())))
    say("")
    say("## 4. Checks")
    def only(kind: str, label: str, expected: str) -> bool:
        counts = table[(kind, label)]
        return set(counts) == {expected} and counts[expected] > 0
    for kind in ("task-notification record", "orchestration notice"):
        check(only(kind, "answer path: a window boundary?", "no, it does not cut the window"), f"{kind}: never a window boundary")
        check(only(kind, "answer path: as the owner's record", "refused: machine_record"), f"{kind}: never accepted as the owner's record (machine_record)")
        check(all("closes nothing" in k and "CLOSED" not in k for k in table[(kind, "tick path _settle (decision_ingest.settle_records)")]), f"{kind}: the tick path closes nothing")
    check(only("task-notification record", "tick path _settle (decision_ingest.settle_records)", "flag machine_record; closes nothing"), "<task-notification>: the tick path flags machine_record (it was unverified_source before issue 1628)")
    check(only("task-notification record", "sweep detector (sweep/asks.py _is_human_reply)", "accepted as a typed reply"), "<task-notification>: the sweep detector still accepts it as a typed reply (the base value, specification 'Out of scope')")
    check(only("summary record", "answer path: a window boundary?", "yes, it cuts the window"), "the summary record is a window boundary")
    check(only("summary record", "answer path: as the owner's record", "refused: not_owner_record (summary_record)"), "the summary record is refused as the owner's record")
    check(set(table[("person-typed record", "answer path: a window boundary?")]) == {"yes, it cuts the window"}, "a person-typed record is a window boundary (control)")
    # the real windows of the two exchanges, from the reader itself
    say("")
    say("## 5. The two real windows through the reader")
    for label, uuid in (("exchange 1", OWNER_1), ("exchange 2", OWNER_2)):
        # rows are not needed to see the boundary: an empty ledger lists every relay as unresolved
        window = dc._relays_before(copy, uuid, SESSION, {})
        say(f"{label}: outcome={window.outcome} window_start_uuid={window.window_start_uuid} relayed ids seen (unresolved in an empty ledger)={len(window.unresolved)}")
        check(window.window_start_uuid is not None, f"{label}: the window starts after a boundary record")
    say("")
    say(f"RESULT: {'FAIL ' + str(len(failures)) if failures else 'PASS'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
