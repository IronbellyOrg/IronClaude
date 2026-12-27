---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-hookReplay-20261227-130026
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Proof checks runner, part 03: the hook replay

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-proof-checks/` can run made-up commands through the old and new version of a safety hook in a throwaway home folder and flag what the new version newly refuses, proved by controls.

## Constraints

- Change only files under `.dev/eval-workspaces/exp-proof-checks/`. Nothing under `src/`, `tests/`, `plugins/` or `.claude/`; no installed command, skill, agent or hook.
- No model call, no network, no freeze, no scored run. Never `git worktree add`. Touch no installed hook and no real settings file. A replayed command is never run.
- At most 750 changed lines of hand-written code and tests; stop and report before going over.
- Run only this folder's tests (`uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`), never `make test`.
- Tests come first in each task: run them, see them fail, then write the code. Tests go in `tests/test_hook_replay.py` and import the check module inside each test (`tests/test_proof.py` asserts that no check module is loaded).

## Phase 1: One hook, one command

## Task 1: Run one command through one hook version in a sealed temporary folder

Create `rules/hook_replay.json` (`since` `2026-10-28 00:00:00 +0000`, the five hook paths under `src/superclaude/hooks/scripts/`, the four levels, the 10 second limit, and `frozen_extra` naming `src/superclaude/cli/evidence/secrets.py` only if imported, and `src/superclaude/cli/review/decide/eval/runner_env.py`) and `hook_replay/check.py` with: a function that writes a committed hook into the box, read with `common.git_show`, refusing a committed link (tree mode `120000`) and any target that resolves outside the box; a function that runs it with `bash`, a made-up `PreToolUse` Bash payload with a made-up session id (for `block-detached-background.sh` also `tool_input.run_in_background: true` on every command, F3), `HOME` and working folder inside the box, a `PATH` of symlinks in the box (`bash cat sed tr mkdir mv ln rm jq awk uv python3`, F2), an environment built from nothing (with `uv` kept offline and its cache in the box), a launch record written as `_bind` in `tests/hooks/test_launch_level_guard.py` writes it for the guard and job-identity hooks (every folder from the home down to `sessions` at mode 0700 and the record file at 0600, as `tests/hooks/test_launch_job_identity.py` does, F2), and answers `refused`, `allowed` or `error` with the message (source requirements 2 to 5). A process still running at the limit is killed with its whole process group.

Acceptance criteria:
- Exit status 2, printed `decision: block` and printed `permissionDecision: deny` each read `refused`; exit 0 without those reads `allowed`; exit status 1 and a run over the limit read `error`.
- A committed link and a path that escapes the box are refused with a named error.
- At commit `3b344dd4e0` (the guard's first version) the command `orca skills get orchestration` comes out `refused` with a launch record, and the command `ls` comes out `allowed`; without a launch record the guard allows `claude -p x`, and with one it refuses it.
- A test runs the current five hooks on `ls` and asserts that no file of the repository working tree and nothing under the real `HOME` given to the test changes (a stand-in `HOME` set by the test is left untouched).
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-proof-checks/proof.py:13

## Phase 2: Before against after

## Task 2: Replay a command list across a change, with flags and per-case controls

Depends on: Task 1

Add `replay(case, commands, box)` to `hook_replay/check.py`: `case` is `{hook, before, after}`; the later version sees every command and the earlier one only those the later refused or errored on (source requirement 6). It returns a row with exactly `common.ROW_KEYS`. Flags group by hook and by message with the command text and every path removed; `LL-BROKEN` is its own group; a later error where the earlier answered is a `hook_error` flag; both erroring leaves the case out. Every command of the guard and job-identity hooks runs at all four levels, each time with a fresh temporary home; old and new are compared at the same level, the level wording is removed from the message before grouping, and the flag's evidence lists the affected levels (F1). A flag whose command appears in a line the change added under `tests/hooks/` (diff of `before` to `after`) carries `"declared": true`. Controls run at both versions and at every level the hook uses (source requirement 9): the must-refuse command of the hook (guard `claude -p x`; worktree hook a worktree create without `--agent`; job identity any command with `uv` missing from `PATH`; bare-python one command that its own text refuses; detached-background `sleep 5 &`, F3) and `ls`. A failed control gives state `left_out`, reason `control`, no flags.

Acceptance criteria:
- With two made-up hook versions in a temporary git repository: twelve commands the new one refuses with one message give one flag; two messages give two; the same version on both sides gives none; an error only in the new one gives one `hook_error` flag; errors in both leave the case out.
- A refusal whose command appears in an added line under `tests/hooks/` is still flagged and marked declared.
- A case whose guard run has no launch record is `left_out` with reason `control`, never `clean`.
- The earlier version is not run for a command the later one allows (asserted through a counter the made-up hook writes inside the box).
- A test runs the controls against all five current hooks at every level each uses, and every control passes (F2).

## Phase 3: The once-per-freeze controls

## Task 3: Add the two freeze controls

Depends on: Task 2

Add `controls(box)` to `hook_replay/check.py` returning two control rows (source requirement 10): today's guard on both sides over the command list `ls`, `claude -p x`, `orca skills get orchestration` gives no flag; today's guard against a copy of it with `skills get` removed from its allowed list gives exactly one flag, for `orca skills get orchestration`. A row whose answer differs is `broken`. The copy is made in the box from the committed text; a test fails if the text to remove is not found.

Acceptance criteria:
- `controls(box)` returns two rows with state `ok`; a test that makes the removal a no-op gets `broken`.
- `uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q` passes in under 60 seconds; `uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude` and `make lint` pass; after the commit `git diff --name-only origin/integration...HEAD` lists nothing outside the experiment folder and `.dev/`.
