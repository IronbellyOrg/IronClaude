619e6fb3408f974719495d0cc1904272c4295c4f
Review one task for spec compliance.

Task brief: ## Task 2: Let a rebuilt wave forget the replacements of its earlier build (D-2)

A stub may be replaced once: `register_worker` in `scripts/lib/workers.py` raises `E-ITER-WORKER-STALLED` when the rows of the stub already hold a `replaced` row, and `failed_jobs_stall` raises it when a failed stub has a `replaced` row. `reset_wave` (called by `_prepare`, `_prepare_merge`, `_pairs` and `_qa_round` in `scripts/iterplan.py` when a wave is rebuilt with `--rebuild`) sets only rows in state `started` or `filled` to `abandoned`, so the `replaced` row of the earlier build stays and the first worker of the rebuilt wave for that stub stops the wave at once. In `reset_wave` also set the rows of that wave in state `replaced` to `abandoned`; rows stay in `workers.tsv` so a worker id is never reused. Update the docstring of `reset_wave` to say so.

Add a test to `tests/skills/iteration_plan/test_worker_preflight.py`: worker `w1` starts, its stub keeps a marker, the end check fails it, the replacement `w1b` (new prompt name `prompts/p1b.md`) starts, then `workers.reset_wave(box.run, 2, box.home)` (what the rebuild calls) and a stub rewritten to `STUB`, then a new worker `w1c` with a new prompt name (write `prompts/p1c.md` first) starts on the same stub and must be accepted. Then let `w1c` fail its end check and check that a replacement of it is accepted once, as for a first failure. Reproduce first: run it on the old code and record whether it fails with `E-ITER-WORKER-STALLED`. If it does not reproduce at this level, say so and add a test through `prepare merge --rebuild` itself.

Acceptance criteria:
- `reset_wave` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py` also sets the `replaced` rows of the rebuilt wave to `abandoned`; no row is deleted from `workers.tsv`.
- The new test fails on the code before the change with `E-ITER-WORKER-STALLED` (or the report says it did not reproduce and names the test through `prepare merge --rebuild` that does), and passes after the change.
- The existing test `test_a_stub_still_holding_a_marker_is_replaced_once_then_the_wave_stalls` still passes, so a second replacement inside one build is still refused; `test_take_over_restubs_unfinished_jobs_abandons_them_and_moves_the_lock` and `tests/skills/iteration_plan/test_review_loop.py::test_a_second_failed_report_after_a_replacement_stops_the_wave` still pass.

AC ids: T2.AC1, T2.AC2, T2.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Do not touch the worker guard hook, the worker agent, the templates, or any file outside the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`), its tests under `tests/skills/`, the design page `docs/designs/sc-iteration-plan.md`, the command `src/superclaude/commands/iteration-plan.md` and the user guide `docs/user-guide/commands.md`.
- No new error code is added: D-3 uses the existing `E-ITER-RULING-INVALID`; `data/error-codes.json` and its test stay as they are.
- Every new test for D-1 to D-4 is run on the code before the fix and shown to fail (the task's report says which defects reproduced and which did not), then run after the fix.
- Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`; the driver is imported as `iterplan` and the modules as `lib.*` (see the top of `tests/skills/iteration_plan/test_worker_preflight.py`).
- Closing checks of the source, run by the executor before the plan is finished (F1): `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, and, through `uv run pytest`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`uv run pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`). The known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.
Start sha: 619e6fb3408f974719495d0cc1904272c4295c4f
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
index e6ba01740..f0c160043 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
@@ -620,11 +620,12 @@ def abandon_started(run: state.Run, home: str | os.PathLike | None = None) -> li
 def reset_wave(
     run: state.Run, wave: int, home: str | os.PathLike | None = None
 ) -> None:
-    """A rebuilt wave starts over: its started workers are abandoned, its pointers and bindings removed and its start record dropped,
-    so the next `start_wave` records the rewritten stubs. Rows stay in workers.tsv, so a worker id is never reused."""
+    """A rebuilt wave starts over: its started, filled and replaced workers are abandoned (a stub of the rebuilt wave may be replaced
+    once again, as for a first failure), its pointers and bindings removed and its start record dropped, so the next `start_wave`
+    records the rewritten stubs. Rows stay in workers.tsv, so a worker id is never reused."""
     rows = _workers(run)
     for r in rows:
-        if r["wave"] == str(wave) and r["state"] in ("started", "filled"):
+        if r["wave"] == str(wave) and r["state"] in ("started", "filled", "replaced"):
             r["state"] = "abandoned"
     if rows:
         _save_workers(run, rows)
diff --git a/tests/skills/iteration_plan/test_worker_preflight.py b/tests/skills/iteration_plan/test_worker_preflight.py
index 2e71e7e20..c89cc50e7 100644
--- a/tests/skills/iteration_plan/test_worker_preflight.py
+++ b/tests/skills/iteration_plan/test_worker_preflight.py
@@ -422,6 +422,35 @@ def test_a_stub_still_holding_a_marker_is_replaced_once_then_the_wave_stalls(
     assert code == 4 and "E-ITER-WORKER-STALLED" in line
 
 
+def test_a_rebuilt_wave_forgets_the_replacements_of_its_earlier_build(box, capsys):
+    box.start(capsys)
+    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text("A1\n")
+    marker = STUB.replace("{{RF_PLACEHOLDER:fit}}", "small")  # one marker is left
+    box.write("cards/batch-01.md", marker)
+    box.guard_log("w1")
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 1 and "a fill marker is left" in line
+    assert box.start(capsys, wid="w1b", prompt="prompts/p1b.md")[0] == 0
+    # `prepare ... --rebuild` resets the wave and the driver writes the stub again
+    workers.reset_wave(box.run, 2, box.home)
+    box.write("cards/batch-01.md", STUB)
+    box.write("prompts/p1c.md", "prompt three\n")
+    code, line = box.start(capsys, wid="w1c", prompt="prompts/p1c.md")
+    assert code == 0, line
+    states = {
+        (r["worker_id"], r["state"]) for r in tables.read(box.run.p("workers.tsv"))
+    }
+    assert states == {("w1", "abandoned"), ("w1b", "abandoned"), ("w1c", "started")}
+    # the rebuilt wave starts over: its first failure is replaced once, as for any first failure
+    box.write("cards/batch-01.md", marker)
+    box.guard_log("w1c")
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 1 and "a fill marker is left" in line
+    box.write("prompts/p1d.md", "prompt four\n")
+    code, line = box.start(capsys, wid="w1d", prompt="prompts/p1d.md")
+    assert code == 0, line
+
+
 def test_a_worker_whose_calls_left_no_guard_log_line_fails(box, capsys):
     box.start(capsys)
     box.write("cards/batch-01.md", FILLED)

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T2-after.log (full contents) ---
# T2 after the fix
$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/skills/iteration_plan/test_worker_preflight.py tests/skills/iteration_plan/test_review_loop.py -q
...................................                                      [100%]

============================= 104 passed in 8.16s ==============================
$ ruff check and ruff format --check on the two changed files
All checks passed!
2 files already formatted

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T2-before.log (full contents) ---
# T2 before the fix (old reset_wave, test added)
$ uv run pytest tests/skills/iteration_plan/test_worker_preflight.py -k rebuilt_wave_forgets -x -q
E   AssertionError: ITERPLAN worker error code=E-ITER-WORKER-STALLED message="a worker for cards/batch-01.md was already replaced once: the wave stops" run=iteration-4-20261212-0600 dir=/tmp/pytest-of-coder/pytest-2027/test_a_rebuilt_wave_forgets_th0/runs/iteration-4-20261212-0600
E   assert 4 == 0
======================= 1 failed, 44 deselected in 0.30s =======================


Codegraph context
index_state: fresh
checked_at: 2026-12-17T04:04:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol reset_wave not in the diff (Grep, call sites read): src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py lines 945, 1131, 1283 and 1964 call workers.reset_wave when a wave is rebuilt; none of them reads a worker row afterwards. The readers of the state "replaced" are workers.py register_worker (line 372) and failed_jobs_stall (line 594), both in the diff's file.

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
