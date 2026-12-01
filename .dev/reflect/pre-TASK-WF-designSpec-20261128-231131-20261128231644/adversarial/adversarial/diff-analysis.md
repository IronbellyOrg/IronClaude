# Diff Analysis: UC-1 reviewer card comparison

## Metadata

- Generated: 2026-11-28T23:50:00Z
- Variants compared: 2 (variant 1 = reviewer 1 card, analyzer persona, haiku class; variant 2 = reviewer 2 card, qa persona, opus class)
- Subject of both cards: the P0 plan `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md` against its spec `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`
- Total differences found: 27 diff points (debated)
- Categories: structural (2), content (19), contradictions (3), unique contributions listed separately (15, not debated as points), shared assumptions promoted (3)
- Citation keys used below: P = the plan, S = the spec, R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. V1 and V2 findings are cited as V1-n and V2-n (row n of the card's Findings table).
- Taxonomy level (auto-tagged, AD-5): L1 surface, L2 structural, L3 state-mechanics. Each point carries one level.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| S-001 | Size and grade mix of the findings table | 9 findings: 5 Blocking, 4 Medium, 0 Note | 15 findings: 6 Blocking, 8 Medium, 1 Note | Low | L1 |
| S-002 | Closing statement | States an overall verdict (FAIL, five blocking) and names the blocking findings | No overall verdict; a per-row verdict list and a "Confirmed T1 findings" section only | Low | L1 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity | Level |
|---|---|---|---|---|---|
| C-001 | Task 14 check `git diff --name-only origin/integration` (P:189) cannot see untracked files | V1-1 Blocking (Decision); fix: check tracked and untracked paths and record pre-existing untracked inputs | V2-1 Blocking (Missing); fix: save the pre-existing untracked list in Task 1 and compare against it, because the plain "union" fix would fail on folders untracked before Task 1 | Medium | L3 |
| C-002 | No check that the distribution table rebuilds byte-identical (S:202, R:540) | V1-7 Blocking (Missing) | V2-2 Blocking (Missing) | Low (agree) | L2 |
| C-003 | Recording the owner's approval (S:203; P:188-190) | V1-9 Blocking (Missing): no step records approval in the pull request and the story | V2-6 Blocking (Missing): no proposal version and no place to record; FR-66 requires the approval to name snapshot and version | Medium | L3 |
| C-004 | Clock-start inputs: first-commit timestamps and transcript starts are not connected to record construction | V1-8 Blocking (Missing) | not raised | High | L3 |
| C-005 | Task 1 third acceptance line (P:38) can only be met by the Task 6 manifest | not raised | V2-3 Blocking (Decision), using the `/sc:implement` per-task review rule | High | L3 |
| C-006 | Thin-evidence floor fixed at 10 in Task 12 and Task 13 acceptance (P:163, P:177) against the Constraint (P:25) and owner decision O-3 | not raised | V2-4 Blocking (Decision) | High | L3 |
| C-007 | Repository identity in session attribution (P:104, P:109) | V1-3 Medium | T1 F3 confirmed Medium; adds that "`cwd` ends in `issue-<N>`" misses sessions started in a subfolder | Low | L2 |
| C-008 | Recall of the claim-marker search (P:56, P:59-61) | V1-4 Medium | T1 F4 confirmed Medium; adds possible false positives from tokenised marker text | Low | L2 |
| C-009 | Task 9 depends only on Task 3 but needs the dataset (P:123, P:125) | V1-6 Medium | T1 F7 confirmed Medium | Low | L2 |
| C-010 | Snapshot folder written by Tasks 3, 4, 7 before the identifier exists (P:56, P:67, P:91) | not raised | V2-7 Medium | Medium | L2 |
| C-011 | Transcript intervals are not among the hashed manifest sources, so the snapshot identifier does not pin active hours (P:91, P:104, P:115) | not raised | V2-8 Medium | Medium | L2 |
| C-012 | Clock end (O-2) fixed in policy without the `owner_value` marker (P:33) | not raised | V2-9 Medium | Medium | L3 |
| C-013 | Read-only check greps only for explicit write flags (P:71) | not raised | V2-10 Medium | Medium | L3 |
| C-014 | Edit history of claim comments is fetched but no task reads it (P:67, P:80) | not raised | V2-11 Medium | Medium | L2 |
| C-015 | Pre-commit hooks rewrite stored raw JSON and cap file size (P:70, P:27) | not raised | V2-12 Medium (partly UNVERIFIED) | Medium | L3 |
| C-016 | Gap rule and thresholds not copied into the manifest header (P:91; R:537) | not raised | V2-13 Medium | Medium | L2 |
| C-017 | Constraint P:22 (every `gh` call names the repository) against `gh repo list IronbellyOrg` (P:56) and `gh api graphql` (P:67) | not raised | V2-14 Medium | Low | L2 |
| C-018 | Reflect's own write to a tracked `docs/` memory file against Task 14's no-`docs/` check | T1 F8 confirmed Note | not raised | Low | L1 |
| C-019 | Walk of the coverage matrix | six P0 unmapped rows judged delivered; INF-037 and INF-038 judged partial; the matched deferred rows are not walked | same six judged delivered; INF-037 and INF-038 partial; also walks matched deferred rows (INF-006, 030, 039, 042, 043, 044, 045, 048: not delivered) and INF-032 (P0 version delivered) | Medium | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Grade of T1 F2 (the producer of the `complex` or `not-complex` table rows, P:137, P:148, P:154; S:65) | V1-2 Medium: classifier integration is unspecified, an import-order failure is not established | V2-5 Blocking (Decision): two classifiers can disagree on n values that Task 14 copies to Clay; FR-11 (R:542) requires one normalizer and a dataset-wide test; `subsystems` stays null | High |
| X-002 | Grade and basis of T1 F6 (test destination `.dev/estimation/tools/` against S:201 "`tests/estimate/` fixtures") | V1-5 Blocking (Missing): the plan prohibits the destination the spec requires | T1 F6 Medium: reason given in the plan; the departure is not listed as a decision; verified that `uv run pytest .dev/estimation/tools -q` collects the tests | High |
| X-003 | Missing resume support in Task 4 (P:67) | T1 F5 not confirmed: bounded retries and aborted publication are required, resume is not | T1 F5 confirmed Medium: the abort is required, resume is missing | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | V1-8: first-commit start has no acquisition step (C-004) | High |
| U-002 | V2 | V2-3: Task 1 acceptance depends on a later task (C-005) | Medium |
| U-003 | V2 | V2-4: hard-coded thin floor of 10 (C-006) | High |
| U-004 | V2 | V2-1 extra: the naive untracked-file fix fails on pre-existing untracked folders (C-001) | High |
| U-005 | V2 | V2-7: provisional snapshot folder (C-010) | Medium |
| U-006 | V2 | V2-8: pin transcript intervals in the snapshot hash (C-011) | Medium |
| U-007 | V2 | V2-9: owner-value marker for the clock end (C-012) | Medium |
| U-008 | V2 | V2-10: require `--method GET` and forbid `mutation` (C-013) | Medium |
| U-009 | V2 | V2-11: edit history fetched and unused (C-014) | Medium |
| U-010 | V2 | V2-12: pre-commit hooks and the 1000 KB cap (C-015) | Medium |
| U-011 | V2 | V2-13: thresholds in the manifest (C-016) | Medium |
| U-012 | V2 | V2-14: Constraint against two required `gh` forms (C-017) | Low |
| U-013 | V2 | Note: pytest collection of `.dev/estimation/tools` verified by reading pytest's source (settles part of X-002) | Medium |
| U-014 | V1 | T1 F8: tracked `docs/` write (C-018) | Low |
| U-015 | V2 | Walk of matched deferred rows and INF-032 (C-019) | Medium |

## Shared Assumptions

| # | Agreement source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | Both cards cite `merged-requirements.md` (V1: 4 rows, V2: 10 rows) as authority | The untracked `merged-requirements.md` (FR-1 to FR-71, O-1 to O-21) binds the plan, although the plan's declared source is `source.md` alone and no task commits the requirements file | UNSTATED | yes |
| A-002 | Both grade a spec build-step line (S:201 to S:203) as a plan obligation | The build-step table of the spec (section 8) binds the P0 plan item by item, including the test location and the recording step | UNSTATED | yes |
| A-003 | V1 relies on "numeric order hides it"; V2 relies on the `/sc:implement` per-task review | `/sc:implement` runs tasks in numeric order and checks each task's acceptance lines against that task's own changes | UNSTATED | yes |
| A-004 | Both Notes | No live GitHub, search, rate-limit or transcript behaviour was observed, so data-source claims are unverified | STATED | no |
| A-005 | V2-1 and V1-1 | The plan runs in this worktree, where untracked folders already exist before Task 1 | STATED | no |

## Summary

- Total structural differences: 2
- Total content differences: 19
- Total contradictions: 3
- Total unique contributions: 15
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 0); 3 promoted to debate points
- Debated points (S + C + X + promoted A): 27
- Taxonomy coverage: L1 = S-001, S-002, C-018; L2 = C-002, C-007, C-008, C-009, C-010, C-011, C-014, C-016, C-017, C-019, X-001, X-002, X-003; L3 = C-001, C-003, C-004, C-005, C-006, C-012, C-013, C-015, A-001, A-002, A-003
- Highest-severity items: X-001, X-002, C-004, C-005, C-006
