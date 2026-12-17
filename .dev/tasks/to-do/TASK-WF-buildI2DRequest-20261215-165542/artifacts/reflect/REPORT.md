# Plan review (shortened form: one fresh `reflect-reviewer`, no calibration or debate tiers)

Plan: ./TASK-WF-buildI2DRequest-20261215-165542.md. Spec: ./source.md. Mode: pre. Reviewer verdict: PASS. Counts: blocking=0 medium=11 note=8.

Coverage: every requirement of the request maps to a task (B1 to B16, the table U row groups, M10 and M15, the probe, the wrap-up, the carried open questions). Every path, dict name, `REF_PHRASES` key and cited code line the plan names exists and holds the text the plan says. No task changes a `.py` file outside `tests/`; no number is copied as a limit; no read step lets an author check their own text.

## Medium findings (follow-up candidates; none changes the plan, the executor applies them while running the tasks)

- M1. Tasks 1 and 2 name the wrong test lists for some rows. `MAP_CONDITIONS` and `SELECT_CONDITIONS` are checked against their own table row only. MS-D1 (unreadable map sentence, `map.md:22`) is in no row. B6 (ruling sentence) belongs in `SELECT_RULING_PHRASES` (`test_iteration_plan_protocol.py:350-356`) and MS-D13 (guarantees) in `SELECT_TEXT_PHRASES` (`:358-360`). Constraints allow `REF_PHRASES` and the other lists, so use the right home.
- M2. Task 7 names the heading wrongly: the code requires `Findings block` (`review.py:32, 49`); `review.py:86-88` also refuses a line that is not valid JSON; `iterplan.py:2052-2053` refuses a first line that is not a status line.
- M3. Task 15 IA-D2: `check_no_fixed_names` (`FIXED_SKILL_WORDS`, `test_iteration_plan_protocol.py:71, 822-833`) forbids the default skill names in `SKILL.md` and the refs. Say "the config loader supplies a default" without naming them.
- M4. Task 16: the tests read the installed skill folder in place, so a scratch copy is not seen by them; the probe must mutate the working tree and restore from backups outside the tree. The I-2d edits are uncommitted, so the byte comparison is against the working tree before the probe. The probe script must be `.sh`, not `.py`, or Task 17's "no `.py` outside `tests/`" check fails.
- M5. Task 16 needs one mutation per phrase added in Tasks 1 to 15, not only M10 and M15.
- M6. Table U decisions need a named ledger field: held or not held, with the reason.
- M7. Design copies: no task acceptance checks that the same hand edit is in both copies. Design sentences that B13 contradicts: `design-spec.md:97, 458, 639` and `docs/designs/sc-iteration-plan.md:95, 456, 637`.
- M8. "Three attempts per task, then stop and write it down" is not in the Constraints.
- M9. `cards.md:7` still copies the number 90 next to `quiet_seconds`; name the key only.
- M10. Sibling sentences no task names: `select.md:39` ends "(one of the two writes over a set value; the other is a ruled `assignee-remove`)", false once Status over `Backlog` counts; `answer` is also in the approver-or-cited list of `vocabulary.json:39-46`; `assign.md:26` and `:59` repeat the `person` wording and omit the quoted-words point.
- M11. Task 17 names M-3, M-4 and M-5 by id only. M-3: MAP-2 reads the issue state from `keys.tsv` while `select` reads the state after the live read (`selection.py:337-348`, `mapcheck.py:59`). M-4: `data/vocabulary.json:383-392` lists no `person` ruling under wave 5 although `select` reads it. M-5: `state.py:597, 947` and `qa.py:85` document a `NEXT wave=` line no code prints.

## Notes

- N1. IA-D4 cites `SKILL.md:119` for "read-only"; the claim is at command `:40` and guide `:491` (SKILL.md has "read-only" only at lines 66 and 72).
- N2. The user guide's iteration-plan section has no "never overwritten" sentence.
- N3. `iterplan.py:1770-1780` is the `live` verb's drift result (what B15 needs); `brief` and `ruling approve` are elsewhere.
- N4. `closeout.py:63-67` builds `WAIT_CODES` from the `"exit": 5` rows of `error-codes.json`; keep `exit` cells numeric or null and put prose in the other cells.
- N5. Existing pinned phrases sit inside sentences the tasks rewrite and must be updated with the ref text: `test_iteration_plan_protocol.py:352, 677, 678, 690, 703`.
- N6. The ledger stub carries a TODO line; remove it in Task 17. `git add .dev/tasks` is in Task 17 only.
- N7. `snapshot.md:19` names `E-ITER-RUN-LOCKED`, `-RUN-NOT-FOUND`, `-OVERWRITE-REFUSED`, raised in `state.py` and `iterplan.py`; add those to the snapshot reader's code list.
- N8. The plan-hash code Task 13 names is `state.py:337-361`.

Not checked by the reviewer: table U rows AL-D13, D16 to D21, IA-D11 to D23 and IA-D27 to D35; whether `check qa` has refusals beyond those it listed.
