## Round 2.5 follow-up: advocate responses to the invariant probe (condensed by the orchestrator)

Both advocates were sent the six probe findings that change grades (INV-005, INV-013, INV-012, INV-003, INV-008, INV-014) and verified each against the files.

| Probe finding | V1 advocate | V2 advocate | Agreed outcome |
|---|---|---|---|
| INV-005 (new `gh pr view` line in `settle.sh` is missing from `WRITE_VERB_CLASSIFICATION`; `test_every_write_verb_hit_is_classified` fails; Tasks 12 and 13 need the whole file to pass) | ACCEPT, new BLOCKING defect (`test_worker_contract.py:2815-2887`, `:4304-4313`; no task adds the entry; `gh issue view` is not matched) | ACCEPT, new BLOCKING defect (matches path, verb and exact stripped text; the terminal step needs a different failure handler, so the line text is new) | BLOCKING (new finding) |
| INV-013 (Task 3 adds `terminal:` to the template; `test_result_template_holds_every_field_and_parses` asserts the exact key set; changed only in Task 10, after Tasks 8 and 9) | ACCEPT, BLOCKING, same class as C-002 (`test_closeout_protocol.py:3919-3941`) | ACCEPT, BLOCKING, widens C-002 | BLOCKING, merged into C-002 |
| INV-012 (O9 tuple has one `phrase` string; a second key phrase can only be a limit) | QUALIFY, MEDIUM; fold into the C-007 repair; the only workable reading is an added limit | QUALIFY, NOTE; Task 12 says "two pins" and both can be limits; the wording "key phrase" is misleading | not blocking on its own; folded into the C-007 repair |
| INV-003 (the copy repair for C-001 conflicts with plan line 19 and design lines 21 and 256) | ACCEPT as repair scope of C-001; the exception must be carved into P:19, P:95, P:179 | ACCEPT as repair obligation within C-001 | part of the C-001 repair |
| INV-008 (`make lint` is only `ruff check`; CI runs `ruff format --check`; pre-commit runs ruff-format and shellcheck) | ACCEPT as fact, MEDIUM, widens C-006 | QUALIFY: `make lint` also runs `lint-architecture`; MEDIUM; does not weaken C-006 | MEDIUM, merged into C-006 |
| INV-014 (Task 13 lacks Tasks 10 to 12 as dependencies; Task 11's byte-copy criterion fails if the copy moves to Task 13) | QUALIFY: dependency list is a Note; the copy timing belongs to the C-001 repair (copy in Task 5 and again at the end of Task 13; Task 5's check must cover the whole tree) | QUALIFY: dependency gap MEDIUM; copy must happen before Task 11 and again after later source edits | dependency list: Note; copy timing: part of the C-001 repair |

Effect: the three HIGH UNADDRESSED probe items (INV-005, INV-013, INV-019) are accepted by both advocates and carried into the merged output as findings, so none remains unaddressed. INV-019 (the four repairs alone are not sufficient) is answered by adding INV-005 and INV-013 to the repair set.
