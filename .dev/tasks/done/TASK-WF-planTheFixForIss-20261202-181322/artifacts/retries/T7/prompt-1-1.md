061188cfef94998401fb1cb1a6f4489004b23b24
Review one task for spec compliance.

Task brief: Task 7: Show asks in the report and JSON with age against the delivery limit (depends on Task 6). Edit `src/superclaude/cli/sweep/report.py`: add an "Asks waiting for the owner" group to `render` (near line 630, after `_waiting_a` at line 240 and before `_waiting_b` at line 291) with ask id, session or terminal handle, the question word for word (through `sanitize` alone, never `cell`, which cuts text at 200 characters; only the ask id, the handle and the option labels go through `cell`), the options of a selection, the age and a flag when the age exceeds the delivery limit from Task 1; add the same rows to `to_json` under a new key so the dashboard of issues 409 and 716 reads them. Keep all existing group headings unchanged.
Acceptance criteria:
- T7.AC1: `uv run pytest tests/sweep/test_report.py tests/sweep/test_cli_contract.py -q` passes with new cases for a marker ask, a selection ask and no ask (the group says none).
- T7.AC2: A case with a question of 500 characters shows the full sanitized question in `render` and in the JSON, with no `...` cut.
- T7.AC3: The JSON key is documented in the module docstring of `src/superclaude/cli/sweep/report.py` or `src/superclaude/cli/sweep/commands.py` next to the existing keys, and an existing JSON consumer test still passes without change.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): the delivery limit of Task 1 is 10 minutes (15 degraded), in `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md` section 3; `ASK_DELIVERY_LIMIT_S = 600`. The plan itself requires a new group and a new JSON key, which changes three existing pins that count exact structure: `HEADINGS` and the section count (12 to 13) in tests/sweep/test_report.py, and the exact top-level key set (12 to 13) plus `GOLDEN_V1` in tests/sweep/test_cli_contract.py; `schema_version` stays 1 because the key is additive. Those pins were updated; the tests that only read existing keys (every other test in test_readonly.py and test_cli_contract.py) pass unchanged. The terminal-ask rows are left out of the contract-question table `## Waiting on a person (a)` because that table prints a contract question and would show "unknown" for them. Evidence logs: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t7-test.log` (all of tests/sweep) and `.../artifacts/t7-report-contract.log`.
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: 061188cfef94998401fb1cb1a6f4489004b23b24
Diff against the start snapshot: Diff against the start snapshot (tracked files that changed in this task):
```diff
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 20e7749b3..26d22a2fd 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -4,6 +4,14 @@ Every function here is a pure function of a ``SweepResult`` and a ``SweepContext
 reads no clock, no file and no environment variable, and it starts no process. Only the
 standard library ``re`` and ``unicodedata`` and the ``models`` module are imported. The
 publication of the report (the one write) lives in ``commands``, never here.
+
+JSON v1 key ``asks`` (issue 980, additive, schema_version stays 1): one object per open ask
+in the transcript tails read, oldest first, one entry per ask id. Keys: ``ask_id``,
+``kind`` (``marker`` or ``selection``), ``row_id`` (the session row that holds it),
+``question`` (sanitized, never cut), ``options`` (``[{"label", "description"}]`` in the order
+shown), ``record_time``, ``age_seconds``, ``past_limit`` (True when older than the 10 minute
+delivery limit of WORKER-CONTRACT.md S14, None when the age is unknown), ``moved_on``,
+``multi_select`` and ``alias``. The dashboard of issues 409 and 716 reads this key.
 """
 
 from __future__ import annotations
@@ -50,6 +58,19 @@ SP24_LINE = (
     "Stalled and fenced are not observed in Phase 1; a zero count does not mean "
     "none occurred."
 )
+# WORKER-CONTRACT.md S14: an ask reaches the owner within 10 minutes (15 when degraded).
+ASK_DELIVERY_LIMIT_S = 600
+ASK_DEGRADED_LIMIT_S = 900
+ASKS_HEADING = "## Asks waiting for the owner"
+ASKS_NONE = (
+    "None found in the transcript tails read. This is not an all-clear: an ask outside "
+    "a cut tail is listed below as coverage unknown."
+)
+ASKS_LIMIT_LINE = (
+    "Delivery limit: 10 minutes from the record time (15 when degraded). Past limit is "
+    "yes when the ask is older than that. Seen is not resolved: the sweep does not know "
+    "whether an ask was relayed."
+)
 SAFE_TO_CLOSE_LINE = (
     "Safe to close never prints yes in Phase 1: each cell gives the terminal value, "
     "the worktree value and, in parentheses, the reason for both."
@@ -239,8 +260,94 @@ def _source_coverage(result: SweepResult, ctx: SweepContext) -> str:
     return "\n".join(out)
 
 
+def _open_asks(result: SweepResult, ctx: SweepContext) -> list:
+    """``(ask, row)`` per ask id, oldest first; one entry per id however many rows hold it."""
+    seen: dict = {}
+    for r in result.rows:
+        for ask in r.row.asks:
+            seen.setdefault(ask.ask_id, (ask, r))
+
+    def age_of(item: tuple) -> int | None:
+        stamp = item[0].record_ts
+        if stamp is None:
+            return None
+        seconds = int((ctx.now - stamp).total_seconds())
+        return seconds if seconds >= 0 else None
+
+    ordered = sorted(
+        seen.values(),
+        key=lambda i: (age_of(i) is None, -(age_of(i) or 0), i[0].ask_id),
+    )
+    return [(ask, r, age_of((ask, r))) for ask, r in ordered]
+
+
+def _past_limit(age: int | None) -> bool | None:
+    return None if age is None else age > ASK_DELIVERY_LIMIT_S
+
+
+def _options_text(options: tuple) -> str:
+    return "; ".join(f"{i}. {label}" for i, (label, _) in enumerate(options, 1))
+
+
+def _asks(result: SweepResult, ctx: SweepContext) -> str:
+    """Asks waiting for the owner (issue 980): the question is printed word for word.
+
+    Only the ask id, the handle and the option labels go through ``cell``, which cuts text
+    at 200 characters; the question goes through ``sanitize`` alone, so it is never cut.
+    """
+    items = _open_asks(result, ctx)
+    out = [ASKS_HEADING, ""]
+    if items:
+        headers = (
+            "Ask ID",
+            "Handle",
+            "Kind",
+            "Age",
+            "Past limit",
+            "Question",
+            "Options",
+        )
+        lines = [
+            "| " + " | ".join(headers) + " |",
+            "|" + "|".join("---" for _ in headers) + "|",
+        ]
+        for ask, r, age in items:
+            lines.append(
+                "| "
+                + " | ".join(
+                    (
+                        cell(ask.ask_id) or "none",
+                        cell(r.row.row_id) or "none",
+                        ask.kind,
+                        _age_text(age),
+                        _yn(_past_limit(age)),
+                        sanitize(ask.question) or "none",
+                        cell(_options_text(ask.options)) or "none",
+                    )
+                )
+                + " |"
+            )
+        out += lines
+    else:
+        out.append(ASKS_NONE)
+    unknown = sorted(r.row.row_id for r in result.rows if r.row.ask_coverage_unknown)
+    out += ["", ASKS_LIMIT_LINE]
+    if unknown:
+        out.append(
+            "Ask coverage unknown (tail cut, no assistant record in it): "
+            + sanitize(", ".join(unknown))
+        )
+    return "\n".join(out)
+
+
 def _waiting_a(result: SweepResult, ctx: SweepContext) -> str:
-    rows = [r for r in result.rows if r.classification.waiting_kind == "a"]
+    # A terminal ask has no contract question; the asks group above lists it in full.
+    rows = [
+        r
+        for r in result.rows
+        if r.classification.waiting_kind == "a"
+        and r.classification.rule != "terminal_ask"
+    ]
     aged = [(_wait_age_s(r, ctx), r) for r in rows]
     # Oldest first, tie-break by ID; rows of unknown age follow as their own group.
     known = sorted(
@@ -570,6 +677,7 @@ SECTIONS = (
     _header,
     _source_coverage,
     _waiting_a,
+    _asks,
     _waiting_b,
     _could_not_determine,
     _retained_problems,
@@ -707,6 +815,27 @@ def to_json(
             "a": [sanitize(i) for i in result.waiting_a],
             "b": [sanitize(i) for i in result.waiting_b],
         },
+        "asks": [
+            {
+                "ask_id": sanitize(ask.ask_id),
+                "kind": ask.kind,
+                "row_id": sanitize(r.row.row_id),
+                "question": sanitize(
+                    ask.question
+                ),  # never cut: the dashboard shows it whole
+                "options": [
+                    {"label": sanitize(label), "description": sanitize(desc)}
+                    for label, desc in ask.options
+                ],
+                "record_time": _iso(ask.record_ts),
+                "age_seconds": age,
+                "past_limit": _past_limit(age),
+                "moved_on": ask.moved_on,
+                "multi_select": ask.multi_select,
+                "alias": None if ask.alias is None else sanitize(ask.alias),
+            }
+            for ask, r, age in _open_asks(result, ctx)
+        ],
         "summary": {
             "counts": {name: counts[name] for name in CLASSES},  # type: ignore[index]
             "bound_reached": summary["bound_reached"],
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 2cd429c3c..ac9ba5279 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -958,6 +958,22 @@ GOLDEN_V1 = {
     "rows": [_ROW],
     "worktrees": [_WORKTREE],
     "waiting": {"a": [str], "b": [str]},
+    # Issue 980, additive: open asks for the dashboard (schema_version stays 1).
+    "asks": [
+        {
+            "ask_id": str,
+            "kind": str,
+            "row_id": str,
+            "question": str,
+            "options": [{"label": str, "description": str}],
+            "record_time": (str, type(None)),
+            "age_seconds": (int, type(None)),
+            "past_limit": (bool, type(None)),
+            "moved_on": bool,
+            "multi_select": bool,
+            "alias": (str, type(None)),
+        }
+    ],
     "summary": {
         "counts": {name: int for name in CLASSES},
         "bound_reached": int,
@@ -995,7 +1011,7 @@ def _misfits(value: object, spec: object, path: str = "$") -> list[str]:
     return []
 
 
-def test_golden_v1_top_level_key_set_is_twelve_keys_with_schema_version_1(env):
+def test_golden_v1_top_level_key_set_is_thirteen_keys_with_schema_version_1(env):
     _captured_world(env)
 
     payload = _payload(_run(env, "--run", CAPTURED_RUN))
@@ -1011,10 +1027,11 @@ def test_golden_v1_top_level_key_set_is_twelve_keys_with_schema_version_1(env):
         "rows",
         "worktrees",
         "waiting",
+        "asks",  # issue 980: added after the first twelve; the schema version stays 1
         "summary",
         "report_path",
     }
-    assert len(payload) == 12
+    assert len(payload) == 13
     assert payload["schema_version"] == 1
     assert type(payload["schema_version"]) is int
 
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index f68c4600d..2a000c9c6 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -36,6 +36,7 @@ from superclaude.cli.sweep.classify import (
 )
 from superclaude.cli.sweep.models import (
     CLASSES,
+    AskEvidence,
     Classification,
     ClassifiedRow,
     ContractRecord,
@@ -84,6 +85,7 @@ UNSCANNED_CONTRACT = "unscanned: contract not readable"
 HEADINGS = [
     "## Source coverage",
     "## Waiting on a person (a)",
+    "## Asks waiting for the owner",
     "## Waiting on a person (b)",
     "### Ready Tasks needing ownership review (creator not observable in Phase 1)",
     "## Could not determine",
@@ -547,14 +549,158 @@ def test_heading_order_equals_section_7_5(ctx, build):
     assert re.search(r"(?m)^## Sessions \(\d+/\d+\)$", text)
 
 
-def test_sections_tuple_has_twelve_functions_and_render_joins_them(ctx):
+def test_sections_tuple_has_thirteen_functions_and_render_joins_them(ctx):
     result = full_result(ctx)
-    assert len(report.SECTIONS) == 12
+    assert len(report.SECTIONS) == 13  # twelve, plus the asks group of issue 980
     assert report.render(result, ctx) == (
         "\n\n".join(section(result, ctx) for section in report.SECTIONS) + "\n"
     )
 
 
+# ===========================================================================================
+# Asks waiting for the owner (issue 980, WORKER-CONTRACT.md S14)
+# ===========================================================================================
+
+ASKS = "## Asks waiting for the owner"
+
+
+def an_ask(**kw) -> AskEvidence:
+    base = dict(
+        ask_id="ask1:S1:rec:u-1#0",
+        kind="marker",
+        question="Merge PR 12?",
+        record_uuid="u-1",
+        record_ts=datetime(
+            2026, 11, 8, 11, 40, tzinfo=UTC
+        ),  # 20 minutes before ctx.now
+    )
+    base.update(kw)
+    return AskEvidence(**base)
+
+
+def ask_row(row_id: str = "transcript:S1", *asks: AskEvidence) -> ClassifiedRow:
+    return crow(
+        row_id, WAITING, "terminal_ask", kind="a", asks=asks, transcript_readable=True
+    )
+
+
+def test_marker_ask_is_listed_with_age_flag_and_the_question(ctx):
+    result = result_of(ctx, [ask_row("transcript:S1", an_ask())])
+    text = report.render(result, ctx)
+    ((headers, body),) = tables(block(text, ASKS))
+    assert headers == [
+        "Ask ID",
+        "Handle",
+        "Kind",
+        "Age",
+        "Past limit",
+        "Question",
+        "Options",
+    ]
+    assert body == [
+        {
+            "Ask ID": "ask1:S1:rec:u-1#0",
+            "Handle": "transcript:S1",
+            "Kind": "marker",
+            "Age": "20m",
+            "Past limit": "yes",
+            "Question": "Merge PR 12?",
+            "Options": "none",
+        }
+    ]
+    assert "Delivery limit: 10 minutes" in block(text, ASKS)
+    # the row is in the asks group, not repeated as a contract question
+    assert "transcript:S1" not in block(text, "## Waiting on a person (a)")
+    payload = report.to_json(result, ctx, "/r.md")
+    assert payload["asks"] == [
+        {
+            "ask_id": "ask1:S1:rec:u-1#0",
+            "kind": "marker",
+            "row_id": "transcript:S1",
+            "question": "Merge PR 12?",
+            "options": [],
+            "record_time": "2026-11-08T11:40:00Z",
+            "age_seconds": 1200,
+            "past_limit": True,
+            "moved_on": False,
+            "multi_select": False,
+            "alias": None,
+        }
+    ]
+
+
+def test_selection_ask_lists_every_option_in_order_and_is_inside_the_limit(ctx):
+    ask = an_ask(
+        ask_id="ask1:S2:tu:toolu_77",
+        kind="selection",
+        question="Push merge?",
+        tool_use_id="toolu_77",
+        options=(("Yes", "push now"), ("No", "stay local"), ("chat", "talk first")),
+        record_ts=datetime(2026, 11, 8, 11, 55, tzinfo=UTC),
+    )
+    result = result_of(ctx, [ask_row("orca:D2", ask)])
+    text = report.render(result, ctx)
+    ((_, body),) = tables(block(text, ASKS))
+    assert body[0]["Options"] == "1. Yes; 2. No; 3. chat"
+    assert (body[0]["Age"], body[0]["Past limit"], body[0]["Kind"]) == (
+        "5m",
+        "no",
+        "selection",
+    )
+    item = report.to_json(result, ctx, "/r.md")["asks"][0]
+    assert [o["label"] for o in item["options"]] == ["Yes", "No", "chat"]
+    assert item["options"][0] == {"label": "Yes", "description": "push now"}
+    assert item["past_limit"] is False and item["age_seconds"] == 300
+
+
+@pytest.mark.parametrize("build", [full_result, empty_result], ids=["full", "empty"])
+def test_no_ask_says_none_and_is_not_an_all_clear(ctx, build):
+    result = build(ctx)
+    text = report.render(result, ctx)
+    section = block(text, ASKS)
+    assert report.ASKS_NONE in section.splitlines()
+    assert NO_RECORDS not in section  # the full report still prints it nowhere
+    assert report.to_json(result, ctx, "/r.md")["asks"] == []
+
+
+def test_a_500_character_question_is_printed_whole_in_the_report_and_the_json(ctx):
+    question = "q" * 250 + " " + "w" * 249
+    assert len(question) == 500
+    result = result_of(ctx, [ask_row("transcript:S1", an_ask(question=question))])
+    text = report.render(result, ctx)
+    ((_, body),) = tables(block(text, ASKS))
+    assert body[0]["Question"] == question and "..." not in body[0]["Question"]
+    assert report.to_json(result, ctx, "/r.md")["asks"][0]["question"] == question
+
+
+def test_one_ask_held_by_two_rows_is_one_entry_and_oldest_asks_come_first(ctx):
+    same = an_ask()
+    newer = an_ask(
+        ask_id="ask1:S3:rec:u-3#0", record_ts=datetime(2026, 11, 8, 11, 58, tzinfo=UTC)
+    )
+    rows = [
+        ask_row("orca:D1", same),
+        ask_row("transcript:S1", same),
+        ask_row("transcript:S3", newer),
+    ]
+    result = result_of(ctx, rows)
+    ((_, body),) = tables(block(report.render(result, ctx), ASKS))
+    assert [b["Ask ID"] for b in body] == ["ask1:S1:rec:u-1#0", "ask1:S3:rec:u-3#0"]
+    assert len(report.to_json(result, ctx, "/r.md")["asks"]) == 2
+
+
+def test_ask_text_is_sanitized_and_coverage_unknown_is_listed(ctx):
+    hostile = an_ask(question="go | [x](http://e) \x1b[31mred\x1b[0m")
+    unknown = crow("transcript:S9", UNKNOWN, "fallback", ask_coverage_unknown=True)
+    result = result_of(ctx, [ask_row("transcript:S1", hostile), unknown])
+    section = block(report.render(result, ctx), ASKS)
+    assert (
+        "\x1b" not in section and "[x](http" not in section
+    )  # escaped, not a live link
+    assert r"go \| \[x\]" in section
+    assert "Ask coverage unknown" in section and "transcript:S9" in section
+
+
 @pytest.mark.parametrize("build", [full_result, empty_result], ids=["full", "empty"])
 def test_last_line_is_report_complete(ctx, build):
     text = report.render(build(ctx), ctx)
```
No untracked files in the touched set.
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents (Grep, leads): `report.SECTIONS`, `report.render`, `report.to_json` are used by commands.py and by tests/sweep/test_report.py, test_cli_contract.py and test_readonly.py (all run, see t7-test.log).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
