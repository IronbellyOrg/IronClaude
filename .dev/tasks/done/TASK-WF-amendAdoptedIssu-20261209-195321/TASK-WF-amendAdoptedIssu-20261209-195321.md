---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-amendAdoptedIssu-20261209-195321
version: "1"
priority: Medium
created_date: "2026-12-09"
---

# Complete adopted shared swarm reference repair

Source: ./source.md
Goal: All real callers of reduce_wave3 receive the four available ordinary saved-file references through one shared implementation, with actual validation failures explained and preserved rather than waived.

## Constraints

- This is a bounded amendment of adopted work, not a replacement diagnosis or replay. Authority is .dev/issues/1162/issue-summary.md, Owner-authorized adoption and completion (2026-12-09), plus the actual iteration story at the Coordinator checkout named there. Preserve .dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/, its progress/final review, every earlier contract, snapshot, failed/partial result and staged entry. No archived-plan edits or old gate relabeling. Historical diagnosis remains blocked, runtime-proof FAIL, hardening blocked and waiver latched, with original hashes unchanged.
- Product edits are bounded to src/superclaude/cli/swarm/commands.py and reduce.py; focused tests may extend tests/swarm/test_reduce.py and tests/cli/reflect/test_ensemble_stub_integration.py, reusing existing fresh/resume tests unchanged unless required by the shared placement. No observer/sweep source or test repairs, framework changes, models/default-schema changes, issue1163 worktree edits or checksum-width changes. Both target checksums keep their current widths.
- Preserve explicit caller Artifacts objects verbatim, unavailable-file empty strings, no-output/no-emission behavior, empty done_sentinel, status/context/index/raw-file policy and result then terminal-state then optional-marker publication. Discovery never creates saved files or recreates logs; confinement is checked before file acceptance, an escaping candidate raises OutputConfinementError uncaught, and no new result, merge write, terminal state or marker follows that exception.
- Use only this issue's genuine .venv editable installation and UV with no implicit resync, downloads, dependency setup, source-path injection or another ticket's environment. Read current own-environment verification, not old borrowed-environment results, as the baseline. No live/paid/provider/tmux acceptance or golden regeneration. Inspect mutating fixtures before running serially, retain before hashes and prove restoration. Unavailable prerequisites and unrelated failures are reported, never repaired automatically.
- Independent pre-execution plan check and the executor's fresh final review remain required. All attempt output is retained under ./artifacts/. The actual latest full verification is FAIL (34625 passed, 1 failed, 82 skipped, 2 xfail), lint/sync PASS. A rerun cannot erase that failure, and an unexplained or outstanding acceptance blocker stops publication. No gate waiver, ordinary commit, push, PR or merge is authorized by this plan's completion alone; publication follows the story only after its gates genuinely pass. .dev/tasks staging belongs after writers settle; never stage generated .claude/ or .dev/issues/.

## Phase 1: Repair the shared reduction boundary

## Task 1: Move ordinary reference capture into reduce_wave3

Read the adopted diff, old completed plan/review, current source.md authority, and real production calls in commands.py::run_cmd, commands.py::_run_resume_branch and reflect/ensemble.py::run_tier2_ensemble. Read tests/cli/reflect/test_ensemble_stub_integration.py and neighboring ensemble tests for default artifact assumptions. Add focused reducer and real inert ensemble regressions before moving the wiring; retain negative output establishing the reflect/shared-reducer omission using the real saved YAML. Move the small existing availability/confinement rule into reduce_wave3 for artifacts=None only, with output_dir and actual emission enabled. Remove _saved_artifacts and both explicit bundle assemblies/import from commands.py, leaving all three callers to use shared behavior. Derive manifest.json, .swarm-state.json, execution-log.jsonl and execution-log.md from the real output root without importing commands.py into the reducer; reuse existing constants where safe from dependency cycles, otherwise local existing filename conventions. Apply capture before resume merge regeneration or merge/contract writes so an escape preserves the earlier failure boundary. Update the reducer argument documentation only as needed to distinguish explicit bundles from automatic capture.

Acceptance criteria:
- One production implementation in reduce_wave3 fills each of the four ordinary fields with its resolved absolute confined path exactly when that saved candidate is a regular file; missing files or directories remain empty independently. Relative output roots resolve once against cwd without duplicated prefixes. No models or confinement semantics change, no done_sentinel reference is added, and commands.py has no _saved_artifacts or artifacts assembly at either call site.
- Explicit Artifacts inputs are returned unchanged, including caller-chosen empty fields and object identity, without probing their paths or filling missing fields. With artifacts=None and no output_dir or emit_to_disk=False, the contract retains all-empty defaults and filesystem discovery/writes are not performed. Runnable tests distinguish automatic capture from explicit passthrough and verify present sibling files do not populate no-emission defaults.
- New tests drive actual reduce_wave3 and real inert run_tier2_ensemble dispatch/reduction/emission. Capture the pre-correction shared/reflect failure and post-correction success under ./artifacts/shared-before/ and ./artifacts/shared-after/, with commands, exits, saved YAMLs and per-field inventories. Reflect keeps its caller-facing status, diversity and handoff context, and absent state/log files stay empty rather than being invented. No external scorer/model process runs; use the existing score/StubTransport seam.
- Existing fresh/completed/repeated/partial-resume availability/confinement tests and lifecycle/default/passthrough/raw-retention guards continue through the shared implementation. In particular the escaping partial resume still raises OutputConfinementError, preserves prior contract bytes, leaves dispatching state and no marker, with no merge-write side effect. Retain focused commands, outcomes and both checksum-width assertions under ./artifacts/shared-checks.log. Old negative/positive evidence and historical hashes stay unchanged.

## Phase 2: Explain the remaining verification failure

## Task 2: Establish sweepfile failure relevance and current validation state

Depends on: Task 1

Investigate the actual own-environment failure tests/observe/test_sweepfile.py::test_readers_never_accept_a_half_rewritten_file using its complete saved traceback, read_sweep/_share_lock/_read_bytes in src/superclaude/cli/observe/sweepfile.py, and _publish_latest/_latest_lock in src/superclaude/cli/sweep/commands.py. Produce ./artifacts/sweepfile-investigation.md from the actual sources and controlled inert experiments, never by assuming the busy outcome is flaky. Trace whether changed swarm code is reachable from this test; use read-only source comparisons and narrowly instrumented temporary experiments if needed, without modifying the observer or test or moving HEAD. Reuse the inspected own-environment full-verification runner only after checking its effective interpreter/imports, execution exclusions, fixture mutations and preservation logic. Capture current focused/full checks, make lint and make verify-sync using the own environment with the same live/paid/golden exclusions honestly retained; if a safe full run is unavailable or fails, record the exact limitation and keep publication blocked.

Acceptance criteria:
- Investigation cites the actual three ('UNAVAILABLE', 'busy', 0) results and identifies the verified code path and timeout/locking mechanism that can produce busy, distinguishing measured facts from unverified scheduling causes. Evidence establishes whether the shared swarm changes are reachable or causal; label unrelated or timing-sensitive only when a direct source/experiment supports that conclusion. Keep every failed rerun or negative control, with no automatic observer repair or gate waiver.
- Record prospective source/resource/history hashes and logical index entries before serial tests and verify restoration after them; verify interpreter, pytest/plugin, package distribution and resources all resolve to this issue's own editable checkout without PYTHONPATH insertion. Preserve old evidence and prior result.md; do not reset or replace its three-line result until the final story outcome is known.
- Retain actual current focused and full-suite results, complete make lint and make verify-sync results, exact skips/exclusions, failure output and invocation/provenance under ./artifacts/validation/. Old full-suite FAIL remains history even if the new run passes. A failed, unavailable or unexplained acceptance gate is reported as an outstanding publication blocker, not silently waived by an implementation-compliance PASS. The executor's fresh independent whole-plan review consumes the new shared/reflect witnesses, investigation and all failed/skipped checks before any archive decision; no separate verification-only task is added.
