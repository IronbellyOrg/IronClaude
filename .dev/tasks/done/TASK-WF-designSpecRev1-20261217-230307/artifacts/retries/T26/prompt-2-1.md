8a6958d1c94a1dfa4bf1e5c4468a97d863f91044
Review one task for spec compliance.

Task brief: ## Task 26: Add the read-only dashboard adapter and its gated answer contract

Depends on: Task 18

Create `src/superclaude/cli/observe/decision_adapter.py` (the package already holds the observer: `src/superclaude/cli/observe/parse.py`, `commands.py`, `collector.py`, `questions.py` (the retention model of the coordinator-questions panel, which has no closure source: state in the adapter how its rows relate to `QuestionRecord`, so the adapter does not become a second question-row model) and `adapter.py` (the one read-only edge to the Orca CLI); read them first to match how rows are built and how the question payload cap of 400 characters is applied) mapping `decisions-view/1` items to dashboard rows with the fields of requirements section 10.3 (question, ordered options, source worktree, session and Dispatch, asked and discovered times, status, classification, matching warning, source freshness; detail: the verbatim answer, channel and location, answer time, per-pipeline recommendations and measurements) and defining the future `ledger-answer/1` shape (`project_id`, `worktree`, `ask_id`, `expected_payload_hash`, `response_id`, `answer`, optional `selected_options`) with result values `applied`, `ambiguous`, `stale`, `unauthorized`, `unavailable`, `oversized`. While `DASHBOARD_ANSWERS_RELEASED` is False the adapter accepts no answer: it returns a refusal and writes nothing. The adapter makes no Orca write and joins an Orca question to an ask only through an adapter-proven mapping to the detector ask id, never by question text. Create `tests/observe/test_decision_adapter.py`.

Covers: REQ-989003, REQ-989006

Acceptance criteria:
- `uv run pytest tests/observe/test_decision_adapter.py -v` passes: shared rows equal the view items, a source alias maps only through a proven mapping, missing measurements show as unavailable (not zero), no Orca call is made, and a gated answer fixture is refused and writes nothing while the flag is False.
- The dashboard answer path is specified as a contract and refused until released: an authenticated dashboard answer closes the matched entry only after the flag is flipped by the owner, which this plan does not do.
- `uv run pytest tests/observe -q` still passes (no change to the existing observer behavior).
- Package gate (package 7, Task 26): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

AC ids (source order): T26.AC1; T26.AC2; T26.AC3; T26.AC4
T26.AC1 = `uv run pytest tests/observe/test_decision_adapter.py -v` passes: shared rows equal the view items, a source alias maps only through a proven mapping, missing measurements show as unavailable (not zero), no Orca call is made, and a gated answer fixture is refused and writes nothing while the flag is False.
T26.AC2 = The dashboard answer path is specified as a contract and refused until released: an authenticated dashboard answer closes the matched entry only after the flag is flipped by the owner, which this plan does not do.
T26.AC3 = `uv run pytest tests/observe -q` still passes (no change to the existing observer behavior).
T26.AC4 = Package gate (package 7, Task 26): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 8a6958d1c94a1dfa4bf1e5c4468a97d863f91044
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/decision_adapter.py b/src/superclaude/cli/observe/decision_adapter.py
new file mode 100644
index 000000000..5de972ace
--- /dev/null
+++ b/src/superclaude/cli/observe/decision_adapter.py
@@ -0,0 +1,345 @@
+"""Read-only dashboard adapter of the outstanding-decision ledger (issue 989, requirements 10.3).
+
+Two jobs, both without any I/O:
+
+* ``dashboard_rows`` maps the ``decisions-view/1`` items that ``asks.decision_view.build_view``
+  returns to dashboard rows with the fields of requirements 10.3. A row copies the view item's
+  fields unchanged (``SHARED_FIELDS``): status, age and time to answer are never derived a second
+  time here. A value the view does not hold shows as ``UNAVAILABLE``, a marker that is neither
+  zero nor an empty string (requirements 10.4: absent data is "shown as unavailable, not
+  simulated").
+* ``submit_answer`` is the future ``ledger-answer/1`` entry point. While
+  ``decision_record.DASHBOARD_ANSWERS_RELEASED`` is False (version 1; read at call time, never
+  copied, never flipped here) it accepts no answer: it returns the refusal ``dashboard_not_released``
+  (the token requirements 7.1 gives ``asks answer --channel dashboard``; it is none of the six
+  result values, which requirement 10.3 defines for the released path) and touches nothing.
+
+The observer's rules hold here too. No Orca call: this module does not import ``adapter.py``,
+``subprocess`` or ``os``, takes no runner and writes no file. No closing writer exists in this
+plan, so even with the flag True the answer path stops at validation and returns ``unavailable``
+(requirements 10.3: an unavailable canonical source "applies nothing"); ``applied`` is never
+returned by this module.
+
+Relation to ``questions.py``: ``QuestionRecord`` stays the one model of an Orca question row
+(retained by ``(Run id, message.id)``, with no closure source, so it never closes anything). This
+module builds no question row and keeps no copy of one. An Orca question reaches an ask only
+through ``proven``: a mapping from the question key ``QuestionRecord.key`` to the detector ask id,
+which the caller has proven (requirements 10.3: "only after an adapter proves its mapping to the
+detector ask id. Never join by question text."). A key without a proof, or a proof naming an ask
+the view does not hold, joins nothing. ``question_line`` applies the 400 character payload cap of
+``parse._read_payload`` (``ASK_CAP``, the same sanitize, strip and ``...`` cut) to the one-line
+form of the question; the verbatim question stays in ``question`` (requirements 10.3: "the exact
+question").
+"""
+
+from __future__ import annotations
+
+import re
+from collections.abc import Mapping
+from dataclasses import dataclass
+from typing import Any
+
+from superclaude.cli.asks import decision_record
+from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES, PIPELINES
+from superclaude.cli.asks.decision_view import SCHEMA as VIEW_SCHEMA
+from superclaude.cli.observe.parse import ASK_CAP
+from superclaude.cli.observe.sanitize import sanitize
+
+UNAVAILABLE = (
+    "UNAVAILABLE"  # a measurement or fact the view does not hold (never 0, never "")
+)
+
+# View item fields copied into a row unchanged (requirements 10.2 and 10.3).
+SHARED_FIELDS = (
+    "code",
+    "ask_id",
+    "worktree",
+    "session",
+    "run",
+    "dispatch",
+    "kind",
+    "question",
+    "options",
+    "payload_hash",
+    "source",
+    "asked_at",
+    "age_s",
+    "status",
+    "flags",
+    "flag_words",
+    "possible_duplicates",
+    "source_retired",
+    "category",
+    "complexity",
+)
+
+# ------------------------------------------------------------------ the dashboard rows
+
+
+def question_line(text: Any) -> str:
+    """The one-line display form of a question, cut as ``parse._read_payload`` cuts ``ask``.
+
+    ``UNAVAILABLE`` when there is no text (an ask whose ``asked`` line is not in any source).
+    """
+    if not isinstance(text, str):
+        return UNAVAILABLE
+    line = sanitize(text, "line").strip()
+    if not line:
+        return UNAVAILABLE
+    return line if len(line) <= ASK_CAP else line[: ASK_CAP - 3] + "..."
+
+
+def _mark(value: Any) -> Any:
+    """``value``, or ``UNAVAILABLE`` when the view holds none. A real 0 or "" is kept."""
+    return UNAVAILABLE if value is None else value
+
+
+def _freshness(view: Mapping, item: Mapping) -> dict:
+    """Where the item was read from and how current that read is (requirements 10.2 ``sources``)."""
+    found = next((s for s in view["sources"] if s["name"] == item["source"]), None)
+    return {
+        "name": _mark(item["source"]),
+        "path": found["path"] if found else None,
+        "read_from": _mark(found["read_from"] if found else None),
+        "status": _mark(found["status"] if found else None),
+        "scan_at": _mark(view["scan_at"]),
+        "generated_at": view["generated_at"],
+        "complete": view["complete"],
+        "coverage": list(view["coverage"]),
+    }
+
+
+def _pipelines(decided: list) -> list[dict]:
+    """The Decide results of one ask, grouped by pipeline in ``PIPELINES`` order.
+
+    A pipeline with no result still gets one entry, every field ``UNAVAILABLE``, so a missing
+    measurement is never read as zero. Results are copied as the view holds them.
+    """
+    out: list[dict] = []
+    for pipeline in PIPELINES:
+        results = [d for d in decided if d.get("pipeline") == pipeline]
+        for d in results:
+            out.append(
+                {
+                    "pipeline": pipeline,
+                    "config": d["config"],
+                    "attempt": d["attempt"],
+                    "status": _mark(d.get("status")),
+                    "recommendation": _mark(d.get("answer")),
+                    "tokens": _mark(d.get("tokens")),
+                    "seconds": _mark(d.get("seconds")),
+                    "result_ref": _mark(d.get("result_ref")),
+                    "at": d.get("at"),
+                    "by": d.get("by"),
+                    "event_id": d.get("event_id"),
+                }
+            )
+        if not results:
+            out.append(
+                {
+                    "pipeline": pipeline,
+                    "config": UNAVAILABLE,
+                    "attempt": UNAVAILABLE,
+                    "status": UNAVAILABLE,
+                    "recommendation": UNAVAILABLE,
+                    "tokens": UNAVAILABLE,
+                    "seconds": UNAVAILABLE,
+                    "result_ref": UNAVAILABLE,
+                    "at": None,
+                    "by": None,
+                    "event_id": None,
+                }
+            )
+    return out
+
+
+def _detail(item: Mapping) -> dict:
+    """The row detail (requirements 10.3): the human answer verbatim, its channel and location,
+    its time, and the separate per-pipeline recommendations and measurements.
+
+    The answer fields are None while the ask is open or withdrawn without an answer; they are
+    copied from ``item["answer"]``, so time to answer and its reason are the fold's own values.
+    """
+    answer = item["answer"] or {}
+    return {
+        "answer": answer.get("answer"),
+        "channel": answer.get("channel"),
+        "location": answer.get("evidence"),
+        "answer_at": answer.get("evidence_at"),
+        "match": answer.get("match"),
+        "time_to_answer_s": answer.get("time_to_answer_s"),
+        "time_to_answer_reason": answer.get("time_to_answer_reason"),
+        "pipelines": _pipelines(item["decided"]),
+    }
+
+
+def dashboard_rows(
+    view: Mapping, proven: Mapping[tuple, str] | None = None
+) -> list[dict]:
+    """One dashboard row per ``decisions-view/1`` item, in the view's order.
+
+    A row holds ``SHARED_FIELDS`` unchanged plus: ``question_line`` (the capped one-line form),
+    ``discovered_at`` (always ``UNAVAILABLE``: an item carries no record time of its ``asked``
+    event, only ``asked_at``; requirements 5.3 says ``asked_at`` is "never scan time" and gives no
+    rule for a discovered time, so the adapter does not stand the scan time in for it),
+    ``matching_warning`` (the item's flags, candidate words and possible duplicates, as the view
+    holds them), ``source_freshness``, ``source_aliases`` (the Orca question keys the caller has
+    proven for this ask, ``[{"run", "message_id"}]``) and ``detail``.
+
+    ``proven`` maps an Orca question key ``(Run id, message id)`` to a detector ask id. It is the
+    only way a question joins an ask; text is never compared.
+    """
+    if view.get("schema") != VIEW_SCHEMA:
+        raise ValueError(f"not a {VIEW_SCHEMA} view: {view.get('schema')!r}")
+    aliases: dict[str, list[dict]] = {}
+    for key, ask_id in sorted((proven or {}).items(), key=lambda kv: repr(kv[0])):
+        if isinstance(key, tuple) and len(key) == 2 and isinstance(ask_id, str):
+            aliases.setdefault(ask_id, []).append({"run": key[0], "message_id": key[1]})
+    rows = []
+    for item in view["items"]:
+        row = {name: item[name] for name in SHARED_FIELDS}
+        row.update(
+            question_line=question_line(item["question"]),
+            discovered_at=UNAVAILABLE,
+            matching_warning={
+                "flags": item["flags"],
+                "words": item["flag_words"],
+                "possible_duplicates": item["possible_duplicates"],
+            },
+            source_freshness=_freshness(view, item),
+            source_aliases=aliases.get(item["ask_id"], []),
+            detail=_detail(item),
+        )
+        rows.append(row)
+    return rows
+
+
+def item_for_question(
+    view: Mapping, key: tuple, proven: Mapping[tuple, str] | None
+) -> Mapping | None:
+    """The view item an Orca question joins, or None.
+
+    ``key`` is ``QuestionRecord.key``. The join goes only through ``proven``; two questions with
+    the same text, or an ask with the same text as a question, never join without it.
+    """
+    ask_id = (proven or {}).get(key)
+    if not isinstance(ask_id, str):
+        return None
+    return next((i for i in view["items"] if i["ask_id"] == ask_id), None)
+
+
+# ------------------------------------------------- the future answer contract (ledger-answer/1)
+
+ANSWER_SCHEMA = "ledger-answer/1"
+# The result values of requirements 10.3 (the released path). ``applied`` is never returned here.
+RESULTS = ("applied", "ambiguous", "stale", "unauthorized", "unavailable", "oversized")
+NOT_RELEASED = (
+    "dashboard_not_released"  # the refusal while the flag is False (7.1, 10.1)
+)
+INVALID = (
+    "invalid_request"  # a request that is not a ledger-answer/1 (released path only)
+)
+
+ANSWER_REQUIRED = (
+    "project_id",
+    "worktree",
+    "ask_id",
+    "expected_payload_hash",
+    "response_id",
+    "answer",
+)
+ANSWER_OPTIONAL = ("selected_options",)
+_HASH = re.compile(r"[0-9a-f]{64}")
+
+
+@dataclass(frozen=True)
+class LedgerAnswer:
+    """``ledger-answer/1`` (requirements 10.3). The adapter adds actor, time and the verified
+    origin receipt server-side; the client does not send them."""
+
+    project_id: str
+    worktree: str  # registered worktree name
+    ask_id: str
+    expected_payload_hash: str  # the ``asked`` payload hash the client saw
+    response_id: str  # one id per human response; a retry repeats it
+    answer: str
+    selected_options: tuple[int, ...] | None = None  # zero-based option indices
+
+
+@dataclass(frozen=True)
+class AnswerResult:
+    """``result`` is one of ``RESULTS``, ``NOT_RELEASED`` or ``INVALID``. Nothing is applied by
+    this module, so ``event_id`` is always None."""
+
+    result: str
+    reason: str = ""
+    response_id: str | None = None
+    event_id: str | None = None
+
+
+def validate_answer(raw: Any) -> LedgerAnswer | str:
+    """The ``LedgerAnswer`` of ``raw``, or the reason ``raw`` is not a ``ledger-answer/1``.
+
+    Reasons: ``not_object``, ``missing_field:<key>``, ``bad_field:<key>``, ``unknown_field:<key>``.
+    """
+    if not isinstance(raw, Mapping):
+        return "not_object"
+    for key in ANSWER_REQUIRED:
+        if key not in raw:
+            return f"missing_field:{key}"
+    for key in raw:
+        if key not in ANSWER_REQUIRED + ANSWER_OPTIONAL:
+            return f"unknown_field:{key}"
+    for key in ANSWER_REQUIRED:
+        value = raw[key]
+        if not isinstance(value, str) or (key != "answer" and not value):
+            return f"bad_field:{key}"
+    if _HASH.fullmatch(raw["expected_payload_hash"]) is None:
+        return "bad_field:expected_payload_hash"
+    chosen = raw.get("selected_options")
+    if chosen is not None and not (
+        isinstance(chosen, (list, tuple))
+        and all(
+            isinstance(i, int) and not isinstance(i, bool) and i >= 0 for i in chosen
+        )
+    ):
+        return "bad_field:selected_options"
+    return LedgerAnswer(
+        **{key: raw[key] for key in ANSWER_REQUIRED},
+        selected_options=None if chosen is None else tuple(chosen),
+    )
+
+
+def submit_answer(
+    raw: Any, view: Mapping, *, authenticated: bool = False
+) -> AnswerResult:
+    """Accept no dashboard answer while ``DASHBOARD_ANSWERS_RELEASED`` is False; write nothing.
+
+    Released path (specified, not built: this plan never releases it), in this order:
+    a malformed request is ``invalid_request``; an answer whose UTF-8 text alone exceeds
+    ``MAX_EVENT_BYTES`` is ``oversized`` (requirements 6.4); a caller without the released
+    authentication proof is ``unauthorized``; an ask the view does not hold is ``unavailable``;
+    an ``expected_payload_hash`` that differs from the view item's is ``stale`` (the
+    ``hash_mismatch`` case). Anything that passes is still ``unavailable``: no canonical writer is
+    connected here, and requirements 10.3 says an unavailable source "applies nothing". The
+    ``ambiguous`` value belongs to the released writer's code matching and is not produced here.
+    This function has no path, no file and no runner, so none of these results writes anything.
+    """
+    if (
+        not decision_record.DASHBOARD_ANSWERS_RELEASED
+    ):  # read at call time, never copied
+        return AnswerResult(NOT_RELEASED, "DASHBOARD_ANSWERS_RELEASED is False")
+    answer = validate_answer(raw)
+    if isinstance(answer, str):
+        return AnswerResult(INVALID, answer)
+    sent = answer.response_id
+    if len(answer.answer.encode("utf-8", "surrogatepass")) > MAX_EVENT_BYTES:
+        return AnswerResult("oversized", "answer is over MAX_EVENT_BYTES", sent)
+    if not authenticated:
+        return AnswerResult("unauthorized", "no released authentication proof", sent)
+    item = next((i for i in view["items"] if i["ask_id"] == answer.ask_id), None)
+    if item is None:
+        return AnswerResult("unavailable", "ask not in the view", sent)
+    if answer.expected_payload_hash != item["payload_hash"]:
+        return AnswerResult("stale", "hash_mismatch", sent)
+    return AnswerResult("unavailable", "no canonical writer connected", sent)
diff --git a/tests/observe/test_decision_adapter.py b/tests/observe/test_decision_adapter.py
new file mode 100644
index 000000000..9268bd1ac
--- /dev/null
+++ b/tests/observe/test_decision_adapter.py
@@ -0,0 +1,615 @@
+"""The read-only dashboard adapter of the outstanding-decision ledger (issue 989, Task 26;
+requirements 10.2, 10.3 and 7.1).
+
+Every view is built with the real fold and the real ``build_view`` over real events written by the
+real ``append`` into files under ``tmp_path``; the ``root`` fixture asserts that every writable root
+is temporary (M-7). The ``_subprocess_guard`` of ``tests/observe/conftest.py`` is on for every test.
+"""
+
+from __future__ import annotations
+
+import ast
+import hashlib
+import json
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decision_record
+from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES, PIPELINES
+from superclaude.cli.observe import adapter as orca_adapter
+from superclaude.cli.observe import decision_adapter as da
+from superclaude.cli.observe.parse import ASK_CAP, parse_questions
+from superclaude.cli.observe.questions import merge_questions
+from tests.asks.test_decision_store import ASK, COORD, T2, W, ask_event, close_event
+from tests.asks.test_decision_view import (
+    OPTIONS,
+    aid,
+    classified,
+    decided,
+    flagged,
+    hash_of,
+    read_all,
+    view_of,
+)
+from tests.observe.conftest import (
+    QRUN,
+    make_question_envelope,
+    make_question_rows,
+    question_payload,
+)
+
+ADAPTER_PATH = Path(da.__file__)
+
+
+@pytest.fixture
+def root(tmp_path: Path) -> Path:
+    path = tmp_path / "worktrees"
+    path.mkdir()
+    assert (
+        tmp_path.resolve() in path.resolve().parents
+    )  # every writable root is temporary
+    return path
+
+
+def tree_state(base: Path) -> dict:
+    """Every path under ``base`` with the digest of its bytes (a directory has None)."""
+    return {
+        str(p.relative_to(base)): (
+            None if p.is_dir() else hashlib.sha256(p.read_bytes()).hexdigest()
+        )
+        for p in sorted(base.rglob("*"))
+    }
+
+
+def row_of(rows: list, ask_id: str) -> dict:
+    """The row of ``ask_id`` (the view orders by ask time, then ask id)."""
+    [row] = [r for r in rows if r["ask_id"] == ask_id]
+    return row
+
+
+def mixed_view(root: Path, **kw) -> dict:
+    """Open, answered and classified asks, with flags and Decide results, as one view."""
+    pairs = read_all(
+        root,
+        {
+            W: [
+                ask_event(
+                    1, options=OPTIONS, dispatch="msg_42", run="run_7", question="Q1?"
+                ),
+                ask_event(2, question="Question 2?\nsecond line"),
+                ask_event(3),
+                classified(1),
+                flagged(1, "unverified_source", "yes, approve it", "r1"),
+                close_event("answered", aid(2), "rec2", answer="Ünï 'q'\n done"),
+                decided(2, "quick"),
+                decided(2, "deep", answer="master"),
+            ],
+            COORD: [],
+        },
+    )
+    return view_of(
+        pairs,
+        history=True,
+        scan_at="2026-12-18T09:55:00Z",
+        locations={W: (str(root / W), "mirror")},
+        **kw,
+    )
+
+
+# ======================================================================== the shared rows
+
+
+def test_shared_rows_equal_the_view_items(root):
+    view = mixed_view(root)
+    rows = da.dashboard_rows(view)
+
+    assert [r["ask_id"] for r in rows] == [i["ask_id"] for i in view["items"]]
+    assert len(rows) == 3
+    for row, item in zip(rows, view["items"], strict=True):
+        for name in da.SHARED_FIELDS:
+            assert row[name] == item[name], name  # the same field, no second derivation
+        if item["answer"] is not None:  # the fold's own time to answer, copied
+            detail = row["detail"]
+            assert detail["time_to_answer_s"] == item["answer"]["time_to_answer_s"]
+            assert (
+                detail["time_to_answer_reason"]
+                == (item["answer"]["time_to_answer_reason"])
+            )
+    assert set(da.SHARED_FIELDS) <= set(view["items"][0])
+    json.dumps(rows)  # plain data
+
+
+def test_a_row_shows_the_fields_of_requirements_10_3(root):
+    view = mixed_view(root)
+    rows = da.dashboard_rows(view)
+    first, answered, plain = (row_of(rows, aid(n)) for n in (1, 2, 3))
+
+    assert list(first) == [*da.SHARED_FIELDS] + [
+        "question_line",
+        "discovered_at",
+        "matching_warning",
+        "source_freshness",
+        "source_aliases",
+        "detail",
+    ]
+    # the exact question and the ordered options, never reworded
+    assert first["question"] == "Q1?" and first["options"] == OPTIONS
+    assert answered["question"] == "Question 2?\nsecond line"
+    assert answered["question_line"] == "Question 2? second line"  # display form only
+    assert (first["worktree"], first["session"], first["dispatch"]) == (
+        "issue-989",
+        "6f1c2d40",
+        "msg_42",
+    )
+    assert first["run"] == "run_7" and first["asked_at"] == "2026-12-17T19:00:00Z"
+    assert (
+        first["discovered_at"] == da.UNAVAILABLE
+    )  # the view item holds no record time
+    assert (first["status"], answered["status"]) == ("open", "answered")
+    assert (first["category"], first["complexity"]) == ("scope", "small")
+    assert (plain["category"], plain["complexity"]) == (None, None)
+    assert first["matching_warning"] == {
+        "flags": ["unverified_source"],
+        "words": ["yes, approve it"],
+        "possible_duplicates": [],
+    }
+    assert first["source_freshness"] == {
+        "name": W,
+        "path": str(root / W),
+        "read_from": "mirror",
+        "status": "ok",
+        "scan_at": "2026-12-18T09:55:00Z",
+        "generated_at": view["generated_at"],
+        "complete": True,
+        "coverage": [],
+    }
+
+
+def test_the_detail_shows_the_answer_verbatim_with_channel_location_and_time(root):
+    rows = da.dashboard_rows(mixed_view(root))
+    answered, plain = row_of(rows, aid(2)), row_of(rows, aid(3))
+
+    detail = answered["detail"]
+    assert detail["answer"] == "Ünï 'q'\n done"  # exact bytes, never sanitized
+    assert detail["channel"] == "chat" and detail["match"] == "bound_code"
+    assert detail["location"] == {
+        "record_uuid": "rec2",
+        "transcript": "/home/coder/.claude/projects/-x/6f1c2d40.jsonl",
+    }
+    assert detail["answer_at"] == T2
+    assert detail["time_to_answer_s"] == 20 * 60 + 41
+    assert detail["time_to_answer_reason"] is None
+    # an open ask has no answer; that is not a missing measurement
+    assert plain["detail"]["answer"] is None and plain["detail"]["channel"] is None
+
+
+def test_an_ask_without_an_asked_line_is_shown_as_unavailable_not_empty(root):
+    view = view_of(
+        read_all(root, {W: [close_event("answered", ASK, "rec1")]}), history=True
+    )
+    [row] = da.dashboard_rows(view)
+
+    assert row["question"] is None and row["question_line"] == da.UNAVAILABLE
+    assert row["source_freshness"]["name"] == da.UNAVAILABLE
+    assert row["source_freshness"]["status"] == da.UNAVAILABLE
+    assert row["detail"]["answer"] == "approved"
+
+
+def test_source_freshness_is_unavailable_when_the_view_has_no_scan_time(root):
+    view = view_of(read_all(root, {W: [ask_event(1)]}))
+    [row] = da.dashboard_rows(view)
+
+    assert row["source_freshness"]["scan_at"] == da.UNAVAILABLE
+    assert row["source_freshness"]["read_from"] == "source"
+
+
+def test_the_coverage_labels_and_completeness_pass_through(root):
+    pairs = read_all(root, {W: [ask_event(1)]})
+    [row] = da.dashboard_rows(view_of(pairs, labels=["cursor_behind"]))
+
+    assert row["source_freshness"]["coverage"] == ["cursor_behind"]
+    assert row["source_freshness"]["complete"] is False
+
+
+def test_a_view_of_another_schema_is_refused(root):
+    view = view_of(read_all(root, {W: [ask_event(1)]}))
+    with pytest.raises(ValueError, match="decisions-view/1"):
+        da.dashboard_rows({**view, "schema": "decisions-view/2"})
+
+
+# ======================================================================== source aliases
+
+
+def orca_questions(n: int, text: str):
+    """Retained Orca question records (the real parser and store) whose payload text is ``text``."""
+    rows = make_question_rows(n, payload=question_payload(question=text))
+    parsed = parse_questions(make_question_envelope(rows), "ns", 1, QRUN, link=True)
+    return merge_questions(None, parsed.rows, 1, False, True, QRUN).records
+
+
+def test_a_source_alias_maps_only_through_a_proven_mapping(root):
+    # two asks and two Orca questions that all carry the same text
+    pairs = read_all(
+        root,
+        {W: [ask_event(1, question="Same?"), ask_event(2, question="Same?")]},
+    )
+    view = view_of(pairs)
+    one, two = orca_questions(2, "Same?")
+    assert (
+        one.question.ask == two.question.ask == "Same?" == view["items"][0]["question"]
+    )
+
+    # equal text and no mapping: nothing joins
+    for proven in (None, {}):
+        assert all(r["source_aliases"] == [] for r in da.dashboard_rows(view, proven))
+        assert da.item_for_question(view, one.key, proven) is None
+        assert da.item_for_question(view, two.key, proven) is None
+
+    # a proof joins the one question it names and no other, whatever the text says
+    proven = {one.key: aid(2)}
+    rows = da.dashboard_rows(view, proven)
+    first, second = row_of(rows, aid(1)), row_of(rows, aid(2))
+    assert first["source_aliases"] == []
+    assert second["source_aliases"] == [{"run": QRUN, "message_id": one.key[1]}]
+    assert da.item_for_question(view, one.key, proven)["ask_id"] == aid(2)
+    assert da.item_for_question(view, two.key, proven) is None
+
+    # a proof of an ask the view does not hold, or a proven key with other text, joins by proof only
+    assert da.item_for_question(view, one.key, {one.key: "ask1:nope"}) is None
+    other = orca_questions(1, "A different question?")[0]
+    assert da.item_for_question(view, other.key, {other.key: ASK})["ask_id"] == ASK
+    assert all(
+        r["source_aliases"] == []
+        for r in da.dashboard_rows(view, {one.key: "ask1:nope"})
+    )
+
+
+def test_two_proven_keys_for_one_ask_are_both_listed_in_a_stable_order(root):
+    view = view_of(read_all(root, {W: [ask_event(1)]}))
+    one, two = orca_questions(2, "x")
+    [row] = da.dashboard_rows(view, {two.key: ASK, one.key: ASK})
+
+    assert [a["message_id"] for a in row["source_aliases"]] == sorted(
+        [one.key[1], two.key[1]]
+    )
+
+
+# ================================================================== missing measurements
+
+
+def test_missing_measurements_show_as_unavailable_and_never_as_zero(root):
+    empty = decided(1, "deep")
+    empty.update(answer=None, tokens=None, seconds=None, result_ref=None, status=None)
+    zero = decided(1, "standard")
+    zero.update(tokens=0, seconds=0, answer="")
+    pairs = read_all(root, {W: [ask_event(1), empty, zero]})
+
+    [row] = da.dashboard_rows(view_of(pairs, decided=True))
+
+    pipelines = row["detail"]["pipelines"]
+    assert [p["pipeline"] for p in pipelines] == list(
+        PIPELINES
+    )  # quick, standard, deep
+    quick, standard, deep = pipelines
+    for name in ("status", "recommendation", "tokens", "seconds", "result_ref"):
+        assert deep[name] == da.UNAVAILABLE and deep[name] != 0 and deep[name] != ""
+    # a real zero and a real empty answer are measurements, not missing
+    assert standard["tokens"] == 0 and standard["tokens"] is not da.UNAVAILABLE
+    assert standard["seconds"] == 0 and standard["recommendation"] == ""
+    # no result at all for a pipeline: every field is unavailable, the result is not a row of zeros
+    for name in ("config", "attempt", "status", "recommendation", "tokens", "seconds"):
+        assert quick[name] == da.UNAVAILABLE
+    assert quick["event_id"] is None
+    json.dumps(row)
+
+
+def test_results_that_are_present_are_copied_and_kept_per_pipeline(root):
+    pairs = read_all(
+        root,
+        {W: [ask_event(1), decided(1, "quick"), decided(1, "deep", answer="master")]},
+    )
+    [row] = da.dashboard_rows(view_of(pairs, decided=True))
+
+    quick, standard, deep = row["detail"]["pipelines"]
+    assert (quick["recommendation"], quick["tokens"], quick["seconds"]) == (
+        "integration",
+        120,
+        4.5,
+    )
+    assert deep["recommendation"] == "master" and deep["status"] == "succeeded"
+    assert quick["by"] == "decide:test" and quick["event_id"].startswith("decided:")
+    assert standard["recommendation"] == da.UNAVAILABLE  # the pipeline never ran
+
+
+def test_decide_results_hidden_by_the_view_show_as_unavailable(root):
+    # build_view hides the Decide results of an open ask unless asked: the adapter adds nothing
+    pairs = read_all(root, {W: [ask_event(1), decided(1, "quick")]})
+    [row] = da.dashboard_rows(view_of(pairs))
+
+    assert all(p["tokens"] == da.UNAVAILABLE for p in row["detail"]["pipelines"])
+
+
+# ===================================================================== no Orca call at all
+
+
+def test_no_orca_call_is_made(root, monkeypatch):
+    calls: list[str] = []
+
+    def trap(name):
+        def refuse(*args, **kwargs):
+            calls.append(name)
+            raise AssertionError(f"{name} was called")
+
+        return refuse
+
+    import os
+    import shutil
+    import subprocess
+
+    for owner, names in (
+        (subprocess, ("Popen", "run", "call", "check_call", "check_output")),
+        (os, ("system", "popen", "execvp", "spawnvp")),
+        (shutil, ("which",)),
+        (
+            orca_adapter,
+            ("production_runner", "_find_orca", "build_argv", "build_question_argv"),
+        ),
+        (orca_adapter.LiveSource, ("discover", "read_pages", "read_questions")),
+    ):
+        for name in names:
+            monkeypatch.setattr(owner, name, trap(f"{owner.__name__}.{name}"))
+
+    view = mixed_view(root)
+    one, two = orca_questions(2, "Q1?")
+    rows = da.dashboard_rows(view, {one.key: aid(1)})
+    da.item_for_question(view, two.key, {})
+    good = {
+        "project_id": "p",
+        "worktree": "issue-989",
+        "ask_id": aid(1),
+        "expected_payload_hash": hash_of(1),
+        "response_id": "r1",
+        "answer": "yes",
+    }
+    da.submit_answer(good, view, authenticated=True)
+    monkeypatch.setattr(decision_record, "DASHBOARD_ANSWERS_RELEASED", True)
+    da.submit_answer(good, view, authenticated=True)
+
+    assert rows and calls == []
+
+
+def test_the_adapter_module_imports_nothing_that_can_call_orca_or_write():
+    tree = ast.parse(ADAPTER_PATH.read_text(encoding="utf-8"))
+    imported = set()
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Import):
+            imported.update(a.name for a in node.names)
+        elif isinstance(node, ast.ImportFrom):
+            imported.add(node.module or "")
+            imported.update(f"{node.module}.{a.name}" for a in node.names)
+    assert not imported & {"subprocess", "os", "shutil", "pathlib", "io", "tempfile"}
+    assert "superclaude.cli.observe.adapter" not in imported  # the one edge to Orca
+    assert not [i for i in imported if i.startswith("superclaude.cli.engine")]
+    # no call that opens, writes or flips anything
+    called = {
+        n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
+        for n in ast.walk(tree)
+        if isinstance(n, ast.Call)
+    }
+    assert not called & {
+        "open",
+        "write",
+        "write_text",
+        "write_bytes",
+        "mkdir",
+        "unlink",
+    }
+    # it reads the release flag and never assigns it
+    for node in ast.walk(tree):
+        if isinstance(node, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
+            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
+            assert not [
+                t
+                for t in targets
+                if getattr(t, "attr", getattr(t, "id", ""))
+                == "DASHBOARD_ANSWERS_RELEASED"
+            ]
+
+
+# ============================================================== the ledger-answer/1 contract
+
+GOOD = {
+    "project_id": "github:ironbellyorg/ironclaude",
+    "worktree": "issue-989",
+    "ask_id": aid(1),
+    "expected_payload_hash": hash_of(1),
+    "response_id": "resp-0001",
+    "answer": "integration",
+}
+
+
+def test_the_ledger_answer_shape_and_result_values_are_specified():
+    assert da.ANSWER_SCHEMA == "ledger-answer/1"
+    assert da.RESULTS == (
+        "applied",
+        "ambiguous",
+        "stale",
+        "unauthorized",
+        "unavailable",
+        "oversized",
+    )
+    assert da.ANSWER_REQUIRED + da.ANSWER_OPTIONAL == (
+        "project_id",
+        "worktree",
+        "ask_id",
+        "expected_payload_hash",
+        "response_id",
+        "answer",
+        "selected_options",
+    )
+    assert list(da.LedgerAnswer.__dataclass_fields__) == list(
+        da.ANSWER_REQUIRED + da.ANSWER_OPTIONAL
+    )
+    # the refusal of the unreleased path is the CLI's token, none of the six values
+    assert da.NOT_RELEASED == "dashboard_not_released"
+    assert da.NOT_RELEASED not in da.RESULTS and da.INVALID not in da.RESULTS
+
+
+def test_validate_answer_accepts_the_shape_and_names_what_is_wrong():
+    ok = da.validate_answer(GOOD)
+    assert ok == da.LedgerAnswer(**GOOD) and ok.selected_options is None
+    assert da.validate_answer(
+        {**GOOD, "selected_options": [0, 2]}
+    ).selected_options == (
+        0,
+        2,
+    )
+    assert (
+        da.validate_answer({**GOOD, "answer": ""}).answer == ""
+    )  # the text is the person's
+
+    assert da.validate_answer([GOOD]) == "not_object"
+    for key in da.ANSWER_REQUIRED:
+        broken = {k: v for k, v in GOOD.items() if k != key}
+        assert da.validate_answer(broken) == f"missing_field:{key}"
+    assert da.validate_answer({**GOOD, "actor": "x"}) == "unknown_field:actor"
+    for key in ("project_id", "worktree", "ask_id", "response_id"):
+        assert da.validate_answer({**GOOD, key: ""}) == f"bad_field:{key}"
+        assert da.validate_answer({**GOOD, key: 7}) == f"bad_field:{key}"
+    assert da.validate_answer({**GOOD, "answer": None}) == "bad_field:answer"
+    for bad_hash in ("abc", "G" * 64, "A" * 64, hash_of(1) + "0"):
+        assert da.validate_answer({**GOOD, "expected_payload_hash": bad_hash}) == (
+            "bad_field:expected_payload_hash"
+        )
+    for bad in ("0", [True], [-1], [1.5], ["0"]):
+        assert da.validate_answer({**GOOD, "selected_options": bad}) == (
+            "bad_field:selected_options"
+        )
+
+
+def test_a_gated_answer_is_refused_and_writes_nothing_while_the_flag_is_false(
+    root, tmp_path
+):
+    view = mixed_view(root)
+    assert decision_record.DASHBOARD_ANSWERS_RELEASED is False
+    before = tree_state(tmp_path)
+    assert W in {
+        Path(p).name for p in before
+    }  # the ledger files are there to be compared
+
+    inputs = [
+        GOOD,
+        {**GOOD, "selected_options": [0]},
+        {**GOOD, "expected_payload_hash": hash_of(9)},  # would be stale if released
+        {**GOOD, "answer": "x" * (MAX_EVENT_BYTES + 1)},  # would be oversized
+        {"nonsense": 1},
+        [],
+        None,
+    ]
+    for raw in inputs:
+        for authenticated in (False, True):
+            result = da.submit_answer(raw, view, authenticated=authenticated)
+            assert result.result == "dashboard_not_released"
+            assert result.result not in da.RESULTS  # never applied, never a close
+            assert result.event_id is None
+
+    assert tree_state(tmp_path) == before  # no ledger line, no file, no folder
+    assert (
+        decision_record.DASHBOARD_ANSWERS_RELEASED is False
+    )  # the adapter never flips it
+
+
+def test_the_flag_is_read_at_call_time_and_the_later_validation_path_is_specified(
+    root, tmp_path, monkeypatch
+):
+    pairs = read_all(root, {W: [ask_event(1)]})
+    view = view_of(pairs)
+    before = tree_state(tmp_path)
+
+    def submit(raw, **kw):
+        return da.submit_answer(raw, view, **kw)
+
+    assert submit(GOOD, authenticated=True).result == "dashboard_not_released"
+    monkeypatch.setattr(
+        decision_record, "DASHBOARD_ANSWERS_RELEASED", True
+    )  # test only
+
+    # stale: the client saw another payload hash (the hash_mismatch case)
+    stale = submit({**GOOD, "expected_payload_hash": hash_of(9)}, authenticated=True)
+    assert (stale.result, stale.reason) == ("stale", "hash_mismatch")
+    # unauthorized: no released authentication proof
+    assert submit(GOOD).result == "unauthorized"
+    assert submit(GOOD, authenticated=False).result == "unauthorized"
+    # oversized: the answer alone cannot fit one event line; equality is allowed
+    fits = {**GOOD, "answer": "é" * (MAX_EVENT_BYTES // 2)}
+    assert len(fits["answer"].encode()) == MAX_EVENT_BYTES
+    assert submit(fits, authenticated=True).result == "unavailable"
+    over = {**GOOD, "answer": fits["answer"] + "x"}
+    assert submit(over, authenticated=True).result == "oversized"
+    # a request that is not ledger-answer/1, and an ask the view does not hold
+    assert submit({"nonsense": 1}, authenticated=True).result == "invalid_request"
+    assert (
+        submit({**GOOD, "ask_id": "ask1:nope"}, authenticated=True).result
+        == "unavailable"
+    )
+    # every refusal echoes the response id so a retry repeats it
+    assert stale.response_id == GOOD["response_id"]
+
+    # a request that passes everything still applies nothing: no canonical writer is connected
+    last = submit(GOOD, authenticated=True)
+    assert (last.result, last.event_id) == ("unavailable", None)
+    assert last.result != "applied"
+    assert tree_state(tmp_path) == before
+
+    monkeypatch.setattr(decision_record, "DASHBOARD_ANSWERS_RELEASED", False)
+    assert submit(GOOD, authenticated=True).result == "dashboard_not_released"
+
+
+# ====================================================================== the 400 character cap
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "short?",
+        "q" * ASK_CAP,
+        "q" * (ASK_CAP + 1),
+        "é" * 1000,
+        "line one\nline two\r\nline three " + "z" * 500,
+        "  padded  ",
+        "\x1b[31mred\x1b[0m " + "w" * 450 + "\u202eend",
+    ],
+)
+def test_the_question_line_is_cut_exactly_as_the_observer_cuts_a_payload_question(text):
+    rows = make_question_rows(1, payload=question_payload(question=text))
+    parsed = parse_questions(make_question_envelope(rows), "ns", 1, QRUN, link=True)
+    expected = parsed.rows[0].ask
+
+    assert da.question_line(text) == expected
+    assert len(da.question_line(text)) <= ASK_CAP
+
+
+def test_the_cap_is_400_characters_and_a_cut_text_ends_in_dots(root):
+    assert ASK_CAP == 400
+    exactly, one_over = da.question_line("q" * 400), da.question_line("q" * 401)
+    assert exactly == "q" * 400
+    assert one_over == "q" * 397 + "..." and len(one_over) == 400
+
+    long_text = "Is this the whole question? " * 40
+    view = view_of(read_all(root, {W: [ask_event(1, question=long_text)]}))
+    [row] = da.dashboard_rows(view)
+    assert row["question"] == long_text  # the exact question is never cut
+    assert (
+        row["question_line"] == da.question_line(long_text)
+        and len(row["question_line"]) == 400
+    )
+
+
+@pytest.mark.parametrize("text", [None, "", "   ", "\x1b[0m", 5])
+def test_no_displayable_text_is_unavailable_like_an_unreadable_payload(text):
+    assert da.question_line(text) == da.UNAVAILABLE
+    if isinstance(text, str):
+        rows = make_question_rows(1, payload=question_payload(question=text))
+        parsed = parse_questions(make_question_envelope(rows), "ns", 1, QRUN, link=True)
+        assert str(parsed.rows[0].ask) == "UNKNOWN"  # the observer's own "not given"


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- src/superclaude/cli/observe/decision_adapter.py and tests/observe/test_decision_adapter.py are new. No existing observer file (parse.py, commands.py, collector.py, questions.py, adapter.py) was changed, and the adapter has no production caller yet (the dashboard will call it later). It reads from src/superclaude/cli/asks/decision_view.py (Task 18) and decision_record.py (DASHBOARD_ANSWERS_RELEASED, CHANNELS; Task 1).
- Requirements contract: merged-requirements.md section 10.3 (dashboard row and detail fields; find `### 10.3`), 10.2 (the decisions-view/1 read model), 7.1 and the ledger-answer/1 text; the plan text of Task 26 is the acceptance contract. Safety-relevant: while DASHBOARD_ANSWERS_RELEASED is False the adapter must accept NO answer, write nothing and make no Orca call; it must never flip the flag; it must join an Orca question to an ask only through a caller-proven mapping to the detector ask id, never by question text. Check each of these in the code, not only in the tests.
- Implementer's choices and risks to judge (blocking only if an acceptance criterion or the stated requirements are not met): the refusal token is `dashboard_not_released` (the token requirements 7.1 and 10.1 give `asks answer --channel dashboard`), not one of the six result values; an extra token `invalid_request` for a malformed answer on the released path; `ambiguous` is in the result list but nothing produces it; there is no `applied` result because no closing writer is built, so a request that passes every check returns `unavailable`; THE "discovered" time of a row is always UNAVAILABLE because the view items carry only asked_at (the Task 18 test pins the exact item keys and requirements 5.2 forbids using scan time instead). Requirements 10.3 lists "asked and discovered times" among the row fields: judge whether an always-unavailable `discovered` field meets the acceptance criterion "shared rows equal the view items" and the plan's field list, or is a missing required field; the implementer chose not to add `discovered_at` to the view because that edits Task 18 code. Open asks show Decide results as UNAVAILABLE because build_view hides them unless asked; `question_line` is the capped one-line display form (400-character cap like the observer's ASK_CAP) and `question` stays verbatim.
- Evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t26-test.log (adapter tests 31 passed; tests/observe 1753 passed; import-boundary tests 18 passed; ruff check and format pass; lint-architecture PASS; tests/asks plus tests/engine 1405 passed). The package 7 gate (make test, lint, sync-dev, verify-sync) was started by the parent just before this review; its log will be .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t26-gate.log. Do not run make targets.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/observe/decision_adapter.py b/src/superclaude/cli/observe/decision_adapter.py
index 4ed57b013..5de972ace 100644
--- a/src/superclaude/cli/observe/decision_adapter.py
+++ b/src/superclaude/cli/observe/decision_adapter.py
@@ -180,7 +180,8 @@ def dashboard_rows(
 
     A row holds ``SHARED_FIELDS`` unchanged plus: ``question_line`` (the capped one-line form),
     ``discovered_at`` (always ``UNAVAILABLE``: an item carries no record time of its ``asked``
-    event, only ``asked_at``, and requirements 5.2 forbids standing the scan time in for either),
+    event, only ``asked_at``; requirements 5.3 says ``asked_at`` is "never scan time" and gives no
+    rule for a discovered time, so the adapter does not stand the scan time in for it),
     ``matching_warning`` (the item's flags, candidate words and possible duplicates, as the view
     holds them), ``source_freshness``, ``source_aliases`` (the Orca question keys the caller has
     proven for this ask, ``[{"run", "message_id"}]``) and ``detail``.

Earlier blocking findings of this start (empty on the first review): F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/observe/decision_adapter.py:182-183 anchor=.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:260 chk=n,y,n,n family=docstring-citation fix=change "requirements 5.2" to "requirements 5.3" and "in for either" to "in for `asked_at`" first=start origin=new: the docstring said "requirements 5.2 forbids standing the scan time in for either"; section 5.2 only lists event names; the "never scan time" rule is in section 5.3 (merged-requirements.md line 260) and covers `asked_at` only. Comment-only error.

Saved-probe re-check hit locations (may be empty): src/superclaude/cli/observe/decision_adapter.py:181:    A row holds ``SHARED_FIELDS`` unchanged plus: ``question_line`` (the capped one-line form),
src/superclaude/cli/observe/decision_adapter.py:182:    ``discovered_at`` (always ``UNAVAILABLE``: an item carries no record time of its ``asked``
src/superclaude/cli/observe/decision_adapter.py:183:    event, only ``asked_at``; requirements 5.3 says ``asked_at`` is "never scan time" and gives no
src/superclaude/cli/observe/decision_adapter.py:184:    rule for a discovered time, so the adapter does not stand the scan time in for it),
.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:260: the `asked` row of section 5.3 (its last field: `asked_at` ... the time of the ask record, never scan time)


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
