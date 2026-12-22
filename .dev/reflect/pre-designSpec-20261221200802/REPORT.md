```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.89
citations_total: 244
citations_revalidated: 244
citations_dropped: 6
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This reviews the 15-task plan for issue 1347 (Sweep Engine stage 2: the change watcher, quiet ticks, the cron cutover and the contract text) against the design spec it was built from. Two reviewers with different strengths read the plan, a debate settled their disagreements, and a separate pass re-read every cited line.
What each answer does: The plan fails its own review (5 blocking findings). Yes, repair it: the workflow's repair step fixes the blocking findings on a copy and places a new package; nothing outside the plan is touched. No, keep it as is: `/sc:implement` would refuse or build a plan whose acceptance checks cannot all pass. Nothing in this report asks the owner to decide a product question.
Risks: The fifth blocking finding (the class rule silencing pull-request and inbox rows) was found late by a fault-finder and checked by the orchestrator, but it was not debated by the two reviewers, so a later review may regrade it. Two of the cited behaviours (how `gh` behaves above 100 rows; whether a planted `orca` could run from `engine status --workspace`) were read, not run.

# Reflect report: pre-review of TASK-WF-designSpec-20261221-200046

- **Mode and tier**: UC-1 (pre-execution), Tier 2 (rule 4 fired: `parsed-sparse` coverage with 3 independent risk domains). Reviewers: reviewer 1 analyzer lens (haiku class), reviewer 2 qa lens (opus class). The panel could not resolve (`ExclusionExhausted`), so the legacy rotation ran. Calibrator: sonnet class (`calibrator_diversity: full`). Vendor diversity: single (warn only).
- **Plan**: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md` (7 phases, 15 tasks). Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/source.md`.
- **Verdict**: FAIL. `finding_counts: {blocking: 5, medium: 9, note: 8}`.
- **Calibrated confidence**: reviewer 1 0.74 (self-reported 0.96), reviewer 2 0.89 (self-reported 0.80). Tier 1 card 0.69.
- **Merge**: adversarial (`adversarial/merged-verdict.yaml`), convergence 0.952 (20 of 21 diff points), base reviewer 2 (0.870417 against 0.763333).
- **Input drift**: none (42 of 42 input files unchanged at Wave 5).
- **Status**: `partial`, because the evidence validator dropped 6 cites (see Grounding Gaps). All 244 citations (200 file:line cites in the findings and 44 inferred-requirement rows) were re-read, which is stricter than the 20-citation sampling threshold, so the policy is recorded as `full_reread`.

## Coverage (UC-1)

- Parsed requirement ids: 4 of 4 mapped (`coverage_pct: 1.0`): REQ-1347001 to REQ-1347004.
- Union (parsed plus inferred): `coverage_pct_union: 0.6875` (33 of 48 rows), `coverage_degraded: parsed-sparse` (44 inferred rows against 4 parsed). Unmapped union rows are listed in `artifacts/coverage-matrix.json`. The matrix is itself incomplete (see "Report coverage notes").
- Best-practice grade: not scored in this run.

## Inferred requirements (Pass 2)

All 44 rows were validated: each quote was found at its cited `source.md` line (0 dropped). 29 rows map to a task by word containment (ratio at least 0.6); the rest are unmapped.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The seeding block must be fixed with a test. | source.md:13 | matched Task 3 (containment, 0.75) |
| INF-002 | The design treats them as claims to record and re-check, never as proof. | source.md:19 | unmapped (best ratio 0.56) |
| INF-003 | The only new reads are two sweep sources (open pull requests, the coordinator Run's inbox) and th... | source.md:41 | matched Task 9 (containment, 0.6) |
| INF-004 | 3.0 Corrections to the merged requirements found while grounding | source.md:54 | unmapped (best ratio 0.2) |
| INF-005 | / K-1 / MR-21 and MR-22: the ask relay is "retired"; the live line must be watcher-only (`--modul... | source.md:58 | matched Task 15 (containment, 0.68) |
| INF-006 | 3.1 Seed completeness (MR-01, MR-02, MR-15, MR-18) | source.md:63 | unmapped (best ratio 0.29) |
| INF-007 | For a dispatch in `ended` the contract-unreadable note and any contract-source reason are waived ... | source.md:69 | matched Task 3 (containment, 0.84) |
| INF-008 | It must NOT reuse `cleaned`: a `cleaned` row has class, rule and result ignored when compared (`C... | source.md:70 | matched Task 3 (containment, 0.83) |
| INF-009 | If it does not, the sweep module adds one source note in `sweep/` (own file, tests in `tests/swee... | source.md:71 | matched Task 3 (containment, 0.83) |
| INF-010 | The dry seed (MR-02 proof) is a test-side helper that feeds a copy of a cron-origin `latest.json`... | source.md:72 | matched Task 3 (containment, 0.91) |
| INF-011 | Blast radius (codegraph callers, graph rows checked by Read above): one production caller `run_ti... | source.md:73 | unmapped (best ratio 0.37) |
| INF-012 | A source whose first complete read comes after the seed joins the baseline silently; a failed or ... | source.md:74 | matched Task 4 (containment, 1.0) |
| INF-013 | 3.2 Watcher noise: grace hold for new rows (MR-16, NR-1) | source.md:78 | unmapped (best ratio 0.44) |
| INF-014 | row still "could not determine" and `at - epoch(held_at) >= GRACE_S`: announce `new_row` once (a ... | source.md:93 | matched Task 5 (containment, 0.88) |
| INF-015 | row absent from the observation: drop the record silently (never announced, so no `row_gone`). | source.md:95 | matched Task 5 (containment, 0.89) |
| INF-016 | `held_at` is bookkeeping: not in `FINGERPRINT_FIELDS` (`observation.py:65-72`), never compared, p... | source.md:97 | matched Task 5 (containment, 0.77) |
| INF-017 | Interaction checks the plan must keep.** `unread_ticks` and `stuck_partial` bookkeeping (`changes... | source.md:99 | unmapped (best ratio 0.58) |
| INF-018 | 3.3 Wire size and priority (MR-17) | source.md:101 | unmapped (best ratio 0.2) |
| INF-019 | 3.4 Failure isolation and the self-fault notice (MR-18, MR-20) | source.md:107 | unmapped (best ratio 0.25) |
| INF-020 | Design.** A small file `<state_dir>/fault.json` (watcher state folder, never `watch.json`, which ... | source.md:111 | matched Task 7 (containment, 0.83) |
| INF-021 | 3.5 New sweep sources: open pull requests and the coordinator inbox (MR-13, MR-14, MR-18, MR-19) | source.md:113 | unmapped (best ratio 0.46) |
| INF-022 | Open pull requests.** New file `src/superclaude/cli/sweep/pr_source.py` with its own read-only ar... | source.md:119 | matched Task 10 (containment, 0.81) |
| INF-023 | Title and branch are display text and never compared, so a push or a comment never wakes. | source.md:120 | matched Task 11 (containment, 1.0) |
| INF-024 | Paging and failure.** At most 3 pages of 100 and a per-call deadline from the sweep's time budget... | source.md:121 | matched Task 11 (containment, 0.92) |
| INF-025 | Rows `inbox:<message id>`, add-only: a message leaving the inbox by acknowledgement is never a ch... | source.md:122 | matched Task 12 (containment, 0.95) |
| INF-026 | Watcher.** `coord_watch/policy.py` grows by read templates only, never a second send. | source.md:124 | matched Task 7 (containment, 0.8) |
| INF-027 | 3.6 `engine status`: liveness view and workspace rows (MR-11, MR-23) | source.md:126 | unmapped (best ratio 0.44) |
| INF-028 | A workspace with zero ready projects prints a fault and exits nonzero, never an empty table. | source.md:130 | matched Task 9 (containment, 1.0) |
| INF-029 | 3.7 Coordinator start-up health read (MR-22) | source.md:132 | matched Task 7 (containment, 0.71) |
| INF-030 | Per K-1 the `asks` module is NOT excluded from this read unless the owner decides the ask relay i... | source.md:134 | unmapped (best ratio 0.55) |
| INF-031 | 3.8 Contract and documents (MR-03 to MR-10, MR-12, MR-21, MR-22) | source.md:136 | unmapped (best ratio 0.38) |
| INF-032 | Coordinator loop`) and its parity file `docs/designs/orchestrator-mode.md`; the pinned sentences ... | source.md:138 | matched Task 13 (containment, 0.78) |
| INF-033 | Sync.** The contract lives under `src/superclaude/core/`: edit there only, never the installed or... | source.md:139 | matched Task 13 (containment, 0.6) |
| INF-034 | The row records "reported by the coordinator" unless the writing agent reads the inbox or ledger ... | source.md:143 | unmapped (best ratio 0.5) |
| INF-035 | Order rule: LC8 is never recorded before LC4 passes (the coordinator would otherwise have no wake). | source.md:173 | matched Task 15 (containment, 0.73) |
| INF-036 | Rules: each new test must fail before its change and pass after (the plan records both runs); no ... | source.md:177 | matched Task 1 (containment, 0.74) |
| INF-037 | / MR-18 sources / `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, a... | source.md:183 | matched Task 4 (containment, 0.88) |
| INF-038 | / MR-13, MR-19 sources / a rejected-command test per new tuple, paging (reordered, missing pages)... | source.md:187 | matched Task 11 (containment, 0.63) |
| INF-039 | I5: LC8 is never recorded before LC4; the watcher's durable state is never reset to turn health g... | source.md:223 | unmapped (best ratio 0.54) |
| INF-040 | I7: a source that cannot be read is unknown coverage, never "item disappeared", and never blocks ... | source.md:225 | matched Task 11 (containment, 0.75) |
| INF-041 | / Q-D1 / Does MR-16's "a new row that carries an ask wakes at once" mean the watcher must announc... | source.md:239 | matched Task 5 (containment, 0.71) |
| INF-042 | / Q-D2 / The live engine line: no `--module` flag (sweep, asks and coord_watch run) or `--module ... | source.md:240 | matched Task 15 (containment, 0.76) |
| INF-043 | Is that the coordinator's wake-prompt check? / Yes: a push or a comment never wakes / More fields... | source.md:244 | unmapped (best ratio 0.44) |
| INF-044 | / MR-18 source failure never blocks seed / 3.1 item 6 / `coord_watch/changes.py`, `observation.py... | source.md:270 | matched Task 4 (containment, 0.79) |

Postscript: no inferred row was dropped, so `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` were not recomputed.

## Findings

### F1 - Task 5's grace hold breaks the existing single-wake tests

<!-- Source: variant-2-original.md Q1 (base, with the constants-pin sub-point dropped); variant-1-original.md A1 (tie to Task 1's protected test); invariant-probe.md INV-011 (class names, Task 5 only); consensus M-B1; refactor-plan.md change 1 -->

- **id**: F1
- **source ids**: Q1 (variant 2), A1 (variant 1), INV-011 (probe, in part)
- **grade**: Blocking (Decision)
- **claim**: Task 5 says a row first seen with the class "working" (or the stand-in class "waiting") joins the baseline silently, with no wake. The existing single-wake tests use exactly those classes and expect a wake. Task 5 requires `tests/engine/test_quiet_tick.py:300` to "pass unchanged". Task 1 requires the process-check test at `:342` to keep passing, and that test needs a new working worker to produce exactly one send (the tie A1 found between Task 5 and the test Task 1 protects). The final gate runs both. After Task 5 they must fail, and so must `:199`, `:216`, `:232` and `tests/coord_watch/test_changes.py:84` and `:102`.
- **evidence**:
  - `tests/engine/test_quiet_tick.py:37-39`
  - `tests/engine/test_quiet_tick.py:199-241`
  - `tests/engine/test_quiet_tick.py:300-314`
  - `tests/engine/test_quiet_tick.py:303-313`
  - `tests/engine/test_quiet_tick.py:342-353`
  - `tests/engine/test_quiet_tick.py:342-348`
  - `tests/engine/test_quiet_tick.py:38`
  - `tests/engine/test_quiet_tick.py:36-39`
  - `tests/coord_watch/test_changes.py:38`
  - `tests/coord_watch/test_changes.py:84-124`
  - `plan:106-118` and `plan:117` (Task 5), `plan:43` (Task 1), `plan:100-102`
  - `source.md:193`, `source.md:88`
  - `tests/engine/fake_modules.py:310-321`
  - `src/superclaude/cli/sweep/models.py:117-126` (`CLASSES`; the probe found all three wake-now class names there)
- **why it matters**: Task 5 cannot meet its own acceptance criteria. An executor will either weaken the grace rule or edit the single-wake and no-model-process tests (the REQ-1347002 tests) with no rule for how. The required test run cannot pass with both instructions followed.
- **fix**: In Task 5 only:
  1. List each existing test whose fixture or expectation changes.
  2. Move the single-wake and process-allowlist fixtures (`NEW_ROW`, the `d3` row of `:300`, and `row()` in `test_changes.py`) to a wake-now class, or assert the hold. The fixtures use the class strings "working", "waiting" and "idle". "working" and "idle" are real classes in `CLASSES` (`models.py:121`, `:123`) but are not wake-now classes, and "waiting" is not in `CLASSES` at all (the stand-in passes strings through), so move the fixtures to the exact wake-now names "waiting on a person", "finished" or "stalled (proved)". <!-- corrected by the evidence validator: an earlier draft said "working" and "idle" were not in `CLASSES` -->.
  3. Replace "pass unchanged" for `:300` and `:342` with "pass after the fixture moves to a wake-now class, still asserting one send and no model process".
  4. Preserve the decision-silence assertions, and add an explicit test that a new working worker remains silent.
  5. Do not edit Task 1's line: Task 1 runs in Phase 1, before Task 5 (Phase 3, which depends on Task 4). Its line says "still pass", and at Task 1 time those tests pass with today's fixtures, so the fixture moves belong only to Task 5.

### F2 - The gh paging design contradicts itself between Tasks 10 and 11

<!-- Source: variant-1-original.md A2 (Medium there, regraded to Blocking (Decision) by both advocates in Round 2; diff id C-002); round2-advocate-1.md D1; round2-advocate-2.md E1; invariant-probe.md INV-009, INV-010, INV-013; consensus M-B2; refactor-plan.md change 2 -->

- **id**: F2
- **source ids**: A2 / C-002 (variant 1), INV-009, INV-010, INV-013 (probe)
- **grade**: Blocking (Decision)
- **claim**: Task 10 permits exactly one fixed pull-request listing command (`gh pr list`) with `--limit 100` and no page selector, and rejects every extra flag. Task 11 nevertheless requires "at most 3 pages of 100" and tests for reordered and missing pages. The plan gives no allowed way to ask for a second page, and `gh pr list` has no page flag. The flaw is inherited from the spec (`source.md:119-121` repeats it), so it is a design defect, not an implemented regression. The variant 2 card did not raise it.
- **evidence**:
  - `plan:181-184` (Task 10; `plan:181` the template, `plan:184` the rejection criterion)
  - `plan:195-198` (Task 11; `plan:195` the paging rule, `plan:198` the paging tests)
  - `plan:94` (names a "partial-page-never-row_gone case")
  - `src/superclaude/cli/engine/allowlist.py:54-60` (exact token count) and `:55-58` (token-by-token compare at equal length)
  - `source.md:119-121`, `source.md:183`, `source.md:187`
  - `gh pr list --help` was run by both advocates (no network call): its only size flag is `-L, --limit int` and it has no page or cursor flag. No cap is stated, so a limit above 100 is not forbidden by the help.
  - `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/design-spec.md` also holds "3 pages of 100" (search hit, INV-013)
  - Consensus M-B2 and `debate/round2-advocate-2.md` E1 (the exact-limit rule)
- **status of the key fact**: how `gh` behaves above 100 rows is UNVERIFIED. The installed GitHub CLI's paging behaviour was not verified by the variant 1 card either.
- **why it matters**: Task 11's paging tests cannot be satisfied with the one allowed command. A test double that returns "page 2" on a repeat of the same argv would pass `plan:198` while modelling a gh feature that does not exist. A result capped at 100 with no truncation signal reads as "PR 101 is gone", the false `pr_gone` (a wake that says a pull request vanished) that `plan:195` forbids. If gh silently stopped at 100 for `--limit 300`, a 100-row answer would not equal 300 and would read as complete, so PRs 101 and up would be reported `pr_gone`.
- **fix**:
  1. Task 10: one template, `--limit 300` instead of `--limit 100`, one call, no paging.
  2. Task 11: replace "Paging is bounded (at most 3 pages of 100)" with "One call, no paging (gh has no page flag). A result with exactly 300 rows is recorded as unscanned (truncated, unknown coverage), never as pull requests disappearing." Replace the criterion at `plan:198` with "a result of exactly 300 rows gives an unscanned source and no `pr_gone`; reordered rows are not a change; a row missing after a complete read gives `pr_gone`". Rename the "partial-page-never-row_gone" test to "partial read".
  3. Edit `plan:94`, `plan:181`, `plan:195`, `plan:198` and `source.md:119-121`, `source.md:183`, `source.md:187`. Add a note that the plan departs from `source.md:121` ("3 pages of 100") on purpose.
  4. The original `design-spec.md` also holds "3 pages of 100": sync it or add a note that the plan departs from it (INV-013), so the owner-facing spec does not keep the wrong design.
  5. Task 10 owns one recorded read-only check that gh returns more than 100 rows for `--limit 300` (INV-009). Until that check is recorded, the above-100 behaviour stays unverified.
  6. The 300 is one named constant used by both the template and the exact-limit rule (INV-010).

### F3 - Task 11's origin read is not in the sweep's allowed commands

<!-- Source: variant-2-original.md Q3 (base); invariant-probe.md INV-008; consensus M-B3 and M-M3; refactor-plan.md change 3 -->

- **id**: F3
- **source ids**: Q3 (variant 2), INV-008 (probe)
- **grade**: Blocking (Decision)
- **claim**: Task 11 takes the repository name from "the already-allowed `git remote get-url origin` read". That argv is not in the sweep's `ALLOWED_GIT`, and `tests/engine/test_allowlist_sweep.py` pins that list at 4 entries. The sweep's only origin helper, `_origin_repo`, returns a lower-cased owner/name, so a compare to `IronbellyOrg/IronClaude` would never hold and the source would always be recorded as unscanned. (The calibrator noted the plan does not name `_origin_repo`, so "never holds" depends on the helper chosen.) The consensus fix, `_origin_repo` over the allowed `config --show-origin --list -z` read, still leaves the read without a home: `_origin_repo` takes raw config bytes, and the only code that obtains them is `_filter_blocks_status(path, timeout)`, run once per probed worktree path through the private `_git` seam in `probes.py`. The `probes.py` docstring says it is the only module that starts a subprocess, and the static call-site check globs only `asks/`, `sweep/ledger.py` and `coord_watch/`, so a gh or git call in a new `sweep/pr_source.py` is not audited.
- **evidence**:
  - `src/superclaude/cli/sweep/probes.py:99-111` (`ALLOWED_GIT`; INV-008 cites `:99-112`)
  - `src/superclaude/cli/sweep/probes.py:1225-1239` (`_origin_repo`) and `:1242-1255`
  - `src/superclaude/cli/sweep/probes.py:1` (docstring)
  - `tests/engine/test_allowlist_sweep.py:20-24`
  - `src/superclaude/cli/coord_watch/policy.py:66` ("remote get-url origin" is allowed for coord_watch) and `src/superclaude/cli/asks/policy.py:23` (the same for asks); neither is the sweep
  - `plan:195` (Task 11)
  - `src/superclaude/cli/sweep/module.py:268-276` (`checkout = ctx.root`)
  - `tests/engine/test_callsite_static.py:29-31`
- **why it matters**: As written, the pull-request source either never runs or forces an unaudited widening of the sweep's git allowlist that breaks a pinned test.
- **fix**: In Task 11:
  1. Take owner/name from the allowed `config --show-origin --list -z` read through `_origin_repo`, and compare it to `ironbellyorg/ironclaude` (lower case). State that `ALLOWED_GIT` is not widened (it stays at 4).
  2. Add a test that a real `IronbellyOrg/IronClaude` origin URL gives a scanned source and a fork URL gives unscanned. An empty or non-GitHub origin returns None and gives "unscanned", which is the right boundary.
  3. Name where the read runs: the module that already starts the sweep's git processes (`sweep/probes.py`).
  4. Name which path's config is read: `ctx.root` (the probe notes it can differ from each worktree's own).
  5. Extend the static call-site check so a new gh or git call in `sweep/pr_source.py` is audited.

### F4 - Tasks 2 and 8 lack the required "Start state" bullet

<!-- Source: variant-2-original.md Q4 (base; Task 12 split off to F12); round2-advocate-1.md D2; round2-advocate-2.md E4; invariant-probe.md INV-004 (and INV-005 confirmation); consensus M-B4; refactor-plan.md change 4 -->

- **id**: F4
- **source ids**: Q4 (variant 2), INV-004, INV-005 (probe)
- **grade**: Blocking (Missing)
- **claim**: The plan gate (clause (a)) requires a `- Start state:` bullet on any task that adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start. The only legal "none" forms are `none, reads no runtime id at start: <file:line>` and `none, launch path unchanged: <file:line>`, and any other "none" text is a STOP `E-GATE` (a failed gate deletes the plan). Task 2 changes how `superclaude engine tick` treats the launching terminal's Orca runtime ids, and Task 8 changes `engine status` output. Neither has the bullet (the plan has it only at `plan:173` (Task 9) and `plan:241` (Task 13)). For Task 2 neither "none" form would be true: a hand tick in an Orca terminal and a cron tick launch differently. Task 12 is handled in F12.
- **evidence**:
  - `gate:32` and `gate:47` (the gate clause; a failed gate deletes the plan)
  - `plan:46-59` (Task 2; `plan:50` says a hand tick inside an Orca terminal and a cron tick launch differently)
  - `plan:151-159` (Task 8)
  - `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:19-20` (a non-"none" bullet copies a `## Launch contexts` row and owns an evidence file `./artifacts/t<N>-lc<n>.(log|md)`)
  - `source.md:140-143` and `source.md:169-170` (the LC4, LC8 and LC9 cutover checks; `source.md` has no `## Launch contexts` block and no `LC-n` rows)
  - `src/superclaude/cli/engine/cli.py:181` (`status_command` def line; INV-005 confirmed the opt-out text below would be true for Task 8. The plan has no Start state bullet in Task 8 today: that text is this finding's proposed fix, not current plan text)
  - `src/superclaude/cli/engine/worker.py:384-429` and `src/superclaude/cli/engine/workspace.py:57`, `:123-143` (Task 2's premise: `_worker_env` does not drop the Orca identity)
- **calibration note**: firm for Task 8, softer for Task 2 (whether an environment change counts as changing a CLI command is arguable). Both advocates still graded both Blocking (Missing).
- **why it matters**: The plan fails its own gate (STOP `E-GATE`). Task 2's whole point is a launch-context difference (a hand tick in an Orca terminal against cron), and nothing pins it.
- **fix**:
  1. Task 2: add `- Start state:` for a hand tick from an Orca terminal with both identity variables (`ORCA_AGENT_SESSION_ID` and `ORCA_TERMINAL_HANDLE`) set, ending with the worker environment lacking both (`test_root_tick_drops_orca_identity`).
  2. Task 8: add `- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:181`. This matches the gate's opt-out character for character, and the claim is true because Task 8 changes printed output only (INV-005, ADDRESSED).
  3. INV-004: because `source.md` has no Launch contexts block, Task 2's bullet cannot copy a row. The fix must say which launch-context evidence the bullet cites. Do not write an `LC-` id on a plan line that has no matching row, which would trip gate clauses (b) and (d) ("no `LC-` id on any other plan line").
  4. Scope: Tasks 3-7, 10, 11 and 14 need no bullet; adding opt-outs there would add false statements. The reading of clause (a) behind this is recorded once in F14.

### F5 - Task 5's class rule would silence `pr:` and `inbox:` rows

<!-- Source: invariant-probe.md INV-001 (HIGH); not debated, verified by the orchestrator against plan:109, :195, :210 and changes.py:286-295, observation.py:154-170; refactor-plan.md change 5 and Risk Summary -->

- **id**: F5
- **source ids**: INV-001 (probe)
- **grade**: Blocking (Decision)
- **claim**: The consensus fix for F1 treats the grace-hold class rule as a rule about Orca worker rows only. Task 5 words it for any row with no baseline record ("first seen in any other class: join the baseline silently"). Task 11 later feeds `pr:<n>` rows, and Task 12 feeds `inbox:` rows, through the same `detect` loop, where every row must carry a class string. A `pr:` row whose class is not one of the three wake-now names would join silently, and `pr_new` would never fire. A `pr_new` test built with the default fixture class (`cls="working"`, `tests/coord_watch/test_changes.py:38`) would fail. The consensus fixes the fixtures but adds no line that exempts `pr:` and `inbox:` rows from the Task 5 class rule.
- **evidence**:
  - `plan:109` (Task 5 class rule), `plan:195` (Task 11), `plan:210` (Task 12)
  - `src/superclaude/cli/coord_watch/changes.py:286-295` (one `prev is None` branch for all rows)
  - `src/superclaude/cli/coord_watch/observation.py:154-170` (`_parse_row` requires `class` on every row)
  - `tests/coord_watch/test_changes.py:38`
  - Consensus M-B1
- **status**: found by the invariant probe (severity HIGH, status UNADDRESSED) and verified by the orchestrator reading `plan:109`, `plan:195`, `plan:210` and the two code ranges. It was not debated, so a later review may regrade it. The probe said it would be a new Blocking (Decision) if the plan text is taken literally.
- **why it matters**: `pr_new` and `inbox_new` would never fire unless those rows carry a wake-now class or are exempted, so the pull-request and inbox sources would go green on a dead feature.
- **fix**: Exempt the `pr:` and `inbox:` prefixes from the Task 5 class rule, and add a `pr_new` test with the default fixture class.

### F6 - Where the held record is stored, and rows that join silently

<!-- Source: variant-2-original.md Q2 (Blocking in the base, regraded to Medium with the narrowed mechanism); calibration finding_checks Q2; round2-advocate-2.md E5; invariant-probe.md INV-002; consensus M-M1; refactor-plan.md change 6 and 21 -->

- **id**: F6
- **source ids**: Q2 (variant 2, regraded), INV-002 (probe)
- **grade**: Medium
- **claim**: The spec puts the held record (a row held for 600 s because its class could not be determined) in the baseline only, "like the frozen ask row". The frozen ask row is written to both baseline and snapshot. `_accept` replaces the baseline with the slot snapshot, so an accepted wake can drop a held record. The narrowed mechanism (read, not run): the record is lost only when the hold is first written in the same tick as an accepted wake, or while a send slot retries. The row is then held again with a new `held_at`, so the delay is one hold period per hit, not forever. The same loss applies (INV-002) to rows that Task 4 lets "join the baseline silently" when a late source (the Task 11 pull-request source) first reads complete: if that join is written to the baseline only, `_accept` replaces the baseline with the slot snapshot, the rows vanish, and the per-source marker (`DetectorState.sources`, which `_accept` does not touch) still says the source already joined. Next tick every pull request is a `pr_new`, the 100+ line wake the plan exists to stop. Task 5 does not say where the record goes, and its 599/600 test covers no accepted send in between.
- **evidence**:
  - `source.md:99` (held row "not in snapshot, like the frozen ask row"), `source.md:224` (I6: "a held row announces at 600 s at the latest")
  - `src/superclaude/cli/coord_watch/changes.py:286-294` (the frozen ask row goes into both), `:290-291` and `:306-308` (existing pattern stores both baseline and snapshot)
  - `src/superclaude/cli/coord_watch/changes.py:246-247` (`detect` starts the snapshot as a copy of the baseline; the calibrator's reading)
  - `src/superclaude/cli/coord_watch/pending.py:163-175` (`_accept` sets baseline = slot snapshot; INV-002 cites `:163-180`) and `:349-358`
  - `plan:111-113` (Task 5), `plan:91` (Task 4)
  - Label: the variant 2 advocate's narrowed reading of `changes.py:246-247` and `pending.py:349-358` came from its Round 1 reading and was not reopened in Round 2. Whether the executor writes late-source rows to the snapshot was not verified (static probe).
- **why it matters**: With the held record kept in the baseline only, the hold can be delayed once per hit, and the late-source join can trigger a flood wake. The original acceptance test (a row held at t=0, another row's wake accepted at t=300, the held row still announcing at t=600) would not fail against the spec as written, because a record persisted at t=0 is still in the snapshot at t=300 (calibrator).
- **fix**: In Task 5:
  1. Write the held record into both baseline and snapshot, and keep it through `_combined_snapshot`.
  2. Replace the acceptance test with two cases: (a) the hold is first written in the same tick as an accepted wake; (b) the hold is written while a send slot retries. In both, the held record must survive and the held row must still announce `new_row` at t=600 (the target of the original test).
  3. Extend the same rule, with a test, to rows that join silently when a late source first reads complete (INV-002).

### F7 - Red and green runs are not recorded for the new tests

<!-- Source: variant-2-original.md Q5 (base, Task 10 sub-point dropped); round2-advocate-1.md D3; invariant-probe.md INV-012; consensus M-M2; refactor-plan.md change 7 -->

- **id**: F7
- **source ids**: Q5 (variant 2), INV-012 (probe)
- **grade**: Medium
- **claim**: The spec says the plan records both the failing and the passing run of each new test. Only Task 1 keeps a record (`./artifacts/t1-mutation.md`). Tasks 2, 3, 5 and 15 state the fail-first criterion but keep no record (Task 15's criterion is at `plan:271`; an earlier draft wrongly said it had none). Tasks 4, 6, 7, 8, 9, 10, 11 and 12 have neither. Tasks 13 and 14 also add new pinned assertions (`_WC16_SENTENCES` for the WC-16 contract wording, and runbook asserts) that must fail before the edit: Task 14 states the criterion but keeps no record, and Task 13 states nothing. Counter-evidence that keeps this at Medium: a plan-wide rule at `plan:24` says every new test is shown to fail first, recorded in the task's artifact file, so the gap is that no task's acceptance line checks it.
- **evidence**:
  - `source.md:177` ("the plan records both runs")
  - `plan:24` (plan-wide rule)
  - `plan:42` (Task 1 artifact), `plan:57`, `plan:80`, `plan:116`, `plan:271` (criterion stated for Tasks 2, 3, 5, 15; no record kept)
  - Neither criterion nor record: `plan:94` (Task 4), `plan:131` (6), `plan:145` (7), `plan:158` (8), `plan:170` (9), `plan:184` (10), `plan:198` (11), `plan:215-217` (12)
  - `plan:237` (Task 13), `plan:254` (Task 14)
- **why it matters**: A test that never failed proves nothing, and the record the spec asks for is never made.
- **fix**: Add to Tasks 2-12 and 15, and also to Tasks 13 and 14 (INV-012: the list was two tasks short): "each new test fails before the change and passes after; both runs (or the mutation, for tests of behaviour that already exists) recorded in `./artifacts/t<N>-red-green.md`". The earlier Q5 sub-point that Task 10's rejection tests "pass before" the change is dropped: no `check_gh` exists today, so they fail.

### F8 - No named check guards the gh call in the sweep

<!-- Source: variant-2-original.md Q6 (base); consensus M-M3; refactor-plan.md change 8 -->

- **id**: F8
- **source ids**: Q6 (variant 2)
- **grade**: Medium
- **claim**: Task 10 teaches `engine/allowlist.py` and expects `ArgvRejected`. The sweep, however, runs its children through the matchers in `probes.py`, which raise `ValueError`, and Task 11 never names the runner or check that guards the gh call inside the sweep. The spec rejects a sweep-local runner outside the engine contract.
- **evidence**:
  - `src/superclaude/cli/engine/allowlist.py:6-7` (the docstring says the sweep keeps its own matchers in probes)
  - `src/superclaude/cli/sweep/probes.py:312-330`
  - `tests/engine/test_allowlist_sweep.py:1-5`
  - `plan:181-184`
- **why it matters**: `pr_source` could start gh with no audited check, and the call-site tests may not catch it.
- **fix**: In Task 11, name the check `pr_source` calls before it starts gh (`Allowlist.check_gh` with the Task 10 Policy). Add a test that a rejected argv starts no process.

### F9 - Task 9 may start an unisolated Orca runner (read, not run)

<!-- Source: variant-2-original.md Q7 (base); invariant-probe.md INV-006; consensus M-M4; refactor-plan.md changes 9 and 21 -->

- **id**: F9
- **source ids**: Q7 (variant 2), INV-006 (probe, severity LOW there, carried at Medium by the plan)
- **grade**: Medium
- **claim**: Task 9 reuses the tick's discovery, which runs `orca repo list`. The tick runs that call through `_isolated_orca` (a filtered environment and the worker's folder), so an Orca executable sitting in the workspace is never run. Task 9 does not require the isolated runner, so `engine status --workspace` could start an Orca from the caller's unfiltered PATH and cwd. That also cuts against I3's read-only status. Label: read, not run. The safety point is unverified and left open by the card. Separately (INV-006), once Task 9 calls `discover` through `_isolated_orca(workspace)`, `engine status --workspace` starts a process. Task 9 already carries `- Start state: none, reads no runtime id at start: ...cli.py:173` (`plan:173`), a claim a reviewer checks against the diff, and after the fix the diff starts a process under a filtered launch environment, so the opt-out is arguable. The status tests promise "writes nothing and takes no lock", not "starts no process".
- **evidence**:
  - `src/superclaude/cli/engine/discover.py:118-123` and `:189-212` (the function ends at :212; INV-006's `:189-215` ran past the end of the file)
  - `src/superclaude/cli/engine/workspace.py:117-118` and `:267-270` (INV-006 also cites `:107-120`, `_isolated_orca`)
  - `docs/developer-guide/sweep-engine-runbook.md:100`
  - `plan:167`, `plan:173`
  - `tests/engine/test_cli.py:474-482`
- **why it matters**: A read-only status command could run a planted executable.
- **fix**:
  1. Task 9: call `discover` with `_isolated_orca(workspace)` (or use no Orca source at all), and add a test that a fake `orca` in the cwd or the workspace is never run by `status --workspace`.
  2. Re-check Task 9's `none` Start state opt-out once it starts a process: keep or change it, and say which.

### F10 - Two spec items are delivered by no task

<!-- Source: variant-2-original.md Q9 (base; the Q-D1 row and the I5 second half; cites corrected by calibration citations_failed); round2-advocate-1.md D4; round2-advocate-2.md E3; consensus M-M5; refactor-plan.md changes 10 and 21 -->

- **id**: F10
- **source ids**: Q9 (variant 2, first two of four items)
- **grade**: Medium
- **claim**: (1) The Q-D1 default (a spec question with the default "Record this in the runbook") is delivered by no task: Task 15 lists D-1, the line form, LC4, LC8, LC9 and the live check with no Q-D1 row, and Task 14 has none. (2) The second half of I5 ("the watcher's durable state is never reset to turn health green") is delivered by no task: the only nearby plan line is Task 7's "`watch.json`, which stays absent", and the spec's test section has no row for it either. The plan states the Q-D1 default at `plan:22`. The other two Q9 items are Notes (N1).
- **evidence**:
  - `source.md:239` (the Q-D1 default; corrected from the card's `source.md:217`, which holds the section 8 sentence "each has a test", per the calibrator)
  - `source.md:223` (I5)
  - `source.md:181-194` (spec test section, no row for I5)
  - `plan:22`, `plan:260-268` (Task 15), `plan:266`, `plan:142` (Task 7)
- **why it matters**: Section 8 of the spec says each invariant has a test, and the runbook ends without the Q-D1 record.
- **fix**: Task 7: add a bullet that a `not_seeded` or failed tick never deletes or resets `watch.json` or `fault.json`. Task 15: add a Q-D1 runbook row.

### F11 - Tasks 13 and 15 are not tied to one pull request

<!-- Source: variant-2-original.md Q10 (base); round2-advocate-1.md D5; consensus M-M6; refactor-plan.md change 11 -->

- **id**: F11
- **source ids**: Q10 (variant 2)
- **grade**: Medium
- **claim**: REQ-1347003 needs the WC-16 contract wording (the worker-contract rule about when a decision first became outstanding) in the same pull request as the cutover record (the LC4, LC8 and LC9 rows). Task 13 covers the wording and Task 15 the record, but no acceptance criterion ties them to one pull request, and no `Depends on` joins them. The spec leaves the split "for the plan" and the plan never decides it. One run of `/sc:implement` ends in one pull request by default, which is why this is Medium and not Blocking.
- **evidence**:
  - `source.md:141`, `source.md:213`, `source.md:281`
  - `plan:226` (Task 13), `plan:264` (Task 15), `plan:222-241`, `plan:258-268`
- **why it matters**: If the work is split, REQ-1347003 is silently lost.
- **fix**: Task 15: add "the Task 13 contract edits and these rows ship in the same pull request".

### F12 - Task 12's Start state and the clashes between Tasks 8, 9 and 12 over `engine status`

<!-- Source: variant-2-original.md Q4 (Task 12 part, as regraded in round2-advocate-2.md E4 and E5); invariant-probe.md INV-007; consensus M-B4; refactor-plan.md change 12 -->

- **id**: F12
- **source ids**: Q4 (Task 12 part, variant 2), INV-007 (probe)
- **grade**: Medium
- **claim**: Task 12's blocked branch edits `engine/cli.py` to show a `blocked` line in `engine status`, the same kind of change as Task 8 on one branch only, and it has no Start state bullet (the gate does not read branches, so the bullet may sit beside Task 8's). Tasks 8, 9 and 12 all edit `status_command` and `_status`, and the probe found three collisions left open: (a) `tests/engine/test_cli.py:471` asserts `len(body["modules"]) == 3`, so a `blocked` inbox row added as a fourth module row fails it, while Task 8's acceptance line (`plan:159`) says existing status tests pass unchanged; (b) Task 9's acceptance line (`plan:171`) wants `status --root` JSON "byte-identical to before", yet Task 8 has already added `age_s` to that JSON and Task 12's blocked branch would add a line, so "before" is undefined; (c) Task 12 says `Depends on: Task 10, Task 11` only (`plan:204`), not Tasks 8 or 9, though it edits the same function.
- **evidence**:
  - `plan:202-216` (Task 12), `plan:204`, `plan:212`
  - `plan:155`, `plan:159` (Task 8), `plan:171` (Task 9)
  - `tests/engine/test_cli.py:449-471`
  - `src/superclaude/cli/engine/cli.py:148-170`
  - `gate:32`
- **why it matters**: The acceptance lines of Tasks 8, 9 and 12 cannot all hold at once, and Task 12 can be run before the two tasks that touch the same function.
- **fix**:
  1. Task 12: add a `- Start state:` bullet.
  2. Settle the three collisions in the plan: say how the `test_cli.py:471` assertion changes and make Task 8's "unchanged" line agree; define what "before" means in Task 9's byte-identical line; add Tasks 8 and 9 to Task 12's `Depends on`.

### F13 - `sources` needs a default, and the first tick after the upgrade can silence a new row

<!-- Source: invariant-probe.md INV-003 (accepted by silence in the consensus; not debated); variant-2-original.md Q11 (the same load rule, kept as N2); refactor-plan.md change 13 -->

- **id**: F13
- **source ids**: INV-003 (probe)
- **grade**: Medium
- **claim**: Plan Task 4 says an old `watch.json` without `sources` "still loads with an empty mapping". Two facts follow. (a) `_from_json` returns None when any key of `_TYPES` is missing, so if the executor adds `sources` to `_TYPES` without a default, the live, hand-seeded file is treated as unusable and the watcher goes into the recovery path (a full-state bootstrap) instead of loading. (b) With an empty mapping every existing source counts as "first complete read after the seed", so a genuinely new worker row that appears in the first tick after the upgrade joins silently and is never announced (breaks spec I6, "nothing is lost"). The consensus carries neither a test nor a default-marker rule for this.
- **evidence**:
  - `src/superclaude/cli/coord_watch/state.py:90-104` (`_TYPES`), `:153-174` (`_from_json`), `:60-72` (`with_detector`, `to_json`)
  - `plan:91` (Task 4)
  - `source.md:19` (the live file exists, seeded by a hand tick), `source.md:149` (the `watch.json` state-table row: `DetectorState.sources` added), `source.md:224` (I6)
- **why it matters**: Either the live watcher state is rejected on upgrade, or a real new row is silenced in the first tick.
- **fix**: In Task 4, give `sources` a default so an existing `watch.json` without it loads as valid, and add a test for that. Add a rule and a test that a genuinely new row appearing in the first tick after the upgrade (empty mapping) is still announced, not silenced.

### F14 - Gate clause (a) is a reviewer's judgment, and the plan never states its reading

<!-- Source: invariant-probe.md INV-014 (sufficiency challenge; not debated); consensus "Notes" (Round 2 E4 reading of the gate); refactor-plan.md change 14 -->

- **id**: F14
- **source ids**: INV-014 (probe)
- **grade**: Medium
- **claim**: Applying only the consensus fixes does not show that the plan passes its own gate and acceptance checks. The gate is prose judged by a reviewer (the only files that mention "Start state" are `quality-gates.md` and two workflow templates; there is no script). Clause (a) covers "an automation or its prompt" and "a rule an agent reads at session start". Falsifiers: (1) Tasks 5-7 change what the `[SWEEP-CHANGE]` wake and the new fault notice say, which a strict reviewer can read as the automation's prompt; the consensus statement "Tasks 3-7, 10, 11, 14 need none" is a reading, not a rule. (2) Task 13 adds a coordinator session-start read of `superclaude engine status` yet keeps `none, reads no runtime id at start`, a claim checked against the diff (`plan:233`, `plan:241`). (3) F5, F6 and F12 are conditions under which the acceptance lines of Task 5, Task 11 and Tasks 8, 9 and 12 would fail or go green on a dead feature even with every consensus fix applied.
- **evidence**:
  - `gate:32` (clause (a))
  - `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:19` (a `none` bullet is a claim the reviewer checks against the diff)
  - `plan:233`, `plan:241`, `plan:116`, `plan:198`, `plan:159`, `plan:171`
  - Consensus "Notes" (Round 2 E4 reading of the gate)
  - Not verified (static probe): how a reviewer reads clause (a) for Tasks 5-7.
- **why it matters**: Without a stated reading, the same plan can pass or fail the gate depending on the reviewer.
- **fix**: State the reading of gate clause (a) once in the plan: whether Tasks 5-7 (which change what the wake and fault notice say) count as "an automation or its prompt", and whether Task 13 keeps its `none, reads no runtime id at start` opt-out now that it adds a session-start read.

### N1 - Two small gaps in Tasks 13 and 15 (start-up read and the read-only D-1 run)

<!-- Source: variant-2-original.md Q9 (the last two of four items, split by round2-advocate-1.md D4 and round2-advocate-2.md E3); consensus "Notes and report-level items"; refactor-plan.md change 15 -->

- **id**: N1 (counts as two Notes)
- **source ids**: Q9 (variant 2, items 3 and 4)
- **grade**: Note
- **claim**:
  1. Start-up sentence: `source.md:134` says the start-up read does NOT exclude the `asks` module. Task 13 (`plan:233`) reads `superclaude engine status` once with no module filter, so `asks` is included, but the sentence does not name it. This is a wording gap only. (The calibrator noted `source.md:134` was not cited by the card; the claim holds.)
  2. Read-only D-1 run (D-1, also called P0.8, is a read-only check): `source.md:166` says any agent may run it, read-only, no go needed. The plan hands the live steps L0-L6 to the coordinator (`plan:19`; `plan:17` is only the "## Constraints" heading, an earlier draft cited it) and Task 15 defaults the D-1 row to "not run" unless evidence exists. This is a recorded scope choice, not a defect.
- **evidence**: `source.md:134`, `source.md:166`, `plan:233`, `plan:266`, `plan:19`
- **why it matters**: The first leaves a spec rule unstated in the contract text. The second leaves a check the spec allows any agent to run unrecorded.
- **fix**: Task 13: the start-up sentence names sweep, coord_watch and asks. Task 15: run the read-only D-1 sequence and record its output.

### N2 - Task 4's rollback sentence is garbled

<!-- Source: variant-2-original.md Q11 (base); consensus "Notes and report-level items"; refactor-plan.md change 16 -->

- **id**: N2
- **source ids**: Q11 (variant 2)
- **grade**: Note
- **claim**: Task 4's sentence "a file written by the new code is rejected cleanly by nothing older than this change" is garbled. The real risk is that `_from_json` requires every `_TYPES` key, so adding `sources` to `_TYPES` without a default would make the live hand-seeded `watch.json` invalid and silence the watcher. Task 4's "loads with an empty mapping" bullet does guard this (see F13 for the gap in that guard).
- **evidence**: `src/superclaude/cli/coord_watch/state.py:153-174`, `plan:91`
- **why it matters**: The wording hides the actual upgrade and rollback rule.
- **fix**: Reword to: "an existing `watch.json` without `sources` loads as valid; the previous frozen build still loads a file that has `sources`".

### N3 - Three regressions no task guards against

<!-- Source: variant-2-original.md Q12 (base; the events/ point marked speculative per calibration finding_checks Q12); consensus "Notes and report-level items"; refactor-plan.md change 17 -->

- **id**: N3
- **source ids**: Q12 (variant 2)
- **grade**: Note
- **claim**: (1) The gh call runs inside the sweep's 100 s timeout, and the sweep already used 81 to 92 s of its 90 s budget on this host. (The card wrote "gh pages"; F2 replaces paging with one call, so this now concerns that one call.) (2) The new `events/` subfolder sits in the watcher state folder, which tests iterate with `read_bytes`. This point is speculative: the `read_bytes` helper at `test_quiet_tick.py:244-253` runs after a seed-only tick that creates no `events/` folder (calibrator: "supported with a stretch"). (3) `runbook:102` says "--module sweep stays", which may contradict the stage-two line form Task 15 records, and Task 14 reads only `:96` and `:100`.
- **evidence**:
  - `src/superclaude/cli/sweep/module.py:392-393`
  - `docs/developer-guide/sweep-engine-runbook.md:25`, `docs/developer-guide/sweep-engine-runbook.md:102` (`runbook:102` above)
  - `tests/engine/test_quiet_tick.py:244-253`
- **why it matters**: Each can fail quietly after merge.
- **fix**: Task 11: add a test that the sweep with a slow gh source still finishes inside its budget. Task 6: keep `events/` out of folder-equality helpers, or test it. Task 14: also read and fix `runbook:102`.

### N4 - Four loose ends from the invariant probe

<!-- Source: invariant-probe.md INV-010, INV-011, INV-012, INV-013 (all severity LOW); refactor-plan.md change 18 -->

- **id**: N4 (counts as four Notes)
- **source ids**: INV-010, INV-011, INV-012, INV-013 (probe)
- **grade**: Note
- **claim**:
  1. INV-010 (count divergence): after the F2 fix, the literal 300 would appear in three places (the Task 10 template and its accept/reject tests, the Task 11 "exactly 300 rows" rule and its test). This is a risk of the fix, not of today's plan (today's template says 100 at `plan:181`, and neither `plan:195` nor `plan:198` has a 300 rule). If one is edited later, the exact-limit test still passes while truncation goes undetected (a 100 template with a 300 check, or the reverse). Also, a repository with exactly 300 open pull requests is a legitimate complete read and would be recorded unscanned forever; the consensus does not say that is accepted. Evidence: consensus M-B2 and the F2 fix text above (no plan line holds this yet). Fix: one named constant (applied in F2); state in Task 11 whether the 300-PR case is accepted.
  2. INV-011 (guard conditions): the fixture moves in F1 belong only to Task 5, because Task 1 (Phase 1) runs before Task 5 (Phase 3) and at Task 1 time the tests pass with today's fixtures. The stand-in passes the fixtures' class strings through verbatim, and none of "waiting", "working", "idle" is a wake-now class ("working" and "idle" are in `CLASSES` at `models.py:121`, `:123`; "waiting" is not), so "move to a wake-now class" must use the exact names "waiting on a person", "finished" or "stalled (proved)" (all three are in `CLASSES`, `src/superclaude/cli/sweep/models.py:117-126`). Evidence: `plan:43`, `plan:100-102`, `plan:117`, `tests/engine/test_quiet_tick.py:36-39`, `tests/engine/fake_modules.py:310-321`. Fix: applied in F1.
  3. INV-012 (count divergence): the red/green list in the consensus was two tasks short. Tasks 13 and 14 also add new pinned assertions that must fail before the edit. Task 14 states it (`plan:254`) but keeps no record, and Task 13 states nothing. `source.md:177` says each new test has both runs recorded. Evidence: `plan:237`, `plan:254`, `source.md:177`. Fix: applied in F7.
  4. INV-013 (state variables): the edit to `source.md:119-121`, `:183`, `:187` (F2) makes the package copy disagree with the original `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/design-spec.md`, which also holds "3 pages of 100" (found by search). The consensus names neither a sync nor a note that the plan departs from the original. Fix: applied in F2.
- **why it matters**: Each is a small way for a fix in F1, F2 or F7 to be applied only in part or to drift later.
- **fix**: See each item above; items 2 to 4 are already applied in F1, F7 and F2.

## Report coverage notes

<!-- Source: variant-2-original.md Q8 (base, moved out of the plan findings); round2-advocate-1.md D4; round2-advocate-2.md E2; consensus "Notes and report-level items"; refactor-plan.md change 19 -->

### Coverage matrix is built over an incomplete row set (was Q8)

- **grade**: Medium as a report coverage note. It is not a plan finding and is not counted in the verdict or in the counts below. Both advocates conceded that the spans the card lists are delivered by tasks (wire cap in Task 6, guide and runbook in Task 14, status in Task 8), so no plan task is missing. The defect is in the review run's own matrix.
- **claim**: The coverage matrix leaves out requirement-bearing spans: the 3.3 wire-cap design (`source.md:105`), the guide and runbook corrections (`source.md:140`), the single-writer rule (`source.md:157`), live steps L0 to L6 (`source.md:165-171`), every section 6 test row except `:183` and `:187` (`source.md:181-196`), and invariants I1 to I4 and I6 (`source.md:219-222`, `:224`). The matrix also cites REQ-1347003 and REQ-1347004 at the design bullets `source.md:141` and `:142` instead of the criteria lines `source.md:281` and `:282`. So `coverage_pct_union` (0.6875, which equals 33 of 48 rows) is measured over an incomplete row set and does not show the true coverage.
- **evidence**:
  - `source.md:105`, `source.md:140`, `source.md:141-142`, `source.md:219-225`, `source.md:279-282`
  - `.dev/reflect/pre-designSpec-20261221200802/artifacts/coverage-matrix.json` (`coverage_pct_union` 0.6875 at line 5; REQ-1347003 at line 28, REQ-1347004 at line 38)
- **fix**: Re-run the inferred extraction over sections 3.3, 4, 5, 6 and 8 of the spec, and cite `source.md:281` and `source.md:282` for the two REQ rows. No plan change.

## Counts

<!-- Source: refactor-plan.md change 22; grades as set in the blocks above -->

```yaml
finding_counts: {blocking: 5, medium: 9, note: 8}
```

- blocking 5: F1, F2, F3, F5 (Blocking (Decision)) and F4 (Blocking (Missing)).
- medium 9: F6, F7, F8, F9, F10, F11, F12, F13, F14.
- note 8: N1 counts two (start-up sentence, read-only D-1 run), N2 one, N3 one, N4 four (INV-010, INV-011, INV-012, INV-013).
- Not counted: the report coverage note above (it is a note on the review run, not on the plan).

## Invariants

<!-- Source: invariant-probe.md (INV-001..INV-014, Summary section); refactor-plan.md Overview and changes 5-6, 9, 12-14, 18 -->

The probe ran statically (only `sed` and `rg` reads); runtime claims in it are UNVERIFIED. It reported 14 findings (HIGH 1, MEDIUM 7, LOW 6; INV-005 is a confirmation, not a defect), with 1 ADDRESSED and 13 UNADDRESSED.

| Probe id | Probe severity | Disposition in this verdict |
|---|---|---|
| INV-001 | HIGH | Resolved by FIX F5 (new Blocking (Decision) finding) |
| INV-002 | MEDIUM | Recorded as a finding, folded into F6 |
| INV-003 | MEDIUM | Recorded as a finding: F13 |
| INV-004 | MEDIUM | Recorded as a finding, added to F4 |
| INV-005 | LOW | Confirmation: the Task 8 Start state text `none, launch path unchanged: src/superclaude/cli/engine/cli.py:181` matches the gate and is true (ADDRESSED); used in F4 |
| INV-006 | LOW | Recorded as a finding, folded into F9 (carried at Medium by the plan) |
| INV-007 | MEDIUM | Recorded as a finding: F12 |
| INV-008 | MEDIUM | Recorded as a finding, folded into F3 |
| INV-009 | MEDIUM | Recorded as a finding, folded into F2 |
| INV-010 | LOW | Note (N4); the fix is applied in F2 |
| INV-011 | LOW | Note (N4); the fix is applied in F1 |
| INV-012 | LOW | Note (N4); the fix is applied in F7 |
| INV-013 | LOW | Note (N4); the fix is applied in F2 |
| INV-014 | MEDIUM | Recorded as a finding: F14 |

Not verified by the probe (static run): how `gh` behaves above 100 rows (F2); whether the executor writes late-source rows to the snapshot (F6); how a reviewer reads gate clause (a) for Tasks 5-7 (F14).

The probe's verdict note: FAIL holds, and none of the probe findings reverses it.


## Grounding Gaps

The evidence validator dropped these 6 cites. Each was corrected or removed in the findings above; none changed a grade.

| Finding | Dropped cite | Original claim | What the lines say |
|---|---|---|---|
| F7 | `plan:268` | Task 15 has neither a fail-first criterion nor a record | Task 15's own criterion is at `plan:271`; the cite was attached to a false claim. Task 15 moved to the "criterion stated, no record" group |
| F13 | `source.md:149` | Shown as evidence that the live `watch.json` was seeded by a hand tick | The line is the state-table row for `DetectorState.sources`; the seeded file is at `source.md:19`. Cite kept only for what it says |
| N4 (INV-010) | `plan:181` | The literal 300 appears in the Task 10 template | The template says 100; the 300 exists only in the proposed F2 fix |
| N4 (INV-010) | `plan:195` | A Task 11 "exactly 300 rows" rule exists | Task 11 says "at most 3 pages of 100" |
| N4 (INV-010) | `plan:198` | A test of the exact-limit rule exists | The criterion asks for paging tests with reordered and missing pages |
| N4 (INV-011) | `src/superclaude/cli/sweep/models.py:117-126` | The fixture class strings "working" and "idle" are not in `CLASSES` | "working" and "idle" are in `CLASSES` (`models.py:121`, `:123`); only "waiting" is not. The cite is right for the three wake-now names; the sentence was corrected |

Corrected, not dropped (line off or wrong qualifier): F4 `source.md:141`/`:169` ("only" LC4/LC8/LC9 checks; range is `source.md:140-143` and `:169-170`), F3 `policy.py:66` (the asks half is at `src/superclaude/cli/asks/policy.py:23`), N1 `plan:17` (the content is at `plan:19`), F9 `discover.py:189-215` (the function ends at `:212`), INV-005 (the Task 8 bullet text is the proposed fix, not current plan text).


## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 244` = 0.01

The three `[INFERRED]` items: [INFERRED] how `gh pr list --limit 300` behaves above 100 rows (F2; only `--help` was read, nothing was run); [INFERRED] whether `engine status --workspace` could run a planted `orca` (F9, a read of the default runner, not a run); [INFERRED] Task 4's count of 33 tests that call `detect` (reviewer 2 counted 41 test functions and did not establish how many call it).


## Recommendations

### Recommendation R-001: Repair the five blocking findings, then re-review

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md` (and the package copy `source.md` for the paging lines)
- **Change:** Apply the fixes of F1 to F5 on a copy: Task 5 fixture and "pass unchanged" wording and the class rule exemption for `pr:` and `inbox:` rows; Task 10 and Task 11 paging design (one template, higher limit, exact-limit means unscanned); Task 11 origin read through `_origin_repo`; Start state bullets for Tasks 2 and 8.
- **Verifier:** the workflow gate checks of `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` pass, and `/sc:reflect --mode pre` on the repaired plan reports `finding_counts.blocking == 0`.
- **Linked deviation(s):** none (UC-1 findings F1 to F5)
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass

- **File:** the same plan file
- **Change:** Apply F6 to F14 (held-record placement, red and green records, named check for the gh call, isolated Orca runner for `status --workspace`, undelivered spec items, one pull request for Tasks 13 and 15, Task 12 Start state, the `sources` default, the reading of gate clause (a)).
- **Verifier:** one final review of the repaired plan lists no Blocking finding and the Medium findings it still lists are only new ones.
- **Linked deviation(s):** none
- **Priority:** P1

### Recommendation R-003: Re-run the inferred extraction for the coverage matrix

- **File:** `.dev/reflect/pre-designSpec-20261221200802/artifacts/coverage-matrix.json`
- **Change:** Re-extract over sections 3.3, 4, 5, 6 and 8 of the spec and cite `source.md:281` and `:282` for REQ-1347003 and REQ-1347004.
- **Verifier:** `coverage_pct_union` is recomputed over the larger row set and the two REQ rows cite the criteria lines.
- **Linked deviation(s):** none
- **Priority:** P2


## Process notes

- Wave 0 to 2: Tier 1 card calibrated at 0.69; rule 4 escalated to Tier 2 (parsed-sparse coverage).
- Wave 3: reviewer 1 (haiku class, 2 findings) and reviewer 2 (opus class, 12 findings); both calibrated blind by sonnet-class calibrators (38 and 15 citations checked; reviewer 2 had two off-by-line cites in Q9).
- Wave 4: `sc-adversarial-protocol` Mode A at standard depth: diff analysis (21 diff points), Round 1 and Round 2 advocates, a forced round for the surface level (it had zero coverage), a Round 2.5 invariant probe (14 findings, 1 HIGH, resolved as F5), hybrid scoring validated by `validate_scoring.py`, merge by the merge-executor (22 changes applied, 6 rejected). One diff point stayed unresolved: A-006. Artifacts: `adversarial/adversarial/`.
- Wave 5: input drift guard clean; the evidence validator ran as two partitions (99 and 101 cites) plus a mechanical check of the 44 inferred rows; 6 cites dropped and fixed in place.
- Memory: `docs/memory/reflect/deviation-patterns-issue-1347-2.md` written; `.superclaude/memory/reflect/last-pass-issue-1347-2.md` written (gitignored).
- Not run: no live execution of any plan step, no tests, no `gh` call. Findings that rest on runtime behaviour are labelled "read, not run".
