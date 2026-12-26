360838ea2a0de03e8497ffbb73df9cd1a9313c34
Review one task for spec compliance.

Task brief: 
## Task 3: The failed-start endings print the line

Depends on: Task 2

In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 item 2 and the acceptance check "The error line never names a result file that this attempt did not write"; Reference 2 section D5, design decision item 3.

- `_finish_failed_start` (line 880) returns the result it built (today it returns nothing). Its one caller is `run_cmd`, at two places.
- The empty-model-list ending (call at line 2098): right after the call, inside the same `if` block, the run ends through `_exit_run` with that result and the folder `ended_dir`. The exit line at 2135 stays for a plain refusal, which wrote no result and prints no `status=` line.
- The failed transport ending (call at line 2261): right after the call, inside `if state_output_dir is not None:`, the run ends through `_exit_run` with that result and `state_output_dir`. The exit at line 2281 stays for the case with no folder.
- Both endings therefore exit 1 as today and add the line `swarm run: status=failed succeeded=0/<N>; see <path>` after their own message.

Write the tests first.

- `tests/swarm/test_done_sentinel.py`, failed starts: `test_failed_transport_build_ends_with_a_failed_result` (line 290) and a case for the empty model list also assert the `status=failed succeeded=0/<N>` line and that the named file exists. Fails today (no line).

Acceptance criteria:
- [T3.AC1] The new tests fail before the change (`./artifacts/t3-fail.md`) and pass after it (`./artifacts/t3-pass.md`).
- [T3.AC2] After the change these files pass: `tests/swarm/test_commands_run.py`, `tests/swarm/test_done_sentinel.py`, `tests/swarm/test_inv007_empty_pool.py`, `tests/swarm/test_tmux_detached.py`, `tests/swarm/test_e2e_user_guide.py`.
- [T3.AC3] The error output of a failed start holds no proxy key and no proxy address (`test_failed_start_for_too_few_models_writes_no_key_and_no_address`, `tests/swarm/test_done_sentinel.py` line 381, passes unchanged).
- [T3.AC4] No new test is added to `tests/swarm/test_inv007_empty_pool.py` (it is marked `inv`); the empty-model-list case of this task lives in `tests/swarm/test_done_sentinel.py`.
- [T3.AC5] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1768

Global constraints: 
## Constraints

- Scope is deliverable D5 of the source only (findings C-0466, C-0467). No change for any other deliverable, no new command option, no new field in the job record or the result file. `swarm status` keeps its own exit rule (`src/superclaude/cli/swarm/commands.py` lines 3513 to 3514). The background launcher keeps exit 0 for "launched" (line 1544), and the interrupted exit 130 (line 2443) is not touched.
- Line numbers in this plan were read at commit `8188dc558`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only; Reference 3 holds the current ones.
- The exit codes and the two skill texts land in the same commit and the same pull request (source: "never separated").
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, or a patched `dispatch_wave1` (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-issue1765Part05S-20261226-031152 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing cases (review finding F6). Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares.
- Only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `make lint`, `make sync-dev` and `make verify-sync` (a skill file changes) and the full test run are the executor's gate before the single commit (rule R3). Only the `src/` side of a skill is staged; nothing under `.claude/` is staged.
- An existing test that pins exit 0 for a run that did not succeed is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4). Reference 3 of the source lists the 38 measured tests; a fake dispatch that returns no workers is changed to return successful workers, and its assertion is not weakened.
- Old job records (rule R5): nothing is added to `manifest.json`; `contract_version` stays `"1.0"`; resume never rewrites the job record.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6): under `docs/swarm` only the passages the source lists are corrected, each at its current line number and only when the code change makes it wrong (Task 6). A passage outside that list is never edited; Task 7 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` (approver `COORD-IronClaude, 2026-12-26`) and the raised counts in `tests/ci_support/test_selection_check.py` line 1697, in the same commit. This plan adds no test to such a module (Task 7 checks it).
- A generated record of more than 1000 lines is not committed; Task 7 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. The pull request text says "Refs #1765 (part 05)" and uses no closing word.

Start sha: 360838ea2a0de03e8497ffbb73df9cd1a9313c34
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index bd890a0c8..a7f59eb96 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -923,12 +923,13 @@ def _finish_failed_start(
     on_completion: Any,
     run_files: list[Path],
     extra: Optional[Mapping[str, Any]] = None,
-) -> None:
+) -> Any:
     """End a run that was accepted but can call no model (issue 1765, part 04).
 
     Writes a ``failed`` result with one ``proxy_error`` record (0 attempts)
     per requested worker, then the ``terminal`` state and ``done.json``
-    through :func:`_finish_run`. ``run_files`` are the files of THIS run the
+    through :func:`_finish_run`, and returns that result so the caller can
+    exit through :func:`_exit_run`. ``run_files`` are the files of THIS run the
     result may name (job record, state file, logs); without the list the
     result builder would name whatever an older job left in the folder.
     ``extra`` adds top-level keys to the result file before the run is finished.
@@ -976,6 +977,7 @@ def _finish_failed_start(
             ),
         )
     _finish_run(contract, output_dir, job_id, on_completion)
+    return contract
 
 
 def _build_spec_from_lens(lens_name: str) -> dict[str, Any]:
@@ -2126,7 +2128,7 @@ def run_cmd(
                 )
                 raise click.exceptions.Exit(EXIT_INVALID)
             lens_name = empty_job.lens or ""
-            _finish_failed_start(
+            failed_result = _finish_failed_start(
                 workers_requested=int(empty_job.workers.count or 0),
                 mode=empty_job.amalgamation_mode,
                 status_policy=empty_job.status_policy,
@@ -2163,6 +2165,8 @@ def run_cmd(
                     ],
                 },
             )
+            # Issue 1765, part 05 -- exit 1 as before, after the status line.
+            _exit_run(failed_result, ended_dir)
         raise click.exceptions.Exit(EXIT_INVALID)
     except OSError as err:
         # output.dir of a job file can name an existing file (--output cannot).
@@ -2289,7 +2293,7 @@ def run_cmd(
         # completion file. No worker file is written and nothing is sent.
         if state_output_dir is not None:
             manifest = preflight_result.manifest
-            _finish_failed_start(
+            failed_result = _finish_failed_start(
                 workers_requested=manifest.preflight.workers_requested,
                 mode=inline_job.amalgamation_mode,
                 status_policy=inline_job.status_policy,
@@ -2309,6 +2313,8 @@ def run_cmd(
                 # the cause (already free of job-chosen names) in the result.
                 extra={"reason": "transport-unavailable", "detail": str(shown)},
             )
+            # Issue 1765, part 05 -- exit 1 as before, after the status line.
+            _exit_run(failed_result, state_output_dir)
         raise click.exceptions.Exit(EXIT_INVALID)
 
     # F-P3-3 -- transition to ``dispatching`` before Wave 1 fans out, so a
diff --git a/tests/swarm/test_done_sentinel.py b/tests/swarm/test_done_sentinel.py
index 3bb22bab7..5215d884a 100644
--- a/tests/swarm/test_done_sentinel.py
+++ b/tests/swarm/test_done_sentinel.py
@@ -325,6 +325,35 @@ def test_failed_transport_build_ends_with_a_failed_result(
         marker = json.loads((out / DONE_SENTINEL_FILENAME).read_text())
         assert marker["terminal_status"] == "failed"
         assert Path(marker["contract_path"]) == (out / "return-contract.yaml").resolve()
+    _assert_failed_status_line(result, out, count)
+
+
+def _assert_failed_status_line(result, out: Path, count: int) -> None:
+    """Issue 1765, part 05: a failed start prints the one status line after
+    its own message, and the result file the line names was written."""
+    path = (out / "return-contract.yaml").resolve()
+    line = f"swarm run: status=failed succeeded=0/{count}; see {path}"
+    assert result.stderr.splitlines()[-1] == line, result.stderr
+    assert result.stderr.count("status=") == 1
+    assert path.is_file()
+
+
+def test_empty_model_list_ends_with_a_failed_result_and_the_status_line(
+    tmp_path: Path, monkeypatch
+) -> None:
+    spec, out = _start_job(tmp_path, monkeypatch)
+    spec["workers"]["models"] = []
+    count = spec["workers"]["count"]
+    called = _no_dispatch(monkeypatch)
+    result = _start(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert called == []
+    contract = _result_file(out)
+    assert contract["status"] == "failed"
+    assert contract["workers_requested"] == count
+    assert contract["workers_succeeded"] == 0
+    _assert_failed_status_line(result, out, count)
 
 
 def test_missing_proxy_settings_end_a_first_run_with_a_failed_result(

Codegraph context
index_state: fresh
checked_at: 2026-12-26T04:32:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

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
