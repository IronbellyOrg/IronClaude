# Diff Analysis: reviewer card comparison (sc-reflect pre-execution plan review)

## Metadata
- Generated: 2026-12-15T23:22:00Z
- Variants compared: 2
- Variant 1: `variant-1-original.md`, a copy of `reviewer-cards/reviewer-1-card.yaml` (analyzer persona, sonnet class; blind calibration C = 0.80)
- Variant 2: `variant-2-original.md`, a copy of `reviewer-cards/reviewer-2-card.yaml` (qa persona, haiku class; blind calibration C = 0.81)
- Input type warning: both inputs are `.yaml` files holding Markdown text; they were copied as `.md` with trailing whitespace stripped and processed as Markdown.
- Focus areas: correctness, coverage, deviation-classification
- Total differences found: 28
- Categories: structural (3), content (8), contradictions (4), unique (10), shared assumptions (4, of which 3 promoted)

## Structural Differences

| # | Area | Variant 1 (reviewer-1) | Variant 2 (reviewer-2) | Severity |
|---|---|---|---|---|
| S-001 | Section order and shape | Deviations table, Findings (each with Claim, Evidence, Consequence, Fix bullets), Checked and holds, findings-v2 block. No limits section. | Deviations table, Findings (H3 per finding, same four parts), Checked and holds, Adherence summary, Review limits, findings-v2 block. | Low |
| S-002 | Scope and limits statement | One limit named inline in F5 (could not read origin/integration). No separate statement of what was and was not read. | Separate Review limits section: no commands run, the full 119-row matrix unavailable, so it does not certify all rows or the published-copy equality. | Medium |
| S-003 | Classification fields | Grade, Label, Class per row. Class uses `missing` for F5 and F8 (not in the allowed set). Grade, Label and findings-block severity disagree for F6 (Medium, LOW, MAJOR). | Grade, Label, Class per row; both rows Drift. Adherence summary counts use a second set of category names (authorized expansion, necessary deviation). | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | Breadth of the review | 14 findings touching Tasks 1 to 12, 14 and 15 (only Task 13 untouched). | 2 findings (Task 3 and 4 live reads; one coverage-matrix row). | High |
| C-002 | Which defect blocks execution | F1: Task 12's six comparison classes and Task 15's allowed-change list cannot hold, because the rebuild renumbers feature, story and order ids and adds feature files. | F1: the live reads omit the board Iteration values of the five moved stories and the assignees of reassign rows 376 and 1261, against the source's "read them from the live state". | High |
| C-003 | Live-state reads (plan Tasks 3 and 4) | Treats Task 3 as sound apart from mechanics (F9: use origNumber, write `{login}` only, do not pin line numbers). No finding on the board Iteration field. | Says the reads are incomplete against source lines 11 to 13: no board Iteration read, no read of rows 376 and 1261; `check-workmap.py` reads only the raw snapshot for assignees. | Medium |
| C-004 | Reassign rows 376 and 1261 | Checked and holds: both rows are not William plan stories; the plan states the 23-row agreement correctly. | Agrees they are not plan stories, but says their live owner change is still unverified and must be read. | Medium |
| C-005 | Publish step (Task 15) | F1 (allowed-change list too narrow) and F5 (delete-copy has no guard for files the generator does not write, such as `progress/`). | Checked and holds: fork named, no merge, only push, PR creation and the monitor's actions. | Medium |
| C-006 | Coverage of Revision 1 and of the brief | One sentence: Revision 1 F1 to F10, the invariant-probe items and the Notes are repaired or not repeated. No item-by-item map. | Reviewed the 67 assigned brief rows plus 9 unmatched rows; found one requirement the matrix missed (supervision, source line 9). No row-by-row result. | Medium |
| C-007 | Hand-written text rewrite (Task 10) | F2 (rename makes "Different owners" sentences false), F8 (no rule for stories with no SPLIT-ALL owner). | Not examined. | Medium |
| C-008 | New check 21 and generator edits (Tasks 7 and 9) | F3 (check 21 matches an undefined sentence; no dependency on Task 9), F4 (6 Dec Origin label overwrites the 15 Dec label), F12 (QA template edit not in the brief). | Not examined. | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 position | Variant 2 position | Impact |
|---|---|---|---|---|
| X-001 | Do Task 12's comparison step (plan line 165) and Task 15's acceptance (line 206) hold? | They cannot hold on a correct rebuild (F1, Blocking). | Lists plan lines 165-169 and 165-185 under Checked and holds (repairs kept, lane found by the story it holds, fresh review). | High |
| X-002 | Are the plan's live-state reads sufficient for source lines 11 to 13? | Implicitly yes: Task 3 is reviewed only for mechanics (F9), and rows 376 and 1261 are accepted as outside the plan. | No: blocking omission of the board Iteration read and of rows 376 and 1261 (F1). | High |
| X-003 | Is Task 15's publish step safe? | No guard on the delete-copy (F5, Medium). | Publication boundaries hold. | Medium |
| X-004 | Does the five-story Later mechanism leave no stale text? | Cross-notes lines still sequence staying stories with #869 (F13, Note). | The mechanism holds and the obsolete start-wait row is deleted. | Low |

Intra-variant notes: Variant 1 grades F6 three different ways (Grade Medium, Label LOW, block MAJOR) and labels F10 (a wrong statement in the plan) as a Regression. Variant 2's summary counts use a second taxonomy beside its Drift class.

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | F1: renumbered feature, story and order ids and added feature files fall outside Task 12's six classes and Task 15's allowed list. | High |
| U-002 | 1 | F2: the plain rename makes "Different owners" sentences false for pairs that now share one owner; check 15 cannot catch it. | High |
| U-003 | 1 | F3: check 21 is coded against a sentence Task 9 gives only as an example; Task 7 does not depend on Task 9. | Medium |
| U-004 | 1 | F4: the kept 6 Dec Origin comparison runs last and overwrites the 15 Dec label; the legend is not updated. | Medium |
| U-005 | 1 | F5: the delete-copy in Task 15 has no guard for files the generator never writes (for example `progress/`). | Medium |
| U-006 | 1 | F6: the two Coder override rows carry a reason that is false for them. | Low |
| U-007 | 1 | Notes F7 to F14 (split4.sh line 3 wording, owner-less stories, Task 3 key and shape details, apply-xlink run count, distinct epics versus owners, QA template scope, #869 cross-notes, fixed log date). | Low |
| U-008 | 2 | F1: no step reads the board Iteration value of the five moved stories or the live owners of rows 376 and 1261. | High |
| U-009 | 2 | F2: the coverage matrix has no row for the supervision sentence (source line 9). | Low |
| U-010 | 2 | Review limits section stating what was not read or run. | Low |

## Shared Assumptions

Agreement points: both cards return FAIL; both accept the counts (24 William stories, 23 reassign rows, 18 Clay keys, 13 staying); both accept the closed-story handling of checks 2 and 11; both accept keeping the five stories in the plan as Later stories through a new input file.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | Both accept Task 12 compares the rebuilt folder with "the published copy" in the worktree, and Task 15 rebases onto origin/integration first | The published folder at Task 12 time equals the folder on origin/integration that Task 15 copies over (no later commit to `.dev/iterations/iteration-4/` lands between). Variant 1 names one side of it (it could not read origin/integration) only for `progress/`. | UNSTATED | Yes |
| A-002 | Both treat every rebuild difference as caused by the plan's own edits | The build chain is deterministic apart from build stamps: no live-read input changed since the 7 Dec build (for example `mapinputs.sh` lines 31-36 write `ext-open.tsv` from live `gh issue view` states, and `epic-files4.py` line 60 reads default branches live), so no Starts line or prerequisite text changes for reasons outside the plan. | UNSTATED | Yes |
| A-003 | Variant 2's fix and Variant 1's silence both presume the board fact is reliable | The session's login can read the Iteration field of Project 2 read-only, so a board read is possible without a write. | UNSTATED | Yes |
| A-004 | Both accept the 24, 18 and 13 counts | `plan/SPLIT-ALL.tsv` at Task 1 time still has the 24 William rows the plan names. | STATED (plan Task 2 acceptance loop) | No |

### Promoted shared assumptions

| # | Assumption | Impact | Status |
|---|---|---|---|
| A-001 | Published folder in the worktree equals origin/integration's folder at publish time | Medium: a stale comparison base would hide or invent differences in Task 12 and Task 15 | Open for debate |
| A-002 | Rebuild differs from the published copy only by the plan's edits and stamps | High: live-read drift would add differing files that fit none of the six classes, which bears directly on X-001 | Open for debate |
| A-003 | The board Iteration field is readable read-only by the session login | Low: decides whether Variant 2's fix is feasible as written | Open for debate |

## Taxonomy tags

| Point | Level | Signal |
|---|---|---|
| S-001 | L1 | presentation |
| S-002 | L2 | organization |
| S-003 | L1 | wording |
| C-001 | L2 | organization |
| C-002 | L3 | validation rule |
| C-003 | L3 | state |
| C-004 | L3 | state |
| C-005 | L3 | guard |
| C-006 | L2 | organization |
| C-007 | L3 | invariant |
| C-008 | L3 | validation rule |
| X-001 | L3 | validation rule |
| X-002 | L3 | state |
| X-003 | L3 | guard |
| X-004 | L2 | dependency |
| A-001 | L3 | state |
| A-002 | L3 | state |
| A-003 | L2 | dependency |

All three levels have at least one point.

## Summary
- Total structural differences: 3
- Total content differences: 8
- Total contradictions: 4
- Total unique contributions: 10
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Diff points counted for convergence (S + C + X + A): 3 + 8 + 4 + 3 = 18
- Highest-severity items: C-001, C-002, X-001, X-002, U-001, U-002, U-008, A-002
- Similarity check: the cards share almost no findings, so the variants are far from identical and the debate runs.
