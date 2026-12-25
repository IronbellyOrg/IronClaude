# Diff Analysis: spec Comparison

## Metadata
- Generated: 2026-12-25T14:50:00Z
- Variants compared: 3 (V1 = variant-1-opus-architect.md, V2 = variant-2-sonnet-refactorer.md, V3 = variant-3-haiku-qa.md)
- Total differences found: 27
- Categories: structural (2), content (12), contradictions (3), unique (6), shared assumptions (4)

All three agree on: rulings are extra input to the advice and the brief, with the rebuild from the start as today; a replay begins at the saved failed second attempt; no attempt 4 or 5; acceptance needs hidden behaviour checks plus one blind reviewer; code cases only, drawn by a fixed seeded rule; a two-case pilot first; the issue's three pass lines are kept; no GLM 5.4; a freeze by sha256 manifest with verify before the first and after the last scored run.

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|------|----|----|----|----------|
| S-001 | Document organisation | 12 sections, a module layout, tables for models, pass rule and run plan | 7 sections, short decisions each with "rejected", tables for run plan and risks | 6 sections of dense numbered paragraphs, no tables | Medium |
| S-002 | Number and cut of deliverables | 9 (snapshots, cases, counter, sides, score and freeze, goals and checks twice, pilot, run) | 7 (cases and pinning, counter and helper, runner, scorer and freeze, case pack, pilot and freeze, run) | 6 (cases, counter and contract, scoring, execution and freeze, pilot, run) | Medium |

## Content Differences

| # | Topic | V1 Approach | V2 Approach | V3 Approach | Severity |
|---|-------|-------------|-------------|-------------|----------|
| C-001 | Local repair after the third attempt (guard on the attempt's state) | None on either side | None on either side | Today's permitted repair and re-review run when eligible | Medium |
| C-002 | Source of the hidden checks | 2 to 6 hand-written pytest checks per case, using only names from the criteria or the start snapshot; must pass on accepted and fail on failed | The accepted snapshot's own test files, nothing hand-written; must pass on accepted and fail on start | Historical tests as candidates, supplemented where a criterion is unchecked, with a criterion-to-check map | High |
| C-003 | Number of scored pairs and stopping (count boundary) | 12 pairs; a second round of the same 12 only when 8 or 9 are smaller; PASS possible after 12 at 10 or more | 24 planned; stop with FAIL after 12 when fewer than 5 are smaller; PASS needs all 24 | 24 fixed; futility stop only; never an early PASS | High |
| C-004 | Selection rule and package cap | Source and test files changed, accepted snapshot, no batch, no ruling, failed change at most 1,000 added lines; at most 2 per package (21 cases, 20 after the cap) | Source changed, accepted tests exist, no halt, no ruling; at most 2 per package (26, 22 after the cap) | At most 1 per package; count not verified | Medium |
| C-005 | When a pair counts as "B smaller" (guard condition) | B accepted and B below A, whether or not A was accepted | Both accepted and B strictly below A | Both accepted and B strictly below A; other pairs score zero improvement in the median over all 24 | High |
| C-006 | Which files count for "lines added" | Every file the run changed, without `.dev/` | Every changed file, except `.dev/` files not in the case's own list | Every delivered file, tests and documents included; binary cases rejected | Low |
| C-007 | Models per seat | Executor Sonnet 5.6; advisers Opus 5.6 and Haiku 5.5; helper Opus 5.6; reviewer GPT 6.1 Sol; exact ids | Executor `sonnet`; one adviser `opus`; helper `sonnet`; reviewer `opus` | Executor `fable`; advisers `opus` and `haiku`; helper `haiku`; reviewer `opus` | High |
| C-008 | Meaning of "same place" (state of the counter) | Same file and same fault family; counted over reviews 1 and 2 and the repair; run over all past cases as a free table | Same file and same fault family; a pure function; not called by the replay | Fault family within one task and one unbroken tree chain; resets on rebuild; unknown when evidence is missing | Medium |
| C-009 | How the snapshots are kept safe | Compressed archives in the experiment's ignored `private/` folder, made by the coordinator or owner because the guard refuses the command to a worker | Local refs under `refs/superclaude/exp-subtract-first/`, written by the worker | Exports under the experiment folder with a content manifest; no refs | High |
| C-010 | Token line (boundary of what is counted) | Median of the per-pair ratio B/A at most 1.00 over both-accepted pairs; scoring excluded; all four token kinds | B's median no higher than A's over both-accepted pairs; scoring excluded | Same pairs; every call counted, hidden model review included | Medium |
| C-011 | Pilot cases | Draw positions 13 and 14; never scored | Draw positions 13 and 14; never scored | The first two selected cases, which are then also scored in fresh sessions | Medium |
| C-012 | A broken or wrongly served run (state transition of a run) | Repeat once; then B counts as not accepted, A makes the pair "not smaller"; more than 4 in a round pauses | Rerun once; then the pair is excluded from acceptance totals and counts "not smaller"; more than 3 stops and forces a new freeze | An interruption stops the scored batch with FAIL; no selective retry | Medium |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | V3 Position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 | Who may write the snapshot protection | "a worker under the launch guard is refused the command"; the coordinator or owner runs it | "The worker implementing this issue runs it once" (local refs) | The runner's data step makes exports; "Do not write shared repository refs" | High |
| X-002 | Whether a size win needs A accepted | "A's size is used whether or not A was accepted" | "only when both sides are accepted" | "requires both outputs accepted" | High |
| X-003 | When cleanup threatens the pool | Oldest usable case from 2026-12-12, at risk from 2026-12-26; its own pool dates from 2026-12-22 | "The oldest eligible plan folder is dated 2026-12-17, so eligible cases are at risk from about 2026-12-31" | Not dated | Low |

Check of X-003 against `enrichment/case-census.json` (run for this analysis): V1's rule gives 21 cases in 14 packages, 20 after the cap, oldest package 2026-12-22. V2's rule gives 26 in 15 packages, 22 after the cap, oldest 2026-12-17. Both counts are right for their own rule.

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | Tests in an export must import the export's own package, because an installed copy on this machine may already contain the accepted solution (NFR-3) | High |
| U-002 | V1 | Reviewer trial in the pilot: the blind reviewer must grade the accepted and failed snapshots of both pilot cases correctly, or it no longer decides | High |
| U-003 | V1 | The historical advice files and the steps of brief 3 never reach a run (FR-4) | High |
| U-004 | V2 | With the rulings block removed, B's adviser prompt and brief template are byte-equal to A's (FR-8), as a test | High |
| U-005 | V3 | Hash the whole input inventory, so an unlisted added input is also detected; a person confirms each goal before the freeze | Medium |
| U-006 | V3 | Network blocked while old code runs; a boundary must be shown by a failing access attempt before old code runs | Medium |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | All run old tests in an export | The test environment of an old snapshot can be built and run on this machine today | UNSTATED in V3, STATED as unverified in V1 and V2 | Yes |
| A-002 | All record served model and tokens per call | A headless model call route exists that reports the served model id and every token kind (state of each call record) | STATED as unverified in V1 and V2; UNSTATED in V3 | Yes |
| A-003 | All call side A "today's third attempt" | A script that feeds an adviser prompt and a brief to a headless executor behaves like the live parent session of `/sc:implement` closely enough to stand for it | UNSTATED | Yes |
| A-004 | All choose the executor model freely | The result does not depend on which executor model ran the past attempts, which the ledgers mostly record as unknown | UNSTATED (V1 and V2 note the unknown, none weighs it) | Yes |

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-001 | Old test environments build and run | A case that cannot run its tests has no hidden check; the pool can fall below 12 | Open |
| A-002 | The call route reports served model and tokens | Without it the token line cannot be measured and void runs cannot be found | Open |
| A-003 | The scripted side A stands for today's step | If not, the result is about the script, and a PASS or FAIL does not transfer | Open |
| A-004 | Executor choice does not matter | A different executor than history changes acceptance on both sides alike; the comparison holds, the level does not | Open |

## Summary
- Total structural differences: 2
- Total content differences: 12
- Total contradictions: 3
- Total unique contributions: 6
- Total shared assumptions surfaced: 4 (UNSTATED: 2, STATED in part: 2, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, C-005, C-007, C-009, X-001, X-002
- Debate points (denominator for convergence): S 2 + C 12 + X 3 + A 4 = 21
