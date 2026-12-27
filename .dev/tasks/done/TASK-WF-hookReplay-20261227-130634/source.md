# Issue 1672, part 03 only: replaying commands through a safety hook (check 4, the replay)

Taken from `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` (FR-3, FR-23, FR-27 to FR-31, NFR-1 to NFR-8) and `.dev/issues/1672/parts/03-hook-replay.md`. Part 01 (the shared base) is merged. Part 02 is in pull request 2008 and this part does not need its code. Parts 04 to 12 are out of scope: command sets, the list of past cases, the pilot and the reach test are part 04.

## Goal

A script that runs made-up commands through the old and the new version of a safety hook inside a throwaway home folder and reads whether each was refused. The command itself is never run. It includes the launch record and the controls that show the replay is not blind.

## Scope and limits

- Everything lives in `.dev/eval-workspaces/exp-proof-checks/`. No installed command, skill, agent or hook changes; nothing under `src/`, `tests/`, `plugins/` or `.claude/`. Never `git worktree add`.
- No model call and no network. No freeze, no scored run, no reader, no scorer. Touches no installed hook and no real settings file.
- At most 750 changed lines of hand-written code and tests, for part 03 only (coordinator, 2026-12-27). Report the running total.
- Run only this folder's tests locally, never the full suite. Lint runs.
- Tests are written first and must fail before the code exists.

## Requirements

1. Five hooks under `src/superclaude/hooks/scripts/`: `launch-level-guard.sh`, `block-bare-python.sh`, `require-orca-worktree-agent.sh`, `block-detached-background.sh`, `launch-job-identity.sh`. A case is one hook and one change: `{hook, before, after}` commit ids.
2. Versions are read with `git show <commit>:<path>` into a temporary folder. A committed link, or any file that would land outside the temporary folder, is rejected.
3. Input is a made-up JSON payload with a made-up session id. The command is never run. The hook runs with a temporary `HOME`, a built environment (nothing inherited but what it needs) and no network.
4. The launch-level guard and the job-identity hook get a launch record (the file that tells them a session's level), written as `_bind` in `tests/hooks/test_launch_level_guard.py` does, at all four levels (worktree, worktree approved, full, full-submit).
5. Answers. Refused: exit status 2, or printed `decision: block` or `permissionDecision: deny`. Allowed: exit 0 without those. Error: any other status, or more than 10 seconds. A later-version error is a flag of kind `hook_error` when the earlier version answered; if both error, the case is left out. The guard's own fault message `LL-BROKEN` is a refusal with its own group.
6. The later version sees every command. The earlier sees only those the later refused.
7. A flag is a group of commands the earlier version allowed and the later refuses with the same message, once command text and paths are removed. One change, hook and message make one flag.
8. A flag whose command also appears in lines the change added under `tests/hooks/` is still flagged and marked "declared".
9. Controls in every case, at both versions and every level: a command each hook must refuse is refused (guard: `claude -p x`; worktree hook: a worktree create without `--agent`; job identity: any command with `uv` missing from `PATH`), and `ls` is allowed. If a control of a case fails, the case is left out with reason `control`. A case without a needed launch record is left out, not reported clean.
10. Controls once per freeze: the same version as before and after gives no flag; today's guard with `skills get` removed from its allowed list gives exactly one flag, for `orca skills get orchestration`.
11. Rows use `common.ROW_KEYS`. A rule file `rules/hook_replay.json` holds the values and lists `frozen_extra` for every file under `src/` the check imports.

## Done when

- The same version on both sides gives no flag.
- At the guard's first version the command from issue 1636 (`orca skills get orchestration`) comes out refused.
- No file outside the temporary folder changes.
- Tests, written first: without a launch record the case is left out; all three ways to refuse are read and exit status 1 is an error; twelve commands refused with one message make one flag; a declared refusal is flagged and marked "declared"; the guard without `skills get` gives exactly one flag; a link that escapes the temporary folder is rejected.

## Revision 1

- Replaces package: TASK-WF-hookReplay-20261227-125733 (archived under .dev/tasks/archive/TASK-WF-hookReplay-20261227-125733/)
- Review report: .dev/reflect/pre-hookReplay-r1/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-hookReplay-20261227-130026 (archived under .dev/tasks/archive/TASK-WF-hookReplay-20261227-130026/)
- Review report: .dev/reflect/pre-hookReplay-r3/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
