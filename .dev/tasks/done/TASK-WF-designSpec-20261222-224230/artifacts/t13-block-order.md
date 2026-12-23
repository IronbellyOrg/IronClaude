# Task 13: order of the three summary blocks (open item O5)

Question: does `precedent_lookup.py append` keep the `sc:issue:criteria` block and the estimate block valid, and stay valid itself, whichever order the three are added to `<D>/issue-summary.md`?

Method: the real `issue_criteria.py extract`, `append` and `verify`, the real `estimate_lookup.py apply` (through the fixtures of `tests/skills/test_issue_estimate_apply.py`) and the real `precedent_lookup.py append`, on the summary shape of that test file, in four orders. The pinned test is `test_the_three_summary_blocks_stay_valid_in_every_order_with_the_real_scripts` in `tests/skills/test_issue_precedent.py`; the run below is the same code printed by hand on 2026-12-23.

| Order | Steps | `issue_criteria.py verify` | Block hashes (first 12 hex of sha256) |
|---|---|---|---|
| 1. estimate, criteria, precedent | all three exit 0 | verified, issue 9, 2 items | estimate 71e0d5c84888, criteria a4b378800638, precedent e19bda8523ef |
| 2. precedent, criteria, estimate (the precedent block before both) | all three exit 0 | verified, issue 9, 2 items | estimate 71e0d5c84888, criteria a4b378800638, precedent e19bda8523ef |
| 3. criteria, precedent, estimate (the precedent block between them) | all three exit 0 | verified, issue 9, 2 items | the same three hashes |
| 4. estimate, precedent, criteria | all three exit 0 | verified, issue 9, 2 items | the same three hashes |

Result: all four orders give the same three blocks, each present exactly once. The test also runs the criteria `append` and the precedent `append` a second time (a re-claim) after each order and shows the three blocks unchanged.

Why it holds: `place_block` touches only the lines between its own two markers (`<!-- sc:issue:precedent v1 -->` and `<!-- /sc:issue:precedent -->`) and adds a missing block at the end of the file; `issue_criteria.py append` replaces only its own block (or appends one) and `estimate_lookup.py apply` replaces only its marked block; none of them reads the lines of another block.

Order the claim text gives: step 4b (estimate), then step 4c (precedent), then the acceptance criteria handoff, which is order 4. Nothing depends on that order.

Not covered: a summary in which the worker itself wrote text between the markers of the precedent block (the script refuses a malformed block and changes nothing; pinned by `test_append_refuses_a_malformed_block_and_changes_nothing`).
