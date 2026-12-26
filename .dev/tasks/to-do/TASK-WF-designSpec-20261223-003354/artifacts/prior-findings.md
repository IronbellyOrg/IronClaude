review: 3 of 4

# Review 3 of 4: plan TASK-WF-designSpec-20261223-002508 against TASK-WF-designSpec-20261223-000648

Saved by the orchestrator from the reviewer's returned report (the reviewer had no Write tool). The diff the reviewer used is `diff-w.txt` in this folder (15 hunks). Baseline: `.dev/tasks/archive/TASK-WF-designSpec-20261223-000648/TASK-WF-designSpec-20261223-000648.md`. Candidate: `.dev/tasks/to-do/TASK-WF-designSpec-20261223-002508/TASK-WF-designSpec-20261223-002508.md`. Prior report: `.dev/reflect/pre-handoffV2plan-20261222223804/rereview-1/REPORT.md`. The reviewer's full evidence block (BEFORE and AFTER text of each hunk and the self-check) is in the worker's run record; the verdicts and findings follow.

## Prior blocking findings

- F1 (fix-map format): resolved. The new Task 13 text asks for a `## Fix map` heading and a `fixmap-v1` fence with one JSON line per row keyed by the ledger row id; `findings.py:57` (`_HEAD_FIXMAP`), `findings.py:49-101` and `parse_fixmap` (`findings.py:392-453`) accept that form; the ledger row ids are `L<n>` (`ledger.py:220`, `ledger.py:555`), and `draft-2.md` is written without the fix-map section so it passes mode `draft`.
- F2 (unproven models in run tiers and fallbacks): resolved. Task 10 keeps only models with `route_ok` true; `resolve_slot` builds `fallbacks` from the run tiers (`panel.py:540`, `panel.py:575`); Task 15 ends a round DEGRADED when fewer than 3 reviewers or a skipped slot; Task 17 re-dispatches only to a proven model.
- F3 (log reader rule): resolved. Task 11 hashes the prefix only through `intake.rehash_prefix`; Task 12 says `prepare` is the only verb that reads log content. The departure from DD-12 is not yet listed in Revision 1 of `./source.md` (follow-up, G3).

## New findings

No new blocking finding. G1 to G4 are Medium (follow-up candidates), G5 to G7 are Notes:

- G1 (Task 10): `validate_tiers` (`panel.py:295-297`) rejects an empty model list, so a `write_run_tiers` that validates its own output would break the below-minimum `route_unproven` checks of Task 16; the new Task 10 sentence also lacks its subject (form).
- G2 (Task 12): the stated test reads that `intake.rehash_prefix` is the only other opener of the log, but `intake.capture` (Task 4) opens it too, and Task 12's Depends line omits Task 11 where `rehash_prefix` is added.
- G3 (Task 12 and the Constraints): the departure from DD-12 must be listed in Revision 1 of `./source.md` for the Constraints rule to hold; the design text itself requires a prefix re-hash at publish (section 5.3, section 7.3) and says only `prepare` reads the log (DD-12).
- G4 (Task 28): the new brief check needs the string `## Fix map` in the assembler brief while the older check wants exactly the nine model section headings; the heading test must count only the headings requested for the document.
- G5 (Task 15, Note): the 2-model `tier4` test must contain `grok-4.7` to produce a skipped slot.
- G6 (Task 13, Note): "the next model of the seat list" does not say unproven models are skipped.
- G7 (Task 11, Note): the Task 11 text names `intake.py` in the body but not in its first sentence.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"id": "G1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the committed all-unproven file then yields empty run tiers, so its tests use proven fixtures", "refs": [], "claim": "An empty run tier list fails validate_tiers, so a write_run_tiers that validates its own output would break the below-minimum route_unproven checks of Task 16."}
{"id": "G2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "that `intake.rehash_prefix` is the only other code that opens the log file", "refs": [], "claim": "intake.capture also opens the log, and Task 12 does not depend on Task 11 where rehash_prefix is added, so the stated test reads wrongly as written."}
{"id": "G3", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "this departs from DD-12 and is not yet listed in Revision 1 of `./source.md`", "refs": ["DD-12"], "claim": "Constraints line 19 makes Revision 1 the only place a departure from the design is valid, and this departure is not listed there, so the owner must record it."}
{"id": "G4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "its example passes `findings.parse_fixmap` with `ok` true (F1)", "refs": [], "claim": "The new brief check needs the string `## Fix map` in the brief while the older check wants exactly the nine model headings, so the heading test must exclude the example."}
{"id": "G5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a 2-model `tier4` with a draft written by `grok-4.7` ends the round DEGRADED with the skipped slot recorded (F2)", "refs": [], "claim": "The test only produces a skipped slot when the 2-model tier4 contains grok-4.7, which the text does not say."}
{"id": "G6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "attempt 3 on the next model of the seat list", "refs": [], "claim": "The seat-list wording does not say unproven models are skipped, though Task 16 prints only proven ladders."}
{"id": "G7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "which this task adds to `intake.py`", "refs": [], "claim": "Task 11's file list names publish.py and its test but not intake.py, which it changes."}
```
