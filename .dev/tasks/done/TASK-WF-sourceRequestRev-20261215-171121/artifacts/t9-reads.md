# Task 9 reads: assign and split rules

## Code ranges read

All in `src/superclaude/skills/sc-iteration-plan-protocol/`:

- `scripts/lib/assignment.py:20-117` (light tags, `excluded_by`, `fits_light`, `is_candidate`, `area_owner`), `:120-141` (`ratio`, `light_ceiling`, `over_ceiling`, `lowest_ratio`), `:144-163` (`rules_1_to_4`), `:166-195` (`propose_owner`), `:198-321` (`assign`: rule 5 loop, rule 6 loop, split marks, rows), `:324-327` (`selection_access_unknown`), `:330-369` (`_light_rule`, rule 7), `:373-406` (`load_inputs`: `shared_scope`, `assignees`, `feature_of`).
- `scripts/lib/selection.py:59-69` (`evidence_logins`, the order assignees, pull-request authors, branch prefix), `:101-107` (`effective_access`).
- `scripts/iterplan.py:1543-1585` (`_assign`: refuses unless wave 5 ended; the no-owner reply; the result line counts; the receipt extra `access_not_verified`).
- `scripts/lib/state.py:777-779,845-846` (`_ok`, `ends_6`: the receipt is `ok` and `plan/assignment.tsv` exists, nothing else), `scripts/lib/rulings.py:138-170` and `scripts/iterplan.py:426-449` (`ruling_context` leaves `candidates` empty, so a `person` ruling is not checked against the candidates when recorded), `data/vocabulary.json:27-55` (who may record a kind), `:137-147` (`light_exclude_tags`), `:344-362` (`assign_rules`, `split_rules`).
- Checks run: `./artifacts/t9-slugs.log` (assign slugs, split slugs: ref, code and vocabulary equal in both directions and in order), `./artifacts/t9-rule7.log`, `./artifacts/t9-test.log` (1468 passed).

## Corrections

The patch hunk for `refs/assign.md` applied cleanly. Every sentence was read against the code above. Changes made after the read:

1. Access not verified: the patch said the receipt lists "such owner and repository pairs". The code lists only the pair of the owner a story was placed with, when that owner's live read on the story's repository is `unknown` (`assignment.py:298-300,324-327`). Written that way.
2. Rule 7 row: the code's own docstring says "whole themes first, smallest first, up to the ceiling" (`:331`). The row now carries those words and still spells out the sort key (`(0 if whole else 1, largest size rank, story count, theme name)`, `:353-362`).
3. Ends when: the patch said the end check holds the candidate conditions. `ends_6` tests only the receipt and the file (`state.py:845-846`); the candidate conditions hold because the verb enforces them before it writes. The text now says so.
4. No-owner reply: the patch said the message names the first story. The message does not; the result line has `stories=<n>` and `first=<key>` (`iterplan.py:1560-1563`). Corrected, and the text says nothing is written.
5. Stops: `assign` raises neither `E-ITER-RULING-INVALID` nor, as a rule, `E-ITER-OVERWRITE-REFUSED` (no `writes`); the line now lists `E-ITER-RUN-NOT-FOUND` and says when the others appear, as in the select and map refs.
6. Sentences read and found correct, no change: the seven rules (1 to 6 conditions, rule 5 repeat, rule 6 largest-first with `name/2` parts), the candidate filter, the light tags (all nine, equal to `light_exclude_tags`), the ceiling and its two exceptions, the theme owner proposal (rules 1 to 4 count only, ties by ratio, none eligible gives no owner), the split table (`no-access` when the theme has no owner or no write access, `no-capability` otherwise), the leaving-login start check, and the rulings paragraph.
