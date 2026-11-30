"""Simulated coordinator for the issue 901 API-error recovery run (test helper).

This is a test-side stand-in, not a runtime detector: nothing under ``src/`` imports
it, and it is not a live production recovery. It applies the contract's S12 rule
(``src/superclaude/core/WORKER-CONTRACT.md``, row S12 and the **API-error
continuation.** subsection) to evidence handed to it, on a *simulated clock*, and
sends the contract's retry message through a caller-supplied ``send`` callable.

Numbers and the message come from the contract file at call time (``load_constants``),
so a contract change that this helper no longer matches fails loudly instead of
letting the simulated run drift. Standard library only.
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Callable

_REPO = Path(__file__).resolve().parents[2]
# Module-level so a test can point it at a tmp copy of the contract (monkeypatch.setattr).
CONTRACT_PATH = _REPO / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"

_HEADING = "**API-error continuation.**"
_NEXT_HEADING = "**The resume note.**"


class ContractMismatch(AssertionError):
    """The contract text no longer has a value this simulation depends on."""


@dataclass(frozen=True)
class Constants:
    w_floor_min: int
    sweep_min: int
    transcript_age_min: int
    report_deadline_min: int
    l2_per_incident: int
    l2_per_lineage: int
    message_template: str


def _find(pattern: str, text: str, what: str, flags: int = 0) -> re.Match:
    m = re.search(pattern, text, flags)
    if not m:
        raise ContractMismatch(
            f"contract no longer states {what} (pattern {pattern!r})"
        )
    return m


def load_constants(path: Path | str | None = None) -> Constants:
    text = Path(path if path is not None else CONTRACT_PATH).read_text(encoding="utf-8")
    if text.count(_HEADING) != 1:
        raise ContractMismatch(f"{_HEADING} must occur exactly once")
    section = text.split(_HEADING, 1)[1].split(_NEXT_HEADING, 1)[0]
    fenced = _find(
        r"```text\n(\[coordinator API-error recovery <incident>\].*?)\n```",
        section,
        "the fenced API-error retry message",
        re.S,
    )
    l2 = _find(
        r"\| L2 nudge \|[^\n]*?\| (\d+) per incident, (\d+) per lineage",
        text,
        "the L2 allowance row",
    )
    return Constants(
        w_floor_min=int(
            _find(r"Deadline W is `max\((\d+) min", text, "the W floor").group(1)
        ),
        sweep_min=int(
            _find(r"at most once every (\d+) minutes", text, "the sweep spacing").group(
                1
            )
        ),
        transcript_age_min=int(
            _find(
                r"last transcript entry is (\d+) minutes old or older",
                text,
                "the transcript age",
            ).group(1)
        ),
        report_deadline_min=int(
            _find(r"existing (\d+)-minute deadline", text, "the report deadline").group(
                1
            )
        ),
        l2_per_incident=int(l2.group(1)),
        l2_per_lineage=int(l2.group(2)),
        message_template=fenced.group(1),
    )


# --- current screen -------------------------------------------------------------

_CSI = re.compile(r"\x1b\[([0-9;?<>=!\" ]*)([A-Za-z@`~])")


def current_screen(raw: bytes | str) -> str:
    """Replay a terminal byte stream and return the final frame as plain text (F1).

    A raw capture still holds frames the CLI later erased (setup prompts, a thinking
    line, ``esc to interrupt``). This applies the few sequences that matter (carriage
    return, line feed, erase line/display, cursor up/down/column, save/restore) and
    ignores colour, mode, title and other sequences, so only what is on screen at the
    end of the stream is returned. It is not a general terminal emulator.
    """
    text = (
        raw.decode("utf-8", "replace") if isinstance(raw, (bytes, bytearray)) else raw
    )
    rows: list[list[str]] = [[]]
    r = c = 0
    saved = (0, 0)

    def ensure(row: int) -> None:
        while len(rows) <= row:
            rows.append([])

    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "\x1b":
            m = _CSI.match(text, i)
            if m:
                params, final = m.group(1), m.group(2)
                i = m.end()
                if params[:1] in ("?", ">", "<", "=", "!") or final in "mhlcqurt":
                    continue  # private modes, colour, device queries: no effect on layout
                nums = (
                    [int(p) if p.isdigit() else 0 for p in params.split(";")]
                    if params
                    else []
                )
                n = nums[0] if nums and nums[0] else 1
                if final == "A":
                    r = max(0, r - n)
                elif final == "B":
                    r += n
                    ensure(r)
                elif final == "C":
                    c += n
                elif final == "D":
                    c = max(0, c - n)
                elif final == "G":
                    c = max(0, (nums[0] if nums and nums[0] else 1) - 1)
                elif final in "Hf":
                    r = max(0, (nums[0] if nums and nums[0] else 1) - 1)
                    c = max(0, (nums[1] if len(nums) > 1 and nums[1] else 1) - 1)
                    ensure(r)
                elif final == "K":
                    mode = nums[0] if nums else 0
                    row = rows[r]
                    if mode == 0:
                        del row[c:]
                    elif mode == 1:
                        for k in range(min(c + 1, len(row))):
                            row[k] = " "
                    else:
                        row.clear()
                elif final == "J":
                    mode = nums[0] if nums else 0
                    if mode == 0:
                        del rows[r][c:]
                        for k in range(r + 1, len(rows)):
                            rows[k] = []
                    elif mode == 1:
                        for k in range(r):
                            rows[k] = []
                        for k in range(min(c + 1, len(rows[r]))):
                            rows[r][k] = " "
                    else:
                        rows = [[] for _ in rows]
                continue
            if text.startswith("\x1b]", i):  # OSC, ended by BEL or ESC \
                ends = [
                    (j, w)
                    for j, w in ((text.find("\x07", i), 1), (text.find("\x1b\\", i), 2))
                    if j != -1
                ]
                i = min(ends)[0] + min(ends)[1] if ends else len(text)
                continue
            if text.startswith("\x1b7", i):
                saved = (r, c)
                i += 2
                continue
            if text.startswith("\x1b8", i):
                r, c = saved
                ensure(r)
                i += 2
                continue
            i += 3 if text[i + 1 : i + 2] in ("(", ")") else 2
            continue
        i += 1
        if ch == "\r":
            c = 0
        elif ch == "\n":
            r += 1
            c = 0
            ensure(r)
        elif ch == "\b":
            c = max(0, c - 1)
        elif ch in "\x07\x0e\x0f":
            continue
        else:
            row = rows[r]
            if c > len(row):
                row.extend(" " * (c - len(row)))
            row[c : c + 1] = [ch]
            c += 1
    return "\n".join("".join(row).rstrip() for row in rows).rstrip("\n")


# --- classification -------------------------------------------------------------

# Real person-prompt markers (N1): never the bare word "permission", which also sits in
# the Auto-mode banner that stays on screen.
_PERSON_PROMPT = re.compile(
    r"Permission Required|\(y/n\)|Enter y/n|Press Enter to continue|Select with numbers|"
    r"Do you want to (?:proceed|use|make|allow|trust)|trust this folder",
    re.I,
)
_BUSY = re.compile(r"esc to interrupt|^\S+…(?:\s|$)", re.M)
_EMPTY_PROMPT = re.compile(r"^\s*[$>❯›»]\s*$")


def parse_ts(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def is_api_error(entry: dict) -> bool:
    return entry.get("type") == "assistant" and entry.get("isApiErrorMessage") is True


def is_substantive(entry: dict) -> bool:
    """A resumed assistant turn with real content (not the synthetic error record)."""
    if entry.get("type") != "assistant" or is_api_error(entry):
        return False
    content = (entry.get("message") or {}).get("content")
    return bool(content)


def _is_worker_progress(entry: dict) -> bool:
    """Real worker progress: a substantive assistant turn, or a tool result returned to it.

    Not progress: the synthetic error record, a typed prompt, and the coordinator's own typed message
    (the contract says sending or a receipt does not reset the no-progress clock).
    """
    if entry.get("type") == "assistant":
        return is_substantive(entry)
    if entry.get("type") == "user":
        content = (entry.get("message") or {}).get("content")
        return isinstance(content, list) and any(
            isinstance(b, dict) and b.get("type") == "tool_result" for b in content
        )
    return False


def last_progress_before(entries: list[dict], idx: int) -> datetime | None:
    """Time of the last real worker progress before ``entries[idx]`` (the terminal error record).

    W and the 15-minute report deadline run from the last semantic progress, not from the error
    record, which can land minutes after the last real progress when the CLI retried first.
    shortcut: the simulation has no progress token, so progress is read from the transcript only;
    when no real progress precedes the error it falls back to the latest non-error prompt that
    the coordinator did not type, and returns None when there is none.
    """
    before = [e for e in entries[:idx] if e.get("timestamp")]
    for e in reversed(before):
        if _is_worker_progress(e):
            return parse_ts(e["timestamp"])
    for e in reversed(before):
        text = (e.get("message") or {}).get("content")
        typed_by_coordinator = isinstance(text, str) and text.startswith("[coordinator")
        if (
            e.get("type") in ("user", "assistant")
            and not is_api_error(e)
            and not typed_by_coordinator
        ):
            return parse_ts(e["timestamp"])
    return None


def load_transcript(path: Path | str, upto_line: int | None = None) -> list[dict]:
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return [
        json.loads(ln)
        for ln in (lines[:upto_line] if upto_line else lines)
        if ln.strip()
    ]


@dataclass
class Decision:
    state: str  # S12 | S3-no-api-error | not-due | S11-unknown | busy | person-prompt | pending-ask | settled
    send_allowed: bool
    reasons: list[str] = field(default_factory=list)
    incident: str | None = None


def classify(
    screen_text: bytes | str | None,
    transcript_lines: list[dict],
    now: datetime,
    last_semantic_progress: datetime | None = None,
    ask_pending: bool = False,
    worker_done_in_final_turn: bool = False,
    constants: Constants | None = None,
) -> Decision:
    c = constants or load_constants()
    screen = current_screen(screen_text) if screen_text is not None else ""
    entries = [e for e in transcript_lines if isinstance(e, dict)]
    semantic = [
        (i, e) for i, e in enumerate(entries) if e.get("type") in ("user", "assistant")
    ]
    if not screen.strip() or not entries or not semantic:
        return Decision(
            "S11-unknown",
            False,
            [
                "screen or transcript unreadable or empty: no input, report the missing evidence"
            ],
        )
    stamps = [parse_ts(e["timestamp"]) for e in entries if e.get("timestamp")]
    if not stamps:
        return Decision("S11-unknown", False, ["no transcript timestamps"])
    last_i, last_e = semantic[-1]
    incident = last_e.get("uuid") if is_api_error(last_e) else None
    progress = (
        last_semantic_progress
        or (last_progress_before(entries, last_i) if incident else None)
        or parse_ts(last_e["timestamp"])
    )

    if _PERSON_PROMPT.search(screen):
        return Decision(
            "person-prompt",
            False,
            ["a person or permission prompt is on screen"],
            incident,
        )
    if _BUSY.search(screen):
        return Decision(
            "busy",
            False,
            ["interrupt indicator or thinking line on the current screen"],
            incident,
        )
    if last_e.get("type") == "user":
        return Decision(
            "busy",
            False,
            ["latest semantic entry is a user entry: a turn is in flight"],
            incident,
        )
    if any(
        e.get("type") == "system" and e.get("subtype") == "api_retry"
        for e in entries[last_i + 1 :]
    ):
        return Decision(
            "busy",
            False,
            ["automatic retry (system/api_retry) after the terminal record"],
            incident,
        )
    if ask_pending:
        return Decision("pending-ask", False, ["an ask is pending"], incident)
    if worker_done_in_final_turn:
        return Decision("settled", False, ["worker_done in the final turn"], incident)

    age_last = now - stamps[-1]
    age_progress = now - progress
    need_age = timedelta(minutes=c.transcript_age_min)
    need_w = timedelta(minutes=c.w_floor_min)
    if incident is None:
        due = age_last >= need_age and age_progress >= need_w
        return Decision(
            "S3-no-api-error" if due else "not-due",
            False,
            [
                "no terminal API error in the latest completed turn: the generic S3 path, not this message"
            ],
        )
    reasons = []
    if age_last < need_age:
        reasons.append(
            f"last transcript entry is {age_last} old, needs {c.transcript_age_min} min"
        )
    if age_progress < need_w:
        reasons.append(
            f"{age_progress} since last semantic progress, needs W={c.w_floor_min} min"
        )
    if reasons:
        return Decision("not-due", False, reasons, incident)
    if "API Error" not in screen:
        return Decision(
            "S11-unknown",
            False,
            ["transcript has the terminal error but the screen does not show it"],
            incident,
        )
    last_line = next((ln for ln in reversed(screen.splitlines()) if ln.strip()), "")
    if not _EMPTY_PROMPT.match(last_line):
        return Decision(
            "S11-unknown",
            False,
            [f"no empty prompt as the last screen line: {last_line!r}"],
            incident,
        )
    return Decision(
        "S12",
        True,
        ["terminal API error, idle at an empty prompt, W and transcript age reached"],
        incident,
    )


# --- coordinator ----------------------------------------------------------------


class SimClock:
    def __init__(self, start: datetime):
        self.start = start
        self.now = start

    def minutes(self) -> float:
        return (self.now - self.start).total_seconds() / 60

    def set_minutes(self, minutes: float) -> None:
        self.now = self.start + timedelta(minutes=minutes)


class Coordinator:
    """One simulated coordinator for one worker (one Task, Dispatch and lineage)."""

    def __init__(
        self,
        *,
        clock: SimClock,
        read_screen: Callable[[], bytes | str],
        read_transcript: Callable[[], list[dict]],
        send: Callable[[str], Any],
        notes_path: Path | str,
        constants: Constants | None = None,
        task_id: str = "T-sim",
        dispatch_id: str = "D-sim",
        lineage: str = "L-sim",
        ask_pending: Callable[[], bool] = lambda: False,
        worker_done: Callable[[], bool] = lambda: False,
    ):
        self.c = constants or load_constants()
        self.clock, self.read_screen, self.read_transcript, self.send = (
            clock,
            read_screen,
            read_transcript,
            send,
        )
        self.notes_path = Path(notes_path)
        self.task_id, self.dispatch_id, self.lineage = task_id, dispatch_id, lineage
        self.ask_pending, self.worker_done = ask_pending, worker_done
        self.l5_reports: list[dict] = []
        self.sent: list[str] = []
        self.log: list[str] = []
        self.detected_at_min: float | None = None
        self.progress_at_min: float | None = None
        self._incidents: dict[str, dict] = {}
        self._reported: set[tuple] = set()
        self._last_sweep: tuple[float, Decision] | None = None

    # run notes (the durable record the contract requires before any input)
    def _note(self, obj: dict) -> None:
        self.notes_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.notes_path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(obj, sort_keys=True) + "\n")
            fh.flush()
            os.fsync(fh.fileno())

    def _spent(self, incident: str | None = None) -> int:
        """Allowance spent, rebuilt from the notes file so it survives a coordinator resume."""
        if not self.notes_path.exists():
            return 0
        n = 0
        for ln in self.notes_path.read_text(encoding="utf-8").splitlines():
            rec = json.loads(ln)
            if rec.get("event") == "intent" and rec.get("lineage") == self.lineage:
                if incident is None or rec.get("incident") == incident:
                    n += 1
        return n

    def _unresolved_before(self, inc: str, entries: list[dict]) -> bool:
        """True when an earlier incident of this lineage was sent to and shows no substantive
        resumed work before ``inc``'s error record: rebuilt from the run notes and the transcript,
        so a resumed coordinator keeps the guard an uninterrupted one holds in ``_incidents``."""
        if not self.notes_path.exists():
            return False
        sent_before: list[str] = []
        progressed: set[str] = set()
        for ln in self.notes_path.read_text(encoding="utf-8").splitlines():
            rec = json.loads(ln)
            if rec.get("event") == "progress":
                progressed.add(rec.get("incident"))
            elif (
                rec.get("event") == "intent"
                and rec.get("lineage") == self.lineage
                and rec.get("incident") != inc
            ):
                sent_before.append(rec.get("incident"))
        where = {e.get("uuid"): i for i, e in enumerate(entries) if e.get("uuid")}
        for earlier in dict.fromkeys(sent_before):
            if earlier in progressed:
                continue
            if earlier in where and inc in where:  # work between the two error records?
                if any(
                    is_substantive(e) for e in entries[where[earlier] + 1 : where[inc]]
                ):
                    continue
            return True  # no proof of resumed work: stay with the report
        return False

    def _report(self, reason: str, **extra: Any) -> None:
        key = (reason, extra.get("incident"))
        if key in self._reported:
            return
        self._reported.add(key)
        rec = {"reason": reason, "at_min": round(self.clock.minutes(), 1), **extra}
        self.l5_reports.append(rec)
        self.log.append(f"+{self.clock.minutes():.0f} min L5 report: {reason}")

    def _decide(self, screen, entries) -> Decision:
        return classify(
            screen,
            entries,
            self.clock.now,
            None,
            self.ask_pending(),
            self.worker_done(),
            self.c,
        )

    def sweep(self) -> Decision:
        """One sweep, at most once every ``sweep_min`` simulated minutes (the contract's spacing)."""
        now_min = self.clock.minutes()
        if (
            self._last_sweep is not None
            and now_min - self._last_sweep[0] < self.c.sweep_min
        ):
            return self._last_sweep[1]  # too soon: no new sweep
        dec = self._sweep()
        self._last_sweep = (now_min, dec)
        return dec

    def _sweep(self) -> Decision:
        screen, entries = self.read_screen(), self.read_transcript()
        dec = self._decide(screen, entries)
        self.log.append(
            f"+{self.clock.minutes():.0f} min sweep: {dec.state} send_allowed={dec.send_allowed} ({'; '.join(dec.reasons)})"
        )
        self._observe_sent(entries)
        if dec.state == "S11-unknown":
            self._report(
                "unknown evidence: " + "; ".join(dec.reasons), incident=dec.incident
            )
        if dec.state != "S12":
            return dec
        inc = dec.incident
        if inc in self._incidents:
            return dec  # the one message for this incident was already sent
        try:  # accounting that cannot be recovered means nothing is sent
            unresolved = self._unresolved_before(inc, entries)
            spent_lineage, spent_incident = self._spent(), self._spent(inc)
        except Exception as exc:
            self._report(
                f"allowance accounting could not be recovered ({exc}): nothing sent",
                incident=inc,
            )
            return dec
        if unresolved or any(
            s["sent"] and not s["progress"] for s in self._incidents.values()
        ):
            self._report(
                "repeated terminal API error with no substantive resumed work: no second message, no restart",
                incident=inc,
            )
            return dec
        if (
            spent_lineage >= self.c.l2_per_lineage
            or spent_incident >= self.c.l2_per_incident
        ):
            self._report("allowance exhausted", incident=inc)
            return dec
        self.detected_at_min = (
            self.detected_at_min
            if self.detected_at_min is not None
            else self.clock.minutes()
        )
        try:  # record identity, evidence and the spent allowance BEFORE any input
            self._note(
                {
                    "event": "intent",
                    "incident": inc,
                    "task_id": self.task_id,
                    "dispatch_id": self.dispatch_id,
                    "lineage": self.lineage,
                    "evidence_at": self.clock.now.isoformat(),
                    "error_record_at": next(
                        (e["timestamp"] for e in entries if e.get("uuid") == inc), None
                    ),
                    "last_entry_at": next(
                        (
                            e["timestamp"]
                            for e in reversed(entries)
                            if e.get("timestamp")
                        ),
                        None,
                    ),
                    "decision": dec.state,
                    "send": True,
                    "allowance_spent": True,
                }
            )
        except Exception as exc:  # any failure to record means nothing is sent
            self._report(
                f"run notes could not be written ({exc}): nothing sent", incident=inc
            )
            return dec
        again = self._decide(
            self.read_screen(), self.read_transcript()
        )  # recheck right before the send
        if again.state != "S12" or again.incident != inc:
            # a different incident was never accounted for: veto, and handle it at its own sweep
            self._note(
                {
                    "event": "veto",
                    "incident": inc,
                    "state": again.state,
                    "recheck_incident": again.incident,
                }
            )
            self.log.append(
                f"+{self.clock.minutes():.0f} min recheck vetoed input: {again.state}"
                + (" (a different incident)" if again.state == "S12" else "")
            )
            return again
        message = self.c.message_template.replace("<incident>", inc)
        state = {"sent": True, "progress": False, "sent_index": len(entries)}
        self._incidents[inc] = state
        try:
            self.send(message)
            self.sent.append(message)
            self._note({"event": "receipt", "incident": inc, "outcome": "typed"})
        except Exception as exc:  # uncertain outcome never refunds the allowance
            self._note(
                {"event": "receipt", "incident": inc, "outcome": f"unknown: {exc}"}
            )
        self.log.append(
            f"+{self.clock.minutes():.0f} min sent the retry message once for incident {inc[:8]}"
        )
        # a deadline that had already passed is reported now, not a sweep later (sending does not reset it)
        self._report_if_deadline_passed(inc, entries)
        return dec

    def _report_if_deadline_passed(self, inc: str, entries: list[dict]) -> None:
        idx = next(
            (
                i
                for i, e in enumerate(entries)
                if e.get("uuid") == inc and e.get("timestamp")
            ),
            None,
        )
        if idx is None:
            return
        # the deadline runs from the last real progress, not from the error record
        progress_ts = last_progress_before(entries, idx) or parse_ts(
            entries[idx]["timestamp"]
        )
        if self.clock.now - progress_ts >= timedelta(
            minutes=self.c.report_deadline_min
        ):
            self._report(
                "no progress by the report deadline after the last semantic progress",
                incident=inc,
            )

    def _observe_sent(self, entries: list[dict]) -> None:
        for inc, st in self._incidents.items():
            if not st["sent"] or st["progress"]:
                continue
            after = entries[st["sent_index"] :]
            if any(is_substantive(e) for e in after):
                st["progress"] = True
                self.progress_at_min = self.clock.minutes()
                self._note({"event": "progress", "incident": inc})
                self.log.append(
                    f"+{self.clock.minutes():.0f} min substantive resumed work seen (a new assistant turn)"
                )
            elif any(is_api_error(e) and e.get("uuid") != inc for e in after):
                self._report(
                    "repeated terminal API error after the one message: L5, no second message, no restart",
                    incident=inc,
                )
            else:
                self._report_if_deadline_passed(inc, entries)

    def run(
        self,
        minutes: float,
        on_sweep: Callable[["Coordinator", float], None] | None = None,
    ) -> list[Decision]:
        """Sweep at the contract's spacing from the clock start up to ``minutes`` (inclusive)."""
        out = []
        k = 0
        while k * self.c.sweep_min <= minutes:
            self.clock.set_minutes(k * self.c.sweep_min)
            if on_sweep:
                on_sweep(self, self.clock.minutes())
            out.append(self.sweep())
            k += 1
        return out
