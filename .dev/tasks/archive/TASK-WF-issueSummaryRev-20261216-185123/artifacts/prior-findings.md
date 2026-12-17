review: 2 of 3
verdict: FAIL

# Re-review report (condensed by the orchestrator from the reviewer's inline reply; the reviewer was read-only)

Candidate: `.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-184116/TASK-WF-issueSummaryRev-20261216-184116.md` (sha256 0545734ac830b803afa5e3f5dcda01185cd3ea1d100ed2d9c6c64b013c62fc52). Baseline: `.dev/tasks/archive/TASK-WF-issueSummary-20261216-181743/TASK-WF-issueSummary-20261216-181743.md`.

## Prior blockers

- B1 resolved. No ancestry check runs before `lineage`; the check after the run uses `subprocess` against the local `prod` branch.
- B2 resolved. The fix-cycle task now checks only the `/sc:release-testing` paragraph of `docs/user-guide/commands.md`.
- B3 resolved. Line 180 of the release skill is edited, tested and mutated.
- B4 open, narrowed to one unit: the release-prep notes still go only into the package index, on a false claim that the unit has no tracked ledger (see F1).
- B5 resolved. A test over the six unpinned legs is added and Task 13 cites it; every named phrase exists in `refs/prep-items.md` lines 37, 41, 45, 49, 53 and 57.

## Findings

- F1 | Blocking (Decision) | Constraints (plan line 24) and Task 13 (plan lines 229 and 233) | origin=changed. The plan says "The release-prep unit has no tracked ledger, so its notes live in the index of Task 13 only." The repository holds that ledger, titled "Findings ledger: issue 1387 (conformance review of /sc:release-prep)", at `.dev/tasks/done/TASK-WF-fixEveryFindingO-20261215-055052/artifacts/findings-ledger.md`, inside a finished task package like the release-testing and post-release ledger copies that Tasks 6 to 9 edit. It has one row per release-prep note the reader raised: R-01, R-04, R-06, R-08, R-10, N-06 and N-07 (lines 7, 10, 12, 14, 16, 25, 26). The orchestrator confirmed with `git ls-files --error-unmatch` that it is tracked. Consequence: the release-prep dispositions never reach that unit's ledger, which is the B4 defect for one unit, and Task 13's disposition "the ledger of issue 1387 is not on `origin/integration` (no change: nothing to edit)" is wrong. Fix: name that file as the release-prep ledger in the Constraints line; add a step that writes one dated line for each release-prep reader note into its row (R-01, R-04, R-06, R-08, R-10, N-06, N-07), keeping every status and count; change the "issue 1387 ledger" disposition to point at the tracked copy, and have the Task 13 index cite those rows.
- F2 | Medium | Task 11 | origin=changed. Task 11 changes `src/superclaude/commands/release.md` line 20 but no test reads that sentence and no mutation removes its exception clause. Fix: the command test also requires the exception in the line-20 sentence, and the mutation is added to the proof log.
- F3 | Medium | Task 2 Part B | origin=changed. The ninth leg, `scope`, has its stop instruction held by heading only (`refs/prep-items.md:69`); the one test only requires the word `pathspec`. Fix: add `scope` as a seventh case (`Not repairable by an edit` and `the owner decides what to do with it`), or record in Task 13 that `scope` stays held by `pathspec` only.
- F4 | Note | Task 2 Part B | the text says "one distinctive instruction phrase per leg" but four legs list two phrases.
- F5 | Note | Task 12 | the acceptance says "four reader-note lines" but lists three entries (CR-08 and CR-09 together).
- F6 | Note | Task 10 | "Reads first, all read-only" includes `git fetch`, which writes objects and a remote-tracking branch into the local clone.

## Not checked

The reviewer ran no command; F1's tracked status was confirmed afterwards by the orchestrator. The readers' original reports were not opened.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "The release-prep unit has no tracked ledger, so its notes live in the index of Task 13 only.", "refs": [], "claim": "A tracked release-prep ledger exists, so the release-prep dispositions must be written into it and not only into the package index."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Change all of: `SKILL.md` lines 117 and 180, `release.md` lines 20 and 52", "refs": [], "claim": "Release command line 20 is changed but not tested or mutated."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "parametrized over the six legs", "refs": [], "claim": "The scope leg keeps only a heading pin."}
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
{"prior": "B4", "status": "open"}
{"prior": "B5", "status": "resolved"}
```
