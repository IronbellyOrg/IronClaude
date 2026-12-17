a554a27c6f0a2bf996ab2e59fdbf87961a0e6aee
Review one task for spec compliance.

Task brief: ## Task 4: Say in the data file and the SKILL.md table what answers a drift (M-2, M-4)

The SKILL.md table rows for `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE` (`src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`, lines 133 and 134) changed their cause, but `data/error-codes.json` (lines 192 to 205), which `SKILL.md` line 102 calls the same table, still holds the old `when` text. In `data/error-codes.json` add to the `when` of `E-ITER-LIVE-DRIFT` that `live` also reports the drift an earlier live read found while the map and the rulings are unchanged since, that is drift that no rebuild of the map and no ruling for a drifted story has answered; and to the `when` of `E-ITER-LIVE-STALE` that the newest live read found drift that nothing has answered. Keep the JSON valid and the code names, waves, effects and exits unchanged. In the two SKILL.md rows say what answers a drift in the same two phrases as the `stale_reason` message of Task 3 (F-1): `a rebuild of the map that changes the file` (a rebuild that gives the same bytes does not clear it, and neither does putting GitHub back to the value the plan was built on), or `a ruling for a story of the drift`; keep the first row's `Not a stop; rebuild from the wave the drift touches`. `src/superclaude/commands/iteration-plan.md` and `docs/user-guide/commands.md` do not state the old remedy and are not changed. Run `make sync-dev` after editing.

Add tests to `tests/skills/test_iteration_plan_protocol.py`, next to the test that compares the codes of the table and of the data file (line 215): one that the `when` text of `E-ITER-LIVE-DRIFT` and of `E-ITER-LIVE-STALE` in `data/error-codes.json` names the drift that nothing has answered, and one that the two SKILL.md rows say a rebuild of the map must change the file. Reproduce first: run both on the old text and record that they fail.

Acceptance criteria:
- `data/error-codes.json` is valid JSON and the `when` text of both codes names the unanswered drift; `SKILL.md` lines for the two codes say that a rebuild must change the map file and that a ruling must name a story of the drift; code names, waves, effects and exits are unchanged.
- Both new tests fail on the text before the change and pass after it; the existing code-set comparison test in the same file still passes.
- `make sync-dev` and `make verify-sync` exit 0.

AC ids: T4.AC1, T4.AC2, T4.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. Keep the existing codes `E-ITER-RULING-INVALID`, `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE`; no new error code, hook, agent or template.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` or `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
Start sha: a554a27c6f0a2bf996ab2e59fdbf87961a0e6aee
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
index 6fca56ad8..252b38909 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -130,8 +130,8 @@ The same codes, with their wave, cause, effect and exit, are in `data/error-code
 | `E-ITER-ROUTE-MISSING` | A handoff needs a route and has none | Not raised in this version |
 | `E-ITER-HAND-EDIT` | A hand edit inside a fenced handoff body | Not raised in this version |
 | `E-ITER-HAND-EDIT-UNVERIFIED` | A published copy could not be read to verify hand edits | Not raised in this version |
-| `E-ITER-LIVE-DRIFT` | `live` finds a value that differs from the earlier read, or the newest read found drift that no rebuild of the map and no ruling has answered | Not a stop; rebuild from the wave the drift touches |
-| `E-ITER-LIVE-STALE` | There is no live read, or the map or the rulings changed after it, or the newest read found drift that nothing has answered, or the write plan is missing or no longer what `plan-writes` made | Stop; rebuild the map or add a ruling for the drift, then run `live` and `plan-writes` again |
+| `E-ITER-LIVE-DRIFT` | `live` finds a value that differs from the earlier read, or the newest read found drift that nothing has answered: only a rebuild of the map that changes the file (the same bytes do not, and neither does putting GitHub back to the value the plan was built on) or a ruling for a story of the drift answers it | Not a stop; rebuild from the wave the drift touches |
+| `E-ITER-LIVE-STALE` | There is no live read, or the map or the rulings changed after it, or the newest read found drift that nothing has answered (a rebuild of the map that changes the file, or a ruling for a story of the drift, answers it), or the write plan is missing or no longer what `plan-writes` made | Stop; answer the drift with a rebuild of the map that changes the file, or a ruling for a story of the drift, then run `live` and `plan-writes` again |
 | `E-ITER-REVIEW-STALE` | The plan review has not run, has not passed, or went stale | Stop |
 | `E-ITER-NOT-APPROVER` | The person recording the approval is not the approver | Stop |
 | `E-ITER-APPROVAL-REFUSED` | The approval line is not the exact line | Stop |
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
index 23bee8757..5d12fed59 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
@@ -192,14 +192,14 @@
     {
       "code": "E-ITER-LIVE-DRIFT",
       "wave": "10",
-      "when": "`live` finds a value that differs from the row of that key in `live/plan-facts.tsv`, where the earlier live reads left it (a key that left the plan keeps its last row there; the first read compares with the snapshot), a key of the read (a planned story, a key an effective `move` ruling names, or an open issue assigned to a person who has left) that has no row in that file (unless an effective `move` ruling names it: the ruling adds it to the read), or an in-scope issue opened since the snapshot",
+      "when": "`live` finds a value that differs from the row of that key in `live/plan-facts.tsv`, where the earlier live reads left it (a key that left the plan keeps its last row there; the first read compares with the snapshot), a key of the read (a planned story, a key an effective `move` ruling names, or an open issue assigned to a person who has left) that has no row in that file (unless an effective `move` ruling names it: the ruling adds it to the read), or an in-scope issue opened since the snapshot, or the newest earlier read found drift that nothing has answered (only a rebuild of the map that changes the file, or a ruling for a story of the drift, answers it: the lines are reported again, marked not yet answered)",
       "effect": "not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT)",
       "exit": 1
     },
     {
       "code": "E-ITER-LIVE-STALE",
       "wave": "9-11",
-      "when": "there is no live read, the map or the rulings changed after the newest live read, `apply-plan.tsv` is missing, was edited by hand or no longer matches what the last ok `plan-writes` read (a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale), a newer live read is not among the files `plan-writes` read (also in `prepare qa --target plan`, wave 9), `brief` builds plan rows that differ from the file, or at wave 11 the newest live read is not later than the approval; `apply` called with no `apply-plan.tsv` stops before any of these checks, with exit 1 and no error code, and a plain `apply` (the dry run) makes none of these checks",
+      "when": "there is no live read, the map or the rulings changed after the newest live read, the newest live read found drift that nothing has answered (a rebuild of the map that changes the file, or a ruling for a story of the drift, answers it), `apply-plan.tsv` is missing, was edited by hand or no longer matches what the last ok `plan-writes` read (a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale), a newer live read is not among the files `plan-writes` read (also in `prepare qa --target plan`, wave 9), `brief` builds plan rows that differ from the file, or at wave 11 the newest live read is not later than the approval; `apply` called with no `apply-plan.tsv` stops before any of these checks, with exit 1 and no error code, and a plain `apply` (the dry run) makes none of these checks",
       "effect": "stop",
       "exit": 4
     },
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index ff89fad31..55da21145 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -233,6 +233,38 @@ def test_every_error_code_is_in_the_skill_table_and_the_data_and_the_reverse() -
     assert seen <= set(codes), f"a code outside the table: {sorted(seen - set(codes))}"
 
 
+LIVE_CODES = ("E-ITER-LIVE-DRIFT", "E-ITER-LIVE-STALE")
+WHAT_ANSWERS_A_DRIFT = (
+    "a rebuild of the map that changes the file",
+    "a ruling for a story of the drift",
+)
+
+
+def test_the_data_file_names_the_drift_that_nothing_has_answered_for_both_live_codes() -> (
+    None
+):
+    data = json.loads(
+        (SKILL_DIR / "data" / "error-codes.json").read_text(encoding="utf-8")
+    )["codes"]
+    when = {c["code"]: c["when"] for c in data}
+    for code in LIVE_CODES:
+        assert "drift that nothing has answered" in when[code], code
+        for phrase in WHAT_ANSWERS_A_DRIFT:
+            assert phrase in when[code], f"{code}: {phrase}"
+
+
+def test_the_skill_table_says_a_rebuild_must_change_the_map_file_to_answer_a_drift() -> (
+    None
+):
+    body = _table_of(
+        _skill_md(SKILL_DIR), "## Error handling", ["Code", "Scenario", "Behavior"], 3
+    )
+    rows = {cells[0].strip("`"): " ".join(cells) for cells in body}
+    for code in LIVE_CODES:
+        for phrase in WHAT_ANSWERS_A_DRIFT:
+            assert phrase in rows[code], f"{code}: {phrase}"
+
+
 # -- text rules and names ---------------------------------------------------------
 
 

codegraph context: index_state=fresh checked_at=2026-12-17T06:06:49Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: src/superclaude/commands/iteration-plan.md and docs/user-guide/commands.md were searched (grep for "no ruling has answered" and "rebuild the map or add a ruling") and do not state the old remedy; the .claude/ copies are produced by make sync-dev (verify-sync exits 0).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
