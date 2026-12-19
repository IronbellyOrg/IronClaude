b1dfea6bc64af6ad4be95785e1a3ac7a7055c054
Review one task for spec compliance.

Task brief: ## Task 6: Build the matching module: machine markers, bound codes, short codes

Depends on: Task 1, Task 5

Create `src/superclaude/cli/asks/decision_match.py` following requirements sections 7.3 and 7.5. Define one machine-marker constant: the existing `MACHINE_PREFIXES` plus `[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]` and the Orca notice header shape `You have N (new) orchestration message(s)` (exact text UNVERIFIED: copy it from a live record when one can be read, else keep the pattern and label the test fixture); `refuse_machine_record(text, ask)` refuses a record that starts with a member, contains `[ASK-RELAY]` or `[SWEEP-CHANGE]` anywhere, or holds the ask's stored question text or full ask id outside a bound span. Add `bind_codes(record_text, open_asks)` (a code is bound when it starts a line or is followed by `:`, `=` or ` -`; the span runs to the next bound code or the end; empty spans, nudges and spans ending in `?` give a `context_request` result that never closes; codes listed together before one shared span each close with `shared_span`; a code inside a quoted `>` line or a code fence is a mention) and `short_code(ask_id, taken)` (`q-` plus 6 hex of the SHA-256 of the ask id, lengthened to 8 on collision; a code matching two open asks is `ambiguous_code`). Create `tests/asks/test_decision_matching.py`.

Covers: REQ-989003, REQ-989004, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_matching.py -v` passes with the acceptance check L fixtures of requirements section 14.3: `q-ab12cd: which branch?` closes nothing; `q-ab12cd: main. q-cd34ef: skip it` gives two answers with their own spans; `q-ab12cd and q-cd34ef: approved` gives two answers marked `shared_span`; `see q-ab12cd` and `> q-ab12cd: main` give nothing; a collision lengthens to 8 hex; a code matching two open asks refuses.
- A fixture copied from the delivered relay record shape (leading LF, notice header, human origin, typed) is refused as `machine_record`, while `q-ab12cd: use main` in an owner record answers `use main` (automated messages never count as an answer; the matching of an answer to its question is reliable and decided before implementation of the closers).
- A stale `payload_hash` (differs from the `asked` value) is refused and recorded as a `hash_mismatch` result, never as a close.

AC ids (source order): T6.AC1; T6.AC2; T6.AC3
T6.AC1 = `uv run pytest tests/asks/test_decision_matching.py -v` passes with the acceptance check L fixtures of requirements section 14.3: `q-ab12cd: which branch?` closes nothing; `q-ab12cd: main. q-cd34ef: skip it` gives two answers with their own spans; `q-ab12cd and q-cd34ef: approved` gives two answers marked `shared_span`; `see q-ab12cd` and `> q-ab12cd: main` give nothing; a collision lengthens to 8 hex; a code matching two open asks refuses.
T6.AC2 = A fixture copied from the delivered relay record shape (leading LF, notice header, human origin, typed) is refused as `machine_record`, while `q-ab12cd: use main` in an owner record answers `use main` (automated messages never count as an answer; the matching of an answer to its question is reliable and decided before implementation of the closers).
T6.AC3 = A stale `payload_hash` (differs from the `asked` value) is refused and recorded as a `hash_mismatch` result, never as a close.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: b1dfea6bc64af6ad4be95785e1a3ac7a7055c054
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_match.py b/src/superclaude/cli/asks/decision_match.py
new file mode 100644
index 000000000..5513fc25b
--- /dev/null
+++ b/src/superclaude/cli/asks/decision_match.py
@@ -0,0 +1,193 @@
+"""Matching an owner's words to an open ask (issue 989, requirements sections 7.3 and 7.5).
+
+Pure functions over text and ask dicts: no file, no clock, no Orca call. Every closer (the tick's
+selection and flag path, ``asks answer``) imports the one machine-marker constant from here, so
+no closer can accept a record the others refuse.
+
+* ``refuse_machine_record``: a record that is automated text, never an owner's answer;
+* ``bind_codes``: which short code in a record is bound to which words (the answer span);
+* ``short_code``: the ``q-`` code of an ask, lengthened when it collides;
+* ``check_hash``: a stale ``payload_hash`` never closes.
+
+An ask is a dict with at least ``ask_id``, ``question``, ``code`` and ``payload_hash`` (an
+``asked`` event or a fold row). An ask id or a code names a question; it never proves who
+spoke.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import re
+from dataclasses import dataclass, replace
+from typing import Any
+
+from superclaude.cli.sweep.asks import MACHINE_PREFIXES as _DETECTOR_PREFIXES
+from superclaude.cli.sweep.asks import NUDGES
+
+# One constant of machine markers: the detector's six injected prefixes plus the three texts this
+# system sends itself. A record whose stripped text starts with a member is automated.
+MACHINE_PREFIXES: tuple[str, ...] = (
+    *_DETECTOR_PREFIXES,
+    "[ASK-RELAY]",
+    "[SWEEP-CHANGE]",
+    "[COORD-TYPED]",
+)
+# The notice Orca types into a terminal. Verified against a live coordinator transcript on
+# 2026-12-18: "\nYou have 3 orchestration messages. Run `orca orchestration check ...`" and
+# "\nYou have 1 new orchestration message after delivery ...". The host records it as a human
+# typed record, so only the text separates it from a person.
+NOTICE_HEADER = re.compile(r"You have \d+ (?:new )?orchestration messages?\b")
+# A relay can arrive wrapped inside an Orca notice, so these refuse wherever they appear.
+ANYWHERE_MARKERS: tuple[str, ...] = ("[ASK-RELAY]", "[SWEEP-CHANGE]")
+
+MACHINE_RECORD = "machine_record"
+HASH_MISMATCH = "hash_mismatch"
+AMBIGUOUS_CODE = "ambiguous_code"
+CONTEXT_REQUEST = "context_request"
+ANSWER = "answer"
+
+_CODE = re.compile(r"(?<![\w-])q-[0-9a-f]{6,8}(?![\w-])")
+_DELIMITER = re.compile(r"[ \t]*(?:[:=]|-)")
+_BOUND_AFTER = re.compile(r"[ \t]*[:=]|[ \t]+-")
+_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
+# Words that may join codes listed together before one shared span.
+_CONNECTORS = re.compile(r"(?:[\s,&+/]|and\b|plus\b)*", re.IGNORECASE)
+
+
+@dataclass(frozen=True)
+class Binding:
+    """One bound code of a record and what it means.
+
+    ``result`` is ``answer`` (``answer`` holds the span, ``ask_id`` the ask), ``context_request``
+    (an empty span, a nudge or a span ending in ``?``: never an answer), ``ambiguous_code`` (the
+    code matches two open asks: ``candidates`` lists them, ``ask_id`` is None) or
+    ``hash_mismatch`` (see ``check_hash``). ``answer`` always holds the verbatim span so a flag
+    can quote it.
+    """
+
+    code: str
+    ask_id: str | None
+    result: str
+    answer: str = ""
+    shared_span: bool = False
+    candidates: tuple[str, ...] = ()
+
+
+# ------------------------------------------------------------ machine records
+
+
+def short_code(ask_id: str, taken: set[str]) -> str:
+    """``q-`` plus 6 hex of the SHA-256 of the ask id; 8 hex when that code is already taken."""
+    digest = hashlib.sha256(ask_id.encode("utf-8")).hexdigest()
+    code = f"q-{digest[:6]}"
+    return f"q-{digest[:8]}" if code in taken else code
+
+
+def _bound_tokens(text: str) -> list[tuple[int, int, str]]:
+    """``(start, end, code)`` of each bound code outside quoted lines and code fences."""
+    found: list[tuple[int, int, str]] = []
+    in_fence = False
+    pos = 0
+    for line in text.splitlines(keepends=True):
+        start, pos = pos, pos + len(line)
+        if _FENCE.match(line):
+            in_fence = not in_fence
+            continue
+        if in_fence or line.lstrip().startswith(">"):
+            continue
+        for m in _CODE.finditer(line):
+            starts_line = not line[: m.start()].strip()
+            if starts_line or _BOUND_AFTER.match(line, m.end()):
+                found.append((start + m.start(), start + m.end(), m.group()))
+    return found
+
+
+def refuse_machine_record(text: str, ask: dict[str, Any] | None = None) -> str | None:
+    """``machine_record`` when ``text`` is automated text, else None.
+
+    Refused: a stripped text starting with a member of ``MACHINE_PREFIXES`` or an Orca notice
+    header; a text containing ``[ASK-RELAY]`` or ``[SWEEP-CHANGE]`` anywhere; and, when ``ask``
+    is given, a text holding the ask's stored question or full ask id outside a bound span (the
+    part before the first bound code). A bound span may quote them.
+    """
+    stripped = text.strip()
+    if stripped.startswith(MACHINE_PREFIXES) or NOTICE_HEADER.match(stripped):
+        return MACHINE_RECORD
+    if any(marker in text for marker in ANYWHERE_MARKERS):
+        return MACHINE_RECORD
+    if ask:
+        tokens = _bound_tokens(text)
+        outside = text[: tokens[0][0]] if tokens else text
+        question = str(ask.get("question") or "").strip()
+        ask_id = str(ask.get("ask_id") or "")
+        if (question and question in outside) or (ask_id and ask_id in outside):
+            return MACHINE_RECORD
+    return None
+
+
+# ------------------------------------------------------------------- binding
+
+
+def _is_context_request(span: str) -> bool:
+    return not span or span.endswith("?") or span.lower().rstrip(".!") in NUDGES
+
+
+def bind_codes(record_text: str, open_asks: list[dict[str, Any]]) -> list[Binding]:
+    """The bound codes of a record that belong to ``open_asks``, in record order.
+
+    A code is bound when it starts a line or is followed by ``:``, ``=`` or `` -``; its answer
+    span runs to the next bound code or the end of the record. A code in a quoted (``>``) line
+    or a code fence, or one not bound, is a mention and gives nothing. Codes listed together
+    before one span (only connectors between them) each get that span with ``shared_span``. A
+    code of no open ask delimits spans but gives no binding. Machine records are the caller's
+    to refuse first (``refuse_machine_record``).
+    """
+    tokens = _bound_tokens(record_text)
+    by_code: dict[str, list[str]] = {}
+    for ask in open_asks:
+        by_code.setdefault(str(ask.get("code")), []).append(str(ask["ask_id"]))
+
+    spans: list[str] = []
+    delimited: list[
+        bool
+    ] = []  # a code that has its own delimiter owns its span, empty or not
+    for i, (_, end, _) in enumerate(tokens):
+        stop = tokens[i + 1][0] if i + 1 < len(tokens) else len(record_text)
+        delimiter = _DELIMITER.match(record_text, end)
+        begin = min(delimiter.end() if delimiter else end, stop)
+        spans.append(record_text[begin:stop].strip())
+        delimited.append(delimiter is not None)
+
+    out: list[Binding] = []
+    group: list[str] = []  # codes waiting for the next real span
+    for i, ((_, _, code), span) in enumerate(zip(tokens, spans)):
+        group.append(code)
+        if i < len(tokens) - 1 and not delimited[i] and _CONNECTORS.fullmatch(span):
+            continue
+        shared = len(group) > 1
+        for member in group:
+            ids = by_code.get(member, [])
+            if not ids:
+                continue
+            if len(ids) > 1:
+                out.append(
+                    Binding(member, None, AMBIGUOUS_CODE, span, shared, tuple(ids))
+                )
+                continue
+            result = CONTEXT_REQUEST if _is_context_request(span) else ANSWER
+            out.append(Binding(member, ids[0], result, span, shared))
+        group = []
+    return out
+
+
+def check_hash(
+    binding: Binding, ask: dict[str, Any], payload_hash: str | None
+) -> Binding:
+    """``binding`` as a ``hash_mismatch`` result when the answer points at a stale question.
+
+    ``payload_hash`` is the hash the answer cites; ``ask`` holds the ``asked`` value. A mismatch
+    never closes: the writer records a ``flagged hash_mismatch`` with the verbatim words.
+    """
+    if binding.result == ANSWER and payload_hash != ask.get("payload_hash"):
+        return replace(binding, result=HASH_MISMATCH)
+    return binding
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
new file mode 100644
index 000000000..9671ce38a
--- /dev/null
+++ b/tests/asks/test_decision_matching.py
@@ -0,0 +1,294 @@
+"""Matching an owner's words to an open ask (issue 989): machine markers, bound codes, codes.
+
+Acceptance check L of the requirements (section 14.3) and the machine-record half of check K.
+"""
+
+from __future__ import annotations
+
+import hashlib
+
+import pytest
+
+from superclaude.cli.asks import decision_match as dm
+from superclaude.cli.asks.decision_match import (
+    Binding,
+    bind_codes,
+    check_hash,
+    refuse_machine_record,
+    short_code,
+)
+from superclaude.cli.asks.relay import format_body
+from superclaude.cli.asks.store import payload_hash
+from superclaude.cli.sweep import asks as detector
+
+ID_A = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
+ID_B = "ask1:6f1c2d40:rec:11112222-3333-4444-5555-666677778888#0"
+QUESTION_A = "Which branch should the fix go to?"
+ASK_A = {
+    "ask_id": ID_A,
+    "code": "q-ab12cd",
+    "question": QUESTION_A,
+    "payload_hash": payload_hash(
+        {"kind": "marker", "question": QUESTION_A, "options": []}
+    ),
+}
+ASK_B = {
+    "ask_id": ID_B,
+    "code": "q-cd34ef",
+    "question": "Skip the flaky test?",
+    "payload_hash": "b" * 64,
+}
+OPEN = [ASK_A, ASK_B]
+
+
+def answers(
+    text: str, asks: list[dict] | None = None
+) -> list[tuple[str, str, str, bool]]:
+    return [
+        (b.ask_id or "", b.result, b.answer, b.shared_span)
+        for b in bind_codes(text, OPEN if asks is None else asks)
+    ]
+
+
+# ------------------------------------------------------ bound codes (check L)
+
+
+def test_a_code_with_a_question_for_a_span_closes_nothing() -> None:
+    assert answers("q-ab12cd: which branch?") == [
+        (ID_A, "context_request", "which branch?", False)
+    ]
+
+
+def test_two_codes_in_one_record_give_two_answers_with_their_own_spans() -> None:
+    assert answers("q-ab12cd: main. q-cd34ef: skip it") == [
+        (ID_A, "answer", "main.", False),
+        (ID_B, "answer", "skip it", False),
+    ]
+
+
+def test_codes_listed_together_share_one_span() -> None:
+    assert answers("q-ab12cd and q-cd34ef: approved") == [
+        (ID_A, "answer", "approved", True),
+        (ID_B, "answer", "approved", True),
+    ]
+    assert answers("q-ab12cd, q-cd34ef: approved") == [
+        (ID_A, "answer", "approved", True),
+        (ID_B, "answer", "approved", True),
+    ]
+
+
+def test_a_mention_gives_nothing() -> None:
+    assert answers("see q-ab12cd") == []
+    assert answers("> q-ab12cd: main") == []
+    assert answers("```\nq-ab12cd: main\n```") == []
+    assert answers("~~~\nq-ab12cd: main\n~~~\nno code here") == []
+
+
+def test_a_bound_code_after_a_fence_still_binds() -> None:
+    text = "```\nq-ab12cd: inside\n```\nq-cd34ef: outside"
+    assert answers(text) == [(ID_B, "answer", "outside", False)]
+
+
+@pytest.mark.parametrize(
+    ("text", "span"),
+    [
+        ("q-ab12cd = main", "main"),
+        ("q-ab12cd - main", "main"),
+        ("q-ab12cd main", "main"),
+        ("first line\nq-ab12cd: main\nand more", "main\nand more"),
+        ("  q-ab12cd:   use main  ", "use main"),
+    ],
+)
+def test_the_binding_forms_and_the_span_to_the_end(text: str, span: str) -> None:
+    assert answers(text) == [(ID_A, "answer", span, False)]
+
+
+@pytest.mark.parametrize(
+    "text",
+    ["q-ab12cd", "q-ab12cd:", "q-ab12cd: continue", "q-ab12cd: Go on.", "q-ab12cd: ?"],
+)
+def test_an_empty_span_and_a_nudge_are_a_context_request(text: str) -> None:
+    (only,) = bind_codes(text, OPEN)
+    assert only.result == "context_request"
+
+
+def test_codes_listed_together_with_no_span_are_a_context_request() -> None:
+    results = [b.result for b in bind_codes("q-ab12cd and q-cd34ef:", OPEN)]
+    assert results == ["context_request", "context_request"]
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "q-ab12cd:\nq-cd34ef: main",
+        "q-ab12cd: q-cd34ef: main",
+        "q-ab12cd =\nq-cd34ef: main",
+    ],
+)
+def test_a_code_with_its_own_delimiter_and_no_words_is_not_given_the_next_span(
+    text: str,
+) -> None:
+    # Review F1.1: an empty span is a context request and never joins a shared group.
+    first, second = bind_codes(text, OPEN)
+    assert (first.ask_id, first.result, first.answer, first.shared_span) == (
+        ID_A,
+        "context_request",
+        "",
+        False,
+    )
+    assert (second.ask_id, second.result, second.answer, second.shared_span) == (
+        ID_B,
+        "answer",
+        "main",
+        False,
+    )
+
+
+def test_an_unbound_second_code_is_part_of_the_first_span() -> None:
+    assert answers("q-ab12cd and q-cd34ef") == [(ID_A, "answer", "and q-cd34ef", False)]
+
+
+def test_a_code_of_no_open_ask_ends_the_span_but_gives_no_binding() -> None:
+    assert answers("q-ab12cd: main q-ffffff: other") == [
+        (ID_A, "answer", "main", False)
+    ]
+    assert answers("q-ffffff: main") == []
+
+
+def test_a_code_matching_two_open_asks_is_ambiguous() -> None:
+    twin = {**ASK_B, "code": "q-ab12cd"}
+    (only,) = bind_codes("q-ab12cd: main", [ASK_A, twin])
+    assert only.result == "ambiguous_code"
+    assert only.ask_id is None
+    assert only.candidates == (ID_A, ID_B)
+    assert only.answer == "main"
+
+
+def test_a_code_inside_a_longer_word_is_not_a_code() -> None:
+    assert answers("q-ab12cdef: main") == []
+    assert answers("xq-ab12cd: main") == []
+
+
+# --------------------------------------------------------------- short code
+
+
+def test_short_code_is_q_plus_six_hex_of_the_ask_id_hash() -> None:
+    digest = hashlib.sha256(ID_A.encode("utf-8")).hexdigest()
+    assert short_code(ID_A, set()) == f"q-{digest[:6]}"
+    assert short_code(ID_A, {"q-000000"}) == f"q-{digest[:6]}"
+
+
+def test_a_collision_lengthens_the_code_to_eight_hex() -> None:
+    digest = hashlib.sha256(ID_A.encode("utf-8")).hexdigest()
+    first = short_code(ID_A, set())
+    assert short_code(ID_A, {first}) == f"q-{digest[:8]}"
+    assert short_code(ID_A, {first}).startswith(first)
+
+
+# ------------------------------------------------------------ machine markers
+
+
+def test_the_constant_holds_the_detector_prefixes_and_the_system_markers() -> None:
+    assert set(detector.MACHINE_PREFIXES) <= set(dm.MACHINE_PREFIXES)
+    for marker in ("[ASK-RELAY]", "[SWEEP-CHANGE]", "[COORD-TYPED]"):
+        assert marker in dm.MACHINE_PREFIXES
+
+
+@pytest.mark.parametrize("prefix", dm.MACHINE_PREFIXES)
+def test_a_record_starting_with_a_member_is_refused(prefix: str) -> None:
+    assert (
+        refuse_machine_record(f"  \n{prefix} q-ab12cd: main", ASK_A) == "machine_record"
+    )
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "You have 3 orchestration messages. Run `orca orchestration check --run run_1`.",
+        "\nYou have 1 orchestration message. Run `orca orchestration check`.",
+        "You have 1 new orchestration message after delivery delivery_1, which you have not "
+        "acknowledged.",
+    ],
+)
+def test_an_orca_notice_header_is_refused(text: str) -> None:
+    assert refuse_machine_record(text, ASK_A) == "machine_record"
+
+
+@pytest.mark.parametrize("marker", ["[ASK-RELAY]", "[SWEEP-CHANGE]"])
+def test_a_relay_or_wake_marker_anywhere_is_refused(marker: str) -> None:
+    text = f"thanks, see below\n{marker} x\nq-ab12cd: main"
+    assert refuse_machine_record(text, ASK_A) == "machine_record"
+
+
+def test_a_delivered_relay_record_is_refused_and_an_owner_record_answers() -> None:
+    """Check K: the shape of a delivered relay (leading LF, notice header, human, typed)."""
+    row = {
+        "ask_id": ID_A,
+        "kind": "marker",
+        "row_id": "r1",
+        "first_seen": "2026-12-17T19:10:05Z",
+        "question": QUESTION_A,
+        "options": [],
+    }
+    delivered = {
+        "type": "user",
+        "uuid": "u-relay",
+        "origin": {"kind": "human"},
+        "promptSource": "typed",
+        "turnOrigin": "human",
+        "isMeta": None,
+        "message": {
+            "role": "user",
+            "content": "\nYou have 1 orchestration message. Run `orca orchestration check`.\n\n"
+            + format_body(row),
+        },
+    }
+    text = delivered["message"]["content"]
+    assert detector._is_human_reply(delivered)  # the detector alone cannot tell
+    assert refuse_machine_record(text, ASK_A) == "machine_record"
+    assert refuse_machine_record(format_body(row), ASK_A) == "machine_record"
+
+    owner = "q-ab12cd: use main"
+    assert refuse_machine_record(owner, ASK_A) is None
+    (only,) = bind_codes(owner, OPEN)
+    assert (only.result, only.answer, only.ask_id) == ("answer", "use main", ID_A)
+
+
+def test_the_question_text_or_ask_id_outside_a_bound_span_is_refused() -> None:
+    assert (
+        refuse_machine_record(f"{QUESTION_A}\nq-ab12cd: main", ASK_A)
+        == "machine_record"
+    )
+    assert refuse_machine_record(f"re {ID_A}: main", ASK_A) == "machine_record"
+    assert refuse_machine_record(f"main, for: {QUESTION_A}", ASK_A) == "machine_record"
+
+
+def test_the_question_text_inside_a_bound_span_is_allowed() -> None:
+    text = f"q-ab12cd: you asked {QUESTION_A} and the answer is main"
+    assert refuse_machine_record(text, ASK_A) is None
+
+
+def test_ordinary_owner_words_are_not_refused() -> None:
+    assert refuse_machine_record("main", ASK_A) is None
+    assert refuse_machine_record("q-ab12cd and q-cd34ef: approved", ASK_A) is None
+    assert refuse_machine_record("main", None) is None
+
+
+# ---------------------------------------------------------------- stale hash
+
+
+def test_a_stale_payload_hash_is_a_hash_mismatch_never_an_answer() -> None:
+    (binding,) = bind_codes("q-ab12cd: main", OPEN)
+    assert binding.result == "answer"
+    assert check_hash(binding, ASK_A, ASK_A["payload_hash"]) == binding
+
+    stale = check_hash(binding, ASK_A, "0" * 64)
+    assert isinstance(stale, Binding)
+    assert stale.result == "hash_mismatch"
+    assert stale.answer == "main"  # the verbatim words stay for the flag
+    assert check_hash(binding, ASK_A, None).result == "hash_mismatch"
+
+
+def test_a_hash_check_leaves_a_context_request_alone() -> None:
+    (binding,) = bind_codes("q-ab12cd: which branch?", OPEN)
+    assert check_hash(binding, ASK_A, "0" * 64) == binding
diff --git a/tests/engine/test_import_boundaries.py b/tests/engine/test_import_boundaries.py
index a2342cd66..fda394cbb 100644
--- a/tests/engine/test_import_boundaries.py
+++ b/tests/engine/test_import_boundaries.py
@@ -34,6 +34,7 @@ ASKS_MAY_IMPORT = {
     "superclaude.cli.engine.orca",
     "superclaude.cli.engine.state",
     "superclaude.cli.issue_watch.launch",
+    "superclaude.cli.sweep.asks",  # asks/decision_match.py: the detector's machine prefixes and nudges (issue 989)
     "superclaude.cli.sweep.contract",
     "superclaude.cli.sweep.ledger",
     "superclaude.cli.sweep.probes",


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, rows are leads): decision_match.py imports MACHINE_PREFIXES and NUDGES from superclaude.cli.sweep.asks (Task 5 names them for this use). tests/engine/test_import_boundaries.py lists the outside imports the asks package may take; the diff adds superclaude.cli.sweep.asks to that list because the existing test test_the_ask_package_imports_from_outside_itself_only_what_is_listed fails without it. No other dependent of the changed file is known.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/asks/decision_match.py b/src/superclaude/cli/asks/decision_match.py
index e025f4bb1..5513fc25b 100644
--- a/src/superclaude/cli/asks/decision_match.py
+++ b/src/superclaude/cli/asks/decision_match.py
@@ -148,17 +148,21 @@ def bind_codes(record_text: str, open_asks: list[dict[str, Any]]) -> list[Bindin
         by_code.setdefault(str(ask.get("code")), []).append(str(ask["ask_id"]))
 
     spans: list[str] = []
+    delimited: list[
+        bool
+    ] = []  # a code that has its own delimiter owns its span, empty or not
     for i, (_, end, _) in enumerate(tokens):
         stop = tokens[i + 1][0] if i + 1 < len(tokens) else len(record_text)
         delimiter = _DELIMITER.match(record_text, end)
         begin = min(delimiter.end() if delimiter else end, stop)
         spans.append(record_text[begin:stop].strip())
+        delimited.append(delimiter is not None)
 
     out: list[Binding] = []
     group: list[str] = []  # codes waiting for the next real span
     for i, ((_, _, code), span) in enumerate(zip(tokens, spans)):
         group.append(code)
-        if i < len(tokens) - 1 and _CONNECTORS.fullmatch(span):
+        if i < len(tokens) - 1 and not delimited[i] and _CONNECTORS.fullmatch(span):
             continue
         shared = len(group) > 1
         for member in group:
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index 501364223..9671ce38a 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -117,6 +117,33 @@ def test_codes_listed_together_with_no_span_are_a_context_request() -> None:
     assert results == ["context_request", "context_request"]
 
 
+@pytest.mark.parametrize(
+    "text",
+    [
+        "q-ab12cd:\nq-cd34ef: main",
+        "q-ab12cd: q-cd34ef: main",
+        "q-ab12cd =\nq-cd34ef: main",
+    ],
+)
+def test_a_code_with_its_own_delimiter_and_no_words_is_not_given_the_next_span(
+    text: str,
+) -> None:
+    # Review F1.1: an empty span is a context request and never joins a shared group.
+    first, second = bind_codes(text, OPEN)
+    assert (first.ask_id, first.result, first.answer, first.shared_span) == (
+        ID_A,
+        "context_request",
+        "",
+        False,
+    )
+    assert (second.ask_id, second.result, second.answer, second.shared_span) == (
+        ID_B,
+        "answer",
+        "main",
+        False,
+    )
+
+
 def test_an_unbound_second_code_is_part_of_the_first_span() -> None:
     assert answers("q-ab12cd and q-cd34ef") == [(ID_A, "answer", "and q-cd34ef", False)]
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/asks/decision_match.py:163 anchor=empty spans, nudges and spans ending in `?` give a `context_request` result that never closes chk=n,n,n,y family=empty-span-shared-group fix=only join codes into a shared group when the earlier code has no delimiter after it (no `:`, `=` or ` -` consumed), so `q-ab12cd:` followed by `q-cd34ef: main` gives ab12cd an empty span (context_request); add a test for that record covers=empty spans, nudges and spans ending in `?` give a `context_request` result that never closes first=start origin=new: An explicit-delimiter code with nothing after it still counts as a connector-only span (`_CONNECTORS.fullmatch("")` is true), so the record `q-ab12cd:\nq-cd34ef: main` closes ab12cd with the words "main" and `shared_span`, though the owner gave ab12cd no words.

Saved-probe re-check hit locations (may be empty): 50:_DELIMITER = re.compile(r"[ \t]*(?:[:=]|-)")
53:# Words that may join codes listed together before one shared span.
54:_CONNECTORS = re.compile(r"(?:[\s,&+/]|and\b|plus\b)*", re.IGNORECASE)
72:    shared_span: bool = False
141:    before one span (only connectors between them) each get that span with ``shared_span``. A
151:    delimited: list[
156:        delimiter = _DELIMITER.match(record_text, end)
159:        delimited.append(delimiter is not None)
165:        if i < len(tokens) - 1 and not delimited[i] and _CONNECTORS.fullmatch(span):
167:        shared = len(group) > 1
174:                    Binding(member, None, AMBIGUOUS_CODE, span, shared, tuple(ids))
178:            out.append(Binding(member, ids[0], result, span, shared))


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
