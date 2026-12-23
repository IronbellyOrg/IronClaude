f15087bc0bb17aded26dc040f39a4fd100214d3b
Review one task for spec compliance.

Task brief: T2: Add the relay-window reader _relays_before to decision_commands.py
Depends on: Task 1

In `src/superclaude/cli/asks/decision_commands.py` add `_relays_before(shown, uuid, ...)`, a separate forward-pass reader called after `_owner_record` with the validated path (it reuses `O_NOFOLLOW` and the regular-file check; `_owner_record` itself is not edited), implementing "Reader and window", "Relay grammar" and "Competitors" of the specification. It parses a line only when its bytes contain `"type":"user"`, `"type":"assistant"` or `[ASK-RELAY]`, skips parsing a line over 4 MiB, and applies the relay grammar `^\[ASK-RELAY\] ([^\s\\"]+)\s*$` to the decoded text of tool_result and assistant text blocks only (never tool_use input or thinking, and not the string content of a user or notice record), outside code fences and `>` quotes. It drops a relay whose `Code:` does not equal the ask's code, and, for a tool_result relay only, a relay whose ledger question does not appear as a contiguous run (the question portion after the blank line that follows the Kind line and before the next line that is exactly `---`); an assistant-text relay is never checked this way, because it may paraphrase (specification, "Relay grammar"); each drop is listed with its reason. It counts distinct ask ids (cap 32, else `window_overflow`), keeps each relay record's uuid for the candidate list, resolves competitors from all ledger rows, open or closed, with or without a code (the code filter applies to the named target only; specification "Competitors" wins over the "with a code" sentence of "Relay grammar", because a lost competitor is a wrong-closure path, R1:F4), and tracks whether the last assistant record that has a non-empty text block shows the question verbatim (that record must not be a sidechain record). The window starts after the previous boundary: a person-typed record (`_is_human_reply` and not `dm.refuse_machine_record`) or a session-continuation summary record (`isCompactSummary is True`, or text starting `This session is being continued from a previous conversation`), and ends at the owner's record; a record with `isSidechain` true is skipped as relay source, as the verbatim-shown record and as a boundary, and so is a record whose `sessionId` differs from the owner record's (R1:F5); summary records stay boundaries. Constants `RELAY_WINDOW_LINES = 5000` and `RELAY_WINDOW_BYTES = 128 MiB` bound the window (not the file); overflow of either refuses with `window_overflow` and never truncates. The owner's uuid must be met exactly once as the `uuid` field of a parsed record, else `no_relay_evidence`. Write a producer, transformer and consumer list (relay.py `format_body` at src/superclaude/cli/asks/relay.py:424, the relay id line at 435 and the host transcript writer; `_relays_before` and the label parser; `_answer`; the sibling consumers of the prefix tuple and `_is_human_reply`: the sweep detector and `_settle` in `src/superclaude/cli/asks/decision_ingest.py:586`) to `./artifacts/t2-contracts.md`. Write the reader tests first in `tests/asks/test_decision_matching.py` using the `AnswerWorld` fixture (class at 958, fixture ending at 1063) extended with helpers that build tool_result relays (string and block forms), assistant-text relays, notice and `<task-notification>` records, summary records, sidechain records and filler records, all written compact.
Acceptance criteria:
- T2.AC1: A window of 222 filler records between a summary-record boundary and the owner's record with one tool_result relay yields that one relay; a window of `RELAY_WINDOW_LINES + 1` raw lines refuses `window_overflow`; more than 5000 lines before the boundary with a short window still yields the relay (mutant: counting from the file start fails this test); with `RELAY_WINDOW_BYTES` set to a small value in the test, a window one byte over refuses `window_overflow` and the same window one byte under yields the relay (mutant: dropping the byte check fails it).
- T2.AC2: A `<task-notification>` or an orchestration notice between the relay and the reply does not cut the window; a person-typed record and a summary record do; a relay that arrives only in a notice record is not counted, so the result is `no_relay_evidence`; sidechain records are skipped as relay source, as the verbatim-shown record and as boundary (a sidechain assistant record that quotes the question does not satisfy the verbatim-shown condition); a record whose `sessionId` differs from the owner record's is skipped the same three ways, so a relay only in such a record yields `no_relay_evidence` (R1:F5).
- T2.AC3: A relay inside a code fence, a quote, `tool_use` input or a thinking block is not counted; a relay with a mismatched `Code:` or a tool_result relay whose question text is not a contiguous run is dropped and listed with its reason; 17 distinct ids shown twice do not overflow and 33 do; a relay that appears in a tool_result and again in assistant text counts once.
- T2.AC4: A marked assistant-text relay whose question is paraphrased stays a candidate and does not satisfy the verbatim-display condition for a bare affirmation; a reply that fits the named ask and a competitor relayed only as a paraphrased assistant-text relay is not accepted by the rule: the competitor still counts (the closing refusal `several_fit` itself is asserted in Task 3).
- T2.AC5: An assistant paraphrase without the marker after a verbatim relay makes the last-assistant-text check report not shown, and a tool_use-only assistant record is skipped; a skipped over-4-MiB assistant line after the last parsed assistant text counts as not shown.
- T2.AC6: The owner's uuid met zero times or twice yields `no_relay_evidence`; the next record's `parentUuid` holding the same string does not count as a second match; an owner record without a relay marker and a later assistant paraphrase are both parsed from compact-written fixtures.
- T2.AC7: `./artifacts/t2-contracts.md` lists the producers, transformers and consumers named above; `uv run pytest tests/asks/test_decision_matching.py -q` passes and the reader tests failed before the change (their base-code run is appended to `./artifacts/failing-first.log`, R1:F6).
Global constraints: - The specification of every rule is `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md` (read it in full: Gate 0, reader and window, relay grammar, competitors, rules R1 to R9, label parser, refusal payload, contract bullet text, docs text, test plan) plus the implementer notes in `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/REPORT.md`; where this plan and that file differ, that file wins. Every task below also points at the rules it implements, so a task read alone gives the same answer.
- A reply ending in `?` stays `context_request` with no `candidates` (specification, "Accept and refuse rules" and "Refusal payload" give `candidates` to the `ambiguous` refusal only); where REQ-1628002 asks for a candidate list for a question reply, the specification wins (R1:F15).
- `_closing_event` in `src/superclaude/cli/asks/decision_commands.py` stays the only closing-event builder and the stored `evidence` stays unchanged (a retried body must stay byte-identical: `src/superclaude/cli/asks/decision_store.py:296-308`); `match` stays `named_by_cli`; `_owner_record` (lines 422-478) stays untouched; `src/superclaude/cli/asks/decision_match.py` stays pure (no file, no clock, no Orca call); the sweep prefix tuple `src/superclaude/cli/sweep/asks.py:39-46` is not changed.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Tests are written failing first on the unchanged code, and every guard row that passes on the old code names the mutant that makes it fail. Every new transcript fixture is written compact (`json.dumps(record, ensure_ascii=False, separators=(",", ":"))`), as real transcripts are, so the reader's byte filter parses them.
- Deferred, not part of this plan: the coordinator's recording of the two original refused replies, REQ-1628008 (q-8f5f00, owner record c95bbd15-661c-4c5b-87bc-c167135db75c; q-be8830, owner record 1058960e-2b57-458d-a4ae-31e1c47d5679), which runs after this change is merged and installed; the coordinator verifies both in resolved history through `superclaude asks outstanding --json --all` without closing unrelated entries and without fabricating a replacement owner message; also deferred: the `--corrects` fit gate; the sweep detector accepting `<task-notification>` records as typed replies; an append-time lock against double closure; the "unambiguous issue reference" route beyond the number test inside the relay window.
- After the last task, the independent post review (`/sc:reflect --mode post`) and the pull request review monitor run; they are not tasks of this plan.
Start sha: f15087bc0bb17aded26dc040f39a4fd100214d3b
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/decision_commands.py b/src/superclaude/cli/asks/decision_commands.py
index 1f0429905..8013ebc23 100644
--- a/src/superclaude/cli/asks/decision_commands.py
+++ b/src/superclaude/cli/asks/decision_commands.py
@@ -16,6 +16,7 @@ import errno
 import json
 import math
 import os
+import re
 import stat
 import sys
 from dataclasses import dataclass, field
@@ -34,7 +35,7 @@ from superclaude.cli.engine.state import (
     root_key,
 )
 from superclaude.cli.sweep import ledger as run_ledger
-from superclaude.cli.sweep.asks import _is_human_reply, _text_of
+from superclaude.cli.sweep.asks import _blocks, _is_human_reply, _text_of
 
 from . import decision_match as dm
 from . import decision_record, decision_store, relay
@@ -57,6 +58,17 @@ from .store import payload_hash
 # Read when a command runs, so a test can shorten the wait for a busy lock.
 LOCK_TIMEOUT_S: float = LOCK_TIMEOUT_SECONDS
 
+# The relay window of a plain owner reply (issue 1628): the records between the previous person's
+# typed record (or a session-continuation summary) and the owner's record. The bounds apply to the
+# WINDOW, never to the file, and overflow refuses; the reader never truncates the far end, because
+# a dropped competitor is a way to a wrong closure. Read at run time so a test can shrink them.
+RELAY_WINDOW_LINES: int = 5000
+RELAY_WINDOW_BYTES: int = 128 * 1024 * 1024
+MAX_RELAY_LINE_BYTES: int = (
+    4 * 1024 * 1024
+)  # a longer line is not parsed: it is no evidence
+MAX_RELAY_IDS: int = 32  # distinct ask ids one window may name
+
 
 def _say(**fields: object) -> None:
     click.echo(json.dumps(fields, indent=1, default=str))
@@ -478,6 +490,317 @@ def _owner_record(transcript: Path, uuid: str, checkout: Path) -> tuple[dict, Pa
     return found, shown
 
 
+# ---------------------------------------------------- the relay window (issue 1628)
+
+_RELAY_ID_LINE = re.compile(r'^\[ASK-RELAY\] ([^\s\\"]+)\s*$')
+_RELAY_CODE = re.compile(r"\bCode: (q-[0-9a-f]{6,8})\b")
+_FENCE_LINE = re.compile(r"^\s{0,3}(```|~~~)")
+_SUMMARY_OPENING = "This session is being continued from a previous conversation"
+RELAY_CODE_MISMATCH = "relay_code_mismatch"
+RELAY_TEXT_MISMATCH = "relay_text_mismatch"
+
+
+def _is_summary(record: dict) -> bool:
+    """A session-continuation summary record: marked by the host, or by its opening words."""
+    return record.get("isCompactSummary") is True or _text_of(
+        record
+    ).lstrip().startswith(_SUMMARY_OPENING)
+
+
+def _squash(text: str) -> str:
+    return " ".join(text.split())
+
+
+def _relay_lines(text: str) -> list[tuple[str, str | None, str]]:
+    """``(ask id, code of the Kind line or None, question region)`` of each relay line of ``text``.
+
+    A relay line starts a line (no indent) and is not inside a code fence or a ``>`` quote. The
+    region is the text after the blank line that follows the Kind line, up to the next line that
+    is exactly ``---`` or the end: the question, then whatever follows it (options, quality).
+    """
+    lines = text.split("\n")
+    found: list[tuple[str, str | None, str]] = []
+    in_fence = False
+    for i, line in enumerate(lines):
+        if _FENCE_LINE.match(line):
+            in_fence = not in_fence
+            continue
+        if in_fence or line.lstrip().startswith(">"):
+            continue
+        match = _RELAY_ID_LINE.match(line)
+        if match is None:
+            continue
+        kind = lines[i + 1] if i + 1 < len(lines) else ""
+        code = _RELAY_CODE.search(kind) if kind.startswith("Kind:") else None
+        region: list[str] = []
+        j = i + 1
+        while (
+            j < len(lines) and lines[j].strip()
+        ):  # the header lines, up to the blank line
+            if lines[j].rstrip("\r") == "---":
+                break
+            j += 1
+        if j < len(lines) and not lines[j].strip():
+            for later in lines[j + 1 :]:
+                if later.rstrip("\r") == "---":
+                    break
+                region.append(later)
+        found.append(
+            (match.group(1), code.group(1) if code else None, "\n".join(region))
+        )
+    return found
+
+
+def _relay_texts(record: dict) -> tuple[str, list[str]]:
+    """``(form, texts)`` whose lines may hold a relay: a result's content, or an assistant's text.
+
+    Only ``tool_result`` content of a user record and ``text`` blocks of an assistant record are
+    read. The plain string of a user record (a notice, a typed line), ``tool_use`` input and
+    ``thinking`` are never relay evidence.
+    """
+    if record.get("type") == "assistant":
+        return "assistant", [
+            b["text"]
+            for b in _blocks(record)
+            if b.get("type") == "text" and isinstance(b.get("text"), str)
+        ]
+    texts: list[str] = []
+    for block in _blocks(record):
+        if block.get("type") != "tool_result":
+            continue
+        content = block.get("content")
+        if isinstance(content, str):
+            texts.append(content)
+        elif isinstance(content, list):
+            texts += [
+                b["text"]
+                for b in content
+                if isinstance(b, dict)
+                and b.get("type") == "text"
+                and isinstance(b.get("text"), str)
+            ]
+    return "tool_result", texts
+
+
+@dataclass(frozen=True)
+class RelayWindow:
+    """What the relay reader found before the owner's record.
+
+    ``outcome`` is None when at least one relay counts, else ``no_relay_evidence`` or
+    ``window_overflow`` (then ``candidates`` is empty: the window is never truncated).
+    ``candidates`` lists each relayed ask of the ledger once: ``ask_id``, ``relay_uuid`` (the first
+    record that relayed it) and ``forms``. ``dropped`` lists relays refused as stale or for a wrong
+    code; ``unresolved`` lists relayed ids no ledger row holds.
+    """
+
+    outcome: str | None
+    candidates: list[dict[str, Any]] = field(default_factory=list)
+    dropped: list[dict[str, str]] = field(default_factory=list)
+    unresolved: list[str] = field(default_factory=list)
+    window_start_uuid: str | None = None
+    last_text: str | None = None
+    unseen: bool = False
+
+    def question_shown(self, row: Row) -> bool:
+        """Whether the last assistant text before the reply showed ``row``'s question word for word.
+
+        The text holds the question (whitespace squashed) and the ask id or its code. A text over
+        the parse limit that came after the last parsed assistant text counts as not shown.
+        """
+        if self.unseen or not self.last_text or not row.question:
+            return False
+        text = self.last_text
+        named = row.ask_id in text or bool(row.code and row.code in text)
+        return named and _squash(row.question) in _squash(text)
+
+
+class _Window:
+    """The mutable state of one window while the reader walks forward; a boundary resets it."""
+
+    def __init__(self) -> None:
+        self.reset(None)
+
+    def reset(self, start_uuid: str | None) -> None:
+        self.start_uuid = start_uuid
+        self.lines = 0
+        self.bytes = 0
+        self.candidates: dict[str, dict[str, Any]] = {}
+        self.dropped: list[dict[str, str]] = []
+        self.unresolved: list[str] = []
+        self.ids: set[str] = set()
+        self.last_text: str | None = None
+        self.unseen = False
+
+    def count(self, size: int) -> None:
+        self.lines += 1
+        self.bytes += size
+
+    def drop(self, ask_id: str, reason: str) -> None:
+        entry = {"ask_id": ask_id, "reason": reason}
+        if entry not in self.dropped:
+            self.dropped.append(entry)
+
+    def take(self, record: dict, rows: dict[str, Row]) -> None:
+        """Add the relays of one window record: resolve, check the code, check the question."""
+        form, texts = _relay_texts(record)
+        for text in texts:
+            for ask_id, code, region in _relay_lines(text):
+                self.ids.add(ask_id)
+                row = rows.get(ask_id)
+                if row is None:
+                    if ask_id not in self.unresolved:
+                        self.unresolved.append(ask_id)
+                    continue
+                if code is not None and code != row.code:
+                    self.drop(ask_id, RELAY_CODE_MISMATCH)
+                    continue
+                if form == "tool_result" and (
+                    not row.question or _squash(row.question) not in _squash(region)
+                ):
+                    self.drop(ask_id, RELAY_TEXT_MISMATCH)
+                    continue
+                entry = self.candidates.setdefault(
+                    ask_id,
+                    {"ask_id": ask_id, "relay_uuid": record.get("uuid"), "forms": []},
+                )
+                if form not in entry["forms"]:
+                    entry["forms"].append(form)
+
+    def freeze(self) -> RelayWindow:
+        if (
+            self.lines > RELAY_WINDOW_LINES
+            or self.bytes > RELAY_WINDOW_BYTES
+            or len(self.ids) > MAX_RELAY_IDS
+        ):
+            return RelayWindow("window_overflow", window_start_uuid=self.start_uuid)
+        return RelayWindow(
+            None if self.candidates else "no_relay_evidence",
+            list(self.candidates.values()),
+            list(self.dropped),
+            list(self.unresolved),
+            self.start_uuid,
+            self.last_text,
+            self.unseen,
+        )
+
+
+def _relays_before(
+    shown: Path, uuid: str, session: str, rows: dict[str, Row]
+) -> RelayWindow:
+    """The relays a coordinator sent between the previous person's record and the owner's ``uuid``.
+
+    ``shown`` is the transcript ``_owner_record`` already validated (same open checks here: a
+    regular, non-symlink ``.jsonl`` file). One forward pass; a line is parsed only when its bytes
+    hold ``"type":"user"``, ``"type":"assistant"``, ``[ASK-RELAY]`` or the owner's uuid, and a
+    line over ``MAX_RELAY_LINE_BYTES`` is never parsed (no evidence). The window starts after
+    the last boundary before the owner's record: a person's typed record (a person's own words
+    that are not machine text) or a session-continuation summary. Notices, ``<task-notification>``
+    records and tool results do not cut it. Records of a sidechain or of another session are
+    skipped as relay source, as the record that showed the question and as boundary. ``rows`` are
+    all ledger rows by ask id, open or closed, with or without a code: every relayed ask that
+    resolves is a candidate. The owner's uuid must be met exactly once as a ``uuid`` field, else
+    ``no_relay_evidence``.
+    """
+    if shown.suffix != ".jsonl":
+        raise _Stop(2, "not_coordinator_transcript", "not a .jsonl file")
+    try:
+        fd = os.open(shown, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
+    except OSError as exc:
+        if exc.errno in (errno.ENOENT, errno.ELOOP, errno.ENOTDIR):
+            raise _Stop(
+                2, "not_coordinator_transcript", "missing, or a symbolic link"
+            ) from exc
+        raise
+    try:
+        if not stat.S_ISREG(os.fstat(fd).st_mode):
+            raise _Stop(2, "not_coordinator_transcript", "not a regular file")
+    except BaseException:
+        os.close(fd)
+        raise
+    needle = uuid.encode("utf-8")
+    window = _Window()
+    hits = 0
+    frozen: RelayWindow | None = None
+    with os.fdopen(fd, "rb") as handle:
+        for raw in handle:
+            size = len(raw)
+            named = size <= MAX_RELAY_LINE_BYTES and needle in raw
+            if (
+                frozen is not None
+            ):  # past the owner's record: only a second copy of its uuid matters
+                if named and _uuid_of(raw) == uuid:
+                    hits += 1
+                continue
+            if (
+                size > MAX_RELAY_LINE_BYTES
+            ):  # never parsed: no evidence, and maybe an unseen text
+                window.unseen = window.unseen or b'"type":"assistant"' in raw
+                window.count(size)
+                continue
+            wanted = (
+                named
+                or b'"type":"user"' in raw
+                or b'"type":"assistant"' in raw
+                or b"[ASK-RELAY]" in raw
+            )
+            record = _parse(raw) if wanted else None
+            if record is None:
+                window.count(size)
+                continue
+            if named and record.get("uuid") == uuid:
+                hits += 1
+                frozen = window.freeze()
+                continue
+            if not _walk(window, record, session, rows):
+                window.count(
+                    size
+                )  # a boundary record is the window's edge, not inside it
+    if hits != 1 or frozen is None:
+        return RelayWindow("no_relay_evidence")
+    return frozen
+
+
+def _parse(raw: bytes) -> dict | None:
+    try:
+        record = json.loads(raw)
+    except ValueError:
+        return None
+    return record if isinstance(record, dict) else None
+
+
+def _uuid_of(raw: bytes) -> object:
+    record = _parse(raw)
+    return record.get("uuid") if record else None
+
+
+def _walk(window: _Window, record: dict, session: str, rows: dict[str, Row]) -> bool:
+    """Fold one record before the owner's into ``window``; True when it was a boundary.
+
+    A boundary resets the window; a sidechain or other-session record is skipped as boundary,
+    relay source and record that showed the question; any other record relays.
+    """
+    if record.get("isSidechain") is True:
+        return False
+    other = record.get("sessionId")
+    if isinstance(other, str) and other != session:
+        return False
+    kind = record.get("type")
+    if kind == "user":
+        if _is_summary(record) or (
+            _is_human_reply(record) and not dm.refuse_machine_record(_text_of(record))
+        ):
+            window.reset(record.get("uuid"))
+            return True
+    elif kind == "assistant":
+        text = _text_of(record)
+        if text.strip():  # a tool_use-only or thinking-only record is skipped
+            window.last_text, window.unseen = text, False
+    else:
+        return False
+    window.take(record, rows)
+    return False
+
+
 def _ask_of(row: Row) -> dict[str, Any]:
     return {
         "ask_id": row.ask_id,
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index fcf8b9c4b..7af77da70 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -22,7 +22,7 @@ from superclaude.cli.asks import decision_ingest as di
 from superclaude.cli.asks import decision_match as dm
 from superclaude.cli.asks import decision_store as ds
 from superclaude.cli.asks.commands import asks_group
-from superclaude.cli.asks.decision_fold import fold
+from superclaude.cli.asks.decision_fold import Row, fold
 from superclaude.cli.asks.decision_match import (
     Binding,
     bind_codes,
@@ -1588,3 +1588,535 @@ def test_decision_match_keeps_its_base_import_set_so_it_stays_pure() -> None:
         "typing",
         "superclaude.cli.sweep.asks",
     }
+
+
+# ------------------------------------------ relay window reader (issue 1628, ``_relays_before``)
+#
+# Every transcript here is written COMPACT (``separators=(",", ":")``), as the host writes its
+# own, because the reader's byte filter looks for ``"type":"user"`` and friends.
+
+
+class Tx:
+    """Builds compact records of the coordinator's own session and writes them as its transcript."""
+
+    def __init__(self, world: AnswerWorld) -> None:
+        self.world = world
+        self.count = 0
+
+    def uid(self, prefix: str) -> str:
+        self.count += 1
+        return f"{prefix}-{self.count:05d}"
+
+    def rec(self, kind: str, message: dict, uuid: str | None = None, **extra) -> dict:
+        return {
+            "type": kind,
+            "uuid": uuid or self.uid(kind),
+            "timestamp": OWNER_TIME,
+            "cwd": str(self.world.coord),
+            "sessionId": COORD_SESSION,
+            "parentUuid": None,
+            "isSidechain": False,
+            "message": message,
+            **extra,
+        }
+
+    def person(self, text: str, uuid: str | None = None) -> dict:
+        return self.rec("user", {"role": "user", "content": text}, uuid)
+
+    def notice(self) -> dict:
+        text = "\nYou have 3 orchestration messages. Run `orca orchestration check --run run_1`."
+        return self.person(text)
+
+    def task_notice(self) -> dict:
+        return self.person(
+            "<task-notification><task-id>b1</task-id></task-notification>"
+        )
+
+    def summary(self, uuid: str | None = None) -> dict:
+        text = "This session is being continued from a previous conversation that ran out of context."
+        return self.rec(
+            "user", {"role": "user", "content": text}, uuid, isCompactSummary=True
+        )
+
+    def result(self, text: str, form: str = "string", uuid: str | None = None) -> dict:
+        content = text if form == "string" else [{"type": "text", "text": text}]
+        block = {"type": "tool_result", "tool_use_id": "toolu_1", "content": content}
+        return self.rec("user", {"role": "user", "content": [block]}, uuid)
+
+    def says(self, text: str, uuid: str | None = None) -> dict:
+        return self.rec(
+            "assistant", {"content": [{"type": "text", "text": text}]}, uuid
+        )
+
+    def tool_use(self, tool_input: dict | None = None, uuid: str | None = None) -> dict:
+        block = {
+            "type": "tool_use",
+            "id": "toolu_2",
+            "name": "Bash",
+            "input": tool_input or {},
+        }
+        return self.rec("assistant", {"content": [block]}, uuid)
+
+    def thinking(self, text: str) -> dict:
+        return self.rec(
+            "assistant", {"content": [{"type": "thinking", "thinking": text}]}
+        )
+
+    def filler(self) -> dict:
+        return self.tool_use({"command": "true"})
+
+    def sidechain(self, record: dict) -> dict:
+        return {**record, "isSidechain": True}
+
+    def other_session(self, record: dict) -> dict:
+        return {**record, "sessionId": "ffffffff-0000-4000-8000-000000000000"}
+
+    def write(self, *records: dict) -> Path:
+        path = self.world.projects / "folder" / f"{COORD_SESSION}.jsonl"
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_text(
+            "".join(
+                json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n"
+                for r in records
+            ),
+            encoding="utf-8",
+        )
+        return path
+
+
+def relay_msg(n: int, question: str | None = None, code: str | None = "auto") -> str:
+    """One relay message as the host packs it: a subject line, then the relay body (relay.py)."""
+    row = {
+        "ask_id": ask_id(n),
+        "kind": "marker",
+        "row_id": f"r{n}",
+        "first_seen": "2026-12-22T10:00:00Z",
+        "question": question or f"Question {n}?",
+    }
+    shown_code = f"q-{n:06x}" if code == "auto" else code
+    return f"msg_{n} from=ask-relay subj=Ask relay\n{format_body(row, shown_code)}"
+
+
+def window_of(
+    world: AnswerWorld, records: list[dict], owner_uuid: str = "owner-1", extra=()
+):
+    """Write ``records`` as the transcript and read the relay window before ``owner_uuid``.
+
+    ``extra`` rows join the folded ones: an ``asked`` event always carries a code, so a row with no
+    code (no ``asked`` line in any source) is built by hand.
+    """
+    rows = {r.ask_id: r for r in world.folded().rows}
+    rows.update({r.ask_id: r for r in extra})
+    path = Tx(world).write(*records)
+    return dc._relays_before(path, owner_uuid, COORD_SESSION, rows)
+
+
+def ids_of(window) -> list[str]:
+    return [c["ask_id"] for c in window.candidates]
+
+
+def reader_world(world: AnswerWorld, count: int = 3) -> tuple[AnswerWorld, Tx]:
+    world.write_asks(*[real_ask(n) for n in range(1, count + 1)])
+    return world, Tx(world)
+
+
+def test_a_window_of_222_filler_records_after_a_summary_boundary_yields_the_relay(
+    world,
+):
+    world, tx = reader_world(world)
+    summary = tx.summary("summary-1")
+    records = [
+        tx.person("earlier talk"),
+        summary,
+        tx.result(relay_msg(1)),
+        *[tx.filler() for _ in range(222)],
+        tx.person("the reply", "owner-1"),
+    ]
+    window = window_of(world, records)
+    assert (window.outcome, ids_of(window)) == (None, [ask_id(1)])
+    assert window.window_start_uuid == "summary-1"
+    assert window.candidates[0]["relay_uuid"] == records[2]["uuid"]
+
+
+def test_the_line_bound_counts_the_window_not_the_file(world):
+    """Mutant: count from the file start (the long file below would overflow)."""
+    world, tx = reader_world(world)
+    limit = dc.RELAY_WINDOW_LINES
+    exact = [
+        tx.person("boundary", "b-1"),
+        tx.result(relay_msg(1)),
+        *[
+            tx.filler() for _ in range(limit - 1)
+        ],  # the relay line and these fill the bound
+        tx.person("the reply", "owner-1"),
+    ]
+    assert window_of(world, exact).outcome is None
+    over = [*exact[:-1], tx.filler(), exact[-1]]
+    window = window_of(world, over)
+    assert (window.outcome, window.candidates) == ("window_overflow", [])
+    # more than the bound of lines BEFORE the boundary, then a short window: accepted
+    long_file = [
+        *[tx.filler() for _ in range(limit + 100)],
+        tx.person("boundary", "b-2"),
+        tx.result(relay_msg(1)),
+        tx.person("the reply", "owner-1"),
+    ]
+    window = window_of(world, long_file)
+    assert (window.outcome, ids_of(window)) == (None, [ask_id(1)])
+
+
+def test_the_byte_bound_is_one_byte_exact_and_never_truncates(world, monkeypatch):
+    """Mutant: drop the byte check (the one-byte-over window would then yield the relay)."""
+    world, tx = reader_world(world)
+    records = [
+        tx.person("boundary", "b-1"),
+        tx.result(relay_msg(1)),
+        tx.filler(),
+        tx.person("the reply", "owner-1"),
+    ]
+    path = tx.write(*records)
+    lines = path.read_bytes().splitlines(keepends=True)
+    window_bytes = sum(
+        len(line) for line in lines[1:-1]
+    )  # strictly between boundary and owner
+    rows = {r.ask_id: r for r in world.folded().rows}
+    monkeypatch.setattr(dc, "RELAY_WINDOW_BYTES", window_bytes)
+    ok = dc._relays_before(path, "owner-1", COORD_SESSION, rows)
+    assert (ok.outcome, ids_of(ok)) == (None, [ask_id(1)])
+    monkeypatch.setattr(dc, "RELAY_WINDOW_BYTES", window_bytes - 1)
+    over = dc._relays_before(path, "owner-1", COORD_SESSION, rows)
+    assert (over.outcome, over.candidates) == ("window_overflow", [])
+
+
+def test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do(world):
+    """Mutant: a boundary built from ``_is_human_reply`` alone (a notice would cut the window)."""
+    world, tx = reader_world(world)
+    kept = window_of(
+        world,
+        [
+            tx.person("boundary", "b-1"),
+            tx.result(relay_msg(1)),
+            tx.notice(),
+            tx.task_notice(),
+            tx.person("the reply", "owner-1"),
+        ],
+    )
+    assert (ids_of(kept), kept.window_start_uuid) == ([ask_id(1)], "b-1")
+    for cut in (tx.person("a typed line"), tx.summary()):
+        window = window_of(
+            world,
+            [tx.result(relay_msg(1)), cut, tx.person("the reply", "owner-1")],
+        )
+        assert (window.outcome, window.candidates) == ("no_relay_evidence", [])
+        assert window.window_start_uuid == cut["uuid"]
+
+
+def test_the_boundary_scan_calls_both_the_human_check_and_the_machine_check(
+    world, monkeypatch
+):
+    world, tx = reader_world(world)
+    seen: dict[str, int] = {"human": 0, "machine": 0}
+    human, machine = dc._is_human_reply, dm.refuse_machine_record
+
+    def watch_human(record):
+        seen["human"] += 1
+        return human(record)
+
+    def watch_machine(text, ask=None):
+        seen["machine"] += 1
+        return machine(text, ask)
+
+    monkeypatch.setattr(dc, "_is_human_reply", watch_human)
+    monkeypatch.setattr(dm, "refuse_machine_record", watch_machine)
+    window_of(
+        world,
+        [
+            tx.result(relay_msg(1)),
+            tx.person("a typed line"),
+            tx.person("reply", "owner-1"),
+        ],
+    )
+    assert seen["human"] >= 1 and seen["machine"] >= 1
+
+
+def test_a_relay_only_in_a_notice_record_is_not_counted(world):
+    world, tx = reader_world(world)
+    carried = tx.person("You have 1 orchestration message.\n" + relay_msg(1))
+    window = window_of(world, [carried, tx.person("the reply", "owner-1")])
+    assert (window.outcome, window.candidates) == ("no_relay_evidence", [])
+    # the string content of a record is never read for relays, only tool_result and assistant text
+    plain = tx.person("[ASK-RELAY] " + ask_id(1))
+    window = window_of(world, [plain, tx.person("the reply", "owner-1")])
+    assert window.candidates == []
+
+
+@pytest.mark.parametrize("skipped", ["sidechain", "other_session"])
+def test_sidechain_and_other_session_records_are_skipped_in_all_three_roles(
+    world, skipped
+):
+    """Three roles, each proved alone. Mutant: ignore ``isSidechain`` / the ``sessionId`` check in
+    the reader's walk; every case below then fails (a relay counts, a typed line cuts the window,
+    a verbatim text from the skipped record satisfies the shown-question check)."""
+    world, tx = reader_world(world)
+    skip = getattr(tx, skipped)
+    rows = {r.ask_id: r for r in world.folded().rows}
+    # relay source: the only relay is in a skipped record after the boundary
+    source = window_of(
+        world,
+        [
+            tx.person("boundary", "b-1"),
+            skip(tx.result(relay_msg(1))),
+            tx.person("the reply", "owner-1"),
+        ],
+    )
+    assert (source.outcome, source.candidates) == ("no_relay_evidence", [])
+    # boundary: a skipped typed record does not cut the window that holds a real relay
+    kept = window_of(
+        world,
+        [
+            tx.person("boundary", "b-1"),
+            tx.result(relay_msg(1)),
+            skip(tx.person("a typed line of the skipped record")),
+            tx.person("the reply", "owner-1"),
+        ],
+    )
+    assert (ids_of(kept), kept.window_start_uuid) == ([ask_id(1)], "b-1")
+    # the record that showed the question: the real text paraphrases it, the skipped text quotes
+    # it word for word with the ask id, and only the real one counts
+    shown = window_of(
+        world,
+        [
+            tx.person("boundary", "b-1"),
+            tx.says(relay_msg(2, "A paraphrase that is not the stored question.")),
+            skip(tx.says(relay_msg(2))),
+            tx.person("the reply", "owner-1"),
+        ],
+    )
+    assert ids_of(shown) == [ask_id(2)]
+    assert shown.question_shown(rows[ask_id(2)]) is False
+    # and a skipped assistant text does not hide a real verbatim one
+    real = window_of(
+        world,
+        [
+            tx.person("boundary", "b-1"),
+            tx.says(relay_msg(2)),
+            skip(tx.says("a later paraphrase of the skipped record")),
+            tx.person("the reply", "owner-1"),
+        ],
+    )
+    assert real.question_shown(rows[ask_id(2)]) is True
+
+
+def test_a_relay_in_a_fence_a_quote_tool_input_thinking_or_off_the_line_start_is_not_counted(
+    world,
+):
+    world, tx = reader_world(world)
+    marker = f"[ASK-RELAY] {ask_id(1)}"
+    texts = [
+        f"```\n{marker}\n```",
+        f"> {marker}",
+        f"  {marker}",
+        f"see {marker}",
+    ]
+    records = [tx.result(t) for t in texts] + [
+        tx.says(texts[0]),
+        tx.tool_use({"command": f"echo '{marker}'", "note": f"\n{marker}\n"}),
+        tx.thinking(f"\n{marker}\n"),
+        tx.person("the reply", "owner-1"),
+    ]
+    window = window_of(world, records)
+    assert (window.outcome, window.candidates) == ("no_relay_evidence", [])
+    # the same marker on a line of its own is counted
+    counted = window_of(
+        world, [tx.result("intro\n" + relay_msg(1)), tx.person("r", "owner-1")]
+    )
+    assert ids_of(counted) == [ask_id(1)]
+
+
+def test_a_relay_with_a_wrong_code_or_a_stale_question_is_dropped_and_listed(world):
+    """Mutants: drop the ``Code:`` comparison; drop the contiguous-question comparison."""
+    world, tx = reader_world(world)
+    window = window_of(
+        world,
+        [
+            tx.result(
+                relay_msg(1, code="q-ffffff")
+            ),  # the ledger code of ask 1 is q-000001
+            tx.result(relay_msg(2, question="Another question altogether?")),
+            tx.result(relay_msg(3)),
+            tx.person("the reply", "owner-1"),
+        ],
+    )
+    assert ids_of(window) == [ask_id(3)]
+    assert {(d["ask_id"], d["reason"]) for d in window.dropped} == {
+        (ask_id(1), "relay_code_mismatch"),
+        (ask_id(2), "relay_text_mismatch"),
+    }
+    assert len(window.dropped) == 2
+
+
+def test_the_question_is_checked_as_a_contiguous_run_inside_a_packed_tool_result(world):
+    world, tx = reader_world(world)
+    packed = "\n---\n".join(relay_msg(n) for n in (1, 2, 3))
+    # the string form and the block form both parse, and lines after the question are allowed
+    for form in ("string", "blocks"):
+        window = window_of(
+            world,
+            [tx.result(packed, form), tx.person("the reply", "owner-1")],
+        )
+        assert ids_of(window) == [ask_id(1), ask_id(2), ask_id(3)]
+        assert window.dropped == []
+    # the question of ask 2 sits only in the region of ask 3 (after the ``---`` line): ask 2's own
+    # region ends at that line, so its relay is stale and dropped
+    swapped = "\n---\n".join(
+        [
+            relay_msg(1),
+            relay_msg(2, "Other words?"),
+            relay_msg(3, "Question 3? Question 2?"),
+        ]
+    )
+    window = window_of(world, [tx.result(swapped), tx.person("the reply", "owner-1")])
+    assert ids_of(window) == [ask_id(1), ask_id(3)]
+    assert [(d["ask_id"], d["reason"]) for d in window.dropped] == [
+        (ask_id(2), "relay_text_mismatch")
+    ]
+
+
+def test_an_assistant_text_relay_is_never_checked_against_its_question(world):
+    world, tx = reader_world(world)
+    paraphrase = relay_msg(1, "A paraphrase that is not the stored question.")
+    window = window_of(world, [tx.says(paraphrase), tx.person("the reply", "owner-1")])
+    assert ids_of(window) == [ask_id(1)] and window.dropped == []
+    rows = {r.ask_id: r for r in world.folded().rows}
+    assert (
+        window.question_shown(rows[ask_id(1)]) is False
+    )  # a paraphrase never shows it
+
+
+def test_distinct_ids_are_capped_at_32_and_the_same_id_twice_counts_once(world):
+    """Mutant: count relays, not distinct ids (17 ids shown twice would overflow)."""
+    world, tx = reader_world(world, 33)
+    both = [
+        rec
+        for n in range(1, 18)
+        for rec in (tx.result(relay_msg(n)), tx.says(relay_msg(n)))
+    ]
+    window = window_of(world, [*both, tx.person("the reply", "owner-1")])
+    assert window.outcome is None and len(window.candidates) == 17
+    many = [tx.result(relay_msg(n)) for n in range(1, 34)]
+    over = window_of(world, [*many, tx.person("the reply", "owner-1")])
+    assert (over.outcome, over.candidates) == ("window_overflow", [])
+    fits = window_of(world, [*many[:32], tx.person("the reply", "owner-1")])
+    assert fits.outcome is None and len(fits.candidates) == 32
+
+
+def test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code(
+    world,
+):
+    """Mutant: resolve only open rows, or only rows with a code."""
+    world.write_asks(real_ask(1), real_ask(2))
+    world.write_asks(
+        close_event("answered", ask_id(2), "rec-old", by=COORD_BY), root=world.coord
+    )
+    tx = Tx(world)
+    codeless = Row(ask_id=ask_id(3), status="open", code=None, question="Question 3?")
+    window = window_of(
+        world,
+        [
+            tx.result("\n---\n".join(relay_msg(n, code=None) for n in (1, 2, 3))),
+            tx.person("the reply", "owner-1"),
+        ],
+        extra=[codeless],
+    )
+    assert ids_of(window) == [ask_id(1), ask_id(2), ask_id(3)]
+
+
+def test_a_relayed_id_that_is_not_in_the_ledger_is_listed_as_unresolved(world):
+    world, tx = reader_world(world, 1)
+    window = window_of(
+        world,
+        [tx.result(relay_msg(1) + "\n---\n" + relay_msg(9)), tx.person("r", "owner-1")],
+    )
+    assert ids_of(window) == [ask_id(1)] and window.unresolved == [ask_id(9)]
+
+
+def test_the_last_assistant_text_decides_whether_the_question_was_shown(
+    world, monkeypatch
+):
+    """R7 inputs. Mutants: a paraphrase does not end the check; a tool_use record counts."""
+    world, tx = reader_world(world, 1)
+    rows = {r.ask_id: r for r in world.folded().rows}
+    verbatim = tx.says(relay_msg(1))
+    reply = tx.person("yes", "owner-1")
+    shown = window_of(world, [verbatim, reply])
+    assert shown.question_shown(rows[ask_id(1)]) is True
+    # a later paraphrase without the marker: the last assistant text no longer shows the question
+    assert (
+        window_of(
+            world, [verbatim, tx.says("I asked about the first one."), reply]
+        ).question_shown(rows[ask_id(1)])
+        is False
+    )
+    # a tool_use-only or thinking-only record after it is skipped
+    assert (
+        window_of(
+            world, [verbatim, tx.filler(), tx.thinking("hm"), reply]
+        ).question_shown(rows[ask_id(1)])
+        is True
+    )
+    # the id or code must be there as well as the question
+    bare = tx.says("Question 1?")
+    assert window_of(world, [bare, reply]).question_shown(rows[ask_id(1)]) is False
+    # an assistant line over the parse limit after the last parsed assistant text counts as unseen
+    monkeypatch.setattr(dc, "MAX_RELAY_LINE_BYTES", 2000)
+    huge = tx.says("x" * 3000)
+    unseen = window_of(world, [verbatim, huge, reply])
+    assert unseen.question_shown(rows[ask_id(1)]) is False
+
+
+def test_the_owner_uuid_must_be_met_exactly_once_as_a_uuid_field(world):
+    world, tx = reader_world(world, 1)
+    relay = tx.result(relay_msg(1))
+    zero = window_of(world, [relay, tx.person("the reply", "someone-else")])
+    assert (zero.outcome, zero.candidates) == ("no_relay_evidence", [])
+    twice = window_of(
+        world, [relay, tx.person("the reply", "owner-1"), tx.person("again", "owner-1")]
+    )
+    assert (twice.outcome, twice.candidates) == ("no_relay_evidence", [])
+    # a later record whose parentUuid holds the string is not a second match
+    child = tx.says("done", "asst-9")
+    child["parentUuid"] = "owner-1"
+    once = window_of(world, [relay, tx.person("the reply", "owner-1"), child])
+    assert (once.outcome, ids_of(once)) == (None, [ask_id(1)])
+
+
+def test_an_owner_record_with_no_marker_and_a_later_paraphrase_are_both_parsed(world):
+    world, tx = reader_world(world, 1)
+    records = [
+        tx.result(relay_msg(1)),
+        tx.person("launcher is outside the freeze", "owner-1"),
+        tx.says("Recorded: the launcher stays outside the freeze."),
+    ]
+    window = window_of(world, records)
+    assert (window.outcome, ids_of(window)) == (None, [ask_id(1)])
+
+
+def test_the_reader_refuses_a_symlink_and_a_non_regular_file(world, tmp_path):
+    world, tx = reader_world(world, 1)
+    path = tx.write(tx.result(relay_msg(1)), tx.person("r", "owner-1"))
+    link = path.parent / "link.jsonl"
+    link.symlink_to(path)
+    rows = {r.ask_id: r for r in world.folded().rows}
+    with pytest.raises(dc._Stop) as stop:
+        dc._relays_before(link, "owner-1", COORD_SESSION, rows)
+    assert stop.value.reason == "not_coordinator_transcript"
+    folder = (
+        path.parent / "folder.jsonl"
+    )  # the suffix passes, so the regular-file check decides
+    folder.mkdir()
+    with pytest.raises(dc._Stop) as stop:
+        dc._relays_before(folder, "owner-1", COORD_SESSION, rows)
+    assert (stop.value.reason, stop.value.detail) == (
+        "not_coordinator_transcript",
+        "not a regular file",
+    )
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
deleted file mode 100644
index 10007c66b..000000000
--- a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
+++ /dev/null
@@ -1,63 +0,0 @@
-## Task 1 tests on the base code (before the change), 2026-12-22T22:06:20Z
-$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/asks/test_decision_matching.py -q --no-header -p no:cacheprovider --maxfail=100
-    result = decide("yes but not now", SHIP, SHIP, shown=True)
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/asks/test_decision_matching.py:1355: in decide
-    return dm.relay_target(words, named, relayed(*asks), shown_verbatim=shown)
-           ^^^^^^^^^^^^^^^
-E   AttributeError: module 'superclaude.cli.asks.decision_match' has no attribute 'relay_target'
-_ test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80 _
-tests/asks/test_decision_matching.py:1519: in test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80
-    result = decide("something else entirely", SHIP, SHIP, MOVE)
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/asks/test_decision_matching.py:1355: in decide
-    return dm.relay_target(words, named, relayed(*asks), shown_verbatim=shown)
-           ^^^^^^^^^^^^^^^
-E   AttributeError: module 'superclaude.cli.asks.decision_match' has no attribute 'relay_target'
-______ test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix _______
-tests/asks/test_decision_matching.py:1528: in test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix
-    assert "<task-notification>" in dm.MACHINE_PREFIXES
-E   AssertionError: assert '<task-notification>' in ('<system-reminder>', '<command-', '<local-command', 'Stop hook feedback', '[Request interrupted', 'Caveat:', ...)
-E    +  where ('<system-reminder>', '<command-', '<local-command', 'Stop hook feedback', '[Request interrupted', 'Caveat:', ...) = dm.MACHINE_PREFIXES
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:93
-  /home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1628
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-=========================== short test summary info ============================
-FAILED tests/asks/test_decision_matching.py::test_the_label_parser_reads_the_flattened_question_of_q_8f5f00
-FAILED tests/asks/test_decision_matching.py::test_the_label_parser_gives_no_label_without_an_options_block_or_without_a_colon
-FAILED tests/asks/test_decision_matching.py::test_the_label_parser_drops_short_labels_and_affirmation_words
-FAILED tests/asks/test_decision_matching.py::test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used
-FAILED tests/asks/test_decision_matching.py::test_a_label_only_in_a_competitors_options_list_and_a_reply_fitting_both_is_several_fit
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301: Yes, move the priority block to the top-question0-True]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[see 1301.-x issue-1301/y-True]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-see abc_1301 only-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[abc_1301-issue-1301/tests-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[\uff11\uff13\uff10\uff11-issue-1301/tests-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-\uff11\uff13\uff10\uff11 and issue-1301x-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-payload sha256=3f91301a77e0 here-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[42-item 42 and issue-1301/y-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-issue-13010/y-False]
-FAILED tests/asks/test_decision_matching.py::test_the_owner_words_of_both_live_exchanges_fit_only_their_own_ask
-FAILED tests/asks/test_decision_matching.py::test_relay_target_accepts_only_when_the_named_ask_fits_and_no_other_candidate_does
-FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_several_fit_even_with_an_explicit_target
-FAILED tests/asks/test_decision_matching.py::test_a_closed_competitor_still_counts_because_competitors_are_status_agnostic
-FAILED tests/asks/test_decision_matching.py::test_a_competitor_without_a_code_still_counts
-FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_target_not_fit_when_only_another_candidate_fits
-FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_no_fit_when_no_candidate_fits
-FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_not_open_for_a_closed_or_codeless_named_ask
-FAILED tests/asks/test_decision_matching.py::test_the_explicit_target_is_never_evidence_by_itself
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[yes]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[Yes.]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[ok]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[sure!]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[approved]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[no]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[Yes, approved]
-FAILED tests/asks/test_decision_matching.py::test_words_that_only_start_with_an_affirmation_are_not_bare
-FAILED tests/asks/test_decision_matching.py::test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80
-FAILED tests/asks/test_decision_matching.py::test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix
-================== 33 failed, 115 passed, 1 warning in 2.67s ===================
-
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md
new file mode 100644
index 000000000..0b1e1c189
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md
@@ -0,0 +1,30 @@
+# T2 contracts: who writes, reshapes and reads a relay (issue 1628)
+
+Line numbers are in the checkout at the end of Task 2 (`src/superclaude/cli/...`). A relay line names a question; the fit of the owner's words is judged against the ledger row, never against transcript text.
+
+## Producers
+
+| Producer | Where | What it writes |
+|---|---|---|
+| `format_body(row, code)` | `asks/relay.py:424` | The relay body: id line `[ASK-RELAY] <ask id>` (line 435), the `Kind:` line with `Code: <q-code>` when a code exists (436-437), an optional `File:` line, a blank line, the question word for word, numbered options, `Quality:`, `Repair of:` and the copy note. |
+| the relay send call | `asks/relay.py:617` (`format_body(stored, decision_ingest.asked_code(stored, sources))`), `orca_send` at `asks/relay.py:458` | Sends that body as one status message to the Run's coordinator with the free-text sender `ask-relay` (line 472), so any peer can send the same text: the relay line is a name, never proof of who spoke. |
+| the host transcript writer (Claude Code, not in this repository) | `~/.claude/projects/<folder>/<session id>.jsonl` | Writes the delivered message as a `tool_result` of the coordinator's check call (the string form packs several messages separated by `\n---`, the block form is a list of `text` blocks), writes the coordinator's own replies as `assistant` records with `text` blocks, and writes the owner's typed words, the Orca notice and `<task-notification>` as `user` records with string content. |
+
+## Transformers
+
+| Transformer | Where | What it does |
+|---|---|---|
+| `_relays_before` (reader) | `asks/decision_commands.py:687` | One forward pass over the validated transcript: byte filter, 4 MiB line skip, window bounds, boundary scan, relay extraction, uuid-exactly-once check. Returns a `RelayWindow`. |
+| `_walk`, `_Window.take`, `_relay_lines`, `_relay_texts`, `_is_summary` | `asks/decision_commands.py` (776 and above) | Skip sidechain and other-session records; cut the window at a person's typed record or a summary; read only `tool_result` content and assistant `text` blocks; apply the relay grammar outside code fences and `>` quotes; drop a relay with a wrong `Code:` or (tool_result only) a question that is not a contiguous run of its region. |
+| `parse_option_labels`, `ask_labels`, `words_fit`, `is_bare_affirmation`, `relay_target` | `asks/decision_match.py:242-363` | Pure rule over the ledger row: option labels from `options` or the flattened question, whole-token numbers of 3 or more digits, R2 to R8 and the candidate list. |
+| `dm.refuse_machine_record`, `dm.MACHINE_PREFIXES` | `asks/decision_match.py:32-38, 109` | The one machine-text test; `<task-notification>` is a member since Task 1. |
+
+## Consumers
+
+| Consumer | Where | How it reads the relay or the machine text |
+|---|---|---|
+| `_answer` (the no-code branch) | `asks/decision_commands.py` (the gate that Task 3 replaces) | Calls `_relays_before` and `dm.relay_target` after `_owner_record`; the stored closing line is unchanged. |
+| `_answer` machine check | `asks/decision_commands.py:930, 952` | `_is_human_reply` and `dm.refuse_machine_record`: a `<task-notification>` record is refused `machine_record` as the owner's record. |
+| `_settle` (tick path) | `asks/decision_ingest.py:586` (calls at 635, 645, 661) | `_is_human_reply` is true for a `<task-notification>` record (the sweep tuple is unchanged), `refuse_machine_record` is now true: it flags `machine_record` for its candidates, never closes, and does not advance the candidate boundary. |
+| sweep detector | `sweep/asks.py:108, 497, 578, 684, 722, 765` and `asks/decision_ingest.py:764, 856, 876` | `_is_human_reply` with the sweep tuple `sweep/asks.py:39-46`, unchanged: a `<task-notification>` record still counts as a typed reply there (specification, "Out of scope"). |
+| the Decide harvester | `review/decide/eval/harvest.py:255, 427` | Its own private prefix tuple; not read from `dm`. Unchanged. |

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T22:03:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1628
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1628
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Q2b ran on the Grep/Read floor: the new reader is called by no code yet (Task 3 wires it into the answer path); the dependents of the prefix tuple and of the human-reply check (the sweep detector, the tick path _settle, the Decide harvester) are listed in ./artifacts/t2-contracts.md and none of them is edited.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index 6235799a5..7af77da70 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -1850,53 +1850,61 @@ def test_a_relay_only_in_a_notice_record_is_not_counted(world):
     assert window.candidates == []
 
 
-def test_sidechain_records_are_skipped_as_source_as_shown_record_and_as_boundary(world):
-    """Mutant: ignore ``isSidechain`` (a sidechain relay would count and a sidechain line cut)."""
+@pytest.mark.parametrize("skipped", ["sidechain", "other_session"])
+def test_sidechain_and_other_session_records_are_skipped_in_all_three_roles(
+    world, skipped
+):
+    """Three roles, each proved alone. Mutant: ignore ``isSidechain`` / the ``sessionId`` check in
+    the reader's walk; every case below then fails (a relay counts, a typed line cuts the window,
+    a verbatim text from the skipped record satisfies the shown-question check)."""
     world, tx = reader_world(world)
-    question = "Question 1?"
-    window = window_of(
+    skip = getattr(tx, skipped)
+    rows = {r.ask_id: r for r in world.folded().rows}
+    # relay source: the only relay is in a skipped record after the boundary
+    source = window_of(
         world,
         [
-            tx.sidechain(tx.result(relay_msg(1))),
             tx.person("boundary", "b-1"),
-            tx.says(relay_msg(2)),
-            tx.sidechain(tx.person("a sidechain typed line")),  # not a boundary
-            tx.sidechain(
-                tx.says(f"{ask_id(2)} {question} Question 2?")
-            ),  # not the shown record
+            skip(tx.result(relay_msg(1))),
             tx.person("the reply", "owner-1"),
         ],
     )
-    assert ids_of(window) == [ask_id(2)]
-    assert window.window_start_uuid == "b-1"
-    rows = {r.ask_id: r for r in world.folded().rows}
-    assert (
-        window.question_shown(rows[ask_id(2)]) is True
-    )  # the real assistant relay shows it
-
-
-def test_records_of_another_session_are_skipped_the_same_three_ways(world):
-    """Mutant: ignore the ``sessionId`` of window records."""
-    world, tx = reader_world(world)
-    window = window_of(
+    assert (source.outcome, source.candidates) == ("no_relay_evidence", [])
+    # boundary: a skipped typed record does not cut the window that holds a real relay
+    kept = window_of(
         world,
         [
-            tx.other_session(tx.result(relay_msg(1))),
             tx.person("boundary", "b-1"),
-            tx.says(relay_msg(2)),
-            tx.other_session(tx.person("a typed line of another session")),
-            tx.other_session(tx.says("a later assistant text of another session")),
+            tx.result(relay_msg(1)),
+            skip(tx.person("a typed line of the skipped record")),
             tx.person("the reply", "owner-1"),
         ],
     )
-    assert ids_of(window) == [ask_id(2)]
-    rows = {r.ask_id: r for r in world.folded().rows}
-    assert window.question_shown(rows[ask_id(2)]) is True
-    only_other = window_of(
+    assert (ids_of(kept), kept.window_start_uuid) == ([ask_id(1)], "b-1")
+    # the record that showed the question: the real text paraphrases it, the skipped text quotes
+    # it word for word with the ask id, and only the real one counts
+    shown = window_of(
+        world,
+        [
+            tx.person("boundary", "b-1"),
+            tx.says(relay_msg(2, "A paraphrase that is not the stored question.")),
+            skip(tx.says(relay_msg(2))),
+            tx.person("the reply", "owner-1"),
+        ],
+    )
+    assert ids_of(shown) == [ask_id(2)]
+    assert shown.question_shown(rows[ask_id(2)]) is False
+    # and a skipped assistant text does not hide a real verbatim one
+    real = window_of(
         world,
-        [tx.other_session(tx.result(relay_msg(1))), tx.person("the reply", "owner-1")],
+        [
+            tx.person("boundary", "b-1"),
+            tx.says(relay_msg(2)),
+            skip(tx.says("a later paraphrase of the skipped record")),
+            tx.person("the reply", "owner-1"),
+        ],
     )
-    assert (only_other.outcome, only_other.candidates) == ("no_relay_evidence", [])
+    assert real.question_shown(rows[ask_id(2)]) is True
 
 
 def test_a_relay_in_a_fence_a_quote_tool_input_thinking_or_off_the_line_start_is_not_counted(
@@ -2102,5 +2110,13 @@ def test_the_reader_refuses_a_symlink_and_a_non_regular_file(world, tmp_path):
     with pytest.raises(dc._Stop) as stop:
         dc._relays_before(link, "owner-1", COORD_SESSION, rows)
     assert stop.value.reason == "not_coordinator_transcript"
-    with pytest.raises(dc._Stop):
-        dc._relays_before(path.parent, "owner-1", COORD_SESSION, rows)
+    folder = (
+        path.parent / "folder.jsonl"
+    )  # the suffix passes, so the regular-file check decides
+    folder.mkdir()
+    with pytest.raises(dc._Stop) as stop:
+        dc._relays_before(folder, "owner-1", COORD_SESSION, rows)
+    assert (stop.value.reason, stop.value.detail) == (
+        "not_coordinator_transcript",
+        "not a regular file",
+    )
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
deleted file mode 100644
index c7e5c9a4b..000000000
--- a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
+++ /dev/null
@@ -1,86 +0,0 @@
-## Task 1 tests on the base code (before the change), 2026-12-22T22:06:20Z
-$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/asks/test_decision_matching.py -q --no-header -p no:cacheprovider --maxfail=100
-    result = decide("yes but not now", SHIP, SHIP, shown=True)
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/asks/test_decision_matching.py:1355: in decide
-    return dm.relay_target(words, named, relayed(*asks), shown_verbatim=shown)
-           ^^^^^^^^^^^^^^^
-E   AttributeError: module 'superclaude.cli.asks.decision_match' has no attribute 'relay_target'
-_ test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80 _
-tests/asks/test_decision_matching.py:1519: in test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80
-    result = decide("something else entirely", SHIP, SHIP, MOVE)
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/asks/test_decision_matching.py:1355: in decide
-    return dm.relay_target(words, named, relayed(*asks), shown_verbatim=shown)
-           ^^^^^^^^^^^^^^^
-E   AttributeError: module 'superclaude.cli.asks.decision_match' has no attribute 'relay_target'
-______ test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix _______
-tests/asks/test_decision_matching.py:1528: in test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix
-    assert "<task-notification>" in dm.MACHINE_PREFIXES
-E   AssertionError: assert '<task-notification>' in ('<system-reminder>', '<command-', '<local-command', 'Stop hook feedback', '[Request interrupted', 'Caveat:', ...)
-E    +  where ('<system-reminder>', '<command-', '<local-command', 'Stop hook feedback', '[Request interrupted', 'Caveat:', ...) = dm.MACHINE_PREFIXES
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:93
-  /home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1628/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1628
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-=========================== short test summary info ============================
-FAILED tests/asks/test_decision_matching.py::test_the_label_parser_reads_the_flattened_question_of_q_8f5f00
-FAILED tests/asks/test_decision_matching.py::test_the_label_parser_gives_no_label_without_an_options_block_or_without_a_colon
-FAILED tests/asks/test_decision_matching.py::test_the_label_parser_drops_short_labels_and_affirmation_words
-FAILED tests/asks/test_decision_matching.py::test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used
-FAILED tests/asks/test_decision_matching.py::test_a_label_only_in_a_competitors_options_list_and_a_reply_fitting_both_is_several_fit
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301: Yes, move the priority block to the top-question0-True]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[see 1301.-x issue-1301/y-True]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-see abc_1301 only-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[abc_1301-issue-1301/tests-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[\uff11\uff13\uff10\uff11-issue-1301/tests-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-\uff11\uff13\uff10\uff11 and issue-1301x-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-payload sha256=3f91301a77e0 here-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[42-item 42 and issue-1301/y-False]
-FAILED tests/asks/test_decision_matching.py::test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits[1301-issue-13010/y-False]
-FAILED tests/asks/test_decision_matching.py::test_the_owner_words_of_both_live_exchanges_fit_only_their_own_ask
-FAILED tests/asks/test_decision_matching.py::test_relay_target_accepts_only_when_the_named_ask_fits_and_no_other_candidate_does
-FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_several_fit_even_with_an_explicit_target
-FAILED tests/asks/test_decision_matching.py::test_a_closed_competitor_still_counts_because_competitors_are_status_agnostic
-FAILED tests/asks/test_decision_matching.py::test_a_competitor_without_a_code_still_counts
-FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_target_not_fit_when_only_another_candidate_fits
-FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_no_fit_when_no_candidate_fits
-FAILED tests/asks/test_decision_matching.py::test_relay_target_refuses_not_open_for_a_closed_or_codeless_named_ask
-FAILED tests/asks/test_decision_matching.py::test_the_explicit_target_is_never_evidence_by_itself
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[yes]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[Yes.]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[ok]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[sure!]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[approved]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[no]
-FAILED tests/asks/test_decision_matching.py::test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim[Yes, approved]
-FAILED tests/asks/test_decision_matching.py::test_words_that_only_start_with_an_affirmation_are_not_bare
-FAILED tests/asks/test_decision_matching.py::test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80
-FAILED tests/asks/test_decision_matching.py::test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix
-================== 33 failed, 115 passed, 1 warning in 2.67s ===================
-
-## Task 2 reader tests on the base code (before the change; decision_commands.py has no _relays_before yet), 2026-12-22T22:13:25Z
-$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/asks/test_decision_matching.py -q --no-header -p no:cacheprovider --maxfail=100
-FAILED tests/asks/test_decision_matching.py::test_a_window_of_222_filler_records_after_a_summary_boundary_yields_the_relay
-FAILED tests/asks/test_decision_matching.py::test_the_line_bound_counts_the_window_not_the_file
-FAILED tests/asks/test_decision_matching.py::test_the_byte_bound_is_one_byte_exact_and_never_truncates
-FAILED tests/asks/test_decision_matching.py::test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do
-FAILED tests/asks/test_decision_matching.py::test_the_boundary_scan_calls_both_the_human_check_and_the_machine_check
-FAILED tests/asks/test_decision_matching.py::test_a_relay_only_in_a_notice_record_is_not_counted
-FAILED tests/asks/test_decision_matching.py::test_sidechain_records_are_skipped_as_source_as_shown_record_and_as_boundary
-FAILED tests/asks/test_decision_matching.py::test_records_of_another_session_are_skipped_the_same_three_ways
-FAILED tests/asks/test_decision_matching.py::test_a_relay_in_a_fence_a_quote_tool_input_thinking_or_off_the_line_start_is_not_counted
-FAILED tests/asks/test_decision_matching.py::test_a_relay_with_a_wrong_code_or_a_stale_question_is_dropped_and_listed
-FAILED tests/asks/test_decision_matching.py::test_the_question_is_checked_as_a_contiguous_run_inside_a_packed_tool_result
-FAILED tests/asks/test_decision_matching.py::test_an_assistant_text_relay_is_never_checked_against_its_question
-FAILED tests/asks/test_decision_matching.py::test_distinct_ids_are_capped_at_32_and_the_same_id_twice_counts_once
-FAILED tests/asks/test_decision_matching.py::test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code
-FAILED tests/asks/test_decision_matching.py::test_a_relayed_id_that_is_not_in_the_ledger_is_listed_as_unresolved
-FAILED tests/asks/test_decision_matching.py::test_the_last_assistant_text_decides_whether_the_question_was_shown
-FAILED tests/asks/test_decision_matching.py::test_the_owner_uuid_must_be_met_exactly_once_as_a_uuid_field
-FAILED tests/asks/test_decision_matching.py::test_an_owner_record_with_no_marker_and_a_later_paraphrase_are_both_parsed
-FAILED tests/asks/test_decision_matching.py::test_the_reader_refuses_a_symlink_and_a_non_regular_file
-================== 19 failed, 149 passed, 1 warning in 2.99s ===================
-
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md
deleted file mode 100644
index 1e525a59e..000000000
--- a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md
+++ /dev/null
@@ -1,30 +0,0 @@
-# T2 contracts: who writes, reshapes and reads a relay (issue 1628)
-
-Line numbers are in the checkout at the end of Task 2 (`src/superclaude/cli/...`). A relay line names a question; the fit of the owner's words is judged against the ledger row, never against transcript text.
-
-## Producers
-
-| Producer | Where | What it writes |
-|---|---|---|
-| `format_body(row, code)` | `asks/relay.py:424` | The relay body: id line `[ASK-RELAY] <ask id>` (line 435), the `Kind:` line with `Code: <q-code>` when a code exists (436-437), an optional `File:` line, a blank line, the question word for word, numbered options, `Quality:`, `Repair of:` and the copy note. |
-| the relay send call | `asks/relay.py:617` (`format_body(stored, decision_ingest.asked_code(stored, sources))`), `orca_send` at `asks/relay.py:458` | Sends that body as one status message to the Run's coordinator with the free-text sender `ask-relay` (line 471), so any peer can send the same text: the relay line is a name, never proof of who spoke. |
-| the host transcript writer (Claude Code, not in this repository) | `~/.claude/projects/<folder>/<session id>.jsonl` | Writes the delivered message as a `tool_result` of the coordinator's check call (the string form packs several messages separated by `\n---`, the block form is a list of `text` blocks), writes the coordinator's own replies as `assistant` records with `text` blocks, and writes the owner's typed words, the Orca notice and `<task-notification>` as `user` records with string content. |
-
-## Transformers
-
-| Transformer | Where | What it does |
-|---|---|---|
-| `_relays_before` (reader) | `asks/decision_commands.py:687` | One forward pass over the validated transcript: byte filter, 4 MiB line skip, window bounds, boundary scan, relay extraction, uuid-exactly-once check. Returns a `RelayWindow`. |
-| `_walk`, `_Window.take`, `_relay_lines`, `_relay_texts`, `_is_summary` | `asks/decision_commands.py` (776 and above) | Skip sidechain and other-session records; cut the window at a person's typed record or a summary; read only `tool_result` content and assistant `text` blocks; apply the relay grammar outside code fences and `>` quotes; drop a relay with a wrong `Code:` or (tool_result only) a question that is not a contiguous run of its region. |
-| `parse_option_labels`, `ask_labels`, `words_fit`, `is_bare_affirmation`, `relay_target` | `asks/decision_match.py:242-363` | Pure rule over the ledger row: option labels from `options` or the flattened question, whole-token numbers of 3 or more digits, R2 to R8 and the candidate list. |
-| `dm.refuse_machine_record`, `dm.MACHINE_PREFIXES` | `asks/decision_match.py:32-38, 109` | The one machine-text test; `<task-notification>` is a member since Task 1. |
-
-## Consumers
-
-| Consumer | Where | How it reads the relay or the machine text |
-|---|---|---|
-| `_answer` (the no-code branch) | `asks/decision_commands.py` (the gate that Task 3 replaces) | Calls `_relays_before` and `dm.relay_target` after `_owner_record`; the stored closing line is unchanged. |
-| `_answer` machine check | `asks/decision_commands.py:930, 952` | `_is_human_reply` and `dm.refuse_machine_record`: a `<task-notification>` record is refused `machine_record` as the owner's record. |
-| `_settle` (tick path) | `asks/decision_ingest.py:586` (calls at 635, 645, 661) | `_is_human_reply` is true for a `<task-notification>` record (the sweep tuple is unchanged), `refuse_machine_record` is now true: it flags `machine_record` for its candidates, never closes, and does not advance the candidate boundary. |
-| sweep detector | `sweep/asks.py:108, 497, 578, 684, 722, 765` and `asks/decision_ingest.py:764, 856, 876` | `_is_human_reply` with the sweep tuple `sweep/asks.py:39-46`, unchanged: a `<task-notification>` record still counts as a typed reply there (specification, "Out of scope"). |
-| the Decide harvester | `review/decide/eval/harvest.py:255, 427` | Its own private prefix tuple; not read from `dm`. Unchanged. |

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC2 at=tests/asks/test_decision_matching.py:1853 anchor="a sidechain assistant record that quotes the question does not satisfy the verbatim-shown condition" chk=y,n,n,n family=sidechain-test-nondiscriminating fix=put the sidechain relay after the boundary and make it the only source in one case; in another, let the real assistant text paraphrase and the sidechain text quote the question and the ask id, then assert question_shown is False covers="sidechain records are skipped as relay source, as the verbatim-shown record and as boundary" first=A1 origin=new: The test passes even with the sidechain skip removed for relay source and for the shown record. The sidechain relay comes before the person boundary b-1, so the boundary reset discards it either way. The sidechain assistant text contains the ask id and the question, and the real assistant relay already shows that question. Only the boundary skip is proven.
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md:10 anchor=src/superclaude/cli/asks/relay.py:472 chk=n,y,n,n family=contract-citation fix=change "(line 471)" to "(line 472)" first=A1 origin=new: The contract says the free-text sender `ask-relay` is at relay.py line 471. The literal "ask-relay" is on line 472.
Saved-probe re-check hit locations (may be empty): tests/asks/test_decision_matching.py:1853-1857 (the parametrised sidechain and other-session test); .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md:10 (relay.py line 472)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
