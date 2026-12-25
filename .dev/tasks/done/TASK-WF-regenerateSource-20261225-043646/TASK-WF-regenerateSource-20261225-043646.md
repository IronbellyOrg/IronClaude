---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-regenerateSource-20261225-043646
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Coordinator branch status and forward-only update commands (issue 1368)

Source: ./source.md
Goal: `superclaude coordinator-standing` gains two commands, built and tested now and called by nothing: `branch-status` reports whether a Coordinator checkout holds everything on a named target branch, and `branch-update` moves the branch forward to that target when git can do so without a merge commit and without touching local work, and reports every other outcome.

## Constraints

- Work only in this repository. Never read, change or write to the repository `IronbellyOrg/Coder`, and never edit the installed script `/usr/local/bin/coordinator-ensure` or any crontab.
- Never run git in the real Coordinator checkout and never change it or its scheduled jobs. Every test builds its own repositories under the pytest temporary directory (`tmp_path`) and passes its own lock locations there.
- Delivery is partial by design. This plan builds the commands; nothing calls them. The script that would call them on a schedule and at workspace creation belongs to the Coder repository and is separate work. The two workspace criteria of the source are therefore met only for the command half, and the pull request refers to the issue without closing it.
- "Not switched on" means: no script, scheduled job, hook or other command of this repository calls `branch-update`, and no task runs it on a real checkout. Task 5 adds a test for the first half.
- Stop-and-ask point A (owner question, unanswered on 2026-12-25): what "Coordinator should follow master" means when the Coordinator branch is ahead of `master`. Until the owner answers there is no default target branch (`--target` is required) and no action on a diverged branch: no merge commit is made anywhere in this plan.
- Stop-and-ask point B (owner question, unanswered on 2026-12-25): whether an automatic update may change code that scheduled jobs run from the Coordinator checkout. The coordinator directed on 2026-12-25 to build and test the update now with the safeguards its message names (source, section "Coordinator direction"), and not to switch it on. The rule "skip only when the update touches a modified or untracked file" and the lock and start-check safeguards are recommendations the owner has not confirmed; they may change when he answers.
- An answer counts only when it is the owner's own words, relayed by the coordinator with a quote. If any step would need one of the two answers, stop and ask; never assume one.
- The code never resets, rebases, force pushes, stashes, cleans, commits, pushes or checks out another branch. Every git call goes through one function with a closed list of allowed git commands.
- Why no brainstorm step although the source names that route: the coordinator's direction of 2026-12-25 fixed the scope (a superclaude command in this repository, forward-only, the two questions held for the owner), which is what the brainstorm was meant to settle.
- New code sits in `src/superclaude/cli/coord_standing/`, new tests in `tests/cli/`. Nothing under `.claude/` is edited or staged.
- While building, run the test files each task names in its acceptance criteria and no others; the full test run happens once before the commit and is not a task of this plan. Never run `superclaude install`.
- If a test shows that git does not behave as a task assumes (for example it does not refuse to overwrite an ignored file), stop and report; do not weaken the test.

## Phase 1: Interface boundaries

## Task 1: Describe both branch commands in the interface page

Add a section `## Coordinator branch status and update (issue 1368)` to `docs/developer-guide/coordinator-standing-interface.md`, placed before `## Deploy order, resume and risks`, and add one row for exit code 6 to the table under `## Exit codes and the script's reaction`. The existing text of the page stays unchanged, except that the sentence "It reads files and writes only its own small state files" under `## What the verb does` is narrowed to the five existing commands (R2:F7). The section adds no absolute path and none of the words `tests/cli/test_coordinator_standing_interface_doc.py` lists as secrets. It states:

- the call lines of `branch-status` and `branch-update`, using the install path the page already uses, with the options `--worktree-path` (required), `--target` (required, a plain branch name such as `master`; no default because an owner question is open) and `--no-fetch` for both, and `--state-home` and `--ledger` for `branch-update`, which also requires `--engine-root` (F1: the folder the scheduled engine job scans; no default) and takes `--python` (F3: default `<worktree-path>/.venv/bin/python`);
- the output: one JSON object on one line with schema `coordinator-branch/1`; the keys of `branch-status` (`schema`, `worktree_path`, `branch`, `target`, `state`, `behind`, `ahead`, `dirty`, `detail`) and the keys `branch-update` adds (`updated`, `reason`, `from`, `to`, `starts`, and `engine_root` (F1));
- the closed set of states (`contains-target`, `fast-forward-possible`, `diverged`, `wrong-branch`, `fetch-failed`, `not-a-checkout`) and the closed set of reasons (`updated`, `already-contains-target`, `diverged`, `wrong-branch`, `fetch-failed`, `not-a-checkout`, `engine-busy`, `ledger-busy`, `git-refused`, `start-check-unavailable` (F3), `merge-interrupted` (F4), `local-deletion` (FR-1)), each with its meaning;
- that `dirty` is information only (tracked files are modified or staged) and never blocks an update by itself: git refuses an update that would overwrite a modified, untracked or ignored file, and that refusal is reported as `git-refused` with nothing changed (that is promised only when git itself refused) (F4); a deleted file is the exception: git does not refuse to write back a tracked file that was deleted and not staged, so `branch-update` itself returns `local-deletion` with nothing changed when any tracked file is deleted in the working folder (FR-1);
- that `branch-status` changes nothing in the checkout: it runs one fetch of the target from `origin` (skipped with `--no-fetch`), which writes `FETCH_HEAD`, any downloaded objects and, when the clone's fetch setting covers the target, the remote-tracking reference (R2:F11), and its other git calls run with optional index writes off;
- that `branch-update` only ever moves the branch forward (no merge commit), holds the engine tick lock of the `--engine-root` folder (F1) and the run-ledger lock while it does, releases the run-ledger lock (R2:F10), and then checks in a new process that superclaude still loads (`starts`), using the `--python` interpreter; when that interpreter is missing or the `superclaude` it finds is not the checkout's, nothing is changed (`start-check-unavailable`) (F3);
- the exit codes: 0 an answer was printed; 2 usage error or refused argument; 3 internal error, no answer printed; 6 the checkout needs a person: the branch was updated but superclaude no longer loads (the answer was printed with `"starts": false`), or the update was interrupted (`merge-interrupted`, the answer was printed) (F4);
- a part headed "Limits" that says in plain words: the engine lock only stops an update from overlapping a tick that already holds the lock for that folder; a job loads its code before it asks for a lock, so a job that starts during an update can load a mix of old and new files; the state folder must be the scheduled job's own (the default, unless `--state-home` is given); a job started with `--workspace` takes one lock per project and is not covered; no sentence of the page may say that the locks keep a job out (F1); the run-ledger rebuild holds its lock only for its final file write, so the lock does not keep the rebuild out while it works (`sweep ledger --add`, the job that runs Coordinator code, holds it for its whole read and write) (R2:F10); a failed start check is reported once (exit 6 and the `from` commit) and is not stored, and the update is not undone because the command never resets; an interrupted update can leave mixed files and a leftover git lock, which later runs report; a command killed from outside prints nothing and releases both locks while git may still be writing, and handing the locks to the git process is not built; while an update holds the locks, engine ticks for that folder are skipped and a `sweep ledger --add` call can time out (F4); the `local-deletion` check is deliberately broader than "the update touches the file" (any tracked file deleted and not staged stops the update), because the command builds no list of the files an update touches and git does not refuse to write a deleted file back (FR-1); which installed copy of superclaude the scheduled jobs and other callers run was not verified;
- a part headed "Not switched on" that says nothing calls either command, that calling them from the workspace script is a change in the Coder repository which this branch does not make, and that using `branch-update` on a real Coordinator checkout waits for the owner;
- a part headed "Held for the owner" that gives both open questions in plain words and lists what is not built: a default target, any action on a diverged branch (a merge commit and the one-day wait before it), and, if the owner answers no to updating code that scheduled jobs run, a separate installed copy for those jobs, which is outside this repository's work.

Acceptance criteria:
- `uv run pytest tests/cli/test_coordinator_standing_interface_doc.py -v` passes with the page change alone.
- `grep -c "coordinator-branch/1" docs/developer-guide/coordinator-standing-interface.md` prints a number above 0, and the same holds for each of the six states, each of the twelve reasons (F4, FR-1), `--state-home`, `--ledger`, `--engine-root` (F1), `--python` (F3), and the three part headings "Limits", "Not switched on" and "Held for the owner".
- `grep -n "^| 6 |" docs/developer-guide/coordinator-standing-interface.md` prints one row.

## Phase 2: Read-only status

## Task 2: Add the git gate and the branch state function with tests

Depends on: Task 1

Create `src/superclaude/cli/coord_standing/branch.py`.

It holds one private function through which every git call of the module goes. Modelled on `_git` in `src/superclaude/cli/sweep/probes.py`, it builds the argument list `git --no-optional-locks -C <worktree_path> -c core.fsmonitor=false <command> ...` (never a shell string), runs it with `GIT_OPTIONAL_LOCKS=0` and `GIT_TERMINAL_PROMPT=0` in the environment and a time limit (10 seconds for every git call except `merge`, the update call, which has its own limit of 300 seconds) (F4), and raises `ValueError` before running anything when the git command (the first argument after the options above) is not in the module constant `ALLOWED_GIT_COMMANDS`. That constant is a frozenset holding exactly `rev-parse`, `symbolic-ref`, `fetch`, `rev-list`, `status` and `merge`.

It holds the constants `SCHEMA = "coordinator-branch/1"`, and `STATES` (the six states of Task 1), imports the existing `COORDINATOR_BRANCH` from `src/superclaude/cli/asks/decision_store.py` (no second copy of the branch name), and holds one public function `branch_state(worktree_path, target, fetch=True)` that returns a dict with the `branch-status` keys of Task 1. Checks, in this order: a path that is not a git checkout gives `not-a-checkout`; a current branch that is not `Coordinator` (a detached head included) gives `wrong-branch`; a failed fetch of `origin <target>`, one that exceeds its time limit included (R2:F12), gives `fetch-failed` with the reason in `detail`; with `fetch=False`, a missing `origin/<target>` reference also gives `fetch-failed` with `detail` saying the reference is missing; then `behind` and `ahead` come from `git rev-list --left-right --count origin/<target>...HEAD`: behind 0 gives `contains-target`, behind above 0 with ahead 0 gives `fast-forward-possible`, both above 0 gives `diverged`. `dirty` comes from `git status --porcelain --untracked-files=no`. A target that is not a plain branch name (letters, digits, `.`, `_`, `-`, `/`, not starting with `-`) raises `ValueError`. The function writes nothing except what the fetch writes.

Create `tests/cli/test_coordinator_standing_branch.py`. Each test builds a bare "origin" repository and a clone under `tmp_path` with a `Coordinator` branch. Tests: already contains the target (branch ahead, behind 0); fast-forward possible; diverged; a modified tracked file gives `dirty` true and leaves the state unchanged; failed fetch (origin removed); a patched git gate that raises `subprocess.TimeoutExpired` at the fetch gives `fetch-failed` (R2:F12); `fetch=False` with no `origin/<target>` reference; checkout on another branch; detached head; a path that is not a checkout; a refused target name; a git command outside `ALLOWED_GIT_COMMANDS` raises `ValueError` and runs nothing; `ALLOWED_GIT_COMMANDS` equals exactly the six commands above. Each test that reaches a state asserts that the head commit, the branch name, the bytes of the modified file and the bytes of the checkout's git index file are the same before and after the call. One more named test, `test_status_leaves_the_index_bytes_unchanged` (F5): as its last setup step it changes the modification time of an unchanged tracked file, then reads the bytes of the index file (its path asked from git), calls `branch_state` and asserts the bytes are identical; as a control the same test then runs a plain `git status` and asserts the bytes differ.

Acceptance criteria:
- `uv run pytest tests/cli/test_coordinator_standing_branch.py -v` passes, with one passing test per case listed above.
- `test_status_leaves_the_index_bytes_unchanged`, with its plain `git status` control, and the before-and-after index comparison in the state tests pass (F5).
- No test touches a repository outside `tmp_path` and none needs the network: the tests pass with the network unavailable because every remote is a local path.
- `uv run ruff check src/superclaude/cli/coord_standing/branch.py tests/cli/test_coordinator_standing_branch.py` reports nothing.

## Task 3: Add the `branch-status` command

Depends on: Task 2

In `src/superclaude/cli/coord_standing/commands.py` add the command `branch-status` to `coordinator_standing_group` (defined at line 66), with the options `--worktree-path` (required), `--target` (required, no default) and `--no-fetch`. It calls `branch.branch_state`, prints the dict as one JSON line and exits 0 for every state; a refused target is a `click.UsageError` (exit 2); any other exception goes through the existing `_fail(EXIT_INTERNAL, ...)` with no answer printed. It takes no lock and writes no state file. Add one sentence for it to the module text at the top of the file.

In `tests/cli/test_coordinator_standing_interface_doc.py` line 35, add `branch-status` to the expected set of commands, and add a test that every state in `branch.STATES` and the schema string are quoted in the page. In `tests/cli/test_coordinator_standing_branch.py` add tests that run the command through `click.testing.CliRunner` on a temporary repository: one printed JSON line with exit 0 for a diverged checkout and for a checkout with a modified file; exit 2 for a refused target and for a missing `--target`.

Acceptance criteria:
- `superclaude coordinator-standing branch-status --worktree-path <dir> --target master`, run by the CliRunner tests on a temporary repository, prints one JSON line with schema `coordinator-branch/1` and changes nothing in the checkout (the same before-and-after assertions as Task 2).
- Without `--target` the command exits 2: no target branch is assumed.
- The existing commands `decide`, `begin-create`, `record`, `clear` and `owned` behave as before: `uv run pytest tests/cli/test_coordinator_standing_branch.py tests/cli/test_coordinator_standing_interface_doc.py tests/cli/test_coordinator_standing_contract.py tests/cli/test_coordinator_standing_commands.py tests/cli/test_cli_registration.py -v` passes. These five files are the affected test files of this task.
- Start state: none, reads no runtime id at start: src/superclaude/cli/coord_standing/commands.py:66

## Phase 3: Forward-only update

## Task 4: Add the forward-only update function with its safeguards and tests

Depends on: Task 2

In `src/superclaude/cli/coord_standing/branch.py` add the constant `REASONS` (the twelve reasons of Task 1, F4, FR-1) and one public function `fast_forward(worktree_path, target, engine_root, fetch=True, state_home=None, ledger=None, start_check=None, lock_timeout=10.0, python=None)`. It returns the `branch_state` dict plus `updated`, `reason`, `from`, `to` and `starts`, and the key `engine_root` (the resolved engine root; the argument `engine_root` has no default) (F1).

Behaviour: it computes the state with `branch_state`. Every state except `fast-forward-possible` returns `updated` false with the matching reason (`contains-target` gives `already-contains-target`; the other four states give the reason of the same name), `from` and `to` equal to the head commit when there is one, and `starts` null; no lock is taken and nothing changes. In state `fast-forward-possible`, before any lock is taken, the interpreter `python` (default `<worktree-path>/.venv/bin/python`) must exist and, run in a new process with the checkout as working folder, must report that the `superclaude` package it finds (found without importing the command line) lies inside the resolved checkout path; otherwise the function returns `updated` false with reason `start-check-unavailable`, with nothing changed and no lock taken (F3). Then it takes the engine tick lock with `tick_lock(root_key(<resolved engine root>), state_home)` (F1: the lock of the folder the scheduled job scans, not of the checkout) from `src/superclaude/cli/engine/schedule.py` and `src/superclaude/cli/engine/state.py` (a held lock, `TickBusy`, returns `updated` false with reason `engine-busy`), then the run-ledger lock with `locked(ledger or ledger_path(), timeout=lock_timeout)` from `src/superclaude/cli/sweep/ledger.py` (`LockTimeout` returns reason `ledger-busy`). The engine lock is always taken first. Holding both, it first reads the current branch again through the gate; if it is no longer `Coordinator` (a detached head included) it returns `updated` false with reason and `state` `wrong-branch` and runs no update (R2:F8). Otherwise it reads the head commit as `from`, then reads `status --porcelain --untracked-files=no` through the git gate; if any tracked file is deleted in the working folder (second status column `D`) it returns `updated` false with reason `local-deletion`, `to` equal to `from`, `starts` null and up to five of those paths in `detail`, with nothing changed and no `merge` call (FR-1). If none is deleted, it runs, through the git gate of Task 2, `git merge --ff-only --no-overwrite-ignore --no-autostash origin/<target>` (F2: the gate gets `merge` as the git command, with no `-c` setting of this call's own). When git exits non-zero it returns `updated` false with reason `git-refused`, the first lines of git's message in `detail` (at most 500 characters), and `to` equal to `from`. When the update call times out, the function reads the head commit and returns reason `merge-interrupted`: `updated` is true only if the head commit differs from `from`, `to` is null if the head cannot be read, `starts` is null, and `detail` says files may be a mix of old and new and a git lock file may remain (F4). When git succeeds it reads the head commit as `to`, releases the run-ledger lock, runs the start check in a new process while still holding the engine lock (R2:F10), and returns `updated` true, reason `updated` and `starts` true or false. The default start check runs the `python` interpreter in a new process with the checkout as working folder, imports `superclaude.cli.main` and calls `superclaude.cli.engine.registry.modules()` (which imports all three engine modules), with a time limit of 60 seconds. `start_check` is an argument list for tests only: when given, it replaces both checks (no interpreter check runs before the locks, and it runs after the update in place of the default check) (F3). The start check counts as failed on a non-zero exit or a timeout. The function never calls any git command other than through the gate, and builds no list of its own of files the update would touch: git decides, apart from the `local-deletion` check above (FR-1).

Add tests to `tests/cli/test_coordinator_standing_branch.py`. All use temporary repositories and pass `state_home` and `ledger` under `tmp_path`. Each also passes an `engine_root` folder under `tmp_path` that is not the checkout (F1). Unless a case says otherwise, each also passes a `start_check` that exits 0 (F3). Cases:

- a checkout that is only behind moves to the target commit, stays on `Coordinator`, reports `updated` true and `starts` true;
- a checkout with a modified tracked file that the update does not touch is updated, and the modified file's bytes are unchanged;
- a modified tracked file that the update changes: `git-refused`, head commit and file bytes unchanged;
- a tracked file that the update changes is deleted in the clone and not staged (R2:F9): reason `local-deletion`, head commit unchanged, the file still missing and no `merge` call recorded (FR-1);
- an untracked file at a path the update adds: `git-refused`, head commit and file bytes unchanged;
- an ignored file at a path the update adds: `git-refused`, head commit and file bytes unchanged;
- the clone has `merge.autoStash` set to true and a modified file the update changes: `git-refused`, the file's bytes unchanged and `git stash list` empty (the test may call git directly for this check);
- diverged, wrong branch, failed fetch and not a checkout: `updated` false with the matching reason, nothing changed, and neither lock file is created;
- the engine lock of an engine root that is a different folder from the checkout is held by the test (F1): reason `engine-busy`, nothing changed;
- the lock keyed on the checkout path is held by the test: this does not give `engine-busy` (F1);
- the run-ledger lock is held by the test and `lock_timeout` is small: reason `ledger-busy`, nothing changed;
- the clone is switched to another branch from inside a wrapper around the run-ledger lock (R2:F8): reason `wrong-branch`, that branch's head commit unchanged;
- both locks are held while the merge runs: inside a patched git gate, at the merge call, taking the tick lock keyed on the engine root (F1) raises `TickBusy` and taking the ledger lock with a small timeout raises `LockTimeout`;
- a `start_check` that takes the run-ledger lock with a small timeout exits 0 and gives `starts` true (R2:F10);
- a `start_check` that exits 1 gives `updated` true and `starts` false, with `from` equal to the commit before the update;
- no interpreter at the default path, with no `start_check` (F3): reason `start-check-unavailable`, head commit unchanged and no lock file created;
- a `python` whose `superclaude` lies outside the checkout, with no `start_check` (F3): reason `start-check-unavailable`;
- a clone holding a small stand-in `superclaude` package, with `cli/main.py` and `cli/engine/registry.py` whose `modules()` imports one module, and `python` given with no `start_check` (F3): an update by a commit that makes that module raise on import gives `updated` true with `starts` false, and the same stand-in with a harmless commit gives `starts` true;
- a patched git gate that raises `subprocess.TimeoutExpired` at the update call (F4): reason `merge-interrupted` with `from` set;
- across all the cases above, a recording wrapper around the git gate shows that every git command run by the module is in `ALLOWED_GIT_COMMANDS` and that every `merge` call carries `--ff-only` and `--no-overwrite-ignore`, and also `--no-autostash` (F2).

Covers: REQ-1368003

Acceptance criteria:
- `uv run pytest tests/cli/test_coordinator_standing_branch.py -v` passes, with one passing test per case listed above.
- Dirty files and a divergent branch are preserved: every refused or skipped case asserts the unchanged head commit, branch name and file bytes.
- No merge commit is ever made: the updated cases assert that the head commit equals the target commit, and the diverged case asserts that the head commit is unchanged.
- No test reads or writes the real engine state folder or the real run ledger: every call passes `state_home` and `ledger` under `tmp_path`.
- `uv run ruff check src/superclaude/cli/coord_standing/branch.py tests/cli/test_coordinator_standing_branch.py` reports nothing.

## Task 5: Add the `branch-update` command

Depends on: Task 3, Task 4

In `src/superclaude/cli/coord_standing/commands.py` add the constant `EXIT_BROKEN = 6` beside the existing exit codes and the command `branch-update` to `coordinator_standing_group`, with the options `--worktree-path` (required), `--target` (required, no default), `--no-fetch`, `--engine-root` (required, no default; the folder the scheduled engine job scans; a folder that does not exist is a usage error) (F1), `--python` (default `<worktree-path>/.venv/bin/python`) (F3), `--state-home` (the engine state folder; default as the engine's own) and `--ledger` (the run-ledger file; default as the sweep's own). It calls `branch.fast_forward`, prints the dict as one JSON line, and exits 0 for every result except two: `updated` true with `starts` false, and reason `merge-interrupted` (F4), each exit `EXIT_BROKEN` after printing the line. A refused target is a `click.UsageError` (exit 2); any other exception, a git timeout outside the update call and the fetch (R2:F12) included (F4), goes through `_fail(EXIT_INTERNAL, ...)` with no answer printed. Add one sentence for the command and for the new exit code to the module text at the top of the file.

In `tests/cli/test_coordinator_standing_interface_doc.py`: add `branch-update` to the expected set of commands at line 35; add `commands.EXIT_BROKEN` to the exit codes checked by `test_every_exit_code_is_in_the_table`; add a test that every reason in `branch.REASONS` is quoted in the page. In `tests/cli/test_coordinator_standing_branch.py` add CliRunner tests on temporary repositories, each passing `--state-home` and `--ledger` under `tmp_path` and an `--engine-root` folder there (F1): an update that succeeds prints one JSON line and exits 0 (F3: every case here that reaches the update runs on Task 4's stand-in clone and passes `--python` with the test's own interpreter); a diverged checkout prints `"updated": false` and exits 0; a missing `--target` exits 2; a failing start check (the test patches the default start check) exits 6 with `"starts": false` in the printed line; a patched git gate that raises a timeout at the update call prints the `merge-interrupted` line and exits 6 (F4). Add one test that nothing in this repository calls the update (F6): it names the places it reads (`src/`, `scripts/`, `plugins/`, `.github/`, `Makefile` and the tracked settings file `.claude/settings.json`), asserts that each exists and that files were read (`__pycache__` folders are skipped), and searches them for `branch-update` and `fast_forward(`. Inside `src/superclaude/cli/coord_standing/` it allows only the definition in `branch.py` and, in `commands.py`, the `branch-update` command (with its sentence in the module text) holding exactly one call of `fast_forward(`.

Covers: REQ-1368001, REQ-1368002

Acceptance criteria:
- `uv run pytest tests/cli/test_coordinator_standing_branch.py tests/cli/test_coordinator_standing_interface_doc.py tests/cli/test_coordinator_standing_contract.py tests/cli/test_coordinator_standing_commands.py tests/cli/test_cli_registration.py -v` passes. These five files are the affected test files of this task.
- After an update to the target, a Coordinator checkout that is only behind is moved to the target commit; every blocked update is reported in the printed line with `"updated": false` and a reason, and local work is kept (the CliRunner tests above).
- The "nothing calls it" test passes.
- `uv run ruff check src/superclaude/cli/coord_standing/ tests/cli/test_coordinator_standing_branch.py tests/cli/test_coordinator_standing_interface_doc.py` reports nothing.
- Start state: none, reads no runtime id at start: src/superclaude/cli/coord_standing/commands.py:66

## Phase 4: Document

## Task 6: Add both commands to the user guide

Depends on: Task 5

In `docs/user-guide/cli-groups.md`: add `branch-status` and `branch-update` to the list of subcommands in the `coordinator-standing` row of the group table (line 29), and add a row for each to the subcommand table under `## superclaude coordinator-standing` (after the `owned` row). The rows say what each reports or does, its options, the schema `coordinator-branch/1`, that `branch-update` only moves the branch forward and never makes a merge commit, and that nothing calls either command yet because two owner questions are open. Adjust the opening paragraph of that section only as far as needed so that it no longer says the group answers exactly one question or that every command of the group writes only its own small state files, and add code `6` to the section's exit-code list (R2:F7).

In `tests/cli/test_coordinator_standing_interface_doc.py` add one test that reads `docs/user-guide/cli-groups.md` and asserts that every command name of `coordinator_standing_group` is quoted in it.

Acceptance criteria:
- `uv run pytest tests/cli/test_coordinator_standing_interface_doc.py -v` passes, the new user-guide test included.
- `grep -c "coordinator-branch/1" docs/user-guide/cli-groups.md` prints a number above 0.
- `grep -n -i "updated automatically\|updates automatically" docs/user-guide/cli-groups.md` prints nothing: the page does not say that a checkout is updated automatically.
