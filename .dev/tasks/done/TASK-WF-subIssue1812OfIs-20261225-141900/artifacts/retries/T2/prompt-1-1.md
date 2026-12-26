04901de1e46f99d6364229f4b3ad8b3b43d8f23a
Review one task for spec compliance.

Task brief: 
## Task 2: Add seven optional fields to the job record and fill them in the first checks

Depends on: Task 1

In `src/superclaude/cli/swarm/models.py`, class `Manifest` (line 1335), after `accepted_delimiters` (line 1460), add seven fields, each with default `None`. Source: section D3, design decision items 2 and 3; part A.2 first D3 row; sub-issue item 2.

- `accepted_amalgamation_mode` (the merge mode, a string)
- `accepted_status_policy` (a `StatusPolicy`, class at line 515)
- `accepted_recipe` (a string)
- `accepted_schema_version` (a string)
- `accepted_salvage` (a boolean)
- `accepted_base_url_env` and `accepted_api_key_env` (names of environment variables, never their values)

In `src/superclaude/cli/swarm/preflight.py`, function `run_preflight`, the `Manifest(` build (lines 1891 to 1925): fill the seven fields from the accepted job, next to the existing `accepted_*` values (lines 1921 to 1924): `job.amalgamation_mode`, a copy of `job.status_policy`, `job.normalization.recipe`, `job.normalization.schema_version`, `job.normalization.on_parse_error.salvage`, `job.transport.base_url_env`, `job.transport.api_key_env`. `contract_version` stays `"1.0"`.

Write the tests first, in `tests/swarm/test_manifest.py`, beside the accepted-settings tests (lines 399 to 442).

- A `Manifest` with a non-default value in each of the seven fields (merge mode `normalize`, status floor 3 with `success_first` false, a recipe name, schema version `2.0`, salvage false, two custom variable names) is saved to JSON and loaded again, and the seven values are equal, with `accepted_status_policy` loaded as a `StatusPolicy`.
- A record's JSON without the seven keys loads with all seven equal to `None`.
- `EXPECTED_TOP_LEVEL_FIELDS` (line 66) gains the seven names after `accepted_delimiters`, in the order of the list above. This is the one existing pin that changes (rule R4); `test_manifest_declares_every_dm016_field` (line 122) uses it.
- `run_preflight` on a job with those non-default values and an `output_dir` writes a `manifest.json` that holds the seven values, and its `contract_version` is `"1.0"`.

Acceptance criteria:
- [T2.AC1] `./artifacts/t2-fail.log` holds the run of the new and changed tests before the code change: they fail because `Manifest` has no such fields.
- [T2.AC2] `./artifacts/t2-pass.log` holds the run of `uv run pytest tests/swarm/test_manifest.py tests/swarm/test_manifest_durable.py tests/swarm/test_preflight.py` after the change, with every test passing.
- [T2.AC3] A record written by `run_preflight` for a job with default settings holds merge mode `normalize+merge`, the default status rule (floor 2, success first, partial threshold 2), schema version `1.0`, salvage true, `T2ProxyUrl` and `T2ProxyKey`.
- [T2.AC4] The two callers of `run_preflight` (`src/superclaude/cli/swarm/commands.py` lines 1341 and 1915) are not edited in this task.
- [T2.AC5] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1656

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

Start sha: 04901de1e46f99d6364229f4b3ad8b3b43d8f23a
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/models.py b/src/superclaude/cli/swarm/models.py
index e85cf2353..644b807b9 100644
--- a/src/superclaude/cli/swarm/models.py
+++ b/src/superclaude/cli/swarm/models.py
@@ -1458,6 +1458,16 @@ class Manifest:
     accepted_recipe_args: Optional[dict[str, Any]] = None
     # The job's target marker pair, so resume guards the same close marker.
     accepted_delimiters: Optional["Delimiters"] = None
+    # The job's own settings, restored on resume. None means "not recorded"
+    # (a record written before these fields existed). The last two hold the
+    # names of environment variables, never their values.
+    accepted_amalgamation_mode: Optional[str] = None
+    accepted_status_policy: Optional["StatusPolicy"] = None
+    accepted_recipe: Optional[str] = None
+    accepted_schema_version: Optional[str] = None
+    accepted_salvage: Optional[bool] = None
+    accepted_base_url_env: Optional[str] = None
+    accepted_api_key_env: Optional[str] = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 53a3e3515..bcecac628 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -1922,6 +1922,13 @@ def run_preflight(
         accepted_prompt=dataclasses.replace(job.prompt),
         accepted_recipe_args=dataclasses.asdict(job.normalization)["recipe_args"],
         accepted_delimiters=dataclasses.replace(job.target.delimiters),
+        accepted_amalgamation_mode=job.amalgamation_mode,
+        accepted_status_policy=dataclasses.replace(job.status_policy),
+        accepted_recipe=job.normalization.recipe,
+        accepted_schema_version=job.normalization.schema_version,
+        accepted_salvage=job.normalization.on_parse_error.salvage,
+        accepted_base_url_env=job.transport.base_url_env,
+        accepted_api_key_env=job.transport.api_key_env,
     )
     state = SwarmState(
         state="preflight_ok",
diff --git a/tests/swarm/test_manifest.py b/tests/swarm/test_manifest.py
index bd65d2148..0acd233e7 100644
--- a/tests/swarm/test_manifest.py
+++ b/tests/swarm/test_manifest.py
@@ -81,6 +81,13 @@ EXPECTED_TOP_LEVEL_FIELDS: tuple[str, ...] = (
     "accepted_prompt",
     "accepted_recipe_args",
     "accepted_delimiters",
+    "accepted_amalgamation_mode",
+    "accepted_status_policy",
+    "accepted_recipe",
+    "accepted_schema_version",
+    "accepted_salvage",
+    "accepted_base_url_env",
+    "accepted_api_key_env",
 )
 
 
@@ -446,3 +453,101 @@ def test_manifest_without_accepted_delimiters_key_loads_none() -> None:
     payload.pop("accepted_delimiters", None)
     assert "accepted_recipe_args" in payload
     assert from_json(Manifest, json.dumps(payload)).accepted_delimiters is None
+
+
+# The seven job settings saved for resume (sub-issue 1812).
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
+def test_manifest_round_trips_saved_job_settings() -> None:
+    from superclaude.cli.swarm.models import StatusPolicy
+
+    manifest = Manifest(
+        accepted_amalgamation_mode="normalize",
+        accepted_status_policy=StatusPolicy(
+            floor=3, success_first=False, partial_threshold=3
+        ),
+        accepted_recipe="passthrough",
+        accepted_schema_version="2.0",
+        accepted_salvage=False,
+        accepted_base_url_env="MyUrl",
+        accepted_api_key_env="MyKey",
+    )
+    restored = from_json(Manifest, to_json(manifest))
+    assert restored == manifest
+    assert isinstance(restored.accepted_status_policy, StatusPolicy)
+    assert restored.accepted_salvage is False
+    assert restored.accepted_base_url_env == "MyUrl"
+
+
+def test_manifest_without_saved_job_settings_loads_none() -> None:
+    import json
+
+    payload = json.loads(to_json(Manifest()))
+    for key in _SAVED_SETTING_KEYS:
+        payload.pop(key, None)
+    assert "accepted_delimiters" in payload
+    restored = from_json(Manifest, json.dumps(payload))
+    assert [getattr(restored, key) for key in _SAVED_SETTING_KEYS] == [None] * 7
+
+
+def _preflight_record(tmp_path, change) -> dict:
+    import json
+
+    from superclaude.cli.swarm.commands import _build_spec_from_lens
+    from superclaude.cli.swarm.preflight import run_preflight
+
+    target = tmp_path / "target.py"
+    target.write_text("# target with sufficient non-whitespace content\n" * 5)
+    spec = _build_spec_from_lens("bare-review")
+    spec["target"]["path"] = str(target)
+    change(spec)
+    result = run_preflight(spec, output_dir=tmp_path / "out")
+    assert result.manifest_path is not None
+    return json.loads((tmp_path / "out" / "manifest.json").read_text())
+
+
+def test_preflight_writes_the_job_settings_into_the_record(tmp_path) -> None:
+    def change(spec: dict) -> None:
+        spec["amalgamation_mode"] = "normalize"
+        spec["status_policy"] = dict(floor=3, success_first=False, partial_threshold=3)
+        spec["normalization"]["recipe"] = "passthrough"
+        spec["normalization"]["schema_version"] = "2.0"
+        spec["normalization"]["on_parse_error"]["salvage"] = False
+        spec["transport"]["base_url_env"] = "MyUrl"
+        spec["transport"]["api_key_env"] = "MyKey"
+
+    record = _preflight_record(tmp_path, change)
+    assert record["contract_version"] == "1.0"
+    assert [record[key] for key in _SAVED_SETTING_KEYS] == [
+        "normalize",
+        dict(floor=3, success_first=False, partial_threshold=3),
+        "passthrough",
+        "2.0",
+        False,
+        "MyUrl",
+        "MyKey",
+    ]
+
+
+def test_preflight_record_of_a_default_job_holds_the_default_settings(tmp_path) -> None:
+    from superclaude.cli.swarm.commands import _build_spec_from_lens
+
+    record = _preflight_record(tmp_path, lambda spec: None)
+    assert [record[key] for key in _SAVED_SETTING_KEYS] == [
+        "normalize+merge",
+        dict(floor=2, success_first=True, partial_threshold=2),
+        _build_spec_from_lens("bare-review")["normalization"]["recipe"],
+        "1.0",
+        True,
+        "T2ProxyUrl",
+        "T2ProxyKey",
+    ]

New file .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t2-fail.log (55 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t2-fail.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_manifest.py
........F..........................FFFF                                  [100%]
=================================== FAILURES ===================================
___________________ test_manifest_declares_every_dm016_field ___________________
tests/swarm/test_manifest.py:132: in test_manifest_declares_every_dm016_field
    assert declared == EXPECTED_TOP_LEVEL_FIELDS, (
E   AssertionError: Manifest field set diverged from DM-016 row.
E       declared: ('contract_version', 'job_id', 'resolved_lens_entry', 'preflight', 'caller_metadata', 'caller', 'target', 'lens_source', 'recommended_next_command_template', 'recommended_next_command_substitutions', 'retain_raw', 'output_filename_template', 'output_lens_name', 'accepted_workers', 'accepted_prompt', 'accepted_recipe_args', 'accepted_delimiters')
E       expected: ('contract_version', 'job_id', 'resolved_lens_entry', 'preflight', 'caller_metadata', 'caller', 'target', 'lens_source', 'recommended_next_command_template', 'recommended_next_command_substitutions', 'retain_raw', 'output_filename_template', 'output_lens_name', 'accepted_workers', 'accepted_prompt', 'accepted_recipe_args', 'accepted_delimiters', 'accepted_amalgamation_mode', 'accepted_status_policy', 'accepted_recipe', 'accepted_schema_version', 'accepted_salvage', 'accepted_base_url_env', 'accepted_api_key_env')
E   assert ('contract_ve...'caller', ...) == ('contract_ve...'caller', ...)
E     
E     Right contains 7 more items, first extra item: 'accepted_amalgamation_mode'
E     Use -v to get more diff
_________________ test_manifest_round_trips_saved_job_settings _________________
tests/swarm/test_manifest.py:473: in test_manifest_round_trips_saved_job_settings
    manifest = Manifest(
E   TypeError: Manifest.__init__() got an unexpected keyword argument 'accepted_amalgamation_mode'
_____________ test_manifest_without_saved_job_settings_loads_none ______________
tests/swarm/test_manifest.py:499: in test_manifest_without_saved_job_settings_loads_none
    assert [getattr(restored, key) for key in _SAVED_SETTING_KEYS] == [None] * 7
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_manifest.py:499: in <listcomp>
    assert [getattr(restored, key) for key in _SAVED_SETTING_KEYS] == [None] * 7
            ^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: 'Manifest' object has no attribute 'accepted_amalgamation_mode'
____________ test_preflight_writes_the_job_settings_into_the_record ____________
tests/swarm/test_manifest.py:530: in test_preflight_writes_the_job_settings_into_the_record
    assert [record[key] for key in _SAVED_SETTING_KEYS] == [
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_manifest.py:530: in <listcomp>
    assert [record[key] for key in _SAVED_SETTING_KEYS] == [
            ^^^^^^^^^^^
E   KeyError: 'accepted_amalgamation_mode'
______ test_preflight_record_of_a_default_job_holds_the_default_settings _______
tests/swarm/test_manifest.py:545: in test_preflight_record_of_a_default_job_holds_the_default_settings
    assert [record[key] for key in _SAVED_SETTING_KEYS] == [
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_manifest.py:545: in <listcomp>
    assert [record[key] for key in _SAVED_SETTING_KEYS] == [
            ^^^^^^^^^^^
E   KeyError: 'accepted_amalgamation_mode'
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_manifest.py::test_manifest_declares_every_dm016_field
FAILED tests/swarm/test_manifest.py::test_manifest_round_trips_saved_job_settings
FAILED tests/swarm/test_manifest.py::test_manifest_without_saved_job_settings_loads_none
FAILED tests/swarm/test_manifest.py::test_preflight_writes_the_job_settings_into_the_record
FAILED tests/swarm/test_manifest.py::test_preflight_record_of_a_default_job_holds_the_default_settings
5 failed, 34 passed, 1 warning in 1.42s
rc=1

New file .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t2-pass.log (11 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t2-pass.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_manifest.py tests/swarm/test_manifest_durable.py tests/swarm/test_preflight.py
........................................................................ [ 90%]
........                                                                 [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
80 passed, 1 warning in 1.20s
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
