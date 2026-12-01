# Diff Analysis: UC-1 reviewer card comparison (second review)

## Metadata

- Generated: 2026-11-29T00:57:00Z
- Variants compared: 2 (variant 1 = reviewer 1 card, analyzer persona, haiku class; variant 2 = reviewer 2 card, qa persona, opus class)
- Subject of both cards: the regenerated P0 plan `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md` against its spec `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md` (sections 1 to 11 of the design plus section 12, the revision list from the first review)
- Total differences found: 23 debated points
- Categories: structural (2), content (15), contradictions (3), unique contributions listed separately (13), shared assumptions promoted (3)
- Citation keys: P = the plan, S = the spec (source.md), R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`; V1-n and V2-n = row n of the Findings table of each card; G1 to G5 = findings of the Tier 1 card.
- Taxonomy level (auto-tagged): L1 surface, L2 structural, L3 state-mechanics.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| S-001 | Size and grade mix | 3 findings: 2 Blocking, 1 Medium | 14 findings: 5 Blocking, 7 Medium, 2 Note | Low | L1 |
| S-002 | Closing statement | States an overall verdict (FAIL) | no overall verdict line | Low | L1 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity | Level |
|---|---|---|---|---|---|
| C-001 | The scope baseline holds no tracked-file baseline (P:37, P:192) | V1-3 Medium: a tracked edit already present before Task 1 is blamed on this work | confirms G1 as Medium; no own row | Low (agree) | L3 |
| C-002 | Repository-name, `--method GET` and `mutation` checks cover only some modules that call `gh` (P:52, P:65, P:75; S:268) | V1-2 Blocking (Missing): Task 3 has no such test, Task 4 lacks the repository-name check | V2-2 Blocking (Missing): `survey.py` is untested for GET, repository and `mutation` | Low (agree) | L3 |
| C-003 | Task 11 rebuild has no stated input after Task 8 renamed `pending` (P:48, P:95, P:155, P:160) | not raised | V2-1 Blocking (Decision), broken plan check | High | L3 |
| C-004 | Task 1 saves no policy hash, so a policy edit before the builds passes (P:37, P:99; INV-005) | not raised | V2-4 Blocking (Missing) | High | L3 |
| C-005 | Task 1 acceptance forces an illustration value for the Task 13 acceptance fields (P:40, P:181; R:625) | not raised | V2-3 Blocking (Decision) | High | L3 |
| C-006 | Repository derivation needs a cwd component equal to `issue-<N>`, but most worktree folders are `issue-<N>-<words>` (P:109) | not raised | V2-5 Blocking (Decision) | High | L3 |
| C-007 | Source of "claimed issue" in the Task 5 guard (P:71, P:84) | not raised | V2-6 Medium | Medium | L2 |
| C-008 | Issue labels never reach the records, but the classifier needs the flag (P:158; S:65) | not raised | V2-8 Medium | Medium | L2 |
| C-009 | Task 4 acceptance needs the manifest that Task 6 writes (P:76, P:95) | not raised | V2-9 Medium | Medium | L2 |
| C-010 | Two snapshots: Task 9 counts come from the first, Tasks 12 to 14 from the second; the proposal's allowed number sources omit `source-survey.md` (P:131, P:192, P:196) | G4 confirmed Note | V2-10 Medium | Low | L2 |
| C-011 | The board, a source the owner named, is not surveyed in Task 9 (P:131) | not raised | V2-11 Medium | Medium | L2 |
| C-012 | The registry hash is in no manifest field and not in the proposal's hash list (P:95, P:192; S:254) | not raised | V2-12 Medium | Medium | L2 |
| C-013 | `scope_check.py` test plants a temporary file in the live `src/` (P:198) | not raised | V2-13 Note | Low | L1 |
| C-014 | The coverage matrix has no row for S:268 (section 12.2 list) | not raised | V2-14 Note | Low | L1 |
| C-015 | Walk of the coverage matrix | seven unmapped P0 rows judged delivered, INF-065 delivered but needing its negative check repaired | same rows delivered, INF-065 cannot run as written; walks nine matched deferred rows (not delivered) | Medium | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Grade of the planted-unmapped-path test of Task 11 (P:155, P:158, P:159) | V1-1 Blocking (Decision): the negative test contradicts the classifier, so the acceptance check cannot fail | V2-7 Medium: the test cannot fail | High |
| X-002 | G2: "this package" in the allowed prefixes of `scope_check.py` (P:192) | not confirmed: the plan has a slug at P:6 and the check runs before the executor's archive move | confirmed Medium | Medium |
| X-003 | G3: Task 11 carries too many changes (P:155) | not confirmed: one connected deliverable | grade changed to Note | Low |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | V1-1 names the contradiction of the negative test with S:260 (X-001) | High |
| U-002 | V1 | V1-3 states the tracked-baseline risk as false-failure only (C-001) | Low |
| U-003 | V2 | V2-1 (C-003) | High |
| U-004 | V2 | V2-3 (C-005) | High |
| U-005 | V2 | V2-4 (C-004) | High |
| U-006 | V2 | V2-5 (C-006) | High |
| U-007 | V2 | V2-6 (C-007) | Medium |
| U-008 | V2 | V2-8 (C-008) | Medium |
| U-009 | V2 | V2-9 (C-009) | Medium |
| U-010 | V2 | V2-11 (C-011) | Medium |
| U-011 | V2 | V2-12 (C-012) | Medium |
| U-012 | V2 | V2-13 (C-013) | Low |
| U-013 | V2 | V2-14 (C-014) | Low |

## Shared Assumptions

| # | Agreement source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | Both cards check the plan against section 12 | Section 12 of the revised spec, which restates the first review's findings as "must not repeat", is a binding acceptance list for the regenerated plan | UNSTATED | yes |
| A-002 | V1 on G2 and V2 on G1 and #1 | `/sc:implement` runs the tasks in document order, reviews each task against its own acceptance block and archives the package after its final review | UNSTATED | yes |
| A-003 | V2 (#11) and the owner brief | The story file `.dev/iterations/iteration-3/stories/721.md` and the merged requirements are requirement sources for the plan even though neither is the plan's declared source | UNSTATED | yes |
| A-004 | Both Notes | No tool was run, so data-source behaviour (search indexing, retention) is unverified | STATED | no |

## Summary

- Total structural differences: 2
- Total content differences: 15
- Total contradictions: 3
- Total unique contributions: 13
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0); 3 promoted
- Debated points (S + C + X + promoted A): 23
- Taxonomy coverage: L1 = S-001, S-002, C-013, C-014; L2 = C-007, C-008, C-009, C-010, C-011, C-012, C-015, X-002, X-003; L3 = C-001, C-002, C-003, C-004, C-005, C-006, X-001, A-001, A-002, A-003
- Highest-severity items: C-003, C-004, C-005, C-006, X-001
