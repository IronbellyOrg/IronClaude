---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planOnlyTheRepai-20261208-165943
version: "1"
priority: Medium
created_date: "2026-12-08"
---

# Repair saved swarm artifact references

Source: ./source.md
Goal: Saved fresh and relevant resumed swarm result contracts identify each available manifest, state file and execution log by its actual absolute confined path, while unavailable references and all existing lifecycle behavior remain unchanged.

## Constraints

- This generation is plan only. No task below has run and no product repair is proven. Execution, tests and shipping need separate authorization; generating or reviewing this package is not plan approval. Staging of .dev/tasks is deferred to the coordinator for this unattended run; no commits, push or PR is authorized.
- Requirements come from ./source.md and .dev/issues/1162/issue-summary.md, with claim details in .dev/issues/1162/accuracy-check.md. The independent .dev/issues/1162/reassess-20261208-1542/assessment.md supports the omission/default diagnosis; its historical FAIL concerned the then-absent separate planning grant, not absence of cause evidence. The new owner-requested plan is separate ordinary planning, not the automatic success-only troubleshooting handoff.
- Keep .dev/troubleshoot/bug-completed-swarm-result-contracts-leave-20261207204004/REPORT.md and output-contract.yaml byte-for-byte unchanged. Their overall blocked result, runtime-proof FAIL (HC1), hardening blocked and waiver_status=latched remain historical facts. The retained assessment and old process proposal remain untouched; the latter is unapproved history, not an implementation plan.
- Saved tier1-observation.md captures show empty references beside files, but the existing passing smoke tests did not assert the reference values. Original temporary YAMLs are gone. These saved captures are not live reruns, a failing new reference regression, or fix-applied success. Future tasks must capture the negative/positive pair at actual CLI persistence. Later proof is new evidence and never resets the historical latch or yields a clean historical signoff.
- Change product wiring only in src/superclaude/cli/swarm/commands.py, plus focused tests named below. Reuse models.Artifacts, reduce_wave3(artifacts=...), state.confine_path and existing filename constants; do not change reducer/model defaults, schemas, preflight failure envelopes, the separate reflect ensemble caller, framework process rules, installed/project .claude mirrors or old task packages.
- Four ordinary references only: manifest_path, state_path, event_log_jsonl and event_log_md. Preserve done_sentinel, the fifth bundle field, at its existing empty default; do not add marker references or create files to make a reference nonempty. Keep actual execution-log.jsonl and execution-log.md names, not older event-log examples.
- Preserve no-output/no-emission behavior, accepted-resume validation and marker retirement, result then terminal-state then optional marker publication, status policy, caller/target context, manifest rehydration, worker indexes and existing raw-file retention/inventory. Resume uses logger=None for redispatch; it must not invent or recreate logs.
- Use inert local transports only for later authorized proof, through existing CLI fixtures and real reducer/emitter. No provider, network, tmux or paid model run is needed for these focused regressions. No implementation, tests, dependency setup or installation occurs during plan generation. Python operations use UV; if the provisioned environment is unavailable, record the limitation rather than installing anything.
- Task-owned future evidence goes under ./artifacts/ with the actual commands, exit codes, saved contract spans and file inventory. Final whole-plan independent review and archiving belong to the executor, not an additional verification-only task. Issue gates remain future work: uv run pytest, make lint and make verify-sync; do not manufacture a pass or run install/sync to satisfy them.

## Phase 1: Expose the saved-contract failure

## Task 1: Add fresh and resumed CLI reference regressions

Extend tests/swarm/test_e2e_user_guide.py::test_quickstart_lens_bare_review_emits_observability_artifacts and tests/swarm/test_resume_context.py::test_fresh_and_completed_resume_keep_populated_context using their existing inert CLI fixtures. Read the required issue summary, assessment and saved tier1-observation.md, then trace run_cmd and _run_resume_branch in src/superclaude/cli/swarm/commands.py and reduce_wave3 in src/superclaude/cli/swarm/reduce.py. Read each emitted return-contract.yaml from disk and compare its four fields to the actual manifest.json, .swarm-state.json, execution-log.jsonl and execution-log.md paths. Add repeated completed resume to the existing context fixture without redispatch or live lens lookup. Keep original context/file/state assertions; no production edits in this task.

Acceptance criteria:
- The fresh CLI test and completed/repeated-resume cases each check exact absolute-path equality, Path.is_absolute(), real-file existence and confinement within their resolved output root for all four references. A saved YAML reader, not a fabricated bundle or mocked reducer, supplies the values.
- Against unchanged product code, the new reference assertions fail specifically on empty saved strings while the expected sibling files exist. Capture fresh and resume failures separately in ./artifacts/reference-before.log with commands and exit codes; retain emitted YAMLs and sibling inventories under ./artifacts/reference-before/. A fixture/setup/provider failure is not the required negative witness.
- If an early fresh assertion would prevent the resume branch being reached, arrange separate runs/cases so completed and repeated resume actually emit and their saved values are observed before asserting. Keep _resume's no-redispatch/no-live-lens and manifest-byte-preservation guards.
- These intentionally red regressions establish the pre-repair defect only. Existing saved smoke-test exit 0, reducer passthrough coverage and historical captures cannot substitute for this failing production-boundary assertion. No test result is claimed until an authorized executor actually runs it.

## Phase 2: Supply the existing artifact bundle

## Task 2: Wire available saved paths at both reduction calls

Depends on: Task 1

In src/superclaude/cli/swarm/commands.py, supply the existing models.Artifacts bundle at both run_cmd's fresh reduce_wave3 call and _run_resume_branch's resumed reduce_wave3 call. Reuse one small local availability-to-path assembly rule for both sites, rather than widening reduce_wave3 or adding a new abstraction/module. It takes the actual output root and saved manifest path known to that caller, derives the state/log candidates from the existing layout, uses state.confine_path to resolve/check each candidate and emits str(path) only if that confined path is a file; otherwise that field stays empty. With no output root, use the existing empty-bundle/default path without filesystem writes. Use the actual fresh preflight_result.manifest_path and resumed manifest_path, and existing SWARM_STATE_FILENAME, EXECUTION_LOG_JSONL_FILENAME and EXECUTION_LOG_MD_FILENAME constants. This assembly is immediately before each reduction, after the existing persistence/dispatch steps, not at logger construction or after marker publication.

Acceptance criteria:
- Both real CLI calls pass artifacts explicitly, with the same per-field availability semantics. No default changes in models.py or reduce.py, no reducer-side filesystem discovery, and no change to the independent reflect/ensemble.py caller or preflight.py early-failure envelope.
- Each available reference is the resolved absolute path to the actual saved file under the resolved root. confine_path is applied before accepting a candidate; an escaping symlink/path is rejected by letting state.OutputConfinementError propagate uncaught from the assembly (no per-field catch, no empty field, no success exit), never advertised or silently converted into a valid reference; only a plain missing file or directory yields an empty field (B1). Relative roots are resolved consistently with current-working-directory semantics, without duplicating the output prefix.
- All Task 1 fresh, completed-resume and repeated-resume reference assertions now pass through the real CLI reducer/emitter. Capture the same commands, exit codes, emitted YAMLs and inventories in ./artifacts/reference-after.log and ./artifacts/reference-after/ so an independent reader can compare old failure and fix-applied success at the same boundary.
- Existing fresh state is persisted before reference capture and terminal state remains after result emission. Accepted resume still retires its old marker then writes dispatching state before reduction; result, terminal state and optional marker ordering remain intact. done_sentinel remains empty even when done.json exists later.
- Bundle assembly creates no manifest/state/log/marker or worker file. Resume keeps logger=None on redispatch, retains existing saved log paths when files exist, and does not assume logs exist merely because their names or prior references are known. The new positive witness does not modify the historical blocked/FAIL/latched records.

## Phase 3: Cover independently unavailable files and relative roots

## Task 3: Add CLI availability and confinement edge cases

Depends on: Task 2

Add parameterized boundary cases alongside the fixtures in tests/swarm/test_e2e_user_guide.py and tests/swarm/test_resume_context.py. Drive actual run_cmd fresh and _run_resume_branch resume paths, retaining real reduction and emit_contract. Cover absolute and relative output roots, both retained logs, each log missing separately, both logs missing, and each manifest/state candidate independently unavailable at reference-capture time. For manifest/state cases, use a narrow existing pytest monkeypatch seam after their required reads/writes but before bundle assembly, calling the real dispatch/normalization work before removing only the selected temporary fixture file. Do not delete an input before preflight/resume validation and mistake rejection for an availability assertion. Include reduction-only completed/repeated resume and a partial redispatch with inert workers; use the existing context fixture pattern, not a live model.

Acceptance criteria:
- At actual saved-contract emission in fresh and resume cases, independently unavailable manifest, state, JSONL log and Markdown log fields are empty, while every other available field retains its own correct absolute path. A directory at a candidate filename is not reported as a file. Restore no missing fixture file merely to make a reference nonempty.
- Each log-absence case proves resume does not create the missing log and retains any existing other log. If the state writer recreates .swarm-state.json after reduction, inspect the real emission boundary as well as final YAML: the reference reflects availability when captured, not a file recreated later. Original fixture artifacts are outside the historical diagnosis directories.
- Relative-root cases use monkeypatch.chdir or the existing CliRunner isolation, pass a relative --output, and assert exact equality to the files under that resolved root for fresh and resumed execution. No helper-only, synthetic serialization or adjacent passthrough test counts as CLI proof.
- Escaping case, resume only (B1): candidate is the JSONL execution log, in a partial-redispatch resume with inert workers and write_done_sentinel enabled. In the existing monkeypatch seam, after the accepted-resume marker retirement, the dispatching state write and real dispatch/normalization, and immediately before bundle assembly, replace that log with a symlink to a file in a separate temporary directory outside the root; never write through it. The run must fail: exit_code is nonzero and result.exception is state.OutputConfinementError (uncaught, not an empty field). No new contract is published: result contract absent or byte-identical to its pre-invocation bytes. State stays dispatching, not terminal, and done.json is absent. A paired case where that log is merely missing succeeds with an empty log field, so catch-and-empty, success, or a changed terminal state or marker each fail this check; retain the pre-existing confinement tests unchanged. A valid in-root file remains accepted. Do not alter confine_path semantics or accepted-resume validation rules.
- Keep caller/target/checksum/next-command context and manifest identity assertions in test_resume_context.py, preserve successful worker slots and original indexes on partial redispatch, and keep completed resume free of redispatch. Save commands, results, boundary observations and the per-field availability matrix in ./artifacts/reference-availability.log with retained output snapshots under ./artifacts/reference-availability/.

## Phase 4: Protect optional output and completion behavior

## Task 4: Extend existing lifecycle and no-write regression guards

Depends on: Task 3

Strengthen the existing tests/swarm/test_commands_run.py completion-policy and result/state/marker-order fixtures, and tests/swarm/test_resume_crash_recovery.py::test_resume_completion_policy_status_and_order, with the four saved-reference assertions and an explicit unchanged empty done_sentinel assertion. Reuse their enabled/disabled marker, relative root and terminal-status cases rather than duplicating a lifecycle harness. In tests/swarm/test_reduce.py, add explicit empty artifact-default assertions to test_emit_to_disk_false_skips_writes and test_no_output_dir_returns_contract_only while keeping their filesystem no-write assertions and supplied-bundle passthrough behavior. This task changes regression assertions, not lifecycle product code.

Acceptance criteria:
- Fresh and resume saved references coexist with unchanged result then terminal-state then optional-marker publication. Existing success/partial/failed status policy and marker enabled/disabled cases pass; accepted resume retires the old marker before dispatching state, and rejected resume still preserves the prior attempt. done_sentinel stays empty in emitted contracts regardless of marker policy.
- test_completion_not_published_when_persistence_fails and test_completion_not_fabricated_without_terminal_reduction still prove no completion marker on reduction/emission/terminal-state failure or no-reduction paths. No output root and explicit emit_to_disk=False still produce no new filesystem output and keep default artifact references empty; caller-supplied bundles still pass through unchanged.
- Run the focused changed files plus existing tests/swarm/test_contract_emission.py, tests/swarm/test_output_confinement.py and tests/swarm/test_raw_retention.py using inert fixtures. Their serialization defaults, confinement, worker raw retention and completed/partial/repeated-resume inventory must remain unchanged. Do not repair an unrelated failure or rewrite raw-file policy; record it separately if it prevents acceptance.
- Retain actual commands, exit codes and failure output in ./artifacts/reference-guards.log. The executor's final whole-plan check includes the issue's uv run pytest, make lint and make verify-sync gates with actual results; missing provisioned dependencies or pre-existing failures are reported, not hidden or fixed by setup/install/sync in this plan. No paid transport or actual detached child is required for the new reference regression.
- Keep the paired negative and fix-applied positive CLI witnesses from Tasks 1 and 2, and the availability matrix from Task 3, as new repair evidence. Missing either witness means repair verification is NOT PROVEN, not a clean completion. Historical REPORT.md/output-contract.yaml and assessment records remain byte-identical with blocked, runtime-proof FAIL, hardening blocked and latched waiver; later executor review must consume those facts rather than resetting them.
