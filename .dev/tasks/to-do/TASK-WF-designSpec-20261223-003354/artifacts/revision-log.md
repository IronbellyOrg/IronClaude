# Revision 3 log

- old package: TASK-WF-designSpec-20261223-002508
- new package: TASK-WF-designSpec-20261223-003354
- old plan sha256: 126792c0b561f07629f92d837881eed1c683c7cb0954d6d8e11d76bedccc145a
- review report: .dev/reflect/pre-handoffV2plan-20261222223804/rereview-2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 18, "note": 7}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:G1", "action": "applied", "reason": "Task 10: the write_run_tiers sentence now has its subject, says it never calls validate_tiers on its output because that rejects an empty list, and limits the satisfy-its-keys rule to non-empty lists."}
{"id": "R1:G2", "action": "applied", "reason": "Task 12: Task 11 is added to the Depends line, and the opener test now allows only the capture and reduce code of Task 4 (called only by prepare) and intake.rehash_prefix of Task 11, all in intake.py."}
{"id": "R1:G3", "action": "applied", "reason": "Task 12: the DD-12 clause now says the departure is listed in the revision section of ./source.md that the replacement step records, cited G3."}
{"id": "R1:G4", "action": "applied", "reason": "Task 28 acceptance criteria: the nine-heading check counts document headings only, and the '## Fix map' heading of the revise-mode instruction and its example are excluded."}
{"id": "R2:F4", "action": "applied", "reason": "Task 12 body: one sentence makes this task add the single helper that reads the test roles file, agents folder and briefs folder from the click context object, and every verb uses it."}
{"id": "R2:F5", "action": "applied", "reason": "Tasks 15 and 28: the clean-review read line is fixed as a line starting 'Read:' that names at least one frozen.jsonl range, tested in Task 15 and required and checked in the Task 28 reviewer brief."}
{"id": "R2:F6", "action": "applied", "reason": "Task 16 names the agent lookup and the brief source, and the run-folder path checks now cover assemble (Task 16) and round open (Task 17)."}
{"id": "R2:F7", "action": "applied", "reason": "Task 17: the re-dispatch skips a fallback already seated in the round, and the 1-of-3 test asserts the retry names no such model."}
{"id": "R2:F8", "action": "applied", "reason": "Task 9 states the gaps content and tests it, and Task 17 makes fallback_document and gaps read the open blocking ids from ledger.json."}
{"id": "R2:F9", "action": "applied", "reason": "Task 4: the 20,000-character prompt exemption now says Budget.line_cap still wins in frozen.jsonl and full prompts stay in facts.json up to 8,000, and the line-cap test adds a 12,000-character last prompt."}
{"id": "R2:F10", "action": "applied", "reason": "Task 13: a repair that fails only on caps gets contract.trim and one re-check before the fallback, with a matching assembler test."}
{"id": "R2:F11", "action": "applied", "reason": "Task 8: each section's budget counts its heading line, and the maximum-budget final document is asserted to have exactly 111 non-blank lines."}
{"id": "R2:F12", "action": "applied", "reason": "Task 2: the RunState key list now names every key of section 6.1 and adds the redactions counter that the Task 9 header reads."}
{"id": "R2:F13", "action": "applied", "reason": "Task 4: the sniff rule is now n at least 1 and at least 90% of the first min(20, n) non-empty lines, keeping the 17-of-20 and 18-of-20 tests and adding a valid 5-line case."}
{"id": "R2:F14", "action": "applied", "reason": "Task 13: models.jsonl rows use a local ROW_KEYS tuple in handoff/, and only the test compares it with calls.ROW_FIELDS."}
{"id": "R2:F15", "action": "applied", "reason": "Task 20 criteria: the OD-14 wait is narrowed to Tasks 32 to 35, and Tasks 21 to 24 use fixture arms."}
{"id": "R2:F16", "action": "applied", "reason": "Task 28 criteria: the research-file test is replaced by a one-time grep recorded in ./artifacts/t28-research-check.md."}
{"id": "R2:F17", "action": "applied", "reason": "Tasks 31 and 37: each gets a criteria bullet that records make lint, make test and make verify-sync results in an artifacts file."}
```
