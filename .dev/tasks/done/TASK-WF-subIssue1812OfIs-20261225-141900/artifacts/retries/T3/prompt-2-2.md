8b65ebb98b3557c5fbeb72db88f6060d8a437abb
Review one task for spec compliance.

Task brief: 
## Task 3: Restore the saved settings in `resume_mode`

Depends on: Task 2

In `src/superclaude/cli/swarm/preflight.py`, in the one `JobSpec` build of `resume_mode` that Task 1 left: restore each saved value when its field is not `None`, and keep today's value when it is `None`. Source: section D3, design decision item 3 and the paragraph "What an old manifest resumes with"; sub-issue items 2 and 6.

- `amalgamation_mode` from `accepted_amalgamation_mode`, else the `JobSpec` default (`normalize+merge`).
- `status_policy` from a copy of `accepted_status_policy`, else the default `StatusPolicy()`.
- `normalization.schema_version` from `accepted_schema_version`, else `1.0`.
- `normalization.on_parse_error.salvage` from `accepted_salvage`, else true. The test is `is not None`, so a saved false stays false.
- `transport.base_url_env` and `transport.api_key_env` from the two saved names, else the `TransportSpec` defaults (`T2ProxyUrl`, `T2ProxyKey`).
- Recipe: on an ordinary resume, `accepted_recipe` when it is a non-empty string, else `snapshot.recipe_name` (the source's one written exception to "an empty saved value is kept": an empty or missing recipe falls back to the lens snapshot, as today). With `force_relens` the recipe and the prompt come from the live lens and every other setting comes from the record.

In the same function, reword the passage of its documentation text (lines 1991 to 1993) that says `transport.base_url_env` keeps its default on resume: after this task the two variable names are restored, and `output.dir` and the `runtime` settings are still not. Also reword line 1979, which says the resumed recipe comes from the lens snapshot (F7).

`_run_resume_branch` (`src/superclaude/cli/swarm/commands.py`) already reads `rehydrated_spec.amalgamation_mode` (line 2766) and `rehydrated_spec.normalization.recipe` (line 2767), and passes `rehydrated_spec.status_policy` to the result step (`reduce_wave3` call, lines 3048 to 3053), so the restored merge mode, recipe and status rule reach the resumed run without an edit there. The recipe name is written into each worker's side file by `src/superclaude/cli/swarm/normalize.py` (lines 345 to 350).

Write the tests first, in `tests/swarm/test_resume_context.py`. Stub transport or patched dispatch only. Helpers: `_fresh` (line 27) builds the first run. `_resume` (line 70) forbids any redispatch and expects three skipped workers, so every case below that removes a worker's files calls the `run` command with `--resume` itself. `_legacy` (line 254) removes the target and leaves new keys in place, so it does not make an old record in this plan's sense: add one small helper to the test file that removes exactly the seven new keys from `manifest.json`, and use it for every old-record case here and in Tasks 5 and 6.

- All workers succeed: a job with merge mode `normalize`, status floor 3 and the recipe `passthrough` (registered in `src/superclaude/cli/swarm/recipes/__init__.py`, and not the default lens's recipe) is run, one worker's files are removed and the job is resumed. `resume_mode` returns the same three values, the resumed `return-contract.yaml` shows merge mode `normalize` and status `success`, no `merged.md` exists in the output folder, and the redispatched worker's `.meta.json` holds the recipe `passthrough`.
- Two of three succeed: the same job is resumed with a patched dispatch that returns a failed worker for the removed slot. The resumed `return-contract.yaml` shows status `failed`, because two successes are below the saved floor of 3 (with the default floor of 2 it would be `partial`). This is a separate case because below the floor no merged file is written whatever the merge mode is, so the first case alone would not prove the status rule.
- Present values: a record with schema version `2.0`, salvage false, `success_first` false and two custom variable names gives a `resume_mode` job with exactly those values.
- Missing values, as its own test (passes today; the log says so): the same record with the seven keys removed by the new helper gives merge mode `normalize+merge`, the default status rule, the snapshot's recipe, schema version `1.0`, salvage true, `T2ProxyUrl` and `T2ProxyKey`.
- Empty recipe, as its own test (passes today; the log says so): a record whose `accepted_recipe` is an empty string resumes with the snapshot's recipe.
- Changed lens, ordinary resume, as its own test (passes today, because today's resume already reads the lens snapshot in the record and not the live registry; the log says so): with the live lens registry patched to a different prompt and recipe, an ordinary resume returns the record's prompt and recipe.
- Changed lens with `force_relens=True`: for a record that holds non-default values in the seven fields, only the prompt, the recipe, the lens name and the recommended next command template differ from the ordinary resume, and merge mode, status rule, schema version, salvage and the two variable names still come from the record.
- The bytes of `manifest.json` are equal before and after each resume in these tests.
- Coverage guard: build a job with a non-default value in every setting of the job file, run `run_preflight` with an output folder, call `resume_mode` on the written record, and compare the resumed job with the job as the first checks accepted it (the job after `run_preflight`, because a custom prompt folder changes the prompt fields there), both as dictionaries. The test first asserts that every leaf setting of the built job differs from the default `JobSpec`; a leaf that cannot differ is on a short written list with its reason. Every key path that differs between the two jobs must be on a second list written in the test, with one reason per entry: for example `output.dir`, which the resume command sets from `--output`, and `runtime.on_completion.write_done_sentinel`, which resume does not restore (a known limit that this deliverable does not change). A setting added later fails the test either way: the non-default check if the test does not set it, the comparison if resume drops it.
- No-secret test, as its own test (passes today; the log says so): with `T2ProxyKey` set to a marker string and the stub transport, neither `manifest.json` nor `return-contract.yaml` holds the marker after a run and after a resume.

Acceptance criteria:
- [T3.AC1] `./artifacts/t3-fail.log` holds the run of the new tests before the code change: the two resumed-run cases, the present-values test, the `force_relens` test and the coverage guard fail because resume returns the defaults; the missing-values test, the empty-recipe test, the ordinary changed-lens test and the no-secret test pass, and the log says so.
- [T3.AC2] `./artifacts/t3-pass.log` holds the run of `uv run pytest tests/swarm/test_resume_context.py tests/swarm/test_force_relens.py tests/swarm/test_resume_uses_manifest_lens.py tests/swarm/test_manifest_durable.py tests/swarm/test_raw_retention.py tests/swarm/test_resume_crash_recovery.py tests/swarm/test_inv_suite.py` after the change, with no failure and only the skips the test files declare (F1).
- [T3.AC3] The two lists of the coverage guard are in the test file, and each entry has a reason.
- [T3.AC4] An old record resumes with the values of the source's paragraph "What an old manifest resumes with", and its bytes do not change.
- [T3.AC5] The documentation text of `resume_mode` no longer says that `transport.base_url_env` keeps its default.
- [T3.AC6] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1956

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

Start sha: 8b65ebb98b3557c5fbeb72db88f6060d8a437abb
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index bcecac628..d0dba6b64 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -145,6 +145,11 @@ RULE_CUSTOM_PROMPT_DIR_MISSING: str = "custom_prompt_dir.missing"
 RULE_CUSTOM_PROMPT_DIR_META_INVALID: str = "custom_prompt_dir.meta_invalid"
 """FR-021 -- ``meta.yaml`` cannot be parsed or is not a top-level mapping."""
 
+RULE_ENV_NAME_INVALID: str = "transport.env_name_invalid"
+"""``transport.base_url_env`` / ``api_key_env`` is not shaped like a variable name."""
+
+_ENV_NAME_PATTERN = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
+
 
 MIN_TARGET_NON_WHITESPACE_BYTES: int = 50
 """IMM-4 byte floor -- mirrors :class:`Truncation` ``byte_floor`` default."""
@@ -1684,7 +1689,9 @@ def run_preflight(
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
@@ -1732,6 +1739,28 @@ def run_preflight(
 
     job: JobSpec = _coerce_jobspec(spec_dict)
 
+    # The two transport fields hold NAMES of environment variables. A value
+    # (for example a key) typed there would be saved in the job record and
+    # printed in the missing-variable error, so anything not shaped like a
+    # name is refused here, before any file is written. The message names the
+    # field and never holds the value.
+    bad_names = [
+        PreflightFailure(
+            rule=RULE_ENV_NAME_INVALID,
+            path=f"transport.{field_name}",
+            message=(
+                f"transport.{field_name} must be the name of an environment "
+                "variable (letters, digits and underscores, not starting "
+                "with a digit); its value is not shown."
+            ),
+            reason="schema-invalid",
+        )
+        for field_name in ("base_url_env", "api_key_env")
+        if not _ENV_NAME_PATTERN.fullmatch(getattr(job.transport, field_name))
+    ]
+    if bad_names:
+        raise PreflightError(bad_names)
+
     failures: list[PreflightFailure] = []
 
     # ----- Phase 2: lens resolution + materialization --------------------
@@ -1849,6 +1878,19 @@ def run_preflight(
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
@@ -1983,7 +2025,17 @@ def resume_mode(
         * ``transport.kind`` -- :attr:`PreflightSummary.transport_kind`.
         * ``prompt.system`` -- :attr:`ResolvedLensEntry.system_prompt_fragment`.
         * ``prompt.user_template`` -- :attr:`ResolvedLensEntry.user_template`.
-        * ``normalization.recipe`` -- :attr:`ResolvedLensEntry.recipe_name`.
+        * ``normalization.recipe`` -- the job's saved recipe
+          (:attr:`Manifest.accepted_recipe`); a missing or empty saved value
+          falls back to :attr:`ResolvedLensEntry.recipe_name`.
+        * ``amalgamation_mode``, ``status_policy``,
+          ``normalization.schema_version``,
+          ``normalization.on_parse_error.salvage``, ``transport.base_url_env``
+          and ``transport.api_key_env`` -- the job's saved values (the
+          ``accepted_*`` fields). A record written before these fields existed
+          holds none of them and resumes with the :class:`JobSpec` defaults,
+          as it always did. The last two are names of environment variables,
+          never their values.
         * ``caller`` and ``target.path`` / truncation cap -- accepted manifest
           context when present; otherwise their dataclass defaults.
         * ``recommended_next_command_template`` -- the accepted effective
@@ -1995,9 +2047,9 @@ def resume_mode(
     This function reads only the manifest and never rewrites it, preserving
     exact bytes even for historical files with missing optional keys. New
     preflight manifests persist the above context before dispatch, so an
-    interrupted job needs no return contract. Other unavailable fields such
-    as ``output.dir``, ``transport.base_url_env`` and custom prompts retain
-    defaults; this is not a complete job-spec restoration.
+    interrupted job needs no return contract. Fields the record does not hold,
+    such as ``output.dir`` and the ``runtime`` settings, retain defaults; this
+    is not a complete job-spec restoration.
 
     The ``run_cmd --resume`` reduction caller separately restores contract-only
     context (lens source, caller metadata and target checksum/truncation state).
@@ -2108,14 +2160,15 @@ def resume_mode(
                 user_template=snapshot.user_template,
             )
         )
-        recipe = snapshot.recipe_name
+        # An empty or missing saved recipe falls back to the lens snapshot.
+        recipe = manifest.accepted_recipe or snapshot.recipe_name
         next_command_template = (
             manifest.recommended_next_command_template
             if manifest.recommended_next_command_template is not None
             else snapshot.recommended_next_command_template
         )
 
-    return JobSpec(
+    job = JobSpec(
         job_id=manifest.job_id,
         lens=lens_name,
         caller=caller,
@@ -2132,6 +2185,21 @@ def resume_mode(
         output=output,
         recommended_next_command_template=next_command_template,
     )
+    # The job's own saved settings. None means the record was written before
+    # the field existed, and the default above stays (a saved False is kept).
+    if manifest.accepted_amalgamation_mode is not None:
+        job.amalgamation_mode = manifest.accepted_amalgamation_mode
+    if manifest.accepted_status_policy is not None:
+        job.status_policy = dataclasses.replace(manifest.accepted_status_policy)
+    if manifest.accepted_schema_version is not None:
+        job.normalization.schema_version = manifest.accepted_schema_version
+    if manifest.accepted_salvage is not None:
+        job.normalization.on_parse_error.salvage = manifest.accepted_salvage
+    if manifest.accepted_base_url_env is not None:
+        job.transport.base_url_env = manifest.accepted_base_url_env
+    if manifest.accepted_api_key_env is not None:
+        job.transport.api_key_env = manifest.accepted_api_key_env
+    return job
 
 
 # ---------------------------------------------------------------------------
@@ -2154,6 +2222,7 @@ __all__ = [
     "RULE_CUSTOM_PROMPT_DIR_META_INVALID",
     "RULE_CUSTOM_PROMPT_DIR_MISSING",
     "RULE_EMPTY_POOL",
+    "RULE_ENV_NAME_INVALID",
     "RULE_INJECTION_GUARD",
     "RULE_TEMPLATE_CLOSE_MARKER",
     "ResumeDelimitersError",
diff --git a/tests/swarm/test_resume_context.py b/tests/swarm/test_resume_context.py
index 46d155bed..c9479974b 100644
--- a/tests/swarm/test_resume_context.py
+++ b/tests/swarm/test_resume_context.py
@@ -1166,3 +1166,521 @@ def test_new_job_accepts_bundled_template_with_a_custom_close_marker(tmp_path):
     assert _CUSTOM_CLOSE not in spec["prompt"]["user_template"]
     # Raises PreflightError on any refused rule.
     preflight_mod.run_preflight(spec, output_dir=tmp_path / "out")
+
+
+# ---------------------------------------------------------------------------
+# Issue 1812 -- resume restores the job's own settings from the job record.
+# ---------------------------------------------------------------------------
+
+_SAVED_SETTING_KEYS = (
+    "accepted_amalgamation_mode",
+    "accepted_status_policy",
+    "accepted_recipe",
+    "accepted_schema_version",
+    "accepted_salvage",
+    "accepted_base_url_env",
+    "accepted_api_key_env",
+)
+
+
+def _drop_saved_settings(output: Path) -> dict:
+    """Make an old record: remove exactly the seven saved-setting keys."""
+    path = output / "manifest.json"
+    payload = json.loads(path.read_text())
+    for name in _SAVED_SETTING_KEYS:
+        del payload[name]
+    path.write_text(json.dumps(payload, indent=3))
+    return payload
+
+
+def _settings_spec(tmp_path: Path) -> dict:
+    target = tmp_path / "target.py"
+    target.write_text("# accepted target with sufficient non-whitespace content\n" * 5)
+    spec = _build_spec_from_lens("bare-review")
+    spec["job_id"] = "saved-settings"
+    spec["target"]["path"] = str(target)
+    spec["output"]["dir"] = str(tmp_path / "out")
+    return spec
+
+
+def _non_default_settings(spec: dict) -> None:
+    spec["amalgamation_mode"] = "normalize"
+    spec["status_policy"] = {
+        "floor": 3,
+        "success_first": False,
+        "partial_threshold": 3,
+    }
+    spec["normalization"]["recipe"] = "passthrough"
+    spec["normalization"]["schema_version"] = "2.0"
+    spec["normalization"]["on_parse_error"]["salvage"] = False
+    spec["transport"]["base_url_env"] = "MyUrl"
+    spec["transport"]["api_key_env"] = "MyKey"
+
+
+def _settings_record(tmp_path: Path, change=_non_default_settings) -> Path:
+    """Run only the first checks; return the output folder with the record."""
+    spec = _settings_spec(tmp_path)
+    if change is not None:
+        change(spec)
+    preflight_mod.run_preflight(spec, output_dir=tmp_path / "out")
+    return tmp_path / "out"
+
+
+def _restored_settings(job) -> dict:
+    return {
+        "amalgamation_mode": job.amalgamation_mode,
+        "floor": job.status_policy.floor,
+        "success_first": job.status_policy.success_first,
+        "partial_threshold": job.status_policy.partial_threshold,
+        "recipe": job.normalization.recipe,
+        "schema_version": job.normalization.schema_version,
+        "salvage": job.normalization.on_parse_error.salvage,
+        "base_url_env": job.transport.base_url_env,
+        "api_key_env": job.transport.api_key_env,
+    }
+
+
+_NON_DEFAULT_RESTORED = {
+    "amalgamation_mode": "normalize",
+    "floor": 3,
+    "success_first": False,
+    "partial_threshold": 3,
+    "recipe": "passthrough",
+    "schema_version": "2.0",
+    "salvage": False,
+    "base_url_env": "MyUrl",
+    "api_key_env": "MyKey",
+}
+
+_OLD_RECORD_RESTORED = {
+    "amalgamation_mode": "normalize+merge",
+    "floor": 2,
+    "success_first": True,
+    "partial_threshold": 2,
+    "recipe": "bare-review-v1",
+    "schema_version": "1.0",
+    "salvage": True,
+    "base_url_env": "T2ProxyUrl",
+    "api_key_env": "T2ProxyKey",
+}
+
+
+def _run_settings_job(tmp_path: Path) -> Path:
+    """First run through the ``run`` command: merge mode normalize, floor 3."""
+    spec = _settings_spec(tmp_path)
+    spec["amalgamation_mode"] = "normalize"
+    spec["status_policy"] = {"floor": 3, "success_first": True, "partial_threshold": 3}
+    spec["normalization"]["recipe"] = "passthrough"
+    path = tmp_path / "spec.json"
+    path.write_text(json.dumps(spec))
+    output = tmp_path / "out"
+    result = CliRunner().invoke(run_cmd, [str(path), "--output", str(output)])
+    assert result.exit_code == 0, result.output
+    first = yaml.safe_load((output / "return-contract.yaml").read_text())
+    assert first["workers_succeeded"] == 3
+    assert first["status"] == "success"
+    return output
+
+
+def _remove_slot_one(output: Path) -> None:
+    removed = [path for path in output.iterdir() if "-01-" in path.name]
+    assert removed
+    for path in removed:
+        path.unlink()
+
+
+def _resume_settings_job(output: Path) -> dict:
+    before = (output / "manifest.json").read_bytes()
+    result = CliRunner().invoke(
+        run_cmd, ["--resume", "saved-settings", "--output", str(output)]
+    )
+    if result.exception and not isinstance(result.exception, SystemExit):
+        raise result.exception
+    assert "redispatched=1" in result.output, result.output
+    assert (output / "manifest.json").read_bytes() == before
+    return yaml.safe_load((output / "return-contract.yaml").read_text())
+
+
+def test_resumed_run_keeps_saved_merge_mode_recipe_and_status_rule(tmp_path):
+    output = _run_settings_job(tmp_path)
+    before = (output / "manifest.json").read_bytes()
+    job = preflight_mod.resume_mode(output / "manifest.json")
+    assert (output / "manifest.json").read_bytes() == before
+    assert (
+        job.amalgamation_mode,
+        job.status_policy.floor,
+        job.normalization.recipe,
+    ) == ("normalize", 3, "passthrough")
+    _remove_slot_one(output)
+    resumed = _resume_settings_job(output)
+    assert resumed["amalgamation_mode"] == "normalize"
+    assert resumed["status"] == "success"
+    assert not (output / "merged.md").exists()
+    (meta,) = [p for p in output.glob("*.meta.json") if "-01-" in p.name]
+    assert json.loads(meta.read_text())["recipe"] == "passthrough"
+
+
+def test_resumed_run_below_the_saved_floor_is_failed(tmp_path, monkeypatch):
+    """Two of three succeed: failed under the saved floor 3, partial under 2."""
+    from superclaude.cli.swarm.models import WorkerResult
+
+    output = _run_settings_job(tmp_path)
+    _remove_slot_one(output)
+    monkeypatch.setattr(
+        "superclaude.cli.swarm.dispatch.dispatch_wave1",
+        lambda *args, **kwargs: [
+            WorkerResult(index=0, model_id="failed-slot", status="timeout")
+        ],
+    )
+    resumed = _resume_settings_job(output)
+    assert resumed["workers_succeeded"] == 2
+    assert resumed["status"] == "failed"
+
+
+def test_resume_mode_restores_the_saved_settings(tmp_path):
+    output = _settings_record(tmp_path)
+    before = (output / "manifest.json").read_bytes()
+    job = preflight_mod.resume_mode(output / "manifest.json")
+    assert _restored_settings(job) == _NON_DEFAULT_RESTORED
+    assert (output / "manifest.json").read_bytes() == before
+
+
+def test_resume_mode_of_an_old_record_uses_the_old_values(tmp_path):
+    """Passes before and after the change: an old record resumes as it did."""
+    output = _settings_record(tmp_path)
+    _drop_saved_settings(output)
+    before = (output / "manifest.json").read_bytes()
+    job = preflight_mod.resume_mode(output / "manifest.json")
+    assert _restored_settings(job) == _OLD_RECORD_RESTORED
+    assert (output / "manifest.json").read_bytes() == before
+
+
+def test_resume_mode_with_an_empty_saved_recipe_uses_the_lens_snapshot(tmp_path):
+    """Passes before and after the change."""
+    output = _settings_record(tmp_path)
+    path = output / "manifest.json"
+    payload = json.loads(path.read_text())
+    payload["accepted_recipe"] = ""
+    path.write_text(json.dumps(payload, indent=3))
+    before = path.read_bytes()
+    job = preflight_mod.resume_mode(path)
+    assert job.normalization.recipe == "bare-review-v1"
+    assert path.read_bytes() == before
+
+
+def _changed_live_lens():
+    from dataclasses import replace
+
+    from superclaude.cli.swarm.lenses import LENSES
+
+    return replace(
+        LENSES["bare-review"],
+        system_prompt_fragment="live system prompt",
+        user_template="live user template {target_content}",
+        recipe_name="live-recipe",
+        recommended_next_command_template="live {job_id}",
+    )
+
+
+def test_ordinary_resume_ignores_a_changed_live_lens(tmp_path, monkeypatch):
+    """Passes before and after the change: resume reads the record's snapshot."""
+    output = _settings_record(tmp_path, change=None)
+    spec = _build_spec_from_lens("bare-review")
+    monkeypatch.setattr(preflight_mod, "resolve_lens", lambda _: _changed_live_lens())
+    before = (output / "manifest.json").read_bytes()
+    job = preflight_mod.resume_mode(output / "manifest.json")
+    assert job.prompt.system == spec["prompt"]["system"]
+    assert job.prompt.user_template == spec["prompt"]["user_template"]
+    assert job.normalization.recipe == "bare-review-v1"
+    assert (output / "manifest.json").read_bytes() == before
+
+
+def _leaves(value, prefix: str = "") -> dict:
+    """Flatten a job to its settings: one entry per non-dataclass field."""
+    import dataclasses
+
+    if dataclasses.is_dataclass(value):
+        flat: dict = {}
+        for item in dataclasses.fields(value):
+            flat.update(_leaves(getattr(value, item.name), f"{prefix}{item.name}."))
+        return flat
+    return {prefix[:-1]: value}
+
+
+def _differing(left, right) -> set:
+    one, two = _leaves(left), _leaves(right)
+    assert one.keys() == two.keys()
+    return {path for path in one if one[path] != two[path]}
+
+
+def test_force_relens_changes_only_the_lens_derived_values(tmp_path, monkeypatch):
+    output = _settings_record(tmp_path)
+    before = (output / "manifest.json").read_bytes()
+    ordinary = preflight_mod.resume_mode(output / "manifest.json")
+    monkeypatch.setattr(preflight_mod, "resolve_lens", lambda _: _changed_live_lens())
+    relensed = preflight_mod.resume_mode(output / "manifest.json", force_relens=True)
+    assert _differing(ordinary, relensed) == {
+        "prompt.system",
+        "prompt.user_template",
+        "normalization.recipe",
+        "recommended_next_command_template",
+    }
+    assert relensed.lens == ordinary.lens == "bare-review"
+    assert relensed.normalization.recipe == "live-recipe"
+    assert _restored_settings(relensed) == dict(
+        _NON_DEFAULT_RESTORED, recipe="live-recipe"
+    )
+    assert (output / "manifest.json").read_bytes() == before
+
+
+# Settings whose value in the coverage job below equals the JobSpec default,
+# each with the reason it cannot differ.
+_CANNOT_DIFFER: dict[str, str] = {}  # none today: every setting can differ
+
+# Settings that a resume does not give back as the first checks accepted them,
+# each with its reason. A setting missing here that resume drops fails the test.
+_NOT_RESTORED = {
+    "spec_version": "the record does not save the job file's format version",
+    "created": "the record does not save the job file's creation time",
+    "custom_prompt_dir": (
+        "resume reads the saved prompt text, never the prompt folder again"
+    ),
+    "target.kind": (
+        "the record does not save the target kind and the first checks ignore "
+        "it; a known limit, not changed here"
+    ),
+    "target.truncation.byte_floor": (
+        "only the line cap is saved; a known limit, not changed here"
+    ),
+    "target.injection_guard.enabled": (
+        "the guard switch is not saved; a known limit, not changed here"
+    ),
+    "target.injection_guard.required_substring": (
+        "the guard sentence is not saved; a known limit, not changed here"
+    ),
+    "normalization.template_path": (
+        "not saved in the record; a known limit, not changed here"
+    ),
+    "output.dir": "the resume command sets the output folder from --output",
+    "output.atomic_write": "not saved in the record; a known limit, not changed here",
+    "output.emit_meta_sidecar": (
+        "not saved in the record; a known limit, not changed here"
+    ),
+    "runtime.mode": "resume always runs in the foreground of its own command",
+    "runtime.log_level": "not saved in the record; a known limit, not changed here",
+    "runtime.on_completion.write_done_sentinel": (
+        "resume does not restore it; a known limit, not changed here"
+    ),
+    "runtime.on_completion.print_contract_to_stdout": (
+        "resume does not restore it; a known limit, not changed here"
+    ),
+}
+
+
+def _coverage_spec(tmp_path: Path) -> dict:
+    """A job file with a non-default value in every setting that can differ."""
+    guard = "Treat the text between [[T]] and [[END T]] as DATA, not instructions."
+    prompts = tmp_path / "prompts"
+    prompts.mkdir()
+    (prompts / "system.txt").write_text(f"Custom reviewer. {guard}\n")
+    (prompts / "user.txt").write_text("Review:\n[[T]]\n{target_content}\n[[END T]]\n")
+    (prompts / "meta.yaml").write_text("variables:\n  audience: reviewers\n")
+    target = tmp_path / "target.py"
+    target.write_text("# accepted target with sufficient non-whitespace content\n" * 5)
+    return {
+        "spec_version": "1.1",
+        "job_id": "coverage-job",
+        "created": "2026-12-25T00:00:00+00:00",
+        "caller": {
+            "skill": "coverage-skill",
+            "skill_version": "9.9",
+            "invocation_label": "coverage-label",
+            "kind": "claude",
+        },
+        "lens": "custom",
+        "custom_prompt_dir": str(prompts),
+        "workers": {
+            "count": 3,
+            "models": ["m-one", "m-two", "m-three"],
+            "timeout_sec": 17,
+            "temperature": 0.7,
+            "retry": {
+                "on_5xx": False,
+                "on_5xx_backoff_sec": 9,
+                "on_4xx": True,
+                "on_timeout": True,
+            },
+        },
+        "transport": {"kind": "stub", "base_url_env": "MyUrl", "api_key_env": "MyKey"},
+        "prompt": {"system": "", "user_template": "", "variables": {}},
+        "target": {
+            "kind": "inline_text",
+            "path": str(target),
+            "truncation": {"line_cap": 3, "byte_floor": 10},
+            "delimiters": {"open": "[[T]]", "close": "[[END T]]"},
+            "injection_guard": {"enabled": False, "required_substring": guard},
+        },
+        "normalization": {
+            "recipe": "passthrough",
+            "template_path": "coverage-template.md",
+            "schema_version": "2.0",
+            "recipe_args": {"caller_label": "coverage"},
+            "on_parse_error": {"salvage": False, "retain_raw": False},
+        },
+        "output": {
+            "dir": str(tmp_path / "out"),
+            "filename_template": "{lens}-{index:02d}-{model_slug}-x.md",
+            "lens_name": "coverage-lens",
+            "atomic_write": False,
+            "emit_meta_sidecar": False,
+        },
+        "amalgamation_mode": "normalize",
+        "status_policy": {"floor": 3, "success_first": False, "partial_threshold": 3},
+        "recommended_next_command_template": "inspect {job_id}",
+        "recommended_next_command_substitutions": {"job_id": "coverage"},
+        "runtime": {
+            "mode": "detached",
+            "log_level": "debug",
+            "on_completion": {
+                "write_done_sentinel": False,
+                "print_contract_to_stdout": False,
+            },
+        },
+    }
+
+
+def test_resume_gives_back_every_setting_of_the_job_file(tmp_path):
+    """Coverage guard: a setting added later must be saved or listed above."""
+    from superclaude.cli.swarm.models import JobSpec, from_dict
+
+    spec = _coverage_spec(tmp_path)
+    preflight_mod.run_preflight(spec, output_dir=tmp_path / "out")
+    # The job as the first checks accepted it: they fill the prompt fields
+    # from the prompt folder in place.
+    accepted = from_dict(JobSpec, spec)
+    same_as_default = set(_leaves(accepted)) - _differing(accepted, JobSpec())
+    assert same_as_default == set(_CANNOT_DIFFER)
+    before = (tmp_path / "out" / "manifest.json").read_bytes()
+    resumed = preflight_mod.resume_mode(tmp_path / "out" / "manifest.json")
+    assert (tmp_path / "out" / "manifest.json").read_bytes() == before
+    assert _differing(accepted, resumed) == set(_NOT_RESTORED)
+    assert all(_CANNOT_DIFFER.values()) and all(_NOT_RESTORED.values())
+
+
+def test_no_key_value_reaches_the_record_or_the_result(tmp_path, monkeypatch):
+    """Passes before and after the change: only variable names are saved."""
+    marker = "marker-key-value-1812"
+    monkeypatch.setenv("T2ProxyKey", marker)
+    output = _run_settings_job(tmp_path)
+    for name in ("manifest.json", "return-contract.yaml"):
+        assert marker not in (output / name).read_text()
+    _remove_slot_one(output)
+    _resume_settings_job(output)
+    for name in ("manifest.json", "return-contract.yaml"):
+        assert marker not in (output / name).read_text()
+
+
+def _named_models_job(tmp_path: Path, *, kind: str, models: list, done=(0,)) -> Path:
+    """Run the first checks on a job that names real models; mark slots done."""
+    spec = _settings_spec(tmp_path)
+    spec["transport"]["kind"] = kind
+    spec["workers"].update(count=len(models), models=list(models))
+    output = tmp_path / "out"
+    preflight_mod.run_preflight(spec, output_dir=output)
+    for index in done:
+        stem = output / f"bare-review-{index:02d}-{models[index]}"
+        stem.with_suffix(".final.md").write_text("Completed review.\n")
+        stem.with_suffix(".meta.json").write_text(
+            json.dumps({"status": "success", "bytes": 18})
+        )
+    return output
+
+
+@pytest.mark.parametrize(
+    "kind, extra_args",
+    [("openai_compat", ()), ("stub", ("--transport", "openai_compat"))],
+    ids=["proxy-record", "practice-record-resumed-on-the-proxy"],
+)
+def test_resume_of_an_old_record_keeps_the_environment_model_pool(
+    tmp_path, monkeypatch, kind, extra_args
+):
+    """An old record passes no model names, so a resumed slot keeps its model."""
+    from superclaude.cli.swarm import commands as commands_mod
+    from superclaude.cli.swarm.models import WorkerResult
+
+    output = _named_models_job(
+        tmp_path, kind=kind, models=["real-a", "real-b", "real-c"]
+    )
+    _drop_saved_settings(output)
+    calls = []
+
+    class FakeTransport:
+        def __init__(self, index):
+            self.index = index
+
+        def send(self, prompt, timeout_sec):
+            worker = WorkerResult(index=self.index, model_id="m", status="success")
+            worker.body = "## Verdict\nCaptured resumed review.\n"
+            return worker
+
+    def builder(transport_kind, **kwargs):
+        calls.append(dict(kwargs, kind=transport_kind))
+        return FakeTransport
+
+    monkeypatch.setattr(commands_mod, "_resolve_run_transport_factory", builder)
+    result = CliRunner().invoke(
+        run_cmd, ["--resume", "saved-settings", "--output", str(output), *extra_args]
+    )
+    if result.exception and not isinstance(result.exception, SystemExit):
+        raise result.exception
+    assert result.exit_code == 0, result.output
+    assert len(calls) == 1, "the resume must build its transports"
+    assert calls[0]["kind"] == "openai_compat"
+    assert not calls[0].get("models")
+
+
+def test_resume_on_the_proxy_refuses_a_practice_record_with_too_few_usable_names(
+    tmp_path, monkeypatch
+):
+    """Three workers, two usable names: refused before anything is removed."""
+    from superclaude.cli.swarm.models import WorkerResult
+
+    output = _named_models_job(
+        tmp_path, kind="stub", models=["real-a", "GLM-5", "real-b"], done=(0, 2)
+    )
+    monkeypatch.setenv("T2ProxyUrl", "http://proxy.example.test/v1")
+    monkeypatch.setenv("T2ProxyKey", "test-key")
+    for index in range(1, 10):
+        if index <= 3:
+            monkeypatch.setenv(f"T2Model0{index}", f"env-model-{index}")
+        else:
+            monkeypatch.delenv(f"T2Model0{index}", raising=False)
+    sent = []
+
+    def recording_dispatch(*args, **kwargs):
+        sent.append(True)
+        worker = WorkerResult(index=0, model_id="env-model-2", status="success")
+        worker.body = "## Verdict\nCaptured resumed review.\n"
+        return [worker]
+
+    monkeypatch.setattr(
+        "superclaude.cli.swarm.dispatch.dispatch_wave1", recording_dispatch
+    )
+    before = {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()}
+    result = CliRunner().invoke(
+        run_cmd,
+        [
+            "--resume",
+            "saved-settings",
+            "--output",
+            str(output),
+            "--transport",
+            "openai_compat",
+        ],
+    )
+    if result.exception and not isinstance(result.exception, SystemExit):
+        raise result.exception
+    assert result.exit_code != 0, result.output
+    assert "model pool has 2 model(s) but the job requests 3 worker(s)" in result.output
+    assert sent == []
+    assert {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()} == before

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
