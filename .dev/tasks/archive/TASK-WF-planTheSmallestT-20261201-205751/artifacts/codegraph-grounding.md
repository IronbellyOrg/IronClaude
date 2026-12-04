# Workflow code grounding

## Run state
- index_state: fresh
- checked_at: 2026-12-01T20:58:17Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-555-regression
- access: mcp
- Status: 0 added, 0 modified, 0 removed. No index creation, refresh or installation ran.
- Baseline HEAD: 3773751b7ab0de2d1d9b35856b7c1bc168d94258.
- Command guard: project .claude/commands/sc/workflow.md is absent (Grep path-not-found); installed workflow command has Unattended mode at lines 85-96. Explicit command has --unattended and exactly one report directory.
- Negative lookup: tests/swarm/test_completion_policy.py was absent from the tracked-path query; Glob tests/swarm/**/*completion* returned no files. Do not invent that suite.
- The first Edit of this note was blocked by the freshness hook because a newly written stub had not been Read. Read the stub and retried using Edit; no bypass.

## Resolved symbols
- Live issue555 and acceptance comment 7285242879 were read through gh issue view --repo IronbellyOrg/IronClaude. The acceptance comment distinguishes the integrated fix from absent retained full-bundle regression; no historical local evidence was opened.
- tests/swarm/test_tmux_detached.py:258-273 _completion_spec; 276-336 test_detached_parent_defers_completion_to_actual_child; 339-398 test_detached_live_cli_child_publishes_completion. Read directly. The former slices captured argv into CliRunner; the latter uses a real detached process but checks only marker/contract/state. They can share a local full-bundle helper.
- src/superclaude/cli/swarm/commands.py:1318-1361: snapshot and child argv; absolute --output and snapshot paths supplied. run_cmd:1753-1777 applies CLI output and transport overrides before launch. Read directly after graph location.
- tests/swarm/test_non_claude_caller.py:115-194,566-600: existing isolated stub spec pattern and narrower parent/snapshot smoke test. Do not duplicate or mutate this module.
- tests/swarm/test_three_layer_artifacts.py:264-301: parse log events and compare the Markdown and JSONL streams; not a substitute for invoking the child.
- src/superclaude/cli/swarm/models.py:996-1014 result fields; 1117-1128 worker fields; 1329-1331 preflight checksum/count/transport; 1423-1458 manifest identity/context. normalize.py:308-363 sidecar fields; recipes/bare_review_v1.py:250-295 deterministic body fallback and reviewer frontmatter. Read directly.
- Grep in transports/stub.py located the deterministic stub:model:digest body at line 179; this is a lead until its source range is Read before final citation.
- Phase structure: Phase 1 goal is genuine-child full-bundle checks, inputs are tracked fixtures/launch code and live acceptance, output is the extended test plus one local helper, checkpoint is its eight-case regression. Phase 2 depends on Phase 1, goal is reusing those assertions in guarded real-tmux coverage, output is the strengthened existing lifecycle test, checkpoint is observed lifecycle result or an explicit unavailable-host skip.

## Dependents
- _completion_spec impact (depth 1): 3 shown / 3 total, itself and both detached completion tests in test_tmux_detached.py. Direct calls confirmed by Read at lines 291 and 348 (resolution: call-site-verified). Both consumers are explicitly named in Tasks 1 and 2.
- _launch_detached_run callers: 1 shown / 1 total, run_cmd. Direct call at commands.py:1776 was Read (resolution: call-site-verified). Product functions are context only and remain unchanged.
- Test module outline: no other indexed file depends on tests/swarm/test_tmux_detached.py. This is not a proof of no dynamic consumer. Existing pytest discovery and the related run/non-Claude caller/artifact/sentinel/confinement suites are acceptance dependencies, not product edits.
- No new production helper or interface is proposed. One shared test-local assertion helper prevents two independent full-bundle assertion implementations. No change reaches another production file.

## Pre-check
- PASS: two tasks name existing tracked test functions and their shared fixture; both known fixture dependents are included. No omitted changed-symbol dependent was found in the 3/3 impact rows. Product names resolve to the read launch, normalization, model and stub files.
- PASS schema-min: offline system-interpreter UV check returned exit 0, validated all frontmatter fields, identity/filename, source snapshot, two phases, two task acceptance sections, and absence of placeholders, comments, checkbox or numbered tasks.
- Negative verification: the first local schema checker incorrectly rejected the template's quoted created_date scalar because it did not strip YAML quotes. That checker exited 1 without changing any file. Corrected scalar handling, reran the check, exit 0. This was a checker defect, not a plan schema failure.
- All task test paths were confirmed tracked by git ls-files. Completion-policy filename search was negative and the plan instead names actual existing suites.
- StubTransport._next_body was subsequently Read at transports/stub.py:158-179: SHA256(model id, NUL, prompt), first 16 hex characters and stub:model:digest body. The bare-review fallback and metadata fields were directly Read before authoring criteria.
- No source/test/settings/index/HEAD writes, product tests, dependency installs, network model calls, old-worktree access or GitHub writes ran. GitHub issue reads only, explicit fork target. Read-only verification supports the integrated-fix conclusion; runtime repaired behavior is the live ticket's claim until future test execution.
- Advisory pre-check: 2/2 tasks grounded; 0 unresolved named symbols; 0 omitted known fixture consumers. Final generation step is the nested reflect review; its independent report, not this producer pre-check, determines the review result.
