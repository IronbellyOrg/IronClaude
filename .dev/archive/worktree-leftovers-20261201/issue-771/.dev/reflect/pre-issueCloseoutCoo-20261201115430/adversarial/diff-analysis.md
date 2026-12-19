# Diff Analysis: reviewer-card Comparison (plan review of TASK-WF-issueCloseoutCoo-20261201-114645)

## Metadata
- Generated: 2026-12-01T12:10:00Z
- Variants compared: 3 (variant-1-original.md = reviewer 1, analyzer/sonnet, ids A-n; variant-2-original.md = reviewer 2, qa/haiku, ids R2-n; variant-3-original.md = reviewer 3, refactorer/opus, ids R3-n)
- Input warning: the three inputs are YAML cards, not markdown; copied unchanged as `variant-N-original.md` (Mode A naming).
- Focus: correctness, coverage, deviation-classification
- Total differences found: 30
- Categories: structural (3), content (20), contradictions (5), unique (13), shared assumptions (2 promoted)
- Orchestrator pre-checks (Read/Grep on disk, before the debate): plan lines 35, 36, 39, 105-111, 129-130; source.md lines 33-34, 42, 61-64, 83-98, 105; WORKER-CONTRACT.md lines 353-359; worktrees.md lines 17, 21, 26, 36, 40, 49, 74-75; HOW-WE-WORK.md lines 304, 365. No card citation used below was found pointing at the wrong text.

## Structural Differences

| # | Area | Variant 1 (analyzer) | Variant 2 (qa) | Variant 3 (refactorer) | Severity |
|---|------|------|------|------|----------|
| S-001 | Verdict | PASS | FAIL | FAIL | High |
| S-002 | Grade distribution | 0 Blocking, 5 Medium, 3 Note | 6 Blocking, 1 Medium, 0 Note | 1 Blocking, 3 Medium, 5 Note | High |
| S-003 | Scope of checks_run | contract, spec, existing tests that read the duties text | phrase dictionary vs Task 1, Task 8 phrases, budgets, section 5/6 audit | every edit anchor, every phrase and every mutation vs phrase lists, other copies and consumers | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Task 7 mutation "asks while pinned" (`asks nothing until it is fixed` to `asks anyway`) is not caught by any Task 6 phrase or ordering marker | silent | R2-1 Blocking (Decision) | R3-1 Blocking (Decision) | High |
| C-002 | Merge check condition (plan:36) admits only a run-note number; the `result.done` fallback sits in the Notice sub-bullet (plan:35); spec D1.2 (source:34) puts the fallback in the condition | A-1 Medium | R2-4 Blocking (Decision) | silent | Medium |
| C-003 | D2 "the token wins and the coordinator reports the difference" (source:42); plan:36 keeps only "never replaces the token" | A-4 Medium | R2-5 Blocking (Missing) | silent | Medium |
| C-004 | Tests do not pin the Lessons prerequisite; ordering check starts at the question, not at lessons/unpin/list (spec 5 item 4, source:88); notice not in walkthrough groups | silent | R2-2 Blocking (Missing) | silent | High |
| C-005 | Task 3/Task 8 wording "for the coordinator after the person's yes" vs Task 1/D4 step 2: coordinator runs `list` before the question | silent | R2-3 Blocking (Decision) | silent | High |
| C-006 | Spec section 7 "Re-estimate before implementation" (source:105) has no plan step | silent | R2-6 Blocking (Missing) | silent | Medium |
| C-007 | T1 coverage matrix samples 30 quotes, not all requirement spans | silent | R2-7 Medium | silent | Low |
| C-008 | Notice of D1 step 1 depends on `result.md`, renamed to `result.done` right after `complete` (contract:356); no once-only guard | A-2 Medium, spec risk | silent | silent | High |
| C-009 | No sentence for an issue with no grant row (T1 F-1) | A-3 Medium | checks_run: F-1 refuted as a permission gap; clarity only | silent | Medium |
| C-010 | D4 step 4 "reports what it printed" / "prints the script's table" and D3 step 2 "criteria stay in the run note" absent from plan:37/39 | A-5 Medium | silent | silent | Medium |
| C-011 | Not-done send: does "same send" carry the closing data sentence and the claim-status gate | A-6 Note | silent | silent | Low |
| C-012 | Header "never pushes" vs Cleanup runs archive (T1 F-4) | A-7 Note | silent | R3-7 Note | Low |
| C-013 | Guide routing row (HOW-WE-WORK:304) keeps "For a person, never a worker." | silent | silent | R3-2 Medium | Medium |
| C-014 | worktrees.md:49 "passing the person's arguments" and :74 "with the arguments the person typed" untouched by Task 3 ("these five edits and nothing else") | silent | silent | R3-3 Medium | Medium |
| C-015 | Task 4 attaches the coordinator clause to `/sc:worktrees` only; HOW-WE-WORK:365 still gives `/sc:closeout` to the owner; section at 499/500 words | silent | checks_run: budget fits | R3-4 Medium | Medium |
| C-016 | Task 5 edits docs/user-guide/commands.md, not named by the spec (T1 F-2) | silent | silent | R3-5 Note: necessary consumer edit, F-2 refuted | Low |
| C-017 | Ordering check behaviour when a phrase is missing (`str.find` vs `str.index`) | silent | silent | R3-6 Note | Low |
| C-018 | Run note bullet (contract:354) not updated for PR number and marks | silent | silent | R3-8 Note | Low |
| C-019 | Tests appended at file end, spec says "beside" a named test | silent | silent | R3-9 Note | Low |
| C-020 | INF-014 (owner record) unmapped in T1 matrix is a false negative | A-8 Note | checks_run: confirms | checks_run: confirms | Low |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Plan verdict | PASS | FAIL | FAIL | High |
| X-002 | Grade of the missing `result.done` fallback in the Merge check (C-002) | Medium | Blocking | none | Medium |
| X-003 | Grade of the dropped D2 report (C-003) | Medium | Blocking | none | Medium |
| X-004 | T1 F-1 (no grant row) | "Confirmed", Medium | "Refuted ... as an absent permission boundary" | none | Low |
| X-005 | Current word count of the guide section | not stated | 492 (plan value) | 491 own count, 492 plan | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V2 | R2-3 command wording vs list-before-question | High |
| U-002 | V2 | R2-2 lessons prerequisite and full cleanup order not pinned | High |
| U-003 | V2 | R2-6 re-estimate step | Low |
| U-004 | V2 | R2-7 coverage-matrix sampling | Low |
| U-005 | V1 | A-5 archive/retire output not reported | Medium |
| U-006 | V1 | A-6 not-done send path ambiguity | Low |
| U-007 | V1 | A-2 notice timing (from T1 F-3) incl. repeat case when `complete` is refused | High |
| U-008 | V3 | R3-2 guide routing row | Medium |
| U-009 | V3 | R3-3 command "person's arguments" lines | Medium |
| U-010 | V3 | R3-4 closeout route in guide line 365 | Medium |
| U-011 | V3 | R3-6 ordering check on a missing phrase | Low |
| U-012 | V3 | R3-8 run note definition | Low |
| U-013 | V3 | R3-9 test placement | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|-----------|------------------|--------|--------|
| A-001 | `/sc:worktrees list` can be run "for that worktree" (plan:39, source:62). worktrees.md:26 and :36 show `list` takes no `<worktree>` argument and prints every worktree of every repo. No card questions it. | All three accept the Cleanup step order as written | Medium: the plan names an invocation shape the command does not have; reading that worktree's row from the full table is the likely intent | UNSTATED, promoted [SHARED-ASSUMPTION] |
| A-002 | The coordinator has a defined read for "every check of the pull request on its `pull_request:` line is green" (plan:35). The plan and spec name only `branch-landed.sh` (merge state) and `claim-status`; no check-status read is named. | All three accept the Notice sub-bullet as faithful to D1 | Medium: the notice condition has no named read-only step | UNSTATED, promoted [SHARED-ASSUMPTION] |

STATED (not promoted): phrase-only static tests cannot prove live behaviour (plan:24, source:104); the Never bullet's grant-row clause covers closeout (V1 A-3, V2 checks_run).

## Summary
- Total structural differences: 3
- Total content differences: 20
- Total contradictions: 5
- Total unique contributions: 13
- Total shared assumptions surfaced: 4 (UNSTATED: 2, STATED: 2, CONTRADICTED: 0)
- Diff points in the convergence denominator: S 3 + C 20 + X 5 + A 2 = 30
- Highest-severity items: S-001, S-002, C-001, C-004, C-005, C-008, X-001
- Similarity check: differences well above 10%; debate runs.
- Taxonomy tags: L3 (state/guard/boundary) C-001, C-002, C-003, C-004, C-008, C-009, C-017, A-002; L2 C-005, C-006, C-010, C-011, C-013, C-014, C-015, C-016, C-018, A-001, S-001, S-002, X-001 to X-004; L1 C-007, C-012, C-019, C-020, S-003, X-005. All three levels covered.
