---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-081000
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue 772: stage flow through the watcher (relaunch line, Full meaning, launch prompt, stage-claim check)

Source: ./source.md
Goal: Deliver the text fixes and the new stage-claim check that issue 772 asks for, following the merged design spec `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` (decisions D1 to D11, owner answers a to d in its section 10), so that all listed texts agree, the new `steps-check` verb exists, and `uv run pytest`, `make lint`, `make sync-dev` and `make verify-sync` pass.

## Constraints

- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.

## Phase 1: Stage-claim check module and verb

## Task 1: Add the stage chain table and check function

Create `src/superclaude/cli/issue_pipeline/stage_steps.py` per design spec sections 3.1 and 3.2: `STAGE_CHAINS` mapping `(stage, level group)` to allowed command sequences (groups `single` for levels `none` and `worktree`, `chain` for `full` and `full-submit`; rows exactly as the table in section 3.1), `check_next_steps(text: str, stage: str, level: str) -> str | None` returning `None` or one closed reason, and the reason constants (`next-steps-stage-mismatch`, `next-steps-level-mismatch`, `next-steps-chain-mismatch`, `next-steps-fix-mismatch`, `next-steps-boundary-mismatch`, `next-steps-unreadable`, `next-steps-missing`). Check order is fixed by section 3.2: decode and size, headers, steps, fix flag, boundary. The `Level:` value `full --submit` maps to `full-submit`. Add the code comment `shortcut: flags other than --fix are not checked, upgrade if a wrong flag ever reaches an agent` and state the chosen size limit (design suggests 64 KiB) in the module. Reasons must match `_CODE = [a-z][a-z0-9-]{0,63}` in `src/superclaude/cli/issue_pipeline/handoff.py`.

Acceptance criteria:
- `stage_steps.py` exists in `src/superclaude/cli/issue_pipeline/` and exports `STAGE_CHAINS`, `check_next_steps` and the reason names.
- The function never raises on bad content and never returns text taken from the file.
- Each reason string passes the `_CODE` pattern of `handoff.py`.

## Task 2: Add the steps-check verb

Depends on: Task 1

In `src/superclaude/cli/issue_pipeline/cli.py` add a `steps-check` click command beside `handoff_create_command`, with options `--next-steps <path>`, `--stage`, `--level`, per design spec section 3.3. It reads the file once into memory, runs `check_next_steps` on that snapshot, hashes the same snapshot, prints `ok sha256=<64 hex>` and exits 0, or prints `refused:<reason>` and exits 1 through `_run_record`. A missing file gives `next-steps-missing`. `_run_record` catches only `ApprovalError`, so raise a subclass or map the reasons to `ApprovalError`, keeping the printed form. The verb writes no file and takes no lock.

Acceptance criteria:
- `uv run superclaude issue-pipeline steps-check --next-steps <path> --stage plan --level worktree` prints `ok sha256=<hex>` for a valid file, where `<hex>` equals the sha256 of the file bytes.
- A bad file prints `refused:<reason>` with exit code 1; a missing path prints `refused:next-steps-missing`.
- Existing verbs of `cli.py`, including `handoff-create`, behave as before.

## Task 3: Test the module and the verb

Depends on: Task 2

Create `tests/issue_pipeline/test_stage_steps.py` (one accepted fixture per stage and level, 5 by 4; both spec routes; the closed criteria-append form of `launch-prompt.md`; one rejected fixture per reason; headers checked first; terminal-chain boundary; level mapping `full --submit` to `full-submit`; no reason echoes file text) and `tests/issue_pipeline/test_steps_check_cli.py` (ok line equals the hash of the bytes, refusal text and exit 1, no file written). Fixtures are built from `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` and the chain table, not from the code under test. Add to `tests/skills/test_issue_protocol.py` a coupling test that `STAGE_CHAINS` equals the table of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` (reuse the row parse near `test_issue_protocol.py:1365-1386`) and tests that read the `--fix` rule, the two spec routes, the append form and the boundary rule from the text of `refs/claim.md` (lines 103 to 105) and `templates/launch-prompt.md` (line 16).

Acceptance criteria:
- `uv run pytest tests/issue_pipeline/test_stage_steps.py tests/issue_pipeline/test_steps_check_cli.py` passes.
- Rewording the `--fix` rule or the boundary rule in `claim.md` makes the new coupling tests in `tests/skills/test_issue_protocol.py` fail.
- Each of the seven reasons is produced by at least one test.

## Phase 2: Callers of the check in the primitives

## Task 4: Add the steps-check call to the claim reference

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md` add Wave 5 step 4b after the `Plan boundary` step (design spec section 4.1): run `steps-check` for every `--stage` claim; on refusal rewrite `next-steps.md` once from the template and check again (never rewrite a file already bound to an open handoff); a second refusal prints `W-NEXT-STEPS-INVALID <reason>`, ends the claim without Wave 8 at `--pipeline none` (a bad list is reported and does not block the start, owner answer S10), and otherwise skips Wave 7 and writes the Wave 8 handoff with `--outcome blocked --reason <reason>`, `--worktree-status none` and none of `--path`, `--branch`, `--match-key`, `--launch-prompt`, `--next-steps`, `--issue-summary`. Add the `W-NEXT-STEPS-INVALID` remedy row (design section 4.1), the blocked-claim Final output bullet (section 4.2: no `Level:` line and no "the coordinator starts the agent" sentence; print the reason and the settle command), and the `continue.md` guard in Wave 8 (section 5, O-2: only when the open handoff's outcome is `ready`, read with `handoff-show`; otherwise write nothing and print the stored reason).

Acceptance criteria:
- `claim.md` names `steps-check`, `W-NEXT-STEPS-INVALID`, `--outcome blocked` and the `ready`-only `continue.md` rule.
- The pinned `written` bullet test at `tests/skills/test_issue_protocol.py:1034-1039` still passes unchanged.
- New tests in `tests/skills/test_issue_protocol.py` assert that Wave 5 names `steps-check`, the blocked Final-output bullet, and the `continue.md` guard text.

## Task 5: Add the H2 and level-none sentences to the worker contract

Depends on: Task 2

In `src/superclaude/core/WORKER-CONTRACT.md` add the H2 sentence of design spec section 4.3 (run `steps-check` on the claim's copy of `next-steps.md` with the record's stage and level for every record; the printed `sha256` must equal the stored hash; a refusal or different hash is reported and nothing starts) beside the existing H2 hash comparison, and the level-none adoption sentence (before `adopt-create`, run `steps-check` with the stage from the fresh `claim-status` live Status and level `none`; a refusal is reported and does not stop the start). Extend `tests/skills/test_worker_contract.py` to assert H2 names `steps-check` and the sha256 comparison and that the level-none sentence is present.

Acceptance criteria:
- `WORKER-CONTRACT.md` contains both sentences, edited at `src/superclaude/core/`.
- `uv run pytest tests/skills/test_worker_contract.py` passes with the new assertions.

## Phase 3: Relaunch line

## Task 6: Replace the relaunch sentence in four places

Replace the sentence that says moving the Status back relaunches a claimed issue with the one-line text of design spec section 6.3 (R-T1 of `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md`) in `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (line 27), `src/superclaude/core/WORKER-CONTRACT.md` (line 395, the last sentence of the Continuation text; the first check wrongly said it was clean), and `docs/designs/issue-watcher-status-pipelines.md` (lines 81 and 95). Update the pinned tests, found by the text they assert (line numbers drift): in `tests/issue_pipeline/test_brief.py` the `Relaunch:` fixture line and the assertion `"move the Status back" in relaunch[0]` (about lines 30 and 317), and in `tests/skills/test_worker_contract.py` the assertion `"needs the owner to move the Status back to an allowed value" in duties` (about line 4438) plus any other test that reads the old sentence (grep the tests folder for `move the Status back`). Add a test that the phrase "move the Status back to an allowed value" appears in none of the four files.

Acceptance criteria:
- `grep -rn "move the Status back to an allowed value" src docs` finds nothing in the four files.
- The new absence test fails if the phrase is put back in any one of the four files.
- `uv run pytest tests/issue_pipeline/test_brief.py tests/skills/test_worker_contract.py` passes.

## Phase 4: One description of Full

## Task 7: Put the Full sentence in the five files

Write the single Full sentence of design spec section 6.1 (R-D1) and the one-time manual-versus-watcher difference sentence into: `src/superclaude/skills/sc-issue-protocol/SKILL.md` (line 17), the `--pipeline` row of `src/superclaude/commands/issue.md` (line 16), the "Stage chains by level" part of `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `refs/claim.md` Wave 5 step 3, and `docs/designs/issue-watcher-status-pipelines.md` (table row at line 19, Ready row at line 24, and section 14.4 beginning). Remove "one local commit" and "also implements, no commit or push" everywhere (grep `src docs`, which finds `commands/issue.md`, `SKILL.md`, `docs/designs/issue-watcher-status-pipelines.md`, `docs/designs/sc-issue-command.md`). Also fix `docs/designs/sc-issue-command.md` line 44 (owner answer S18) and the stale `commands/issue.md` line 49 text about always passing `--pipeline none`. Keep the literal pinned at `tests/skills/test_issue_protocol.py:1026` inside the sentence and do not add the sentence to `templates/launch-prompt.md`. Update `tests/commands/test_issue_command.py` (line 251 pins "always passes `--pipeline none`") and add to `tests/skills/test_issue_protocol.py` a test that the Full sentence is identical in the five files and that "one local commit" appears in none.

Acceptance criteria:
- The Full sentence is byte-identical in the five named files and the `--pipeline` row still passes the existing tests that pin it.
- `grep -rn "one local commit" src docs` and `grep -rn "also implements, no commit or push" src docs` find nothing.
- UNVERIFIED markers for the two open items stay in place and no text calls Full verified end to end.
- `uv run pytest tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py` passes.

## Phase 5: Launch prompt and plan stage wording

## Task 8: Rewrite the Worktree wait paragraph and the stage-nothing line

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` per design spec sections 6.2 and 6.5: the Worktree block (the `<!-- block:worktree -->` part, lines 33 to 37) today says "When the plan exists, print its path, then end the message with the marker line `DECISION NEEDED: approve the plan at <path>?` and wait." followed by "Two exceptions. For the stage `plan`, write `.dev/issues/<N>/result.md` before you print any wait line; the stage has no wait for implementation approval beyond that written result." The design spec quotes the wait as `Waiting for approval`, but that phrase is not in this file: keep the real marker `DECISION NEEDED: approve the plan at <path>?` that `tests/skills/test_launch_prompt_handoff.py` (about line 337) and `tests/skills/test_issue_orca_worktree.py` (about line 1179) pin. Apply the intent of design section 6.5 to the real text: the first sentence opens "For stages other than `plan` and `implement`, and for a claim with no stage block below, when the plan exists, ..." and keeps the marker line; the plan exception becomes "For the stage `plan`, the tasklist package is the last step: write `.dev/issues/<N>/result.md`, print no wait line and end your turn. Any later Implement instruction is handled only under the coordinator's Continuation of Implement rule."; the Implement exception stays. Keep the pinned phrase `write `.dev/issues/302/result.md` before you print any wait line` true in the worktree plan stage text (`tests/skills/test_issue_orca_worktree.py`, the plan-stage test near line 1303), or change that test together with the text. The line that says "stage nothing" (around line 40) becomes "Leave all changes in the working tree and stage nothing yourself; the commands you run may stage `.dev/tasks/`." The first words stay `Level: full.` and no publication token is added outside the submit block. Add a render test for a Worktree level with the Plan stage (the rendered prompt has no wait line) next to the tests in `tests/skills/test_issue_protocol.py` or the launch-prompt handoff tests (`tests/skills/test_launch_prompt_handoff.py`, which pins the `Level: full.` opening).

Acceptance criteria:
- A rendered Worktree prompt for stage `plan` tells the agent to print no wait line (no `DECISION NEEDED: approve the plan at <path>?` instruction applies to it); one for another stage still carries that marker instruction.
- The existing tests at `tests/skills/test_issue_protocol.py:405-422` and `tests/skills/test_launch_prompt_handoff.py` still pass.

## Task 9: Fix the plan-stage Final-output text and section 14.4

Depends on: Task 7, Task 8

Replace the worktree Final-output text ("waits for a person to approve the plan") for the plan stage with "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." in `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (line 183), `docs/user-guide/commands.md` (line 338) and `docs/designs/sc-issue-claim-pipeline-flag.md` (line 232). In `docs/designs/issue-watcher-status-pipelines.md` section 14.4 replace the sentence "only the agent's chain starts the next stage" with the text of design spec section 6.4 (D11). Keep the phrase "waits for a person" in the `For `worktree`:` part of the `written` bullet of `claim.md` and out of the rest of that bullet (`tests/skills/test_issue_protocol.py` asserts both, about lines 1037 and 1038): add the plan-stage sentence as a separate clause that does not add the phrase to the `full` part. Update any pinned test in `tests/skills/test_issue_orca_worktree.py` that reads the changed text.

Acceptance criteria:
- The three Final-output texts agree word for word for the plan stage.
- Section 14.4 contains no sentence that contradicts the coordinator's continuation of a person's move in `WORKER-CONTRACT.md`.
- `uv run pytest tests/skills/test_issue_orca_worktree.py` passes.

## Phase 6: Sync and gate

## Task 10: Sync the installed copies and run the full gate

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 9

Run `make sync-dev` to copy the `src/superclaude/` edits into `.claude/`, then `make verify-sync`, `make lint` and `uv run pytest`. Fix any failure at its source under `src/` or `tests/`. Copy no file to `.claude/` by hand and stage nothing under `.claude/`. Run `git add .dev/tasks` for this package. Run one real watcher claim per stage if the owner makes one available; otherwise record in the final report that the real-claim check of design spec section 7 was not run.

Acceptance criteria:
- `make verify-sync`, `make lint` and `uv run pytest` all exit 0.
- `git status --short` shows no path under `.claude/` staged and no change to `cycle.py`, `record.py`, `launch.py` or `orca_worktree.py`.
- The final report states whether the real-claim check was run.
