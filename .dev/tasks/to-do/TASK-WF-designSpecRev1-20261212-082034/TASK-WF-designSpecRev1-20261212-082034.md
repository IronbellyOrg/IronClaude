---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpecRev1-20261212-082034
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Launch-context matrix carried from spec to PR (issue 1272): implementation plan, revision 1

Source: ./source.md
Goal: A required launch-context matrix, a `Start state:` plan bullet, a narrow delivery-evidence carve-out and a PR table exist in the protocol, template and PR files named in the source, each in the form the per-gate decision selects, with a replay checker that rejects the three historical misses, and an evaluation report that records which gates earn adoption. Work that needs a named runner or an owner decision stops at a named task instead of proceeding on a guess.

## Constraints

- This plan implements the design in `./source.md`; the section "Revision 1" at the end of the source binds the shape of the plan. The open items of the source (the conflicts CF-1 to CF-5 and the owner decisions O-1 to O-12 in source section 7.3) stay open. A task that needs one uses the recommended default named there, says so in its output, and does not settle it.
- Owner scope go (O-1): NOT RECORDED. The go is recorded before the first task starts: a person replaces this line with the recorded go. Any edit of this plan or of the source after the first task has started stops the run (`E-PLAN-CHANGED`), so a go that arrives later needs a new package. These files change only with the go recorded: the two plugin mirrors under `plugins/superclaude/skills/sc-workflow-protocol/refs/`, `tests/skills/test_launch_contexts.py`, the folder `tests/skills/fixtures/launch_contexts/` and `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md`. A task that needs one of them and finds this line unreplaced ends blocked before it edits any of its files, and reports the missing go; the question-bank task (Task 10) is the one exception and records "skipped, go not recorded" instead.
- When a task halts or ends blocked, the outcome of the run is `partial`, the pull-request line is `Refs` and never `Fixes`, and the final message carries a `DECISION NEEDED:` line naming the blocked task. `Fixes` needs the replay, the rehearsal and the finished report all complete. The instruction to skip the submit steps belongs to the coordinator, not to this plan.
- Files under `.dev/issues/1272/eval/runner/` are written only by the named runner. No task writes, creates or edits a file there. A task whose acceptance criteria need such a file and finds it absent ends blocked.
- The six allowed product files are `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, `src/superclaude/commands/design.md`, `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`, `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` and `.github/PULL_REQUEST_TEMPLATE.md`.
- Tasks 1 to 4 write only under `.dev/issues/1272/` and under this package's `./artifacts/`.
- Re-estimated effort (risk RK-5 of the source), from the worker's effort breakdown in `.dev/issues/1272/issue-summary.md`: about 10.5 hours for product plus Phase 1 test work, and about 6 hours for the runner's model and host work. Task 11 measures the drafted product diff against the 250-changed-line assumption.
- No edit under `.dev/tasks/done/`, none to `plugins/superclaude/commands/design.md`, none to `/sc:pr-submit`, `/sc:implement`, CI, `route_floor.py` or the criteria `append` script, and no hand edit under `.claude/`; nothing under `.claude/` is staged (`make sync-dev` may regenerate it). No GitHub write: where an issue number is needed, write `issue: pending coordinator`.
- No task runs `superclaude eval run`, an `orca` or `orca-ide` command or a `claude` command. The model runs and the real-host reads belong to the named runner.
- Text inserted into an installed primitive names no repository-source lookup path (no `src/superclaude/` path inside the inserted wording).
- The answer-key labels that source section 7.3 marks as disputed (O-7) stay `unconfirmed` and out of the adoption decision.
- Each edit to an existing file re-reads the range it changes first; the line numbers in the source were read on 2026-12-12 and may have moved.

## Phase 1: Replay inputs and answer key

## Task 1: Write the replay case file with pins, answer key and decoys

Covers: REQ-1272005

Create `.dev/issues/1272/eval/cases.json` and the fixture files under `.dev/issues/1272/eval/fixtures/` (source sections 6.1 and 6.2). Recompute the sha256 of the four historical inputs of source section 6.1 (R-980a, R-980b, R-755, R-1094, all under `.dev/tasks/done/`) and compare them with the hashes printed there; record both values, and report any mismatch instead of correcting it. Write the hand answer key before any detector exists: confirmed labels are 980 Tasks 2, 3, 9 and 11, 755 Task 2 and 1094 Tasks 3 and 4; the labels for 980 Tasks 5, 6, 7 and 14, 1094 Task 7 and pull request 988 are `unconfirmed`. Add the named cases of source section 6.2: the corrected 980 spec (K1, built from lines 228 to 251 of the historical 980 spec plus a block whose rows cite the host read for the Run id), the `--run` row case (K2), a docs-only case (K3), the false-none case (the 980 spec with a not-applicable line and `none` bullets on its Tasks 2, 3, 5, 6, 7, 9 and 11), and exactly three scored decoys: a near-miss plan picked from the `.dev/tasks/done/` pool by a stated rule that does not use any detector, a synthetic web-app plan and a synthetic docs-only plan from outside this repository.

Acceptance criteria:
- `.dev/issues/1272/eval/cases.json` parses as JSON and holds, for each of the four historical inputs, the path, the pinned hash from source section 6.1 and the recomputed hash; a mismatch, if any, is listed in `./artifacts/t1-pins.log` and not hidden.
- The answer key separates confirmed from `unconfirmed` labels exactly as listed above, and its sha256 is recorded in `cases.json` before any detector file exists in `.dev/issues/1272/eval/`.
- The fixtures for K1, K2, K3, the false-none case (with the seven task numbers above) and the three decoys exist under `.dev/issues/1272/eval/fixtures/`, each pinned by sha256 in `cases.json`; the decoy count is 3, so the decoy-cost denominator is 9 runs at 3 runs each, and the pick rule for the near-miss plan is written beside it.
- `git status --porcelain .dev/tasks/done` prints nothing after the task (historical files unchanged); the output is saved in `./artifacts/t1-done-status.log`.

## Phase 2: Evaluation report and decision rule

## Task 2: Write the evaluation report skeleton with the decision rule fixed before any run

Depends on: Task 1

Covers: REQ-1272008

Create `.dev/issues/1272/eval-report.md` from source sections 6.6 to 6.8. It records the eval points E1 to E5 with one line of reason each (E3 scored), the arms A0, A1, ALT-G1, ALT-G2, ALT-G4, ALT-GR and AA with the first-parent snapshots of source section 6.7, 3 runs per cell and 5 for the end-to-end point with the escalation rule, the thresholds TH-1 to TH-4, the adoption rule per gate, the commit id read from the checkout at writing time, and a UTC timestamp. It also holds an empty decision section, marked as scaffolding, that Task 5 fills with one entry per gate. Result sections stay marked as scaffolding to be filled by Task 5 (the per-gate decision), by Task 12 and by the named runner; the runner's name is recorded as pending.

Acceptance criteria:
- `.dev/issues/1272/eval-report.md` holds all five eval points with reasons, the seven arms, the six first-parent commits of source section 6.7 with the note on the 1111 baseline, the run counts, TH-1 to TH-4 worded as in source section 6.8, the adoption rule, a commit id and a UTC timestamp.
- The result sections and the decision section are visibly labelled as scaffolding (not as results), and the runner field reads `pending`.
- At this task's end no results file exists in `.dev/issues/1272/eval/` (listing saved in `./artifacts/t2-no-results.log`); the comparison of the report timestamp with the results files belongs to Task 3.

## Phase 3: Replay checker and deterministic results

## Task 3: Write the replay checker and run the deterministic layer

Depends on: Task 1, Task 2

Covers: REQ-1272005

Create `.dev/issues/1272/eval/replay.py` from source sections 4.3 (the HIGH rule), 4.6 (the `Start state:` bullet grammar), 4.8 (the evidence contract), 5.3 clauses (a) and (b), 6.3 and 6.4: pure functions for the five detectors of source section 6.3 (spec check, plan check keyed on the file path an `Edit` or `Create` directive acts on and compared with the answer key, evidence check, PR-body check, false-none check on a fixture), the six mutations M1 to M6, and a writer for `.dev/issues/1272/eval/results.json` with no timestamps inside. Run it with `uv run python` over the cases of Task 1 (source section 6.4, cases T1 to T13 and T16 to T19 that do not need the product text). The detector source must not contain the token `run-current` or the word "Run" as a detection key. The source has no explicit C1 carry case in its test table, so none is asserted; the gap is reported as open in `results.json`.

Acceptance criteria:
- The checker names `run:<validated run id>` at line 248 and `<automation-id>` at line 243 of the historical 980 spec and `run:<id>` at line 39 of the 980 decision record as unsourced, and rejects 755 Task 2 and 1094 Tasks 3 and 4 for the missing `Start state:` bullet, once with no block and once with a synthetic source holding one row; the output is in `./artifacts/t3-replay.log`.
- The corrected 980 case K1 and the corrected plan case are accepted; each negative of source cases T6 to T12 and T16 is rejected with a named problem.
- The three cases of source case T18 (an evidence file with `not run` and no issue, a pull-request body with a `not run` row and no `#N`, and a fixture `none` bullet whose diff adds an id read) are each rejected with a named problem (output in `./artifacts/t3-t18.log`).
- Mutations M1 to M6 behave as source section 6.3 states; the five detector functions of `.dev/issues/1272/eval/replay.py` sit between the marker lines `# BEGIN DETECTORS` and `# END DETECTORS`, the mutations and the writer sit outside those two lines and may hold the token, the id-read test of the false-none detector uses `--run`, `--id` and `run_id` only, and a Grep of the lines between those two marker lines for `run-current` finds nothing (output in `./artifacts/t3-grep.log`; finding B2).
- A second run gives a byte-identical `.dev/issues/1272/eval/results.json` (`cmp` output in `./artifacts/t3-cmp.log`), and `git status --porcelain .dev/tasks/done` prints nothing.
- The labels marked `unconfirmed` are reported in a separate section of `results.json` and are not counted in any pass or fail total; the missing C1 carry case is listed there as open.
- The timestamp of `.dev/issues/1272/eval-report.md` is earlier than the modification time of every results file in `.dev/issues/1272/eval/` (comparison logged in `./artifacts/t3-order.log`).

## Phase 4: Arm texts

## Task 4: Write the arm texts and the arm index

Depends on: Task 2

Covers: REQ-1272008

Create `.dev/issues/1272/eval/arms/<arm>/` for A1, ALT-G1, ALT-G2, ALT-G4 and ALT-GR (source section 6.7), plus `.dev/issues/1272/eval/arms/arms.json`. The A1 files are verbatim copies of the wording blocks of source sections 5.1 to 5.5 (one file per gate: brainstorm, design, workflow gate with template insert and carve-out, PR table). The ALT files for G1, G2 and GR hold exactly the one-line alternatives quoted in source section 6.7. The source quotes no wording for ALT-G4 (it says only "the line form of the PR surface"): write one checklist line of this task's own for it, mark it in the file as written by this task, and keep it to one line. Each arm folder also holds a `CANARY.txt` with one canary line that names the arm; it sits outside the files compared byte for byte. A0 has no files: it is the checked-out text at each first-parent snapshot.

Acceptance criteria:
- Each A1 file equals the block it was copied from in `./source.md` (a byte comparison per block is logged in `./artifacts/t4-compare.log`); the `CANARY.txt` files are not part of that comparison.
- Each ALT file holds only its one-liner (the quoted one for G1, G2 and GR; the one written by this task for G4).
- `arms.json` records the sha256 of every arm file, canary files included, and a canary string per arm; the recorded hashes equal freshly computed ones (logged in `./artifacts/t4-hashes.log`).
- Nothing in the arm files names a repository-source lookup path of the form `src/superclaude/`.

## Phase 5: Gate decision, brainstorm, design and PR surface

## Task 5: Write the per-gate decision, then apply the selected form of the brainstorm gate

Depends on: Task 3, Task 4

Covers: REQ-1272001

First, before any product edit, read `.dev/issues/1272/eval/runner/layer-m-results.json` and `.dev/issues/1272/eval/runner/host-reads.md`; both are written by the named runner (this is the wait of source section 7.1, folded into this task). Apply the adoption rule of `.dev/issues/1272/eval-report.md` (source section 6.8) and fill the decision section of that report: one entry per gate (brainstorm, design, workflow gate, pull-request table), each full form, one-liner or NO ADOPTION, with the cells and the rule that decided it. The real-host line (GR) is kept whatever the outcome. Then edit `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` per source section 5.1, in the form the brainstorm entry selects. For the full form the four edits of section 5.1 apply: the table block in the seed-brief template between the success-criteria and open-questions sections, the new step 5a, the Wave 3 restore text after the copy, and the Edit permission row. For the one-liner this file takes none of the four edits (the one-liner goes into the design command in Task 6, and into the question bank in Task 10). For NO ADOPTION nothing changes and the report says so.

Acceptance criteria:
- Both runner files exist, name the runner and carry session or transcript ids; if either is absent the task ends blocked, the decision section stays scaffolding and the skill file is unchanged.
- The decision section holds one entry for each of the four gates, each full form, one-liner or NO ADOPTION, with the cells and the adoption rule that decided it, written from the two runner files.
- When the brainstorm entry is full form: when this task ends, the report's modification time is earlier than that of the skill file (the comparison saved in `./artifacts/t5-order.log` is the evidence for this check, and later edits of the report do not change it, finding B1); the template block, step 5a, the Wave 3 restore sentence and the Edit permission row are present with the wording of source section 5.1, and the frontmatter `adversarial_status` handling and the return-contract block are unchanged (a diff check shows no removed contract line, logged in `./artifacts/t5-diff.log`).
- When the brainstorm entry is full form: the gate raises a blank or "assumed" id-source cell as a HIGH open item and does not accept it as a validated source; the step 5a wording says so, with the rule that an unread source is never written.
- When the entry is one-liner or NO ADOPTION: the skill file is unchanged (`git diff --stat` of the file is empty, logged in `./artifacts/t5-unchanged.log`) and the report says which.
- In every branch the text "**Invoke**: `Skill sc-adversarial-protocol`" is still present, and these tests pass: `uv run pytest tests/skills/test_brainstorm_protocol.py tests/adversarial/test_scoring_contract_376.py tests/skills/test_primitive_dual_surface_lookup.py tests/skills/test_codegraph_adoption.py tests/skills/test_tier2_tavily_consistency.py -q` (log in `./artifacts/t5-tests.log`).
- When an edit is made, the inserted wording holds no `src/superclaude/` lookup path (Grep output in `./artifacts/t5-grep.log`).

## Task 6: Apply the selected form of the carry gate to the design command

Depends on: Task 5

Covers: REQ-1272001

Edit `src/superclaude/commands/design.md` per source section 5.2, in the form the design entry of the decision section in `.dev/issues/1272/eval-report.md` selects. For the full form: a Key behaviors bullet after the last existing Key behaviors bullet, a sentence appended to the Validate step, and an entry after the last Output list entry. For the one-liner: add only the one question of source section 6.7 as one Key behaviors bullet. For NO ADOPTION: nothing changes and the report says so. `plugins/superclaude/commands/design.md` stays unchanged.

Acceptance criteria:
- The edits present match the entry: the three edits with the wording of source section 5.2 (full form), the one question of source section 6.7 (one-liner), or no change (NO ADOPTION). For the full form the design output rule says the matrix block or the not-applicable line is carried with stable row ids and every HIGH line, with a missing row restored and listed.
- The `## Usage` section still holds `--output`, and `uv run pytest tests/skills/test_codegraph_adoption.py tests/recommend/test_routing_refresh.py -q` passes (log in `./artifacts/t6-tests.log`).
- `git diff --stat plugins/superclaude/commands/design.md` is empty (logged in `./artifacts/t6-plugin.log`).
- When an edit is made, the inserted wording holds no `src/superclaude/` lookup path.

## Task 7: Apply the selected form of the pull-request gate to the PR template

Depends on: Task 5

Covers: REQ-1272004

Edit `.github/PULL_REQUEST_TEMPLATE.md` per source section 5.5, in the form the pull-request table entry of the decision section in `.dev/issues/1272/eval-report.md` selects. For the full form insert the `### Launch contexts` comment and table under `## Testing Methods`, verbatim from source section 5.5, with no example row added. For the one-liner insert the single checklist line of `.dev/issues/1272/eval/arms/ALT-G4/` beside the ledger line. For NO ADOPTION nothing changes and the report says so. The base-branch line and the ledger checklist line stay unchanged. The table form is the default of the source (O-4 stays open).

Acceptance criteria:
- For the full form: the heading, the reviewer comment (with the rule that a `not run` row names an issue and that nothing reads the table automatically) and the four-column table header are present under `## Testing Methods`, and the comment equals the block of source section 5.5 byte for byte (comparison logged in `./artifacts/t7-compare.log`); the comment holds no example row, so no `issue: pending coordinator` text appears in a table row.
- For the one-liner the single line is present beside the ledger line; for NO ADOPTION the file is unchanged (`git diff --stat` empty, logged in `./artifacts/t7-unchanged.log`).
- `uv run pytest tests/core/test_default_branch_agreement.py -q` passes, so the existing base-branch wording stays valid (log in `./artifacts/t7-tests.log`).

## Phase 6: Workflow gate, task template and question bank

## Task 8: Add the plan-gate clauses and the line-22 exception, with the plugin mirror

Depends on: Task 5

Covers: REQ-1272002, REQ-1272003

Edit `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` and its byte-equal mirror `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` together, per source section 5.3, in the form the workflow-gate entry of the decision section in `.dev/issues/1272/eval-report.md` selects. For the full form: one Schema-min bullet with four clauses (a) to (d) after the existing `Covers:` bullet, and the delivery-evidence sentence appended to the final-verification line; that sentence ends "it is defined in the task template's authoring comment" with no template line number, which differs on purpose from the verbatim sentence of source section 5.3 (it cites template line 18, a line the template insert moves to 19), and the test module of Task 11 pins this same sentence. For the one-liner: only the single bullet quoted for ALT-G2 in source section 6.7. For NO ADOPTION: neither file changes and the report says so. The mirror follows the same branch because both files must stay byte-identical. This task needs the owner scope go (the plugin mirror); when the Constraints line still reads NOT RECORDED the task ends blocked before editing either file.

Acceptance criteria:
- Both files are byte-identical in every branch (`cmp` output in `./artifacts/t8-cmp.log`). For the full form the Schema-min bullet holds clauses (a) to (d) in order, with the start-state bullet grammar and the carry rule of source section 5.3; for the one-liner it holds the single bullet; for NO ADOPTION neither file differs from its parent text.
- The words "no checkbox" and "numbered", the first yaml block (no `#` inside it) and the text "Field rules (outside the machine example" are unchanged.
- For the full form the exception sentence at the final-verification line keeps the ban on status fields, checkboxes and generic verification-only tasks, and holds no template line number (a Grep for "template line" finds nothing, logged in `./artifacts/t8-grep.log`).
- These pass: `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/cli/reflect/test_remediation_source_template.py tests/skills/test_task_workspace_lifecycle.py tests/unit/test_cli_install.py -q` (log in `./artifacts/t8-tests.log`).
- The gate text names no `src/superclaude/` path.

## Task 9: Add the start-state rule and the delivery-evidence carve-out to the three template copies

Depends on: Task 8

Covers: REQ-1272002, REQ-1272003

Edit `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` and `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` identically, per source section 5.3, when the workflow-gate entry of the decision section selects the full form: the start-state authoring rule inserted after the `Covers:` rule, and the replacement of the "no separate verify tasks" line with the version that adds the narrow exception. When the entry selects the one-liner or NO ADOPTION, the three copies stay unchanged and the report says so. This task needs the owner scope go (the plugin mirror); with the Constraints line unreplaced it ends blocked before editing.

Acceptance criteria:
- The three copies are byte-identical in every branch (`cmp` output in `./artifacts/t9-cmp.log`); for the one-liner and NO ADOPTION they equal their parent text.
- For the full form the comment keeps the words `executor-owned`, `./artifacts/` and `repo-relative`; the carve-out says a final task that runs the shipped command unchanged in a start state named by the Source's `## Launch contexts` block is delivery evidence, changes no file outside `./artifacts/`, and the bans on generic verification-only tasks, plan checkboxes and status fields remain.
- `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/unit/test_cli_install.py -q` passes (log in `./artifacts/t9-tests.log`).

## Task 10: Apply the question-bank alternative for the brainstorm gate when it applies

Depends on: Task 5

Covers: REQ-1272001

Edit the `architecture`, `code` and `process` Validate batches of `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md` (source sections 6.7 and 5.6) with the one question of the one-line alternative for the brainstorm gate: "Where does each runtime id come from in a fresh, unbound session, and what happens when its lookup finds zero, one or many?", in the line format of the neighbouring questions of each batch. This applies only when the brainstorm entry of the decision section in `.dev/issues/1272/eval-report.md` is the one-liner and the owner scope go is recorded. Otherwise record "skipped, not applicable" (the entry is the full form or NO ADOPTION) or "skipped, go not recorded", and edit nothing; this task never ends blocked for a missing go, so the tasks after it still run. The file has no plugin mirror.

Acceptance criteria:
- The outcome (applied, skipped not applicable, or skipped go not recorded) is written in `./artifacts/t10-outcome.log`.
- When applied: the question is present once in each of the three Validate batches (Grep count of 3, logged in `./artifacts/t10-grep.log`), and `uv run pytest tests/skills/test_brainstorm_protocol.py tests/unit/test_cli_install.py -q` passes (log in `./artifacts/t10-tests.log`).
- When skipped: `git status --porcelain src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md` prints nothing (logged in `./artifacts/t10-unchanged.log`).
- When applied, the inserted wording holds no `src/superclaude/` lookup path.

## Phase 7: Tests, mirrors and sync

## Task 11: Add the replay and wording-pin test module and run the regression checks

Depends on: Task 3, Task 6, Task 7, Task 8, Task 9, Task 10

Covers: REQ-1272005, REQ-1272007

Create `tests/skills/test_launch_contexts.py` and `tests/skills/fixtures/launch_contexts/` per source sections 6.1 to 6.5: the detectors and mutations copied from `.dev/issues/1272/eval/replay.py` as pure functions, the pins of the four historical inputs (a hash mismatch fails with "historical input changed"), the replay cases T1 to T19 and the wording pins of source sections 5.1 to 5.5 for the gates the decision section adopted: the full-form wording for a gate adopted in full, the one-liner wording for a gate that ships the one-liner, and no pin for a gate with NO ADOPTION. The line-22 sentence is pinned in the form Task 8 shipped it. This task needs the owner scope go (new test file and fixtures); with the Constraints line unreplaced it ends blocked before editing. When the module exists, run `make sync-dev` and `make verify-sync`, then the targeted tests, the full suite and lint, and measure the drafted product diff.

Acceptance criteria:
- `uv run pytest tests/skills/test_launch_contexts.py -q` passes, and each wording pin that exists fails when run against the unmodified copies of the product files taken from the parent commit (read-only `git show` copies compared in a scratch folder; output in `./artifacts/t11-red-before.log`).
- The replay cases reject the historical 980 artifacts, 755 Task 2 and 1094 Task 3 and accept the corrected example; a Grep of the lines between the marker lines `# BEGIN DETECTORS` and `# END DETECTORS` of the detector copy in `tests/skills/test_launch_contexts.py` finds no `run-current` (the copy keeps both marker lines, and the mutations in the module sit outside them and may hold the token; finding B2); no file under `.dev/tasks/done/` changed (`git status --porcelain .dev/tasks/done` prints nothing).
- `make sync-dev` and `make verify-sync` pass (logs `./artifacts/t11-sync.log`), and nothing under `.claude/` is staged.
- Targeted tests pass: `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/core/test_default_branch_agreement.py tests/skills/test_brainstorm_protocol.py tests/skills/test_codegraph_adoption.py tests/skills/test_primitive_dual_surface_lookup.py -q`, then the full `uv run pytest` and `make lint` (logs `./artifacts/t11-targeted.log`, `./artifacts/t11-full.log`, `./artifacts/t11-lint.log`).
- The drafted diff of the six allowed product files, measured with `git diff --stat HEAD` on those paths, is under 250 changed lines (log `./artifacts/t11-diffsize.log`); if it is exceeded the task records that restatement was trimmed first, and if it is still exceeded the final message carries a `DECISION NEEDED:` line.

## Phase 8: Rehearsal evidence and finished report

## Task 12: Finish the evaluation report and save the rehearsal outputs

Depends on: Task 11, Task 4

Covers: REQ-1272006, REQ-1272008

Complete `.dev/issues/1272/eval-report.md` per source sections 6.6 to 6.9 and the report list FR-12 of section 7.6, from the runner's files under `.dev/issues/1272/eval/runner/` (`layer-m-results.json`, `host-reads.md` and the rehearsal stage outputs), and copy the rehearsal stage outputs into `./artifacts/rehearsal/` of this package. Every number comes from a runner file; none is written from memory. The pasted real-host output is copied verbatim from `host-reads.md`. Where a runner file is absent the task ends blocked and the report stays scaffolding. The real-host line (GR) is kept whatever the outcome; the source names no destination file for it, so the report lists it as an open item without naming a file. When an earlier task ended blocked, for example for the missing owner go, the run ends `partial` under the Constraints and the report stays scaffolding with the missing items listed.

Acceptance criteria:
- The report names the runner, lists E1 to E5 results (E3 scored), the arm results per case with the parent sha, the input hashes and the sha256 of every staged primitive for each cell, the canary-cell result per arm, the A/A flips, the one-line alternative result per gate, the decision per gate (full form, one-liner or NO ADOPTION) with the rule that made it, and the pasted real-host read-only output; a cell whose hash differs from its arm is listed as void and left out of the decision.
- `./artifacts/rehearsal/` holds the stage outputs showing the unsourced id raised in the spec, kept in the plan's criteria, checked through QA evidence (or recorded as `not run` with an issue reference) and visible in the PR table; no live runtime test is claimed that the runner did not perform.
- The thresholds and the adoption rule in the report are unchanged from Task 2, the decision entries are unchanged from Task 5 or each later difference is recorded with its reason, and the report's recorded timestamp is earlier than the first results entry (comparison logged in `./artifacts/t12-order.log`).
- The pull-request line stays `Refs` unless the replay, the rehearsal and the report are all complete, and the report says which of these three is incomplete when one is.
- The report lists the real-host line (GR) as kept and its destination as open.
