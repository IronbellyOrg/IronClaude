# Diff Analysis: reviewer-card Comparison

## Metadata
- Generated: 2026-12-16T01:25:00Z
- Variants compared: 2 (Variant 1 = reviewer-1-card.yaml, analyzer, 11 findings; Variant 2 = reviewer-2-card.yaml, qa, 1 finding)
- Mode: A (--compare), depth standard, focus correctness, coverage, deviation-classification
- Total differences found: 20
- Categories: structural (3), content (3), contradictions (3), unique (11), shared assumptions (5; 3 promoted)

## Structural Differences

| # | Area | Variant 1 (analyzer) | Variant 2 (qa) | Severity |
|---|------|----------------------|----------------|----------|
| S-001 | Card layout | Prose verdict, a "What matches" paragraph, eleven prose findings, then a `findings-v2` block of 11 JSON rows | "Deviations" section, "Adherence summary" section (5 work groups, 4 adherent, 1 drift), then a `findings-v2` block of 1 JSON row | Medium |
| S-002 | Classification scheme | Each finding has `severity`, `blocking`, `category`; no deviation-taxonomy label | The one finding is labelled with the deviation taxonomy ("Drift") and "blocking by the Decision rule" | Medium |
| S-003 | Coverage accounting | Lists what was read and what matches (registry sum, `net.py` surface, reason tokens) | Counts spec units (5 work groups of source.md:46-50) and gives an adherence ratio | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Task 12 and the G08 `cli: asks` release step | F6, non-blocking: Task 12 wrongly says G11 names the asks leaves and that the catalogue has a `cli: asks` step; the step to edit is G08 lines 49-51 (keys `installed`, `enabled`, `last_scan_at`, `lapsed`; exit meaning); the AC only greps old command names | F1, blocking: Task 12 updates command names but not the expected status output; G08:45-49 still requires the removed field `installed`, so the documented check cannot pass against the specified `net_status` (source.md:39) | High |
| C-002 | Overall verdict and blocking count | Two blocking (F1 Task 9, F2 Task 2), seven non-blocking, two minor | FAIL with one blocking (F1 Task 12); 4 of 5 work groups fully adherent | High |
| C-003 | Adequacy of the test work groups (B and C of source.md) | Gaps: Task 2's relay tests have no home (F2), dependency gaps (F3), contract-test pins and `_RESTART_RULES` (F4), tick check needs a stub (F8), interim red test (F9) | "The source changes, the new module tests and the replacement tests are covered" | High |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is the Task 12 / G08 gap blocking? | "F6 ... blocking:false" (MAJOR, missing-requirement) | "F1 ... blocking:true" (MAJOR, unpassable-check) | High |
| X-002 | Are the source changes and test groups fully covered by the plan? | Task 2 AC "requires tests of relay.send run_id and ready, but Task 2 lists no test file" (F2, blocking) | "The source changes, the new module tests and the replacement tests are covered" | High |
| X-003 | Is the docs work group incomplete only because of G08? | Docs gaps also in Task 9 (F1 "cannot be combined"), Task 8 (F4), Tasks 10-11 (F7) | "the worker contract and documents are incomplete because of F1" (one cause only) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | F1: Task 9 AC "no longer contains ... 'cannot be combined'" collides with interface doc line 38 (`--worktree-missing` ... "cannot be combined with `--worktree-id`") | High |
| U-002 | V1 | F2: Task 2 AC demands direct tests of `relay.send(run_id=...)` and `ready=lambda: False`, but Task 2 names no test file and no existing test covers them | High |
| U-003 | V1 | F3: declared dependencies incomplete (Task 5 needs Task 7's `LEGACY_NET_CREATE`; Task 6 needs Task 1 and Task 7) | Medium |
| U-004 | V1 | F4: Task 8 does not name the `ask-safety-net` pin (lines 372-387) or the `_RESTART_RULES` tuple (7153-7162) that would raise `KeyError` at collection | Medium |
| U-005 | V1 | F5: `net-status` exit when the Orca list is unreadable is unpinned; draft exits 0 | Medium |
| U-006 | V1 | F7: stale guide text outside the named sections (internals doc 39, 41; cli-groups 22, 115) | Medium |
| U-007 | V1 | F8: Task 3's `engine tick --module asks` check needs `worker.run_tick` stubbed, else a real worker and sweep start | Medium |
| U-008 | V1 | F9: `test_contract_names_the_safety_net_job_as_the_installer_defines_it` reads `net.TRIGGER`/`net.PRECHECK`, red from Task 1 to Task 8 | Low |
| U-009 | V1 | F10: an ask skipped for time leaves `reason` None (module `success`) | Low |
| U-010 | V1 | F11: no CHANGELOG `[Unreleased]` entry for removing `asks install-net` (listed in 6.4.0, line 65) | Low |
| U-011 | V2 | Ties the G08 gap to the spec line (source.md:39) and to Task 10 carrying the new fields into the developer guide but Task 12 not into the release test; classifies it as Drift | Medium |

## Shared Assumptions

Agreement points: both cards agree that Task 12 does not fully carry the new `net-status` shape into G08; both read the plan and source statically, ran nothing, and found no checkbox or numbered lines in the plan; both treat the working-tree draft as part of the baseline (the plan's Constraints say so).

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | V1 F3 and F9 (and V2's silence on ordering) | `/sc:implement` runs the tasks one at a time in plan order, so an incomplete `Depends on:` line or an interim red test never bites | UNSTATED | Yes |
| A-002 | V1 `blocking` flags, V2 "blocking by the Decision rule" | The rule that makes a finding blocking is the one the caller now states: blocking only if correcting it changes a required behaviour, an acceptance check or a named decision, or is a safety or data-loss risk | UNSTATED | Yes |
| A-003 | V1 F6 and V2 F1 | A release-testing document's "Expected result" line is an acceptance check of the product, not mere prose | UNSTATED | Yes |
| A-004 | Both | The draft's `net_status` keys (`engine_module`, `legacy_job`, `enabled`, `last_scan_at`, `lapsed`) are the specified ones | STATED (source.md:39, plan Task 1) | No |
| A-005 | Both | Nothing was run; findings are static reads | STATED | No |

Promoted shared-assumption points:

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Plan-order sequential execution masks dependency gaps | V1 F3, F9 | Decides whether F3 is blocking or Medium | Open for debate |
| A-002 | The caller's blocking rule governs every flag | Both cards' blocking flags | Re-grades F1, F2, F6/R2-F1 | Open for debate |
| A-003 | A release-test expected result is an acceptance check | C-001 / X-001 | Decides blocking for the merged G08 finding | Open for debate |

## Orchestrator pre-debate fact check (neutral; read-only lookups, cited for advocates)

Raw observations only (no verdicts), so advocates can re-check them. Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1399/`.

- `docs/developer-guide/coordinator-standing-interface.md` holds "cannot be combined" twice: line 38 (`--worktree-missing` row: "cannot be combined with `--worktree-id`") and line 163 (the ask-net section: Orca's spec quote "cannot be combined with --reuse-session"). `tests/cli/test_coordinator_standing_interface_doc.py:125` pins "cannot be combined with --reuse-session".
- `tests/asks/` has no call of `relay.send(` with `run_id=` or `ready=` (grep of `run_id=|ready=` finds only `store.observe` calls and fake sweep signatures). Task 2's `Files:` line names only `policy.py` and `relay.py`.
- `tests/asks/test_sentinel_pins.py:56` reads `harness.LEGACY_NET_CREATE`, defined at `tests/paid/harness.py:66` (Task 7). `tests/engine/test_callsite_inventory.py:64,98,99,349-350` name `retire_net`, `retire_net_command`, `net_status_command` (Task 1). Task 5 `Depends on: Task 1, Task 2`; Task 6 `Depends on: Task 3`; Task 3 `Depends on: Task 2`.
- `tests/skills/test_worker_contract.py`: `RULE_PHRASES["ask-safety-net"]` at 372-387 pins "recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes", "so running it again after the job was deleted defines a new job", "Orca runs the job on its own schedule"; `_RESTART_RULES` at 7153-7162 lists `ask-net-reuse-session` and `ask-net-no-model-loud`, and line 7167 indexes `RULE_PHRASES[r]` at parametrize (collection) time; lines 2080-2091 read `net.TRIGGER`, `net.PRECHECK` and assert "`superclaude asks install-net --workspace".
- `src/superclaude/cli/asks/net.py:104-110`: on an unreadable list `legacy_job` stays None with `problem`; `commands.py:159-162` computes `healthy = (legacy_job != "present" or enabled is False) and lapsed is False`, so an unreadable list with a recent scan exits 0. `tests/asks/test_asks.py:656-665` parametrizes five exit rows, none for an unreadable list.
- `docs/testing/release/G08-coordination.md`: the `cli: asks` step is lines 34-53; line 49 expects keys `installed`, `enabled`, `last_scan_at`, `lapsed` and "(1 means no automation or a lapse)"; line 51 names `install-net`. `G11-code-quality-audit.md` has no match for `asks`, `install-net`, `net-status` or `retire-net`. The catalogue template's only `asks` text is line 12: the coverage key `cli:asks` and the path glob `src/*/cli/asks/**`; it has no `cli: asks` step.
- `docs/developer-guide/orchestration-cli-internals.md`: line 39 "installs a timer that keeps doing that"; line 41 the send argv without `--from`; line 49 "`--check` is the precheck of the timer"; the section Task 10 names is lines 63-68. `docs/user-guide/cli-groups.md` line 22 "keep the ask safety net installed", line 115 "keeps the recurring job that does the relaying in place"; Task 11 names lines 120-123.
- `src/superclaude/cli/engine/worker.py:562-579`: `run_tick` builds a worker argv and calls `subprocess.Popen`. `tests/engine/test_cli.py:167` now only tests `nope` as unknown; no test asserts `tick --module asks` succeeds; the existing pattern of stubbing is `monkeypatch.setattr(worker, "run_tick", ...)` (lines 195, 460).
- `src/superclaude/cli/asks/module.py:121-139`: a skipped ask contributes only to the `skipped` count; `reason` stays None and `ok=True`. source.md Design 1: "an ask skipped for time stays pending"; Design 3: "otherwise success".
- `CHANGELOG.md:5` `## [Unreleased]` is empty; line 65 (6.4.0) lists `asks install-net`. source.md Constraints: "Edit `src/superclaude/`, `tests/` and the documents named below only" (CHANGELOG is not named).

## Summary

- Total structural differences: 3
- Total content differences: 3
- Total contradictions: 3
- Total unique contributions: 11
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 0)
- Debate points in the convergence denominator (S + C + X + A): 3 + 3 + 3 + 3 = 12
- Finding verdicts to settle in the debate: R1-F1 to R1-F11 and R2-F1 (R1-F6 and R2-F1 are the same topic, C-001)
- Highest-severity items: C-001, C-002, C-003, X-001, X-002, U-001, U-002
- Similarity check: the cards differ well over 10% (11 findings against 1); the debate runs.
