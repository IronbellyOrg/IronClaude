# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (reviewer 3, refactorer/opus), variant-3-original.md
- Incorporating strengths from: Variant 2 (qa), Variant 1 (analyzer), the Round 2.5 invariant probe and the invariant-response round
- Merged output: merged-verdict.yaml in this folder (the format the caller, sc:reflect Wave 4, reads), not a markdown document
- Planned changes: 1 (transform base into merged-verdict.yaml) with 24 merged findings + a discarded list
- Risk level: Medium (transcription of many findings; every evidence line below was verified on disk by an advocate, the fault-finder or the orchestrator)

Path abbreviations used below (the merged file must spell them out in full, relative to the repo root /home/coder/workspaces/worktrees/IronClaude/issue-771):
- plan = .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md
- spec = .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md
- contract = src/superclaude/core/WORKER-CONTRACT.md
- lp = src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
- cmd = src/superclaude/commands/worktrees.md
- guide = src/superclaude/core/HOW-WE-WORK.md

## Planned Changes

### Change 1: Build merged-verdict.yaml from the base and the debate result
- **Source**: base findings R3-1 to R3-9; V2 R2-1 to R2-7; V1 A-1 to A-8; T1 F-1 to F-6 (context); rounds/r25-faultfinder.md; rounds/r3inv-v*.md
- **Target**: new file merged-verdict.yaml (append-only creation)
- **Rationale**: debate converged at 1.00 (debate-transcript.md); base chosen at tiebreaker level 1 (base-selection.md)
- **Risk**: Medium, transcription only; nothing may be invented

Header fields: merge_method: adversarial; verdict: FAIL (6 Blocking survive); convergence_score: 1.0; base_variant: "variant-3 (reviewer 3, refactorer/opus)"; source_cards: the three absolute card paths under reviewer-cards/.

#### Blocking (6)

| Merged id | Sources | Type | Claim (short) | Evidence | Document to change, affected action | Raised by |
|---|---|---|---|---|---|---|
| M-B1 | R3-1, R2-1 | Decision | Task 7 mutation `asks nothing until it is fixed` to `asks anyway` changes no Task 6 phrase and no ordering marker, so `_pm_problems` returns [] and the parametrized case fails | plan:105, plan:111, plan:129, plan:133, spec:90, plan:39 | PLAN Task 6: add `tells the person and asks nothing until it is fixed` to `cleanup` (fix traced as sufficient, INV-006). Affected: Task 7 acceptance "passes in full"; spec item 4a | V2, V3 (+ all after debate) |
| M-B2 | A-4, R2-5 | Missing | Spec D2 "the token wins and the coordinator reports the difference" is absent; plan keeps only "The person's word that a pull request merged never replaces the token" and says `OPEN` reports nothing | spec:42, plan:36 | PLAN Task 1 Merge check sub-bullet + a Task 6 phrase and a Task 7 mutation. Affected: D2 required behaviour; Task 1 acceptance "states every rule of D1 to D4" (plan:45) | V1, V2 |
| M-B3 | R2-2 | Missing | Tests pin neither the Lessons prerequisite nor the cleanup order lessons, unpin, list, question; the ordering check starts at the question. No phrase pins the notice although the Goal says rule tests fail when any required rule is removed, Task 1 acceptance lists the notice and Task 7 promises one group per section 6 case | spec:88, plan:105, plan:106-111, plan:39, plan:15, plan:45, plan:130 | PLAN Tasks 6 and 7: add a Lessons phrase; extend the ordering check to lessons, unpin, list, question, archive, retire (markers unique in plan:39, INV-016); add the notice phrase and walkthrough group once M-B4's ruling fixes the notice text. Affected: spec section 5 item 4 tests | V2 (+ V1, V3 after debate) |
| M-B4 | A-2, T1 F-3, INV-002, INV-001, INV-003, INV-012, A-002 | Decision (against the SPEC) | The notice keys on result.md, which the coordinator renames right after complete; the plan orders only the number save before the rename, so the notice can be sent zero times on the normal path (checks not yet green or agent not yet idle at that wake), and with no grant row complete never runs and the notice (no once-only mark) repeats at every wake; spec walkthrough requires one notice. In scope today no agent can produce a pull request number until amendment A5 (full-submit refused; full opens no PR; worktree bans pr-submit), so D1 is inert until then; no read for "checks green" is named | plan:35, spec:33, spec:98, spec:111, contract:353, contract:355, contract:356, contract:337, lp:24, lp:27, lp:34, lp:69, lp:74, src/superclaude/cli/issue_pipeline/handoff.py:527, plan:19 | SPEC first (source.md D1 step 1 and section 4 first bullet), by owner ruling, then PLAN Task 1 notice sentence and a Task 6 phrase. The plan copies the spec faithfully and plan:19 forbids adding a rule, so the plan text is not the error. Fix needs: trigger on the saved number (run note, result.done fallback) not on result.md; a notice mark keyed by pull request number; a named read-only checks read (for example `gh pr checks --json`, used by sc-pr-submit); a number save that does not wait for complete; and the owner's answer on whether D1 waits for A5 or names a number source. Affected: owner answer 1 (D1), Task 1 notice rule | V1 (+ fault-finder; all after debate) |
| M-B5 | INV-004 | Missing | Cleanup has a single trigger, "After a closeout", so a pinned worktree or a missing Lessons comment ends cleanup for good; spec walkthrough requires that after the person unpins, the next wake asks the delete question once; Task 7 keeps only the first half of that case | plan:39, spec:61, spec:98, plan:130 | SPEC D4 step 1 (a wake-time re-check and a "cleanup pending" mark in the run note), then PLAN Task 1 Cleanup, Task 6 phrase, Task 7 group. Affected: the walkthrough outcome for a pinned worktree | fault-finder (accepted by V1, V2, V3) |
| M-B6 | INV-005 | Missing | The not-done idle check and its "sends nothing" result are not pinned: `idle-prompt probe` occurs 3 times in the planned block and no phrase holds "sends nothing", so deleting the check passes every phrase test | plan:109, plan:35, plan:37, spec:83, spec:87, plan:130 | PLAN Task 6 `not_done`: add `when either check fails it tells the person and sends nothing`; Task 7: add a deletion mutation. Affected: spec section 5 item 3 ("the worktree-exists and idle checks") | fault-finder (accepted by V1, V2, V3) |

#### Medium (9)

| Merged id | Sources | Claim (short) | Evidence | Recommendation | Raised by |
|---|---|---|---|---|---|
| M-M1 | A-1, R2-4 | Merge check gate admits only a run-note number; the result.done fallback is stated only in the Notice sub-bullet (pinned at plan:108, mutation at plan:129) | plan:35, plan:36, spec:34, spec:98 | Add "or, when it holds none, whose `result.done` names one" to the gate | V1, V2 |
| M-M2 | R2-3, A-001 (shared assumption) | Task 3 Triggers "or the coordinator runs it after the person's yes in chat for that exact worktree" leaves the pre-question `list` without a trigger; the planned file does not forbid it (pointer to the contract, plan:67; Will Not bans only archive, retire --apply, prune, plan:71). `list` takes no worktree argument, so "`/sc:worktrees list` for that worktree" names an invocation the command lacks | plan:67, plan:68, plan:71, plan:39, spec:62, spec:67, cmd:21, cmd:26, cmd:36 | Say in Task 3 that `list`, which only reads, may run before the question; word Task 1 as "runs `/sc:worktrees list` and reports that worktree's decision row"; update the Task 6 phrase and Task 8 pins | V2 (all graded Medium) |
| M-M3 | R2-6, INV-015 | No re-estimate step although spec section 7 says "Re-estimate before implementation"; the plan is a rule plus its tests, so the reclassify condition is not met | spec:105, plan:19 | Record the estimate in the plan header or the final summary | V2 |
| M-M4 | A-3, T1 F-1, INV-007 | No sentence for an issue with no grant row: the notice, the read, the question and the mark run without it; only closeout is under the row, so a yes cannot be acted on and the mark stops the question for good. Not a permission gap: the Never bullet keeps the grant-row clause | plan:36, contract:359, plan:54 | Say that with no grant row the coordinator asks nothing and tells the person; pin it | V1 (V2 refuted the permission reading) |
| M-M5 | R3-2 | Guide routing row for `/sc:worktrees` keeps "For a person, never a worker." after the change | guide:304, guide:365, plan:15, plan:82 | In Task 4 also update that row in the guide and its mirror | V3 |
| M-M6 | R3-3 | Command lines still assume a person typed the arguments, untouched by "these five edits and nothing else" | cmd:49, cmd:74, plan:65 | Add a sixth edit to Task 3 | V3 |
| M-M7 | R3-4 | Guide line 365 still gives `/sc:closeout` to the owner; Task 4's clause attaches only to the worktrees step; the section is at 492 words and Task 4 brings it to 499 of 500, so the fix has a 1-word budget | spec:79, guide:365, tests/core/test_how_we_work_worktree_policy.py:211, plan:82 | Rephrase one clause to cover both steps within 500 words, or ask the owner | V3 |
| M-M8 | INV-011 | Whether a later `pull_request: none` result replaces a saved number is unstated; it would stop the merge check for an open pull request | lp:74, lp:24, plan:35 | One clause: a `none` line never replaces a saved number | fault-finder |
| M-M9 | INV-014 | The not-done send types into the agent's terminal while the existing guard only checks the literal `terminal send`; the planned test name `..._types_nothing_...` misdescribes the block | tests/skills/test_worker_contract.py:3804-3810, plan:126, plan:22 | Rename the test and state the allowed typing path | fault-finder |

#### Note (9)

| Merged id | Sources | Claim (short) | Evidence | Raised by |
|---|---|---|---|---|
| M-N1 | R2-7 | T1 coverage matrix samples 30 quotes; 0.9667 is not full coverage (review artifact, not the plan) | .dev/reflect/pre-issueCloseoutCoo-20261201115430/artifacts/coverage-matrix.md:40 | V2 |
| M-N2 | A-5 | Plan does not say the coordinator reports archive output and the retire table, but the command prints them itself; criteria are copied to the run note first | spec:64, spec:49, cmd:55, plan:37, plan:39 | V1 |
| M-N3 | A-6 | Not-done send: whether "same send" carries the closing data sentence and the claim-status gate | contract:355, contract:357, plan:37 | V1 |
| M-N4 | R3-7, A-7, T1 F-4 | Header "never pushes ... on its own" vs archive pushing after the yes; reads correctly, easy to misread | plan:34, plan:39 | V1, V3 |
| M-N5 | R3-5, T1 F-2 | Task 5 user-guide edit is a necessary consumer edit, not drift | docs/user-guide/commands.md:674, plan:90 | V3 |
| M-N6 | R3-6 | Ordering check on a missing phrase: `str.find` reports, `str.index` errors | plan:105, plan:129 | V3 |
| M-N7 | R3-8 | Run note bullet not updated for the PR number and marks | contract:354, plan:35 | V3 |
| M-N8 | R3-9 | Tests appended at file end, spec says "beside" | spec:83, plan:102 | V3 |
| M-N9 | A-8, T1 F-6 | INF-014 unmapped in the T1 matrix is a false negative; owner quote verbatim | plan:37, spec:112 | V1 (V2, V3 checks_run agree) |

finding_counts: {blocking: 6, medium: 9, note: 9}

#### Discarded or partly refuted (with refuting quote)
1. A-5 consequence "The person gets no visible result of the archive or the removal": cmd:55 "Print the table and the summary line it prints." (finding kept as M-N2 Note).
2. R2-3 breadth "Tasks 3 and 8 impose chat confirmation on every coordinator invocation ..., including list": plan:71 Will Not names only "`archive` or `retire --apply` before the person's yes ... or run `prune`", and plan:67 points to the contract "give the steps" (finding kept as M-M2 Medium).
3. R3-3 "The file then has 92 lines" (and R3 checks_run "goes from 91 to 92 lines"): `wc -l` of cmd prints 90, so 91 after Task 3 (finding kept).
4. R3-4 "my own count of the section is 491 now": the section holds 492 words (INV-009, test_how_we_work_worktree_policy.py word count) (finding kept).
5. A-2 sub-case "If complete is refused ... result.md stays": dropped as unverified; contract:356 says only "Right after `complete` the coordinator renames `result.md` to `result.done`" and does not state what a refused complete does (the no-grant-row case replaced it).
6. T1 F-2 (context card) "Task 5 edits a file no section of the spec asks for" as drift: docs/user-guide/commands.md:674 "**Who may run it:** a person only." would contradict D4; refuted by R3-5.
7. T1 F-1 (context card) read as a missing permission boundary: contract:359 keeps "post an issue write without that issue's grant row" and plan:36 runs closeout "under that issue's grant row"; residual kept as M-M4.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Consensus |
|------------|-------------------|---------------------------|
| C-002 | V2 R2-4 Blocking | Fallback stated and pinned (plan:35, :108, :129); V2 conceded in Round 2 |
| C-005 | V2 R2-3 Blocking | Planned file does not forbid list (plan:67, :71); all three Medium in Round 2 |
| C-006 | V2 R2-6 Blocking | Conditional sizing note; plan is a rule plus tests (spec:105); V2 conceded |
| C-007 | V2 R2-7 Medium | Review artifact, no plan task reads it; V2 conceded Note |
| C-010 | V1 A-5 Medium | cmd:55 prints the output; all three Note in Round 2 |
| S-001 | V1 PASS | V1 withdrew PASS in Round 1 |
| INV-012 | V3 separate Medium | Folded into M-B4's owner question (V1, V2) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | A mis-transcribed grade or evidence line would mislead sc:reflect Wave 4 | Orchestrator re-reads merged-verdict.yaml against this plan; refactor-plan.md is the manual fallback |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-01T12:55:00Z
