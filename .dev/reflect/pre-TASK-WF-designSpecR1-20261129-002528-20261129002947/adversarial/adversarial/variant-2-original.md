# Reviewer 2 card

Persona: qa
Model class: opus

Citation keys (saved copy; repository-relative paths): P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`.

## Findings

| # | Grade | Location (path:line) | What is wrong and the affected action | Evidence (path:line, quoted) | Fix |
|---|---|---|---|---|---|
| 1 | Blocking (Decision), broken plan check | P:155 | Task 11 rebuild has no input. Task 8 `finalize` renamed `pending/` (raw, survey.json) to the first id. No task says where the rebuild reads raw, the survey count and the intervals, or forbids re-acquiring, which would change the population. Affects the Task 11 rebuild (P:160) and the Task 5 guard | P:48 "renames the `pending` folder"; P:95 "writes ... into the pending folder" | Rebuild from the first snapshot's raw, survey and interval file into a new pending folder, with no re-acquisition |
| 2 | Blocking (Missing) | P:65 | survey.py calls `gh api repos/...`, but no test checks `--method GET`, the repo name or `mutation` (repeats INV-008 and M-16). Affects Task 3 acceptance | S:268 "must cover every module that calls `gh`"; P:52,75 test only visibility.py and acquire.py | Add the grep test to Task 3 |
| 3 | Blocking (Decision) | P:40 | The acceptance forces an illustration value for O-9 (margin M, confusion cap, minimum coverage), which no source gives. Task 13 says there is none, and P:26 reports it to Clay. An owner value is fixed by an acceptance line. Affects the Task 1 check | P:26 "holds its illustration value"; P:181 "no illustration chosen"; R:625 "No value is proposed where the sources proposed none" | Exempt O-9: `illustration: null` with a reason |
| 4 | Blocking (Missing) | P:37 | Task 1 saves no policy hash, so a policy edit before the builds of Tasks 6, 8 and 11 passes (repeats INV-005). Affects every build | S:268 "A manifest hash is no proof of order"; P:99 | Save the policy SHA-256 in ./artifacts; the builder refuses on a mismatch |
| 5 | Blocking (Decision) | P:109 | Deriving the repo needs a cwd component equal to `issue-<N>`. Most folders are `issue-<N>-<words>` (`worktrees/IronClaude/issue-834-clean` exists), so their sessions become `ambiguous` and active hours drop while the P:112 tests pass. Affects the figures of Tasks 8, 10, 12 and 14 | P:109 "a path component of `cwd` is `issue-<N>`"; CLAUDE.md "--name issue-<N>-<words>" | Accept `issue-<N>-*`; add a test |
| 6 | Medium | P:71, P:84 | The source of "claimed issue" is unstated: the guard either compares the search with itself or fails on search lag | P:84 "differs from the `claim_issues_closed`" | Scan all comments; fail only when fewer are found |
| 7 | Medium | P:159 | The test cannot fail (every unmatched path is listed as `unmapped:`), and "planted unmapped path makes it fail" contradicts that | P:155 | Plant a path that is dropped |
| 8 | Medium | P:158 | Labels never reach the records (S:65), but the classifier needs the flag | P:84 | Carry the flag in `quality_flags` |
| 9 | Medium | P:76 | The Task 4 acceptance needs the manifest that Task 6 writes | P:95 | Use a separate queries file |
| 10 | Medium | P:196 | The allowed number sources leave out source-survey.md, but P:192 asks for source coverage; Task 9 counts come from snapshot 1 | P:131 | Add the file; name the id for each figure |
| 11 | Medium | P:131 | The board, a source the owner named, is not surveyed | `.dev/iterations/iteration-3/stories/721.md:22` "and the board"; R:107 | Add a section |
| 12 | Medium | P:95, P:192 | The registry hash is in no manifest field and not in the proposal's list | S:254 "content hashes" | List it |
| 13 | Note | P:198 | Temporary file in the live `src/`, against P:20 | P:20 | Use try/finally or a temporary repo |
| 14 | Note | `.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/coverage-matrix.json` | There is no row for S:268 (INV-005 to 009); #2 and #4 repeat two of its items | S:268 | Add the row |

## Coverage verdict

- INF-065: matched, but cannot run as written (#1).
- INF-006, 030, 039, 042, 043, 044, 045, 048, 050: P1 to P3 matches by word overlap only, not delivered; deferred correctly at P:19.
- INF-009, 035, 053, 054, 055, 066, 070: delivered (P:21; P:71-120; P:192; P:192; P:60, 114; P:37, 192; P:84).

## Confirmed T1 findings

- G1: confirmed, Medium.
- G2: confirmed, Medium.
- G3: grade changed to Note. Task size alone changes no check; the real gap is #1.
- G4: confirmed, raised to Medium within #10.
- G5: confirmed, not a defect (S:281).

## Notes

- 12.1: M-01 to M-09 each appear in the plan text; M-03 is partial (#12) and M-09 has gaps (#7, #8).
- UNVERIFIED: whether `gh search issues` matches the HTML marker (#6), and whether the worded-folder sessions fall inside the 30-day retention (#5). codegraph was not used.

## Calibration (blind, confidence-calibrator, sonnet class)

calibrated_confidence: 0.88
dimensions: citation grounding 0.93, coverage completeness 0.88, deviation-classification clarity 0.88, risk surface coverage 0.85, recommendation actionability 0.88
citations_not_verified: none (two small drifts: row 3 says P:26 "reports it to Clay" but P:26 says values are reported at the illustration value or several values; row 5 omits that P:109 also attributes by branch)
calibrator_model_class: sonnet (reviewer classes: haiku, opus)
