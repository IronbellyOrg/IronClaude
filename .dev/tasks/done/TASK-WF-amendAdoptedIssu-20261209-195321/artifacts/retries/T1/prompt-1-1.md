ac2f5e01e7945361cd009a310d1b4cee72aa0200
Review one task for spec compliance.

Task brief: ## Task 1: Move ordinary reference capture into reduce_wave3

Read the adopted diff, old completed plan/review, current source.md authority, and real production calls in commands.py::run_cmd, commands.py::_run_resume_branch and reflect/ensemble.py::run_tier2_ensemble. Read tests/cli/reflect/test_ensemble_stub_integration.py and neighboring ensemble tests for default artifact assumptions. Add focused reducer and real inert ensemble regressions before moving the wiring; retain negative output establishing the reflect/shared-reducer omission using the real saved YAML. Move the small existing availability/confinement rule into reduce_wave3 for artifacts=None only, with output_dir and actual emission enabled. Remove _saved_artifacts and both explicit bundle assemblies/import from commands.py, leaving all three callers to use shared behavior. Derive manifest.json, .swarm-state.json, execution-log.jsonl and execution-log.md from the real output root without importing commands.py into the reducer; reuse existing constants where safe from dependency cycles, otherwise local existing filename conventions. Apply capture before resume merge regeneration or merge/contract writes so an escape preserves the earlier failure boundary. Update the reducer argument documentation only as needed to distinguish explicit bundles from automatic capture.

Acceptance criteria:
T1.AC1: - One production implementation in reduce_wave3 fills each of the four ordinary fields with its resolved absolute confined path exactly when that saved candidate is a regular file; missing files or directories remain empty independently. Relative output roots resolve once against cwd without duplicated prefixes. No models or confinement semantics change, no done_sentinel reference is added, and commands.py has no _saved_artifacts or artifacts assembly at either call site.
- T1.AC2: Explicit Artifacts inputs are returned unchanged, including caller-chosen empty fields and object identity, without probing their paths or filling missing fields. With artifacts=None and no output_dir or emit_to_disk=False, the contract retains all-empty defaults and filesystem discovery/writes are not performed. Runnable tests distinguish automatic capture from explicit passthrough and verify present sibling files do not populate no-emission defaults.
- T1.AC3: New tests drive actual reduce_wave3 and real inert run_tier2_ensemble dispatch/reduction/emission. Capture the pre-correction shared/reflect failure and post-correction success under ./artifacts/shared-before/ and ./artifacts/shared-after/, with commands, exits, saved YAMLs and per-field inventories. Reflect keeps its caller-facing status, diversity and handoff context, and absent state/log files stay empty rather than being invented. No external scorer/model process runs; use the existing score/StubTransport seam.
- T1.AC4: Existing fresh/completed/repeated/partial-resume availability/confinement tests and lifecycle/default/passthrough/raw-retention guards continue through the shared implementation. In particular the escaping partial resume still raises OutputConfinementError, preserves prior contract bytes, leaves dispatching state and no marker, with no merge-write side effect. Retain focused commands, outcomes and both checksum-width assertions under ./artifacts/shared-checks.log. Old negative/positive evidence and historical hashes stay unchanged.

Global constraints: 
- This is a bounded amendment of adopted work, not a replacement diagnosis or replay. Authority is .dev/issues/1162/issue-summary.md, Owner-authorized adoption and completion (2026-12-09), plus the actual iteration story at the Coordinator checkout named there. Preserve .dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/, its progress/final review, every earlier contract, snapshot, failed/partial result and staged entry. No archived-plan edits or old gate relabeling. Historical diagnosis remains blocked, runtime-proof FAIL, hardening blocked and waiver latched, with original hashes unchanged.
- Product edits are bounded to src/superclaude/cli/swarm/commands.py and reduce.py; focused tests may extend tests/swarm/test_reduce.py and tests/cli/reflect/test_ensemble_stub_integration.py, reusing existing fresh/resume tests unchanged unless required by the shared placement. No observer/sweep source or test repairs, framework changes, models/default-schema changes, issue1163 worktree edits or checksum-width changes. Both target checksums keep their current widths.
- Preserve explicit caller Artifacts objects verbatim, unavailable-file empty strings, no-output/no-emission behavior, empty done_sentinel, status/context/index/raw-file policy and result then terminal-state then optional-marker publication. Discovery never creates saved files or recreates logs; confinement is checked before file acceptance, an escaping candidate raises OutputConfinementError uncaught, and no new result, merge write, terminal state or marker follows that exception.
- Use only this issue's genuine .venv editable installation and UV with no implicit resync, downloads, dependency setup, source-path injection or another ticket's environment. Read current own-environment verification, not old borrowed-environment results, as the baseline. No live/paid/provider/tmux acceptance or golden regeneration. Inspect mutating fixtures before running serially, retain before hashes and prove restoration. Unavailable prerequisites and unrelated failures are reported, never repaired automatically.
- Independent pre-execution plan check and the executor's fresh final review remain required. All attempt output is retained under ./artifacts/. The actual latest full verification is FAIL (34625 passed, 1 failed, 82 skipped, 2 xfail), lint/sync PASS. A rerun cannot erase that failure, and an unexplained or outstanding acceptance blocker stops publication. No gate waiver, ordinary commit, push, PR or merge is authorized by this plan's completion alone; publication follows the story only after its gates genuinely pass. .dev/tasks staging belongs after writers settle; never stage generated .claude/ or .dev/issues/.

Start sha: ac2f5e01e7945361cd009a310d1b4cee72aa0200
Diff against the start snapshot: Current diff file /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/T1.diff. Read actual current delivery files and task-owned evidence under /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts. Write your AC marks and finding lines to /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/qa-T1.md (stub header first), governed by this exact template.
Codegraph context
index_state: fresh
checked_at: 2026-12-09T20:11:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1162
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1162
call codegraph only when index_state: fresh, never to widen scope
Source-verified production dependents: fresh CLI, accepted resume, reflect ensemble. See artifacts/codegraph.md and impact/T1/impact.md for context.
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 089797283..4dc1ca4af 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -50,7 +50,6 @@ from superclaude.cli.swarm.lenses._validate import (
     validate_all,
 )
 from superclaude.cli.swarm.models import (
-    Artifacts,
     EventRecord,
     JobSpec,
     LensEntry,
@@ -826,28 +825,6 @@ def _write_swarm_state(
     )
 
 
-def _saved_artifacts(
-    output_dir: Optional[Path], manifest_path: Optional[Path]
-) -> Artifacts:
-    """Capture available saved files just before reduction, without creating any."""
-    if output_dir is None:
-        return Artifacts()
-    from superclaude.cli.swarm.state import confine_path
-
-    paths = {}
-    for field, candidate in {
-        "manifest_path": manifest_path,
-        "state_path": output_dir / SWARM_STATE_FILENAME,
-        "event_log_jsonl": output_dir / EXECUTION_LOG_JSONL_FILENAME,
-        "event_log_md": output_dir / EXECUTION_LOG_MD_FILENAME,
-    }.items():
-        if candidate is not None:
-            confined = confine_path(candidate, output_dir)
-            if confined.is_file():
-                paths[field] = str(confined)
-    return Artifacts(**paths)
-
-
 def _build_spec_from_lens(lens_name: str) -> dict[str, Any]:
     """Expand a ``--lens NAME`` shortcut into a full JobSpec dict (FR-020).
 
@@ -2265,12 +2242,10 @@ def run_cmd(
             else:
                 # An invalid suggestion must not change status or discard reports.
                 next_cmd_template = ""
-        artifacts = _saved_artifacts(state_output_dir, preflight_result.manifest_path)
         result_contract = reduce_wave3(
             normalized_workers,
             mode=inline_job.amalgamation_mode,
             output_dir=state_output_dir,
-            artifacts=artifacts,
             workers_requested=(preflight_result.manifest.preflight.workers_requested),
             status_policy=inline_job.status_policy,
             job_id=preflight_result.manifest.job_id,
@@ -3024,12 +2999,10 @@ def _run_resume_branch(
     next_cmd_subs.setdefault(
         "compare_files", ",".join(["<existing-review>", *succeeded_final_paths])
     )
-    artifacts = _saved_artifacts(output_path, manifest_path)
     result_contract = reduce_wave3(
         combined,
         mode=amalgamation_mode,
         output_dir=output_path,
-        artifacts=artifacts,
         workers_requested=workers_requested,
         status_policy=rehydrated_spec.status_policy,
         job_id=manifest_obj.job_id,
diff --git a/src/superclaude/cli/swarm/reduce.py b/src/superclaude/cli/swarm/reduce.py
index d1d9922a9..6d7f063c7 100644
--- a/src/superclaude/cli/swarm/reduce.py
+++ b/src/superclaude/cli/swarm/reduce.py
@@ -589,9 +589,13 @@ def reduce_wave3(
             timestamps + identifier; empty / zero defaults satisfy
             the no-arg test path while real wiring threads them
             through.
-        caller, caller_metadata, lens, lens_source, target, artifacts:
+        caller, caller_metadata, lens, lens_source, target:
             ambient context copied verbatim onto the contract. Empty
             defaults satisfy the no-arg path.
+        artifacts: explicit bundles are copied verbatim. Otherwise, when
+            disk emission is enabled with an output root, capture the four
+            available ordinary saved files before merge effects. Unavailable
+            files and no-output/no-emission calls keep empty defaults.
         recommended_next_command_template,
             recommended_next_command_substitutions: rendered via
             :func:`_render_recommended_next_command` and stamped on
@@ -637,6 +641,24 @@ def reduce_wave3(
         policy=effective_policy,
     )
 
+    # Capture only available saved files, before merge or emission effects.
+    should_emit = emit_to_disk if emit_to_disk is not None else output_dir is not None
+    if artifacts is None and output_dir is not None and should_emit:
+        from superclaude.cli.swarm.state import confine_path
+
+        root = Path(output_dir).resolve()
+        paths = {}
+        for field, filename in {
+            "manifest_path": "manifest.json",
+            "state_path": ".swarm-state.json",
+            "event_log_jsonl": "execution-log.jsonl",
+            "event_log_md": "execution-log.md",
+        }.items():
+            candidate = confine_path(root / filename, root)
+            if candidate.is_file():
+                paths[field] = str(candidate)
+        artifacts = Artifacts(**paths)
+
     # Step 2 -- mode dispatch + merge trigger.
     reducer = select_mode(mode)
     merged_body = reducer(
@@ -646,10 +668,6 @@ def reduce_wave3(
         policy=effective_policy,
     )
 
-    # Resolve disk-emission policy: explicit override wins; otherwise
-    # derive from output_dir presence.
-    should_emit = emit_to_disk if emit_to_disk is not None else output_dir is not None
-
     # T06.02 / INV-010 -- resume hook. When resuming a job that ran
     # under normalize+merge, drop any stale merged.md from the previous
     # run so a kill-mid-merge crash never leaves a half-written body on
diff --git a/tests/cli/reflect/test_ensemble_stub_integration.py b/tests/cli/reflect/test_ensemble_stub_integration.py
index d0f0d6553..02f790da4 100644
--- a/tests/cli/reflect/test_ensemble_stub_integration.py
+++ b/tests/cli/reflect/test_ensemble_stub_integration.py
@@ -23,6 +23,9 @@ from __future__ import annotations
 from pathlib import Path
 from unittest.mock import patch
 
+import pytest
+import yaml
+
 from superclaude.cli.reflect import ensemble as ensemble_mod
 from superclaude.cli.reflect.config import resolve_config
 from superclaude.cli.reflect.contract import derive_verdict, parse_contract
@@ -171,6 +174,49 @@ def test_i1_positive_witness_real_fanout(temp_tasklist, patch_git) -> None:
     assert _i1_positive_holds(contract) is True
 
 
+@pytest.mark.parametrize("saved_siblings", [False, True])
+def test_ensemble_shared_saved_references(temp_tasklist, patch_git, saved_siblings):
+    """Real inert reflect reduction discovers existing files, never invents them."""
+    config = _config(temp_tasklist)
+    output = Path(config.output_dir) / ensemble_mod.SWARM_SUBRUN_DIR
+    output.mkdir(parents=True)
+    filenames = {
+        "manifest_path": "manifest.json",
+        "state_path": ".swarm-state.json",
+        "event_log_jsonl": "execution-log.jsonl",
+        "event_log_md": "execution-log.md",
+    }
+    if saved_siblings:
+        for filename in filenames.values():
+            (output / filename).write_text("pre-existing saved file\n")
+    prior = (
+        {name: (output / name).read_bytes() for name in filenames.values()}
+        if saved_siblings
+        else {}
+    )
+
+    def no_process(*args, **kwargs):
+        raise AssertionError("inert reflect witness must not launch a process")
+
+    with patch.object(ensemble_mod, "ClaudeProcess", no_process):
+        contract, result = _run(config, _distinct_stub)
+    assert _i1_positive_holds(contract)
+    assert result.verdict is Verdict.PASS
+    saved = yaml.safe_load((output / "return-contract.yaml").read_text())
+    assert saved["caller"]["invocation_label"] == "reflect-ensemble"
+    assert saved["status"] == "success"
+    assert "/sc:adversarial --compare" in saved["recommended_next_command"]
+    for field, filename in filenames.items():
+        expected = str((output / filename).resolve()) if saved_siblings else ""
+        assert saved["artifacts"][field] == expected
+        if saved_siblings:
+            assert (output / filename).read_bytes() == prior[filename]
+        else:
+            assert not (output / filename).exists()
+    assert saved["artifacts"]["done_sentinel"] == ""
+    assert (output / "done.json").is_file()
+
+
 def test_i2_negative_witness_one_reviewer_degrades(temp_tasklist, patch_git) -> None:
     """I2 negative witness (FR-RH2.6).
 
diff --git a/tests/swarm/test_reduce.py b/tests/swarm/test_reduce.py
index 53205714e..cdcd1bb5f 100644
--- a/tests/swarm/test_reduce.py
+++ b/tests/swarm/test_reduce.py
@@ -497,3 +497,97 @@ def test_merge_callable_default_lazy_imports_merge_module(tmp_path: Path) -> Non
         # Post-T05.02: merged.md must exist + merged_path on contract.
         assert contract.merged_path is not None
         assert (tmp_path / MERGED_FILENAME).exists()
+
+
+_SAVED_REFERENCES = {
+    "manifest_path": "manifest.json",
+    "state_path": ".swarm-state.json",
+    "event_log_jsonl": "execution-log.jsonl",
+    "event_log_md": "execution-log.md",
+}
+
+
+@pytest.mark.parametrize("relative", [False, True])
+@pytest.mark.parametrize("mode", ["raw", "normalize", "normalize+merge"])
+@pytest.mark.parametrize("unavailable", [None, *_SAVED_REFERENCES, "directory"])
+def test_shared_saved_references(tmp_path, monkeypatch, relative, mode, unavailable):
+    """Direct callers get exact available siblings, not invented paths."""
+    output = tmp_path / "saved"
+    output.mkdir()
+    for field, filename in _SAVED_REFERENCES.items():
+        candidate = output / filename
+        if field == unavailable:
+            continue
+        if unavailable == "directory" and field == "event_log_md":
+            candidate.mkdir()
+        else:
+            candidate.write_text("saved\n")
+    monkeypatch.chdir(tmp_path)
+    root = Path("saved") if relative else output
+    contract = reduce_wave3([_worker(0), _worker(1)], mode=mode, output_dir=root)
+    saved = yaml.safe_load((output / CONTRACT_FILENAME).read_text())
+    for field, filename in _SAVED_REFERENCES.items():
+        candidate = output / filename
+        expected = str(candidate.resolve()) if candidate.is_file() else ""
+        assert saved["artifacts"][field] == expected
+        assert getattr(contract.artifacts, field) == expected
+    assert saved["artifacts"]["done_sentinel"] == ""
+
+
+@pytest.mark.parametrize("resume", [False, True])
+@pytest.mark.parametrize("field", _SAVED_REFERENCES)
+def test_shared_reference_escape_precedes_effects(tmp_path, field, resume):
+    from superclaude.cli.swarm.state import OutputConfinementError
+
+    output = tmp_path / "saved"
+    output.mkdir()
+    outside = tmp_path / "outside"
+    outside.write_text("unchanged\n")
+    (output / _SAVED_REFERENCES[field]).symlink_to(outside)
+    prior = {CONTRACT_FILENAME: b"prior contract\n", MERGED_FILENAME: b"prior merge\n"}
+    for name, body in prior.items():
+        (output / name).write_bytes(body)
+    calls, merge = _capturing_merge()
+    with pytest.raises(OutputConfinementError):
+        reduce_wave3(
+            [_worker(0), _worker(1)],
+            output_dir=output,
+            merge_callable=merge,
+            resume=resume,
+        )
+    assert calls == []
+    assert all((output / name).read_bytes() == body for name, body in prior.items())
+    assert outside.read_text() == "unchanged\n"
+    assert not (output / "done.json").exists()
+
+
+@pytest.mark.parametrize("kind", ["no-output", "no-emission", "explicit"])
+def test_shared_reference_capture_is_opt_in(tmp_path, monkeypatch, kind):
+    from superclaude.cli.swarm import state
+
+    for filename in _SAVED_REFERENCES.values():
+        (tmp_path / filename).write_text("saved\n")
+    # An escaping sibling must not be resolved on an explicit passthrough.
+    (tmp_path / "manifest.json").unlink()
+    (tmp_path / "manifest.json").symlink_to(tmp_path.parent / "outside")
+
+    def no_probe(*args, **kwargs):
+        raise AssertionError("automatic artifact discovery must not run")
+
+    monkeypatch.setattr(state, "confine_path", no_probe)
+    bundle = Artifacts(state_path="caller-chosen", done_sentinel="caller-marker")
+    contract = reduce_wave3(
+        [_worker(0), _worker(1)],
+        mode="normalize",
+        output_dir=None if kind == "no-output" else tmp_path,
+        emit_to_disk=False if kind == "no-emission" else None,
+        artifacts=bundle if kind == "explicit" else None,
+    )
+    if kind == "explicit":
+        assert contract.artifacts is bundle
+        assert contract.artifacts.manifest_path == ""
+        assert contract.artifacts.done_sentinel == "caller-marker"
+    else:
+        assert contract.artifacts == Artifacts()
+        assert not (tmp_path / CONTRACT_FILENAME).exists()
+    assert not (tmp_path / MERGED_FILENAME).exists()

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
