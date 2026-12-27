review: 3 of 4

## In plain words

Background: this is the third review of the work plan for issue 1170 (the owner's standing rule that a reviewed plan is built without asking trusts a review result file that the worker can write). It checks only the lines changed since the second review and that review's three blocking problems.
What each answer does: No answer needed. All three blocking problems are fixed and no new one was found, so the verdict is PASS.
Risks: the new, stricter rule will probably send many genuine passing reviews to the owner (finding R1). Nothing was run; this is a read-only review.

## Step 1: evidence

BEFORE (baseline)

```text
< slug: TASK-WF-issueSummaryR2-20261225-032704
< Create `src/superclaude/cli/coordinator.py` with a Click group `coordinator` holding one command, `plan-check`, and register it in `src/superclaude/cli/main.py` after the `coordinator-standing` registration at lines 608 to 610, in the same deferred-import form. Add `coordinator` to `EXPECTED_TOP_LEVEL_COMMANDS` in `tests/cli/test_cli_registration.py` (the set that starts near line 33; its comment gives the count, which rises by one).
< The command answers one question: may the build of this plan start under standing order O1. Call form: `superclaude coordinator plan-check --plan <plan file> --review <result file>`. It prints exactly one closed word and exits 0 only for `pass`; every other word exits 1. It prints no text from either file.
< - `input_sha256.tasklist` differs from the sha256 of the plan file's bytes as they are now: `plan-changed`.
< Create `tests/cli/test_coordinator_plan_check.py`. Each case builds, in pytest's temporary directory, two separate git trees (`git init`): one standing for the coordinator's checkout and one for the worker's worktree holding a plan file, and runs the command with the current directory set as the case needs. Cases:
< - a result in the coordinator's tree, with its own `report_path` and `audit_log_path` beside it, zero blocking findings and the plan's present sha256, prints `pass` and exits 0;
< - the same result after one byte of the plan changes prints `plan-changed`;
< - `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/test_cli_registration.py -q` passes, output saved to `./artifacts/t2-test.log`.
< Edit `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`. Keep its "Scaffolding" line. In the Purpose line, say that the review which needs no ask is the one the coordinator ran itself. In the Commands line, drop the "not built yet" note for `superclaude coordinator plan-check` and keep it for `superclaude coordinator state`. In the "Ends when" line, replace both "on disk" wordings and the words `the coordinator read that passing result itself` with the coordinator's own review run and a `plan-check` that exits 0. Add one line that starts `Steps under standing order O1:` and gives the order of work as one sentence chain: the coordinator names a new folder inside its own checkout that does not exist yet; runs `/sc:reflect --mode pre --spec <package>/source.md --tasklist <plan> --output <that folder>` itself; in the same turn runs `superclaude coordinator plan-check --plan <plan> --review <that folder>/return-contract.yaml` from its own checkout; sends `/sc:implement <plan>` only when the command exits 0; on `review-not-pass` the fix cycle of the order runs and the review and the check are repeated on the repaired plan; on `plan-changed` the review is run again; every other word goes to the owner as a missing review. The line also says that a result file the worker names, or one found later, is never passed to the command.
```

AFTER (candidate)

```text
> slug: TASK-WF-issueSummaryR2-20261225-042012
> Create `src/superclaude/cli/coordinator.py` with a Click group `coordinator` holding one command, `plan-check`, and register it in `src/superclaude/cli/main.py` after the `coordinator-standing` registration at lines 608 to 610, in the same deferred-import form. Add `coordinator` to `EXPECTED_TOP_LEVEL_COMMANDS` in `tests/cli/test_cli_registration.py` (the set that starts near line 33; its comment gives the count, which rises by one). Add the new command to the release test catalogue too, or `tests/skills/test_release_testing_coverage.py` fails (M2): in row G08 of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (line 12) add `cli:coordinator` to the covers cell and `src/*/cli/coordinator.py` to the paths cell; in `docs/testing/release/G08-coordination.md` add one heading `#### cli: coordinator` just before `#### cli: coordinator-standing` (line 96), with an entry in that entry's form whose Do block only runs `superclaude coordinator plan-check --help`.
> The command answers one question: may the build of this plan start under standing order O1. Call form: `superclaude coordinator plan-check --plan <plan file> --review <result file> --plan-sha256 <hex>`. It prints exactly one closed word and exits 0 only for `pass`; every other word exits 1. It prints no text from either file. `<hex>` is the plan's sha256 as the coordinator recorded it itself before that review run (M1).
> - `--plan-sha256` is missing or is not 64 hexadecimal characters: `plan-hash-invalid` (M1).
> - The plan file's bytes as they are now do not have the `--plan-sha256` value, or `input_sha256.tasklist` is a 64-character hexadecimal value that differs from it: `plan-changed`. Any other or absent `input_sha256.tasklist` is ignored (M1).
> - One of `needs_human_decision`, `user_decision_required`, `cannot_validate_without_user_input`, `input_drift_detected` or `blocked_by_low_confidence` is not the boolean false (true, absent and any other type all count, because unknown is not no), or `status` is `partial` and `citations_dropped` is not the integer 0: `review-needs-person` (M3).
> Create `tests/cli/test_coordinator_plan_check.py`. Each case builds, in pytest's temporary directory, two separate git trees (`git init`): one standing for the coordinator's checkout and one for the worker's worktree holding a plan file, and runs the command with the current directory set as the case needs. Every case passes the plan's present sha256 as `--plan-sha256` unless it says otherwise (M1). Every result holds the five flags of the checks as boolean false and `citations_dropped: 0` unless the case says otherwise (M3). Cases:
> - a result in the coordinator's tree, with its own `report_path` and `audit_log_path` beside it, zero blocking findings, prints `pass` and exits 0, once with `input_sha256.tasklist` null and once with it equal to the plan's sha256 (M1);
> - the same result after one byte of the plan changes, still given the earlier `--plan-sha256`, prints `plan-changed`, and so does a 64-character `input_sha256.tasklist` that differs from the unchanged plan (M1);
> - a missing and a shortened `--plan-sha256` each print `plan-hash-invalid` (M1);
> - each of the five flags set to true, one flag absent, one flag written as the string `"false"`, and a `partial` result with `citations_dropped: 1` each print `review-needs-person`, while a `partial` result with `citations_dropped: 0` prints `pass` (M3);
> - `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/test_cli_registration.py tests/skills/test_release_testing_coverage.py -q` passes (M2), output saved to `./artifacts/t2-test.log`.
> Edit `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`. Keep its "Scaffolding" line. In the Purpose line, say that the review which needs no ask is the one the coordinator ran itself. In the Commands line, drop the "not built yet" note for `superclaude coordinator plan-check` and keep it for `superclaude coordinator state`. In the "Ends when" line, replace both "on disk" wordings and the words `the coordinator read that passing result itself` with the coordinator's own review run and a `plan-check` that exits 0. Add one line that starts `Steps under standing order O1:` and gives the order of work as one sentence chain: the coordinator names a new folder inside its own checkout that does not exist yet; records the plan's sha256 with `sha256sum <plan>` before each review run, a repaired round included, and keeps that value in its own session, never in a file (M1); runs `/sc:reflect --mode pre --spec <package>/source.md --tasklist <plan> --output <that folder>` itself; in the same turn runs `superclaude coordinator plan-check --plan <plan> --review <that folder>/return-contract.yaml --plan-sha256 <that value>` from its own checkout; sends `/sc:implement <plan>` only when the command exits 0; on `review-not-pass` the fix cycle of the order runs and the review and the check are repeated on the repaired plan; every other word, `plan-changed` included (M1) and `review-needs-person` too (M3), goes to the owner as a missing review. The line also says that a result file the worker names, or one found later, is never passed to the command.
```

## Prior blocking findings

- **M1 (the check compared against a field the review often leaves empty, with unlimited reruns): resolved.**
  - The coordinator now records the plan's sha256 (a fingerprint of the file) before each review run, keeps it in its session and passes it to the command.
  - A missing or badly formed value prints its own word.
  - A full but different fingerprint inside the result still refuses.
  - `plan-changed` now goes straight to the owner, and the tests match.
- **M2 (the full test run failed for the new command): resolved.** The plan adds the catalogue entry, the file path, the step heading and the coverage test to Task 2's test command. I checked that line 12 is row G08, line 96 is the named heading, and the test reads exactly these things (`tests/skills/test_release_testing_coverage.py:174-250`).
- **M3 (a review that asks for a person could still start the build): resolved.**
  - All five "needs a person" flags are checked strictly, after the blocking count.
  - An absent flag counts.
  - A partial result with dropped citations never passes, while a clean partial result still can.
  - Each flag and the absent case are tested.

## Findings

**R1. Medium, origin=changed: many genuine passing reviews will go to the owner.**
- The new rule treats an absent flag as "needs a person", and review results often leave flags out.
  - `.dev/reflect/pre-TASK-WF-issueSummary-20261224-193623-20261224193716/return-contract.yaml:25` holds only one of the five.
  - `.dev/reflect/pre-issueSummaryR1-20261224200900/return-contract.yaml` holds none.
- I searched the 12 plan-review results dated 24 and 25 December. 8 lack at least one flag, and only 1 would get past the new check. The others lack a flag, or are partial with dropped citations, or both.
- It is not blocking. It fails closed (the owner is asked), no requirement sets a pass rate, and the second review left both rules to the plan.
- Possible fix: say in the plan that this is expected, or give an otherwise passing result with absent flags one rerun before asking.

**R2. Medium, origin=changed: no test holds the new fingerprint step in the coordinator's page.**
- Task 4 now requires recording the fingerprint before each review run. The page assertions it asks for check only the command name, the exit-0 wording and the absence of "verbs not built yet".
- A later edit could move the recording after the review and no test would fail.
- Possible fix: add one assertion for `sha256sum` and "before each review run".

**R3. Note, origin=changed: one list in the step file stays outdated.** `docs/testing/release/G08-coordination.md:3` lists the covered names, and Task 2 adds the heading but not `cli:coordinator` to that line. The coverage test does not read it.

**R4. Note, origin=changed: the review's finding numbers were left in the plan text.**
- `source.md` uses M1 to M13 for the first review's findings, so "(M1)" and "(M3)" are ambiguous.
- Two of them sit inside the text for the coordinator's installed page, where an implementer could copy them.

## What I covered

- **Read:** the supplied diff, the whole revised plan, lines 48 to 122 of the earlier plan, the second review report and `source.md`.
- **Checked in the checkout:**
  - the release catalogue, the G08 step file and the coverage test;
  - section 9.1 of the review skill;
  - lines 336 to 344 of the worker contract;
  - the plan approval page.
- **Searched:** past review results, and the tests for anything else pinning row G08 or a second copy of the catalogue under `plugins/`. I found neither.
- **Not done:** I ran no tests or commands, so I do not know whether the coverage test passes today. I did not re-grade the second review's Medium and Note findings.

## Self-check

The search tool found the quoted AFTER phrases in the revised plan (lines 6, 52, 54, 60, 68, 69, 74, 79, 80, 81, 84, 92, 123). It found the BEFORE phrases in the earlier plan (lines 6, 52, 54, 67, 72, 77, 78, 88, 119). The roles are not swapped. The changed text agrees with the Goal, Task 3 and the constraints.

verdict: PASS

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn

(The 2 are R1 and R2, both deferred as follow-ups.)

counts: blocking=0 label_high=0 medium=2 note=2

follow-up candidates:
- R1 (Medium): absent flags and dropped citations will send many genuine passes to the owner.
- R2 (Medium): the fingerprint recording step has no test.
- R3 (Note): the step file's list of covered names is not updated.
- R4 (Note): review finding numbers were left in the plan text.

## Findings block

```findings-v1
{"id": "R1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "(true, absent and any other type all count, because unknown is not no)", "refs": ["Task 2"], "claim": "Review results often omit one of the five flags or are partial with dropped citations, so many genuine passing reviews will be sent to the owner."}
{"id": "R2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "records the plan's sha256 with `sha256sum <plan>` before each review run", "refs": ["Task 4"], "claim": "No planned assertion pins the fingerprint recording step on the coordinator's page, so it could be dropped or moved without a test failing."}
{"id": "R3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "add one heading `#### cli: coordinator` just before `#### cli: coordinator-standing` (line 96)", "refs": ["Task 2"], "claim": "The covered-names line at the top of the step file is left without cli:coordinator."}
{"id": "R4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`plan-changed` included (M1) and `review-needs-person` too (M3)", "refs": ["Task 4"], "claim": "Ambiguous review finding numbers may be copied into the installed coordinator page."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
```
