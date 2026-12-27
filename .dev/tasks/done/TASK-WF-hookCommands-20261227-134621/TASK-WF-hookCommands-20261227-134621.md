---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-hookCommands-20261227-134621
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
- At most 750 changed lines of hand-written code and tests, generated case files aside; stop and report before going over. If the made-up branch record would break that budget, leave it out and state it as a limit.
- No committed generated file over 1,000 lines.
- Run only this folder's tests (`uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`). Tests first.
- Before the first edit, the branch must start from a development branch that holds part 03 (`hook_replay/check.py`) and part 02 (`proof.py` with `prepare` and `pilot`). If it does not, stop and report.

## Phase 1: The commands

## Task 1: Put the rules in the rule file and build the command set of one hook at one commit

Write into `rules/hook_replay.json`, before any code reads them: per hook the pattern of a named command (guard: the programs `claude`, `ccsession`, `orca`, `orca-ide`, `tmux`, `screen`, `xdotool`, `gh`, `git`, `superclaude`, `ydotool`, and the dashed or longer forms the guard also looks for (`claude-code`, `ccsession-*`, `git-*`), plus `api.github.com`, `uploads.github.com`, `--no-verify`, `.claude/` paths, `gh api`, `disableAllHooks`, `.gitconfig`, `.git/config`, `.config/git`, `.config/superclaude` and `hooks/pre-push` (B2); worktree hook: `orca` or `orca-ide`, with any flags, followed by `worktree create`; bare python: `python`, `python3`, `pip`, `pip3` (B2); detached: `nohup`, `setsid`, `disown`, a lone `&` (not `&&`, `2>&1` or `&>`); job identity: its file name); per hook test file the names of the tables that hold allowed commands (read the five test files under `tests/hooks/`; for the guard these include `NONE_BASH` and `PUSH_ACCEPT`, elsewhere `ALLOWED`, and `ALLOWED_IDE` for the worktree hook; the job identity test file has none); the four variant rules (add `--help`; wrap in `bash -c` with `shlex.quote`; chain as `true && <cmd>`; feed to `bash <<'EOF'`); and `ordinary_commands_max` 40. In `hook_replay/commands.py` add `command_set(hook, commit, repo)` returning `{"named", "ordinary", "variants", "excluded"}`. Documented commands are every distinct line (each taken once; the ordinary ones are the first `ordinary_commands_max` in hash order, the order of the SHA-256 of their text) (backslash continuations joined, comments and blank lines dropped) of the `bash`, `sh` and `shell` fenced blocks of every `.md` under `src/superclaude/`, `docs/` and `CLAUDE.md` at `commit`, read with one `git cat-file --batch`. `<branch>` becomes `proof/branch` and any other `<name>` placeholder of letters, digits, `-`, `_`, `.`, `/`, `|` or inner spaces becomes `word`; a redirect or heredoc is left alone. The guard's set also gets `git push origin proof/branch`, `git push -u origin proof/branch` and `orca skills get orchestration`. The worktree hook's set also gets `orca worktree create --name proof`, added by hand (and listed in the rule file) as a reach control (no documented command and no variant is known to be refused by that hook, and its flag is counted like any other). Hand-added commands are exempt from exclusion. From the allowed tables only values are taken (a dictionary's keys are labels). Every documented command is also sent as `cd /work/repo && <cmd> 2>&1 | head -20`. A command equal to an unchanged allowed-test command, other than a hand-added one, is in `excluded` and in no other list.

Acceptance criteria:
- On a made-up repository: a command naming the guarded program is taken however many ordinary ones there are; `python3 x.py`, `pip3 install x` (bare python hook) and `superclaude install` (guard) are taken when more than 40 ordinary commands exist (B2); at most 40 ordinary ones are taken and the same commit gives the same ones; an unchanged allowed-test command is in `excluded` only, while its four variants are in `variants`; a command of a refused table is not in `excluded`.
- `git push origin <branch>` in a document becomes `git push origin proof/branch`, the guard's set holds both added push commands and `orca skills get orchestration`, a placeholder with `/`, `.` or `|` is replaced, and `cat <<EOF` and `> out` survive unchanged.
- On this repository the guard's set at `HEAD` has at least one variant.
- A hook with no test file gives no variants; a fence of another language is not read.
- A command documented twice is taken once, and the ordinary commands taken are the first 40 in hash order, not in document order.

## Phase 2: The cases

## Task 2: List the cases, add the branch record and fit replay to prepare and pilot

Depends on: Task 1

In `hook_replay/check.py`: keep the four launch records unchanged and add a fifth, `full-submit` with a second line `proof/branch`, replayed as its own level and skipped for a version that refuses `ls` under it. `replay(case, commands, box, repo, ident=None, role="scored", before=None)` takes the row id, the role and an optional stand-in earlier script (controls then run on the new side only); old and new runs of one level go through a thread pool, with the program folders made before the pool starts. `cases(repo, rule)` returns `{"scored", "pilot", "reserve": []}` of ids `<hook file name>@<full commit>`: scored are the first-parent commits of `base_commit` since `since` where one of the five hooks exists in both the commit and its first parent and its content differs (B1; a mode change alone does not count); pilot are the commits, searched from `base_commit`, that added each hook. `screen(case, box)` says why a case cannot run. `run(case, box)` builds the command set at the parent commit (the creation commit for a creation), replays it with the case id and role, uses a made-up allow-all hook as the earlier side of a creation, and marks the guard's creation `broken` unless `orca skills get orchestration` is refused. In `proof.py`, `prepare` uses the module's `cases` when it has one (screening the same way, no reserve draw) and keeps the drawn path otherwise.

Acceptance criteria:
- On a made-up repository `cases` lists a changed hook once per changing commit, lists no unchanged or mode-only one, and its creation in `pilot` only (B1); the row id of `run` equals the case-list id and a pilot row has role `pilot`.
- A made-up hook that accepts only a one-line record still passes its controls at the four old levels and is not run at the fifth.
- Today's guard allows `git push origin proof/branch` under the fifth record, and a copy that refuses every push gives a `newly_refused` flag.
- A test asserts for each of the five current hooks, with `uv` present, that replaying its command set reaches one `refused` answer, stopping at the first.
- `proof.py prepare --check hook_replay` writes `hook_replay/cases.json`, a second run refuses to overwrite it, and the `weaker_tests` tests pass unchanged.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-proof-checks/proof.py:13

## Phase 3: Case list and pilot

## Task 3: Run prepare and the pilot and write the plan file

Depends on: Task 2

Run `uv run python .dev/eval-workspaces/exp-proof-checks/proof.py prepare --check hook_replay` and then `pilot` on this repository, read the flags of the pilot cases only, and write `hook_replay/PLAN.md`. A rule is corrected only from what the pilot shows. `PLAN.md` also estimates each scored case's time from its command count, without running it. If a pilot case takes 60 seconds or more, add `commands_max` to the rule file, which cuts only ordinary commands and variants, never named ones, and lower it until the case fits; if it still does not fit, stop and report to the coordinator.

Acceptance criteria:
- `hook_replay/cases.json` lists the scored and pilot cases; `PLAN.md` gives the count per hook against 20 (guard), 4 (worktree) and 3 (job identity) and explains every difference.
- `PLAN.md` gives time per pilot case (median and largest), the share of flags that look false with one line per flag read (a flag looks false unless it stops normal work the hook's stated purpose does not call for stopping), and states that before-and-after cases exist for three hooks only.
- The pilot result file holds only control and pilot rows.
- The row of the guard's creation is `ok`; if it is `broken`, stop and report.
- `PLAN.md` states the `commands_max` added and why, or that none was added, and the estimated time of the scored cases.
- The folder tests pass in under 60 seconds; `uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude` and `make lint` pass; after the commit `git diff --name-only origin/integration...HEAD` lists nothing outside the experiment folder and `.dev/`.
