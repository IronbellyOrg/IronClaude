---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261204-064630
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Add `issue-pipeline pending-list` so the coordinator finds unadopted level-none claims and result and stage files at each wake

Source: ./source.md
Goal: A coordinator runs one read-only `superclaude issue-pipeline pending-list` command at each wake and gets, as closed JSON, the watcher claims at level `none` that nobody adopted yet and the new `result.md` and `stage.md` files of its own project, with no person passing them on; the wake instructions name that command and no instruction says the sweep reads those files; and a record exists that is ready to receive the authorized full-chain live evidence.

## Constraints

- Scope is option (c) of the source (section 1). Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty (steps H1 to H10 of `src/superclaude/core/WORKER-CONTRACT.md`) and are only counted by the new command. Out of scope, each its own issue: a scheduler or wake timer (issue 757), any change to `/sc:sweep` or `src/superclaude/cli/sweep/`, any change to watcher launching, to the adoption row schema or to `dispatch.json`, a second claim store, and the proposed verbs of `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`.
- The command is read-only: no write, no lock, no rename, no subprocess, no network, no GitHub or ClickUp call, no migration save. Its output is data and authorizes nothing; claim-status, steps-check, the grant row and `adopt-create` still decide.
- Edit sources only under `src/superclaude/`, `tests/` and `docs/designs/`. The generated project mirrors made by `make sync-dev` are never edited by hand.
- Existing pinned tests must stay green. The wake-order bullet of the contract must stay word for word inside `docs/designs/issue-watcher-status-pipelines.md` (parity test in `tests/skills/test_worker_contract.py`); the step markers `(1) read` of `claim-status`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` keep their order. The write-sign scan of `tests/issue_watch/test_security_invariants.py` (only `complete.py` and `repo_init.py` may contain a write sign), the membership scan of `tests/issue_watch/test_membership_single_path.py`, and the import-boundary scan of `tests/issue_watch/test_module_boundaries.py` all cover the new module and the edited watcher files.
- The closed `report` word set is one module constant with seven words: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief`, `adoption-row-invalid`, `next-steps-unreadable` (source section 4.1) and `worktree-too-large` (source section 5, step 5, which section 4.1 omits). A `worktree-too-large` row carries the `worktree` path in place of an `issue`.
- The live run of source section 10 needs a test issue named by the owner and the outward-action grants of the contract. This plan only prepares its record; no task runs it, and every row stays `Not observed` until a run exists.

## Phase 1: Shared helpers in existing modules

## Task 1: Make the kept-prompt reader public in the watcher

In `src/superclaude/cli/issue_watch/cycle.py` rename `_read_prompts` (the reader of `launch-prompts.json`, constant `PROMPTS_FILE`) to `read_prompts`, keeping its behavior: it returns `{}` for an unreadable or malformed file and only string keys and string values. Update its two callers in the same file: `_remember_prompt` and `status_report`. No other file refers to the old name (source section 3.1). Add tests to `tests/issue_watch/test_cycle.py` for the public name.

Acceptance criteria:
- `read_prompts(state_dir)` exists and `_read_prompts` no longer does; a grep over `src/` and `tests/` finds no remaining reference to `_read_prompts`.
- New tests in `tests/issue_watch/test_cycle.py` show: a missing file gives `{}`; invalid JSON gives `{}`; a non-object JSON gives `{}`; a file with a non-string key or value keeps only the string pairs; a valid file returns its pairs.
- The callers keep working: `_remember_prompt` still writes mode 0600 atomically and `status_report` still prints a retry argv from a kept prompt; `uv run pytest tests/issue_watch -q` passes, including `test_module_boundaries.py`, `test_no_text.py` and `test_security_invariants.py`.

## Task 2: Add `parse_prompt` to the watcher launch module

In `src/superclaude/cli/issue_watch/launch.py` add `parse_prompt(prompt)` next to `prompt_allowed`, `PROMPT_PATTERN` and `NO_STAGE_PROMPT_PATTERN`. It returns `None` unless `prompt_allowed(prompt)` is true; otherwise it returns `(level, stage)` with level one of `none`, `worktree`, `full`, `full-submit` (the words `full --submit` give `full-submit`) and stage one of `research`, `spec`, `plan`, `implement`, `debug`, or `None` for the Ready form that carries no `--stage`. Build it by splitting the already validated string; add no new regular expression and no import from another package module (the boundary test of `tests/issue_watch/test_module_boundaries.py` governs `launch.py`). Add tests to `tests/issue_watch/test_launch.py`.

Acceptance criteria:
- Every closed prompt form parses: each of the four levels with each of the five stages, and the Ready forms of `worktree`, `full` and `full --submit` without a stage, with the expected `(level, stage)`.
- `None`, an integer, an extra flag, trailing text, `--pipeline none` without `--stage`, a Ready form at level `none`, an unknown level and an unknown stage all return `None`, so the parser can never accept what `prompt_allowed` refuses.
- The existing callers of `prompt_allowed` are unchanged and their tests pass: `launch_argv` in `launch.py`, `status_report` and `_replay` in `src/superclaude/cli/issue_watch/cycle.py`, and the `test_1057_*` tests in `tests/issue_watch/test_launch.py`; `uv run pytest tests/issue_watch -q` passes.

## Task 3: Add `declared` to the next-steps checker

In `src/superclaude/cli/issue_pipeline/stage_steps.py` add `declared(text)` returning `(stage, level)` read from the `Stage:` and `Level:` lines of a `next-steps.md` text, using the existing `_STAGE_LINE` and `_LEVEL_LINE` patterns, with the level passed through `normalize_level`, and `None` for a line that is absent. Choose a line the same way `check_next_steps` does. Add tests to `tests/issue_pipeline/test_stage_steps.py`.

Acceptance criteria:
- A text with both lines returns both values; `Level: full --submit` returns `full-submit`; surrounding blanks are trimmed; a text with only one line returns `None` for the other; a text with neither returns `(None, None)`.
- `check_next_steps` and `check_bytes` behave exactly as before: the existing tests in `tests/issue_pipeline/test_stage_steps.py` and `tests/issue_pipeline/test_steps_check_cli.py` pass unchanged, and `src/superclaude/cli/sweep/classify.py`, which imports this module, still imports and its tests in `tests/sweep` pass.

## Phase 2: The discovery module

## Task 4: Resolve each claimed entry to a level, a stage and an adoption state

Depends on: Task 1, Task 2, Task 3

Create `src/superclaude/cli/issue_pipeline/discover.py` with the claim half of source sections 4 and 5, as pure functions over paths and a loaded `StoreDoc` that return plain dicts. Keep only entries in state `claimed`. For each, resolve `(level, stage, source)` in the contract order of source section 5, step 3: first `launch.parse_prompt(entry.launch_prompt)` (source `entry`; a set but invalid prompt is `launch-prompt-invalid`); else the kept line from `cycle.read_prompts(state_dir)` for that issue, parsed the same way and trusted only when it agrees with `stage_steps.declared` of `<launch_cwd>/.dev/issues/<N>/next-steps.md` where those lines exist (source `kept-line`; a disagreement is `level-conflict`); else the `Stage:` and `Level:` lines of that file (source `next-steps`); else `level-unknown`. Level `none` needs a stage from the same source or the row is `level-unknown`. Read `next-steps.md` only when it is a regular file, not a symlink, at most `stage_steps.MAX_BYTES` bytes; an unreadable file that the resolution needs is `next-steps-unreadable`. A `launch_cwd` that is missing or not an absolute path counts as missing evidence. Before any classification or adoption lookup, check, for values read from `next-steps.md` only, the stage against `research`, `spec`, `plan`, `implement`, `debug` and the level against `none`, `worktree`, `full`, `full-submit`: a value outside them (blank and upper case included) is `level-unknown`, the existing word, so the seven words stay seven; an `ApprovalError` with reason `bad-stage` is also `level-unknown`, and any other per-item exception is a `report` row, never an abort of the listing (finding B1). An entry prompt that `launch.parse_prompt` rejects stays `launch-prompt-invalid`, and a kept line it rejects is skipped, so the resolution falls through to `next-steps.md`. For level `none`: stage `implement` is `stage-no-brief`; only `research`, `spec`, `plan` and `debug` go to `approval_record.adopt_show(approvals_dir, issue, stage)`, where `ApprovalError` reason `no-row` means unadopted, a row in `reserved`, `uncertain` or `started` means adopted, and reason `row-invalid` is `adoption-row-invalid`, never read as absent. Governed levels are only counted. Emit the `unadopted` rows (`issue`, `stage`, `approval_event_id`, `claimed_at` from the entry `updated_at` formatted with `predicates.format_utc` of `src/superclaude/cli/issue_watch/predicates.py` (the formatter `status_report` in `cycle.py` uses), `level_source`, `ready`), the `report` rows, the counts, and the `adopted` and `governed` arrays for the `--all` mode (with the adoption row state and `updated_at` beside `claimed_at`). `ready` is true only when `issue-summary.md` and `next-steps.md` both exist as regular files in `<launch_cwd>/.dev/issues/<N>/`. Create `tests/issue_pipeline/test_discover.py` with the claim cases.

Acceptance criteria:
- The module imports no `subprocess`, `socket` or network module, calls no writing function, takes no lock (`adopt_show` and `FileStore.load` only), and contains no write sign of the scan in `tests/issue_watch/test_security_invariants.py` and no `in approvers` test of `tests/issue_watch/test_membership_single_path.py`; both scans pass with the new file present.
- Tests cover: an unadopted level-`none` claim lists with its stage, source and `ready`; each adoption state is counted as adopted and not listed; an invalid adoption row is `adoption-row-invalid`; governed levels are counted and never listed under `unadopted`; the entry prompt beats the kept line; a kept line that disagrees with the `Stage:` or `Level:` lines of `next-steps.md` is `level-conflict`; no prompt and no `next-steps.md` is `level-unknown`; a set but invalid entry prompt is `launch-prompt-invalid`; `none` with `implement` is `stage-no-brief`; an unknown, a blank and an upper-case stage and level in `next-steps.md` are `level-unknown` and never reach `adopt_show`; an invalid entry prompt is `launch-prompt-invalid`, and an unparsable kept line falls through to `next-steps.md`; a `bad-stage` error and a per-item exception become a row and the rest of the listing still prints (finding B1); an oversized, symlinked or non-regular `next-steps.md` is never read and gives `next-steps-unreadable` when needed; `ready` is false while either claim file is missing; only `claimed` entries are considered.
- Schema-1 and schema-2 stores (the in-memory migrations of `src/superclaude/cli/issue_watch/record.py`) are read without any change: the store file bytes and modification time are identical before and after.
- Real callers and dependents named: `record.FileStore.load` and `record.StoreError`, `approval_record.adopt_show` and `ApprovalError`, `cycle.read_prompts`, `launch.parse_prompt`, `stage_steps.declared`; none of them is modified by this task.

## Task 5: Discover result and stage files and assemble the full listing

Depends on: Task 4

In `src/superclaude/cli/issue_pipeline/discover.py` add the file half of source section 5 and the single entry point `build(state_dir, approvals_dir, worktrees_root, include_all)` that returns the whole output object of source section 4.1 (`schema` `sc-pending-list/v1`, `repo` left to the caller, `unadopted`, `report`, `files`, `counts`, plus `adopted` and `governed` when `include_all`). Check first that `approvals_dir` and `worktrees_root` are real directories by `lstat` (a missing path or a symlink raises a closed refusal with the words `approvals-dir-missing` and `worktrees-root-missing`), because a missing approvals directory would otherwise read every claim as unadopted. Then list the immediate children of `worktrees_root` in sorted order; for each child that is a real directory, walk `.dev/issues` one level with `lstat` on every component (no symlink anywhere on the path); for each entry whose name is a decimal issue number (1 to 9 digits, no leading zero) that is a `claimed` entry, `lstat` `result.md` and `stage.md`, and list each regular file as a row (`issue`, `kind` of `result` or `stage`, the absolute `worktree` path, `size`, `copies`). `copies` counts the worktrees holding the same issue and kind. `result.done` and `stage.done` are never listed. Cap each `.dev/issues` folder at 500 names; beyond that add one `worktree-too-large` report row for that folder and skip the rest. Sort every list by issue, kind and path. Store errors surface as the closed words `store_missing` and `store_invalid`. Extend `tests/issue_pipeline/test_discover.py`.

Acceptance criteria:
- Tests cover: fresh `result.md` and `stage.md` are listed; `.done` files are not; two consecutive `build` calls give identical output; renaming a listed file makes it vanish on the next call; the same file in two worktrees gives `copies` of 2 on both rows; a symlinked worktree child, a symlinked `.dev`, a symlinked `.dev/issues`, and a non-regular `result.md` are ignored; issue numbers with no `claimed` entry are ignored; files outside `worktrees_root` are never seen; a missing or symlinked approvals directory and worktrees root are refused with their words; `store_missing` and `store_invalid` refuse; the 500-name bound produces `worktree-too-large`; the output holds no file text and no issue text.
- A read-only test runs `build` with `subprocess.run`, `subprocess.Popen`, `socket.socket`, `os.rename`, `os.replace`, `os.remove`, `os.unlink`, `Path.write_text`, `Path.write_bytes`, `os.mkdir`, `os.makedirs`, and `builtins.open` and `os.open` (the last two only when called with write, append or create flags, so `Path.read_bytes`, `read_text` and `os.lstat` keep working) patched to raise, and compares a recursive snapshot (names, sizes, modification times) of the state, approvals and worktrees directories and the `launch_cwd` tree before and after: they are identical. The same patches and snapshot are applied to the verb run through `CliRunner` in `tests/issue_pipeline/test_pending_list_cli.py` once Task 6 registers it (finding B2).
- The file part reads only directory listings and `lstat` results, never a file body (checked by a test that makes `result.md` unreadable and still lists it).
- `uv run pytest tests/issue_pipeline tests/issue_watch -q` passes, including the write-sign and membership scans over both packages.

## Phase 3: The command

## Task 6: Register the `pending-list` verb

Depends on: Task 5

In `src/superclaude/cli/issue_pipeline/cli.py` add `pending_list_command`, registered with `@issue_pipeline_group.command("pending-list")` beside `claim_status_command` and `handoff_show_command`, with the options of source section 4: required `--approvals-dir` and `--worktrees-root` (paths), optional `--repo`, `--config` and `--all`. Argument handling follows `claim_status_command`: a repo that fails `gh.valid_repo` prints `refused:bad-repo` and exits 1; the config path comes from `_config_for_repo(repo)` or `_DEFAULT_CONFIG`; `cycle.load_config` supplies only `state_dir` and `repo` (the approvers file is not read), and a `cycle.ConfigError` prints `refused:<reason>` and exits 2; a repo that differs from the config repo prints `refused:repo-mismatch` and exits 1. Then call `discover.build`, add the config `repo`, and print one `json.dumps(result, sort_keys=True)` line. Closed refusals from `discover` print `refused:<word>` and exit 1; a successful read exits 0 even when `report` is not empty. Put the config loading in a small module-level helper so tests can replace it, as `_load_claim_inputs` allows for `claim-status`. The help text names the verb as read-only. Create `tests/issue_pipeline/test_pending_list_cli.py` and extend `tests/cli/test_issue_pipeline_registered.py`.

Acceptance criteria:
- `uv run superclaude issue-pipeline --help` lists `pending-list`, and `tests/cli/test_issue_pipeline_registered.py` asserts it, alongside the existing `plan-hash` assertion.
- CLI tests cover exit 0 with unadopted, report and files rows; `--all` adds the `adopted` and `governed` arrays; each refusal word with exit 1 (`bad-repo`, `repo-mismatch`, `store_missing`, `store_invalid`, `approvals-dir-missing`, `worktrees-root-missing`); a configuration error with exit 2; a missing required option is a usage error; the printed output holds only closed JSON and no issue or file text.
- Existing verbs and their tests are untouched: `tests/issue_pipeline/test_claim_status.py`, `test_handoff_cli.py`, `test_complete_cli.py`, `test_steps_check_cli.py` and `test_approval_record.py` pass; `src/superclaude/cli/main.py`, which registers `issue_pipeline_group`, needs no change.
- `make lint` reports nothing for the new and edited files.

## Phase 4: Instructions and design notes

## Task 7: Add the wake read to the contract and the status-pipelines design, and correct the sweep attribution

Depends on: Task 6

Edit `src/superclaude/core/WORKER-CONTRACT.md` by sentence, never by an old line number. In the `Wake order` bullet add a step that runs once per wake before the per-issue steps: run `superclaude issue-pipeline pending-list --repo <repo> --approvals-dir <dir> --worktrees-root <the project's worktree folder>`; its output names issues to look at, authorizes nothing, needs no send, probe or grant, and each issue still starts at its step (1) `claim-status` read. In the `Adopt from sources` bullet add that the `unadopted` rows are the candidates for that duty, that a `report` row is told to the owner and starts nothing, and that a row with `ready` false waits for the next wake. In the `Completion` bullet replace the clause that says the result file is noticed through the `/sc:sweep` report with a clause that it is listed in the `files` rows of `pending-list` at each wake, and that a row whose `copies` is above 1 is reported, not acted on. Make the same replacement in the `Stage progress` bullet. Leave the WC-16 and WC-19 text untouched, since it describes what the sweep does. Copy the new `Wake order` bullet text word for word into the same bullet of `docs/designs/issue-watcher-status-pipelines.md`. Add pins to `tests/skills/test_worker_contract.py` next to the existing wake-order and duties tests.

Acceptance criteria:
- `test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note`, `test_the_real_duties_text_satisfies_the_leftover_rule`, `test_the_design_note_states_the_same_leftover_rule`, `test_the_wake_order_reads_claim_status_first_and_stops_when_the_read_fails`, `test_the_wake_order_stops_steps_3_and_4_for_a_closed_reassigned_or_edited_issue` and the duties tests that name `result.md`, `stage.md` and `terminal send` all still pass unchanged.
- New tests assert: the new wake step names `pending-list` and its three directory and repo options and sits before `(1) read` of `claim-status`; the adopt bullet names `unadopted`, `report` and `ready`; the Completion and Stage progress bullets name `pending-list` and `copies`; the contract contains neither "noticed through the `/sc:sweep` report" nor "found through the `/sc:sweep` report"; removing each new sentence makes its pin fail (the mutation style of the existing tests).
- Dependents checked: `docs/designs/issue-watcher-status-pipelines.md` carries the identical wake-order text; `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_startup_contract.py` and `tests/skills/test_issue_handoff_agreement.py` pass.

## Task 8: Correct the remaining sweep attribution in the design notes

Depends on: Task 6

In `docs/designs/issue-watcher-status-pipelines.md`, in the section on the completion update, replace the sentence that the result file is noticed by the `/sc:sweep` report the coordinator already reads at each wake with the `pending-list` reading; keep the closed three-line `result.md` format, the rename-to-done rules and the presence-not-time rule as they stand. In `docs/designs/issue-closeout-coordinator-route.md`, in the saved-number item that says the `result.md` is "noticed through the `/sc:sweep` report as in the Completion duty", replace that clause with the `pending-list` reading. Do not change `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`: it names no discovery step to correct (its scaffolding stays scaffolding).

Acceptance criteria:
- A search of `src/` and `docs/` finds no sentence that names `/sc:sweep` together with `result.md` or `stage.md` and says the sweep notices or finds the file; other `/sc:sweep` mentions stay, since the sweep command is not changed (finding B3).
- `test_the_closeout_design_names_the_commit_of_its_f12_line_numbers` and the rest of `tests/skills/test_worker_contract.py` pass; `git diff` shows no change to `wake.md`, the sweep package, or the sweep skill and command.

## Phase 5: Live acceptance record

## Task 9: Add the full-chain live-test record section

Depends on: Task 6

In `docs/designs/issue-watcher-live-test.md` add a section "Full-chain live test (issue 770)" after the existing retry parts and before `Not observed`. It holds the procedure of source section 10 and the table of seven rows (cron tick, claim, listing, adoption, run worker, result, complete), each with the evidence to record and the verdict `Not observed`, plus the statements that Parts A and B cover only launch and replay and that closed issues 755, 590, 761 and 450 are not evidence, and that if no scheduled wake exists the wake is started by hand and the cron-tick row is not met (issue 757 owns the schedule). Leave every existing section unchanged.

Acceptance criteria:
- The section lists all seven rows with their evidence sources (cron job id and audit cycle line; `dispatch.json` entry and audit decision line; the `pending-list` output of the first wake that showed the row; the `adopt-create` and `adopt-mark` results; the `worker-start` receipt with Dispatch and Run ids read from Orca; the `files` row and the rename to `result.done`; the printed closed word of `issue-pipeline complete` and the result comment marker) and every verdict reads `Not observed`.
- The file's existing sections and its first-paragraph statement that the live test has not been run are unchanged.
- Full regression for the plan: `uv run pytest tests/issue_pipeline tests/issue_watch tests/skills tests/cli tests/sweep -q` passes, `make lint` is clean, and after `make sync-dev` the command `make verify-sync` passes.
