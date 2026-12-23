# Merge Log: TASK-WF-designSpecR1-20261222-204658

Merge date: 2026-12-22T21:25:00Z. Base: variant-1-original (reviewer 1 card). Non-base: variant-2-original (reviewer 2 card). Output: merged-output.md in the parent folder.

## Per-finding log

Card 1 is reviewer 1 (base, ids R1-n). Card 2 is reviewer 2 (ids R2-n). F1 to F6 are the Tier 1 findings both cards answered. Paths in the table are shortened: P is the plan, R is the merged requirements, S is the design spec `source.md` beside the plan, all as named in merged-output.md.

| Id | Grade | Came from | Taken as is or merged | Citation changes |
|----|-------|-----------|-----------------------|------------------|
| M-01 | Blocking(Decision) | Card 1 R1-1 and card 2 R2-1 (also F1) | Merged: card 1's finding with card 2's stop for the owner and closing-record text; card 1's claim that the logs are already cited narrowed to a condition | Card 2's long P:121 quote cut to its refusal part (exact substring); a second P:121 quote (the range part) added from the plan; card 2's S:168 and card 1's R:124 not carried as citations (both confirmed; R:124 used in prose) |
| M-02 | Blocking(Decision) | Card 1 R1-2 | Taken as is; repair widened with the record constructor, key list and old-record rule (INV-001) | Card 1's `handoff.py:218-219` narrowed to `:219` (the statement is on line 219); `:382` and `:467-470` added from the consensus register; `:103` and `:635` confirmed and used in prose; card 1's P:159 confirmed, not carried |
| M-03 | Blocking(Decision) | Card 1 R1-3 | Taken as is | None |
| M-04 | Blocking(Missing) | Card 1 R1-4 and card 2 R2-3 part 1 | Merged: card 1's durable-raw rule with card 2's temp-file swap | S:92 added from card 2; R:248, P:93, P:101 from card 1 |
| M-05 | Blocking(Missing) | Card 2 R2-3 parts 2 and 3 | Taken from card 2 as a new finding; card 1 did not raise it | R:244 added from the consensus register (confirmed); P:126 added |
| M-06 | Blocking(Missing) | Card 2 R2-2 | Taken, with card 2's second repair sentence (classify `review-input-*.md` as a saved prompt) dropped by agreement | Card 2's citation of the done-folder copy of `review-input-T3-A2.md` (lines 1 to 2) replaced by R:178 in the register; the file itself was opened (line 1 matches, 5,241 lines counted) and its path is in this worktree's git index |
| M-07 | Blocking(Decision) | Card 1 R1-5 | Taken as is; "execution facts" named as argv, exit code and result (INV-005) | None |
| M-08 | Blocking(Missing) | Card 1 R1-6 | Taken as is | None |
| M-09 | Blocking(Missing) | Card 1 R1-7; card 2 coverage audit raised the same gap | Taken from card 1; card 2's audit line folded in | None |
| M-10 | Blocking(Missing) | Card 1 R1-8 | Taken as is | None |
| M-11 | Blocking(Decision) | Card 1 R1-9 | Taken as is; the strict expected-failure mark added from the consensus register (INV-004) | S:137 added from the consensus register (confirmed) |
| M-12 | Medium | Card 2 R2-4 | Taken as is | P:267 added (the Task 16 body line) |
| M-13 | Medium | Card 2 R2-5 | Taken as is | P:127 added |
| M-14 | Medium | Card 2 R2-6 | Taken as is, except card 2's extra Task 13 acceptance line is not carried (the consensus register lists Tasks 11 and 12 only) | Card 2's P:220 (confirmed) replaced by P:211 and P:222 |
| M-15 | Medium | Card 2 R2-7 | Taken as is | P:45 and `qa.md:319` added to name the sources |
| M-16 | Medium | Card 2 R2-8 | Taken with the ruled grade Medium (card 2 first graded Note, regraded after the debate; the reviewer 1 side holds Blocking) | P:113 added |
| M-17 | Note | Card 2 R2-9 | Taken as is | R:178 added |
| M-18 | Note | F2, both cards | Taken as recorded only | P:27, S:163 and R:306 used (card 1 cited S:163 and P:27 to 37; card 2 cited the same) |
| M-19 | Note | F4, both cards | Taken as recorded only | P:121 and P:127 used (card 2 cited P:121 and P:126 to 130) |
| M-20 | Note | F5, both cards | Taken as recorded only | P:121 and S:65 used |

Tier 1 rulings, not findings: F3 is dismissed with `tests/issue_pipeline/test_handoff.py:484-486` and `tests/issue_pipeline/test_handoff_cli.py:210-212` (card 1 cited `test_handoff_cli.py:201-220`, card 2 cited `:212`; the lines 210-212 hold the check). Both were opened and match.

## Citations not confirmed

No citation that appears in merged-output.md is unconfirmed, and none was dropped from the register. These claims in the two cards were not opened by the merge, so none of them is cited in the register as a quote:

- Card 2, F3 evidence: that the allow-list is "enforced at :598" in `src/superclaude/cli/issue_pipeline/handoff.py`. Not opened. (The key list at `:467-472` was opened and matches.)
- Card 2, F6 evidence: that `worktrees.md:17` and `tests/cli/test_cli_registration.py:34` exist. Not opened here (the plan itself names both).
- Card 2, coverage audit: the four coverage-map mis-mappings (INF-018, INF-050, INF-017, INF-032). The coverage map was not opened; merged-output.md says the remark is taken from the card.
- Card 1, coverage audit: that all 21 findings of the first review have matching plan text. Not re-checked; merged-output.md says so.

## Citation count

- Quoted citations in the 20 findings: 67, all confirmed by opening the file at the stated line. By finding: M-01 to M-06 four each (24), M-07 and M-08 three each (6), M-09 to M-11 four each (12), M-12 to M-18 three each (21), M-19 and M-20 two each (4).
- Other line references in merged-output.md outside the findings: 8, all confirmed: `handoff.py:103`, `handoff.py:635`, requirements line 124, requirements line 313, plan line 267, design spec line 126, `tests/issue_pipeline/test_handoff.py:484-486` and `tests/issue_pipeline/test_handoff_cli.py:210-212`.
- Total confirmed: 75. Dropped: 0. One line range narrowed (`handoff.py:218-219` to `:219`).
- Also confirmed from the files: `review-input-T3-A2.md` has 5,241 lines and its path is listed in this worktree's git index; the calibration values 0.70 and 0.87 are in the calibration record of the reviewer cards (reviewer 1 and reviewer 2 in that order).
- The merge made no change of grade and added no finding beyond the 20 of the consensus register.
