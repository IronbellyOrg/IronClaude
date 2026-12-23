## Scoring Matrix

Winner = the variant whose position (grade and fix) the debate found superior. "Both" = the two cards agree and the merge keeps both fixes. "Judge" = the orchestrator ruled after the advocates stayed apart. Confidence is the orchestrator's, from the two Round 2 final-position tables (rounds/r2-advocate-A.md lines 51-74, rounds/r2-advocate-B.md lines 81-106).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Neither (agreed Note) | 90% | Both advocates: count is not quality; each card has a finding the other lacks. |
| S-002 | Neither (agreed Note) | 85% | Both withdrew uniform Blocking (A) and under-grading (B); grades are decided per point. |
| S-003 | Neither (agreed Note) | 90% | Reviewer-notes section is disclosure, not evidence. |
| S-004 | Variant B | 85% | B's self-report matches its pin; A's is marked identity_mismatch_suspected. Provenance only. |
| C-001 | Both | 92% | Both Blocking(Missing); merge A's separation of summary caps from guard limits and B's checkable `limits.md` acceptance line (REQ:308). |
| C-002 | Variant A | 92% | Blocking(Decision); A's move-and-renumber fix obeys quality-gates.md:42 ("Depends on: Task K only names a lower K"); B's "depend on Task 13" is invalid and B conceded. |
| C-003 | Both | 92% | Blocking(Decision): plan line 239 "both skill copies are byte-identical" cannot be met (verify_refs.out:64). Fix: conditional on a tracked copy. |
| C-004 | Both | 95% | Blocking(Missing): source.md:113; no task edits the git skill's refs/commit.md or SKILL.md; mirrors are tracked. |
| C-005 | Variant B | 80% | Blocking(Missing): B's fix carries the reader rule "returns `unavailable`, never `pass`" (REQ:273); A's four backup-state checks are kept. |
| C-006 | Both | 85% | Blocking(Missing): named test absent (REQ:314); worktree_cleanup.py:4571 shows the listing is probably right, so the test is cheap, not optional. |
| C-007 | Variant A | 78% | Blocking(Missing); A's per-slice map, plus B's correction that the fix must name who commits each slice (commit-step.md:124 caps a commit at 3 tasks and only under `--commit-tasks`). |
| C-008 | Judge: Medium | 65% | Advocates split: A Medium, B Blocking(Missing) for the byte rule. Ruling: Task 5 already requires "CR and final-line-feed handling" and the requirement text is the cited source; Task 3's phrase is a defect, repaired in the Medium pass. |
| C-009 | Variant A | 88% | Blocking(Missing); B conceded: REQ:298 names the 20,000-line retry diff; plan line 194 keeps only the pytest half. |
| C-010 | Variant A | 80% | Blocking(Missing) by the separate Missing rule (design synopsis source.md:65 names `--limits`); B conceded after reading SRC:39 "defaults". Consumer unknown; the repair is small. |
| C-011 | Both (merged verdicts) | 75% | F1 Blocking(Decision); F2 Blocking(Missing); F3 Blocking(Decision); F4 Note; F5 Blocking(Missing); F6 Medium (judge); F7 Blocking(Missing); F8 Note; F9 Blocking(Missing); F10 Note; F11 Medium; F12 Medium. |
| X-001 | Both | 90% | Medium, conditional: no commit on the branch yet, brainstorm folder untracked, 149,366-byte file present; the plan has no stop rule (plan lines 23 and 240). |
| X-002 | Both | 88% | Medium for the missing tests, Note for the prescribed order itself (source.md:68). |
| X-003 | Variant A | 80% | Blocking(Missing), same defect as C-010. |
| X-004 | Variant A | 95% | B's alternative fix is invalid under the plan gate; B conceded. Only the move-and-renumber fix survives. |
| A-001 | Accept (both) | 92% | source.md:9 "It keeps every decision of the requirements and changes none"; requirements-only obligations bind the plan. |
| A-002 | Qualify (both) | 85% | A slice is a group of tasks; checks sit at slice ends; commit owner must be named. |
| A-003 | Qualify (both) | 90% | Whether this executor loads the synced helper is unproved and not needed: the order finding stands on requirements line 313. |

Additional points raised by one advocate and then agreed by both (no row of their own in the common table):
- U-001 / R1-1 (no way to run `check` on unstaged files): Blocking(Decision), agreed by both advocates; evidence implement SKILL.md:147 and commit-step.md:117, 123, 137.
- U-003 / R2-11 (Task 9 omits the skip rule for an absent or directory path and the `LIST_CAP` cap): Blocking(Missing), agreed by both advocates (B conceded the Medium grade it gave).
