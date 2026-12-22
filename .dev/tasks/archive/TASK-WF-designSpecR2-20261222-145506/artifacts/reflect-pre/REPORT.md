```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.77
citations_total: 97
citations_revalidated: 97
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the pre-execution review of the plan `TASK-WF-designSpecR2-20261222-145506.md` (21 tasks) against the revised design it was built from (`source.md`). Two reviewers read the plan, and a debate merged their cards into one verdict.
What each answer does: The verdict is FAIL because three findings block the plan: its helper-test gate contradicts its own no-edit rule, one checker message has no test that can show it, and a test file that pins the rewritten sentences is not in scope. Repairing the plan (the next workflow step) fixes the first two without a decision; the third adds one test file to the scope, which the coordinator's approval of the repaired plan covers. No answer is needed from a person for the review itself.
Risks: The third repair widens the scope by one more file outside the issue's allowed list, and the second repair may change the predicted test counts (28 items, 9 failed, 19 passed), so every place those counts appear must change together.

<!-- Provenance: merged by /sc:adversarial Mode A over two reviewer cards (artifacts/reflect-pre/adversarial/adversarial/) -->

verdict: FAIL. Three merged findings block the plan (F1, F2, F3 below); three more are Medium and three are Notes. Convergence 1.0 at standard depth, base variant reviewer 1; the invariant gate is blocked by one unaddressed HIGH invariant (INV-004, which is F3).

Paths used below: the plan is `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md`; the spec is `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md`. Each finding gives its grade, file:line evidence, the consequence of correcting it and the suggested correction. Findings are ordered Blocking, then Medium, then Note.

## Deviations and gaps

### F1. Blocking (Decision): Task 16's "existing tests still pass" gate contradicts the plan's no-edit rule for existing tests

- Grade: Blocking (Decision): a named acceptance check cannot pass as written.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md:24` (Constraints: "No existing assertion is deleted or loosened"), `:243` (Task 16 acceptance: `tests/skills/test_issue_prepare.py` "still passes before the new tests of Task 17"), `:253` (Task 17: "change or remove no existing test"), `:258` (no removed assertion line).
- Evidence (repo): `tests/skills/test_issue_prepare.py:1025-1033` and `:1052-1062` assert whole output lists ending `prepare: complete` for `--priority high`; `:1079-1089` asserts a list ending `prepare: partial`; `:1152-1159` asserts the closed-issue list; `:1180-1189` is the call-budget test. Task 16 adds a `Project Priority` row and a `Priority check` row to every `--priority` run (`src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1243-1244` is where `prepare` calls the field sync), so these lists no longer match, before and after the fake `World` is extended in Task 17.
- Consequence of correcting: the Task 17 rule and the Task 16 gate change: insertion-only edits of the four expected lists are allowed (each list gains its own new rows, the closed-issue list only the Project Priority row), and the passing gate moves after Task 17 or the five tests are named as expected to change. No owner ruling is needed.
- Suggested correction: reword the Constraints rule and Task 17 to allow insertion-only edits of those five tests, state the expected new rows for each, and move the "still passes" check of Task 16 after Task 17.

### F2. Blocking (Decision): no Task 3 mutation can show the message "Acceptance Criteria is not after Priority"

- Grade: Blocking (Decision): a stated acceptance check ("every message is produced by a body that breaks exactly that rule") cannot be shown for one message, so a checker that never emits it passes all 28 items.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md:40` (Task 1 acceptance: all messages shown by Task 3 mutations except two), `:61` (the eight mutations), `:66-67` (28 items, 9 failed, 19 passed).
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md:63` (rule L4b), `:76-78` (message texts and the eight mutations).
- Consequence of correcting: either the L4b message joins the in-memory exceptions with a call that a task defines, or a ninth mutation is added (29 items and 20 passed on the red run); every count site must change together.
- Suggested correction: add L4b to the in-memory exceptions of Task 1 with an explicit call on a body whose `## Acceptance Criteria` sits above `## Priority`, keeping 28 items; or add a ninth mutation that moves `## Acceptance Criteria` above `## Priority` and update the counts at plan lines 66-67 and 196.

### F3. Blocking (Decision): a test file that pins the rewritten sentences is outside the plan's scope

- Grade: Blocking (Decision): Task 21's full `make test` cannot go green with the declared scope.
- Evidence (repo): `tests/skills/test_worker_contract.py:4628-4724` classifies write-verb lines of the installed primitives by exact line text and holds entries for `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `refs/create.md` and `refs/labels.md` (including the orchestrator-writes line of `SKILL.md` and the line of `refs/create.md` that starts "its only GitHub field write is the POST"); `:3222-3232` is the comment that says hits are keyed by stripped line text, and `:5244-5253` are the enforcing tests (every write-verb hit is classified, no stale entry). This finding came from the invariant probe INV-004 and rests on static reading; nothing was run.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md:22` (Scope list; the file is not in it), `:266` (Task 18 rewrites the create, labels and prepare refs), `:278` (Task 19 rewrites SKILL.md and commands/issue.md), `:303` (Task 21 focused runs and the full run) and `:309-310` (its acceptance). Spec: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md:29` (the Priority write-path file list).
- Consequence of correcting: the Scope grows by one file outside the issue's allowed list, a task edits the classification keys of that file, and that file joins the focused test runs of Tasks 19 and 21. The coordinator's approval of the plan is the yes for this extension.
- Suggested correction: add `tests/skills/test_worker_contract.py` to the Scope as a file the Priority write path may edit (classification keys only, no assertion deleted or loosened), add the edit to Task 19 and its focused run, and name the extension in the notes of Task 21.

### F4. Medium: Task 12 and Task 13 declare too few dependencies

- Grade: Medium.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md:188` (Task 12 `Depends on: Task 11, Task 7`) against `:196` (acceptance: all 28 items pass, which needs Tasks 8, 9 and 10) and `:201` (Task 13). Task 8, 9 and 10 begin at `:132`, `:145` and `:158`.
- Consequence of correcting: only the `Depends on` lines change.
- Suggested correction: Task 12 depends on Tasks 7, 9, 10 and 11 (Task 9 carries Task 8); Task 13 depends on Task 12 as it does.

### F5. Medium: Task 16 drops the case-insensitive Project option match that the spec requires

- Grade: Medium.
- Evidence (spec): `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md:118` ("the option whose name equals the level (case-insensitive)").
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md:240` says only that a value missing from its options gives `option not found`; the helper's Project path matches exactly (`src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1175`) while its issue-field path casefolds (`:790`). It fails safe, and the live option names were never read.
- Consequence of correcting: one clause in Task 16 and test cases in Task 17 for the casefold match, the `already` row and the read-back.
- Suggested correction: say in Task 16 that the option is chosen by case-insensitive name and that `already`, the read-back and the check compare the matched option name.

### F6. Medium: the worst-case call count is recorded before the fake that can count the new calls exists

- Grade: Medium.
- Evidence (plan): `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md:240` and `:246` (Task 16 records the count in `./artifacts/t16-calls.txt` and says report, do not raise the constant), `:253` (the fake `World` is extended only in Task 17); `tests/skills/test_issue_prepare.py:1180-1189` (the budget test); `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:104` (`MAX_CALLS`).
- Consequence of correcting: the count moves to after Task 17 and the worst case is defined as the budget test's run.
- Suggested correction: record the count in Task 17 and define the worst case as that run.

### F7. Note: the coverage matrix has only five rows for spec lines 118-119

- Grade: Note (reflect evidence, not a plan deliverable).
- Evidence: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md:118-119` against rows INF-031 to INF-035 of `artifacts/coverage-matrix.json`; read-back, the agreement format and mismatch-to-partial have no row, although Task 16 carries them.

### F8. Note: "lines 74 to 76" in Task 1 is one line wide

- Grade: Note.
- Evidence: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md:34`; `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:74-76` (74 is `_FENCE`, 75 `_ATX`, 76 `_BOLD_LINE`). The statement is true; the heading regexes are lines 75 and 76.

### F9. Note: two small Task 16 behaviours are unspecified

- Grade: Note.
- Evidence: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md:240` and `:253`; `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1134-1140` and `:1243-1246`. `sync_project_priority` runs independently of `sync_project`, so the Project is resolved twice when `--status`, `--level` or `--iteration` is also given, and it is not said whether the watcher-config note prints; the check's labels slot with two matching labels or a label of another case is untested.

Rejected: reviewer 1's finding that the closeout done-check ref is missing from the Task 20 leads is false: plan line 290 (Task 20) names `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`; calibrated 0.15.

## Coverage and tier decision

- Parsed ids 11 (REQ-1301001 to REQ-1301005 and the reading labels R-1 to R-6); inferred rows 50. `coverage_pct` 0.6364, `coverage_pct_union` 0.8361, `S_dev_density` 0.1639. Parse-density guard: `coverage_degraded: parsed-sparse`, so Tier 1 could not stop; the tier decision is in `artifacts/tier_decision.yaml` (rule 4, three domains touched; rule 6, calibrated C 0.64 below 0.85, also holds). The header's `confidence_calibrated` is 0.77, the calibrated score of the base card (reviewer 1).
- Evidence gate: the validator re-read 47 report citations and 50 inferred rows and dropped none. A zero-drop pass is recorded as `zero-drop-flag: true` in the audit log; it listed five loosely worded line ranges, corrected before this report shipped.
- Panel: template `@wonsol`, 2 of 3 requested reviewers resolved (anthropic-only environment), both complete; blind calibration C 0.77 (reviewer 1) and 0.72 (reviewer 2); calibrator diversity full.
- Executor class unknown; identity source requested-pinned. Both reviewers' self-reports name gateway or other model names that cannot confirm the pinned models, so no claim of verified independence is made.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | exactly one `## Acceptance Criteria` line | source.md:59 | Task 1 |
| INF-002 | the names that the reader treats as criteria starts equal `{acceptance criteria}` | source.md:60 | Task 1 |
| INF-003 | exactly one `## Priority` line; the first non-empty line after it contains the value phrase; no line starts with `**Priority.**` | source.md:61 | Task 1 |
| INF-004 | `## Priority` is the first entry of the heading list | source.md:62 | Task 1 |
| INF-005 | `## Acceptance Criteria` comes after `## Priority` | source.md:63 | Task 13 |
| INF-006 | the last non-wrapper level-2 headings equal the template's closing set, in order | source.md:64 | Task 1 |
| INF-007 | route sections are free between Priority and the closing set | source.md:65 | Task 2 |
| INF-008 | the four level bullets keep their current wording and source | source.md:66 | none (ratio 0.57) |
| INF-009 | create templates `Fix approach`, `Test plan`; HANDOFF `Who it is for`; BACKLOG, STANDARD, FULL `Pick-up note` | source.md:68 | Task 12 |
| INF-010 | the test classifies lines with the reader's `_classify` and `_starts_section` | source.md:70 | Task 1 |
| INF-011 | `layout_problems` messages T4 become | source.md:76 | none (ratio 0.50) |
| INF-012 | Item inventory (28): T-real 8, T-count 1, T-leak 8, T-base 2, T-mut 8, T6 1. | source.md:78 | Task 3 |
| INF-013 | Each asserts that its named message is in the returned list. | source.md:78 | Task 3 |
| INF-014 | exactly 9 failed (all eight T-real cases | source.md:80 | Task 3 |
| INF-015 | Any other count or failing set: stop before editing a template and re-read. | source.md:80 | Task 3 |
| INF-016 | if the text is not found exactly once, stop and re-read | source.md:84 | Task 3 |
| INF-017 | insert the same block, byte-identical across the four | source.md:86 | Task 5 |
| INF-018 | BACKLOG's text before the last heading stays byte-identical to HANDOFF's. | source.md:92 | Task 9 |
| INF-019 | insert the Priority block (blank line after the heading) between line 1 and `## [HUMAN]` (line 3) | source.md:93 | Task 10 |
| INF-020 | insert the Priority block after the `PART 1 of 2` comment (line 15), before the `[HUMAN] START` comment (line 17) | source.md:94 | Task 11 |
| INF-021 | Total: 8 + 4 + 4 + 4 + 6 = 26 template edits in eight files. | source.md:96 | Task 3 |
| INF-022 | New final section `## Shared layout of issue bodies`, at most 12 lines of prose, no table. | source.md:100 | Task 12 |
| INF-023 | the Priority **field** is the source | source.md:100 | Task 12 |
| INF-024 | issues filed with `## Done when` or a bold `**Priority.**` line stay valid, because the reader accepts both | source.md:100 | Task 12 |
| INF-025 | the emptied-body mutation that slices from `## Priority` to `## Fix approach` (rewrite to slice to the next `## ` line) | source.md:104 | Task 7 |
| INF-026 | stays byte-identical, because `tests/skills/test_issue_protocol.py` | source.md:104 | Task 4 |
| INF-027 | No assertion is deleted or loosened. | source.md:106 | Task 7 |
| INF-028 | checks it is one of Urgent, High, Medium, Low | source.md:116 | Task 18 |
| INF-029 | step 6c runs `issue_prepare.py --repo <R> --issue <N> --out .dev/issues/<N>/priority.json --no-assign --no-label --priority <word> --membership-reads 3` | source.md:117 | Task 18 |
| INF-030 | A helper exit of 1 or 2 is one warning line `priority unchecked: <reason>` and never a STOP | source.md:117 | Task 18 |
| INF-031 | `not set: Project Priority <value>: issue is not in the Project` | source.md:118 | Task 16 |
| INF-032 | Only the Priority field is written; Status, Pipeline and Iteration are untouched. | source.md:118 | Task 16 |
| INF-033 | The helper's 30-call budget is re-checked. | source.md:118 | Task 16 |
| INF-034 | Labels are checked, not written | source.md:119 | Task 18 |
| INF-035 | it is never a STOP and never removes anything | source.md:119 | none (ratio 0.50) |
| INF-036 | is recorded under the plan's artifacts as `priority-readers.md` | source.md:120 | Task 21 |
| INF-037 | Will Not becomes "Write any issue field other than Complexity and Priority." | source.md:121 | Task 19 |
| INF-038 | expect exit 1, 28 items, exactly 9 failed and 19 passed | source.md:125 | Task 3 |
| INF-039 | if the total is likely or already above 300, stop and report to the coordinator | source.md:126 | Task 21 |
| INF-040 | The four extra files (tiers guide, core-template pin test, the `ask_format.py` comment, the G01 document) follow the core templates, in that order. | source.md:129 | Task 21 |
| INF-041 | only summary and `FAILED`/`ERROR` lines of full runs are kept under the plan's artifacts | source.md:131 | Task 21 |
| INF-042 | nothing under `.claude/` | source.md:132 | Task 12 |
| INF-043 | yes the plans can change the extra files | source.md:138 | Task 3 |
| INF-044 | above the TL;DR line and above `## [HUMAN]` | source.md:142 | Task 10 |
| INF-045 | the four create templates move Priority to the top too | source.md:143 | Task 5 |
| INF-046 | labels are checked for agreement but not written | source.md:144 | Task 18 |
| INF-047 | the plan stops at the size gate and offers a two-part split | source.md:146 | none (ratio 0.50) |
| INF-048 | `issue_criteria.py` (consumer, unchanged) | source.md:33 | none (ratio 0.50) |
| INF-049 | without `--no-assign` and `--no-label` the helper assigns the running login and applies the trigger label, which create mode must never do (B6) | source.md:112 | none (ratio 0.38) |
| INF-050 | They are outside the issue's own allowed list. | source.md:31 | Task 21 |

Postscript: no inferred row was dropped.

