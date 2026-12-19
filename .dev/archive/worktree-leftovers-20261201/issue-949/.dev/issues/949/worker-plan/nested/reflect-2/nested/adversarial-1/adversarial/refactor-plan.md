# Refactor Plan (reflect-2): merge into base V2

Base: V2 (reviewer-2 card). Plan of changes applied by the merge executor:

## Strengths taken from non-base variants
| # | Source | Change | Target | Rationale (debate evidence) |
|---|---|---|---|---|
| 1 | V1 R1-F1 | Add the full list of pinned test lines (test_issue_protocol.py:574,585-601,722,926,1362-1393; test_worker_contract.py:3710) to M-F1 | M-F1 (V2 R2-F2) | V1 and V3 give more pins than V2; all three agree on the grade |
| 2 | V1 R1-F2 | Add `cmp` fix and the allowed-path change for the plugin mirror | M-F2 (V2 R2-F3) | All three agree |
| 3 | V1 R1-F3, V3 R3-F3 | Reword AC-10 finding to "ambiguous: the plan does not say which call reaches intent-exists"; keep Blocking (Decision); drop the Task 6 acceptance 4 claim | M-F3 (V2 T1-F3 note) | All three advocates withdrew "cannot pass" in Round 2 |
| 4 | V1 R1-F4, V3 R3-F4 | Name the missing flags (`--first-tab`, `--worktree-status`, `--warning`) | M-F4 (V2 R2-F4) | Agreed by all three |
| 5 | V1 R1-F5, V3 R3-F5 | Add the SKILL.md lines 3, 17, 131-132, 162, 187, 191 to M-F5; label Decision | M-F5 (V2 R2-F5) | V2 held Decision; V1 and V3 accepted |
| 6 | V3 R3-F9 | Add `lock-held` finding as Medium | new M-F13 | V3 unique; verified by V2 and V3 reading Q:15-24,76 |
| 7 | V3 R3-F10 | Add head-lines / "one boolean" finding as Medium | new M-F14 | V3 unique; worker-brief.txt:13,16 vs plan:263 |
| 8 | V1 R1-F6, V3 R3-F7 | Add failed-id finding, reworded "may collide" | new M-F9 | V1 and V2 agreed on the rewording |
| 9 | V1 R1-F7, V3 R3-F13 | Add closed vocabularies as Medium | new M-F10 | all agree |
| 10 | V1 R1-F8, V3 R3-F8 | Add stuck-record settle gap as Medium, with the inherited-origin note | new M-F11 | V2 conceded Medium |
| 11 | V1 R1-F9, V3 R3-F12 | Add Command:-line liveness as Medium | new M-F12 | agreed |

## Base weaknesses repaired from other variants
| Issue in V2 | Better variant | Fix |
|---|---|---|
| R2-F7 graded Blocking (Missing) for INV-015 | V1, V3 (and V2 conceded in Round 2) | Regrade to Medium (M-F8): the record-side half exists at plan:85; only the observation line is missing |
| R2-F6 and R2-F1 are V2's own and stay Blocking | n/a | Kept as M-F6 and M-F7 |

## Changes not made
- V3 R3-F14 (adoption row blocks a second attempt): Note only, follows the source (source.md:239); not a plan deviation.
- V2's Deviations table duplicated every row as Drift; dropped (same ids).
- S-001 (verdict count wording), S-002, S-003: form only, no change.
