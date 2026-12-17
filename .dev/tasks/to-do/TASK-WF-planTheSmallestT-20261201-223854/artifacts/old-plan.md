---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-planTheSmallestT-20261201-205751
version: "1"
priority: High
created_date: "2026-12-01"
---

# Retain detached swarm output regression coverage

Source: ./source.md
Goal: Retain complete detached-child output checks in the tracked test suite, without changing the already-repaired product.

## Constraints

- Test-only delivery: change only tests/swarm/test_tmux_detached.py. Product code, dependencies, settings and installed primitives are outside scope. Do not replace the detached-output fix or change completion-marker policy.
- Live requirements: https://github.com/IronbellyOrg/IronClaude/issues/555 and its acceptance comment https://github.com/IronbellyOrg/IronClaude/issues/555#issuecomment-7285242879, read on 2026-12-01. That comment reports repaired behavior but missing retained full-bundle coverage. Static confirmation at this plan's baseline: src/superclaude/cli/swarm/commands.py::_launch_detached_run sends explicit --output and absolute output/snapshot paths, and run_cmd applies the output override before staging. No runtime pass is claimed by this planning run.
- Work only from this fresh checkout's tracked code and live ticket. Do not import historical local verification scripts, other worktrees, transferred files, or old plans. No product change is authorized if a new defect appears: stop and return evidence.
- Use simulated workers (transport.kind=stub), isolated temporary directories and an explicit minimal child environment without credentials. Forward only variables needed to locate the current interpreter, source checkout and tmux; set isolated HOME and disable bytecode writes. Do not copy the full parent environment into the child or log secrets. Do not make network or paid model calls.
- Implementation test commands must use UV with an already-verified environment and --no-sync, or the brief's offline/no-project/no-managed-python system-interpreter route when its required dependencies are verified present. No implicit dependency sync, installs, downloads, hooks or workspace actions. A missing dependency is a blocker, not installation permission.
- Evidence belongs in this package's ./artifacts/ directory. Preserve raw results and explicit skips. Coordinator owns staging .dev/tasks and subsequent commit, push and pull-request work; this planning run stages nothing.
- Final whole-plan verification and an independent fresh-context review are executor-owned after implementation. Check the test-only diff and complete acceptance coverage, preserve the review in ./artifacts/, and do not call a skipped real-tmux test a lifecycle pass. This plan does not authorize implementation until the coordinator reviews it.

## Phase 1: Complete subprocess artifact coverage

## Task 1: Extend genuine-child regression assertions

Extend tests/swarm/test_tmux_detached.py::_completion_spec and test_detached_parent_defers_completion_to_actual_child rather than adding a second harness. Keep the existing four path/marker combinations and add spec-only destination versus a distinct CLI override, yielding the small eight-case cross-product of absolute/relative destination, spec/override selection and marker enabled/disabled. Keep target/spec paths absolute so this tests output routing, not a new relative-target requirement. Capture both argv and cwd from the launch_detached replacement, then run the exact emitted argv in a real subprocess using its captured cwd and an explicit bounded timeout. Do not rebuild, slice or repair the child command, and do not replay it through CliRunner as the completed-child proof.

Add one local assertion helper in this same test module, shared with Task 2. Derive the expected worker count and model identities from the fixture specification, not an unrelated historical count. Reuse the current three-worker bare-review spec, raw retention and normalization rather than copying tests/swarm/test_non_claude_caller.py's separate two-worker spec or importing another test module's private helper. Use the current model fields from src/superclaude/cli/swarm/models.py, sidecar fields in normalize.py::_emit_meta, and deterministic StubTransport output with the bare-review recipe as the content oracle. The full assertion set below is part of this task, not deferred discovery. Existing tests/swarm/test_three_layer_artifacts.py supplies the event/log consistency pattern; it runs an in-process partial pipeline and cannot replace the real-child regression.

Acceptance criteria:
- Each of the eight cases captures one real emitted child request, asserts explicit absolute --output and snapshot operands, runs the entire unmodified argv as a subprocess from the captured output cwd, and waits for its exit with captured stdout/stderr and a bounded timeout. Parent staging alone is not completion; done.json must not exist before the child starts. Use temporary paths containing spaces in the fixture to guard argv boundary handling without adding another matrix dimension.
- The requested destination contains .swarm-detached-spec.json, manifest.json, .swarm-state.json, execution-log.jsonl, execution-log.md, every worker's final/meta/raw files, merged.md and return-contract.yaml. Require concrete nonempty contents, not only file existence. Enumerate expected paths using the staged spec and result records; independently require the full expected worker count and distinct model slots so an empty result list cannot pass.
- Parse snapshot, manifest, state and YAML contract; assert expected job identity, lens/caller identity as carried by each schema, terminal state and success, requested/succeeded worker counts equal the fixture count, zero failures, stub transport and matching worker identities. Independently hash the fixture's untruncated target bytes and compare the manifest's full target checksum and contract's documented truncated checksum. Match staged spec destination to the effective spec/override choice.
- Parse every JSONL record and require worker-start/worker-done coverage for every expected worker, successful terminal outcomes and coherent event identities where the schema supplies them. Check the Markdown log renders the same stream, with matching event information and record counts, without pinning variable timestamps or unrelated total event counts.
- For every worker, require recorded final/meta/raw paths resolve to actual files inside the requested directory, successful status, matching index/model identity, nonempty deterministic raw stub body, normalized final reviewer identity and expected body content, and JSON sidecar recipe/schema/status/byte count matching the final file. Confirm merged_path points to merged.md under that directory and merged content includes every expected worker body/provenance. Assertions must detect empty or unrelated content, not accept arbitrary nonempty text.
- Check contract.artifacts path references against the actual manifest, state and both logs; enabled done.json must name the same job, success and absolute contract path. Disabled done.json remains absent even though all normal results are saved; handle the contract's advertised marker path according to the existing product policy rather than requiring a marker unconditionally.
- No bundle or second snapshot appears under the rejected spec destination when CLI override wins, the parent invocation directory outside the intended output subtree, or a nested relative-output directory under the child cwd. Inventory the isolated temporary tree and compare resolved artifact locations so checking only the intended directory cannot miss misplaced duplicates.
- Run the focused eight-case regression and related tracked suites tests/swarm/test_commands_run.py, tests/swarm/test_tmux_detached.py, tests/swarm/test_non_claude_caller.py, tests/swarm/test_three_layer_artifacts.py, tests/swarm/test_done_sentinel.py and tests/swarm/test_output_confinement.py with the verified UV/no-sync environment. Store raw command, stdout/stderr, exit and skip reasons in ./artifacts/task-1-tests.txt. No product tests run during planning; these are execution acceptance checks. The removed-child-output regression must fail these assertions because normal artifacts are missing, without committing a product mutation.

## Phase 2: Preserve detached lifecycle coverage

## Task 2: Reuse the bundle checks in the guarded lifecycle test

Depends on: Task 1

In tests/swarm/test_tmux_detached.py::test_detached_live_cli_child_publishes_completion, reuse Task 1's fixture and full-bundle helper. Retain requires_tmux and NOT_NESTED skip guards, unique job ids, bounded waiting, and finally cleanup of only the test's session. Cover absolute and relative output destinations using the existing separate-parent subprocess pattern, then apply all full-bundle assertions after the child completes. Keep the existing test_detached_session_survives_caller_exit as the direct transport-survival check rather than creating another lifecycle harness. For the swarm lifecycle case, distinguish successful parent exit from child completion and wait for results after that separate parent exits. Keep the same isolated credential-free environment and offline/no-sync launcher rules as Task 1; the current live test's bare uv run wrapper must not silently sync dependencies.

Do not broaden tests/swarm/test_non_claude_caller.py's parent-summary smoke test or product completion-marker policy. If real tmux is unavailable or this session is nested, retain the explicit skip and report that lifecycle confirmation remains unexecuted on this host; do not bypass the guard or install tmux.

Acceptance criteria:
- On a tmux-capable, non-nested host, both absolute and relative genuine detached CLI runs finish after the separate launching parent exits, and Task 1's helper verifies the entire requested result bundle and absence of misplaced output, not only done.json or exit status. Preserve the direct transport survival test and its checks. A skip is recorded as a skip, not evidence of a real lifecycle pass.
- Completion waiting is bounded and gives actionable captured subprocess output and directory diagnostics on timeout or early session loss. The test cannot leak its uniquely named tmux session after success or assertion failure; cleanup stays in finally and never targets other sessions.
- Run the updated test_tmux_detached.py and the related suites named in Task 1 with the verified UV/no-sync environment, retaining raw results and skip reasons in ./artifacts/task-2-tests.txt. No paid inference or network is used. The executor's final independent review checks the complete test-only diff, these results and the live acceptance coverage before hand-back; no new product fix or claim of issue closure is part of this task.
