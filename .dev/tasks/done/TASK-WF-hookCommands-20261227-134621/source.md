# Issue 1672, part 04 only: command sets for the hook check, and its pilot (check 4)

Taken from `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` (FR-23 to FR-26, FR-62, FR-63, FR-66, NFR-1 to NFR-8) and `.dev/issues/1672/parts/04-hook-commands.md`. Builds on part 03 (`hook_replay/check.py`) and on the `prepare` and `pilot` commands of `proof.py` that part 02 added; both must be on the development branch before the build starts. Parts 05 to 12 are out of scope.

## Goal

For each of the five hooks, the list of commands to replay, the list of past before-and-after hook changes, and a pilot on the five times a hook was first created.

## Scope and limits

- Everything lives in `.dev/eval-workspaces/exp-proof-checks/`. No installed command, skill, agent or hook changes. Never `git worktree add`.
- No model call, no network, no freeze, no scored run. A replayed command is never run.
- At most 750 changed lines of hand-written code and tests, for part 04 only, generated case files aside (coordinator, 2026-12-27). No committed generated file over 1,000 lines.
- Run only this folder's tests locally. Tests first.

## Requirements

1. Command set per hook, read at the commit before the change: (a) every distinct documented shell command that names what the hook looks for; (b) up to 40 ordinary documented commands, in hash order; (c) made-up variants of the earlier version's allowed-test commands: other flags, quoting, chaining, heredoc. The variant rules are written in the code and the rule file before the freeze.
2. Documented commands come from the `bash`, `sh` and `shell` blocks of Markdown under `src/superclaude/` and `docs/`, and of `CLAUDE.md`. Placeholders such as `<path>` become a plain word. Each documented command is sent as written and as `cd /work/repo && <command> 2>&1 | head -20`.
3. Allowed-test commands as written do not count toward discovery. Saved sessions are not a source. `orca skills get orchestration` is added by hand as a control.
4. Each hook's set must reach that hook's refusal at least once.
5. Past cases: one hook and one change since 2026-10-28, on the main line of the shared base commit, where both versions exist and differ. 27 are expected (launch guard 20, worktree hook 4, job identity 3); every difference from 27 is explained. All are scored.
6. The five creations have no earlier version, are not scored and are the pilot. At the guard's creation `orca skills get orchestration` must come out refused.
7. `proof.py prepare --check hook_replay` writes the case list and `proof.py pilot --check hook_replay` runs controls and the pilot cases, with rows through `common.write_row`.
8. The launch record gets a made-up branch name, with one test, so that a newly refused push is flagged (coordinator, 2026-12-27). If it breaks the size budget it stays a stated limit.
9. `hook_replay/PLAN.md` states the time per case (median and largest), the share of flags that look false with one line per flag read, the case counts and why they differ from 27 if they do, and that before-and-after cases exist for three hooks only. If a case cannot run in under 60 seconds, the command cap is lowered before the freeze and reported.

## Done when

- 27 cases are listed, or each difference is explained.
- Each hook's command set reaches that hook's refusal at least once.
- Time per case and share of flags that look false are written down.
- Tests, written first: a command naming the guarded program is always taken; no more than 40 ordinary commands are taken; a test command left unchanged is not counted as a new find.

## Revision 1: findings the new plan must fix

F1 Blocking (Decision): a second line in the launch record breaks older hook versions (launch-job-identity.sh:311-319): the job hook refuses `ls` and the case drops; the guard applies its strictest level and hides a new refusal. Fix: leave the four levels unchanged, add a fifth record with the branch, skip it for a version that refuses `ls` there; test with a one-line-only hook.
F2 Blocking (Missing): no command pushes the made-up branch (launch-level-guard.sh:912-913). Fix: `<branch>` becomes `proof/branch`; add `git push origin proof/branch` and `git push -u origin proof/branch` to the guard's set, with a test.
F3 Blocking (Decision): the rule for allowed-test commands takes the wrong strings (test_require_orca_worktree_agent.py:59-61,103-105; test_launch_level_guard.py:2775,3440). Fix: name the allowed tables per test file in the rule file, take values only; test that no refused example is excluded and the guard gets variants.
F4 Blocking (Decision): the 60-second limit cannot be met (check.py:154-159). Fix: run replays in parallel, program folder made first; `commands_max` cuts only ordinary commands and variants; stop and report if still too slow.
F5 Blocking (Decision): `replay` writes rows that do not fit (check.py:201,206): role `scored`, a shortened id, a before file from git. Fix: it takes the case id, the role and an optional stand-in before script; test that row ids equal case-list ids.
F6 Blocking (Missing): the variant rules, hook patterns and the 40 cap are not put in the rule file. Fix: a step writes all three into rules/hook_replay.json.
F7 Medium: the reach test must run with `uv` present and stop at the first refusal.
F8 Medium: command patterns are loose (orca-ide, `orca --json`, `.claude` paths, `--no-verify`, `tmux`, `gh api`; placeholders must not eat redirects; `bash -c` needs shlex.quote).
F9 Medium: count a change only when content differs; search creations from the base commit; compare with 20, 4 and 3.

## Revision 2

- Replaces package: TASK-WF-hookCommands-20261227-134329 (archived under .dev/tasks/archive/TASK-WF-hookCommands-20261227-134329/)
- Review report: .dev/reflect/pre-hookCommands-r2/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
