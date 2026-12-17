a964cb5d39af5f8b9eda1f4b3d5e43c19c96403e
Review one task for spec compliance.

Task brief: ## Task 1: Make the end check of a worker wave ignore the status folder (D-1)

The `status` verb writes `status/<stamp>.md` into the run folder (`new_status_path` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py`). `DRIVER_OWN_DIRS` in `scripts/lib/workers.py` is `("receipts", "guard", "backup", "tmp")`, so `_compared_files` (called by `start_wave` and by `end_check`) counts a file under `status/` as foreign: a `status` call between a wave's start and its end check makes `end_check` raise `E-ITER-OVERWRITE-REFUSED` with the file listed as new, appends a STOP line to `record.md` and the wave has to be rebuilt. Add `status` to `DRIVER_OWN_DIRS` so that the folder is never compared. Do not change what `status` writes or where, and do not change `DRIVER_OWN`.

Add a test to `tests/skills/iteration_plan/test_worker_preflight.py`, with the `box` fixture: start worker `w1` on `cards/batch-01.md`, write the filled stub (`FILLED`) and the guard log (`box.guard_log()`), call the verb `status` for the run with `box.drive(capsys, "status")`, then call `box.drive(capsys, "worker", "--end-check", "--wave", "2")`. Reproduce first: run it on the old code and record that it fails with `E-ITER-OVERWRITE-REFUSED`.

Acceptance criteria:
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py` has `status` in `DRIVER_OWN_DIRS`, and `_compared_files` skips a file under `status/`.
- The new test in `tests/skills/iteration_plan/test_worker_preflight.py` fails on the code before the change with `E-ITER-OVERWRITE-REFUSED` and passes after it: the end check returns exit 0 with `filled=1` and the file under `status/` is still there.
- The existing test `test_a_foreign_change_or_a_new_file_stops_the_wave_and_the_file_is_restored` in the same file still passes, so a new foreign file such as `notes.md` still stops the wave; `uv run pytest tests/skills/iteration_plan/test_worker_preflight.py` passes.

AC ids: T1.AC1, T1.AC2, T1.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Do not touch the worker guard hook, the worker agent, the templates, or any file outside the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`), its tests under `tests/skills/`, the design page `docs/designs/sc-iteration-plan.md`, the command `src/superclaude/commands/iteration-plan.md` and the user guide `docs/user-guide/commands.md`.
- No new error code is added: D-3 uses the existing `E-ITER-RULING-INVALID`; `data/error-codes.json` and its test stay as they are.
- Every new test for D-1 to D-4 is run on the code before the fix and shown to fail (the task's report says which defects reproduced and which did not), then run after the fix.
- Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`; the driver is imported as `iterplan` and the modules as `lib.*` (see the top of `tests/skills/iteration_plan/test_worker_preflight.py`).
- Closing checks of the source, run by the executor before the plan is finished (F1): `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, and, through `uv run pytest`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`uv run pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`). The known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.
Start sha: a964cb5d39af5f8b9eda1f4b3d5e43c19c96403e
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
index 49e16eb14..e6ba01740 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
@@ -40,7 +40,8 @@ NEEDED_TOOLS = ("jq", "realpath", "find", "timeout")
 FILL = re.compile(r"\{\{RF_PLACEHOLDER:[^{}]*\}\}|<!-- fill -->")
 # run-folder paths the driver or the guard writes during a wave: never counted as foreign
 DRIVER_OWN = ("record.md", "state.json", "run.lock", "workers.tsv")
-DRIVER_OWN_DIRS = ("receipts", "guard", "backup", "tmp")
+# `status` is listed because the status verb writes status/<stamp>.md at any time, also inside a wave
+DRIVER_OWN_DIRS = ("receipts", "guard", "backup", "tmp", "status")
 STUB_FIRST_LINE = "Status: incomplete"
 
 
@@ -216,7 +217,7 @@ def preflight(
 # ---------------------------------------------------------------- the wave start
 def _compared_files(run: state.Run) -> dict[str, str]:
     """{relative path: sha256} of every run-folder file the driver or an earlier stage wrote, minus the files recorded as the
-    driver's own writes during a wave (record.md, state.json, receipts, workers.tsv, the guard logs, backups, the lock)."""
+    driver's own writes during a wave (record.md, state.json, receipts, workers.tsv, the guard logs, backups, the status reports, the lock)."""
     out: dict[str, str] = {}
     for f in sorted(run.path.rglob("*")):
         if not f.is_file() or f.name.startswith(".tmp-"):
diff --git a/tests/skills/iteration_plan/test_worker_preflight.py b/tests/skills/iteration_plan/test_worker_preflight.py
index 19e8adda4..2e71e7e20 100644
--- a/tests/skills/iteration_plan/test_worker_preflight.py
+++ b/tests/skills/iteration_plan/test_worker_preflight.py
@@ -454,6 +454,27 @@ def test_a_foreign_change_or_a_new_file_stops_the_wave_and_the_file_is_restored(
     assert code == 4 and "notes.md" in line and box.run.p("notes.md").exists()
 
 
+def test_a_status_call_between_the_wave_start_and_its_end_check_does_not_stop_the_wave(
+    box, capsys
+):
+    # the status verb reads a complete team file; write it before the wave starts so the wave snapshot holds it
+    box.run.p("config.lock.json").write_text(
+        (Path(__file__).parent / "fixtures" / "team-sample.json").read_text()
+    )
+    assert box.start(capsys)[0] == 0
+    box.write("cards/batch-01.md", FILLED)
+    box.guard_log()
+    code, line = box.drive(capsys, "status")
+    assert code == 0, line
+    written = sorted(p.name for p in box.run.p("status").glob("*.md"))
+    assert written  # the status verb wrote its report into the run folder
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert (
+        code == 0 and "filled=1" in line and "E-ITER-OVERWRITE-REFUSED" not in line
+    ), line
+    assert sorted(p.name for p in box.run.p("status").glob("*.md")) == written
+
+
 def test_a_changed_install_folder_stops_the_run(box, capsys, tmp_path, monkeypatch):
     fake = tmp_path / "installed-skill"
     for sub in ("scripts", "data", "templates"):

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T1-after.log (full contents) ---
# T1 after the fix
$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/skills/iteration_plan/test_worker_preflight.py -q
tests/skills/iteration_plan/test_worker_preflight.py ................... [ 43%]
.........................                                                [100%]

============================== 44 passed in 0.89s ==============================
$ uv run ruff check and ruff format --check on the two changed files
All checks passed!
2 files already formatted

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T1-before.log (full contents) ---
# T1 before the fix (old code, test added, DRIVER_OWN_DIRS without status)
$ uv run pytest tests/skills/iteration_plan/test_worker_preflight.py -k status_call_between -x -q
E   AssertionError: ITERPLAN worker error code=E-ITER-OVERWRITE-REFUSED message="wave 2: a file changed outside the workers' stubs: status/20261212T060000Z.md" run=iteration-4-20261212-0600 dir=/tmp/pytest-of-coder/pytest-2023/test_a_status_call_between_the0/runs/iteration-4-20261212-0600
E   assert (4 == 0)
======================= 1 failed, 43 deselected in 0.48s =======================


Codegraph context
index_state: fresh
checked_at: 2026-12-17T04:04:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol DRIVER_OWN_DIRS not in the diff: none (Grep of src/ and tests/ finds its only use at scripts/lib/workers.py:225, inside _compared_files in the same file, which the diff shows).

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
