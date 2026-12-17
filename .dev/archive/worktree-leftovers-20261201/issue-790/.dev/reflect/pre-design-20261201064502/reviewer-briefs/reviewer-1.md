# Reviewer 1 brief (persona: analyzer; model class: haiku)

## T1 card excerpt


Method: I read the tasklist against the spec and opened every file:line the tasks cite. Items a text grep or a file read confirmed are marked Grounded; anything else is `[INFERRED]`.

Confirmed correct (Grounded):
- Task 2 insertion point: the template's `common` block has the "Only the coordinator writes to an issue" paragraph at `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:22` and "At the start of every stage" at line 24.
- Task 3 range: the `submit` block opening paragraph is line 37 and its four steps are lines 39-42; step 1 is line 39.
- Task 4 keys: `tests/skills/test_worker_contract.py:3473-3480` (commit key), `:3489-3496` (push key), `WRITE_VERB_RE` at `:2211`, the two tests at `:3639` and `:3643`.
- Task 5: `src/superclaude/skills/sc-issue-protocol/SKILL.md:92` is the Wave 8 line and holds the sentence "The agent, not this skill, runs the steps."
- Task 6: `launch_scene` (`tests/skills/test_issue_orca_worktree.py:1345`), `run_launch` (`:1383`), `run_prompt` (`:2487`) and the kept-prompt test (`:2494`) exist.
- Task 8 and 9: `render_prompt` (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:853`), `cmd_prompt` (`:892`), `issue_number` (`:1973`), prompt subparser (`:2007-2016`).

Defects found (each is a plan text that an executor's per-task check would read literally):

- F1, Task 1 acceptance. It says tests T2, T3, T4, T5, T6, T7 and T17 "fail because the sentence or line is absent". Two of them cannot fail before the change. T3 (`no_issue_line_without_submit`) asserts a sentence is absent without `--submit`, which is already true (`source.md:178`). T7 (`result_block_still_three_lines`) asserts the result block holds `outcome`, `artifacts`, `pull_request` only, which is already true (`launch-prompt.md:69-77`, `source.md:182`). Consequence: a literal check of Task 1 fails, or the executor bends T3 or T7 to fail on purpose.
- F2, Task 3 acceptance. It says "The only failures left in `tests/skills/` are the two write-verb classification tests". After Task 3 the skill sentence of Task 5 is still missing, so T17 in `tests/skills/test_launch_prompt_handoff.py` still fails (Task 5 comes after Task 4). Consequence: the same literal-check failure.
- F3, Task 1 against Task 10. Task 1 requires "zero failures" in the five baseline files; Task 10 requires "no test that passed in `./artifacts/t1-baseline.log` fails", which allows a baseline with failures. If any baseline test already fails for an unrelated reason, Task 1 can never pass.

Risks (not defects):
- R1, Task 10 runs `make sync-dev`, whose recipe writes into the `.claude/` mirror folders including `.claude/hooks` (`Makefile:109-115`). This session runs under a launch-level guard that blocks commands touching Claude Code settings or hooks; whether the guard sees the recipe's own writes is UNVERIFIED. The plan has no fallback if the step is blocked.
- R2, Tasks 6 to 8 leave deliberately failing tests until Task 9 lands; the acceptance criteria say so, but an executor that runs the whole suite per task will see red.
- R3, the `[INFERRED]` dependence of Task 10's grep on `src/superclaude` hits: the plan says "none is expected" without a count.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T06:40:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-790 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-790

### .dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md:1-156

`````text
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-design-20261201-063935
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Build the C9 handoff prompt rules (issue 790): Secrets line, six-step submit block, round block

Source: ./source.md
Goal: A launched agent's prompt carries a no-secrets line in every run, a six-step `submit` block (regression gate, Fixes or Refs sentence, commit, push without force, pr-submit), and, for hand-back rounds, a validated `round` block rendered by `prompt --round N --prior-pr P`. Golden tests pin each sentence and the block order, the contract template carries the same `Secrets:` line, and every existing pinned test still passes.

## Constraints

- Plan A of the source is the design to build: the owner answered R7 (accept the scope cut) yes and R2 (ship the round renderer) yes in chat on 2026-12-01 (source section 8). The other rulings keep the spec's defaults.
- Every sentence of prompt text is normative in `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec"): section 5.1 (Secrets), 5.2 (the six `submit` steps), 5.2a (the Fixes or Refs sentence), 5.3 (the skill sentence) and section 6 (the `round` block). Copy the fenced text byte for byte. Add no wording of your own. Use plain punctuation: no em dashes and no en-dash ranges.
- Edit only files under `src/superclaude/` and `tests/`. The `.claude/` copies are produced by `make sync-dev` and are never edited by hand.
- Do not change `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py` or `tests/issue_pipeline/test_brief.py` (source section 4.4 and test T18).
- No issue text may reach a prompt. The only slots are `<N>` and `<R>` everywhere, plus `<ROUND>` and `<PRS>` inside the `round` block only. The literal `<K>` in the `worktree` block of `launch-prompt.md` (line 27) is left untouched.
- Step 1 of the `submit` block (the `gh pr list --repo <R> --head <branch> --state all` step, line 39 today) stays byte-identical, so `test_pr425`, `test_st12` and its classification key keep their text.
- The `launch` subcommand of `orca_worktree.py` and the keep logic of `cmd_prompt` (lines 893-905) are not changed.
- Run Python and tests with `uv run`. This run makes no commit, no push and no pull request; the owner opens the pull request.

## Phase 1: Tests first

## Task 1: Create the C9 prompt test file with the sentence tests and record the baseline

Create `tests/skills/test_launch_prompt_handoff.py`. Load `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` with a copy of the loader pattern `_orca_module` in `tests/skills/test_issue_protocol.py` (lines 317-328); import nothing from other test files. Render with `module.render_prompt(template_text, level, submit, 302, "Acme/Widgets", stage)` where the template is `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`.

Add these tests (source section 6, names prefixed `test_c9_`): `fixes_refs_sentence_exact_and_before_the_commit` (T2), `no_issue_line_without_submit` (T3), `gate_step_fails_closed` (T4), `push_step_forbids_force` (T5), `secrets_line_in_every_prompt_equals_the_contract` (T6; the contract line is read from the section 5 template block of `src/superclaude/core/WORKER-CONTRACT.md`), `result_block_still_three_lines` (T7), `skill_states_no_script_checks_the_choice` (T17; reads `src/superclaude/skills/sc-issue-protocol/SKILL.md`) and `brief_is_unchanged` (T18; `brief.build(452, "plan")` from `superclaude.cli.issue_pipeline.brief` holds no `Secrets:`). Write each expected string in the test itself from spec sections 5.1, 5.2, 5.2a and 5.3, after substituting `<N>` with 302 and `<R>` with `Acme/Widgets`; never read the expected text back from the template.

Before any source edit, run `uv run pytest -q` on `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py` and `tests/skills/test_closeout_protocol.py`, and save the summary lines to `./artifacts/t1-baseline.log`.

Acceptance criteria:
- `tests/skills/test_launch_prompt_handoff.py` exists; T2, T3, T4, T5, T6, T7 and T17 fail because the sentence or line is absent (not on an import or loader error); T18 passes.
- `./artifacts/t1-baseline.log` lists the result of each of the five files with zero failures.
- No test name in the new file uses "round2" or "round3" without the word "handback".

## Phase 2: Prompt text, contract line, classification keys, skill sentence

## Task 2: Add the Secrets line to the common block and the contract template

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, add one line to the `common` block after the paragraph that begins "Only the coordinator writes to an issue" (line 22) and before the paragraph that begins "At the start of every stage" (line 24): the `Secrets:` text of spec section 5.1 (the fenced block under "Final text"). In `src/superclaude/core/WORKER-CONTRACT.md`, add the identical line to the section 5 template block (lines 341-350), directly after the `Outward actions:` line (line 348) and before the `Command:` line. The line must hold none of `git commit`, `git push`, `/sc:pr-submit`, `--monitor`, no code span and no angle bracket.

Acceptance criteria:
- T6 passes: for levels `worktree` and `full`, with and without `--submit`, and for no stage and each stage in `STAGES`, the rendered prompt has exactly one line starting `Secrets:` and it equals the contract's line.
- `tests/issue_pipeline/test_brief.py` passes unedited (its five-prefix comparison at lines 252-276 is not affected by a sixth line).
- `test_st8_common_block_carries_the_required_statements` and `test_st8_pr_tokens_live_only_in_the_submit_block_and_the_worktree_prohibition` in `tests/skills/test_issue_protocol.py` pass unedited.
- The tests in `tests/skills/test_worker_contract.py` that read the section 5 template (the phrase check near line 484 and the template-lines checks at lines 870-914) pass unedited.

## Task 3: Rewrite the submit block as six steps

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, replace the four numbered steps of the `submit` block (lines 39-42; the opening paragraph at line 37 stays) with the six steps of the fenced block in spec section 5.2. Today's step 1 (line 39) stays byte-identical. Today's step 2 (commit, line 40) becomes step 4 with the same text. Today's step 3 (push, line 41) becomes step 5 with the added force clause of spec 5.2. Today's step 4 (the `/sc:pr-submit --monitor 3` line, line 42) becomes step 6 with the same text. New step 2 is the gate step and new step 3 is the Fixes or Refs sentence of spec section 5.2a. The new text uses only the slots `<N>`, `<R>` and the existing `<branch>`, and holds none of `--fix`, `gh api`, `gh issue`, `gh label`, `gh project`, `issue-pipeline`.

Acceptance criteria:
- T2, T3, T4, T5 and T7 pass.
- Step 1 of the rendered `submit` block equals the line at `launch-prompt.md` line 39 as committed before this task (compare with `git show HEAD:src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`).
- `test_pr1` to `test_pr4` and the `test_pr425_*` tests that render prompts in `tests/skills/test_issue_orca_worktree.py`, and `test_st12` and every `test_r23_*` test in `tests/skills/test_issue_protocol.py`, pass unedited.
- The only failures left in `tests/skills/` are the two write-verb classification tests of `tests/skills/test_worker_contract.py`, fixed by Task 4.

## Task 4: Update the write-verb classification keys for the renumbered steps

Depends on: Task 3

In `tests/skills/test_worker_contract.py`, in the table `WRITE_VERB_CLASSIFICATION`: replace the key at lines 3473-3480 (verb `git commit`, line text starting "2. Commit with") by the same key with the line text of the new step 4 exactly as it is now in `launch-prompt.md`; replace the key at lines 3489-3496 (verb `git push`, line text starting "3. Push the current feature branch") by the key with the exact text of the new step 5, which ends with the force-push clause. Keep the category (`never-worker`) and the reason string of both. Keep the step 1 key (lines 3465-3472) and the `Level: worktree.` line key (lines 3481-3488) unchanged. If any other new line of `launch-prompt.md` matches the table's write-verb pattern (defined near lines 2211-2214), add a key for it with a category that fits the existing ones.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes in full, including the test that every write-verb hit is classified and the test that the table has no stale entry.
- No key for `launch-prompt.md` is left that no longer matches a line of the template, and no write-verb line of the template is left without a key.

## Task 5: Add the skill sentence to the Wave 8 paragraph

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/SKILL.md`, in the Wave 8 paragraph (line 92, beginning "9. **Wave 8, launch.**"), insert the sentence of spec section 5.3 (the fenced text) directly after the sentence "The agent, not this skill, runs the steps." Change nothing else on that line.

Acceptance criteria:
- T17 passes.
- `uv run pytest tests/skills/test_issue_protocol.py -q` passes, including every test that reads `SKILL.md`.

## Phase 3: Hand-back round block (owner ruling R2: yes)

## Task 6: Add the round-block tests

Depends on: Task 3

In `tests/skills/test_launch_prompt_handoff.py` add `test_c9_block_order_is_pinned` (T1; anchors from spec section 8 table row T1, in the order "Level: full.", "Round 2 for issue 302", "owner asked for the commit", "Run the regression gate", "Name issue 302", "Commit with", "Push the current", "Run `/sc:pr-submit`", "Stage: plan.", "Last step, after every other step"), then T8 `handback_round_one_has_no_round_block`, T9 `handback_round_two_carries_round_prs_path_and_override`, T10 `handback_bad_round_inputs_are_refused` (round 0, negative, bool, the text `2; rm`, float text, round 2 without a prior, round 1 with a prior, a repeated prior, prior 0; direct calls raise `ValueError`, flag values go through `module.main([...])` and exit 2), T11 `handback_prior_prs_keep_the_given_order`, T12 `handback_prompt_has_only_template_characters`, T13 `handback_prompt_has_no_pr_tokens_outside_submit`, T15 `step_one_is_unchanged_and_the_override_is_round_only` and T16 `round_slots_occur_only_in_the_round_block`, all named with the prefix `test_c9_` and the expected strings written from spec sections 4, 6 and 8. In `tests/skills/test_issue_orca_worktree.py`, directly after `test_pr425_round2_prompt_of_a_live_launch_is_kept` (lines 2494-2503), add `test_c9_handback_round_two_renders_past_a_kept_prompt` (T14), reusing `launch_scene`, `run_launch` and the pattern of `run_prompt` (lines 2487-2491) with `--round 2 --prior-pr 15` and a different `--out` file; the same `--out` called again must return `kept`.

Acceptance criteria:
- All tests added here fail because the `round` block, the `render_prompt` arguments or the flags do not exist yet, not because of a loader or fixture error.
- `test_pr425_round2_prompt_of_a_live_launch_is_kept` and every test of Task 1 that passed still pass.

## Task 7: Add the round block to the template and to the block list test

Depends on: Task 6

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, add a block opened by the marker `<!-- block:round -->` between the `full` block and the `submit` block, with the text of the fenced block under "Template block" in spec section 6. It holds `<N>`, `<ROUND>` and `<PRS>` and none of `/sc:pr-submit`, `git push`, `git commit`, `--monitor`, `conventional-commit`, `--fix`, `gh api`, `gh issue`. Update the header comment (lines 1-11) so it names the `round` block among the blocks `prompt` keeps. In `tests/skills/test_issue_protocol.py`, add `"round"` to `LAUNCH_BLOCKS` (lines 295-309) between `"full"` and `"submit"`. Before renaming `test_st8_launch_prompt_has_exactly_the_ten_blocks`, search the repository for its name; rename it to `test_st8_launch_prompt_has_exactly_the_listed_blocks` only if nothing else cites it.

Acceptance criteria:
- `LAUNCH_BLOCKS` has 14 names equal to the blocks of the template in file order, and the block-list test passes.
- `test_st8_pr_tokens_live_only_in_the_submit_block_and_the_worktree_prohibition` passes unedited, and the `worktree` block still holds the literal `Plan boundary: after step <K>`.
- A prompt rendered without round arguments is byte-identical to its render before this task (the `round` block is present in the file but not selected).

## Task 8: Add the round arguments and validation to render_prompt

Depends on: Task 7

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, function `render_prompt` (lines 853-889), add keyword arguments `round_no: int = 1` and `prior_prs: tuple[int, ...] = ()`. Validate as in source section 4.2: `round_no` an `int` and not a `bool`, at least 1, no upper bound and no cap constant; round 1 takes no prior pull requests and round 2 or more takes at least one; each prior an `int` and not a `bool`, at least 1, no repeats. Raise `ValueError` with the fixed details `bad round` or `bad prior pull requests` and never the input. Select the block list as in source section 4.2 (`round` after the level block and before `submit`, only when `round_no >= 2`). Replace `<ROUND>` and `<PRS>` only inside the `round` block body, before the blocks are joined, writing the priors in the given order as `#21, #15`. Keep the final replacement of `<N>` and `<R>`. Update the docstring. Its only caller is `cmd_prompt` (line 908); the two direct callers in `tests/skills/test_issue_protocol.py` (`_render` at line 331 and the stage-refusal test at lines 391-396) pass six positional arguments and must keep working.

Acceptance criteria:
- T1, T8, T9, T11, T12, T13, T15 and T16 pass, and the direct-call part of T10 passes.
- A call with the six existing positional arguments returns exactly the text it returned before this task (`_render` based tests in `tests/skills/test_issue_protocol.py` pass unedited).
- Validation details contain no input text.

## Task 9: Add the --round and --prior-pr flags to the prompt subcommand

Depends on: Task 8

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, in `build_parser` add to the `prompt` subparser (lines 2007-2016) `--round` (type `issue_number`, default 1) and a repeatable `--prior-pr` (type `issue_number`, action `append`, no value meaning an empty tuple). In `cmd_prompt` (lines 892-914) pass `round_no` and `prior_prs` from the arguments to `render_prompt`; its keep logic (lines 893-905) and its `ValueError` handling (lines 912-913) stay as they are. The `launch` subparser and `main` are not changed.

Acceptance criteria:
- The flag part of T10 passes: a bad flag value exits 2, a validation refusal prints `{"status": "failed", ...}` and writes no file.
- T14 passes: a new `--out` is written, the same `--out` called again returns `kept`.
- `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_protocol.py -q` passes in full.

## Phase 4: Sync and pull request text

## Task 10: Sync the dev copies and run the repository checks

Depends on: Task 9

Run `make sync-dev`, then `make verify-sync`, `make lint`, and `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks`; every new hit of the grep must be justified under the project rule on installed paths (none is expected). Run `uv run ruff format --check` on each Python file this plan changed. Run `uv run pytest -q` on the five baseline files of Task 1 and on `tests/skills/test_launch_prompt_handoff.py`. Write the commands and their summary lines to `./artifacts/t10-checks.log`. Report any failure that is not caused by this plan; do not fix unrelated files.

Acceptance criteria:
- `make verify-sync` and `make lint` exit 0 and `./artifacts/t10-checks.log` records it.
- `git status --short -- src tests` lists changes only to the files this plan names (the template, `orca_worktree.py`, the contract, the skill file and the four test files, one of them new), and the dev-copy mirrors made by `make sync-dev` do not appear as staged or tracked changes.
- All six test files pass, and no test that passed in `./artifacts/t1-baseline.log` fails.

## Task 11: Draft the pull request body

Depends on: Task 10

Write `./artifacts/pr-body-draft.md`. It holds a suggested title and a body that lists the changed files, the issue line `Refs IronbellyOrg/IronClaude#790` exactly once, the limits of source section 9 (the sentences reach only `--pipeline full --submit` runs; a pull request a person opens by typing `/sc:pr-submit` gets none; no script checks the Fixes or Refs choice; text tests prove the sentence is present, not that an agent obeys it), the release note that already-launched agents keep their old prompt, the evidence that closeout already reports `already_closed` (`tests/skills/test_closeout_protocol.py`, test `test_issue_closed_is_already_final_and_never_closed_twice`), the deferred items with their issues (#792 gate field, #733 level-none gate, #799 round loop and cap, a new issue for the closeout audit pending ruling R4) and the rulings still open with their defaults (source section 8). It names no closing keyword next to issue 790.

Acceptance criteria:
- `./artifacts/pr-body-draft.md` exists and contains the line `Refs IronbellyOrg/IronClaude#790` once and none of close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved next to `#790`.
- It names each deferred item with its issue number and states each of the four limits above.
- No pull request is opened and nothing is pushed by this task.
`````

### src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:13-77

`````text
<!-- block:common -->
You were started by `/sc:issue --claim <N>` in this worktree. Read `.dev/issues/<N>/issue-summary.md` and `.dev/issues/<N>/next-steps.md` first.

Run each step of `next-steps.md`, in order, by invoking its command through the Skill tool in this session. Never read a command file and carry it out by hand, and never run a step inside a subagent.

`next-steps.md` names the model tier it was written for on its first line. If this session runs on a lower tier, say so in your first message and carry on.

Never merge anything, and never push to `master` or `main`.

Only the coordinator writes to an issue, a label or a Project. You never post an issue comment, never change an issue, a label or a Project field, and never run the coordinator's completion step; you report only through your result file (the last step below).

At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/<N>/result.md` if it exists, then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.

<!-- block:worktree -->
Level: worktree. Follow the steps of `next-steps.md` up to the line `Plan boundary: after step <K>` (the number after `after step` is the last step you may run before a human approves). If the line reads `Plan boundary: before step 1`, there is nothing to run yet. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`.

When the plan exists, print its path and the words `Waiting for approval`, then wait. A human approves only by running the printed implement command in this session, a prompt whose first line starts `/sc:implement`, `/sc:task` or `/task`. After that, run the remaining steps, still with no commit, no push and no `/sc:pr-submit`.

Two exceptions. For the stage `plan`, write `.dev/issues/<N>/result.md` before you print any wait line; the stage has no wait for implementation approval beyond that written result. For the stage `implement`, you run no implement step yourself (the launch guard would refuse it); the `implement` block below says what to do instead.

<!-- block:full -->
Level: full. Run every step of `next-steps.md` through the last one; the `Plan boundary` line does not apply. Leave all changes in the working tree and stage nothing. Make no commit, push no branch and open no pull request, by any command or skill; if a step would do any of these, skip that part and say so. Finish by printing `git status --short`.

<!-- block:submit -->
The owner asked for the commit and push by passing `--submit`. This replaces the no-commit, no-push and nothing-staged rule of the level block above, for the following steps only. After the last step:

1. Check that no pull request is already open or merged for this branch: `gh pr list --repo <R> --head <branch> --state all`. If one exists, stop and report it; do not commit or push.
2. Commit with `git commit` and a conventional-commit message. Stage `.dev/tasks` and the files you changed; never anything under `.claude/` and never `.dev/issues/`.
3. Push the current feature branch with `git push origin <branch>`, never `master` or `main`.
4. Run `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` through the Skill tool. Never merge.

<!-- block:research -->
Stage: research. Step 1 of `next-steps.md` is `/sc:research` on `.dev/issues/<N>/issue-summary.md`. Keep its report under `.dev/issues/<N>/`.

<!-- block:spec -->
Stage: spec. Step 1 of `next-steps.md` is `/sc:design` when `issue-summary.md` has the line `spec-route: design`, otherwise `/sc:brainstorm`, followed by `/sc:design` for an issue of high complexity or scope.

<!-- block:plan -->
Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. Stop at the tasklist package it writes; never run `/sc:implement` or `/task` for this stage.

<!-- block:planfull -->
Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. When the tasklist package exists, do not stop: continue with the implement step of the chain in `next-steps.md`, which runs the tasklist locator it describes and then `/sc:implement`. At the start of that step, delete `.dev/issues/<N>/result.md` if it exists and write `.dev/issues/<N>/stage.md` with the one line `stage: implement`.

<!-- block:implementworktree -->
Stage: implement. You run no implement step yourself at this level. Run the tasklist locator of `next-steps.md`. When it finds none or several tasklists, write `.dev/issues/<N>/result.md` with outcome `blocked` and stop. When it finds exactly one, write `.dev/issues/<N>/continue.md` with exactly one line `continue: implement`, print the tasklist path and the words `Waiting for the coordinator`, then wait. The coordinator sends the `/sc:implement` instruction in this session.

<!-- block:implementfull -->
Stage: implement. Run the tasklist locator of `next-steps.md`. When it finds none or several tasklists, write `.dev/issues/<N>/result.md` with outcome `blocked` and stop. When it finds exactly one, run `/sc:implement` on that tasklist through the Skill tool. The issue's Status Implement and its approval are the owner's go for this step.

<!-- block:debugworktree -->
Stage: debug. Step 1 of `next-steps.md` is `/sc:troubleshoot` on `.dev/issues/<N>/issue-summary.md`, run without `--fix`. Report the cause and the next steps it proposes, then stop.

<!-- block:debugfull -->
Stage: debug. Step 1 of `next-steps.md` is `/sc:troubleshoot` on `.dev/issues/<N>/issue-summary.md`, run with `--fix`. It leaves a remediation tasklist package; never apply a code change by hand.

<!-- block:result -->
Last step, after every other step, whatever the outcome: write `.dev/issues/<N>/result.md` with exactly these three lines and nothing else:

```text
outcome: succeeded
artifacts: <repo-relative paths, comma separated, or empty>
pull_request: <the number, or none>
```

Use `failed`, `blocked` or `partial` in place of `succeeded` when that is the truth. The coordinator reads this file and does everything on GitHub itself.
`````

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:836-914

`````text
    return emit(out.as_dict())


# --- prompt ---------------------------------------------------------------

BLOCK_MARKER = re.compile(r"^<!-- block:([a-z]+) -->[ \t]*$", re.M)


STAGES = ("research", "spec", "plan", "implement", "debug")
# Stages whose block depends on the level; every other stage uses the block of its name.
LEVEL_BLOCKS = {
    "plan": {"worktree": "plan", "full": "planfull"},
    "implement": {"worktree": "implementworktree", "full": "implementfull"},
    "debug": {"worktree": "debugworktree", "full": "debugfull"},
}


def render_prompt(
    template: str,
    level: str,
    submit: bool,
    number: int,
    repo: str,
    stage: str | None = None,
) -> str:
    """Keep ``common``, the level block, ``submit``, the stage block and ``result``.

    The stage block is the stage's own (``research`` or ``spec``); ``plan`` is the
    ``plan`` block at level ``worktree`` (stop at the tasklist) and ``planfull`` at
    level ``full`` (continue with the implement step); ``implement`` is
    ``implementworktree`` (write ``continue.md`` and wait for the coordinator) or
    ``implementfull`` (run ``/sc:implement``); ``debug`` is the ``debugworktree``
    block at level ``worktree`` (no ``--fix``) and ``debugfull`` at level ``full``
    (with ``--fix``). Level ``full`` covers a run with or without ``--submit``.
    ``result`` is always last: the launched agent's final step is its result file.
    Markers and every other block are dropped. ``<N>`` becomes the issue number and
    ``<R>`` the origin repository (validated as ``owner/repo`` by the argument
    parser, so it carries no markup).
    """
    if stage is not None and stage not in STAGES:
        raise ValueError(f"unknown stage: {stage}")
    parts = BLOCK_MARKER.split(template)  # [preamble, name, body, name, body, ...]
    blocks = dict(zip(parts[1::2], parts[2::2]))
    stage_block = (
        [] if stage is None else [LEVEL_BLOCKS.get(stage, {}).get(level, stage)]
    )
    wanted = (
        ["common", level] + (["submit"] if submit else []) + stage_block + ["result"]
    )
    missing = [name for name in wanted if name not in blocks]
    if missing:
        raise ValueError(f"template has no block: {', '.join(missing)}")
    text = "\n\n".join(blocks[name].strip() for name in wanted) + "\n"
    return text.replace("<N>", str(number)).replace("<R>", repo)


def cmd_prompt(args: argparse.Namespace) -> int:
    if args.source:
        # A prompt that a running agent has read is kept, but only while that agent's
        # worktree still exists: a replacement worktree gets a freshly rendered prompt.
        source, common = Path(args.source), git_common_dir()
        record = read_record(source)
        if (
            record
            and isinstance(record.get("launch"), dict)
            and common
            and guarded_record_path(source, common)
            and Path(args.out).is_file()
        ):
            return emit({"status": "kept", "path": str(args.out)})
    try:
        template = Path(args.template).read_text(encoding="utf-8")
        text = render_prompt(
            template, args.level, args.submit, args.number, args.repo, args.stage
        )
        atomic_write_text(Path(args.out), text)
    except (OSError, ValueError) as exc:
        return emit({"status": "failed", "detail": str(exc)})
    return emit({"status": "written", "path": str(args.out)})
`````

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1973-2043

`````text
def issue_number(text: str) -> int:
    if not text.isdigit() or int(text) < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return int(text)


def repo_name(text: str) -> str:
    if not re.fullmatch(
        r"[A-Za-z0-9_][A-Za-z0-9._-]*/[A-Za-z0-9_][A-Za-z0-9._-]*", text
    ):
        raise argparse.ArgumentTypeError("must look like owner/repo")
    return text


def origin_ref(text: str) -> str:
    if not re.fullmatch(r"origin/[A-Za-z0-9._/-]+", text):
        raise argparse.ArgumentTypeError("must look like origin/<branch>")
    return text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="orca_worktree.py",
        description="Orca worktree and agent-launch steps of /sc:issue --claim.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    pre = sub.add_parser("preflight", help="check that the Orca runtime is reachable")
    pre.set_defaults(func=cmd_preflight)
    wt = sub.add_parser("worktree", help="create or reuse the worktree issue-<N>")
    wt.add_argument("--repo", required=True, type=repo_name)
    wt.add_argument("--number", required=True, type=issue_number)
    wt.add_argument("--base", required=True, type=origin_ref)
    wt.add_argument("--source", required=True)
    wt.set_defaults(func=cmd_worktree)
    pr = sub.add_parser("prompt", help="render launch-prompt.md from the template")
    pr.add_argument("--template", required=True)
    pr.add_argument("--level", required=True, choices=["worktree", "full"])
    pr.add_argument("--submit", action="store_true")
    pr.add_argument("--stage", choices=list(STAGES))
    pr.add_argument("--number", required=True, type=issue_number)
    pr.add_argument("--repo", required=True, type=repo_name)
    pr.add_argument("--source", help="issue folder; keeps the prompt of a live launch")
    pr.add_argument("--out", required=True)
    pr.set_defaults(func=cmd_prompt)
    la = sub.add_parser("launch", help="launch one agent in the issue worktree")
    la.add_argument("--number", required=True, type=issue_number)
    la.add_argument("--source", required=True)
    la.add_argument("--level", required=True, choices=["worktree", "full"])
    la.add_argument("--submit", action="store_true")
    la.set_defaults(func=cmd_launch)
    pe = sub.add_parser(
        "pending",
        help="write one launch record and print its nonce (coordinator-started worker)",
    )
    pe.add_argument(
        "--level", required=True, choices=["worktree", "full", "full-submit"]
    )
    pe.set_defaults(func=cmd_pending)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command in ("prompt", "launch") and args.submit and args.level != "full":
        parser.error("--submit needs --level full")
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
`````

### tests/skills/test_issue_protocol.py:295-314

`````text
LAUNCH_BLOCKS = [
    "common",
    "worktree",
    "full",
    "submit",
    "research",
    "spec",
    "plan",
    "planfull",
    "implementworktree",
    "implementfull",
    "debugworktree",
    "debugfull",
    "result",
]


def test_st8_launch_prompt_has_exactly_the_ten_blocks():
    assert list(_launch_blocks()) == LAUNCH_BLOCKS
    assert len(_BLOCK_MARKER.findall(_text(LAUNCH_TEMPLATE))) == len(LAUNCH_BLOCKS)
`````

### tests/skills/test_worker_contract.py:3465-3496

`````text
    (
        "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md",
        "gh pr",
        "1. Check that no pull request is already open or merged for this branch: `gh pr list --repo <R> --head <branch> --state all`. If one exists, stop and report it; do not commit or push.",
    ): (
        "read-only",
        "a read: gh pr list on the fork, run by the launched agent before it commits",
    ),
    (
        "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md",
        "git commit",
        "2. Commit with `git commit` and a conventional-commit message. Stage `.dev/tasks` and the files you changed; never anything under `.claude/` and never `.dev/issues/`.",
    ): (
        "never-worker",
        "/sc:issue is on the never-as-worker list; this instruction is rendered into the launched agent's prompt only when the owner passes --submit, and no worker runs it",
    ),
    (
        "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md",
        "git commit+git push",
        "Level: worktree. Follow the steps of `next-steps.md` up to the line `Plan boundary: after step <K>` (the number after `after step` is the last step you may run before a human approves). If the line reads `Plan boundary: before step 1`, there is nothing to run yet. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`.",
    ): (
        "read-only",
        "prose that forbids the verbs: the worktree level never commits or pushes",
    ),
    (
        "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md",
        "git push",
        "3. Push the current feature branch with `git push origin <branch>`, never `master` or `main`.",
    ): (
        "never-worker",
        "/sc:issue is on the never-as-worker list; this instruction is rendered into the launched agent's prompt only when the owner passes --submit, and no worker runs it",
    ),
`````

### tests/skills/test_issue_orca_worktree.py:2487-2503

`````text
def run_prompt(issue_dir: Path, out: Path, git_repo: Path, env: dict[str, str]) -> dict:
    args = ["prompt", "--template", str(TEMPLATE), "--level", "worktree"]
    args += ["--number", "302", "--repo", REPO, "--source", str(issue_dir)]
    args += ["--out", str(out)]
    return run_json(*args, env=env, cwd=git_repo)


def test_pr425_round2_prompt_of_a_live_launch_is_kept(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    launch_scene(fake_orca, git_repo, issue_dir)
    assert run_launch(fake_orca, git_repo, issue_dir)["status"] == "launched"
    out = issue_dir / "launch-prompt.md"
    out.write_text("the prompt the running agent read\n")
    data = run_prompt(issue_dir, out, git_repo, fake_orca.env())
    assert data["status"] == "kept"
    assert out.read_text() == "the prompt the running agent read\n"
`````

### Makefile:109-120

`````text
sync-dev:
	@echo "🔄 Syncing src/superclaude/ → .claude/ for local development..."
	@mkdir -p .claude/skills .claude/agents
	@for skill_dir in src/superclaude/skills/*/; do \
		skill_name=$$(basename "$$skill_dir"); \
		case "$$skill_name" in __*) continue;; esac; \
		if [ -f "$$skill_dir/SKILL.md" ] || [ -f "$$skill_dir/skill.md" ]; then \
			mkdir -p ".claude/skills/$$skill_name"; \
			find "$$skill_dir" -type f ! -name '__init__.py' ! -path '*/__pycache__/*' -exec sh -c ' \
				src="$$1"; skill_dir="$$2"; target_base="$$3"; \
				rel=$${src#$$skill_dir}; \
				target_dir="$$target_base/$$(dirname "$$rel")"; \
`````

## Coverage slice

Rows the deterministic matcher left unmapped (the reviewer checks each against the plan; the T1 card says all are covered):

| Row | Label | Source | Method | Ratio | Tasks | Spec line |
| INF-005 | D5 | inferred | none | 0.556 | - | source.md:19 |
| INF-007 | C-1 | inferred | none | 0.583 | - | source.md:32 |
| INF-008 | C-2 | inferred | none | 0.478 | - | source.md:33 |
| INF-009 | C-3 | inferred | none | 0.5 | - | source.md:34 |
| INF-010 | C-4 | inferred | none | 0.455 | - | source.md:35 |
| INF-024 | T2 | inferred | none | 0.571 | - | source.md:177 |
| INF-029 | T7 | inferred | none | 0.333 | - | source.md:182 |
| INF-031 | T9 | inferred | none | 0.5 | - | source.md:184 |
| INF-034 | T12 | inferred | none | 0.143 | - | source.md:187 |
| INF-043 | B3 | inferred | none | 0.429 | - | source.md:209 |
| INF-044 | B4 | inferred | none | 0.5 | - | source.md:210 |
| INF-045 | B5 | inferred | none | 0.417 | - | source.md:211 |
| Row | Label | Verbatim quote | Citation | Match |
| INF-005 | D5 | Golden tests (new file) and edits to three existing test files | source.md:19 | none |
| INF-007 | C-1 | Plan A makes it 14 entries. The new name goes in the list at the file position of the block, between `full` and `submit`. Renaming the test is optional; grep for the old name first (UNVERIFIED that nothing else cites it). | source.md:32 | none |
