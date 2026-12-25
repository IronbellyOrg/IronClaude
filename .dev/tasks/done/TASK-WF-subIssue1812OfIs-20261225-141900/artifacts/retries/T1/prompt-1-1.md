9cb758c820253fcd939e2fdf50152f96d152f1cc
Review one task for spec compliance.

Task brief: 
## Task 1: Build the resumed job once in `resume_mode` (pure move)

In `src/superclaude/cli/swarm/preflight.py`, function `resume_mode` (definition at line 1956): the function ends with two `JobSpec(...)` builds, one inside `if force_relens:` (lines 2083 to 2107) and one for the ordinary resume (lines 2109 to 2136). Replace them with one build. Before it, set four local values that are the only ones that differ between the two paths. Source: section D3, design decision item 1; sub-issue item 1.

- Lens name: the live lens name with `force_relens`, else `snapshot.name`.
- Prompt: with `force_relens` a `PromptSpec` from the live lens's `system_prompt_fragment` and `user_template`; else a copy of `manifest.accepted_prompt` when it is not `None`, else a `PromptSpec` from the snapshot.
- Recipe: the live lens's `recipe_name` with `force_relens`, else `snapshot.recipe_name`.
- Recommended next command template: the live lens's with `force_relens`; else the manifest's when it is not `None`, else the snapshot's.

Everything else (job id, caller, target, substitutions, workers, `TransportSpec(kind=manifest.preflight.transport_kind)`, `recipe_args`, `OnParseError(retain_raw=manifest.retain_raw)`, output) is written once. `resolve_lens(snapshot.name)` is still called only with `force_relens`, so its `KeyError` for an unregistered lens is unchanged. No behaviour changes in this task and no test is added.

Acceptance criteria:
- [T1.AC1] `./artifacts/t1-move-swarm.log` holds one run of `uv run pytest tests/swarm` made after the move and before Task 2 starts, with no failure (rule R8).
- [T1.AC2] `resume_mode` holds exactly one `JobSpec(` build.
- [T1.AC3] The tests that call `resume_mode` pass unchanged: `tests/swarm/test_force_relens.py`, `tests/swarm/test_resume_uses_manifest_lens.py`, `tests/swarm/test_manifest_durable.py`, `tests/swarm/test_raw_retention.py`, `tests/swarm/test_resume_context.py`, `tests/swarm/test_resume_crash_recovery.py` and `test_inv001_resume_mode_rehydrates_from_manifest` in `tests/swarm/test_inv_suite.py`.
- [T1.AC4] The one production caller, `_run_resume_branch` (`src/superclaude/cli/swarm/commands.py`, call at line 2729), is not edited.
- [T1.AC5] Start state: none, launch path unchanged: src/superclaude/cli/swarm/preflight.py:1956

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

Start sha: 9cb758c820253fcd939e2fdf50152f96d152f1cc
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index c02a318ca..53a3e3515 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -2080,59 +2080,50 @@ def resume_mode(
         ),
     )
 
+    # The four values that differ between an ordinary resume and --force-relens.
     if force_relens:
         live_entry: LensEntry = resolve_lens(snapshot.name)
         live_snapshot: ResolvedLensEntry = ResolvedLensEntry.from_lens(live_entry)
-        return JobSpec(
-            job_id=manifest.job_id,
-            lens=live_snapshot.name,
-            caller=caller,
-            target=target,
-            recommended_next_command_substitutions=substitutions,
-            workers=workers,
-            transport=TransportSpec(kind=manifest.preflight.transport_kind),
-            prompt=PromptSpec(
-                system=live_snapshot.system_prompt_fragment,
-                user_template=live_snapshot.user_template,
-            ),
-            normalization=NormalizationSpec(
-                recipe=live_snapshot.recipe_name,
-                recipe_args=dict(manifest.accepted_recipe_args or {}),
-                on_parse_error=OnParseError(retain_raw=manifest.retain_raw),
-            ),
-            output=output,
-            recommended_next_command_template=(
-                live_snapshot.recommended_next_command_template
-            ),
+        lens_name = live_snapshot.name
+        prompt = PromptSpec(
+            system=live_snapshot.system_prompt_fragment,
+            user_template=live_snapshot.user_template,
+        )
+        recipe = live_snapshot.recipe_name
+        next_command_template = live_snapshot.recommended_next_command_template
+    else:
+        lens_name = snapshot.name
+        prompt = (
+            dataclasses.replace(manifest.accepted_prompt)
+            if manifest.accepted_prompt is not None
+            else PromptSpec(
+                system=snapshot.system_prompt_fragment,
+                user_template=snapshot.user_template,
+            )
+        )
+        recipe = snapshot.recipe_name
+        next_command_template = (
+            manifest.recommended_next_command_template
+            if manifest.recommended_next_command_template is not None
+            else snapshot.recommended_next_command_template
         )
 
     return JobSpec(
         job_id=manifest.job_id,
-        lens=snapshot.name,
+        lens=lens_name,
         caller=caller,
         target=target,
         recommended_next_command_substitutions=substitutions,
         workers=workers,
         transport=TransportSpec(kind=manifest.preflight.transport_kind),
-        prompt=(
-            dataclasses.replace(manifest.accepted_prompt)
-            if manifest.accepted_prompt is not None
-            else PromptSpec(
-                system=snapshot.system_prompt_fragment,
-                user_template=snapshot.user_template,
-            )
-        ),
+        prompt=prompt,
         normalization=NormalizationSpec(
-            recipe=snapshot.recipe_name,
+            recipe=recipe,
             recipe_args=dict(manifest.accepted_recipe_args or {}),
             on_parse_error=OnParseError(retain_raw=manifest.retain_raw),
         ),
         output=output,
-        recommended_next_command_template=(
-            manifest.recommended_next_command_template
-            if manifest.recommended_next_command_template is not None
-            else snapshot.recommended_next_command_template
-        ),
+        recommended_next_command_template=next_command_template,
     )
 
 

New file .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t1-move-swarm.log (40 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t1-move-swarm.log):
........................................................................ [ 33%]
........................................................................ [ 35%]
........................................................................ [ 38%]
........................................................................ [ 40%]
...........................................s............................ [ 42%]
........................................................................ [ 44%]
........................................................................ [ 46%]
........................................................................ [ 48%]
........................................................................ [ 50%]
........................................................................ [ 52%]
........................................................................ [ 54%]
........................................................................ [ 57%]
........................................................................ [ 59%]
........................................................................ [ 61%]
........................................................................ [ 63%]
........................................................................ [ 65%]
........................................................................ [ 67%]
........................................................................ [ 69%]
........................................................................ [ 71%]
........................................................................ [ 73%]
........................................................................ [ 76%]
........................................................................ [ 78%]
........................................................................ [ 80%]
.........................................ss..ss......................... [ 82%]
........................................................................ [ 84%]
........................................................................ [ 86%]
........................................................................ [ 88%]
........................................................................ [ 90%]
........................................................................ [ 93%]
................ss...................................................... [ 95%]
........................................................................ [ 97%]
........................................................................ [ 99%]
......................                                                   [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
3383 passed, 23 skipped, 1 warning in 61.81s (0:01:01)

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
