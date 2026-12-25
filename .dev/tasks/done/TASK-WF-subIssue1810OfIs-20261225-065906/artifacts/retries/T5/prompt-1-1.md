6fc38072a55eab9b0bac2889fcec05ef13f9b868
Review one task for spec compliance.

Task brief: 
## Task 5: Save the job's markers in the job record as `accepted_delimiters`

In `src/superclaude/cli/swarm/models.py`, add `accepted_delimiters: Optional["Delimiters"] = None` to `Manifest`, after `accepted_recipe_args` (line 1458). `None` means an old record. In `src/superclaude/cli/swarm/preflight.py`, `run_preflight` fills it where it fills the other accepted fields (lines 1884 to 1886), with a copy of `job.target.delimiters`. `contract_version` stays `"1.0"`. Source: part B section D1, design decision item 4, and the A.2 row for `Manifest.accepted_delimiters`.

Write the tests first, in `tests/swarm/test_manifest.py`: add `"accepted_delimiters"` at the end of the pinned list `EXPECTED_TOP_LEVEL_FIELDS` (line 66; this is the one test that pins the old behaviour); a manifest with a custom pair survives saving and loading as a `Delimiters` object; a manifest JSON without the key loads with `None`. Add one test in `tests/swarm/test_resume_context.py` (F3) that the `manifest.json` written by `run_preflight` holds the job's pair.

Acceptance criteria:
- `./artifacts/t5-fail.log` holds the run of the new tests before the change: they fail because `Manifest` has no such field.
- `./artifacts/t5-pass.log` holds the run of `uv run pytest tests/swarm/test_manifest.py tests/swarm/test_manifest_durable.py tests/swarm/test_resume_context.py` after the change, with every test passing.
- The new field survives a round trip, and an old record without it loads with `None`.
- The synthetic manifests built in `src/superclaude/cli/swarm/commands.py` (for example at lines 2787 to 2796) need no edit, because the field is optional.

AC ids (in source order):
T5.AC1: `./artifacts/t5-fail.log` holds the run of the new tests before the change: they fail because `Manifest` has no such field.
T5.AC2: `./artifacts/t5-pass.log` holds the run of `uv run pytest tests/swarm/test_manifest.py tests/swarm/test_manifest_durable.py tests/swarm/test_resume_context.py` after the change, with every test passing.
T5.AC3: The new field survives a round trip, and an old record without it loads with `None`.
T5.AC4: The synthetic manifests built in `src/superclaude/cli/swarm/commands.py` (for example at lines 2787 to 2796) need no edit, because the field is optional.

Global constraints: 
## Constraints

- Scope is deliverable D1 of the source only. No change for any other deliverable, no new command option, no change under `docs/` (the source lists no document line).
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it already passes. The failing output and the passing output are saved under `./artifacts/`.
- While building, run only the test files a task names. The full `uv run pytest tests/swarm` and `make lint` are the executor's gate before the single commit (rule R3 of the source).
- `_neutralize_bypass` keeps its name and its two arguments, because `tests/swarm/test_prompt_injection_neutralization.py` line 494 replaces it by name.
- `wrap_target_with_delimiters` is not called from the run path: every lens template already holds the marker pair.
- Old job records (rule R5 of the source): a `manifest.json` without the new field still resumes, `contract_version` stays `"1.0"`, and resume never rewrites the manifest.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source). No existing test is loosened except the pinned field list named in Task 5.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.


Start sha: 6fc38072a55eab9b0bac2889fcec05ef13f9b868
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/models.py b/src/superclaude/cli/swarm/models.py
index 324363da3..e85cf2353 100644
--- a/src/superclaude/cli/swarm/models.py
+++ b/src/superclaude/cli/swarm/models.py
@@ -1456,6 +1456,8 @@ class Manifest:
     accepted_workers: Optional["WorkerSpec"] = None
     accepted_prompt: Optional["PromptSpec"] = None
     accepted_recipe_args: Optional[dict[str, Any]] = None
+    # The job's target marker pair, so resume guards the same close marker.
+    accepted_delimiters: Optional["Delimiters"] = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index c29e3b42c..f1d535444 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -1919,6 +1919,7 @@ def run_preflight(
         accepted_workers=from_dict(WorkerSpec, dataclasses.asdict(job.workers)),
         accepted_prompt=dataclasses.replace(job.prompt),
         accepted_recipe_args=dataclasses.asdict(job.normalization)["recipe_args"],
+        accepted_delimiters=dataclasses.replace(job.target.delimiters),
     )
     state = SwarmState(
         state="preflight_ok",
diff --git a/tests/swarm/test_manifest.py b/tests/swarm/test_manifest.py
index 87b6498f1..bd65d2148 100644
--- a/tests/swarm/test_manifest.py
+++ b/tests/swarm/test_manifest.py
@@ -80,6 +80,7 @@ EXPECTED_TOP_LEVEL_FIELDS: tuple[str, ...] = (
     "accepted_workers",
     "accepted_prompt",
     "accepted_recipe_args",
+    "accepted_delimiters",
 )
 
 
@@ -426,3 +427,22 @@ def test_manifest_round_trips_accepted_nonsecret_request_settings() -> None:
     # No transport/environment credentials or raw target body are added.
     assert set(to_dict(manifest)) - set(to_dict(historical)) == set()
     assert to_json(restored) == to_json(manifest)
+
+
+def test_manifest_round_trips_accepted_delimiters() -> None:
+    from superclaude.cli.swarm.models import Delimiters
+
+    manifest = Manifest(accepted_delimiters=Delimiters(open="[[T]]", close="[[END T]]"))
+    restored = from_json(Manifest, to_json(manifest))
+    assert restored == manifest
+    assert isinstance(restored.accepted_delimiters, Delimiters)
+    assert restored.accepted_delimiters.close == "[[END T]]"
+
+
+def test_manifest_without_accepted_delimiters_key_loads_none() -> None:
+    import json
+
+    payload = json.loads(to_json(Manifest()))
+    payload.pop("accepted_delimiters", None)
+    assert "accepted_recipe_args" in payload
+    assert from_json(Manifest, json.dumps(payload)).accepted_delimiters is None
diff --git a/tests/swarm/test_resume_context.py b/tests/swarm/test_resume_context.py
index 3353aa2df..bb0c51456 100644
--- a/tests/swarm/test_resume_context.py
+++ b/tests/swarm/test_resume_context.py
@@ -194,6 +194,19 @@ def test_preflight_persists_context_before_any_dispatch(tmp_path, monkeypatch):
     assert (tmp_path / "manifest.json").read_bytes() == before
 
 
+def test_preflight_writes_the_job_delimiters_to_the_manifest(tmp_path):
+    spec = _build_spec_from_lens("bare-review")
+    spec["target"]["path"] = str(tmp_path / "never-read.py")
+    spec["output"]["dir"] = str(tmp_path)
+    spec["target"]["delimiters"] = {"open": "[[T]]", "close": "[[END T]]"}
+    spec["prompt"]["user_template"] += "\n[[END T]]\n"
+    body = b"# sufficient non-whitespace content for the target boundary\n" * 5
+    preflight_mod.run_preflight(spec, target_loader=lambda _: body, output_dir=tmp_path)
+    saved = json.loads((tmp_path / "manifest.json").read_text())
+    assert saved["accepted_delimiters"] == {"open": "[[T]]", "close": "[[END T]]"}
+    assert saved["contract_version"] == "1.0"
+
+
 @pytest.mark.parametrize("empty", [False, True])
 def test_resume_mode_distinguishes_absent_and_empty_template(
     tmp_path, monkeypatch, empty

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t5-fail.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1765/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 121 items / 117 deselected / 4 selected

tests/swarm/test_manifest.py::test_manifest_declares_every_dm016_field FAILED [ 25%]
tests/swarm/test_manifest.py::test_manifest_round_trips_accepted_delimiters FAILED [ 50%]
tests/swarm/test_manifest.py::test_manifest_without_accepted_delimiters_key_loads_none FAILED [ 75%]
tests/swarm/test_resume_context.py::test_preflight_writes_the_job_delimiters_to_the_manifest FAILED [100%]

=================================== FAILURES ===================================
___________________ test_manifest_declares_every_dm016_field ___________________
tests/swarm/test_manifest.py:125: in test_manifest_declares_every_dm016_field
    assert declared == EXPECTED_TOP_LEVEL_FIELDS, (
E   AssertionError: Manifest field set diverged from DM-016 row.
E       declared: ('contract_version', 'job_id', 'resolved_lens_entry', 'preflight', 'caller_metadata', 'caller', 'target', 'lens_source', 'recommended_next_command_template', 'recommended_next_command_substitutions', 'retain_raw', 'output_filename_template', 'output_lens_name', 'accepted_workers', 'accepted_prompt', 'accepted_recipe_args')
E       expected: ('contract_version', 'job_id', 'resolved_lens_entry', 'preflight', 'caller_metadata', 'caller', 'target', 'lens_source', 'recommended_next_command_template', 'recommended_next_command_substitutions', 'retain_raw', 'output_filename_template', 'output_lens_name', 'accepted_workers', 'accepted_prompt', 'accepted_recipe_args', 'accepted_delimiters')
E   assert ('contract_ve...'caller', ...) == ('contract_ve...'caller', ...)
E     
E     Right contains one more item: 'accepted_delimiters'
E     
E     Full diff: (-: missing in left side, +: extra in left side)
E       (
E           'contract_version',
E           'job_id',...
E     
E     ...Full output truncated, use '-vv' to show
________________ test_manifest_round_trips_accepted_delimiters _________________
tests/swarm/test_manifest.py:435: in test_manifest_round_trips_accepted_delimiters
    manifest = Manifest(accepted_delimiters=Delimiters(open="[[T]]", close="[[END T]]"))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: Manifest.__init__() got an unexpected keyword argument 'accepted_delimiters'
___________ test_manifest_without_accepted_delimiters_key_loads_none ___________
tests/swarm/test_manifest.py:448: in test_manifest_without_accepted_delimiters_key_loads_none
    assert from_json(Manifest, json.dumps(payload)).accepted_delimiters is None
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: 'Manifest' object has no attribute 'accepted_delimiters'
___________ test_preflight_writes_the_job_delimiters_to_the_manifest ___________
tests/swarm/test_resume_context.py:206: in test_preflight_writes_the_job_delimiters_to_the_manifest
    assert saved["accepted_delimiters"] == {"open": "[[T]]", "close": "[[END T]]"}
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'accepted_delimiters'
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_manifest.py::test_manifest_declares_every_dm016_field
FAILED tests/swarm/test_manifest.py::test_manifest_round_trips_accepted_delimiters
FAILED tests/swarm/test_manifest.py::test_manifest_without_accepted_delimiters_key_loads_none
FAILED tests/swarm/test_resume_context.py::test_preflight_writes_the_job_delimiters_to_the_manifest
================= 4 failed, 117 deselected, 1 warning in 0.80s =================

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t5-pass.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 134 items

tests/swarm/test_manifest.py ...................................         [ 26%]
tests/swarm/test_manifest_durable.py .............                       [ 35%]
tests/swarm/test_resume_context.py ..................................... [ 63%]
.................................................                        [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 134 passed, 1 warning in 7.56s ========================

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:05:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor for files this run changed. Manifest gained one optional field with default None, so every existing Manifest(...) construction keeps working (the synthetic manifests in src/superclaude/cli/swarm/commands.py are not edited). A search of src, tests and docs for the neighbouring field name accepted_recipe_args finds it only in src/superclaude/cli/swarm/models.py, src/superclaude/cli/swarm/preflight.py and tests/swarm/test_manifest.py; no other pinned field list exists.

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
