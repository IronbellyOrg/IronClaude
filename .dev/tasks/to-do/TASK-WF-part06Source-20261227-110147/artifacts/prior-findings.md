review: 1 of 4 (round after the coordinator's rejection)

# Re-review of TASK-WF-part06Source-20261227-105411: fail

Saved by the run from the reviewer's answer. C1, C5 resolved; C3, C6 partly; C2 open for replacement cases; C4 open.

- D1 Blocking (Decision), Tasks 3, 4 and 11: the match rule needs a criterion id, but 10 of 14 cases have old faults marked ac=scope; old reviews write T1.AC5, the experiment writes C5. Fix: use the ids of sides.criteria_ids in map.json, gate.json and the judge's answer; the judge writes scope for a broken constraint or task text; a scope fault must have a place and matches on the place alone; the match is done in code, with tests for a wrong criterion, a place outside the range, a scope fault and a fault with no place.
- D2 Blocking (Decision), Task 4: a correct finding that required output is missing has no line to quote, so it does not count and the side is accepted. Fix: for missing output the judge writes absent as the file and quotes the criterion or constraint word for word; the finding counts when that quote is in the text the judge was given; one test that it counts, one that a changed quote does not.
- D3 Blocking (Missing), Task 4, Phase 4 and Task 11: nothing writes the delivered-files list for a replacement case. Fix: every case, a replacement included, gets its entry in judge-delivered.json (an empty one too) and its fault list in gate.json before its own first grade; judge raises before any call when the case has no entry, with a test.
- D4 Blocking (Safety), Task 6 and Task 11: a second --record path starts at zero and pays again; a call stopped midway is not counted. Fix: one fixed record path, no --record option; each call, the second try included, is written to the record before it starts; the grade, its counted findings and the served model are written after it; test that a call stopped midway still counts.
- D5 Blocking (Safety), Task 1: host reads from a snapshot or a side's tree may follow a link. Fix: every host read of a file from a snapshot or a side's tree refuses a path any part of which is a link; one test with a linked test file.

Medium (not repaired): a path whose last part is a link cannot be deleted by a side; no stated result for a refusal; whole-copy removal not allowed by the wording; evidence file named by a criterion (issueSummary-202441 T1); a fault in two copies of a script; a grade lost when the second side of a pair fails. Notes: the word file name is not fixed; label C2 on the line limit is wrong.
