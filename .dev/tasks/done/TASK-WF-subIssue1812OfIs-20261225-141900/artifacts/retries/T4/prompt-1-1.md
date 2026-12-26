e05a124107eaa748e03630fd6edb145bfb177986
Review one task for spec compliance.

Task brief: 
## Task 4: Pass the schema version and the salvage switch to both `normalize_wave2` calls

Depends on: Task 3

In `src/superclaude/cli/swarm/commands.py`: `normalize_wave2` (`src/superclaude/cli/swarm/normalize.py` line 489) already accepts `schema_version` and `salvage_enabled`, and both calls leave them out. Source: section D3, design decision item 4; sub-issue item 3.

- Run path, call at line 2218: add `schema_version=inline_job.normalization.schema_version` and `salvage_enabled=inline_job.normalization.on_parse_error.salvage`.
- Resume path in `_run_resume_branch`, call at line 2954: add the same two arguments from `rehydrated_spec.normalization`.

Stated limit: the schema version reaches the worker's side file (`.meta.json`), which is what the source asks for. The built-in recipes write a fixed `"schema_version": "1.0"` into the final text itself (for example `src/superclaude/cli/swarm/recipes/bare_review_v1.py` line 284), and this task does not change them, so a job with version `2.0` shows `2.0` in the side file and `1.0` in the matching final file. Task 8 puts this in the pull request notes.

Write the tests first, in `tests/swarm/test_parse_error_salvage.py`, with the recipe fixture `install_recipe` the file's existing run tests use (for example `test_salvage_disabled_blocks_promotion`, line 268) and a patched dispatch that returns one worker with status `parse_error` and a salvageable body (the stub transport always returns success, so it cannot produce this worker).

- New run through the `run` command with `normalization.on_parse_error.salvage` false and `normalization.schema_version` `2.0` in the job file: the worker stays `parse_error`, its `.meta.json` holds `salvage_reason` `rejected_salvage_disabled` and schema version `2.0`.
- The same job with salvage true, as its own test: the worker is promoted, which proves the body was salvageable (the promotion passes today; the schema version `2.0` in the side file fails today).
- Resumed run: the salvage-off job above with that worker's files removed is resumed with `--resume`; the redispatched worker stays `parse_error` with the same reason and schema version.

Acceptance criteria:
- [T4.AC1] `./artifacts/t4-fail.log` holds the run of the new tests before the code change: the salvage-off tests fail because the worker is promoted, and every test fails on the side file's schema version, which is `1.0`.
- [T4.AC2] `./artifacts/t4-pass.log` holds the run of `uv run pytest tests/swarm/test_parse_error_salvage.py tests/swarm/test_resume_context.py tests/swarm/test_commands_run.py` after the change, with every test passing.
- [T4.AC3] A job with default settings produces the same side files as before: the 16 existing tests of `tests/swarm/test_parse_error_salvage.py` pass unchanged.
- [T4.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:2218

Global constraints: 
## Constraints

- Scope is deliverable D3 of the source only (findings C-0389, C-0463, C-0465). No change for any other deliverable and no new command option.
- Order (the source's "Needs first" and "Parallel" lines): deliverables 01 and 02 are already in the tree (the job record field `accepted_delimiters` at `src/superclaude/cli/swarm/models.py` line 1460, and the moved background branch in `src/superclaude/cli/swarm/commands.py`), so nothing waits on them. This work may run beside deliverable 06 only, because it shares `commands.py` and `preflight.py` with the other deliverables.
- Size: the tasks below add up to about 6 hours, under the source's 8 hour limit, so the plan is not split before the variable names and model list part (Tasks 5 to 7).
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport` or a patched dispatch or builder function (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. Every case marked "passes today" is written as its own test, so that it does not hide inside a test that fails. The failing output and the passing output are saved under `./artifacts/`.
- Move first (rule R8 of the source): Task 1 is a pure move, followed by one run of `uv run pytest tests/swarm` whose output is saved, before any later task changes behaviour.
- Apart from that one run, run only the test files a task names while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` and `make lint` are the executor's gate before the single commit (rule R3 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`), so that no live test sends a request (F1).
- Old job records (rule R5 of the source): every new field of the job record is optional with default `None`, and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. In this plan an old record is one that holds `accepted_workers` and lacks the seven new fields; a record without `accepted_workers` is already refused on a partial resume (`test_partial_provider_resume_refuses_unrecoverable_inputs`, `tests/swarm/test_resume_context.py` line 606) and that stays.
- The job record holds names of environment variables, never their values. No secret value may reach `manifest.json` or `return-contract.yaml`. Because a job file can now name the variables, Task 5 also makes the transport save a network error by its class name only, so that an error text cannot carry a variable's value into a saved file (finding F5 of the plan review, in the source's regeneration section). This change and the name-shape refusal of Task 5 (finding F3) are the two code changes in this plan that the sub-issue text does not name.
- The reflect command is unchanged: `src/superclaude/cli/reflect/ensemble.py` is not edited, and its calls (`_resolve_run_transport_factory` at line 177 without model names in production, `read_env_for_pool` at line 267 without `pool_models`) behave as before.
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4 of the source). `test_reviewers_does_not_inflate_spec_file_pool` (`tests/swarm/test_e2e_user_guide.py` line 569) must keep passing unchanged.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source).
- Under `docs/swarm` only the two lines Task 8 names are corrected (rule R6 of the source).
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: e05a124107eaa748e03630fd6edb145bfb177986
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index bad273de6..e52faba5b 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -2219,6 +2219,8 @@ def run_cmd(
             stamped_workers,
             recipe_name=recipe_name,
             recipe_args=recipe_args,
+            schema_version=inline_job.normalization.schema_version,
+            salvage_enabled=inline_job.normalization.on_parse_error.salvage,
         )
         # PG2 C1 -- populate the recommended-next-command substitutions from the
         # succeeded reviewers' final_paths so the contract carries a COPY-PASTEABLE
@@ -2955,6 +2957,8 @@ def _run_resume_branch(
                 redispatched,
                 recipe_name=recipe_name,
                 recipe_args=recipe_args,
+                schema_version=rehydrated_spec.normalization.schema_version,
+                salvage_enabled=rehydrated_spec.normalization.on_parse_error.salvage,
             )
         except KeyError as exc:
             click.echo(
diff --git a/tests/swarm/test_parse_error_salvage.py b/tests/swarm/test_parse_error_salvage.py
index 65c9716e0..965fd7aef 100644
--- a/tests/swarm/test_parse_error_salvage.py
+++ b/tests/swarm/test_parse_error_salvage.py
@@ -357,3 +357,105 @@ def test_recipe_exception_records_no_recipe_signal_reason(tmp_path, install_reci
     assert meta["salvaged"] is False
     assert meta["salvage_reason"] == SALVAGE_REJECTED_NO_RECIPE_SIGNAL
     assert "synthetic parse failure" in meta["error"]
+
+
+# ---------------------------------------------------------------------------
+# 6 -- Issue 1812: the run and the resume pass the job's own salvage switch
+#      and schema version to the normalize step
+# ---------------------------------------------------------------------------
+
+
+def _run_job_with_one_parse_error(tmp_path, monkeypatch, install_recipe, *, salvage):
+    """Run a stub job whose slot 0 answers ``parse_error`` with a body."""
+    from click.testing import CliRunner
+
+    from superclaude.cli.swarm.commands import _build_spec_from_lens, run_cmd
+
+    install_recipe("findings_table_v1", _SalvagingRecipe())
+
+    def dispatch(preflight_result, **kwargs):
+        del kwargs
+        workers = []
+        for index in range(preflight_result.manifest.preflight.workers_requested):
+            worker = WorkerResult(
+                index=index,
+                model_id=f"model-{index}",
+                status="parse_error" if index == 0 else "success",
+            )
+            worker.body = "messy body"
+            workers.append(worker)
+        return workers
+
+    monkeypatch.setattr("superclaude.cli.swarm.dispatch.dispatch_wave1", dispatch)
+    target = tmp_path / "target.py"
+    target.write_text("# accepted target with sufficient non-whitespace content\n" * 5)
+    output = tmp_path / "out"
+    spec = _build_spec_from_lens("bare-review")
+    spec["job_id"] = "salvage-job"
+    spec["target"]["path"] = str(target)
+    spec["output"]["dir"] = str(output)
+    spec["normalization"]["recipe"] = "findings_table_v1"
+    spec["normalization"]["schema_version"] = "2.0"
+    spec["normalization"]["on_parse_error"]["salvage"] = salvage
+    path = tmp_path / "spec.json"
+    path.write_text(json.dumps(spec))
+    result = CliRunner().invoke(run_cmd, [str(path), "--output", str(output)])
+    assert result.exit_code == 0, result.output
+    return output
+
+
+def _slot_zero_meta(output: Path) -> dict:
+    """The three side-file values these tests compare, for worker slot 0."""
+    (path,) = [p for p in output.glob("*.meta.json") if "-00-" in p.name]
+    meta = json.loads(path.read_text(encoding="utf-8"))
+    return {key: meta[key] for key in ("status", "salvage_reason", "schema_version")}
+
+
+_KEPT_PARSE_ERROR = {
+    "status": "parse_error",
+    "salvage_reason": SALVAGE_REJECTED_DISABLED,
+    "schema_version": "2.0",
+}
+
+
+def test_run_with_salvage_off_keeps_the_parse_error(
+    tmp_path, monkeypatch, install_recipe
+):
+    output = _run_job_with_one_parse_error(
+        tmp_path, monkeypatch, install_recipe, salvage=False
+    )
+    assert _slot_zero_meta(output) == _KEPT_PARSE_ERROR
+
+
+def test_run_with_salvage_on_promotes_the_same_worker(
+    tmp_path, monkeypatch, install_recipe
+):
+    """Proves the body is salvageable, so the test above tests the switch."""
+    output = _run_job_with_one_parse_error(
+        tmp_path, monkeypatch, install_recipe, salvage=True
+    )
+    assert _slot_zero_meta(output) == {
+        "status": "success",
+        "salvage_reason": SALVAGE_PROMOTED,
+        "schema_version": "2.0",
+    }
+
+
+def test_resume_with_salvage_off_keeps_the_parse_error(
+    tmp_path, monkeypatch, install_recipe
+):
+    from click.testing import CliRunner
+
+    from superclaude.cli.swarm.commands import run_cmd
+
+    output = _run_job_with_one_parse_error(
+        tmp_path, monkeypatch, install_recipe, salvage=False
+    )
+    for path in [p for p in output.iterdir() if "-00-" in p.name]:
+        path.unlink()
+    result = CliRunner().invoke(
+        run_cmd, ["--resume", "salvage-job", "--output", str(output)]
+    )
+    assert result.exit_code == 0, result.output
+    assert "redispatched=1" in result.output
+    assert _slot_zero_meta(output) == _KEPT_PARSE_ERROR

New file .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t4-fail.log (64 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t4-fail.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_parse_error_salvage.py
...................FFF                                                   [100%]
=================================== FAILURES ===================================
_______________ test_run_with_salvage_off_keeps_the_parse_error ________________
tests/swarm/test_parse_error_salvage.py:427: in test_run_with_salvage_off_keeps_the_parse_error
... (middle left out; read the file for all of it) ...
=========================== short test summary info ============================
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_decision_promotes_parse_error_with_recovery
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_decision_rejects_non_parse_error[success]
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_decision_rejects_non_parse_error[timeout]
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_decision_rejects_non_parse_error[proxy_error]
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_decision_rejects_when_salvage_disabled
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_decision_rejects_when_recipe_did_not_signal_salvage
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_decision_rejects_empty_text_even_when_salvaged
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_parse_error_promotes_status_to_success
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_parse_error_returns_unchanged_copy_on_rejection
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_parse_error_does_not_mutate_input
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_parse_error_does_not_promote_success_worker
PASSED tests/swarm/test_parse_error_salvage.py::test_salvageable_fixture_promotes_to_success
PASSED tests/swarm/test_parse_error_salvage.py::test_non_salvageable_fixture_stays_parse_error
PASSED tests/swarm/test_parse_error_salvage.py::test_salvage_disabled_blocks_promotion
PASSED tests/swarm/test_parse_error_salvage.py::test_empty_text_blocks_promotion
PASSED tests/swarm/test_parse_error_salvage.py::test_success_worker_records_not_parse_error_reason
PASSED tests/swarm/test_parse_error_salvage.py::test_hard_failure_meta_omits_salvage_reason[timeout]
PASSED tests/swarm/test_parse_error_salvage.py::test_hard_failure_meta_omits_salvage_reason[proxy_error]
PASSED tests/swarm/test_parse_error_salvage.py::test_recipe_exception_records_no_recipe_signal_reason
FAILED tests/swarm/test_parse_error_salvage.py::test_run_with_salvage_off_keeps_the_parse_error
FAILED tests/swarm/test_parse_error_salvage.py::test_run_with_salvage_on_promotes_the_same_worker
FAILED tests/swarm/test_parse_error_salvage.py::test_resume_with_salvage_off_keeps_the_parse_error
3 failed, 19 passed, 1 warning in 0.99s
rc=1

New file .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t4-pass.log (12 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t4-pass.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q -rs tests/swarm/test_parse_error_salvage.py tests/swarm/test_resume_context.py tests/swarm/test_commands_run.py
........................................................................ [ 40%]
........................................................................ [ 81%]
................................                                         [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
176 passed, 1 warning in 10.25s
rc=0

Codegraph context
index_state: fresh
checked_at: 2026-12-25T14:25:40Z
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
