---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-025614
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Coordinator branch status and update command (issue 1368)

Source: ./source.md
Goal: `superclaude coordinator-standing` gains a command that reports, without changing any file of the checkout, whether a Coordinator checkout holds everything on a named target branch, and, only after the owner has answered two open questions, a command that brings the target in without discarding local work.

## Constraints

- Work only in this repository. Never read, change or write to the repository `IronbellyOrg/Coder`, and never edit the installed script `/usr/local/bin/coordinator-ensure` or any crontab.
- Never run git in the real Coordinator checkout and never change it or its scheduled jobs. Every test builds its own repositories under the pytest temporary directory (`tmp_path`).
- The code never resets, rebases, force pushes, stashes, cleans or checks out another branch, and never pushes.
- Stop-and-ask point A (owner question, not answered on 2026-12-25): what "Coordinator should follow master" means when the Coordinator branch is ahead of `master` (contain everything on `master`; fast-forward only; or follow `integration` instead). No task may assume an answer. Until it is answered there is no default target branch and no action on a diverged branch.
- Stop-and-ask point B (owner question, not answered on 2026-12-25): whether an automatic update may change code that scheduled jobs are running from the Coordinator checkout. No task may assume an answer. Until it is answered no command changes the files or the branch of a checkout.
- An answer counts only when it is the owner's own words, given in chat or relayed by the coordinator with a quote and a date, and written by the executor into `./artifacts/owner-answers.md`. An automatic reply, silence or the executor's own judgement is not an answer.
- Tasks 5 and 6 are stop-and-ask tasks: the executor starts one only when `./artifacts/owner-answers.md` holds the quoted answer the task names. Otherwise it halts at that task, asks, and reports the plan as partly done.
- New code sits in `src/superclaude/cli/coord_standing/`, new tests in `tests/cli/`. Nothing under `.claude/` is edited or staged.
- While building, run only the affected test files (`uv run pytest tests/cli/test_coordinator_standing_branch.py tests/cli/test_coordinator_standing_interface_doc.py -v`); never run `superclaude install`.

## Phase 1: Interface boundaries

## Task 1: Describe the branch command in the interface page

Add a section `## Coordinator branch status (issue 1368)` to `docs/developer-guide/coordinator-standing-interface.md`, placed before `## Deploy order, resume and risks`. It states, for the command `branch-status` of `superclaude coordinator-standing`:

- the call line, using the install path the page already uses, with the options `--worktree-path` (required), `--target` (required, a plain branch name such as `master`; no default, because stop-and-ask point A is open) and `--no-fetch`;
- that it runs one fetch of the target branch from `origin` (skipped with `--no-fetch`), which updates only the remote-tracking reference, and otherwise only reads: it never changes the files, the index or the branch of the checkout;
- the output, one JSON object on one line with schema `coordinator-branch/1` and the keys `schema`, `worktree_path`, `branch`, `target`, `state`, `behind`, `ahead`, `dirty`, `detail`;
- the closed set of states: `contains-target`, `fast-forward-possible`, `diverged`, `wrong-branch`, `fetch-failed`, `not-a-checkout`, each with its meaning, and that `dirty` is true when tracked files are modified or staged;
- that exit 0 means an answer was printed (every state), exit 2 a usage error or refused argument, exit 3 an internal error with no answer printed;
- a short part headed "Not built: two owner questions" that gives both open questions of the Constraints in plain words and says that no command updates a checkout until they are answered;
- that calling the command from the workspace script is a change in the Coder repository, which this branch does not make.

The existing text of the page stays unchanged; `tests/cli/test_coordinator_standing_interface_doc.py` checks many of its sentences, the absence of other absolute paths and of the words it lists as secrets.

Acceptance criteria:
- The page holds the new section with the call line, the three options, the nine output keys, the six states and the three exit codes.
- The page names both open owner questions and says that no update command is built yet.
- `uv run pytest tests/cli/test_coordinator_standing_interface_doc.py -v` passes with the page change alone (the command-set test still expects the five existing commands at this point).

## Phase 2: Read-only status

## Task 2: Add the branch state function and its tests

Depends on: Task 1

Create `src/superclaude/cli/coord_standing/branch.py` with one public function `branch_state(worktree_path, target, fetch=True)` that returns a dict with the keys and states Task 1 lists, plus the constants `SCHEMA = "coordinator-branch/1"`, `STATES` (the six states) and `COORDINATOR_BRANCH = "Coordinator"`. It runs git through `subprocess.run` with an argument list (never a shell string), `-C <worktree_path>`, a timeout and `GIT_TERMINAL_PROMPT=0`. Order of checks: the path is not a git checkout gives `not-a-checkout`; the current branch is not `Coordinator` (a detached head included) gives `wrong-branch`; a failed fetch of `origin <target>` gives `fetch-failed` with the reason in `detail`; then `behind` and `ahead` come from `git rev-list --left-right --count origin/<target>...HEAD`: behind 0 gives `contains-target`, behind above 0 with ahead 0 gives `fast-forward-possible`, both above 0 gives `diverged`. `dirty` comes from `git status --porcelain --untracked-files=no`. A target that is not a plain branch name (letters, digits, `.`, `_`, `-`, `/`, not starting with `-`) raises `ValueError`. The function writes nothing except what the fetch writes.

Create `tests/cli/test_coordinator_standing_branch.py`. Each test builds a bare "origin" repository and a clone under `tmp_path` with a `Coordinator` branch, and covers: already contains the target (branch ahead, behind 0); clean fast-forward possible; diverged; modified tracked file (dirty true, state unchanged by it); failed fetch (origin removed); checkout on another branch; detached head; a path that is not a checkout; a refused target name. Each test that reaches a state also asserts that the head commit, the branch name and the bytes of a modified file are the same before and after the call.

Covers: REQ-1368003

Acceptance criteria:
- `branch_state` returns each of the six states for the matching temporary repository, with the right `behind`, `ahead` and `dirty` values.
- Dirty files and a divergent branch are preserved: after every call the head commit, the branch and the modified file's bytes are unchanged.
- No test touches a repository outside `tmp_path`, and none needs the network.
- `uv run pytest tests/cli/test_coordinator_standing_branch.py -v` passes; `uv run ruff check src/superclaude/cli/coord_standing/branch.py tests/cli/test_coordinator_standing_branch.py` reports nothing.

## Task 3: Add the `branch-status` command

Depends on: Task 2

In `src/superclaude/cli/coord_standing/commands.py` add the command `branch-status` to `coordinator_standing_group` (defined at line 66), with the options `--worktree-path` (required), `--target` (required, no default) and `--no-fetch`. It calls `branch.branch_state`, prints the dict as one JSON line and exits 0 for every state; a refused target is a `click.UsageError` (exit 2); any other exception goes through the existing `_fail(EXIT_INTERNAL, ...)` with no answer printed. It takes no lock and writes no state file. Add one sentence for it to the module text at the top of the file.

In `tests/cli/test_coordinator_standing_interface_doc.py` line 35, add `branch-status` to the expected set of commands; add a test there that every state in `branch.STATES` and the schema string are quoted in the page. In `tests/cli/test_coordinator_standing_branch.py` add tests that run the command through `click.testing.CliRunner` on a temporary repository: one printed JSON line with exit 0 for a diverged checkout, exit 2 for a refused target and for a missing `--target`.

Covers: REQ-1368001, REQ-1368002

Acceptance criteria:
- `superclaude coordinator-standing branch-status --worktree-path <dir> --target master` prints one JSON line with schema `coordinator-branch/1`; a blocked update (state `diverged`, or `dirty` true) is reported in that line and nothing in the checkout changes.
- Without `--target` the command exits 2: no target branch is assumed.
- The existing commands `decide`, `begin-create`, `record`, `clear` and `owned` behave as before; `tests/cli/test_coordinator_standing_contract.py` and `tests/cli/test_coordinator_standing_commands.py` pass unchanged.
- `uv run pytest tests/cli/test_coordinator_standing_branch.py tests/cli/test_coordinator_standing_interface_doc.py tests/cli/test_coordinator_standing_contract.py tests/cli/test_coordinator_standing_commands.py tests/cli/test_cli_registration.py -v` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/coord_standing/commands.py:66

## Phase 3: Document

## Task 4: Add the command to the user guide

Depends on: Task 3

In `docs/user-guide/cli-groups.md`: add `branch-status` to the list of subcommands in the `coordinator-standing` row of the group table (line 29), and add a row for it to the subcommand table under `## superclaude coordinator-standing` (after the `owned` row), saying what it reports, that it changes nothing in the checkout apart from one fetch, its options, and that no command updates a checkout yet because two owner questions are open. Adjust the opening paragraph of that section only as far as needed so that it no longer says the group answers exactly one question.

Acceptance criteria:
- `docs/user-guide/cli-groups.md` names `branch-status` in the group row and has a row for it with its three options and the schema `coordinator-branch/1`.
- No sentence of the page says that a checkout is updated automatically.
- The tests under `tests/` that read this page still pass (`uv run pytest tests -k "cli_groups or cli_group" -q` reports no failure; when no test matches, say so in the task report).

## Phase 4: Stop-and-ask point B, changing a checkout

## Task 5: Add the fast-forward update, only after the owner's answer to question B

Depends on: Task 3

Stop-and-ask task. Start only when `./artifacts/owner-answers.md` holds the owner's quoted answer to question B (may an automatic update change code that scheduled jobs are running from the Coordinator checkout). With no such answer: change nothing, halt here, ask, and report the plan as partly done.

With the answer recorded: add the command `branch-update` to `coordinator_standing_group` in `src/superclaude/cli/coord_standing/commands.py` and a function `fast_forward` in `src/superclaude/cli/coord_standing/branch.py`. It takes `--worktree-path` and `--target` (both required), computes the state as `branch-status` does, and only in state `fast-forward-possible` with `dirty` false runs `git merge --ff-only origin/<target>`; in every other state it changes nothing and prints the state with `"updated": false` and the reason. It prints one JSON line (schema `coordinator-branch/1` plus `updated`, `from` and `to` commit ids) and exits 0 when an answer was printed. If the answer to question B is "no", the command also takes a required way to be told that scheduled jobs run from the checkout and refuses to update such a checkout, exactly as the recorded answer says; if "yes", no such refusal is added. Add tests to `tests/cli/test_coordinator_standing_branch.py` (temporary repositories only): a clean fast-forward moves the branch to the target commit and stays on `Coordinator`; a dirty checkout, a diverged branch, a wrong branch and a failed fetch each leave the head commit, the branch and modified bytes unchanged and report `"updated": false`. Add the command to the expected set in `tests/cli/test_coordinator_standing_interface_doc.py`, describe it in `docs/developer-guide/coordinator-standing-interface.md` and `docs/user-guide/cli-groups.md`, and replace the "Not built" sentences that no longer hold.

Covers: REQ-1368001, REQ-1368002, REQ-1368003

Acceptance criteria:
- `./artifacts/owner-answers.md` quotes the owner's words on question B with the date and the channel, and the built behaviour matches them.
- After an update to the target, a clean Coordinator checkout that is only behind is moved to the target commit; a blocked update is reported and dirty files and local commits are preserved.
- The command never resets, rebases, stashes, checks out another branch or pushes (a test greps `branch.py` for those git verbs and finds none).
- `uv run pytest tests/cli/test_coordinator_standing_branch.py tests/cli/test_coordinator_standing_interface_doc.py -v` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/coord_standing/commands.py:66

## Phase 5: Stop-and-ask point A, the target and a diverged branch

## Task 6: Add the default target and the diverged-branch action, only after the owner's answer to question A

Depends on: Task 5

Stop-and-ask task. Start only when `./artifacts/owner-answers.md` holds the owner's quoted answer to question A (what "Coordinator should follow master" means when the branch is ahead of `master`). With no such answer: change nothing, halt here, ask, and report the plan as partly done.

With the answer recorded, change `src/superclaude/cli/coord_standing/branch.py` and the `branch-update` command in `src/superclaude/cli/coord_standing/commands.py` to match it, and nothing more:

- "contain everything on `master`": the default of `--target` becomes `master`; in state `diverged` with `dirty` false the command joins the target in with `git merge --no-edit origin/<target>`, and on a conflict runs `git merge --abort`, leaves the checkout as it was and reports `"updated": false` with the conflict as the reason;
- "fast-forward only": the default of `--target` becomes `master`; a diverged branch stays a reported block and no merge code is added;
- "follow `integration` instead": the default of `--target` becomes the development branch named in `.github/branch-roles.conf`; a diverged branch stays a reported block unless the answer also asks for the joining merge.

Add tests to `tests/cli/test_coordinator_standing_branch.py` for the chosen behaviour (temporary repositories only), including, when a merge is added, a conflicting merge that ends with the head commit, the branch and the working files unchanged. Update `docs/developer-guide/coordinator-standing-interface.md` and `docs/user-guide/cli-groups.md` to state the default target and the diverged-branch behaviour, and remove the remaining "Not built" text.

Covers: REQ-1368001, REQ-1368002, REQ-1368003

Acceptance criteria:
- `./artifacts/owner-answers.md` quotes the owner's words on question A with the date and the channel, and the default target and the diverged-branch behaviour match them.
- A divergent branch is preserved: its own commits are still reachable from `Coordinator` after every run, and a conflict leaves the checkout exactly as it was and is reported.
- `uv run pytest tests/cli/test_coordinator_standing_branch.py tests/cli/test_coordinator_standing_interface_doc.py -v` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/coord_standing/commands.py:66
