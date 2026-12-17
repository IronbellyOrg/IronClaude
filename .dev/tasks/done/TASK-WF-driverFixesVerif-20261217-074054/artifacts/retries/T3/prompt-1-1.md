5c479a7dea2e3632891ca4163f8eeb20d2614ef3
Review one task for spec compliance.

Task brief: ## Task 3: Count the unanswered drift in the status report (M-1)

Depends on: Task 2

`live_text` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py` (called only by `status_text` in the same file) compares a fresh read with the projection and does not carry the earlier unanswered drift as `_live` in `scripts/iterplan.py` does, so after a drift `status` says "N stories read now; 0 differences from what the plan stands on" while `live --require-fresh` exits 4. In `live_text`, after the drift lines are computed (and after Task 2 has added `skip`), apply `live.with_unanswered(lines, live.unanswered_drift(run))` as `_live` does, so the count and the bullets include the unanswered lines (each marked as not yet answered).

Add a test to `tests/skills/iteration_plan/test_ongoing_live.py`: after a live read that found a drift (a board value changed, as in `test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check`), `closeout.live_text(run, cfg, facts, stamp)` (cfg from `iterplan.Ctx(args=None, run=run, session="s1").config()`, facts read from `facts.json` of the run) does not contain "0 differences", names the drifted story and holds "not yet answered"; with no drift it still says "0 differences". Reproduce first on the old code and record the failure.

Acceptance criteria:
- `closeout.live_text` includes the earlier unanswered drift lines in its count and bullets; with no unanswered drift the text is as before; `closeout.status_text` still builds the report.
- The new test fails on the code before the change and passes after it; the tests that call `status` or `closeout` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:408

AC ids: T3.AC1, T3.AC2, T3.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it, except a paired control: it is the one kind of new test that passes before and after the change, and the task's report names it as such. Tests live in `tests/skills/iteration_plan/` and `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.
Start sha: 5c479a7dea2e3632891ca4163f8eeb20d2614ef3
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
index 08c0ae96a..4d659f879 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
@@ -390,6 +390,8 @@ def live_text(run: state.Run, cfg: dict | None, facts: dict | None, stamp: str)
             frozenset(selection.iteration_moves(rulings.read_effective(run), cfg)),
             skip=live.lacked_columns(run),
         )
+        # a drift that no rebuild of the map and no ruling has answered is still a difference, as `live` reports it
+        lines = live.with_unanswered(lines, live.unanswered_drift(run))
     except (
         ghmod.GhError,
         snapshot.SnapshotError,
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index d62fd1c15..e936204af 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -4,7 +4,7 @@ Every branch string here is built from the fixture config's pattern (or the fixt
 
 import iterplan  # noqa: E402
 import pytest
-from lib import live, selection, snapshot, state, tables  # noqa: E402
+from lib import closeout, live, selection, snapshot, state, tables  # noqa: E402
 
 from .snapworld import World, issue, item, make_run, pr  # noqa: E402
 from .test_select import card_text  # noqa: E402
@@ -347,6 +347,30 @@ def test_a_projection_file_with_every_column_and_no_authors_still_clears_the_sna
     assert "WEB-13" not in selection.load_inputs(box, cfg, {}).authors  # paired control
 
 
+def status_live_text(run, stamp):
+    cfg = iterplan.Ctx(args=None, run=run, session="s1").config()
+    facts = json.loads(run.p("facts.json").read_text())
+    return closeout.live_text(run, cfg, facts, stamp)
+
+
+def test_the_status_report_says_no_differences_when_the_plan_stands_on_what_github_holds(
+    live_box, capsys
+):
+    assert run_live(live_box, capsys)[0] == 0
+    assert "0 differences" in status_live_text(live_box, "20261217T000000Z")  # control
+
+
+def test_the_status_report_counts_a_drift_that_nothing_has_answered(
+    world, live_box, capsys
+):
+    world.board[0] = item(12, "sample-org/web", "Iteration 5")
+    assert run_live(live_box, capsys)[0] == 1  # the drift is found and recorded
+    assert run_live(live_box, capsys, "--require-fresh")[0] == 4
+    text = status_live_text(live_box, "20261217T000001Z")
+    assert "0 differences" not in text, text  # the plan is not current
+    assert "WEB-12" in text and "not yet answered" in text, text
+
+
 def test_a_live_read_with_nothing_changed_exits_0_and_an_unchanged_re_read_rewrites_nothing(
     live_box, capsys
 ):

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
