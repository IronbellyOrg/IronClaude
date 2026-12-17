480397da3e6a2b0ec5401a0232ec4d913dd90e0c
Review one task for spec compliance.

Task brief: ## Task 3: Let a ruling clear only the drift of the stories it names (M-3)

`unanswered_drift` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py` returns the carried drift lines only while the digest of the map and the digest of the whole `rulings.tsv` equal those of the newest read, so a ruling about another story clears the drift of WEB-12 and the plan stays built on the old data. Make the answer narrow. In `live.write`, record `"rulings_seen"` in the live read json beside `drift` and `plan_digest`: the sorted list of every ruling `id` in `rulings.read_all(run)` at the time of the read. In `unanswered_drift`: if the map digest differs, return `[]`; if the rulings digest is equal, return all the lines; otherwise return the lines whose story (the text before the first colon) is not the `key` of any ruling whose `id` is not in the read's `rulings_seen`; a read file without `rulings_seen` keeps the old rule (any change of the rulings clears it). Keep `UNANSWERED` containing the words `not yet answered`. Update the docstring of `unanswered_drift` and change the message of `stale_reason` (same file) for an unanswered drift to say both halves of the answer (F-1): `a rebuild of the map that changes the file` and `a ruling for a story of the drift`. The `--require-fresh` help text in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` names no remedy and is not changed (F-1). `stale_reason` still reports a changed rulings file as `run live again`. The only caller of `unanswered_drift` is `_live` (`scripts/iterplan.py:1731`); the five callers of `stale_reason` (`_plan_writes`, `_brief`, `_live`, `_approve` in `scripts/iterplan.py`, `check_approved` in `scripts/lib/apply.py`) only print its message.

Add a test to `tests/skills/iteration_plan/test_ongoing_live.py` (fixtures `world`, `live_box`, helper `run_live`; the ruling row shape is the one of `test_a_ruling_answers_a_drift_that_was_reported_before`): a drift on WEB-12 (`world.board[0] = item(12, "sample-org/web", "Iteration 5")`), a first `live` that exits 1, then a `note` ruling for `WEB-13`: the next `live` still exits 1 with `E-ITER-LIVE-DRIFT` and carries the WEB-12 lines marked `not yet answered`; then a `note` ruling for `WEB-12`: the next `live` exits 0 with `drift=0`. Reproduce first: run it on the old code and record that the `live` after the WEB-13 ruling exits 0. In the same file add one assertion (F-1) that the `stale_reason` message of an unanswered drift contains both `a rebuild of the map that changes the file` and `a ruling for a story of the drift`; it fails on the old message.

Acceptance criteria:
- `live.write` stores `rulings_seen` in `live/<stamp>.json`; `unanswered_drift` clears only the lines of stories named by a ruling added after the read, clears everything when the map digest changed, and keeps the old rule for a read without `rulings_seen`.
- The new test fails on the code before the change and passes after it; `test_a_ruling_answers_a_drift_that_was_reported_before`, `test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check` and `test_a_second_drift_of_another_story_does_not_hide_the_first_one` in the same file, and `tests/skills/iteration_plan/test_brief.py`, still pass.
- The `stale_reason` message of an unanswered drift says both `a rebuild of the map that changes the file` and `a ruling for a story of the drift` (F-1); one assertion in `tests/skills/iteration_plan/test_ongoing_live.py` checks both phrases and fails on the old message.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1731

AC ids: T3.AC1, T3.AC2, T3.AC3, T3.AC4
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. Keep the existing codes `E-ITER-RULING-INVALID`, `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE`; no new error code, hook, agent or template.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` or `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
Start sha: 480397da3e6a2b0ec5401a0232ec4d913dd90e0c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index 75a6d4b66..063fe1a63 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -383,6 +383,7 @@ def write(
                 "opened_since_snapshot": result["new_issues"],
                 "drift": drift_lines,
                 "plan_digest": _digest(run),
+                "rulings_seen": sorted(r["id"] for r in rulings.read_all(run)),
             },
             indent=2,
             sort_keys=True,
@@ -428,15 +429,27 @@ UNANSWERED = "; not yet answered by a rebuild of the map or a ruling"
 
 
 def unanswered_drift(run: state.Run) -> list:
-    """The drift lines the newest live read recorded, while the map and the rulings are still what they were when it was made: the plan
-    was built on the old data and nothing has answered the drift. A change of the map or of the rulings clears it."""
+    """The drift lines the newest live read recorded that nothing has answered: the plan was built on the old data. A change of the map
+    answers all of them; a ruling added since the read answers only the lines of the stories it names by its key (the part before a colon,
+    so a `WEB-12:size` card ruling names WEB-12). A read made before `rulings_seen` was recorded keeps the older rule: any change of the
+    rulings answers all of them."""
     reads = reads_in_order(run)
     if not reads:
         return []
     last = json.loads(reads[-1].read_text(encoding="utf-8"))
-    return (
-        list(last.get("drift") or []) if last.get("plan_digest") == _digest(run) else []
-    )
+    lines = list(last.get("drift") or [])
+    then, now = last.get("plan_digest") or {}, _digest(run)
+    if then.get("map") != now["map"]:
+        return []
+    if then.get("rulings") == now["rulings"]:
+        return lines
+    seen = last.get("rulings_seen")
+    if seen is None:
+        return []
+    named = {
+        r["key"].partition(":")[0] for r in rulings.read_all(run) if r["id"] not in seen
+    }
+    return [ln for ln in lines if _what(ln)[0] not in named]
 
 
 def _what(line: str) -> tuple:
@@ -471,6 +484,6 @@ def stale_reason(run: state.Run) -> str | None:
     if last.get("drift"):
         return (
             f"the last live read found drift ({last['drift'][0]}) and the map and the rulings are unchanged since: "
-            "rebuild the map or add a ruling, then run live again"
+            "answer it with a rebuild of the map that changes the file, or a ruling for a story of the drift, then run live again"
         )
     return None
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index 8622f404d..a0e35cfba 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -377,6 +377,53 @@ def test_a_ruling_answers_a_drift_that_was_reported_before(world, live_box, caps
     assert code == 0 and "drift=0" in line, line
 
 
+def _note_ruling(box, rid, key):
+    tables.append(
+        box.p("rulings.tsv"),
+        {
+            "id": rid,
+            "time": "t",
+            "kind": "note",
+            "key": key,
+            "before": "",
+            "value": "x",
+            "reason": "r",
+            "source": "s",
+            "by": "kim",
+            "supersedes": "",
+        },
+    )
+
+
+def test_a_ruling_for_another_story_does_not_answer_the_drift_of_this_one(
+    world, live_box, capsys
+):
+    world.board[0] = item(12, "sample-org/web", "Iteration 5")
+    assert run_live(live_box, capsys)[0] == 1
+    _note_ruling(live_box, "R1", "WEB-13")  # a ruling, but about another story
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and "E-ITER-LIVE-DRIFT" in line, line
+    recorded = json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
+    assert recorded and all(
+        d.startswith("WEB-12") and "not yet answered" in d for d in recorded
+    ), recorded
+    # the ruling that names the story answers it, also when it is a card ruling of one of its fields
+    _note_ruling(live_box, "R2", "WEB-12:size")
+    code, line = run_live(live_box, capsys)
+    assert code == 0 and "drift=0" in line, line
+
+
+def test_the_refusal_of_an_unanswered_drift_says_what_answers_it(
+    world, live_box, capsys
+):
+    world.board[0] = item(12, "sample-org/web", "Iteration 5")
+    assert run_live(live_box, capsys)[0] == 1
+    code, line = run_live(live_box, capsys, "--require-fresh")
+    assert code == 4 and "E-ITER-LIVE-STALE" in line, line
+    assert "a rebuild of the map that changes the file" in line, line
+    assert "a ruling for a story of the drift" in line, line
+
+
 def test_a_second_drift_of_another_story_does_not_hide_the_first_one(
     world, live_box, capsys
 ):

codegraph context: index_state=fresh checked_at=2026-12-17T06:06:49Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: unanswered_drift has one caller, _live (scripts/iterplan.py:1731), unchanged; stale_reason has five callers (_plan_writes, _brief, _live, _approve in scripts/iterplan.py and check_approved in scripts/lib/apply.py) that only print its message. The live read json is also read by readers of drift and plan_digest only; rulings_seen is an added key.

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
