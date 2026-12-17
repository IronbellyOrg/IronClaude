---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildAnUnattende-20261214-025341
version: "1"
priority: Medium
created_date: "2026-12-14"
---

# Unattended mode for /sc:spec-panel-stoprule (issue 734)

Source: ./source.md
Goal: A worker started with `Command: /sc:spec-panel-stoprule @<plan> --mode critique --unattended --report-dir <dir>` runs the whole review loop (steps S0 to S10 of the protocol skill) in one session and writes `<dir>/return-contract.yaml` carrying a status of succeeded, blocked or failed plus the computed verdict, with no person and no coordinator session at the terminal, while attended behaviour, `stoprule.py`, the rubric and the 3-review cap stay exactly as they are.

## Constraints

- Source of truth is `src/superclaude/`. Edit only there, in `tests/`, and in the three `plugins/superclaude/` mirrors named in Tasks 4 and 8. The development copies under `.claude/` are sync-dev output made by `make sync-dev`; they are never edited by hand and never staged. Stage `.dev/tasks` (`git add .dev/tasks`) together with the `src/`, `plugins/` and `tests/` changes when the work is committed.
- This plan ends in the local working tree. No push, no pull request, no GitHub write: the coordinator performs those later (`/sc:pr-submit --monitor 3`). No task here commits.
- Installed primitives (the command file, the protocol skill, the worker contract, the routing guide) never name a `src/superclaude/` path or an Orca command. They name installed locations only, for example `~/.claude/WORKER-CONTRACT.md` and `~/.claude/rules/prompts/document_review_loop_prompts.md`. `tests/skills/test_spec_panel_stoprule.py::test_no_new_src_superclaude_paths` and `_check_unattended_section` in `tests/skills/test_worker_contract.py` enforce this.
- Out of scope, enforced by leaving the files byte-identical: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `refs/rubric.md` (pinned hash prefix `dbc4926c7421`), `refs/canaries.json`, `src/superclaude/agents/finding-grader.md`, the 3-review cap, and every attended path of the command. Also out of scope: any waiver of the `/sc:implement` plan-review gate (issue 733), the coordinator's own rules for consuming the contract, and unattended modes for other commands.
- Reading of the issue that this plan fixes (the issue text points two ways): the worker runs the Reviser itself on a copy under its report directory, ends `blocked`, and the coordinator decides what to do with the copy and starts the next review as a new Task (WC-6). The Reviser never touches the input plan. A review that follows an unattended fix cycle takes the revised copy as its specification and the previous review's saved snapshot as `--baseline`, because `stoprule.py seal` refuses a specification that changed after `begin`.
- Stale claim carried from the 2026-11-24 issue comment: the stoprule command, protocol skill, `stoprule.py`, rubric, canaries and grader agent are NOT absent. They already exist under `src/superclaude/` and the two mirrors under `plugins/superclaude/` (promotion commit `d31dc295f`). No promotion work is part of this plan.
- Known limit, documented and not fixed here: a review that ends FAIL with reason `incomplete` (grader or auditor unusable twice) still counts as one of the 3 reviews, because `stoprule.py begin --re-review` counts every prior report. The skill text says so; changing it would change the cap, which is out of scope.
- The command file is a line-pinned variant of the 472-line base fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md`. Every new or changed line of the command file needs a matching rule in `expected_lines` of `tests/skills/test_spec_panel_stoprule.py`, so the command edit (Task 1) and the drift-test edit (Task 5) must agree line for line.
- New lines in the command file and the skill must not trip the write-verb audit (`test_every_write_verb_hit_is_classified` in `tests/skills/test_worker_contract.py`): write "stages, commits and pushes nothing" in plain words and never type a git or gh verb phrase.

## Phase 1: Command and protocol text

## Task 1: Add the Unattended mode section to the command file

Edit `src/superclaude/commands/spec-panel-stoprule.md` in three places.

First, the Activation note: replace the sentence "This variant deliberately has no `## Unattended mode` section and does not accept `--unattended`; its base is the 472-line Arm B `spec-panel.md`." with one sentence saying that under `--unattended` the command runs as a worker and applies the `## Unattended mode` section below, keeping the remark about its 472-line Arm B base.

Second, Usage: add one third usage line after the existing second one: `/sc:spec-panel-stoprule @<file> --mode critique --unattended --report-dir <dir> [--re-review <prior-report> --baseline <saved-copy>] [--focus area1,area2,...] [--experts "name1,name2"]`. The file's frontmatter has no `argument-hint` key; add none.

Third, insert a new `## Unattended mode` section directly before `## Boundaries`, shaped like the same-named sections in `src/superclaude/commands/spec-panel.md`, `troubleshoot.md` and `workflow.md` (first line: the shared rules are in `~/.claude/WORKER-CONTRACT.md`, read it first; then one bullet per heading below):

- Switch: applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing applies and no worker contract is written.
- Report directory: `--report-dir <dir>` only, with the WC-4 refusal text printed in chat only when it is missing. A directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, one that cannot be created or written, and one that already holds a `return-contract.yaml` or a review report, counts as no usable report directory. The attended `--output <file>` is refused under `--unattended` (file-valued, it could write outside the report directory).
- Input and flags: the specification is one readable `@file` (inline content is refused, because the plan-review gate binds a hash to a file). `--mode critique` is required; `--mode socratic`, `--mode discussion` and a missing `--mode` are refused before any work with a `failed` contract naming the flag in `reason`. `--improve` is refused (the only edit the loop may make is the Reviser's copy). `--re-review <prior report>` and `--baseline <saved copy>` pass through as in attended use, both or neither as the existing Review Loop rule 1 says.
- Contract: `<report-dir>/return-contract.yaml` on every outcome with the WC-4 worker fields. `report_path` is `<report-dir>/spec-panel-stoprule-report.md` (null when the run stopped before the report exists). `artifacts` lists the specification snapshot, each grader reply file, the audit reply, the revised copy and its disposition file, and the handoff files of WC-15, minus git-ignored paths. A `stoprule:` mapping carries `verdict`, `reason`, `review`, `cap`, `confirmed`, `open_ids`, `spec12`, `check_exit` and `revised_copy`, read from the report's last sentinel line and from `stoprule.py` output and never typed from memory. The report stays the proof: `stoprule.py check` re-runs on it.
- Status mapping, one line each, with the full table in the protocol skill: PASS is `succeeded`; FAIL at review 1 or 2 is `blocked` with finding ids and counts only in `blocked_question`; FAIL at review 3 is `blocked` naming the report's `## Escalation to the user` section; `begin` exit 4 is `blocked` and never starts a review; reason `incomplete`, exit 5 and exit 6 are `failed`; no `verdict:` line is ever typed.
- Gates: none. Behavioral Flow steps 6 to 6d (Improve, TDD and PRD scoped output) do not run, so no `target_release` question arises. The command never calls `AskUserQuestion`, never ends on a chat question and never says STOP AND WAIT (WC-2).
- Independence: the review worker is a Task of its own, never the Task that wrote the plan and never the Task that builds it. The build step only reads the finished report. The Reviser edits only a copy under `<report-dir>/revised/`; the input plan bytes are never changed. The blind graders never see who wrote the plan.
- Nested invocations: none. The protocol skill is this command's own activation, and the graders, the auditor and the Reviser are Agent-tool subagents, not `/sc:` commands.
- Outward actions: stages, commits and pushes nothing; writes only inside the report directory.

Keep the section free of the text `nested/`, of any `src/superclaude/` path, of Orca command names and of `AskUserQuestion` (the phrase "never calls" is allowed only in the form that omits the tool name).

Acceptance criteria:
- `src/superclaude/commands/spec-panel-stoprule.md` has exactly one line equal to `## Unattended mode`, placed before `## Boundaries`, and the old sentence "This variant deliberately has no `## Unattended mode` section" no longer appears.
- The section names `~/.claude/WORKER-CONTRACT.md`, `--report-dir`, `return-contract.yaml`, `--mode critique`, `--re-review` and `--baseline`, and contains none of `src/superclaude/`, `nested/`, an Orca command name matched by `_ORCA_NAME_RE` in `tests/skills/test_worker_contract.py`, or the word `AskUserQuestion`.
- Every attended line of the file is unchanged except the Activation sentence and the one added Usage line (checked in Task 5 by the drift test).

## Task 2: Add the worker-run clauses to the protocol skill

Depends on: Task 1

Edit `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` (frontmatter `allowed-tools: Read, Write, Bash, Agent` stays). Add a section `## Unattended mode (worker run)` after the "Failure table" section and before "Do not". It applies only when the command's `## Unattended mode` section is in force and states:

- One session runs both columns of the "Who runs which step" table in order S0 to S10, exactly as that section already allows when no coordinator exists. Before S0 the session copies the specification byte for byte to `<report-dir>/spec/<file name>` and runs every script call against that snapshot, so `check` can re-verify the report later; the original is read once and never written. The report is `<report-dir>/spec-panel-stoprule-report.md`.
- The session dispatches the S4 grader batches (one Agent call per batch, all in one message, `subagent_type: finding-grader`, prompt unchanged) and the S6 audit itself, and saves each reply verbatim under `<report-dir>/replies/` (`grade-<batch>.txt`, `audit.txt`) before applying it. The grader still never sees the report, the specification path, a reviewer label or an expert name.
- Reviser step (new, unattended only), run after S10 when the verdict is FAIL, the review number is below the cap and the Reviser brief's `Reviser range:` is not `NONE`: first read `~/.claude/rules/prompts/document_review_loop_prompts.md` in full (if it cannot be read, skip the Reviser and say `no revised copy` in the contract). Copy the snapshot to `<report-dir>/revised/<file name>`, start one general-purpose Agent with that file's REVISE prompt filled with the D1..Dk range and the revised copy as the candidate, save its fix map to `<report-dir>/revised/disposition.md`, and run `check-disposition --report <report> --disposition <report-dir>/revised/disposition.md`. The Reviser edits only the revised copy.
- Worker-status table, in this precedence order, naming the exit codes and verdict reasons of `stoprule.py` exactly: `begin` exit 4 gives `blocked` (the script's printed text is the question, no report is written); exit 5 from any call, or `check` exit 6, gives `failed` (the script message in `reason`); a final verdict FAIL with reason `incomplete` (a grader reply invalid twice, an unavailable Agent tool, a missing or invalid audit reply) gives `failed` at any review number, and the skill states that such a review still counts toward the cap; verdict PASS (reason `none`) with `check` exit 0 gives `succeeded`; verdict FAIL with reason `confirmed` or `unresolved-prior` at review 1 or 2 gives `blocked`; the same at review 3 gives `blocked` naming the `## Escalation to the user` section. The `blocked_question` for a FAIL carries the review number, the reason, the count and the ids of the open blocking findings, the revised-copy path or `none`, and the question whether to start review N+1 as a new Task with `--re-review <this report> --baseline <this snapshot>` on the revised copy. It never carries a quote or an outcome sentence of a finding.
- Independence: the session that runs this loop is never the session that wrote the plan or the one that builds it; the graders and the auditor are fresh Agent calls.
- The session never writes a `verdict:` line, never edits a ledger line after `seal`, and never runs a fourth review (`begin` exits 4).

The text must not name any `src/superclaude/` path (use `~/.claude/...` installed paths) and must use the existing `uv run --no-project python "<skill base>/scripts/stoprule.py"` form for every script call.

Acceptance criteria:
- The new section exists once in the skill, names `begin` exit 4, exit 5, `check` exit 6 and the reasons `incomplete`, `confirmed`, `unresolved-prior`, and contains the table rows for succeeded, blocked (review 1 or 2), blocked (review 3) and failed.
- `tests/skills/test_spec_panel_stoprule.py::test_no_new_src_superclaude_paths` and `::test_skill_uses_the_uv_no_project_form_and_installs_standalone` still pass, and `refs/rubric.md` still hashes to the pinned prefix.
- The scripts under `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/` and `refs/` are byte-identical to `HEAD`.

## Phase 2: Shared contract and routing

## Task 3: Update the worker contract for the converted command

Depends on: Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md` (section 5, "Coordinator brief template", and one line of section 1):

- Brief table: add a row `| \`/sc:spec-panel-stoprule\` | \`--report-dir <dir>\`; \`--mode critique\` only; \`--re-review <prior report> --baseline <saved copy>\` for review 2 or 3; its own Task, never the planning or the implement Task |` after the `/sc:spec-panel` row. Change the sentence that ends "so it has 13 rows" to count 14 rows and name `/sc:spec-panel-stoprule` as the command added after P2. Before editing, grep `tests/` for any pin of the old count sentence and update that pin in Task 6.
- Add one bullet after the "From P2 ..." bullet: `/sc:spec-panel-stoprule` accepts `--unattended` too, under the same guard test; it joins the default set only after a live check passes, and until then the coordinator puts the flag on it only when the user's instruction names that command or names the plan-review step. Keep the "From P2" bullet itself unchanged (a test requires exactly one bullet that starts with "- From P2 ").
- Section 1, the "Person-mode flags are refused" definition: add `--mode socratic` and `--mode discussion` of `/sc:spec-panel-stoprule` to the flag list, as additive wording only (check `RULE_PHRASES` in `tests/skills/test_worker_contract.py` first).

Acceptance criteria:
- The brief table has a row starting with `| \`/sc:spec-panel-stoprule\` |` and the section-5 count sentence says 14 rows.
- The contract text has exactly one bullet starting with "- From P2 " and one new bullet naming `/sc:spec-panel-stoprule` outside the table.
- No other line of section 4 or section 5 changes, so every coordinator rule keeps its wording (the test updates for this text land in Task 6).

## Task 4: Name the worker route in the routing guide and its plugin copy

Depends on: Task 3

Edit `src/superclaude/core/HOW-WE-WORK.md`: in the bullet that begins "`--unattended` is the default on a worker's `Command:` line" (the one with the two-copy test), add one sentence: the plan review loop has a worker route, `Command: /sc:spec-panel-stoprule @<plan> --mode critique --unattended --report-dir <dir>`, run as its own Task, ending succeeded on PASS and blocked on FAIL, with the coordinator reading the contract. Do not change the level table, so the level-table copy in `src/superclaude/core/CLAUDE.md` is not touched. Then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

Acceptance criteria:
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` reports identical files.
- `uv run pytest tests/commands/test_routing_plugin_parity.py tests/core/test_how_we_work_routing_table.py tests/core/test_how_we_work_worktree_policy.py tests/cli/test_how_we_work_install.py -q` passes.

## Phase 3: Tests

## Task 5: Update the stoprule drift test for the new section

Depends on: Task 4

Edit `tests/skills/test_spec_panel_stoprule.py`:

- In `INSERTED_AFTER_TITLE`, replace the last tuple (`("startswith", "This variant deliberately has no `## Unattended mode` section")`) with a `startswith` rule for the new Activation sentence written in Task 1.
- Teach `expected_lines` and `drift` the two new insertions: the third Usage line directly after `SECOND_USAGE` (exact string from Task 1), and the `## Unattended mode` block directly before the base line `## Boundaries` (line 449 of the pinned base fixture). A block rule must pin the heading line exactly and check the block's other lines against a list of `startswith` prefixes or a pinned hash of the block, so that an edit inside the block fails the test and the same block pasted elsewhere fails it.
- Replace `test_variant_has_no_unattended_mode` with `test_variant_has_one_unattended_mode_section`: exactly one `^## Unattended mode\s*$` line, located before `## Boundaries`, and every line containing `--unattended` is either the Activation sentence, the third Usage line or inside the section.
- Keep `test_base_fixture_is_the_472_line_arm_b_file` (the base fixture has no such section and stays byte-identical) and `test_no_new_src_superclaude_paths`.
- Add mutation cases to `test_drift_check_catches_a_changed_inherited_line` or a sibling test: a changed word inside the section, the section duplicated, the section moved after `## Boundaries`, and the third Usage line removed each make `drift(...)` non-empty.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_stoprule.py -q` passes with the edited command file, and a test inside the file shows that the pre-edit command text (rebuilt from the base fixture plus the old Activation sentence) makes `drift` non-empty.
- All ten existing mutation cases (a) to (j) still pass unchanged.

## Task 6: Register the command in the worker contract tests

Depends on: Task 5

Edit `tests/skills/test_worker_contract.py`:

- Add `POST_P2_COMMANDS = ("spec-panel-stoprule",)` after `P2_COMMANDS` (line 1015) with a comment that it is the command converted after P2, and add its `UNATTENDED_EXPECT` entry: flags `["--mode critique", "--mode socratic", "--mode discussion", "--re-review", "--baseline"]`, phrases drawn from the Task 1 section (`spec-panel-stoprule-report.md`, `blocked_question`, `## Escalation to the user`, `<report-dir>/revised/`, `never changed`, the refusal wording for `--improve` and `--output`), and `nested: []`.
- `_check_p1_set` (line 2302): widen the upper bound to `set(commands) | set(P2_COMMANDS) | set(POST_P2_COMMANDS)`. `_check_p2_set` (line 2500): accept the post-P2 tuple, require `UNATTENDED_EXPECT` to equal P1 plus P2 plus post-P2, change the count assertion from 23 to 24 and its message, and add the post-P2 command files to the existence loop. Update `_P2_SET_DEFECTS` and its three callers (lines 2513, 2540, 2545) so every defect case still fails for the right reason, and add a defect case for a missing post-P2 entry.
- Add `test_post_p2_brief_row_and_bullet`: the table row for `/sc:spec-panel-stoprule` exists, exactly one bullet starts with "- From P2 ", the new post-P2 bullet exists once, and removing the row or the bullet from a copy of the contract text makes the check fail (same style as `test_p2_brief_check_fails_when_a_row_is_removed`).
- Update any pin of the old "13 rows" sentence found by grep in Task 3.
- `test_nested_lists_match_the_p2_nesting` and `EXPECTED_NESTING` stay unchanged because the new entry has no nested command.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_unattended_sections_match_the_listed_commands`, `test_every_write_verb_hit_is_classified` (no new classification entry is needed, or each new one has a one-line reason) and `test_classification_table_has_no_stale_entries`.
- `UNATTENDED_COMMANDS` has 24 members and contains `spec-panel-stoprule`.

## Task 7: Add the section pin test, the status-table guard and the independence fixture

Depends on: Task 6

Create `tests/skills/test_spec_panel_stoprule_unattended.py`. It imports `stoprule.py` by path the way `tests/review/test_review_stoprule_roundtrip.py` does, and reuses the fixtures under `tests/skills/fixtures/stoprule/ctl-r1/` and the report-building approach of `tests/skills/test_stoprule_script.py` and the round-trip test. It holds:

- Section pins: the command's `## Unattended mode` section contains `WORKER-CONTRACT.md`, `--report-dir`, `return-contract.yaml` and `--mode critique`, and contains none of `src/superclaude/`, an Orca command name, `AskUserQuestion` or `nested/`; each refused flag (`--mode socratic`, `--mode discussion`, a missing `--mode`, `--improve`, `--output`) is named as refused; the independence sentence (never the planning or the implement Task) and the sentence that the input plan bytes are never changed are present.
- Status-table guard: parse the exit constants and verdict reasons out of `stoprule.py` (`EXIT_HALT`, `EXIT_STOP`, `EXIT_TAMPER`, and the reasons `confirmed`, `unresolved-prior`, `incomplete`, `none` returned by `compute_verdict`) and assert that the skill's worker-status table names each one next to the right status, so a later change to the script's codes or reasons fails this test until the table is updated. Assert the `blocked_question` template names ids and counts and never the words `quote` or `outcome`.
- Keystone fixture on the real script: in a temporary directory build a review-1 FAIL report with `stoprule.py` commands against a snapshot copy of a fixture specification inside a fake report directory; record the sha256 of the original; write a revised copy under `<report-dir>/revised/`; run `begin --re-review <report> --baseline <snapshot> --spec <revised copy>` and assert exit 0 and review 2; build a review-3 FAIL report the same way and assert `begin --re-review` on it exits 4; assert the original file's sha256 is unchanged and that every file the run wrote lies under the temporary report directory.
- Mirror parity: `plugins/superclaude/commands/spec-panel-stoprule.md` equals the source command byte for byte, and `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` equals the source skill.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_stoprule_unattended.py -q` passes after Task 8 has copied the mirrors, and the keystone test fails if `stoprule.py begin` is pointed at the original plan after it was edited (a deliberate-break case inside the test file proves this).
- The status-table guard fails when one exit code or reason name is removed from a copy of the skill text.
- `uv run pytest tests/skills/test_stoprule_script.py tests/review/test_review_stoprule_roundtrip.py -q` still passes unchanged.

## Phase 4: Mirrors and regression gate

## Task 8: Sync the development copies and refresh the plugin mirrors

Depends on: Task 7

Run `make sync-dev` so the gitignored development copies match `src/superclaude/`, then copy exactly three files to their mirrors: `src/superclaude/commands/spec-panel-stoprule.md` to `plugins/superclaude/commands/spec-panel-stoprule.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` to `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, and (already done in Task 4) the routing guide. Leave the other plugin command copies alone: many of them already differ from `src/` and are not part of this issue. Do not touch any path under the `.claude/` folder by hand and do not stage any of them; stage only `.dev/tasks` and the `src/`, `plugins/` and `tests/` paths named in this plan.

Acceptance criteria:
- `make verify-sync` exits 0 and `make lint-architecture` exits 0.
- `cmp` shows the two mirrored files identical to their sources, and `git status --short` lists no path under the `.claude/` folder as a staged change.
- `uv run pytest tests/skills tests/commands tests/core tests/review tests/recommend -q` and `make lint` pass, with `tests/skills/test_stoprule_script.py` unchanged and green.
- A manual spot check records the following in the final summary (not a test): read the command's `## Unattended mode` section and the skill's worker-run section side by side and confirm that every status in the command's one-line mapping appears in the skill's table with the same wording.
