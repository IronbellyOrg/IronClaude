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
