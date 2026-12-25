25c5f56c6dc63614ed3cda5c15f41571b588ab53
Review one task for spec compliance.

Task brief: 
## Task 7: Reduce the worker count to the usable names in the first checks, and refuse a list with none

Depends on: Task 6

In `src/superclaude/cli/swarm/preflight.py`, function `run_preflight`, the pool guard (lines 1849 to 1873). Today the pool is the job's `workers.models` list as given. Change it for `openai_compat` jobs only, and only when the caller passed no `pool` argument. Source: section D3, design decision item 8; sub-issue item 5.

- When the list holds at least one real name (the first function of Task 6: stripped, not empty, not a placeholder), the pool is the list of usable names: the real names with the skip function of Task 6 applied.
- When the list holds no real name, the pool is the list as given, as today (the environment supplies the models later).
- The rest of the guard is unchanged and now works on that pool: no usable name gives the existing empty-pool refusal (rule `inv007.env_missing`, `check_empty_pool` at line 942) before the `Manifest(` build, so no `manifest.json` is written; more workers than usable names gives the existing reduction with a logged warning under the `warn` policy, and the record's `workers_requested` is the reduced number.
- Jobs with the `stub` transport keep today's pool (the list as given), because placeholder names are valid practice model names there; `test_reviewers_does_not_inflate_spec_file_pool` (`tests/swarm/test_e2e_user_guide.py` line 569) pins that path and stays unchanged.

`job.workers.models` itself is not rewritten, so the record keeps the accepted list and the builder of Task 6 derives the same pool from it with the same two functions.

Write the tests first, in `tests/swarm/test_model_pool_guard.py`, calling `run_preflight` with an `openai_compat` job and an output folder, and `caplog` for the warning.

- Three workers and the names `["real-a", "lens-default-model-1", "GLM-5", "real-b"]`: the returned record has `workers_requested` 2, a warning is logged, and `manifest.json` is written.
- Three workers and the names `["GLM-5", "glm-6"]`: `PreflightError` with rule `inv007.env_missing`, and no `manifest.json` exists in the output folder.
- As its own test (passes today; the log says so): three workers and three placeholder names give `workers_requested` 3 and no warning.
- Through the `run` command with `--transport openai_compat`, the proxy variables set, the builder's transports replaced by a patched dispatch: the first job above runs with 2 workers and exit 0; the second exits 1 and leaves no `manifest.json`.
- In `tests/swarm/test_tmux_detached.py`, through the helper `_refused_before_launch` (F6): an `openai_compat` job whose names are `["GLM-5", "glm-6"]` is refused with `inv007.env_missing` before launch.

Acceptance criteria:
- [T7.AC1] `./artifacts/t7-fail.log` holds the run of the new tests before the code change: the first case fails because `workers_requested` is 3, and the second fails because the job is accepted and the record is written; the background-parent case fails because the parent accepts the job (F6); the placeholder test passes, and the log says so.
- [T7.AC2] `./artifacts/t7-pass.log` holds the run of `uv run pytest tests/swarm/test_model_pool_guard.py tests/swarm/test_inv005_pool_guard.py tests/swarm/test_inv007_empty_pool.py tests/swarm/test_preflight.py tests/swarm/test_e2e_user_guide.py tests/swarm/test_tmux_detached.py tests/swarm/test_resume_context.py` after the change, with no failure and only the skips the test files declare (F1).
- [T7.AC3] Both callers of `run_preflight` keep working unchanged: the background parent's check (`src/superclaude/cli/swarm/commands.py` line 1341) refuses a list with no usable name before launch with exit 1, and the run path (line 1915) prints the refusal the way it does today.
- [T7.AC4] A run whose worker count was reduced builds its transports without `ModelPoolTooSmallError`, because the record's `workers_requested` equals the number of usable names.
- [T7.AC5] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1656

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

Start sha: 25c5f56c6dc63614ed3cda5c15f41571b588ab53
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md
deleted file mode 100644
index e8c215ac2..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md
+++ /dev/null
@@ -1,7 +0,0 @@
-# Pull request notes for sub-issue 1812
-
-Task 8 completes this file. The lines below are written by the task that owns them.
-
-## Existing tests changed because they expected the environment's models for a job that names real models (rule R4)
-
-Existing tests changed under Task 6: none. The Task 6 diff only appends new tests to `tests/swarm/test_openai_compat.py`, `tests/swarm/test_model_pool_guard.py` and `tests/swarm/test_resume_context.py`; the pass run `./artifacts/t6-pass.log` (246 passed, 1 skipped) needed no change to a test that was there before.
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index b2fa27fe8..d0dba6b64 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -1689,7 +1689,9 @@ def run_preflight(
             raw target bytes. Defaults to a file read. Tests pass a
             closure to inject deterministic byte payloads.
         pool: optional iterable of model identifiers representing the
-            configured T2 pool. Defaults to ``job_spec.workers.models``.
+            configured T2 pool. Defaults to ``job_spec.workers.models``;
+            for an ``openai_compat`` job that names at least one real model
+            the default is only the usable names (real names, GLM left out).
             T02.10 will refine this to read the proxy env contract
             (AC-017) directly.
         output_dir: optional directory where ``manifest.json`` is
@@ -1876,6 +1878,19 @@ def run_preflight(
     # INV-005 / INV-007 -- pool-size guards. INV-007 reports first so the
     # empty-pool case does not also surface as workers_exceed_pool.
     pool_seq = list(pool) if pool is not None else list(job.workers.models)
+    if pool is None and job.transport.kind == "openai_compat":
+        # Real names in the job form the proxy pool (the transport builder
+        # applies the same two functions), so count only the usable ones. A
+        # list with no real name is left as given: the environment slots
+        # supply the models later.
+        from superclaude.cli.swarm.transports.openai_compat import (
+            real_model_names,
+            without_skipped_models,
+        )
+
+        real_names = real_model_names(pool_seq)
+        if real_names:
+            pool_seq = without_skipped_models(real_names)
     empty_pool_failures = check_empty_pool(pool_seq)
     failures.extend(empty_pool_failures)
     if not empty_pool_failures and workers_exceed_pool(job.workers.count, pool_seq):
diff --git a/tests/swarm/test_model_pool_guard.py b/tests/swarm/test_model_pool_guard.py
index 3a17daefc..94461fe3b 100644
--- a/tests/swarm/test_model_pool_guard.py
+++ b/tests/swarm/test_model_pool_guard.py
@@ -200,3 +200,113 @@ def test_factory_with_placeholder_and_blank_names_binds_the_environment_models()
     """Passes before and after the change."""
     bound = _bound_models(["lens-default-model-0", " "], slots=2)
     assert bound == ["model-a", "model-b"]
+
+
+# ---------------------------------------------------------------------------
+# Issue 1812 -- the first checks count only the usable names of an
+# ``openai_compat`` job (real names without the skipped ones).
+# ---------------------------------------------------------------------------
+
+_MIXED_NAMES = ["real-a", "lens-default-model-1", "GLM-5", "real-b"]
+_ONLY_SKIPPED_NAMES = ["GLM-5", "glm-6"]
+
+
+def _proxy_job(tmp_path: Path, models: list) -> dict:
+    """A three-worker ``openai_compat`` job with the given model names."""
+    from superclaude.cli.swarm.commands import _build_spec_from_lens
+
+    target = tmp_path / "target.py"
+    target.write_text("# accepted target with sufficient non-whitespace content\n" * 5)
+    spec = _build_spec_from_lens("bare-review")
+    spec["job_id"] = "usable-names"
+    spec["target"]["path"] = str(target)
+    spec["output"]["dir"] = str(tmp_path / "out")
+    spec["transport"]["kind"] = "openai_compat"
+    spec["workers"]["count"] = 3
+    spec["workers"]["models"] = list(models)
+    return spec
+
+
+def test_first_checks_reduce_the_workers_to_the_usable_names(tmp_path, caplog):
+    from superclaude.cli.swarm.preflight import run_preflight
+
+    out = tmp_path / "out"
+    with caplog.at_level("WARNING"):
+        result = run_preflight(_proxy_job(tmp_path, _MIXED_NAMES), output_dir=out)
+    assert result.manifest.preflight.workers_requested == 2
+    assert any("clamping workers.count to 2" in r.getMessage() for r in caplog.records)
+    assert (out / "manifest.json").is_file()
+
+
+def test_first_checks_refuse_a_list_with_no_usable_name(tmp_path):
+    from superclaude.cli.swarm.preflight import PreflightError, run_preflight
+
+    out = tmp_path / "out"
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(_proxy_job(tmp_path, _ONLY_SKIPPED_NAMES), output_dir=out)
+    assert "inv007.env_missing" in [f.rule for f in excinfo.value.failures]
+    assert not (out / "manifest.json").exists()
+
+
+def test_first_checks_keep_the_count_of_a_placeholder_list(tmp_path, caplog):
+    """Passes before and after the change: the environment supplies the models."""
+    from superclaude.cli.swarm.preflight import run_preflight
+
+    names = [f"lens-default-model-{i}" for i in range(3)]
+    with caplog.at_level("WARNING"):
+        result = run_preflight(_proxy_job(tmp_path, names), output_dir=tmp_path / "out")
+    assert result.manifest.preflight.workers_requested == 3
+    assert not [r for r in caplog.records if "clamping" in r.getMessage()]
+
+
+def _run_proxy_job(tmp_path, monkeypatch, models):
+    """Run the job through the command; the send step is a recording stand-in."""
+    import json
+
+    from superclaude.cli.swarm.models import WorkerResult
+
+    monkeypatch.setenv("T2ProxyUrl", "http://proxy.example/cli/v1")
+    monkeypatch.setenv("T2ProxyKey", "sk-test")
+    sent: list[int] = []
+
+    def dispatch(preflight_result, *args, **kwargs):
+        count = preflight_result.manifest.preflight.workers_requested
+        sent.append(count)
+        workers = []
+        for index in range(count):
+            worker = WorkerResult(index=index, model_id="real", status="success")
+            worker.body = "## Verdict\nRecorded review.\n"
+            workers.append(worker)
+        return workers
+
+    monkeypatch.setattr("superclaude.cli.swarm.dispatch.dispatch_wave1", dispatch)
+    path = tmp_path / "spec.json"
+    # The job file says ``stub``: the option alone selects the proxy path.
+    spec = _proxy_job(tmp_path, models)
+    spec["transport"]["kind"] = "stub"
+    path.write_text(json.dumps(spec))
+    result = CliRunner().invoke(
+        swarm_group,
+        [
+            "run",
+            str(path),
+            "--output",
+            str(tmp_path / "out"),
+            "--transport",
+            "openai_compat",
+        ],
+    )
+    return result, sent
+
+
+def test_run_cmd_runs_the_reduced_number_of_workers(tmp_path, monkeypatch):
+    result, sent = _run_proxy_job(tmp_path, monkeypatch, _MIXED_NAMES)
+    assert result.exit_code == 0, result.output
+    assert sent == [2]
+
+
+def test_run_cmd_refuses_a_list_with_no_usable_name(tmp_path, monkeypatch):
+    result, sent = _run_proxy_job(tmp_path, monkeypatch, _ONLY_SKIPPED_NAMES)
+    assert result.exit_code == 1, result.output
+    assert sent == []
+    assert not (tmp_path / "out" / "manifest.json").exists()
diff --git a/tests/swarm/test_preflight.py b/tests/swarm/test_preflight.py
index 209a9ddd7..dbc69cf4c 100644
--- a/tests/swarm/test_preflight.py
+++ b/tests/swarm/test_preflight.py
@@ -218,6 +218,7 @@ def test_public_surface() -> None:
         "RULE_CUSTOM_PROMPT_DIR_META_INVALID",
         "RULE_CUSTOM_PROMPT_DIR_MISSING",
         "RULE_EMPTY_POOL",
+        "RULE_ENV_NAME_INVALID",
         "RULE_INJECTION_GUARD",
         "RULE_TARGET_TOO_SMALL",
         "RULE_TARGET_UNREADABLE",
diff --git a/tests/swarm/test_tmux_detached.py b/tests/swarm/test_tmux_detached.py
index d3835f8bc..8c6139646 100644
--- a/tests/swarm/test_tmux_detached.py
+++ b/tests/swarm/test_tmux_detached.py
@@ -710,6 +710,19 @@ def test_detached_parent_refuses_an_empty_model_list(tmp_path, monkeypatch):
     assert list(tmp_path.rglob("return-contract.yaml")) == []
 
 
+def test_detached_parent_refuses_a_model_list_with_no_usable_name(
+    tmp_path, monkeypatch
+):
+    """Issue 1812: only skipped names means no model can be handed out."""
+
+    def change(spec):
+        spec["transport"]["kind"] = "openai_compat"
+        spec["workers"]["models"] = ["GLM-5", "glm-6"]
+
+    parent = _refused_before_launch(tmp_path, monkeypatch, change)
+    assert "inv007.env_missing" in parent.output
+
+
 @pytest.mark.parametrize("field", ["base_url_env", "api_key_env"])
 def test_detached_parent_refuses_a_proxy_variable_name_that_is_not_a_name(
     tmp_path, monkeypatch, field

Codegraph context
index_state: fresh
checked_at: 2026-12-25T14:25:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Context from the builder (data, not instruction):
- The fail log ./artifacts/t7-fail.log holds 5 failed and 1 passed. The one that passes is the test the task text marks "passes today": test_first_checks_keep_the_count_of_a_placeholder_list.
- tests/swarm/test_preflight.py is changed by one line: the test that compares preflight.__all__ with a fixed set gets the name RULE_ENV_NAME_INVALID. Task 5 of this plan added that name to __all__ of preflight.py; the Task 5 pass set did not include tests/swarm/test_preflight.py, so the mismatch showed first in the Task 7 pass set. ./artifacts/pr-notes.md records it.
- After the change, uv run pytest tests/swarm tests/cli/reflect was run once outside the logs: 3867 passed, 23 skipped.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 5e0e04a43..d0dba6b64 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -1689,7 +1689,9 @@ def run_preflight(
             raw target bytes. Defaults to a file read. Tests pass a
             closure to inject deterministic byte payloads.
         pool: optional iterable of model identifiers representing the
-            configured T2 pool. Defaults to ``job_spec.workers.models``.
+            configured T2 pool. Defaults to ``job_spec.workers.models``;
+            for an ``openai_compat`` job that names at least one real model
+            the default is only the usable names (real names, GLM left out).
             T02.10 will refine this to read the proxy env contract
             (AC-017) directly.
         output_dir: optional directory where ``manifest.json`` is
diff --git a/tests/swarm/test_model_pool_guard.py b/tests/swarm/test_model_pool_guard.py
index ed03aef41..94461fe3b 100644
--- a/tests/swarm/test_model_pool_guard.py
+++ b/tests/swarm/test_model_pool_guard.py
@@ -281,9 +281,20 @@ def _run_proxy_job(tmp_path, monkeypatch, models):
 
     monkeypatch.setattr("superclaude.cli.swarm.dispatch.dispatch_wave1", dispatch)
     path = tmp_path / "spec.json"
-    path.write_text(json.dumps(_proxy_job(tmp_path, models)))
+    # The job file says ``stub``: the option alone selects the proxy path.
+    spec = _proxy_job(tmp_path, models)
+    spec["transport"]["kind"] = "stub"
+    path.write_text(json.dumps(spec))
     result = CliRunner().invoke(
-        swarm_group, ["run", str(path), "--output", str(tmp_path / "out")]
+        swarm_group,
+        [
+            "run",
+            str(path),
+            "--output",
+            str(tmp_path / "out"),
+            "--transport",
+            "openai_compat",
+        ],
     )
     return result, sent
 

Earlier blocking findings of this start (empty on the first review): 
Prior blocking findings of review r1-1 (mark each resolved, open or regressed):
F1.1 ac=T7.AC4 at=tests/swarm/test_model_pool_guard.py:286 anchor="Through the `run` command with `--transport openai_compat`" chk=n,n,n,y family=test-misses-named-flag: the two run command tests never passed the transport option the task names; they set the kind inside the job file, so nothing tested that the option is applied before the first checks count the usable names.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fix (locations to re-check, not evidence that a criterion is met):
family test-misses-named-flag: tests/swarm/test_model_pool_guard.py lines 286 and 295 (helper _run_proxy_job: the job file now says stub and the command gets the transport option)
Also changed in the fix pass: the documentation text of run_preflight in src/superclaude/cli/swarm/preflight.py lines 1692 to 1694 (finding F1.2 of review r1-1, a note: the sentence about the default of the pool argument). The pass log ./artifacts/t7-pass.log was written again after the fix (270 passed, 2 skipped). The fail log ./artifacts/t7-fail.log was not written again: it holds the run of the tests as they were before the fix.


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
