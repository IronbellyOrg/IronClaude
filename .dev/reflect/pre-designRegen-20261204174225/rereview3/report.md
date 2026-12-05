review: 5 of 5

(Persisted by the orchestrator from the reflect-reviewer agent, opus alias; condensed, with the findings block verbatim. This is an extra owner-ordered review after review 4.)

Candidate: .dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/TASK-WF-designRegen-20261205-001301.md (sha256 56569eddc57ceb7de7ecaf98a589a030fc427af68707b9f9d533344e7a255706)
Baseline: .dev/tasks/archive/TASK-WF-designRegen-20261204-231529/TASK-WF-designRegen-20261204-231529.md (sha256 38d82fda06cb40fa41748942409c6bf75ca0729e177fb30333ab8159f314d7aa)
Evidence: .dev/reflect/pre-designRegen-20261204174225/rereview3/diff-w.txt (24 lines, 6 hunks: slug; Task 1 readback bullet; Task 3 Never entry; Task 6 settlement_marks; Task 7 person-kept case; Task 8 Never test).

## Prior findings
- R4-N1: resolved. Task 7 says a person-kept terminal is "not released by the standing order (M4)", matching Task 1 line 39 and F10; Task 6 pins "`person-declined` and `person-kept` are set only when the person's own message orders", word for word with Task 1 line 35; Task 9 row B and acceptance still match the case name.
- R4-N2: resolved. The Never entry's scope clause is in parentheses in Tasks 3 and 8, identical in both; the pinned start of the entry is intact; the contract's Never bullet already uses parentheses inside entries.
- R4-N3: resolved. The retained-row sentence is lower case and identical in Tasks 1, 6 and 7; the tag sits outside the quoted phrases, so the substring checks are not affected.

## Findings
- F1 (Note): Task 1 tags the retained-row sentence "(N3)" while Tasks 6 and 7 tag the same rule "(M2)", and Task 1 still places a review label beside required wording. No substring check is affected; label only.
No new severe defect. Earlier fixes (O9 limit naming the line 446 clause, the line 446 test, the five Medium repairs, the second consent clause check) are unchanged and still in place.

## Verdict
PASS: all three ordered findings (N1, N2, N3) are resolved, every earlier fix still holds, the pinned Never phrase is intact and identical in Tasks 3 and 8, and the only new finding is one non-blocking Note.

## What was checked
The whole diff, the full candidate, review 4's report, spec lines 86, 110, 273 and 454, contract lines 444-457, tests/skills/test_worker_contract.py lines 5220-5530, and Grep checks on the candidate (old forms have 0 hits). No test was run.

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a row Orca shows `retained` gets `terminal-retained` with `not-releasable` (N3)", "refs": [], "claim": "Task 1 tags the retained-row sentence (N3) while Tasks 6 and 7 tag the same rule (M2), and Task 1 still places a review label beside required wording; no substring check is affected, so this is a label-only Note."}
{"prior": "R4-N1", "status": "resolved"}
{"prior": "R4-N2", "status": "resolved"}
{"prior": "R4-N3", "status": "resolved"}
```
