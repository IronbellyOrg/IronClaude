start=785387d44efe4697904a60a4571a69065c28fffb tree=a3a3c36bde23f28f6f41f4657a7a7fb920e09fa3
Review one task for spec compliance.

Task brief: Task 2:  Wire available saved paths at both reduction calls

Depends on: Task 1

In src/superclaude/cli/swarm/commands.py, supply the existing models.Artifacts bundle at both run_cmd's fresh reduce_wave3 call and _run_resume_branch's resumed reduce_wave3 call. Reuse one small local availability-to-path assembly rule for both sites, rather than widening reduce_wave3 or adding a new abstraction/module. It takes the actual output root and saved manifest path known to that caller, derives the state/log candidates from the existing layout, uses state.confine_path to resolve/check each candidate and emits str(path) only if that confined path is a file; otherwise that field stays empty. With no output root, use the existing empty-bundle/default path without filesystem writes. Use the actual fresh preflight_result.manifest_path and resumed manifest_path, and existing SWARM_STATE_FILENAME, EXECUTION_LOG_JSONL_FILENAME and EXECUTION_LOG_MD_FILENAME constants. This assembly is immediately before each reduction, after the existing persistence/dispatch steps, not at logger construction or after marker publication.


T2.AC1: Both real CLI calls pass artifacts explicitly, with the same per-field availability semantics. No default changes in models.py or reduce.py, no reducer-side filesystem discovery, and no change to the independent reflect/ensemble.py caller or preflight.py early-failure envelope.
T2.AC2: Each available reference is the resolved absolute path to the actual saved file under the resolved root. confine_path is applied before accepting a candidate; an escaping symlink/path is rejected by letting state.OutputConfinementError propagate uncaught from the assembly (no per-field catch, no empty field, no success exit), never advertised or silently converted into a valid reference; only a plain missing file or directory yields an empty field (B1). Relative roots are resolved consistently with current-working-directory semantics, without duplicating the output prefix.
T2.AC3: All Task 1 fresh, completed-resume and repeated-resume reference assertions now pass through the real CLI reducer/emitter. Capture the same commands, exit codes, emitted YAMLs and inventories in ./artifacts/reference-after.log and ./artifacts/reference-after/ so an independent reader can compare old failure and fix-applied success at the same boundary.
T2.AC4: Existing fresh state is persisted before reference capture and terminal state remains after result emission. Accepted resume still retires its old marker then writes dispatching state before reduction; result, terminal state and optional marker ordering remain intact. done_sentinel remains empty even when done.json exists later.
T2.AC5: Bundle assembly creates no manifest/state/log/marker or worker file. Resume keeps logger=None on redispatch, retains existing saved log paths when files exist, and does not assume logs exist merely because their names or prior references are known. The new positive witness does not modify the historical blocked/FAIL/latched records.
Global constraints: 
- This generation is plan only. No task below has run and no product repair is proven. Execution, tests and shipping need separate authorization; generating or reviewing this package is not plan approval. Staging of .dev/tasks is deferred to the coordinator for this unattended run; no commits, push or PR is authorized.
- Requirements come from ./source.md and .dev/issues/1162/issue-summary.md, with claim details in .dev/issues/1162/accuracy-check.md. The independent .dev/issues/1162/reassess-20261208-1542/assessment.md supports the omission/default diagnosis; its historical FAIL concerned the then-absent separate planning grant, not absence of cause evidence. The new owner-requested plan is separate ordinary planning, not the automatic success-only troubleshooting handoff.
- Keep .dev/troubleshoot/bug-completed-swarm-result-contracts-leave-20261207204004/REPORT.md and output-contract.yaml byte-for-byte unchanged. Their overall blocked result, runtime-proof FAIL (HC1), hardening blocked and waiver_status=latched remain historical facts. The retained assessment and old process proposal remain untouched; the latter is unapproved history, not an implementation plan.
- Saved tier1-observation.md captures show empty references beside files, but the existing passing smoke tests did not assert the reference values. Original temporary YAMLs are gone. These saved captures are not live reruns, a failing new reference regression, or fix-applied success. Future tasks must capture the negative/positive pair at actual CLI persistence. Later proof is new evidence and never resets the historical latch or yields a clean historical signoff.
- Change product wiring only in src/superclaude/cli/swarm/commands.py, plus focused tests named below. Reuse models.Artifacts, reduce_wave3(artifacts=...), state.confine_path and existing filename constants; do not change reducer/model defaults, schemas, preflight failure envelopes, the separate reflect ensemble caller, framework process rules, installed/project .claude mirrors or old task packages.
- Four ordinary references only: manifest_path, state_path, event_log_jsonl and event_log_md. Preserve done_sentinel, the fifth bundle field, at its existing empty default; do not add marker references or create files to make a reference nonempty. Keep actual execution-log.jsonl and execution-log.md names, not older event-log examples.
- Preserve no-output/no-emission behavior, accepted-resume validation and marker retirement, result then terminal-state then optional marker publication, status policy, caller/target context, manifest rehydration, worker indexes and existing raw-file retention/inventory. Resume uses logger=None for redispatch; it must not invent or recreate logs.
- Use inert local transports only for later authorized proof, through existing CLI fixtures and real reducer/emitter. No provider, network, tmux or paid model run is needed for these focused regressions. No implementation, tests, dependency setup or installation occurs during plan generation. Python operations use UV; if the provisioned environment is unavailable, record the limitation rather than installing anything.
- Task-owned future evidence goes under ./artifacts/ with the actual commands, exit codes, saved contract spans and file inventory. Final whole-plan independent review and archiving belong to the executor, not an additional verification-only task. Issue gates remain future work: uv run pytest, make lint and make verify-sync; do not manufacture a pass or run install/sync to satisfy them.

Start sha: 785387d44efe4697904a60a4571a69065c28fffb
Diff against the start snapshot: diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 4dc1ca4af..089797283 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -50,6 +50,7 @@ from superclaude.cli.swarm.lenses._validate import (
     validate_all,
 )
 from superclaude.cli.swarm.models import (
+    Artifacts,
     EventRecord,
     JobSpec,
     LensEntry,
@@ -825,6 +826,28 @@ def _write_swarm_state(
     )
 
 
+def _saved_artifacts(
+    output_dir: Optional[Path], manifest_path: Optional[Path]
+) -> Artifacts:
+    """Capture available saved files just before reduction, without creating any."""
+    if output_dir is None:
+        return Artifacts()
+    from superclaude.cli.swarm.state import confine_path
+
+    paths = {}
+    for field, candidate in {
+        "manifest_path": manifest_path,
+        "state_path": output_dir / SWARM_STATE_FILENAME,
+        "event_log_jsonl": output_dir / EXECUTION_LOG_JSONL_FILENAME,
+        "event_log_md": output_dir / EXECUTION_LOG_MD_FILENAME,
+    }.items():
+        if candidate is not None:
+            confined = confine_path(candidate, output_dir)
+            if confined.is_file():
+                paths[field] = str(confined)
+    return Artifacts(**paths)
+
+
 def _build_spec_from_lens(lens_name: str) -> dict[str, Any]:
     """Expand a ``--lens NAME`` shortcut into a full JobSpec dict (FR-020).
 
@@ -2242,10 +2265,12 @@ def run_cmd(
             else:
                 # An invalid suggestion must not change status or discard reports.
                 next_cmd_template = ""
+        artifacts = _saved_artifacts(state_output_dir, preflight_result.manifest_path)
         result_contract = reduce_wave3(
             normalized_workers,
             mode=inline_job.amalgamation_mode,
             output_dir=state_output_dir,
+            artifacts=artifacts,
             workers_requested=(preflight_result.manifest.preflight.workers_requested),
             status_policy=inline_job.status_policy,
             job_id=preflight_result.manifest.job_id,
@@ -2999,10 +3024,12 @@ def _run_resume_branch(
     next_cmd_subs.setdefault(
         "compare_files", ",".join(["<existing-review>", *succeeded_final_paths])
     )
+    artifacts = _saved_artifacts(output_path, manifest_path)
     result_contract = reduce_wave3(
         combined,
         mode=amalgamation_mode,
         output_dir=output_path,
+        artifacts=artifacts,
         workers_requested=workers_requested,
         status_policy=rehydrated_spec.status_policy,
         job_id=manifest_obj.job_id,

New file .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-after.log:
# Task 2: fix-applied CLI reference evidence
# Structure: commands, exit codes, saved contracts and inventories (plan Task 2).
# Same two Task 1 test selectors, provisioned interpreter and inert CLI fixtures; only basetemp is fresh.

Command: PYTHONPATH=src uv run --offline --no-project --no-managed-python --python /opt/uv/tools/superclaude/bin/python /opt/uv/tools/superclaude/bin/pytest tests/swarm/test_e2e_user_guide.py::test_quickstart_lens_bare_review_emits_observability_artifacts -o pythonpath=src -o addopts= -q --basetemp /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-after/fresh
.                                                                                                                [100%]
1 passed in 0.75s
Exit code: 0

Command: PYTHONPATH=src uv run --offline --no-project --no-managed-python --python /opt/uv/tools/superclaude/bin/python /opt/uv/tools/superclaude/bin/pytest tests/swarm/test_resume_context.py::test_fresh_and_completed_resume_keep_populated_context -o pythonpath=src -o addopts= -q --basetemp /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-after/resume
......                                                                                                           [100%]
6 passed in 1.22s
Exit code: 0

New file .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-after-inventory.json:
[
  {
    "contract": "artifacts/reference-after/fresh/test_quickstart_lens_bare_revi0/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-after/resume/test_fresh_and_completed_resum0/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-after/resume/test_fresh_and_completed_resum1/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-after/resume/test_fresh_and_completed_resum2/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-after/resume/test_fresh_and_completed_resum3/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-after/resume/test_fresh_and_completed_resum4/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-after/resume/test_fresh_and_completed_resum5/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  }
]

Codegraph context
index_state: fresh
checked_at: 2026-12-08T17:23:36Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1162
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1162
call codegraph only when index_state: fresh, never to widen scope
Q2b: source call sites were traced directly. The new helper has two callers, both inside commands.py. Reducer signature/defaults remain unchanged; reflect/ensemble.py is an out-of-scope existing caller. Changed-file graph rows are leads only.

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
