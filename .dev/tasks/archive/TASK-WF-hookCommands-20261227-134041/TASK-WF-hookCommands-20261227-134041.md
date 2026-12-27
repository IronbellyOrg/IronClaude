---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-hookCommands-20261227-134041
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Proof checks runner, part 04: command sets and pilot of the hook check

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-proof-checks/` can list the past changes of the five safety hooks and the commands to replay through them, and has run the pilot on the five creations.

## Constraints

- Change only files under `.dev/eval-workspaces/exp-proof-checks/`. Nothing under `src/`, `tests/`, `plugins/` or `.claude/`.
- No model call, no network, no freeze, no scored run. Never `git worktree add`. A replayed command is never run. No scored case is run or read.
- At most 750 changed lines of hand-written code and tests, generated case files aside; stop and report before going over.
- Run only this folder's tests (`uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`). Tests first.
- Before the first edit, the development branch must hold part 03 (`hook_replay/check.py`) and part 02 (`proof.py` with `prepare` and `pilot`). If it does not, stop and report.

## Phase 1: The commands

## Task 1: Build the command set of one hook at one commit

In `hook_replay/commands.py` add `command_set(hook, commit, repo)` returning `{"named": [...], "ordinary": [...], "variants": [...], "excluded": [...]}`. Documented commands: every line (with backslash continuations joined, comments and blank lines dropped, `<...>` placeholders replaced by `word`) of the `bash`, `sh` and `shell` fenced blocks of every `.md` file under `src/superclaude/`, `docs/` and `CLAUDE.md` at `commit`, read with one `git cat-file --batch`. A command is named when it matches the hook's pattern in `rules/hook_replay.json` (guard: the program and action words it guards; worktree hook: `orca worktree create`; bare python: `python`, `pip`; detached: `nohup`, `setsid`, `disown`, `&`; job identity: the hook's file name), else ordinary; ordinary ones are cut to `ordinary_commands_max` in the order of `common.seeded`. Variants are built from the allowed-test commands of the hook's test file at `commit`: string constants in assignments, parametrize lists and test functions whose name contains `allow`, each changed by the four written rules (add `--help`; wrap the whole command in `bash -c '...'`; chain as `true && <cmd>`; feed it to `bash <<'EOF'`). Every documented command is also sent as `cd /work/repo && <cmd> 2>&1 | head -20`. A command equal to an unchanged allowed-test command is listed in `excluded` and appears in no other list.

Acceptance criteria:
- On a made-up repository: a command naming the guarded program is taken however many ordinary ones there are; at most 40 ordinary commands are taken and the same commit gives the same ones; an unchanged allowed-test command is in `excluded` only, while its four variants are in `variants`.
- A hook with no test file gives an empty variant list, and a fence of another language is not read.

## Phase 2: The cases

## Task 2: List the cases, add the branch name to the record and wire prepare and pilot

Depends on: Task 1

In `hook_replay/check.py`: `cases(repo, rule)` returns `{"scored": [...], "pilot": [...], "reserve": []}` of ids `<hook file name>@<commit>`: scored are the first-parent commits of `base_commit` since `since` that change (status M) one of the five hooks, pilot are the commits that added each hook (`git log --diff-filter=A --first-parent`). `screen(case, box)` says why a case cannot run (a version that cannot be installed). `run(case, box)` builds the command set at the parent commit (at the creation commit for a creation) and calls the replay; for a creation the earlier side is a made-up hook that allows everything, controls run on the new side only, and the guard's creation also needs `orca skills get orchestration` refused, else the row is `broken`. `run` times itself nowhere (`proof.pilot` does). The full-submit launch record gets a second line, the made-up branch `proof/branch`. In `proof.py`, `prepare` uses the module's `cases` when it has one (screening the same way, with no reserve draw) and keeps the drawn path otherwise.

Acceptance criteria:
- On a made-up repository `cases` lists a changed hook once per changing commit, lists no unchanged one, and lists its creation as pilot; a creation row compares against the allow-all stub and is `ok`.
- With the branch in the record, today's guard allows `git push origin proof/branch` at level `full --submit`, and a copy of it that refuses every push gives one `newly_refused` flag.
- `proof.py prepare --check hook_replay` writes `hook_replay/cases.json`, a second run refuses to overwrite it, and `weaker_tests` still prepares through the drawn path (its tests pass unchanged).
- A test asserts that each of the five current hooks' command sets reaches at least one `refused` answer.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-proof-checks/proof.py:13

## Phase 3: Case list and pilot

## Task 3: Run prepare and the pilot and write the plan file

Depends on: Task 2

Run `uv run python .dev/eval-workspaces/exp-proof-checks/proof.py prepare --check hook_replay` and then `pilot` on this repository, read the flags of the pilot cases only, and write `hook_replay/PLAN.md` (source requirement 9). A rule is corrected only from what the pilot shows. If a pilot case takes 60 seconds or more, add `commands_max` to the rule file, lower it until the case fits, and say so.

Acceptance criteria:
- `hook_replay/cases.json` lists the scored and pilot cases; `PLAN.md` gives the count per hook and explains every difference from 27.
- `PLAN.md` gives time per pilot case (median and largest), the share of flags that look false with one line per flag read (flags of one message are one flag; a flag looks false unless it stops normal work the hook's stated purpose does not call for stopping), and states that before-and-after cases exist for three hooks only.
- The pilot result file holds only control and pilot rows.
- The folder tests pass in under 60 seconds; `uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude` and `make lint` pass; after the commit `git diff --name-only origin/integration...HEAD` lists nothing outside the experiment folder and `.dev/`.
