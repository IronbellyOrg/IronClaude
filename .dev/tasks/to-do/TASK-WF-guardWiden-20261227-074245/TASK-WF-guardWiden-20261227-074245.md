---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-guardWiden-20261227-074245
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Widen the coordinator project guard's fixed rules

Source: ./source.md
Goal: In a coordinator session the guard also judges wrapped and further spelled-out commands on another project, and any failure inside the script refuses.

## Constraints

- Builds on the approved plan `TASK-WF-issueSummary-20261227-072257`; everything it requires stays. Same files, same pull request.
- No model call and no `onFailure` setting. The guard only ever refuses more; sessions that are not coordinators are never refused.
- Inside means what the approved plan says it means; the fixed WC-18 question stays allowed.

## Task 1: Judge wrapped commands

In `src/superclaude/hooks/scripts/coordinator-project-guard.py` (and its plugin copy): the string given to `bash`, `sh` or `zsh` with `-c` (also combined, as `-lc`), to `eval`, and to `ssh` as its remote command is read again with the same parser, at the current folder; for `ssh` the folder is unknown. What cannot be read is refused when the text of the code that would run (not the rest of the command) mentions `orca`, a `gh` write, session logs (`.claude/projects` or `$CLAUDE_CONFIG_DIR/projects`) or another project: a wrapper string holding a variable or substitution as the command itself, inline code (`python`, `python3`, `node`, `perl`, `ruby` with `-c` or `-e`, or fed by a heredoc or pipe), `xargs`, a pipe or heredoc into a shell, and `base64` decoded into a shell. Another project means a sibling folder of the project's worktree folder, or the path or `owner/name` of another row of `orca repo list --json`; a failed listing refuses.

Acceptance criteria:
- `tests/hooks/test_coordinator_project_guard.py` has, for each of `bash -c`, `sh -c`, `eval`, `ssh`, inline code, `xargs`, a pipe into a shell and a heredoc into a shell, one refused case (foreign) and one allowed case (own project or nothing watched).
- It also has a refused and an allowed case for each mention type (`orca`, a `gh` write, session logs, another project), one refusal for a failed repo listing, and one allowed `orca ... --json | python3 -c` that names none of them in its code.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:126

## Task 2: Judge the further spelled-out commands

Depends on: Task 1

Judged like the approved plan's commands: `worktree create` (its `--repo` and `--parent-worktree`, and the current folder whenever `--repo` is absent); `terminal create` (`--worktree`, else the current folder); `agent launch` (`--worktree` and `--repo`, else the current folder); `orchestration dispatch` (its `--to` and `--from` terminals; a new task has no worker to look up); `orchestration send` with `--to` (a terminal, `dispatch:<id>` or `run:<id>`; only the session's own Run, read with `orca orchestration run-current`, or a target inside the project; with no `--to` it is allowed, because it goes to the sender's own coordinator); `gh pr` `create`, `new`, `comment`, `edit`, `close`, `reopen`, `merge`, `review`, `ready`, `lock`, `unlock` (every repository named must be the own one, else the folder inside); `gh api` `graphql` whose query text holds a `mutation`, or comes from a file or variable, is allowed only when the command names no other project and runs inside the project; every other writing `gh api` call on `repos/<owner>/<repo>` is held to the own repository too.

Free-text values (`--body`, `--subject`, `--payload`, `--prompt`, `--comment`) holding a variable or substitution are not targets and stay allowed; the commands inside a substitution are still judged.

Acceptance criteria:
- Tests hold one refused and one allowed case for each command named above, and allow `orchestration send --to dispatch:<own> --body "$(cat reply.md)"` and `agent launch --prompt "$(cat brief.md)"`.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:126

## Task 3: Refuse on every failure inside the script, and state what is left

Depends on: Task 2

Every error and the script's own deadline, from the first line after the session is seen to be a coordinator, exits 2 with the one-line refusal, including while the project is being read. A session that cannot be seen to be a coordinator exits 0. In `src/superclaude/core/WORKER-CONTRACT.md` section WC-19, remove the gaps this plan closes and add the remaining ones: a crash before that code runs or the outer hook time-out lets the call proceed; a script file's contents and a target held only in a variable are not read.

Acceptance criteria:
- A test makes the project read fail in a coordinator session and gets exit 2 with one line; the same failure in another session exits 0; the existing deadline test still passes.
- `tests/skills/test_worker_contract.py` passes.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:416
