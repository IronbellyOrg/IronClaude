persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: unknown (self-report: OpenAI ChatGPT, model id not exposed)

# Tier 2 reviewer card — QA

**Verdict: FAIL — two blocking findings and one non-blocking Medium finding.**

| DONE | NEXT |
|---|---|
| Read the complete brief, plan, source spec and companion requirements. Checked task order, acceptance checks, existing code and tests, regeneration corrections, and coverage evidence. | Correct the two acceptance-order defects before execution. Record the coverage-accounting gap without treating it as missing implementation work. |

## Findings

### F1 — Blocking (Decision): Task 6 requires CLI tests to pass before Task 8 connects the helpers

Task 2 explicitly creates CLI tests for package validation and chain counting. Task 6 only adds internal helpers, yet its acceptance requires those tests to pass. Task 7 expressly confirms that the CLI tests remain red until Task 8, which changes the argument parser and connects the helpers.

Following the tasks in order therefore cannot satisfy Task 6’s acceptance check. This independently repeats the acceptance-order defect prohibited by the regeneration notes.

Evidence:
- `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md:55` names the tests as CLI tests.
- The same plan at lines **106–109** adds helpers but requires the package-validation and chain-count tests to pass.
- The same plan at lines **119** and **132** explicitly leaves CLI integration until Task 8.

### F2 — Blocking (Decision): Task 19 checks a file that Task 21 has not written

Task 19’s acceptance requires every wording disposition to be recorded in the pull-request notes. Task 21 owns writing that new file and depends on Task 19. The parenthetical reference to Task 21 identifies the later producer; it does not make the acceptance check pass when Task 19 completes.

This confirms the Tier 1 lead and repeats the regeneration rule against acceptance checks that require later work.

Evidence:
- `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md:287` requires the recorded dispositions.
- The same plan at lines **308–310** makes Task 21 depend on Task 19 and assigns creation of the notes to Task 21.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:241` expressly forbids this acceptance-order defect.

### F3 — Medium, non-blocking: The coverage inventory omits new parser requirements

The coverage inventory jumps from source line 242 to line 244. It contains no requirement row for source line 243’s new obligations: accepting both findings formats, using citation-based fallback keys, and reading block-less reports through the neighbouring contract. Its row for source line 247 also captures report ordering but omits the requirement to give the reviser every relevant report path.

These are omissions from the requirement inventory, not among its 19 unmatched rows. The plan substantially covers them, so this finding does **not** claim missing implementation work or independently fail the review.

Evidence:
- `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:243` and **247** contain the omitted obligations.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json:1793–1813` skips line 243; **1840–1849** retains only the ordering portion of line 247.
- Tasks 3, 10, 11 and 15 cover the relevant behaviour in the plan.

## Coverage and limits

I checked all 21 tasks against the 10 parsed requirements and the requirement-bearing source text. The original byte-output correction, same-task reviser twin copy, risks section, pull-request-note deliverable, body-hash permission gate, and report-order mapping are represented.

I did not promote the suggested Task 10 dependency finding: the plan does not require its fixtures to call `place`, so a definite failure from that missing dependency was not established.

**Recommendation:** Move Task 6’s CLI acceptance to Task 8 and Task 19’s notes acceptance to Task 21. No commands or tests were run, and no files were changed; the failures above are source-grounded predictions.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 6 requires Task 2's package-validation and chain-count CLI tests to pass, but only adds helpers. Task 7 explicitly says CLI tests stay red until Task 8 connects the helpers and adds the required flags.","refs":["REQ-1319002","REQ-1319008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":55,"line_end":55,"quote":"Add `test_cli_route_reads_lineage_from_the_package`, `test_cli_route_validates_the_package`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":109,"line_end":109,"quote":"The package-validation and chain-count tests of task 2 pass"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":119,"line_end":119,"quote":"`_cmd_route` still makes the old call until task 8, so the CLI route tests stay red until then."},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":132,"line_end":132,"quote":"`_cmd_route` validates the package (task 6)"}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 19's acceptance requires dispositions already recorded in artifacts/pr-notes.md, but Task 21 creates that new file and depends on Task 19. The check cannot pass when Task 19 completes.","refs":["REQ-1319010"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":287,"line_end":287,"quote":"has a recorded disposition in `./artifacts/pr-notes.md` (task 21)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":308,"line_end":308,"quote":"Depends on: Task 8, Task 9, Task 10, Task 12, Task 13, Task 14, Task 15, Task 19, Task 20"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":310,"line_end":310,"quote":"and the new file `./artifacts/pr-notes.md` inside this package. Write `./artifacts/pr-notes.md`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md","line_start":241,"line_end":241,"quote":"no acceptance bullet names a result that an earlier task cannot reach."}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: The coverage inventory omits source line 243's new findings-format, citation-key and block-less-report requirements; its line 247 row also omits supplying every report path. These are inventory omissions, not missing plan implementation.","refs":["REQ-1319003","REQ-1319007"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md","line_start":243,"line_end":243,"quote":"accept the `findings-v1` and the `findings-v2` fence"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md","line_start":243,"line_end":243,"quote":"a report with no findings block of either fence counts its Medium findings from the `finding_counts.medium`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md","line_start":247,"line_end":247,"quote":"the Medium brief names every report path that holds a listed id"},{"role":"spec","path":".dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json","line_start":1793,"line_end":1813},{"role":"spec","path":".dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json","line_start":1840,"line_end":1849}]}
```
reviewer_model_self_report: OpenAI ChatGPT; exact model identifier is not exposed in this session.

## Calibration (blind, calibrator class opus)

calibrated_confidence_C: 0.70

```yaml
calibration:
  per_finding:
    F1: 0.90
    F2: 0.88
    F3: 0.55
```
