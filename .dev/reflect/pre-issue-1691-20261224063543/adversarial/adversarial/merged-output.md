<!-- Provenance: base is variant 1 (analyzer card, variant-1-original.md), including the header below and all finding ids and severities. Two additions follow refactor-plan.md; each is marked where it starts and ends. -->
persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6
model_observed: claude-gw-tier1b[1m]

# Plan review card: analyzer lens (root cause and design)

**Verdict: one blocking gap.** The plan fixes the fault the issue describes for tests that are skipped one at a time. It misses tests that become skipped because their whole file skips.

**Root cause, confirmed.** The comparison loop (`scripts/ci_selection.py:1121-1132`) accepts a name that exists on only one side without reading its result. The plan changes the right place.

**F1 (blocking): a file that skips as a whole is invisible to the comparison.**
- A file-level `pytest.skip(..., allow_module_level=True)` or `pytest.importorskip` produces no test ids. The recorder only lists the file under `skipped_files` (`tests/ci_support/record.py:136-141`).
- The comparison reads outcomes only for collected ids (`record.py:311-329`) and never reads that list.
- Example: a passing test moves to a renamed file that skips as a whole, and the old and new names are both listed as expected. The old name gets an "expected" note, the new name gets "unused expected entry", and the command exits 0.
- This is the fault the issue asks to close, and no task in the plan covers it. The repository already has test files that skip this way, for example `tests/observe/test_keys_spike.py:16`.
- Fix: have the comparison read the candidate's skipped-file list. Refuse a listed name, or the new side of a rename line, whose file is newly skipped there. Add an acceptance check and a test for it.
<!-- Provenance: added by refactor-plan.md change 2; source: invariant-probe.md (INV-002, INV-003, INV-004). Start. -->
- Debate outcome, the rule for this fix must:
  - for a rename line, check the new id's file, not the text before the first `::` of the whole line, which is the old file (INV-002);
  - read every candidate record of the lane group, because each shard writes its own skipped-file list (INV-004);
  - fire whatever the ledger (the list of approved test changes) says, because an approved row on the old id would otherwise silence it (INV-003).
<!-- Provenance: change 2 end. -->

**F2 (not blocking): a moved test is treated as new.** A skipped test that moves to another lane (a separately run group of tests) is refused even with an approved "move" row in the ledger (the list of approved test changes). The plan states this limit, and the ledger has no such row today. The test is not actually new, though. It could be told apart by checking whether any lane in the baseline already had it with the same result.

**F3 (minor): where to split a rename line is not stated.** This matters when a test's parameter itself contains ` -> `. Splitting at the first arrow would silently read a real rename as a plain entry.

**What I checked and found sound:**
- Existing comparison tests (`tests/ci_support/test_selection_check.py:791-1124`) use results and entries that the new rules should leave unchanged.
- A search outside `.dev` found no other caller of the two changed functions beyond the compare command and tests.
- Rename chains and name swaps cannot hide a difference under the stated "old only in baseline, new only in candidate" condition.
- Two tests merged into one can still be accepted, with one rename line plus one plain line.

**Not checked:** I ran no tests or commands. The code index was stale, so I used direct reads and text searches.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"A test file that skips as a whole yields no ids, and the plan never reads the skipped-file list: with old and new names listed plainly, a passed test renamed into such a file still exits 0.","refs":["REQ-1691001","REQ-1691003","REQ-1691005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/TASK-WF-issueSummary-20261224-063239.md","line_start":65,"line_end":65,"quote":"a test that is only in the candidate"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/TASK-WF-issueSummary-20261224-063239.md","line_start":72,"line_end":76},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/source.md","line_start":53,"line_end":55}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The per-lane new-test rule refuses a skipped test that only moved lanes, even with an approved move row, although it is not new; a check against all baseline lanes would tell the two apart.","refs":["REQ-1691003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/TASK-WF-issueSummary-20261224-063239.md","line_start":24,"line_end":24},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/source.md","line_start":13,"line_end":13,"quote":"Existing approved changes must keep working outside that rule."}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 does not say which ' -> ' to split at, so a rename of an id whose parameter holds an arrow could be read as a plain entry; no acceptance check covers that case.","refs":["REQ-1691002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/TASK-WF-issueSummary-20261224-063239.md","line_start":30,"line_end":36}]}
```

reviewer_model_self_report: I am running as claude-gw-tier1b[1m].

<!-- Provenance: added by refactor-plan.md change 1; source: variant 2 (qa card, variant-2-original.md), "Coverage and acceptance checks". Start. -->
## Coverage record

- All five parsed requirements (REQ-1691001 to REQ-1691005) have observable checks in the plan.
- `tests/ci_support/test_selection_check.py:821-839` guards approved changes: a changed result under an unchanged name is accepted when an approved row covers it.
- This does not mean the checks are complete. The whole-file skip case (F1) and the arrow-in-a-test-name case (F3) have none.
<!-- Provenance: change 1 end. -->
