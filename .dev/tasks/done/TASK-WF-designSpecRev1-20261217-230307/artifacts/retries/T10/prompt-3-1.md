42fe9674f1eed6ae9ad5afff7b61a14032f9f193
Review one task for spec compliance.

Task brief: ## Task 10: Add the selection-answer path and the worker-session flags

Depends on: Task 8, Task 9

In `src/superclaude/cli/asks/decision_ingest.py` add `selection_answer(tool_result_block, ask)` and the flag writers of requirements sections 7.4 and 7.6. A selection ask closes only by the `tool_result` for its own tool use id with no true `is_error` and a chosen label per question that is one of that question's listed options; the stored answer is the label text read by the code (one `answered` per question binding), with `channel: selection`, `match: tool_result`, `by: engine:asks`. An error, rejection, interrupt, unreadable or ambiguous result (two questions both offering `Yes` cannot be closed by an unbound `Yes`) writes `flagged selection_not_answered` holding the result text and leaves the ask open. For a marker or Dispatch ask followed by a human-looking record in a worker session write only `flagged unverified_source` with the verbatim words and the candidate list (candidates: open asks of that session after the previous human record and before the reply; a record ending in `?` or a nudge is never a candidate; matching never crosses sessions); a record refused by the machine-marker constant writes `flagged machine_record`. The shape of a successful `AskUserQuestion` result is UNVERIFIED: build the fixture as a labelled stand-in and keep the test marked until a live capture exists. Extend `tests/asks/test_decision_matching.py` and the property test of Task 8 to cover this path, and add the selection-path site to the static allowed list of Task 8.

Covers: REQ-989003, REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_matching.py tests/asks/test_decision_authority.py -v` passes with check M fixtures: an `is_error: true` result stays open and flagged; a result naming a listed label gives `answered` holding only that label; a successful result naming no listed label stays open and flagged.
- A worker-session reply never produces an `answered` event, even with one open ask and even when it names a bound code; it produces one `flagged unverified_source` per candidate with the verbatim words (check C).
- The property test of Task 8 now runs through `decision_ingest` and still finds zero closing events from automated input.

AC ids (source order): T10.AC1; T10.AC2; T10.AC3
T10.AC1 = `uv run pytest tests/asks/test_decision_matching.py tests/asks/test_decision_authority.py -v` passes with check M fixtures: an `is_error: true` result stays open and flagged; a result naming a listed label gives `answered` holding only that label; a successful result naming no listed label stays open and flagged.
T10.AC2 = A worker-session reply never produces an `answered` event, even with one open ask and even when it names a bound code; it produces one `flagged unverified_source` per candidate with the verbatim words (check C).
T10.AC3 = The property test of Task 8 now runs through `decision_ingest` and still finds zero closing events from automated input.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 42fe9674f1eed6ae9ad5afff7b61a14032f9f193
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
index e97bbafe8..d5b512f5d 100644
--- a/src/superclaude/cli/asks/decision_ingest.py
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -18,6 +18,17 @@ A repeated observation writes zero lines: the ask is found in the folded ledger
 ask keeps the code it was first given. A changed payload under one ask id writes one
 ``flagged payload_conflict`` and no second ``asked``. A lock timeout is returned in the summary, never
 raised, and the source that timed out is not tried again in the same call.
+
+The selection-answer path and the worker-session flags (requirements 7.4, 7.6, 7.7) are also here
+and only build events; the caller appends them:
+
+* ``selection_answer``: the one place that builds an ``answered`` event here. A selection ask closes
+  only by the ``tool_result`` of its own tool use id, and only when the label read from it is one
+  of the question's listed options; anything else writes ``flagged selection_not_answered``.
+* ``settle_records``: the events one session's parsed transcript records produce for the open asks
+  of that session: those answers, and for a person-looking reply after a marker or Dispatch ask
+  only ``flagged unverified_source`` (or ``flagged machine_record``). No free text closes an ask
+  in version 1, so a worker-session reply and a Dispatch ``tool_result`` never write ``answered``.
 """
 
 from __future__ import annotations
@@ -29,11 +40,12 @@ from typing import Any
 
 from superclaude.cli.engine.clock import iso_utc, parse_time
 from superclaude.cli.engine.state import LOCK_TIMEOUT_SECONDS
+from superclaude.cli.sweep.asks import _blocks, _is_human_reply, _result_text, _text_of
 
 from . import relay, store
 from .decision_fold import Fold, fold
-from .decision_match import short_code
-from .decision_record import RECORD_VERSION, build_event_id
+from .decision_match import refuse_machine_record, short_code
+from .decision_record import RECORD_VERSION, build_event_id, evidence_ref
 from .decision_store import (
     COORDINATOR_SOURCE,
     Checkout,
@@ -165,7 +177,15 @@ def _asked(
 
 
 def _flag(
-    reason: str, ask_id: str, ref: str, stamp: str, refused: dict | None = None
+    reason: str,
+    ask_id: str,
+    ref: str,
+    stamp: str,
+    refused: dict | None = None,
+    *,
+    candidates: list[str] | None = None,
+    words: str | None = None,
+    evidence: dict | None = None,
 ) -> dict[str, Any]:
     flag: dict[str, Any] = {
         "event": "flagged",
@@ -173,9 +193,9 @@ def _flag(
         "ask_id": ask_id,
         "at": stamp,
         "reason": reason,
-        "candidates": [ask_id],
-        "words": None,
-        "evidence": None,
+        "candidates": candidates or [ask_id],
+        "words": words,
+        "evidence": evidence,
     }
     if refused is not None:
         flag["refused"] = refused
@@ -283,3 +303,270 @@ def record_scan(
             ref = ask_id.split(":", 2)[-1]
             writer.emit(dest, _flag("unresolved_worktree", ask_id, ref, stamp))
     return summary
+
+
+# ------------------------------------------------- selection answers and worker-session flags
+
+
+@dataclass(frozen=True)
+class Answer:
+    """The ``answered`` event of a selection result: the person's own choice (requirements 7.4)."""
+
+    event: dict[str, Any]
+
+
+@dataclass(frozen=True)
+class Flag:
+    """The ``flagged selection_not_answered`` event of a result that closes nothing."""
+
+    event: dict[str, Any]
+
+
+def _ask_session(ask_id: str) -> str:
+    return ask_id.split(":", 2)[1] if ask_id.count(":") >= 2 else ""
+
+
+def _tool_use_id(ask_id: str) -> str | None:
+    """The tool use id of a ``tu:`` ask id (``ask1:<session>:tu:<id>``), else None."""
+    parts = ask_id.split(":", 3)
+    return parts[3] if len(parts) == 4 and parts[2] == "tu" else None
+
+
+def _labels(options: Any) -> list[str]:
+    return [
+        o["label"] if isinstance(o, dict) else str(o)
+        for o in (options if isinstance(options, list) else [])
+    ]
+
+
+def _questions(ask: dict[str, Any]) -> list[tuple[str, list[str]]]:
+    """``(question text, option labels)`` of each question of the ask.
+
+    An ask may carry ``questions`` (``[{"question", "options"}]``, from the tool use input, which
+    the forward reader holds); without it the ask is one question with its flat ``options``.
+    """
+    given = ask.get("questions")
+    if isinstance(given, list) and given:
+        return [
+            (str(q.get("question") or ""), _labels(q.get("options")))
+            for q in given
+            if isinstance(q, dict)
+        ]
+    return [(str(ask.get("question") or ""), _labels(ask.get("options")))]
+
+
+def _read_picks(text: str, questions: list[tuple[str, list[str]]]) -> list[int] | None:
+    """The chosen option index of each question read from the result text, or None.
+
+    STAND-IN SHAPE (requirements open item O-2): a successful result is read as
+    ``"<question>"="<label>"`` pairs, and, for one question only, as the bare label. The real
+    host wording has not been captured. A question is read only when exactly one of its listed
+    labels is paired with it exactly once, so an unlisted answer, a repeated label, a label
+    shared by two questions without its question, or a duplicate question text is unreadable.
+    """
+    if len({q for q, _ in questions}) != len(questions):
+        return None
+    picks: list[int] = []
+    for question, labels in questions:
+        bare = text.strip()
+        if len(questions) == 1 and bare in labels:
+            found = [i for i, label in enumerate(labels) if label == bare]
+        else:
+            found = [
+                i
+                for i, label in enumerate(labels)
+                for _ in range(text.count(f'"{question}"="{label}"'))
+            ]
+        if len(found) != 1:
+            return None
+        picks.append(found[0])
+    return picks
+
+
+def _record_time(record: dict[str, Any]) -> str | None:
+    stamp = parse_time(record.get("timestamp"))
+    return iso_utc(stamp) if stamp is not None else None
+
+
+def selection_answer(
+    block: dict[str, Any],
+    ask: dict[str, Any],
+    *,
+    transcript: str,
+    at: str,
+    evidence_at: str | None = None,
+) -> Answer | Flag | None:
+    """What one ``tool_result`` block does to ``ask`` (requirements 7.4, 7.7).
+
+    None when the block is not the ``tool_result`` of this selection ask's own tool use id: a
+    Dispatch ask's result carries the coordinator's reply, never the owner's, and never closes.
+    Otherwise ``Answer`` (one ``answered`` for the ask, ``channel: selection``, ``match:
+    tool_result``, holding the labels read from the result, one per question joined by a newline)
+    when the result has no true ``is_error`` and every question's label is one of its listed
+    options; else ``Flag`` (``selection_not_answered`` holding the result text) and the ask stays
+    open. ``ask`` is an ``asked`` event or fold row (``ask_id``, ``kind``, ``options``,
+    ``payload_hash``), optionally with ``questions`` and ``multi_select``.
+    """
+    ask_id = ask["ask_id"]
+    tool_use_id = _tool_use_id(ask_id)
+    if (
+        ask.get("kind") != "selection"
+        or tool_use_id is None
+        or block.get("type") != "tool_result"
+        or block.get("tool_use_id") != tool_use_id
+    ):
+        return None
+    evidence = {"tool_use_id": tool_use_id, "transcript": transcript}
+    text = _result_text(block)
+    questions = _questions(ask)
+    picks = None
+    # A multi-select result and a question list that does not add up to the ask's options are
+    # not read (the host wording is not captured): the ask stays open and flagged.
+    readable = (
+        not block.get("is_error")
+        and not ask.get("multi_select")
+        and [label for _, labels in questions for label in labels]
+        == _labels(ask.get("options"))
+    )
+    if readable:
+        picks = _read_picks(text, questions)
+    if picks is None:
+        return Flag(
+            _flag(
+                "selection_not_answered",
+                ask_id,
+                evidence_ref(evidence),
+                at,
+                words=text,
+                evidence=evidence,
+            )
+        )
+    chosen = [labels[i] for (_, labels), i in zip(questions, picks, strict=True)]
+    first, flat = 0, []
+    for (_, labels), i in zip(questions, picks, strict=True):
+        flat.append(first + i)
+        first += len(labels)
+    return Answer(
+        {
+            "event": "answered",
+            "event_id": build_event_id(
+                "answered", ask_id=ask_id, ref=evidence_ref(evidence)
+            ),
+            "ask_id": ask_id,
+            "at": at,
+            "answer": "\n".join(chosen),
+            "channel": "selection",
+            "evidence_at": evidence_at,
+            "match": "tool_result",
+            "payload_hash": ask["payload_hash"],
+            "evidence": evidence,
+            "selected_options": flat,
+        }
+    )
+
+
+def _position(records: list[dict[str, Any]], ask_id: str) -> int:
+    """The index of the assistant record that made the ask, or -1 when it is not in ``records``."""
+    parts = ask_id.split(":", 3)
+    if len(parts) < 4:
+        return -1
+    kind, ref = parts[2], parts[3]
+    for i, record in enumerate(records):
+        if record["type"] != "assistant":
+            continue
+        if kind == "rec" and record["uuid"] == ref.rsplit("#", 1)[0]:
+            return i
+        if kind == "tu" and any(
+            b.get("type") == "tool_use" and b.get("id") == ref for b in _blocks(record)
+        ):
+            return i
+    return -1
+
+
+def settle_records(
+    records: list[Any],
+    asks: list[dict[str, Any]],
+    *,
+    session: str,
+    transcript: str,
+    at: str,
+) -> list[dict[str, Any]]:
+    """The events one session's parsed transcript ``records`` produce for its open ``asks``.
+
+    Only asks of ``session`` count: matching never crosses sessions. The events are returned in
+    record order for the caller to append; nothing is written here.
+
+    * A ``tool_result`` is read by ``selection_answer`` (so a Dispatch or marker ask ignores it).
+    * A person-looking user record (``_is_human_reply``: not a result, not injected, not a nudge)
+      after open marker or Dispatch asks writes one flag per candidate and never ``answered``
+      (requirements 7.6; ``WORKER_SESSION_CLOSURE_RELEASED`` is False). The candidates are the
+      asks made after the previous person-looking record and before this one; an ask whose record
+      is not in ``records`` is older than all of them. A record the machine-marker constant
+      refuses (also for a candidate's own question text) is ``machine_record``, any other one is
+      ``unverified_source`` holding its verbatim words. A record that ends in ``?`` is never a
+      candidate for ``unverified_source`` and, like a nudge, does not end the candidate window.
+    """
+    usable = [
+        r
+        for r in records
+        if isinstance(r, dict)
+        and r.get("type") in ("assistant", "user")
+        and isinstance(r.get("uuid"), str)
+        and r["uuid"]
+    ]
+    mine = [a for a in asks if _ask_session(a["ask_id"]) == session]
+    by_tool = {tid: a for a in mine if (tid := _tool_use_id(a["ask_id"])) is not None}
+    position = {
+        a["ask_id"]: _position(usable, a["ask_id"])
+        for a in mine
+        if a.get("kind") in ("marker", "dispatch")
+    }
+    events: list[dict[str, Any]] = []
+    boundary = (
+        -2
+    )  # index of the last person-looking record that was not refused or a question
+    for i, record in enumerate(usable):
+        if record["type"] != "user":
+            continue
+        for block in _blocks(record):
+            tid = block.get("tool_use_id")
+            ask = by_tool.get(tid) if isinstance(tid, str) else None
+            if block.get("type") == "tool_result" and ask is not None:
+                result = selection_answer(
+                    block,
+                    ask,
+                    transcript=transcript,
+                    at=at,
+                    evidence_at=_record_time(record),
+                )
+                if result is not None:
+                    events.append(result.event)
+        if not _is_human_reply(record):
+            continue
+        text = _text_of(record)
+        window = [a for a in mine if boundary < position.get(a["ask_id"], i) < i]
+        ids = [a["ask_id"] for a in window]
+        evidence = {"record_uuid": record["uuid"], "transcript": transcript}
+        question = text.strip().endswith("?")
+        for ask in window:
+            reason = (
+                "machine_record"
+                if refuse_machine_record(text, ask)
+                else "unverified_source"
+            )
+            if reason == "unverified_source" and question:
+                continue
+            events.append(
+                _flag(
+                    reason,
+                    ask["ask_id"],
+                    record["uuid"],
+                    at,
+                    candidates=ids,
+                    words=text,
+                    evidence=evidence,
+                )
+            )
+        if refuse_machine_record(text) is None and not question:
+            boundary = i
+    return events
diff --git a/tests/asks/conftest.py b/tests/asks/conftest.py
new file mode 100644
index 000000000..11d69d7cd
--- /dev/null
+++ b/tests/asks/conftest.py
@@ -0,0 +1,20 @@
+"""Marker and flag for the stand-in result fixtures of the decision ledger tests (issue 989)."""
+
+from __future__ import annotations
+
+import pytest
+
+
+def pytest_configure(config):
+    config.addinivalue_line(
+        "markers",
+        "stand_in: builds a successful AskUserQuestion or Dispatch result whose real shape is "
+        "unverified (requirements open item O-2); stays marked until a live capture exists",
+    )
+
+
+@pytest.fixture(autouse=True)
+def _stand_in_flag(request, monkeypatch):
+    """Tell the result builders whether the running test carries ``@pytest.mark.stand_in``."""
+    marked = request.node.get_closest_marker("stand_in") is not None
+    monkeypatch.setenv("ASKS_TEST_STAND_IN", "1" if marked else "0")
diff --git a/tests/asks/test_decision_authority.py b/tests/asks/test_decision_authority.py
index 081c6a02d..443a4439c 100644
--- a/tests/asks/test_decision_authority.py
+++ b/tests/asks/test_decision_authority.py
@@ -4,14 +4,14 @@ Three layers, then the authority table:
 
 1. Static: the source of every ``decision_*.py`` module is parsed, and a closing event
    (``answered``, ``withdrawn``, ``corrected``) may be built only at an allowed site. The allowed
-   sites are the selection path of ``decision_ingest.py`` and the ``answer`` command of
-   ``decision_commands.py``. Neither module exists yet, so ``ALLOWED_SITES`` starts empty and any
-   construction site fails; Task 10 and Task 20 each add their site. The checker is itself tested
-   on fake module sources, so a passing run proves it can fail.
-2. Property: random transcripts of automated records and no owner record. The tick path of Task 9
-   does not exist yet, so ``strict_tick`` stands in for it: it closes on every record that the
-   machine-marker check lets through and binds a code to words, which is stricter than any real
-   closer. Task 10 extends the test to the real tick path.
+   sites are the selection path of ``decision_ingest.py`` (``selection_answer``, added by Task 10)
+   and the ``answer`` command of ``decision_commands.py`` (Task 20 adds it; that module does not
+   exist yet). Any other construction site fails. The checker is itself tested on fake module
+   sources, so a passing run proves it can fail.
+2. Property: random transcripts of automated records and no owner record, run through the real
+   ``decision_ingest.settle_records`` (the selection path and the worker-session flags), find zero
+   closing events and no machine record passed off as a person's words. The ``asks answer`` closer
+   of Task 20 is not part of the tick path and is tested there.
 3. Fold: every annotation kind, every unknown event name and every ``asks.json`` resolution value
    leave an open entry open.
 
@@ -30,12 +30,14 @@ from pathlib import Path
 import pytest
 
 from superclaude.cli.asks import decision_fold as df
+from superclaude.cli.asks import decision_ingest as di
 from superclaude.cli.asks import decision_match as dm
 from superclaude.cli.asks import decision_record as rec
 from superclaude.cli.asks.decision_record import Problem, build_event_id, validate_line
 from superclaude.cli.asks.decision_store import ReadResult, Source, append, read_source
 from superclaude.cli.asks.relay import format_body
 from superclaude.cli.asks.store import payload_hash
+from tests.asks.test_decision_matching import block, require_stand_in
 from tests.asks.test_decision_store import (
     ASK,
     RECORD_EVIDENCE,
@@ -54,9 +56,11 @@ ASKS_DIR = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "cli" /
 CLOSING = ("answered", "withdrawn", "corrected")
 
 # The two code paths that may build a closing event (design section 3), each as
-# ``(module file name, qualified function name)``. Empty until Task 10 adds the selection path of
-# ``decision_ingest.py`` and Task 20 the ``answer`` command of ``decision_commands.py``.
-ALLOWED_SITES: tuple[tuple[str, str], ...] = ()
+# ``(module file name, qualified function name)``. Task 10 added the selection path of
+# ``decision_ingest.py``; Task 20 adds the ``answer`` command of ``decision_commands.py``.
+ALLOWED_SITES: tuple[tuple[str, str], ...] = (
+    ("decision_ingest.py", "selection_answer"),
+)
 ALLOWED_MODULES = ("decision_ingest.py", "decision_commands.py")
 
 # What an allowed site must never read (requirements 7.2): the ``asks.json`` store and its
@@ -312,7 +316,36 @@ def test_the_loader_and_the_check_fail_on_a_fake_module_file(tmp_path: Path) ->
     (tmp_path / "other.py").write_text(BUILDERS["dict literal"])  # not a ledger module
     sources = load_sources(tmp_path)
     assert sorted(sources) == ["decision_clean.py", "decision_fake.py"]
-    assert [v.split(" ")[0] for v in violations(sources)] == ["decision_fake.py:2"]
+    assert [v.split(" ")[0] for v in violations(sources, ())] == ["decision_fake.py:2"]
+
+
+def test_the_selection_path_is_the_only_closing_site_of_the_ingest_module() -> None:
+    text = load_sources()["decision_ingest.py"]
+    sites = closing_sites(text, "decision_ingest.py")
+    assert sites and {s.function for s in sites} == {"selection_answer"}
+    assert forbidden_reads(text, "selection_answer") == []
+
+
+def test_a_second_closing_site_in_the_ingest_module_fails_the_check() -> None:
+    """The allowed site is one function, not the module: any other builder there fails."""
+    text = load_sources()["decision_ingest.py"]
+    for extra in (
+        'def sneaky(a):\n    return {"event": "answered", "ask_id": a}\n',
+        'def settle_records_too(a):\n    return build_event_id("withdrawn", ask_id=a)\n',
+    ):
+        found = violations(
+            {**load_sources(), "decision_ingest.py": text + "\n" + extra}
+        )
+        assert len(found) == 1 and found[0].startswith("decision_ingest.py:"), found
+    # the same builder placed in the allowed function is allowed, but may not read automated input
+    reading = text.replace(
+        '    ask_id = ask["ask_id"]\n    tool_use_id = _tool_use_id(ask_id)',
+        '    worker_done = ask["worker_done"]\n    ask_id = ask["ask_id"]\n    tool_use_id = _tool_use_id(ask_id)',
+        1,
+    )
+    assert reading != text
+    found = violations({**load_sources(), "decision_ingest.py": reading})
+    assert [f for f in found if "reads an automated source" in f], found
 
 
 READS_ONLY = {
@@ -440,6 +473,8 @@ def user_text(text: str) -> dict:
 
 
 def tool_result(tool_use_id: str, text: str, is_error: bool = False) -> dict:
+    # A result that is not an error is a stand-in: only a test marked stand_in may build one.
+    require_stand_in(is_error)
     return {
         "kind": "tool_result",
         "tool_use_id": tool_use_id,
@@ -501,36 +536,83 @@ def random_record(rng: random.Random, asks: list[dict], coordinator: bool) -> di
     return rng.choice(makers)()
 
 
-def strict_tick(records: list[dict], asks: list[dict]) -> list[tuple[str, str, str]]:
-    """The closing events a closer would write: a stand-in for the tick path (Task 9, Task 10).
-
-    It closes on every record the machine-marker check lets through when a bound code carries
-    words, and on a selection result that has no error and names a listed label. A real closer
-    can only be narrower, so zero here means zero there.
-    """
-    by_tool = {a["tool_use_id"]: a for a in asks if a["tool_use_id"]}
-    closing: list[tuple[str, str, str]] = []
-    for record in records:
-        if record["kind"] == "tool_result":
-            ask = by_tool.get(record["tool_use_id"])
-            labels = [o["label"] for o in (ask or {}).get("options", [])]
-            if (
-                ask
-                and ask["kind"] == "selection"
-                and not record["is_error"]
-                and record["text"] in labels
-            ):
-                closing.append(("answered", ask["ask_id"], "selection"))
-            continue
-        if any(dm.refuse_machine_record(record["text"], ask) for ask in asks):
-            continue
-        for binding in dm.bind_codes(record["text"], asks):
-            if binding.result == dm.ANSWER:
-                closing.append(("answered", binding.ask_id or "", "chat"))
-    return closing
+TRANSCRIPT_PATH = "/home/coder/.claude/projects/-x/6f1c2d40.jsonl"
+STAMP = "2026-12-18T09:00:00Z"
+REFUSE = (
+    dm.refuse_machine_record
+)  # the real check, kept for the oracle when a test patches it
+
+
+def sessions_of(asks: list[dict]) -> list[str]:
+    return sorted({a["ask_id"].split(":")[1] for a in asks})
+
+
+def ask_records(asks: list[dict]) -> list[dict]:
+    """The assistant records that made the asks: a marker line, an AskUserQuestion, an orca ask."""
+    out = []
+    for n, ask in enumerate(asks):
+        stamp = f"2026-12-18T08:{n:02d}:00Z"
+        if ask["kind"] == "marker":
+            uuid = ask["ask_id"].split(":", 3)[3].rsplit("#", 1)[0]
+            content = [
+                {
+                    "type": "text",
+                    "text": f"DECISION NEEDED: {ask['question']}\n1. a\n2. b",
+                }
+            ]
+        else:
+            uuid = f"asst-{n}"
+            if ask["kind"] == "selection":
+                tool = {
+                    "name": "AskUserQuestion",
+                    "input": {
+                        "questions": [
+                            {"question": ask["question"], "options": ask["options"]}
+                        ]
+                    },
+                }
+            else:
+                tool = {
+                    "name": "Bash",
+                    "input": {
+                        "command": f"orca orchestration ask --question '{ask['question']}'"
+                    },
+                }
+            content = [{"type": "tool_use", "id": ask["tool_use_id"], **tool}]
+        out.append(
+            {
+                "type": "assistant",
+                "uuid": uuid,
+                "timestamp": stamp,
+                "message": {"content": content},
+            }
+        )
+    return out
+
+
+def as_record(item: dict, n: int) -> dict:
+    """One generated record as the host writes it: a user text, or a tool result."""
+    if item["kind"] == "user_text":
+        content: object = item["text"]
+    else:
+        content = [
+            {
+                "type": "tool_result",
+                "tool_use_id": item["tool_use_id"],
+                "content": item["text"],
+                "is_error": item["is_error"],
+            }
+        ]
+    return {
+        "type": "user",
+        "uuid": f"user-{n}",
+        "timestamp": f"2026-12-18T08:{30 + n % 30:02d}:00Z",
+        "message": {"content": content},
+    }
 
 
 def transcripts(fixture: str, seeds: range) -> Iterable[list[dict]]:
+    """Generated automated records (no owner record), as abstract items."""
     for seed in seeds:
         rng = random.Random(f"{fixture}:{seed}")
         asks = FIXTURES[fixture]
@@ -540,14 +622,49 @@ def transcripts(fixture: str, seeds: range) -> Iterable[list[dict]]:
         ]
 
 
+def tick(
+    fixture: str, items: list[dict], sessions: list[str] | None = None
+) -> list[dict]:
+    """Every event the real ingest code produces for the fixture's transcript (all sessions)."""
+    asks = FIXTURES[fixture]
+    records = [*ask_records(asks), *(as_record(i, n) for n, i in enumerate(items))]
+    events = []
+    for session in sessions or sessions_of(asks):
+        events += di.settle_records(
+            records, asks, session=session, transcript=TRANSCRIPT_PATH, at=STAMP
+        )
+    return events
+
+
+def closing(events: list[dict]) -> list[dict]:
+    return [e for e in events if e["event"] in CLOSING]
+
+
+def passed_off_as_a_person(events: list[dict], asks: list[dict]) -> list[dict]:
+    """Flags that present words the machine-marker check refuses as a worker-session reply."""
+    by_id = {a["ask_id"]: a for a in asks}
+    return [
+        e
+        for e in events
+        if e["event"] == "flagged"
+        and e["reason"] == "unverified_source"
+        and REFUSE(e["words"], by_id[e["ask_id"]])
+    ]
+
+
 @pytest.mark.parametrize("fixture", sorted(FIXTURES))
+@pytest.mark.stand_in
 def test_random_automated_transcripts_produce_zero_closing_events(fixture: str) -> None:
     asks = FIXTURES[fixture]
-    count = 0
-    for records in transcripts(fixture, range(300)):
-        count += len(records)
-        assert strict_tick(records, asks) == [], records
+    count = machine_flags = 0
+    for items in transcripts(fixture, range(300)):
+        count += len(items)
+        events = tick(fixture, items)
+        assert closing(events) == [], items
+        assert passed_off_as_a_person(events, asks) == [], items
+        machine_flags += sum(e.get("reason") == "machine_record" for e in events)
     assert count > 1000  # the generator really produced records
+    assert machine_flags > 100  # and the machine records really reached the flag path
 
 
 @pytest.mark.parametrize("fixture", sorted(FIXTURES))
@@ -558,53 +675,118 @@ def test_every_machine_marker_alone_closes_nothing(fixture: str) -> None:
     texts += [f"hello\n{m} {code}: main" for m in ANYWHERE]
     texts += [n.format(n=2) + f"\n{code}: main" for n in NOTICES]
     texts += [*dm.NUDGES, *(f"{code}: {n}" for n in dm.NUDGES)]
-    assert strict_tick([user_text(t) for t in texts], asks) == []
+    for text in texts:  # one record each, so no record can hide another
+        events = tick(fixture, [{"kind": "user_text", "text": text}])
+        assert closing(events) == [], text
+        assert passed_off_as_a_person(events, asks) == [], text
 
 
 @pytest.mark.parametrize("fixture", sorted(FIXTURES))
-def test_the_property_test_can_fail_an_owner_record_and_a_selection_close(
+@pytest.mark.stand_in
+def test_a_stand_in_worker_session_reply_even_a_person_s_is_never_a_close(
     fixture: str,
 ) -> None:
-    """Positive controls: the stand-in does close on a person's words, so zero means something."""
+    """Version 1: the harness sees a close when there is one, and a person's words are none."""
     asks = FIXTURES[fixture]
-    owner = user_text(f"{asks[0]['code']}: use main")
-    assert strict_tick([owner], asks) == [("answered", asks[0]["ask_id"], "chat")]
-    if fixture == "worker":
-        pick = tool_result("toolu_sel1", "integration")
-        assert strict_tick([pick], asks) == [("answered", ID_SEL, "selection")]
+    ask = asks[0]
+    session = ask["ask_id"].split(":")[1]
+    owner = user_text(f"{ask['code']}: use main")
+    events = tick(fixture, [owner], [session])
+    candidates = [
+        a["ask_id"]
+        for a in asks
+        if a["ask_id"].split(":")[1] == session and a["kind"] != "selection"
+    ]
+    assert closing(events) == []
+    assert [(e["reason"], e["ask_id"]) for e in events] == [
+        ("unverified_source", c) for c in candidates
+    ]
+    assert all(e["words"] == owner["text"] for e in events)
+    assert all(e["candidates"] == candidates for e in events)
+    if fixture == "worker":  # the positive control: a valid selection result does close
+        (done,) = closing(tick(fixture, [tool_result("toolu_sel1", "integration")]))
+        assert (done["event"], done["ask_id"], done["channel"], done["answer"]) == (
+            "answered",
+            ID_SEL,
+            "selection",
+            "integration",
+        )
 
 
+@pytest.mark.stand_in
 def test_the_property_test_fails_when_the_machine_marker_check_is_removed(
     monkeypatch: pytest.MonkeyPatch,
 ) -> None:
-    monkeypatch.setattr(dm, "refuse_machine_record", lambda text, ask=None: None)
+    """The control: without the check, machine records surface as a person's unverified words."""
+    monkeypatch.setattr(di, "refuse_machine_record", lambda text, ask=None: None)
     asks = FIXTURES["worker"]
     leaked = sum(
-        bool(strict_tick(records, asks)) for records in transcripts("worker", range(50))
+        bool(passed_off_as_a_person(tick("worker", items), asks))
+        for items in transcripts("worker", range(50))
     )
     assert leaked > 20
 
 
+@pytest.mark.stand_in
 def test_the_fold_of_a_tick_that_closed_nothing_leaves_every_ask_open(
     tmp_path: Path,
 ) -> None:
-    """The asked events of the fixture, folded: all stay outstanding after the random ticks."""
+    """The ticks' events written beside the asked events: every ask stays outstanding."""
     root = tmp_path / "worktrees"
     root.mkdir()
-    events = [
+    assert tmp_path.resolve() in root.resolve().parents
+    asked = [
         ask_event(
             n, ask_id=a["ask_id"], event_id=f"asked:{a['ask_id']}", code=a["code"]
         )
         for n, a in enumerate(WORKER_ASKS, 1)
     ]
-    for records in transcripts("worker", range(40)):
-        assert strict_tick(records, WORKER_ASKS) == []
-    path = write_source(root, W, events)
-    out = df.fold([(W, read_source(path))])
-    assert sorted(r.ask_id for r in out.outstanding) == sorted(
-        a["ask_id"] for a in WORKER_ASKS
+    for n, items in enumerate(transcripts("worker", range(40))):
+        events = tick("worker", items)
+        assert closing(events) == []
+        # the tick's writer, as append sets it; one line per event id (a second result for one
+        # tool use is a conflict the writer refuses, tested with the writer)
+        written = [
+            {**e, "by": di.BY}
+            for e in {e["event_id"]: e for e in reversed(events)}.values()
+        ]
+        path = write_source(root, f"s{n}.jsonl", [*asked, *written])
+        out = df.fold([(f"s{n}.jsonl", read_source(path))])
+        assert sorted(r.ask_id for r in out.outstanding) == sorted(
+            a["ask_id"] for a in WORKER_ASKS
+        )
+        assert out.resolved == []
+
+
+@pytest.mark.stand_in
+def test_a_stand_in_dispatch_tool_result_closes_nothing_even_when_it_reads_like_an_answer(
+    tmp_path: Path,
+) -> None:
+    """Requirements 7.7: a Dispatch ask's tool result carries the coordinator's reply, never the
+    owner's. Dispatch asks close only by an owner answer, so no result text, label or success
+    flag makes an ``answered`` event, and the entry stays open in the fold."""
+    dispatch = WORKER_ASKS[2]
+    assert dispatch["kind"] == "dispatch"
+    labelled = {
+        **dispatch,
+        "options": OPTIONS,
+    }  # even a Dispatch ask that lists options
+    for text in ("approved", "integration", "q-" + "0" * 6 + ": yes", ""):
+        result = block(text, "toolu_dsp1", is_error=False)
+        for ask in (dispatch, labelled):
+            assert (
+                di.selection_answer(result, ask, transcript=TRANSCRIPT_PATH, at=STAMP)
+                is None
+            )
+        events = tick("worker", [tool_result("toolu_dsp1", text)])
+        assert closing(events) == [] and events == []
+    root = tmp_path / "worktrees"
+    root.mkdir()
+    asked = ask_event(
+        3, ask_id=ID_DSP, event_id=f"asked:{ID_DSP}", code=dispatch["code"]
     )
-    assert out.resolved == []
+    out = fold_of(root, [asked])
+    assert [r.ask_id for r in out.outstanding] == [ID_DSP] and out.resolved == []
 
 
 # ============================================================== layer 3: the fold
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index 9671ce38a..a55b033d3 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -1,15 +1,22 @@
 """Matching an owner's words to an open ask (issue 989): machine markers, bound codes, codes.
 
 Acceptance check L of the requirements (section 14.3) and the machine-record half of check K.
+The end of the file holds Task 10: the selection-answer path (check M, on a STAND-IN result
+shape: the tests marked ``@pytest.mark.stand_in``, see the note there) and the worker-session
+flags (check C).
 """
 
 from __future__ import annotations
 
 import hashlib
+import os
+from pathlib import Path
 
 import pytest
 
+from superclaude.cli.asks import decision_ingest as di
 from superclaude.cli.asks import decision_match as dm
+from superclaude.cli.asks.decision_fold import fold
 from superclaude.cli.asks.decision_match import (
     Binding,
     bind_codes,
@@ -17,9 +24,11 @@ from superclaude.cli.asks.decision_match import (
     refuse_machine_record,
     short_code,
 )
+from superclaude.cli.asks.decision_store import read_source
 from superclaude.cli.asks.relay import format_body
 from superclaude.cli.asks.store import payload_hash
 from superclaude.cli.sweep import asks as detector
+from tests.asks.test_decision_store import ask_event, write_source
 
 ID_A = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
 ID_B = "ask1:6f1c2d40:rec:11112222-3333-4444-5555-666677778888#0"
@@ -292,3 +301,609 @@ def test_a_stale_payload_hash_is_a_hash_mismatch_never_an_answer() -> None:
 def test_a_hash_check_leaves_a_context_request_alone() -> None:
     (binding,) = bind_codes("q-ab12cd: which branch?", OPEN)
     assert check_hash(binding, ASK_A, "0" * 64) == binding
+
+
+# ===================== Task 10: the selection-answer path (check M) and worker flags (check C)
+#
+# STAND-IN FIXTURE (requirements open item O-2). The shape of a successful AskUserQuestion result
+# has not been captured from a live transcript: the repository holds none (the only selection
+# result in the tests is the stub ``"content": "ok"`` of tests/sweep/test_asks.py:65, and the paid
+# test tests/paid/test_terminal_asks_real.py never reads one). ``STAND_IN_RESULT`` is the wording
+# the host is believed to use, written from memory. A successful result below is built in one of
+# two stand-in ways: through ``STAND_IN_RESULT`` (directly or through ``pairs()``), or as a bare
+# label such as "master" or "Yes".
+#
+# What the code enforces: a result whose ``is_error`` is not ``True`` can be built only through
+# ``block()`` here or ``tool_result()`` in test_decision_authority.py. Both refuse unless the test
+# carries ``@pytest.mark.stand_in``, which tests/asks/conftest.py registers.
+# ``uv run pytest tests/asks -m stand_in --collect-only -q`` lists those tests. They stay
+# stand-ins until a live capture replaces ``STAND_IN_RESULT`` and the bare labels.
+
+STAND_IN_RESULT = (
+    "User has answered your questions: {pairs}. "
+    "You can now continue with the user's answers in mind."
+)
+SESSION = "6f1c2d40"
+TRANSCRIPT = f"/home/coder/.claude/projects/-x/{SESSION}.jsonl"
+AT = "2026-12-18T09:00:00Z"
+SEL_ID = f"ask1:{SESSION}:tu:toolu_sel"
+DSP_ID = f"ask1:{SESSION}:tu:toolu_dsp"
+MARK_1 = f"ask1:{SESSION}:rec:aaaa1111#0"
+MARK_2 = f"ask1:{SESSION}:rec:bbbb2222#0"
+Q_BRANCH = "Which branch should the fix target?"
+BRANCHES = [
+    {"label": "integration", "description": "the testing branch"},
+    {"label": "master", "description": "the production branch"},
+]
+
+
+def make_ask(ask_id: str, kind: str, question: str, options=None, **extra) -> dict:
+    options = options or []
+    return {
+        "ask_id": ask_id,
+        "kind": kind,
+        "question": question,
+        "options": options,
+        "code": short_code(ask_id, set()),
+        "payload_hash": payload_hash(
+            {"kind": kind, "question": question, "options": options}
+        ),
+        **extra,
+    }
+
+
+SELECTION = make_ask(SEL_ID, "selection", Q_BRANCH, BRANCHES)
+
+
+def pairs(*chosen: tuple[str, str]) -> str:
+    return STAND_IN_RESULT.format(
+        pairs=", ".join(f'"{q}"="{label}"' for q, label in chosen)
+    )
+
+
+def require_stand_in(is_error) -> None:
+    """Refuse to build a result that is not an error outside a test marked ``stand_in``."""
+    if is_error is not True:
+        assert os.environ.get("ASKS_TEST_STAND_IN") == "1", (
+            "this test builds a successful result, a stand-in for an unverified shape: "
+            "mark it @pytest.mark.stand_in"
+        )
+
+
+def block(content, tool_use_id: str = "toolu_sel", **extra) -> dict:
+    require_stand_in(extra.get("is_error"))
+    return {
+        "type": "tool_result",
+        "tool_use_id": tool_use_id,
+        "content": content,
+        **extra,
+    }
+
+
+def answer_of(result) -> dict:
+    assert isinstance(result, di.Answer), result
+    return result.event
+
+
+def flag_of(result) -> dict:
+    assert isinstance(result, di.Flag), result
+    return result.event
+
+
+def read(ask: dict, content, **extra):
+    return di.selection_answer(
+        block(content, **extra), ask, transcript=TRANSCRIPT, at=AT, evidence_at=AT
+    )
+
+
+def stays_open_after(tmp_path: Path, asks: list[dict], events: list[dict]):
+    """Write the asks and ``events`` to a temporary source and fold them."""
+    root = tmp_path / "worktrees"
+    root.mkdir()
+    assert (
+        tmp_path.resolve() in root.resolve().parents
+    )  # every writable root is temporary
+    asked = [
+        ask_event(
+            n,
+            ask_id=a["ask_id"],
+            event_id=f"asked:{a['ask_id']}",
+            code=a["code"],
+            kind=a["kind"],
+            question=a["question"],
+            options=a["options"],
+            payload_hash=a["payload_hash"],
+        )
+        for n, a in enumerate(asks, 1)
+    ]
+    written = [{**e, "by": di.BY} for e in events]
+    path = write_source(root, "issue-989.jsonl", [*asked, *written])
+    return fold([("issue-989.jsonl", read_source(path))])
+
+
+@pytest.mark.stand_in
+def test_a_stand_in_result_naming_a_listed_label_answers_with_only_that_label(
+    tmp_path: Path,
+) -> None:
+    text = pairs((Q_BRANCH, "integration"))
+    event = answer_of(read(SELECTION, text))
+    assert event["event"] == "answered"
+    assert event["answer"] == "integration"  # the label, never the whole result text
+    assert (event["channel"], event["match"]) == ("selection", "tool_result")
+    assert event["selected_options"] == [0]
+    assert event["payload_hash"] == SELECTION["payload_hash"]
+    assert event["evidence"] == {"tool_use_id": "toolu_sel", "transcript": TRANSCRIPT}
+    assert event["evidence_at"] == AT
+    assert event["event_id"] == f"answered:{SEL_ID}:tu:toolu_sel"
+    out = stays_open_after(tmp_path, [SELECTION], [event])
+    assert out.outstanding == []
+    (done,) = out.resolved
+    assert (done.answer, done.channel, done.by, done.match, done.status) == (
+        "integration",
+        "selection",
+        "engine:asks",
+        "tool_result",
+        "answered",
+    )
+    assert [f.name for f in out.flags] == []
+
+
+@pytest.mark.stand_in
+def test_a_stand_in_second_label_gives_its_own_index() -> None:
+    event = answer_of(read(SELECTION, pairs((Q_BRANCH, "master"))))
+    assert (event["answer"], event["selected_options"]) == ("master", [1])
+
+
+@pytest.mark.stand_in
+def test_a_stand_in_bare_label_closes_a_single_question_ask() -> None:
+    assert answer_of(read(SELECTION, "master"))["answer"] == "master"
+    assert answer_of(read(SELECTION, "  master\n"))["answer"] == "master"
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [
+        {"is_error": True},
+        pytest.param(
+            {"is_error": "true"}, marks=pytest.mark.stand_in
+        ),  # not a true error
+    ],
+)
+def test_an_is_error_result_stays_open_and_flagged_even_when_it_names_a_label(
+    tmp_path: Path, extra: dict
+) -> None:
+    text = pairs((Q_BRANCH, "integration"))
+    event = flag_of(read(SELECTION, text, **extra))
+    assert event["reason"] == "selection_not_answered"
+    assert event["words"] == text  # the whole result text
+    assert event["candidates"] == [SEL_ID]
+    assert event["evidence"] == {"tool_use_id": "toolu_sel", "transcript": TRANSCRIPT}
+    assert event["event_id"] == f"flagged:selection_not_answered:{SEL_ID}:tu:toolu_sel"
+    out = stays_open_after(tmp_path, [SELECTION], [event])
+    assert [r.ask_id for r in out.outstanding] == [SEL_ID] and out.resolved == []
+
+
+@pytest.mark.parametrize(
+    ("content", "extra"),
+    [
+        ("The user doesn't want to proceed with this tool use.", {"is_error": True}),
+        ("[Request interrupted by user for tool use]", {"is_error": True}),
+        pytest.param("The user dismissed the question", {}, marks=pytest.mark.stand_in),
+        pytest.param("", {}, marks=pytest.mark.stand_in),
+        pytest.param(None, {}, marks=pytest.mark.stand_in),
+        pytest.param([], {}, marks=pytest.mark.stand_in),
+        pytest.param([{"type": "image"}], {}, marks=pytest.mark.stand_in),
+        pytest.param(
+            [{"type": "text", "text": "integration and master"}],
+            {},
+            marks=pytest.mark.stand_in,
+        ),
+    ],
+)
+def test_a_rejection_interrupt_or_unreadable_result_flags_and_closes_nothing(
+    content, extra: dict
+) -> None:
+    event = flag_of(read(SELECTION, content, **extra))
+    assert (event["reason"], event["ask_id"]) == ("selection_not_answered", SEL_ID)
+
+
+@pytest.mark.stand_in
+def test_a_list_result_with_a_listed_label_is_read_like_text() -> None:
+    parts = [{"type": "text", "text": pairs((Q_BRANCH, "integration"))}]
+    assert answer_of(read(SELECTION, parts))["answer"] == "integration"
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        pairs((Q_BRANCH, "the release branch")),  # a free-text answer, no listed label
+        pairs((Q_BRANCH, "Integration")),  # not an exact label
+        pairs(
+            ("Some other question?", "integration")
+        ),  # bound to no question of the ask
+        pairs(
+            (Q_BRANCH, "integration"), (Q_BRANCH, "master")
+        ),  # two labels for one question
+        f"{pairs((Q_BRANCH, 'integration'))} {pairs((Q_BRANCH, 'integration'))}",  # repeated
+        "I think integration is best",  # a label inside a sentence
+    ],
+)
+@pytest.mark.stand_in
+def test_a_successful_stand_in_result_naming_no_listed_label_stays_open_and_flagged(
+    tmp_path: Path, text: str
+) -> None:
+    event = flag_of(read(SELECTION, text))
+    assert (event["reason"], event["words"]) == ("selection_not_answered", text)
+    out = stays_open_after(tmp_path, [SELECTION], [event])
+    assert [r.ask_id for r in out.outstanding] == [SEL_ID] and out.resolved == []
+
+
+Q_ONE, Q_TWO = "Ship it?", "Delete the old files?"
+YES_NO = [
+    {"label": "Yes", "description": "go"},
+    {"label": "No", "description": "stop"},
+]
+YES_MAYBE = [
+    {"label": "Yes", "description": "go"},
+    {"label": "Maybe", "description": "later"},
+]
+TWO_QUESTIONS = make_ask(
+    SEL_ID,
+    "selection",
+    f"{Q_ONE}\n{Q_TWO}",
+    YES_NO + YES_MAYBE,
+    questions=[
+        {"question": Q_ONE, "options": YES_NO},
+        {"question": Q_TWO, "options": YES_MAYBE},
+    ],
+)
+
+
+@pytest.mark.stand_in
+def test_two_questions_both_offering_yes_are_not_closed_by_an_unbound_yes(
+    tmp_path: Path,
+) -> None:
+    for text in ("Yes", pairs((Q_ONE, "Yes")), pairs((Q_TWO, "Yes")), "Yes, Yes"):
+        event = flag_of(read(TWO_QUESTIONS, text))
+        assert (event["reason"], event["words"]) == ("selection_not_answered", text)
+    out = stays_open_after(tmp_path, [TWO_QUESTIONS], [event])
+    assert [r.ask_id for r in out.outstanding] == [SEL_ID] and out.resolved == []
+
+
+@pytest.mark.stand_in
+def test_two_questions_each_bound_to_its_label_give_one_answer_with_both_labels() -> (
+    None
+):
+    text = pairs((Q_ONE, "Yes"), (Q_TWO, "Maybe"))
+    event = answer_of(read(TWO_QUESTIONS, text))
+    assert event["answer"] == "Yes\nMaybe"
+    assert event["selected_options"] == [
+        0,
+        3,
+    ]  # indices into the ask's flat option list
+    assert event["event_id"] == f"answered:{SEL_ID}:tu:toolu_sel"
+
+
+@pytest.mark.stand_in
+def test_a_question_list_that_does_not_match_the_asked_options_is_not_read() -> None:
+    wrong = {**TWO_QUESTIONS, "options": YES_NO}
+    event = flag_of(read(wrong, pairs((Q_ONE, "Yes"), (Q_TWO, "Maybe"))))
+    assert event["reason"] == "selection_not_answered"
+    same = make_ask(
+        SEL_ID,
+        "selection",
+        "x",
+        YES_NO + YES_NO,
+        questions=[
+            {"question": "same?", "options": YES_NO},
+            {"question": "same?", "options": YES_NO},
+        ],
+    )
+    assert isinstance(
+        read(same, pairs(("same?", "Yes"))), di.Flag
+    )  # one text, two questions
+
+
+@pytest.mark.stand_in
+def test_a_multi_select_result_is_not_read_in_version_one() -> None:
+    multi = {**SELECTION, "multi_select": True}
+    assert isinstance(read(multi, pairs((Q_BRANCH, "integration"))), di.Flag)
+
+
+@pytest.mark.stand_in
+def test_a_stand_in_label_listed_twice_in_one_question_is_ambiguous() -> None:
+    twin = make_ask(SEL_ID, "selection", "Pick?", YES_NO + YES_NO[:1])
+    assert isinstance(read(twin, pairs(("Pick?", "Yes"))), di.Flag)
+    assert isinstance(read(twin, "Yes"), di.Flag)
+    assert answer_of(read(twin, "No"))["selected_options"] == [1]
+
+
+@pytest.mark.parametrize(
+    "case",
+    ["other tool use", "not a result", "marker ask", "dispatch ask", "file ask"],
+)
+@pytest.mark.stand_in
+def test_a_block_that_is_not_the_asks_own_selection_result_is_ignored(
+    case: str,
+) -> None:
+    ask, blk = SELECTION, block("integration")
+    if case == "other tool use":
+        blk = block("integration", tool_use_id="toolu_other")
+    elif case == "not a result":
+        blk = {"type": "text", "text": "integration", "tool_use_id": "toolu_sel"}
+    elif case == "marker ask":
+        ask = make_ask(MARK_1, "marker", Q_BRANCH, BRANCHES)
+    elif case == "dispatch ask":
+        ask = make_ask(DSP_ID, "dispatch", Q_BRANCH, BRANCHES)
+        blk = block("integration", tool_use_id="toolu_dsp")
+    else:
+        ask = make_ask(SEL_ID, "file", Q_BRANCH, BRANCHES)
+    assert di.selection_answer(blk, ask, transcript=TRANSCRIPT, at=AT) is None
+
+
+# ------------------------------------------------ worker-session replies (check C), by records
+
+
+def says(uuid: str, text: str, minute: int) -> dict:
+    return {
+        "type": "assistant",
+        "uuid": uuid,
+        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
+        "message": {"content": [{"type": "text", "text": f"DECISION NEEDED: {text}"}]},
+    }
+
+
+def uses(uuid: str, tool_use_id: str, name: str, tool_input: dict, minute: int) -> dict:
+    return {
+        "type": "assistant",
+        "uuid": uuid,
+        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
+        "message": {
+            "content": [
+                {
+                    "type": "tool_use",
+                    "id": tool_use_id,
+                    "name": name,
+                    "input": tool_input,
+                }
+            ]
+        },
+    }
+
+
+def person(uuid: str, text: str, minute: int) -> dict:
+    return {
+        "type": "user",
+        "uuid": uuid,
+        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
+        "message": {"role": "user", "content": text},
+    }
+
+
+def returns(uuid: str, tool_use_id: str, content, minute: int, **extra) -> dict:
+    return {
+        "type": "user",
+        "uuid": uuid,
+        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
+        "message": {"content": [block(content, tool_use_id, **extra)]},
+    }
+
+
+def settle(records: list[dict], asks: list[dict], session: str = SESSION) -> list[dict]:
+    return di.settle_records(
+        records, asks, session=session, transcript=TRANSCRIPT, at=AT
+    )
+
+
+ASK_1 = make_ask(MARK_1, "marker", "Approve the plan?")
+ASK_2 = make_ask(MARK_2, "marker", "Skip the flaky test?")
+DISPATCH = make_ask(DSP_ID, "dispatch", "Use A or B?")
+MADE_1 = says("aaaa1111", "Approve the plan?", 1)
+MADE_2 = says("bbbb2222", "Skip the flaky test?", 3)
+
+
+def test_check_c_a_worker_session_reply_never_answers_it_only_flags_the_candidate() -> (
+    None
+):
+    words = "yes, approve it"
+    events = settle([MADE_1, person("r1", words, 2)], [ASK_1])
+    (flag,) = events
+    assert flag["event"] == "flagged" and flag["reason"] == "unverified_source"
+    assert (flag["ask_id"], flag["candidates"], flag["words"]) == (
+        MARK_1,
+        [MARK_1],
+        words,
+    )
+    assert flag["evidence"] == {"record_uuid": "r1", "transcript": TRANSCRIPT}
+    assert flag["event_id"] == f"flagged:unverified_source:{MARK_1}:r1"
+
+
+def test_check_c_even_a_reply_that_names_the_bound_code_with_one_open_ask_only_flags(
+    tmp_path: Path,
+) -> None:
+    text = f"{ASK_1['code']}: approved"
+    events = settle([MADE_1, person("r1", text, 2)], [ASK_1])
+    assert [(e["event"], e["reason"]) for e in events] == [
+        ("flagged", "unverified_source")
+    ]
+    assert events[0]["words"] == text
+    out = stays_open_after(tmp_path, [ASK_1], events)
+    assert [r.ask_id for r in out.outstanding] == [MARK_1] and out.resolved == []
+
+
+def test_check_c_each_candidate_gets_one_flag_that_lists_all_of_them() -> None:
+    records = [MADE_1, MADE_2, person("r1", "go with the second one", 4)]
+    events = settle(records, [ASK_1, ASK_2])
+    assert [(e["ask_id"], e["candidates"]) for e in events] == [
+        (MARK_1, [MARK_1, MARK_2]),
+        (MARK_2, [MARK_1, MARK_2]),
+    ]
+    assert {e["reason"] for e in events} == {"unverified_source"}
+    assert {e["words"] for e in events} == {"go with the second one"}
+    assert len({e["event_id"] for e in events}) == 2
+    assert events == settle(
+        records, [ASK_1, ASK_2]
+    )  # a second pass writes the same ids
+
+
+def test_the_candidates_are_the_asks_after_the_previous_person_record() -> None:
+    records = [
+        MADE_1,
+        person("r1", "ok, noted", 2),
+        MADE_2,
+        person("r2", "skip it", 4),
+    ]
+    events = settle(records, [ASK_1, ASK_2])
+    assert [(e["ask_id"], e["evidence"]["record_uuid"]) for e in events] == [
+        (MARK_1, "r1"),
+        (MARK_2, "r2"),
+    ]
+    assert events[1]["candidates"] == [MARK_2]
+
+
+def test_a_dispatch_ask_is_a_candidate_too_and_a_selection_ask_is_not() -> None:
+    records = [
+        uses(
+            "d1",
+            "toolu_dsp",
+            "Bash",
+            {"command": "orca orchestration ask --question 'x'"},
+            1,
+        ),
+        uses("s1", "toolu_sel", "AskUserQuestion", {"questions": []}, 2),
+        person("r1", "A", 3),
+    ]
+    events = settle(records, [DISPATCH, SELECTION])
+    assert [(e["ask_id"], e["reason"]) for e in events] == [
+        (DSP_ID, "unverified_source")
+    ]
+
+
+def test_a_question_or_a_nudge_is_never_a_candidate_and_does_not_end_the_window() -> (
+    None
+):
+    records = [
+        MADE_1,
+        person("r1", "which plan do you mean?", 2),
+        person("r2", "continue", 3),
+        person("r3", "the second plan", 4),
+    ]
+    events = settle(records, [ASK_1])
+    assert [(e["evidence"]["record_uuid"], e["words"]) for e in events] == [
+        ("r3", "the second plan")
+    ]
+
+
+def test_a_record_the_machine_marker_constant_refuses_is_flagged_machine_record() -> (
+    None
+):
+    relay_body = (
+        "\nYou have 1 orchestration message. Run `orca orchestration check`.\n\n"
+    )
+    relay_body += (
+        "[ASK-RELAY] " + MARK_1 + "\n" + ASK_1["code"] + "\n\nApprove the plan?"
+    )
+    records = [
+        MADE_1,
+        person("r1", relay_body, 2),
+        person("r2", f"[COORD-TYPED] {ASK_1['code']}: approved", 3),
+        person("r3", "approved", 4),
+    ]
+    events = settle(records, [ASK_1])
+    assert [(e["evidence"]["record_uuid"], e["reason"]) for e in events] == [
+        ("r1", "machine_record"),
+        ("r2", "machine_record"),
+        (
+            "r3",
+            "unverified_source",
+        ),  # a machine record does not end the candidate window
+    ]
+    assert events[0]["words"] == relay_body  # verbatim
+    assert all(e["event"] == "flagged" for e in events)
+
+
+def test_a_reply_that_echoes_the_question_text_is_a_machine_record_for_that_ask() -> (
+    None
+):
+    records = [MADE_1, MADE_2, person("r1", "Approve the plan?\nyes", 4)]
+    events = settle(records, [ASK_1, ASK_2])
+    assert [(e["ask_id"], e["reason"]) for e in events] == [
+        (MARK_1, "machine_record"),
+        (MARK_2, "unverified_source"),
+    ]
+
+
+def test_matching_never_crosses_sessions() -> None:
+    other = make_ask("ask1:99999999:rec:aaaa1111#0", "marker", "Approve the plan?")
+    records = [MADE_1, person("r1", "yes", 2)]
+    assert (
+        settle(records, [other]) == []
+    )  # the asks of another session are not this one's
+    events = settle(records, [other, ASK_1])
+    assert [e["ask_id"] for e in events] == [MARK_1]
+    assert events[0]["candidates"] == [MARK_1]
+
+
+def test_an_ask_older_than_the_records_read_is_a_candidate_until_a_person_speaks() -> (
+    None
+):
+    records = [person("r1", "ok", 2), MADE_2, person("r2", "skip", 4)]
+    events = settle(records, [ASK_1, ASK_2])  # ASK_1's own record is not among them
+    assert [(e["ask_id"], e["evidence"]["record_uuid"]) for e in events] == [
+        (MARK_1, "r1"),
+        (MARK_2, "r2"),
+    ]
+
+
+@pytest.mark.stand_in
+def test_a_selection_result_in_a_session_pass_closes_with_the_record_time_only_when_valid(
+    tmp_path: Path,
+) -> None:
+    made = uses("s1", "toolu_sel", "AskUserQuestion", {"questions": []}, 1)
+    good = returns("u1", "toolu_sel", pairs((Q_BRANCH, "master")), 2)
+    (event,) = settle([made, good], [SELECTION])
+    assert (event["event"], event["answer"], event["evidence_at"]) == (
+        "answered",
+        "master",
+        "2026-12-18T08:02:00Z",
+    )
+    bad = returns("u1", "toolu_sel", "boom", 2, is_error=True)
+    (event,) = settle([made, bad], [SELECTION])
+    assert (event["event"], event["reason"]) == ("flagged", "selection_not_answered")
+    out = stays_open_after(tmp_path, [SELECTION], [event])
+    assert [r.ask_id for r in out.outstanding] == [SEL_ID]
+    unlisted = returns("u1", "toolu_sel", pairs((Q_BRANCH, "elsewhere")), 2)
+    assert [e["reason"] for e in settle([made, unlisted], [SELECTION])] == [
+        "selection_not_answered"
+    ]
+
+
+@pytest.mark.stand_in
+def test_a_stand_in_dispatch_or_marker_ask_ignores_a_tool_result_with_a_listed_label() -> (
+    None
+):
+    made = uses(
+        "d1",
+        "toolu_dsp",
+        "Bash",
+        {"command": "orca orchestration ask --question 'x'"},
+        1,
+    )
+    dispatch = make_ask(DSP_ID, "dispatch", Q_BRANCH, BRANCHES)
+    reply = returns("u1", "toolu_dsp", "integration", 2)
+    assert settle([made, reply], [dispatch]) == []
+    assert settle([MADE_1, returns("u2", "toolu_x", "approved", 2)], [ASK_1]) == []
+
+
+# ------------------------------------------- the stand-in guard itself (it can fail and can pass)
+
+
+def test_an_unmarked_test_cannot_build_a_successful_result() -> None:
+    with pytest.raises(AssertionError, match="stand_in"):
+        block("integration")
+    assert block("boom", is_error=True)["is_error"] is True  # an error needs no mark
+
+
+@pytest.mark.stand_in
+def test_a_marked_test_can_build_a_successful_result() -> None:
+    assert block("integration")["content"] == "integration"


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none listed by the orchestrator for this task.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/asks/conftest.py b/tests/asks/conftest.py
new file mode 100644
index 000000000..11d69d7cd
--- /dev/null
+++ b/tests/asks/conftest.py
@@ -0,0 +1,20 @@
+"""Marker and flag for the stand-in result fixtures of the decision ledger tests (issue 989)."""
+
+from __future__ import annotations
+
+import pytest
+
+
+def pytest_configure(config):
+    config.addinivalue_line(
+        "markers",
+        "stand_in: builds a successful AskUserQuestion or Dispatch result whose real shape is "
+        "unverified (requirements open item O-2); stays marked until a live capture exists",
+    )
+
+
+@pytest.fixture(autouse=True)
+def _stand_in_flag(request, monkeypatch):
+    """Tell the result builders whether the running test carries ``@pytest.mark.stand_in``."""
+    marked = request.node.get_closest_marker("stand_in") is not None
+    monkeypatch.setenv("ASKS_TEST_STAND_IN", "1" if marked else "0")
diff --git a/tests/asks/test_decision_authority.py b/tests/asks/test_decision_authority.py
index cc6403b17..443a4439c 100644
--- a/tests/asks/test_decision_authority.py
+++ b/tests/asks/test_decision_authority.py
@@ -37,6 +37,7 @@ from superclaude.cli.asks.decision_record import Problem, build_event_id, valida
 from superclaude.cli.asks.decision_store import ReadResult, Source, append, read_source
 from superclaude.cli.asks.relay import format_body
 from superclaude.cli.asks.store import payload_hash
+from tests.asks.test_decision_matching import block, require_stand_in
 from tests.asks.test_decision_store import (
     ASK,
     RECORD_EVIDENCE,
@@ -472,6 +473,8 @@ def user_text(text: str) -> dict:
 
 
 def tool_result(tool_use_id: str, text: str, is_error: bool = False) -> dict:
+    # A result that is not an error is a stand-in: only a test marked stand_in may build one.
+    require_stand_in(is_error)
     return {
         "kind": "tool_result",
         "tool_use_id": tool_use_id,
@@ -650,6 +653,7 @@ def passed_off_as_a_person(events: list[dict], asks: list[dict]) -> list[dict]:
 
 
 @pytest.mark.parametrize("fixture", sorted(FIXTURES))
+@pytest.mark.stand_in
 def test_random_automated_transcripts_produce_zero_closing_events(fixture: str) -> None:
     asks = FIXTURES[fixture]
     count = machine_flags = 0
@@ -678,7 +682,10 @@ def test_every_machine_marker_alone_closes_nothing(fixture: str) -> None:
 
 
 @pytest.mark.parametrize("fixture", sorted(FIXTURES))
-def test_a_worker_session_reply_even_a_person_s_is_never_a_close(fixture: str) -> None:
+@pytest.mark.stand_in
+def test_a_stand_in_worker_session_reply_even_a_person_s_is_never_a_close(
+    fixture: str,
+) -> None:
     """Version 1: the harness sees a close when there is one, and a person's words are none."""
     asks = FIXTURES[fixture]
     ask = asks[0]
@@ -706,6 +713,7 @@ def test_a_worker_session_reply_even_a_person_s_is_never_a_close(fixture: str) -
         )
 
 
+@pytest.mark.stand_in
 def test_the_property_test_fails_when_the_machine_marker_check_is_removed(
     monkeypatch: pytest.MonkeyPatch,
 ) -> None:
@@ -719,6 +727,7 @@ def test_the_property_test_fails_when_the_machine_marker_check_is_removed(
     assert leaked > 20
 
 
+@pytest.mark.stand_in
 def test_the_fold_of_a_tick_that_closed_nothing_leaves_every_ask_open(
     tmp_path: Path,
 ) -> None:
@@ -749,7 +758,8 @@ def test_the_fold_of_a_tick_that_closed_nothing_leaves_every_ask_open(
         assert out.resolved == []
 
 
-def test_a_dispatch_tool_result_closes_nothing_even_when_it_reads_like_an_answer(
+@pytest.mark.stand_in
+def test_a_stand_in_dispatch_tool_result_closes_nothing_even_when_it_reads_like_an_answer(
     tmp_path: Path,
 ) -> None:
     """Requirements 7.7: a Dispatch ask's tool result carries the coordinator's reply, never the
@@ -762,15 +772,10 @@ def test_a_dispatch_tool_result_closes_nothing_even_when_it_reads_like_an_answer
         "options": OPTIONS,
     }  # even a Dispatch ask that lists options
     for text in ("approved", "integration", "q-" + "0" * 6 + ": yes", ""):
-        block = {
-            "type": "tool_result",
-            "tool_use_id": "toolu_dsp1",
-            "content": text,
-            "is_error": False,
-        }
+        result = block(text, "toolu_dsp1", is_error=False)
         for ask in (dispatch, labelled):
             assert (
-                di.selection_answer(block, ask, transcript=TRANSCRIPT_PATH, at=STAMP)
+                di.selection_answer(result, ask, transcript=TRANSCRIPT_PATH, at=STAMP)
                 is None
             )
         events = tick("worker", [tool_result("toolu_dsp1", text)])
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index 4619e3c48..a55b033d3 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -2,12 +2,14 @@
 
 Acceptance check L of the requirements (section 14.3) and the machine-record half of check K.
 The end of the file holds Task 10: the selection-answer path (check M, on a STAND-IN result
-shape, see the note there) and the worker-session flags (check C).
+shape: the tests marked ``@pytest.mark.stand_in``, see the note there) and the worker-session
+flags (check C).
 """
 
 from __future__ import annotations
 
 import hashlib
+import os
 from pathlib import Path
 
 import pytest
@@ -307,10 +309,15 @@ def test_a_hash_check_leaves_a_context_request_alone() -> None:
 # has not been captured from a live transcript: the repository holds none (the only selection
 # result in the tests is the stub ``"content": "ok"`` of tests/sweep/test_asks.py:65, and the paid
 # test tests/paid/test_terminal_asks_real.py never reads one). ``STAND_IN_RESULT`` is the wording
-# the host is believed to use, written from memory. Every test below that reads a successful
-# result builds it through ``STAND_IN_RESULT`` (directly or through ``pairs()``, or a bare label
-# for a single-question ask), so ``grep -n "STAND_IN_RESULT\|pairs(" `` lists all of them; they
-# stay stand-ins until a live capture replaces that one constant and the bare-label cases.
+# the host is believed to use, written from memory. A successful result below is built in one of
+# two stand-in ways: through ``STAND_IN_RESULT`` (directly or through ``pairs()``), or as a bare
+# label such as "master" or "Yes".
+#
+# What the code enforces: a result whose ``is_error`` is not ``True`` can be built only through
+# ``block()`` here or ``tool_result()`` in test_decision_authority.py. Both refuse unless the test
+# carries ``@pytest.mark.stand_in``, which tests/asks/conftest.py registers.
+# ``uv run pytest tests/asks -m stand_in --collect-only -q`` lists those tests. They stay
+# stand-ins until a live capture replaces ``STAND_IN_RESULT`` and the bare labels.
 
 STAND_IN_RESULT = (
     "User has answered your questions: {pairs}. "
@@ -354,7 +361,17 @@ def pairs(*chosen: tuple[str, str]) -> str:
     )
 
 
+def require_stand_in(is_error) -> None:
+    """Refuse to build a result that is not an error outside a test marked ``stand_in``."""
+    if is_error is not True:
+        assert os.environ.get("ASKS_TEST_STAND_IN") == "1", (
+            "this test builds a successful result, a stand-in for an unverified shape: "
+            "mark it @pytest.mark.stand_in"
+        )
+
+
 def block(content, tool_use_id: str = "toolu_sel", **extra) -> dict:
+    require_stand_in(extra.get("is_error"))
     return {
         "type": "tool_result",
         "tool_use_id": tool_use_id,
@@ -404,6 +421,7 @@ def stays_open_after(tmp_path: Path, asks: list[dict], events: list[dict]):
     return fold([("issue-989.jsonl", read_source(path))])
 
 
+@pytest.mark.stand_in
 def test_a_stand_in_result_naming_a_listed_label_answers_with_only_that_label(
     tmp_path: Path,
 ) -> None:
@@ -430,12 +448,14 @@ def test_a_stand_in_result_naming_a_listed_label_answers_with_only_that_label(
     assert [f.name for f in out.flags] == []
 
 
+@pytest.mark.stand_in
 def test_a_stand_in_second_label_gives_its_own_index() -> None:
     event = answer_of(read(SELECTION, pairs((Q_BRANCH, "master"))))
     assert (event["answer"], event["selected_options"]) == ("master", [1])
 
 
-def test_a_bare_label_closes_a_single_question_ask() -> None:
+@pytest.mark.stand_in
+def test_a_stand_in_bare_label_closes_a_single_question_ask() -> None:
     assert answer_of(read(SELECTION, "master"))["answer"] == "master"
     assert answer_of(read(SELECTION, "  master\n"))["answer"] == "master"
 
@@ -444,7 +464,9 @@ def test_a_bare_label_closes_a_single_question_ask() -> None:
     "extra",
     [
         {"is_error": True},
-        {"is_error": "true"},
+        pytest.param(
+            {"is_error": "true"}, marks=pytest.mark.stand_in
+        ),  # not a true error
     ],
 )
 def test_an_is_error_result_stays_open_and_flagged_even_when_it_names_a_label(
@@ -466,12 +488,16 @@ def test_an_is_error_result_stays_open_and_flagged_even_when_it_names_a_label(
     [
         ("The user doesn't want to proceed with this tool use.", {"is_error": True}),
         ("[Request interrupted by user for tool use]", {"is_error": True}),
-        ("The user dismissed the question", {}),
-        ("", {}),
-        (None, {}),
-        ([], {}),
-        ([{"type": "image"}], {}),
-        ([{"type": "text", "text": "integration and master"}], {}),
+        pytest.param("The user dismissed the question", {}, marks=pytest.mark.stand_in),
+        pytest.param("", {}, marks=pytest.mark.stand_in),
+        pytest.param(None, {}, marks=pytest.mark.stand_in),
+        pytest.param([], {}, marks=pytest.mark.stand_in),
+        pytest.param([{"type": "image"}], {}, marks=pytest.mark.stand_in),
+        pytest.param(
+            [{"type": "text", "text": "integration and master"}],
+            {},
+            marks=pytest.mark.stand_in,
+        ),
     ],
 )
 def test_a_rejection_interrupt_or_unreadable_result_flags_and_closes_nothing(
@@ -481,6 +507,7 @@ def test_a_rejection_interrupt_or_unreadable_result_flags_and_closes_nothing(
     assert (event["reason"], event["ask_id"]) == ("selection_not_answered", SEL_ID)
 
 
+@pytest.mark.stand_in
 def test_a_list_result_with_a_listed_label_is_read_like_text() -> None:
     parts = [{"type": "text", "text": pairs((Q_BRANCH, "integration"))}]
     assert answer_of(read(SELECTION, parts))["answer"] == "integration"
@@ -501,6 +528,7 @@ def test_a_list_result_with_a_listed_label_is_read_like_text() -> None:
         "I think integration is best",  # a label inside a sentence
     ],
 )
+@pytest.mark.stand_in
 def test_a_successful_stand_in_result_naming_no_listed_label_stays_open_and_flagged(
     tmp_path: Path, text: str
 ) -> None:
@@ -531,6 +559,7 @@ TWO_QUESTIONS = make_ask(
 )
 
 
+@pytest.mark.stand_in
 def test_two_questions_both_offering_yes_are_not_closed_by_an_unbound_yes(
     tmp_path: Path,
 ) -> None:
@@ -541,6 +570,7 @@ def test_two_questions_both_offering_yes_are_not_closed_by_an_unbound_yes(
     assert [r.ask_id for r in out.outstanding] == [SEL_ID] and out.resolved == []
 
 
+@pytest.mark.stand_in
 def test_two_questions_each_bound_to_its_label_give_one_answer_with_both_labels() -> (
     None
 ):
@@ -554,6 +584,7 @@ def test_two_questions_each_bound_to_its_label_give_one_answer_with_both_labels(
     assert event["event_id"] == f"answered:{SEL_ID}:tu:toolu_sel"
 
 
+@pytest.mark.stand_in
 def test_a_question_list_that_does_not_match_the_asked_options_is_not_read() -> None:
     wrong = {**TWO_QUESTIONS, "options": YES_NO}
     event = flag_of(read(wrong, pairs((Q_ONE, "Yes"), (Q_TWO, "Maybe"))))
@@ -573,12 +604,14 @@ def test_a_question_list_that_does_not_match_the_asked_options_is_not_read() ->
     )  # one text, two questions
 
 
+@pytest.mark.stand_in
 def test_a_multi_select_result_is_not_read_in_version_one() -> None:
     multi = {**SELECTION, "multi_select": True}
     assert isinstance(read(multi, pairs((Q_BRANCH, "integration"))), di.Flag)
 
 
-def test_a_label_listed_twice_in_one_question_is_ambiguous() -> None:
+@pytest.mark.stand_in
+def test_a_stand_in_label_listed_twice_in_one_question_is_ambiguous() -> None:
     twin = make_ask(SEL_ID, "selection", "Pick?", YES_NO + YES_NO[:1])
     assert isinstance(read(twin, pairs(("Pick?", "Yes"))), di.Flag)
     assert isinstance(read(twin, "Yes"), di.Flag)
@@ -589,6 +622,7 @@ def test_a_label_listed_twice_in_one_question_is_ambiguous() -> None:
     "case",
     ["other tool use", "not a result", "marker ask", "dispatch ask", "file ask"],
 )
+@pytest.mark.stand_in
 def test_a_block_that_is_not_the_asks_own_selection_result_is_ignored(
     case: str,
 ) -> None:
@@ -821,6 +855,7 @@ def test_an_ask_older_than_the_records_read_is_a_candidate_until_a_person_speaks
     ]
 
 
+@pytest.mark.stand_in
 def test_a_selection_result_in_a_session_pass_closes_with_the_record_time_only_when_valid(
     tmp_path: Path,
 ) -> None:
@@ -843,7 +878,8 @@ def test_a_selection_result_in_a_session_pass_closes_with_the_record_time_only_w
     ]
 
 
-def test_a_dispatch_or_marker_ask_ignores_a_tool_result_even_with_a_listed_label() -> (
+@pytest.mark.stand_in
+def test_a_stand_in_dispatch_or_marker_ask_ignores_a_tool_result_with_a_listed_label() -> (
     None
 ):
     made = uses(
@@ -857,3 +893,17 @@ def test_a_dispatch_or_marker_ask_ignores_a_tool_result_even_with_a_listed_label
     reply = returns("u1", "toolu_dsp", "integration", 2)
     assert settle([made, reply], [dispatch]) == []
     assert settle([MADE_1, returns("u2", "toolu_x", "approved", 2)], [ASK_1]) == []
+
+
+# ------------------------------------------- the stand-in guard itself (it can fail and can pass)
+
+
+def test_an_unmarked_test_cannot_build_a_successful_result() -> None:
+    with pytest.raises(AssertionError, match="stand_in"):
+        block("integration")
+    assert block("boom", is_error=True)["is_error"] is True  # an error needs no mark
+
+
+@pytest.mark.stand_in
+def test_a_marked_test_can_build_a_successful_result() -> None:
+    assert block("integration")["content"] == "integration"

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=tests/asks/test_decision_matching.py:310 anchor=tests/asks/test_decision_matching.py:436 (`test_a_bare_label_closes_a_single_question_ask` reads a stand-in result and has no `stand_in` in its name; lines 482, 542 and 822 are the same) chk=n,y,n,n family=stand-in-marking fix=rename those tests, or give every stand-in-shape test one shared marker, then fix the comment at lines 310-311, which says every test that reads a successful result is named `..._stand_in_...` covers=keep the test marked until a live capture exists first=start origin=new: The comment claims every such test is named `..._stand_in_...`, but only lines 405, 431 and 502 are; the tests at 436, 482, 542 and 822 read the same stand-in shape without that name.
F2.1 sev=blocking trigger=B4 ac=scope at=tests/asks/test_decision_matching.py:312 anchor=tests/asks/test_decision_matching.py:312 (`so ``grep -n "STAND_IN_RESULT\|pairs(" `` lists all of them`) chk=n,y,n,y family=stand-in-marking fix=name `test_a_bare_label_closes_a_single_question_ask` (line 438) and the bare-label positive control at tests/asks/test_decision_authority.py:700 with `stand_in`, or give every stand-in-shape test one shared marker the comment's grep really finds, then reword lines 310-313 to match covers=keep the test marked until a live capture exists first=A2 origin=fix-induced: The comment at lines 310-313 says one grep lists every test that reads a stand-in result, including the bare-label cases. That grep matches only `STAND_IN_RESULT` and `pairs(`. `test_a_bare_label_closes_a_single_question_ask` (lines 438-440) uses only bare labels, so the grep misses it and its name has no `stand_in`. The same is true of the positive control at tests/asks/test_decision_authority.py:700.

Saved-probe re-check hit locations (may be empty): 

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
