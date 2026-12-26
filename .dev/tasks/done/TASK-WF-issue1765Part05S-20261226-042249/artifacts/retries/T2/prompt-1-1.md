4a19d19a2107749ca1a562bbed5728a3a3a7e036
Review one task for spec compliance.

Task brief: 
## Task 2: Use the table for resumed runs

Depends on: Task 1

In `_run_resume_branch` (`src/superclaude/cli/swarm/commands.py`, definition at line 2820), the ending `raise click.exceptions.Exit(EXIT_OK)` at line 3359 is replaced by the helper `_exit_run` of Task 1, with `result_contract` and `output_path`. The line on the standard output (`swarm run --resume: ...`, lines 3353 to 3358) stays as it is. The error line has the same form as for a new run (it starts `swarm run: status=`). Source: Reference 1 item 1 ("used by new and resumed runs"); Reference 2 section D5, design decision item 1.

Write the tests first, in `tests/swarm/test_resume_crash_recovery.py`, the way `test_resume_completion_policy_status_and_order` (line 693) sets up a resume with a patched dispatch.

- A resume that ends with 3 of 3 workers succeeded exits 0 with no `status=` line; 2 of 3 exits 3; 1 of 3 and 0 of 3 exit 1. For 3 and 1 the error output holds the exact line, and the path it names is the result file this resume wrote (its `job_id` is the resumed job). The 3-of-3 case passes today and is its own case; the others fail today (exit 0).
- `tests/swarm/test_resume_crash_recovery.py`, refused resume: a resume refused before it starts prints no `status=` text on the error output. Passes today and is its own case. (review finding F7)

Existing tests that pin the old behaviour for a resume, each changed here (rule R4):

- `tests/swarm/test_resume_crash_recovery.py` line 693: 1 for the cases `False-0-*`, 3 for the cases `False-2-*`; the other cases keep exit 0.
- `tests/swarm/test_battle_resume_20261120.py` lines 188 and 354: the accepted codes become `(0, 1, 3)` (source: "accept `(0, 1)`; add 3").
- `tests/swarm/test_parse_error_salvage.py`, `test_resume_with_salvage_off_keeps_the_parse_error` (line 451 on): the code expected from its resume follows the status of the resumed result.

Acceptance criteria:
- [T2.AC1] The new tests fail before the change (`./artifacts/t2-fail.md`, which names the 3-of-3 case and the refused-resume case (review finding F7) as passing) and pass after it (`./artifacts/t2-pass.md`).
- [T2.AC2] After the change these files pass: `tests/swarm/test_resume_crash_recovery.py`, `tests/swarm/test_battle_resume_20261120.py`, `tests/swarm/test_parse_error_salvage.py`, `tests/swarm/test_resume_context.py`, `tests/swarm/test_force_relens.py`.
- [T2.AC3] A resume that is refused before it starts still exits 1 or 2 with its own message and no `status=` line.
- [T2.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:2820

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

Start sha: 4a19d19a2107749ca1a562bbed5728a3a3a7e036
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 685e56c7c..bd890a0c8 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -2882,7 +2882,8 @@ def _run_resume_branch(
            ``merged.md`` from the crashed prior run is deleted before
            the regenerated body lands (INV-010 / T06.02).
         8. Emit a grep-friendly success line on stdout (mode=resume,
-           workers, skipped, redispatched counts) and exit 0.
+           workers, skipped, redispatched counts) and exit with the
+           code of the resumed result's status (:func:`_exit_run`).
 
     Args:
         job_id: the prior job identifier the operator wants to resume.
@@ -3387,7 +3388,7 @@ def _run_resume_branch(
         f"skipped={len(succeeded)} "
         f"redispatched={len(remaining_indices)}"
     )
-    raise click.exceptions.Exit(EXIT_OK)
+    _exit_run(result_contract, output_path)
 
 
 # ---------------------------------------------------------------------------
diff --git a/tests/swarm/test_battle_resume_20261120.py b/tests/swarm/test_battle_resume_20261120.py
index eb4210422..2cd97572f 100644
--- a/tests/swarm/test_battle_resume_20261120.py
+++ b/tests/swarm/test_battle_resume_20261120.py
@@ -185,7 +185,7 @@ def test_two_partial_resumes_truthful_paths(
         result = resume(output, job)
         if result.exception and not isinstance(result.exception, SystemExit):
             raise result.exception
-        assert result.exit_code in (0, 1), result.output
+        assert result.exit_code in (0, 1, 3), result.output
         contract = yaml.safe_load((output / "return-contract.yaml").read_text())
         assert (output / "manifest.json").read_bytes() == manifest
         assert all((output / p).read_bytes() == data for p, data in completed.items())
@@ -351,7 +351,7 @@ def test_saved_retention_toggle_between_partial_resumes(tmp_path, monkeypatch, i
             if str(p).endswith((".raw.md", ".meta.json", ".final.md"))
         }
         result = resume(output, job)
-        assert result.exit_code in (0, 1), result.output
+        assert result.exit_code in (0, 1, 3), result.output
         contract = yaml.safe_load((output / "return-contract.yaml").read_text())
         assert manifest_path.read_bytes() == manifest_bytes
         assert all((output / p).read_bytes() == body for p, body in before.items())
diff --git a/tests/swarm/test_parse_error_salvage.py b/tests/swarm/test_parse_error_salvage.py
index d03b0852e..36ead50bb 100644
--- a/tests/swarm/test_parse_error_salvage.py
+++ b/tests/swarm/test_parse_error_salvage.py
@@ -458,6 +458,8 @@ def test_resume_with_salvage_off_keeps_the_parse_error(
     result = CliRunner().invoke(
         run_cmd, ["--resume", "salvage-job", "--output", str(output)]
     )
-    assert result.exit_code == 0, result.output
+    # Issue 1765, part 05: the exit code follows the resumed result's status;
+    # the kept parse error leaves 2 of 3 workers succeeded.
+    assert result.exit_code == 3, result.output
     assert "redispatched=1" in result.output
     assert _slot_zero_meta(output) == _KEPT_PARSE_ERROR
diff --git a/tests/swarm/test_resume_crash_recovery.py b/tests/swarm/test_resume_crash_recovery.py
index 422fcadc3..2404fdc76 100644
--- a/tests/swarm/test_resume_crash_recovery.py
+++ b/tests/swarm/test_resume_crash_recovery.py
@@ -690,7 +690,10 @@ def test_resume_completion_policy_status_and_order(
     monkeypatch.setattr(reducer, "emit_contract", contract)
     monkeypatch.setattr(reducer, "emit_done_sentinel", marker)
     result = CliRunner().invoke(run_cmd, ["--resume", job_id, "--output", str(out)])
-    assert result.exit_code == EXIT_OK, result.output
+    # Issue 1765, part 05: the exit code follows the resumed result's status.
+    assert result.exit_code == (
+        EXIT_OK if skip_all else {0: 1, 2: 3, 3: EXIT_OK}[successes]
+    ), result.output
     assert calls == ([] if skip_all else [3])
     assert events == (
         ["accepted", "contract", "terminal", "marker"]
@@ -1376,3 +1379,79 @@ def test_resume_without_proxy_settings_is_refused_and_keeps_every_file(
     assert "cannot construct" in result.output
     assert _artifact_bytes(out) == before
     assert not commands._ACTIVE_OUTPUTS
+
+
+# ---------------------------------------------------------------------------
+# Issue 1765, part 05 -- a resumed run reports its status in the exit code.
+# ---------------------------------------------------------------------------
+
+
+def _resume_with_successes(tmp_path, monkeypatch, successes):
+    """Resume a finished 3-worker job whose workers must all run again."""
+    import superclaude.cli.swarm.dispatch as dispatch
+    import superclaude.cli.swarm.normalize as normalize
+
+    out, job_id = _completed_stub_run(tmp_path, monkeypatch)
+    for meta in out.glob("*.meta.json"):
+        data = json.loads(meta.read_text())
+        data["status"] = "timeout"
+        meta.write_text(json.dumps(data))
+
+    def workers(pf, **kwargs):
+        return [
+            WorkerResult(index=i, status="success" if i < successes else "timeout")
+            for i in range(3)
+        ]
+
+    monkeypatch.setattr(dispatch, "dispatch_wave1", workers)
+    monkeypatch.setattr(normalize, "normalize_wave2", lambda workers, **kwargs: workers)
+    result = CliRunner().invoke(run_cmd, ["--resume", job_id, "--output", str(out)])
+    return result, out, job_id
+
+
+def test_resume_with_every_worker_succeeded_exits_0_without_a_status_line(
+    tmp_path, monkeypatch
+):
+    result, out, job_id = _resume_with_successes(tmp_path, monkeypatch, 3)
+    assert result.exit_code == 0, result.output
+    assert "status=" not in result.stderr
+    assert f"swarm run --resume: job_id={job_id}" in result.stdout
+
+
+@pytest.mark.parametrize(
+    ("successes", "status", "code"),
+    [(2, "partial", 3), (1, "failed", 1), (0, "failed", 1)],
+)
+def test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line(
+    tmp_path, monkeypatch, successes, status, code
+):
+    import yaml
+
+    result, out, job_id = _resume_with_successes(tmp_path, monkeypatch, successes)
+    assert result.exit_code == code, result.output
+    # The line on the standard output stays as it was.
+    assert f"swarm run --resume: job_id={job_id}" in result.stdout
+    contract_path = (out / "return-contract.yaml").resolve()
+    line = f"swarm run: status={status} succeeded={successes}/3; see {contract_path}"
+    assert line in result.stderr.splitlines(), result.stderr
+    assert result.stderr.count("status=") == 1
+    # The file the line names is the one this resume wrote.
+    contract = yaml.safe_load(contract_path.read_text())
+    assert contract["job_id"] == job_id
+    assert contract["status"] == status
+
+
+@pytest.mark.parametrize("refusal", ["missing", "mismatch"])
+def test_refused_resume_prints_no_status_line(tmp_path, refusal):
+    out = tmp_path / "out"
+    manifest = _write_manifest(out, workers_requested=3)
+    if refusal == "missing":
+        manifest.unlink()
+    else:
+        data = json.loads(manifest.read_text())
+        data["job_id"] = "different-job"
+        manifest.write_text(json.dumps(data))
+    result = CliRunner().invoke(run_cmd, ["--resume", JOB_ID, "--output", str(out)])
+    assert result.exit_code in (1, 2), result.output
+    assert "status=" not in result.stderr
+    assert not (out / "return-contract.yaml").exists()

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
