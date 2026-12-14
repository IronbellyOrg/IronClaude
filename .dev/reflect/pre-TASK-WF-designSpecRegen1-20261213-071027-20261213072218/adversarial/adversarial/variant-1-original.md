persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b

# Reviewer card: Tier 2 reviewer 1 of 2, UC-1 pre-execution audit

**Plan:** `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md` (21 tasks)
**Spec:** `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md`, plus the normative companion `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md` (MR)
**Lens:** analyzer
**Verdict:** two blocking findings (F1, F2). Both are acceptance checks that cannot pass at the task where they are stated. F3 to F5 are Medium and F6 and F7 are Notes.

## What I checked

- **Regeneration notes F1 to F8.** The plan fixes each of them: a route line only for `--route medium` with a byte-equal golden guard (task 3 and task 9), twins copied in the same task, parser shapes (task 3 and task 10), a Risks section, `pr-notes.md` (task 21), the four agent hash pins with the issue 769 yes (task 20), and the id order (task 10). The Medium and Note points are also handled: a tests-first phase, the verification list in the last task's acceptance, the stale lines 83 and 88, and the `ValueError` conversion. Every task has a `Covers:` line.
- **Code and test citations.** These all match the files:
  - `remediate.py`: `ROUTES` at 36, `ID_RE` at 38, `REGEN_CAP` at 68, `route` 71-112, `_cmd_route` 125-136, `_tasks` and `_check_tree` 150-168, `_read_regenerations` 587, its callers at 659 and 736, `tasks_dir` at 656, and the contract write at 758-763.
  - Tests: lines 20-185 and 1091-1200 of `tests/skills/test_workflow_remediation.py`; the O8 row at `tests/skills/test_worker_contract.py:4592-4601` and `_check_standing_orders` at 4632; the body pins in `tests/agents/test_agent_frontmatter_policy.py` (277, 281, 282, 290, `_OWNER_YES` at 50); `tests/commands/test_workflow_command.py:93-103`.
  - Prose: the eleven S2 files (line numbers match task 17's list); SKILL.md lines 95, 101, 109, 115 and 117; `return-contract.md` lines 20, 24, 27, 33 and 47; the reviser agent lines 3, 15, 19, 30 and 35.
- **Route rows R1 to R9 and the five scenario sequences.** I hand-evaluated them against the plan's row text and they give the listed routes. The stop-definition phrase count stays at 2 after the task 12 rewrite of line 84, because line 91 keeps its copy. The task 18 O8 text contains all three new pinned limits. No other tracked file carries the old O8 or "cap of 3" wording.
- **Tier 1 leads.**
  - G1 is confirmed (F1).
  - G2 is refuted. `place` with the default route already writes `artifacts/prior-findings.md` today (`remediate.py:748`), so the `medium-ids` loop fixture does not need task 9.
  - G3 is confirmed as a Note (F7).
  - G4 is not a defect.
  - The risk register entries I rechecked hold.
- **New defects the Tier 1 excerpt missed:** F2, F3, F4, F5 and F6.

## Findings

**F1 (blocking).** Task 19's third acceptance bullet (plan line 287) requires every other old-wording copy to have a recorded disposition in `./artifacts/pr-notes.md`. Task 21 writes that file (plan line 310), and task 19 depends only on task 16 (line 280). The plan's own Constraints rule (line 24) forbids an acceptance bullet that names a result an earlier task cannot reach. This is the same fault as first-review finding F2.

**F2 (blocking).** Task 6's first acceptance bullet (plan line 109) says "the package-validation and chain-count tests of task 2 pass". Those tests are CLI tests: `test_cli_route_validates_the_package` and `test_cli_route_derives_the_cycle_count` (plan line 55). Task 6 gives its helpers no names, and task 2 calls only `_read_contract_key` directly, so the tests cannot reach the helpers any other way. The `route --package` flag is wired only in task 8, where `_cmd_route` first calls the validator (plan line 132). The old-package bullet (line 110) has the same problem. At task 6 the tests still fail with an argparse error.

**F3 (Medium).** Task 12's prose edits only REF line 88 (plan line 187). REF lines 90 and 91 still say "(on the regenerate route repeat `--supersedes <old-id> --route regenerate ...`)". MR section 6 (merged-requirements.md line 303) requires both lines to change, and MR step 9 (line 216) warns that on a later placed package those flags overwrite `remediation_route` and `supersedes` (`remediate.py:644-652`). Task 12 says "apply MR sections 4.3 and 6", so the edit is covered by reference. Nothing lists it and no acceptance check or task 4 pin covers it. A literal reading of line 90 or 91 would corrupt the chain after the regenerate-then-surgical path, which is now the common one.

**F4 (Medium).** Task 11 does not list the REF line 67 Output change, from "one line per blocking id" to "one line per id in the brief" (MR 4.2, merged-requirements.md line 242). Task 15 teaches the agent that Medium wording, and the new fix-map check needs equal ids. The ref would otherwise say "one line per blocking id" for a Medium brief.

**F5 (Medium).** Task 21 has no `Depends on` entry for task 18 (plan line 308). Task 18 depends only on task 4 (plan line 267), and no other chain reaches it. Task 21's first acceptance bullet runs `tests/skills/test_worker_contract.py`, which needs the O8 edit from task 18. A dependency-respecting order could run task 21 first.

**F6 (Note).** Task 3's acceptance (plan line 72) refers to "the two recorded first-review reports named above". The task names one report path, `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md`, and I confirmed it exists with a `findings-v2` block at lines 186-188. This is a dangling reference.

**F7 (Note).** Task 21's acceptance bullet `git diff --stat origin/integration -- <four test files>` states no merge base (plan line 315). It copies the design's check. If `origin/integration` has moved on, the diff can show other authors' changes.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 19 acceptance requires dispositions recorded in ./artifacts/pr-notes.md, a file task 21 writes; task 19 depends only on task 16, so the bullet cannot pass where stated and breaks the plan's own no-forward-result rule.","refs":["REQ-1319010"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":287,"line_end":287,"quote":"has a recorded disposition"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":280,"line_end":280,"quote":"Depends on: Task 16"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":310,"line_end":310,"quote":"Write `./artifacts/pr-notes.md` with plain bullets"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":24,"line_end":24,"quote":"no acceptance bullet may name a result that an earlier task cannot reach"}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 6 acceptance says the package-validation and chain-count tests of task 2 pass, but those are CLI route tests that need the --package wiring of task 8, so the check cannot pass at task 6.","refs":["REQ-1319002","REQ-1319008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":109,"line_end":109,"quote":"The package-validation and chain-count tests of task 2 pass"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":55,"line_end":55,"quote":"`test_cli_route_validates_the_package`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":132,"line_end":132,"quote":"`_cmd_route` validates the package (task 6)"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":125,"line_end":136,"quote":"def _cmd_route(args):"}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 12 lists only REF line 88 for the link-flag rule; MR section 6 also changes lines 90 and 91, which still say to repeat the regenerate link flags and would overwrite remediation_route and supersedes on a later placed package.","refs":["REQ-1319006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":187,"line_end":187,"quote":"the sentence at line 88 that the final verdict call"},{"role":"spec","path":".dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md","line_start":303,"line_end":303,"quote":"the link flags repeat only when the final package is the regenerated package itself"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":90,"line_end":90,"quote":"(on the regenerate route repeat `--supersedes <old-id> --route regenerate --finding-counts '<json>'` in this call)"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 11 does not list the REF line 67 Output change to one line per id in the brief (MR 4.2); the ref would keep one line per blocking id for a Medium brief while task 15 and the fix-map check use brief ids.","refs":["REQ-1319003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":173,"line_end":173,"quote":"apply MR section 6 word for word"},{"role":"spec","path":".dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md","line_start":242,"line_end":242,"quote":"one line per id in the brief"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":67,"line_end":67,"quote":"one line per blocking id"}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 21 has no dependency on task 18 (nor any chain reaching it), yet its acceptance runs tests/skills/test_worker_contract.py, which needs the O8 edit of task 18.","refs":["REQ-1319002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":308,"line_end":308,"quote":"Depends on: Task 8, Task 9"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":267,"line_end":267,"quote":"Depends on: Task 4"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":313,"line_end":313,"quote":"tests/skills/test_worker_contract.py"}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 acceptance cites the two recorded first-review reports named above, but the task body names only one report path.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":72,"line_end":72,"quote":"the two recorded first-review reports named above"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":68,"line_end":68,"quote":"for example the findings block at"}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 21 acceptance diffs four test files against origin/integration with no merge base, so it can show other authors' changes if origin/integration has moved on.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":315,"line_end":315,"quote":"git diff --stat origin/integration"}]}
```

reviewer_model_self_report: claude-gw-tier1b (Claude, run as Tier 2 reviewer 1)

## Calibration (blind, calibrator class opus)

calibrated_confidence_C: 0.72

```yaml
calibration:
  per_finding:
    F1: 0.88
    F2: 0.85
    F3: 0.75
    F4: 0.55
    F5: 0.85
    F6: 0.80
    F7: 0.60
```
