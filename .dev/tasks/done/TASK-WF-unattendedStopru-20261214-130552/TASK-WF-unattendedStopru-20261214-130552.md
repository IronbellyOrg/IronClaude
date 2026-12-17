---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-unattendedStopru-20261214-130552
version: "1"
priority: Medium
created_date: "2026-12-14"
---

# Unattended mode for /sc:spec-panel-stoprule (issue 734)

Source: ./source.md
Goal: A worker started with `Command: /sc:spec-panel-stoprule @<plan> --mode critique --unattended --report-dir <dir>` runs the whole review loop (steps S0 to S10 of the protocol skill) in one session and writes `<dir>/return-contract.yaml` carrying a worker status (succeeded, blocked or failed) plus the computed verdict, with no person and no coordinator session at the terminal, while attended behaviour, `stoprule.py`, the rubric and the 3-review cap stay exactly as they are.

## Constraints

- Source of truth is `src/superclaude/`. Edit only there, in `tests/`, in the three `plugins/superclaude/` mirrors named in Tasks 4 and 5, and on the five documentation lines named in Task 4 (G8). The development copies under `.claude/` are sync-dev output made by `make sync-dev`; they are never edited by hand and never staged. When the work is later committed, whoever commits stages `.dev/tasks` (`git add .dev/tasks`) together with the `src/`, `plugins/` and `tests/` changes (issue 734, Step 5; the staging line of `./source.md` is a short paraphrase and its Revision 1 section corrects it). No task here commits, pushes or opens a pull request; the coordinator does those later (`/sc:pr-submit --monitor 3`).
- Installed primitives (the command file, the protocol skill, the worker contract, the routing guide) never name a `src/superclaude/` path or an Orca command. They name installed locations only, for example `~/.claude/WORKER-CONTRACT.md` and `~/.claude/rules/prompts/document_review_loop_prompts.md`. `tests/skills/test_spec_panel_stoprule.py::test_no_new_src_superclaude_paths` and `_check_unattended_section` in `tests/skills/test_worker_contract.py` enforce this.
- Out of scope, enforced by leaving the files byte-identical (`git diff --quiet HEAD -- <path>` exits 0 before any commit): `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `refs/rubric.md` (pinned hash prefix `dbc4926c7421`), `refs/canaries.json`, `src/superclaude/agents/finding-grader.md`, the 3-review cap, and every attended path of the command. Also out of scope: any waiver of the `/sc:implement` plan-review gate (issue 733), the coordinator's own rules for consuming the contract, and unattended modes for other commands.
- Reading of the issue that this plan fixes (the issue text points two ways): the worker runs the Reviser itself on a copy under its report directory, ends `blocked`, and the coordinator decides what to do with the copy and starts the next review as a new Task (WC-6). The Reviser never touches the input plan. A review that follows an unattended fix cycle takes the revised copy as its specification and the previous review's saved snapshot as `--baseline`, because `stoprule.py seal` refuses a specification that changed after `begin`. The Reviser is a separate step after S10 and outside Review Loop rule 4 of the command (rule 4 concerns the review run and its `--re-review` mode, which writes no revised specification).
- Stale claim carried from the 2026-11-24 issue comment: the stoprule command, protocol skill, `stoprule.py`, rubric, canaries and grader agent are NOT absent. They already exist under `src/superclaude/` and the mirrors under `plugins/superclaude/` (promotion commit `d31dc295f`). No promotion work is part of this plan.
- Review number rule, to be stated in the skill and never described any other way: `stoprule.py begin` takes the review number from the one prior report's sentinel (prior N plus 1); it does not count earlier reports. A review that ends `failed` keeps the number it was given, and a retry that reuses the same prior report reruns the same review number.
- The command file is a line-pinned variant of the 472-line base fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md`, and `make lint-architecture` fails any command file above 500 lines. The file is 481 lines today, so the whole added block (heading through its trailing blank line) is at most 18 lines and the file at most 500 lines. Every new or changed line needs a matching exact rule in `expected_lines` of `tests/skills/test_spec_panel_stoprule.py`, so Task 1 and Task 6 must agree line for line.
- New lines in the command file and the skill must not trip the write-verb audit (`test_every_write_verb_hit_is_classified` in `tests/skills/test_worker_contract.py`): write "stages, commits and pushes nothing" in plain words and never type a git or gh verb phrase.
- Task order rule: each task's own acceptance check must be able to pass when that task is checked, because `/sc:implement` checks a task's criteria before it starts the next. The sync and mirror copy (Task 5) therefore comes before the tests that compare mirrors (Task 8). A later task that edits the command or the skill repeats the copy of Task 5 and names the equality check in its acceptance.

## Phase 1: Command and protocol text

## Task 1: Add the Unattended mode section to the command file

Edit `src/superclaude/commands/spec-panel-stoprule.md` in three places, within the line budget of the Constraints (the added block at most 18 lines, one line per bullet, the file at most 500 lines).

First, the Activation note: replace the sentence "This variant deliberately has no `## Unattended mode` section and does not accept `--unattended`; its base is the 472-line Arm B `spec-panel.md`." with one sentence saying that under `--unattended` the command runs as a worker and applies the `## Unattended mode` section below, keeping the remark about its 472-line Arm B base.

Second, Usage: add one third usage line after the existing second one: `/sc:spec-panel-stoprule @<file> --mode critique --unattended --report-dir <dir> [--re-review <prior-report> --baseline <saved-copy>] [--focus area1,area2,...] [--experts "name1,name2"]`. The file's frontmatter has no `argument-hint` key; add none.

Third, insert a new `## Unattended mode` section directly before `## Boundaries`, shaped like the same-named sections in `src/superclaude/commands/spec-panel.md`, `troubleshoot.md` and `workflow.md` (first line: the shared rules are in `~/.claude/WORKER-CONTRACT.md`, read it first), with exactly these bullets, each on one line:

- Switch: applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing applies and no worker contract is written.
- Report directory: `--report-dir <dir>` only, with the WC-4 refusal printed in chat only when it is missing; a directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, one that cannot be created or written, and one that already holds a `return-contract.yaml` or a review report, counts as no usable report directory; the attended `--output <file>` is refused under `--unattended`.
- Input and flags: the specification is one readable `@file` (inline content is refused); `--mode critique` is required and `--mode socratic`, `--mode discussion` or a missing `--mode` is refused before any work with a `failed` contract naming the flag in `reason`; `--improve` is refused; `--re-review <prior report>` and `--baseline <saved copy>` pass through, both or neither; one without the other is refused before any work with a `failed` contract naming the missing flag in `reason`.
- Contract: `<report-dir>/return-contract.yaml` on every outcome with the WC-4 worker fields; `report_path` is `<report-dir>/spec-panel-stoprule-report.md`; `artifacts` lists the specification snapshot, the reply files, the revised copy with its disposition file and the WC-15 handoff files, and paths git ignores are left out (WC-4); a `stoprule:` mapping carries `verdict`, `reason`, `review`, `cap`, `confirmed`, `unconfirmed`, `open_ids`, `spec12`, `check_exit` and `revised_copy`, read from the report's last sentinel line and from `stoprule.py` output and never typed from memory.
- Status: checked first, exit 5, `check` exit 6, reason `incomplete` or `unconfirmed` above 0 is `failed`; then PASS with `check` exit 0 is `succeeded`; FAIL at review 1 or 2 is `blocked` with finding ids and counts (never finding text) in `blocked_question`; FAIL at review 3 is `blocked` naming `## Escalation to the user`; `begin` exit 4 is `blocked` and never starts a review; the full table is in the protocol skill.
- Gates: none; no question is asked, and Behavioral Flow steps 6 to 6d do not run.
- Independence: the review worker is a Task of its own, never the Task that wrote the plan and never the Task that builds it; the Reviser edits only a copy under `<report-dir>/revised/`; the input plan bytes are never changed; the blind graders never see who wrote the plan.
- Nested invocations: none; the protocol skill is this command's own activation, and the graders, the auditor and the Reviser are Agent-tool subagents, not `/sc:` commands.
- Outward actions: stages, commits and pushes nothing; writes only inside the report directory.

Keep the section free of the text `nested/`, of any `src/superclaude/` path, of Orca command names and of the tool name `AskUserQuestion`.

Acceptance criteria:
- `wc -l src/superclaude/commands/spec-panel-stoprule.md` prints at most 500, and the added block from `## Unattended mode` up to the line before `## Boundaries` is at most 18 lines.
- The file has exactly one line equal to `## Unattended mode`, placed before `## Boundaries`; the old sentence "This variant deliberately has no `## Unattended mode` section" no longer appears.
- The section names `~/.claude/WORKER-CONTRACT.md`, `--report-dir`, `return-contract.yaml`, `--mode critique`, `--re-review`, `--baseline` and the exact phrase `paths git ignores are left out (WC-4)`, and contains none of `src/superclaude/`, `nested/`, an Orca command name matched by `_ORCA_NAME_RE` in `tests/skills/test_worker_contract.py`, or the word `AskUserQuestion`.
- Every attended line of the file is unchanged except the Activation sentence and the one added Usage line (checked by `git diff HEAD -- src/superclaude/commands/spec-panel-stoprule.md`, which shows three hunks) (G6).

## Task 2: Add the worker-run clauses to the protocol skill

Depends on: Task 1

Edit `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` (frontmatter `allowed-tools: Read, Write, Bash, Agent` stays; the attended failure table and "Do not" list stay as they are). Add a section `## Unattended mode (worker run)` after the "Failure table" section and before "Do not". It applies only when the command's `## Unattended mode` section is in force and states:

- One session runs both columns of the "Who runs which step" table in order S0 to S10, as that section already allows when no coordinator exists. Before S0 the session copies the specification byte for byte to `<report-dir>/spec/<file name>` and runs every script call on that snapshot, so `check` can re-verify the report later; the original is read once and never written. Reviewers cite the specification by the snapshot path, written relative to the repository root, so the report directory lies under that root (or `--root` is passed) (G7), never by the original plan path, so the blind grader never sees the original path. The report is `<report-dir>/spec-panel-stoprule-report.md`.
- The session dispatches the S4 grader batches (one Agent call per batch, all in one message, `subagent_type: finding-grader`, prompt unchanged) and the S6 audit itself, and saves each reply verbatim under `<report-dir>/replies/` (`grade-<batch>.txt`, `audit.txt`) before applying it. The grader never sees the report, the specification path, a reviewer label or an expert name.
- Review number: `begin` takes the review number from the one prior report's sentinel (prior N plus 1) and counts no other report; a review that ends `failed` keeps the number it was given, and a retry that reuses the same prior report reruns that number.
- Worker-status table, in this precedence order, naming the exit codes and sentinel values of `stoprule.py` exactly: `begin` exit 4 gives `blocked` (no report is written; the one-line `blocked_question` names the prior report's `## Escalation to the user` section and does not copy the script's printed text) (G9); exit 5 from any script call, `check` exit 6, or a last sentinel line showing `reason=incomplete` OR `unconfirmed=` above 0 gives `failed` (this row is checked before every row below; `verdict` and `reason` are copied unchanged into the `stoprule:` mapping, `unconfirmed=<n>` goes into the contract `reason`, no Reviser is dispatched; it covers a grader reply invalid twice, an unavailable Agent tool, an auditor reply that is missing or invalid, and an uncovered hunk); verdict PASS with `check` exit 0 gives `succeeded`; verdict FAIL with reason `confirmed` or `unresolved-prior` at review 1 or 2 gives `blocked`; the same at review 3 gives `blocked` naming the report's `## Escalation to the user` section and offering no further review. A `failed` review 3 also names that section in the contract `reason`, because the report still carries it.
- The `blocked_question` is written as one marked line `blocked_question: <text>`. For review 1 or 2 it names the review number, the reason, the count and the ids of the open blocking findings (one row each in the report's `## Reviser brief` display table, D-id with ledger id; the count is the number of rows), the revised-copy path or `none`, and the question whether to start review N+1 as a new Task with `--re-review <this report> --baseline <this snapshot>` on the revised copy. For review 3 it names the `## Escalation to the user` section and asks no continuation question. The line never carries finding text, and the words `quote` and `outcome` do not occur in it.
- Reviser step, a separate step after S10 and outside Review Loop rule 4 of the command: it runs only at review 1 or 2, only when the verdict is FAIL, the `Reviser range:` line is not `NONE` and the status is not `failed`. First read `~/.claude/rules/prompts/document_review_loop_prompts.md` in full; if it cannot be read, skip the Reviser and set `revised_copy` to `null`. Copy the snapshot to `<report-dir>/revised/<file name>` and start one general-purpose Agent with that file's REVISE prompt filled with the D1..Dk range and the revised copy as the candidate, and also give it the report path and the instruction to read the report's `## Reviser brief`, to edit only the quoted text and the listed sites, and to end with the fix map. Save the fix map to `<report-dir>/revised/disposition.md` and run `check-disposition --report <report> --disposition <report-dir>/revised/disposition.md`. Then compare the revised copy with the snapshot: if they are identical, or the Reviser was unavailable, `revised_copy` is `null` and the `blocked_question` says no revised copy exists. The Reviser edits only the revised copy.
- Independence: the session that runs this loop is never the session that wrote the plan or the one that builds it; the graders, the auditor and the Reviser are fresh Agent calls.
- The session never writes a `verdict:` line, never edits a ledger line after `seal`, and never runs a fourth review (`begin` exits 4).

The text must not name any `src/superclaude/` path (use `~/.claude/...` installed paths) and must use the existing `uv run --no-project python "<skill base>/scripts/stoprule.py"` form for every script call.

Acceptance criteria:
- The new section exists once in the skill, names `begin` exit 4, exit 5, `check` exit 6, the reasons `incomplete`, `confirmed`, `unresolved-prior`, the sentinel value `unconfirmed=`, the paths `<report-dir>/spec/`, `<report-dir>/replies/` and `<report-dir>/revised/`, and holds the status table with rows for failed, succeeded, blocked at review 1 or 2 and blocked at review 3, with the failed row first among the verdict rows.
- `tests/skills/test_spec_panel_stoprule.py::test_no_new_src_superclaude_paths` and `::test_skill_uses_the_uv_no_project_form_and_installs_standalone` still pass, and `refs/rubric.md` still hashes to the pinned prefix.
- `git diff --quiet HEAD --` exits 0 for `scripts/stoprule.py`, `refs/rubric.md`, `refs/canaries.json` of this skill and for `src/superclaude/agents/finding-grader.md`.

## Phase 2: Shared contract and routing

## Task 3: Update the worker contract for the converted command

Depends on: Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md` (section 5, "Coordinator brief template", and one line of section 1):

- Brief table: add a row `| \`/sc:spec-panel-stoprule\` | \`--report-dir <dir>\`; \`--mode critique\` only; \`--re-review <prior report> --baseline <saved copy>\` for review 2 or 3; its own Task, never the planning or the implement Task |` after the `/sc:spec-panel` row. Change the sentence that ends "so it has 13 rows" to count 14 rows and name `/sc:spec-panel-stoprule` as the command added after P2. Before editing, grep `tests/` for any pin of the old count sentence and update that pin in Task 7.
- Add one bullet after the "From P2 ..." bullet: `/sc:spec-panel-stoprule` accepts `--unattended` too, under the same guard test; it joins the default set only after a live check passes, and until then the coordinator puts the flag on it only when the user's instruction names that command. Keep the "From P2" bullet itself unchanged (a test requires exactly one bullet that starts with "- From P2 ").
- Section 1, the "Person-mode flags are refused" definition: add `--mode socratic` and `--mode discussion` of `/sc:spec-panel-stoprule` to the flag list, as additive wording only (check `RULE_PHRASES` in `tests/skills/test_worker_contract.py` first).

Acceptance criteria:
- The brief table has a row starting with `| \`/sc:spec-panel-stoprule\` |` and the section-5 count sentence says 14 rows.
- The contract text has exactly one bullet starting with "- From P2 " and one new bullet naming `/sc:spec-panel-stoprule` outside the table.
- No other line of section 4 or section 5 changes, so every coordinator rule keeps its wording (the test updates for this text land in Task 7).

## Task 4: Name the worker route in the routing guide and its plugin copy

Depends on: Task 3

Edit `src/superclaude/core/HOW-WE-WORK.md`: in the bullet that begins "`--unattended` is the default on a worker's `Command:` line" (the one with the two-copy test), add one sentence: the plan review loop has a worker route, `Command: /sc:spec-panel-stoprule @<plan> --mode critique --unattended --report-dir <dir>`, run as its own Task, ending `succeeded` on PASS, `blocked` on FAIL with open blocking findings, and `failed` when the review process itself failed (for example a grader or the auditor could not finish), with the coordinator reading the contract. Do not change the level table, so the level-table copy in `src/superclaude/core/CLAUDE.md` is not touched. Then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

Also change five documentation lines that say the command has no `--unattended`, editing only that clause and keeping the rest of each line (G8): `docs/user-guide/flags.md:291` ("except that it takes no `--unattended` and no `--report-dir`" becomes a statement that it also takes them, with `--mode critique` only), `docs/user-guide/commands.md:1277` ("it has no `--unattended` and no `--report-dir`, by design, so it cannot run as a worker" becomes that under `--unattended --report-dir <dir>` it runs as a worker), `CHANGELOG.md:44` ("and has no `--unattended`" becomes "and `--unattended` with `--report-dir <dir>`"), `docs/designs/issue-watcher-chain-map.md:52` ("its command does not accept `--unattended`" becomes "its command accepts `--unattended`") and `docs/designs/issue-watcher-chain-map.md:143` ("deliberately has no `## Unattended mode` section and does not accept `--unattended`. Missing mechanism: an unattended mode for the plan review loop." becomes a statement that the command has the section and accepts the flag). Read each line again before editing, because other edits may move line numbers.

Acceptance criteria:
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` reports identical files.
- The added sentence names all three outcomes (`succeeded`, `blocked`, `failed`).
- None of the five documentation lines above still says the command has no `--unattended` or does not accept it, and `git diff HEAD -- docs CHANGELOG.md` shows changes on those five lines only (G8).
- `uv run pytest tests/commands/test_routing_plugin_parity.py tests/core/test_how_we_work_routing_table.py tests/core/test_how_we_work_worktree_policy.py tests/cli/test_how_we_work_install.py -q` passes.

## Phase 3: Sync and plugin mirrors

## Task 5: Sync the development copies and refresh the plugin mirrors of the command and the skill

Depends on: Task 4

Run `make sync-dev` so the gitignored development copies match `src/superclaude/`, then copy exactly two files to their mirrors: `src/superclaude/commands/spec-panel-stoprule.md` to `plugins/superclaude/commands/spec-panel-stoprule.md`, and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` to `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` (the other files of that skill folder are unchanged and already identical). The routing-guide mirror was done in Task 4. Leave the other plugin command copies alone: many already differ from `src/` and are not part of this issue. Do not touch any path under the `.claude/` folder by hand and do not stage any of them.

Acceptance criteria:
- `cmp` shows each of the two mirrored files identical to its source, and `diff -rq src/superclaude/skills/sc-spec-panel-stoprule-protocol plugins/superclaude/skills/sc-spec-panel-stoprule-protocol` prints nothing.
- `make verify-sync` exits 0 and `make lint-architecture` exits 0 (the command file is at most 500 lines).
- `git status --short` lists no path under the `.claude/` folder as a staged change.

## Phase 4: Tests

## Task 6: Update the stoprule drift test for the new section

Depends on: Task 5

Edit `tests/skills/test_spec_panel_stoprule.py`:

- In `INSERTED_AFTER_TITLE`, replace the last tuple (`("startswith", "This variant deliberately has no `## Unattended mode` section")`) with the exact new Activation sentence written in Task 1.
- Teach `expected_lines` and `drift` the two new insertions: the third Usage line directly after `SECOND_USAGE` (exact string from Task 1), and the `## Unattended mode` block directly before the base line `## Boundaries` (line 449 of the pinned base fixture). The block rule pins every line of the block exactly (a list of the exact lines, or a pinned sha256 of the block text together with the exact heading line); a list of `startswith` prefixes is not enough, because it lets a changed word after the prefix pass.
- Replace `test_variant_has_no_unattended_mode` with `test_variant_has_one_unattended_mode_section`: exactly one `^## Unattended mode\s*$` line, located before `## Boundaries`, and every line containing `--unattended` is either the Activation sentence, the third Usage line or inside the section.
- Keep `test_base_fixture_is_the_472_line_arm_b_file` (the base fixture has no such section and stays byte-identical) and `test_no_new_src_superclaude_paths`.
- Add mutation cases to `test_drift_check_catches_a_changed_inherited_line` or a sibling test: a changed word inside the section, the section duplicated, the section moved after `## Boundaries`, and the third Usage line removed each make `drift(...)` non-empty.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_stoprule.py -q` passes with the edited command file, and a test inside the file shows that the pre-edit command text (rebuilt from the base fixture plus the old Activation sentence) makes `drift` non-empty.
- All ten existing mutation cases (a) to (j) still pass unchanged.

## Task 7: Register the command in the worker contract tests

Depends on: Task 6

Edit `tests/skills/test_worker_contract.py`:

- Add `POST_P2_COMMANDS = ("spec-panel-stoprule",)` after `P2_COMMANDS` (line 1015) with a comment that it is the command converted after P2, and add its `UNATTENDED_EXPECT` entry: flags `["--mode critique", "--mode socratic", "--mode discussion", "--re-review", "--baseline"]`, phrases drawn from the Task 1 section (`spec-panel-stoprule-report.md`, `blocked_question`, `## Escalation to the user`, `<report-dir>/revised/`, `paths git ignores are left out (WC-4)`, `never changed`, the refusal wording for `--improve` and `--output`), and `nested: []`.
- `_check_p1_set` (line 2302): widen the upper bound to `set(commands) | set(P2_COMMANDS) | set(POST_P2_COMMANDS)`. `_check_p2_set` (line 2500): accept the post-P2 tuple, require `UNATTENDED_EXPECT` to equal P1 plus P2 plus post-P2, change the count assertion from 23 to 24 and its message, and add the post-P2 command files to the existence loop. Update `_P2_SET_DEFECTS` and the three tests that call `_check_p2_set` (`test_p2_command_set_is_complete`, `test_p2_set_check_fails_on_a_missing_extra_or_repeated_command`, `test_p2_set_check_fails_when_a_command_file_is_missing`) so every defect case still fails for the right reason, and add a defect case for a missing post-P2 entry.
- Add `test_post_p2_brief_row_and_bullet`: the table row for `/sc:spec-panel-stoprule` exists, exactly one bullet starts with "- From P2 ", the new post-P2 bullet exists once, and removing the row or the bullet from a copy of the contract text makes the check fail (same style as `test_p2_brief_check_fails_when_a_row_is_removed`).
- Add `test_post_p2_artifacts_wording`: the new command's section contains `paths git ignores are left out (WC-4)`; the existing F1 check (`:2731`) and `P2_GATES` (`:2604`) cover P2 commands only and stay unchanged.
- Update any pin of the old "13 rows" sentence found by grep in Task 3.
- `test_nested_lists_match_the_p2_nesting` and `EXPECTED_NESTING` stay unchanged because the new entry has no nested command.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_unattended_sections_match_the_listed_commands`, `test_every_write_verb_hit_is_classified` (no new classification entry is needed, or each new one has a one-line reason) and `test_classification_table_has_no_stale_entries`.
- `UNATTENDED_COMMANDS` has 24 members and contains `spec-panel-stoprule`.

## Task 8: Add the section pins, the status fixtures and the independence fixture

Depends on: Task 7

Create `tests/skills/test_spec_panel_stoprule_unattended.py`. It imports `stoprule.py` by path the way `tests/review/test_review_stoprule_roundtrip.py` does, and reuses the helpers of `tests/skills/test_stoprule_script.py` (`prior_report` at line 97, `finalize` at line 1056, `graded_report` at line 1586, and the tests around lines 306, 327 and 805 that show an exit-4 run and a batch rejected twice) and the fixtures under `tests/skills/fixtures/stoprule/ctl-r1/`. It holds:

- Section pins: the command's `## Unattended mode` section contains `WORKER-CONTRACT.md`, `--report-dir`, `return-contract.yaml`, `--mode critique` and `paths git ignores are left out (WC-4)`, and none of `src/superclaude/`, an Orca command name, `AskUserQuestion` or `nested/`; each refused flag (`--mode socratic`, `--mode discussion`, a missing `--mode`, `--improve`, `--output`, a lone `--re-review` or `--baseline` (G4)) is named as refused; the independence sentence and the sentence that the input plan bytes are never changed are present; the command file has at most 500 lines.
- Skill pins: the skill's `## Unattended mode (worker run)` section contains the paths `<report-dir>/spec/`, `<report-dir>/replies/` and `<report-dir>/revised/`, the sentence that one session runs S0 to S10, that the session dispatches the S4 grader batches and the S6 audit itself, that reviewers cite the specification by the snapshot path, that the Reviser step is a separate step after S10 outside Review Loop rule 4, that its dispatch carries the report path and the instruction to read the `## Reviser brief`, one phrase check for each of five clauses (the specification copied byte for byte to `<report-dir>/spec/<file name>`, every script call run on that snapshot, the replies saved under `<report-dir>/replies/`, the Reviser editing only `<report-dir>/revised/<file name>`, the input plan never written) (G2), and the one-line `blocked_question:` template without the words `quote` and `outcome`; the file `src/superclaude/agents/finding-grader.md` and the skill's `scripts/` and `refs/` are unchanged (checked in the acceptance below).
- Status fixtures: build real finalized reports with `stoprule.py` for each outcome in a temporary directory: PASS with `check` exit 0; FAIL at review 1; FAIL at review 2 with an open prior finding; FAIL at review 3 carrying `## Escalation to the user`; `begin --re-review` on that review-3 FAIL report exiting 4; FAIL with reason `incomplete`; and the mixed case (one grader batch confirmed, another rejected twice, so the sentinel shows reason `confirmed` and `unconfirmed=` above 0). A small function in the test file reads the sentinel line and the last line of a report, takes the `begin` and `check` exit codes (G10), and returns the worker status the skill's table assigns; the test asserts that status for every fixture, and phrase checks pin that the skill's table names the same codes and reasons (parsed from `stoprule.py`: `EXIT_HALT`, `EXIT_STOP`, `EXIT_TAMPER` and the reasons `confirmed`, `unresolved-prior`, `incomplete`, `none`), so a later change to the script's codes or reasons fails the test until the table is updated.
- Independence fixture: read the paths the skill states (`<report-dir>/spec/`, `<report-dir>/revised/`) from the skill text, build that layout with real `stoprule.py` calls in a temporary directory (snapshot copy, the `full_review` helper of `tests/skills/test_stoprule_script.py` for `begin`, `seal`, grading, audit and `finalize` as real script calls, so the report reaches a sentinel and a `verdict:` line (G5), a revised copy, then `begin --re-review <report> --baseline <snapshot> --spec <revised copy>` exiting 0 at review 2), and assert that the original file's sha256 is unchanged and that every file written lies under the temporary report directory.
- Mirror parity: `plugins/superclaude/commands/spec-panel-stoprule.md` equals the source command byte for byte, and `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` equals the source skill.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_stoprule_unattended.py -q` passes, and the status test fails when one row of a copy of the skill's table is changed (for example `incomplete` mapped to `blocked`, or the `begin` exit 4 row mapped to `failed`) (G10), shown by a case inside the file, and `check` exits 0 on every finalized fixture report (G11).
- `uv run pytest tests/skills tests/commands tests/core tests/review tests/recommend -q` and `make lint` pass, with `tests/skills/test_stoprule_script.py` unchanged and green.
- `git diff --quiet HEAD --` exits 0 for `scripts/stoprule.py`, `refs/rubric.md` and `refs/canaries.json` of the skill and for `src/superclaude/agents/finding-grader.md`, and `git status --short` lists no path under the `.claude/` folder as a staged change.
