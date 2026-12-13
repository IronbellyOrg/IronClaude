---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261212-052451
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Launch-context matrix carried from spec to PR (issue 1272): implementation plan

Source: ./source.md
Goal: A required launch-context matrix, a `Start state:` plan bullet, a narrow delivery-evidence carve-out and a PR table exist in the protocol, template and PR files named in the source, with a replay checker that rejects the three historical misses, and an evaluation report that records which gates earn adoption. Work that needs a named runner or an owner decision stops at a named task instead of proceeding on a guess.

## Constraints

- This plan implements the design in `./source.md`. Its open items (the conflicts CF-1 to CF-5 and the owner decisions O-1 to O-12 in source section 7.3) stay open. A task that needs one uses the recommended default named there, says so in its output, and does not settle it.
- Owner scope go (O-1): NOT RECORDED. These files change only after a person replaces this line with the recorded go: the two plugin mirrors under `plugins/superclaude/skills/sc-workflow-protocol/refs/`, `tests/skills/test_launch_contexts.py`, the folder `tests/skills/fixtures/launch_contexts/`, and `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md`. A task that needs one of them and finds this line unreplaced ends blocked before it edits any of its files, and reports the missing go.
- Files under `.dev/issues/1272/eval/runner/` are written only by the named runner. No task writes, creates or edits a file there. A task whose acceptance criteria need such a file and finds it absent ends blocked.
- The six allowed product files are `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, `src/superclaude/commands/design.md`, `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`, `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` and `.github/PULL_REQUEST_TEMPLATE.md`.
- Tasks 1 to 4 write only under `.dev/issues/1272/` and under this package's `./artifacts/`.
- No edit under `.dev/tasks/done/`, none to `plugins/superclaude/commands/design.md`, none to `/sc:pr-submit`, `/sc:implement`, CI, `route_floor.py` or the criteria `append` script, and none under `.claude/`. No GitHub write: where an issue number is needed, write `issue: pending coordinator`.
- No task runs `superclaude eval run`, an `orca` or `orca-ide` command or a `claude` command. The model runs and the real-host reads belong to the named runner.
- Text inserted into an installed primitive names no repository-source lookup path (no `src/superclaude/` path inside the inserted wording).
- The answer-key labels that source section 7.3 marks as disputed (O-7) stay `unconfirmed` and out of the adoption decision.
- Each edit to an existing file re-reads the range it changes first; the line numbers in the source were read on 2026-12-12 and may have moved.

## Phase 1: Replay inputs and answer key

## Task 1: Write the replay case file with pins, answer key and decoys

Covers: REQ-1272005

Create `.dev/issues/1272/eval/cases.json` and the fixture files under `.dev/issues/1272/eval/fixtures/` (source sections 6.1 and 6.2). Recompute the sha256 of the four historical inputs of source section 6.1 (R-980a, R-980b, R-755, R-1094, all under `.dev/tasks/done/`) and compare them with the hashes printed there; record both values, and report any mismatch instead of correcting it. Write the hand answer key before any detector exists: confirmed labels are 980 Tasks 2, 3, 9 and 11, 755 Task 2 and 1094 Tasks 3 and 4; the labels for 980 Tasks 5, 6, 7 and 14, 1094 Task 7 and pull request 988 are `unconfirmed`. Add the named cases of source section 6.2: the corrected 980 spec (K1, built from lines 228 to 251 of the historical 980 spec plus a block whose rows cite the host read for the Run id), the `--run` row case (K2), a docs-only case (K3), the false-none case, and exactly three scored decoys: a near-miss plan picked from the `.dev/tasks/done/` pool by a stated rule that does not use any detector, a synthetic web-app plan and a synthetic docs-only plan from outside this repository.

Acceptance criteria:
- `.dev/issues/1272/eval/cases.json` parses as JSON and holds, for each of the four historical inputs, the path, the pinned hash from source section 6.1 and the recomputed hash; a mismatch, if any, is listed in `./artifacts/t1-pins.log` and not hidden.
- The answer key separates confirmed from `unconfirmed` labels exactly as listed above, and its sha256 is recorded in `cases.json` before any detector file exists in `.dev/issues/1272/eval/`.
- The fixtures for K1, K2, K3, the false-none case and the three decoys exist under `.dev/issues/1272/eval/fixtures/`, each pinned by sha256 in `cases.json`; the decoy count is 3, so the decoy-cost denominator is 9 runs at 3 runs each, and the pick rule for the near-miss plan is written beside it.
- `git status --porcelain .dev/tasks/done` prints nothing after the task (historical files unchanged); the output is saved in `./artifacts/t1-done-status.log`.

## Phase 2: Evaluation report and decision rule

## Task 2: Write the evaluation report skeleton with the decision rule fixed before any run

Depends on: Task 1

Covers: REQ-1272008

Create `.dev/issues/1272/eval-report.md` from source sections 6.6 to 6.8. It records the eval points E1 to E5 with one line of reason each (E3 scored), the arms A0, A1, ALT-G1, ALT-G2, ALT-G4, ALT-GR and AA with the first-parent snapshots of source section 6.7, 3 runs per cell and 5 for the end-to-end point with the escalation rule, the thresholds TH-1 to TH-4, the adoption rule per gate, the commit id read from the checkout at writing time, and a UTC timestamp. Result sections stay marked as scaffolding to be filled by Task 11 and by the named runner; the runner's name is recorded as pending.

Acceptance criteria:
- `.dev/issues/1272/eval-report.md` holds all five eval points with reasons, the seven arms, the six first-parent commits of source section 6.7 with the note on the 1111 baseline, the run counts, TH-1 to TH-4 worded as in source section 6.8, the adoption rule, a commit id and a UTC timestamp.
- The result sections are visibly labelled as scaffolding (not as results), and the runner field reads `pending`.
- The timestamp is earlier than the modification time of every file in `.dev/issues/1272/eval/` that holds results (checked and logged in `./artifacts/t2-order.log` once Task 3 has run; at this task's end no results file exists).

## Phase 3: Replay checker and deterministic results

## Task 3: Write the replay checker and run the deterministic layer

Depends on: Task 1, Task 2

Covers: REQ-1272005

Create `.dev/issues/1272/eval/replay.py`: pure functions for the five detectors of source section 6.3 (spec check, plan check keyed on the file path an `Edit` or `Create` directive acts on and compared with the answer key, evidence check, PR-body check, false-none check on a fixture), the six mutations M1 to M6, and a writer for `.dev/issues/1272/eval/results.json` with no timestamps inside. Run it with `uv run python` over the cases of Task 1 (source section 6.4, cases T1 to T13 and T16 to T19 that do not need the product text). The detector source must not contain the token `run-current` or the word "Run" as a detection key.

Acceptance criteria:
- The checker names `run:<validated run id>` at line 248 and `<automation-id>` at line 243 of the historical 980 spec and `run:<id>` at line 39 of the 980 decision record as unsourced, and rejects 755 Task 2 and 1094 Tasks 3 and 4 for the missing `Start state:` bullet, once with no block and once with a synthetic source holding one row; the output is in `./artifacts/t3-replay.log`.
- The corrected 980 case K1 and the corrected plan case are accepted; each negative of source cases T6 to T12 and T16 is rejected with a named problem.
- Mutations M1 to M6 behave as source section 6.3 states; a Grep of `.dev/issues/1272/eval/replay.py` for `run-current` finds nothing (output in `./artifacts/t3-grep.log`).
- A second run gives a byte-identical `.dev/issues/1272/eval/results.json` (`cmp` output in `./artifacts/t3-cmp.log`), and `git status --porcelain .dev/tasks/done` prints nothing.
- The labels marked `unconfirmed` are reported in a separate section of `results.json` and are not counted in any pass or fail total.

## Phase 4: Arm texts

## Task 4: Write the arm texts and the arm index

Depends on: Task 2

Covers: REQ-1272008

Create `.dev/issues/1272/eval/arms/<arm>/` for A1, ALT-G1, ALT-G2, ALT-G4 and ALT-GR (source section 6.7), plus `.dev/issues/1272/eval/arms/arms.json`. The A1 files are verbatim copies of the wording blocks of source sections 5.1 to 5.5 (one file per gate: brainstorm, design, workflow gate with template insert and carve-out, PR table). The ALT files hold exactly the one-line alternatives quoted in source section 6.7. Each arm folder also holds one canary line that names the arm. A0 has no files: it is the checked-out text at each first-parent snapshot.

Acceptance criteria:
- Each A1 file equals the block it was copied from in `./source.md` (a byte comparison per block is logged in `./artifacts/t4-compare.log`).
- Each ALT file holds only the one-liner of source section 6.7 for its gate.
- `arms.json` records the sha256 of every arm file and a canary string per arm; the recorded hashes equal freshly computed ones (logged in `./artifacts/t4-hashes.log`).
- Nothing in the arm files names a repository-source lookup path of the form `src/superclaude/`.

## Phase 5: Brainstorm and design carry

## Task 5: Apply the selected form of the brainstorm gate to the brainstorm skill

Depends on: Task 3, Task 4

Covers: REQ-1272001

Edit `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` per source section 5.1, in the form the adoption table of `.dev/issues/1272/eval-report.md` selects for the brainstorm gate. Before any edit, read `.dev/issues/1272/eval/runner/layer-m-results.json` and `.dev/issues/1272/eval/runner/host-reads.md`; both are written by the named runner (this is the wait of source section 7.1, folded into this task). When the full form is selected the four edits of section 5.1 apply: the table block in the seed-brief template between the success-criteria and open-questions sections, the new step 5a, the Wave 3 restore text after the copy, and the Edit permission row. When the one-line alternative is selected, this file takes none of the four edits (the one-liner goes into the design command in Task 6, and into the question bank only if the scope go is recorded). When the table selects no adoption, nothing changes and the report says so.

Acceptance criteria:
- Both runner files exist, name the runner and carry session or transcript ids; if either is absent the task ends blocked and the skill file is unchanged.
- When the full form applies, the template block, step 5a, the Wave 3 restore sentence and the Edit permission row are present with the wording of source section 5.1, and the frontmatter `adversarial_status` handling and the return-contract block are unchanged (a diff check shows no removed contract line, logged in `./artifacts/t5-diff.log`).
- The text "**Invoke**: `Skill sc-adversarial-protocol`" is still present, and these tests pass: `uv run pytest tests/skills/test_brainstorm_protocol.py tests/adversarial/test_scoring_contract_376.py tests/skills/test_primitive_dual_surface_lookup.py -q` (log in `./artifacts/t5-tests.log`).
- The inserted wording holds no `src/superclaude/` lookup path (Grep output in `./artifacts/t5-grep.log`).
- The brainstorm gate must raise a blank or "assumed" id-source cell as a HIGH open item, not accept it as a validated source: the step 5a wording says so, with the rule that an unread source is never written.

## Task 6: Apply the selected form of the carry gate to the design command

Depends on: Task 5

Covers: REQ-1272001

Edit `src/superclaude/commands/design.md` per source section 5.2, in the form the adoption table selects for the design gate: a Key behaviors bullet after the last existing Key behaviors bullet, a sentence appended to the Validate step, and an entry after the last Output list entry. When the one-line alternative is selected for this gate, add only the one question of source section 6.7 as one Key behaviors bullet. `plugins/superclaude/commands/design.md` stays unchanged.

Acceptance criteria:
- The three edits (or the one-liner) are present with the wording of source section 5.2 or 6.7, and the design output rule says the matrix block or the not-applicable line is carried with stable row ids and every HIGH line, with a missing row restored and listed.
- The `## Usage` section still holds `--output`, and `uv run pytest tests/skills/test_codegraph_adoption.py tests/recommend/test_routing_refresh.py -q` passes (log in `./artifacts/t6-tests.log`).
- `git diff --stat plugins/superclaude/commands/design.md` is empty (logged in `./artifacts/t6-plugin.log`).
- The inserted wording holds no `src/superclaude/` lookup path.

## Phase 6: Workflow gate and task template

## Task 7: Add the plan-gate clauses and the line-22 exception, with the plugin mirror

Depends on: Task 5

Covers: REQ-1272002, REQ-1272003

Edit `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` and its byte-equal mirror `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` together, per source section 5.3: one Schema-min bullet with four clauses (a) to (d) after the existing `Covers:` bullet, and the delivery-evidence sentence appended to the final-verification line. This task needs the owner scope go (the plugin mirror); when the Constraints line still reads NOT RECORDED the task ends blocked before editing either file. Use the form the adoption table selects for the workflow gate (the one-line alternative is the single bullet quoted in source section 6.7).

Acceptance criteria:
- Both files are byte-identical (`cmp` output in `./artifacts/t7-cmp.log`) and the Schema-min bullet holds clauses (a) to (d) in order, with the start-state bullet grammar and the carry rule of source section 5.3.
- The words "no checkbox" and "numbered", the first yaml block (no `#` inside it) and the text "Field rules (outside the machine example" are unchanged.
- The exception sentence at the final-verification line keeps the ban on status fields, checkboxes and generic verification-only tasks.
- These pass: `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/cli/reflect/test_remediation_source_template.py tests/skills/test_task_workspace_lifecycle.py tests/unit/test_cli_install.py -q` (log in `./artifacts/t7-tests.log`).
- The gate text names no `src/superclaude/` path.

## Task 8: Add the start-state rule and the delivery-evidence carve-out to the three template copies

Depends on: Task 7

Covers: REQ-1272002, REQ-1272003

Edit `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` and `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` identically, per source section 5.3: the start-state authoring rule inserted after the `Covers:` rule, and the replacement of the "no separate verify tasks" line with the version that adds the narrow exception. This task needs the owner scope go (the plugin mirror); with the Constraints line unreplaced it ends blocked before editing.

Acceptance criteria:
- The three copies are byte-identical (`cmp` output in `./artifacts/t8-cmp.log`).
- The comment keeps the words `executor-owned`, `./artifacts/` and `repo-relative`; the carve-out says a final task that runs the shipped command unchanged in a start state named by the Source's `## Launch contexts` block is delivery evidence, changes no file outside `./artifacts/`, and the bans on generic verification-only tasks, plan checkboxes and status fields remain.
- `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/unit/test_cli_install.py -q` passes (log in `./artifacts/t8-tests.log`).

## Phase 7: PR surface

## Task 9: Add the launch-contexts table to the PR template

Depends on: Task 5

Covers: REQ-1272004

Edit `.github/PULL_REQUEST_TEMPLATE.md` per source section 5.5: insert the `### Launch contexts` comment and table under `## Testing Methods`. The base-branch line and the ledger checklist line stay unchanged. The table form is the default of the source (O-4 stays open); the line form is only an evaluation arm.

Acceptance criteria:
- The heading, the reviewer comment (with the rule that a `not run` row names an issue and that nothing reads the table automatically) and the four-column table header are present under `## Testing Methods`.
- `uv run pytest tests/core/test_default_branch_agreement.py -q` passes, so the existing base-branch wording stays valid (log in `./artifacts/t9-tests.log`).
- A `not run` result requires an issue reference: the comment says so in words, and a worked example row in the comment shows `#N` or `issue: pending coordinator`.

## Phase 8: Tests, mirrors and sync

## Task 10: Add the replay and wording-pin test module and run the regression checks

Depends on: Task 3, Task 6, Task 7, Task 8, Task 9

Covers: REQ-1272005, REQ-1272007

Create `tests/skills/test_launch_contexts.py` and `tests/skills/fixtures/launch_contexts/` per source sections 6.1 to 6.5: the detectors and mutations copied from `.dev/issues/1272/eval/replay.py` as pure functions, the pins of the four historical inputs (a hash mismatch fails with "historical input changed"), the replay cases T1 to T19 and the wording pins of source sections 5.1 to 5.5. This task needs the owner scope go (new test file and fixtures); with the Constraints line unreplaced it ends blocked before editing. When the module exists, run `make sync-dev` and `make verify-sync`, then the targeted tests, the full suite and lint.

Acceptance criteria:
- `uv run pytest tests/skills/test_launch_contexts.py -q` passes, and the wording-pin case fails when run against the unmodified copies of the product files taken from the parent commit (read-only `git show` copies compared in a scratch folder; output in `./artifacts/t10-red-before.log`).
- The replay cases reject the historical 980 artifacts, 755 Task 2 and 1094 Task 3 and accept the corrected example; a Grep shows the detectors hold no `run-current`; no file under `.dev/tasks/done/` changed (`git status --porcelain .dev/tasks/done` prints nothing).
- `make sync-dev` and `make verify-sync` pass (logs `./artifacts/t10-sync.log`), and nothing under `.claude/` is staged.
- Targeted tests pass: `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/core/test_default_branch_agreement.py tests/skills/test_brainstorm_protocol.py tests/skills/test_codegraph_adoption.py tests/skills/test_primitive_dual_surface_lookup.py -q`, then the full `uv run pytest` and `make lint` (logs `./artifacts/t10-targeted.log`, `./artifacts/t10-full.log`, `./artifacts/t10-lint.log`).

## Phase 9: Rehearsal evidence and finished report

## Task 11: Finish the evaluation report and save the rehearsal outputs

Depends on: Task 10, Task 4

Covers: REQ-1272006, REQ-1272008

Complete `.dev/issues/1272/eval-report.md` from the runner's files under `.dev/issues/1272/eval/runner/` (`layer-m-results.json`, `host-reads.md` and the rehearsal stage outputs), and copy the rehearsal stage outputs into `./artifacts/rehearsal/` of this package. Every number comes from a runner file; none is written from memory. The pasted real-host output is copied verbatim from `host-reads.md`. Where a runner file is absent the task ends blocked and the report stays scaffolding.

Acceptance criteria:
- The report names the runner, lists E1 to E5 results (E3 scored), the arm results per case with the parent sha and input hashes of each cell, the A/A flips, the one-line alternative result per gate, the decision per gate (full form, one-liner or NO ADOPTION) with the rule that made it, and the pasted real-host read-only output.
- `./artifacts/rehearsal/` holds the stage outputs showing the unsourced id raised in the spec, kept in the plan's criteria, checked through QA evidence (or recorded as `not run` with an issue reference) and visible in the PR table; no live runtime test is claimed that the runner did not perform.
- The thresholds and the adoption rule in the report are unchanged from Task 2, and the report's recorded timestamp is earlier than the first results entry (comparison logged in `./artifacts/t11-order.log`).
- The pull-request line stays `Refs` unless the replay, the rehearsal and the report are all complete, and the report says which of these three is incomplete when one is.
