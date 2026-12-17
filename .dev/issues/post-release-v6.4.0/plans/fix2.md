# FIX2: surgical fixes for RV-2 findings (v6.4.0 post-release)

Fixer: second-pass surgical fixer. Tree: /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0. No git add/commit/checkout. Real ~/.claude never touched.

## Per finding

All paths below are under /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0 unless a full path is given. Test scripts and fakes: /tmp/pr-640/work/FIX2/ (run-e01.sh, run-d12.sh, syntax-check.sh).

### M1 (E01 Step 10 guard defeated by the tester's env file): APPLIED (3 edits)
- File: sysop/E01-ccsession-tier-policy.md.
- Source re-read: src/superclaude/skills/ccsession-tag/ccsession sets `CLAUDE_BIN` at line 158, `CC_CLAUDE_FLAGS` at 165, `CC_SHIM_PORT` at 171, and sources `CCSESSION_ENV_FILE` at 1121, so the review is right.
- Edit 1 (line 445): grep widened to `'^[^#]*\(CC_SHIM_PORT\|CLAUDE_BIN\|CC_CLAUDE_FLAGS\)='`.
- Edit 2 (line 437): "can never start a real Claude Code session, even by a typo" softened to "cannot start a real Claude Code session by a typo, unless your env file sets CLAUDE_BIN or CC_CLAUDE_FLAGS" (with the cite and "any count other than 0 means mark Tier C N/A").
- Edit 3 (line 476, Expected result): states the three variables and "Any other number: mark Tier C N/A".
- Re-test (/tmp/pr-640/work/FIX2/run-e01.sh; block lines 440-471 extracted; fake launcher `fake-launcher` that logs and exits 77; substitute env file under FIX2/, never the real ccsession.env; throwaway HOME via c1): clean env file prints `0` then `ccsession: tier3 is not available to ryan (available: tier2)` and `exit=2`, fake not run; env file with `export CLAUDE_BIN=<fake>` prints `1`; env file with `export CC_CLAUDE_FLAGS=--foo` prints `1`. Before the fix both printed `0`. A count of 1 now makes the tester mark Tier C N/A (the docs say so; the block itself does not stop).

### M2 (D12 Steps 11 and 12 launch real claude if the stub is not first): APPLIED (2 edits), one deviation
- File: user/D12-init-lite-ic.md. Source re-read: scripts/ic ends `exec claude --dangerously-skip-permissions` (src/superclaude/scripts/ic:127-130).
- Step 11: the whole block is now `if [ "$(command -v claude)" = /tmp/d12/bin/claude ]; then ... else echo "STOP: ..." fi`. An if/else is used instead of the review's one-line guard because a bare `|| { echo; false; }` does not stop later lines of a pasted block (RV-2 itself says this at E01 line 441); the if form cannot run any `ic` line when the guard fails. The Do text says so.
- Step 12: same if/else; `exit` (leaves the child shell) is inside the guarded branch, so a wrong shell is never closed.
- DEVIATION (declined as worded): the coordinator asked Step 12's PATH to "keep the stub first". Step 12's last line exists to show `exec: claude: not found` / `exit=127` (Expected result and the bullet "a missing claude is exit=127"); with the stub first it would run the stub and exit 0, and that documented result could no longer be reproduced. Safety is got differently: that line now runs only `if [ -z "$(PATH=/usr/bin:/bin command -v claude)" ]`, else it prints `SKIPPED: ... mark the last command N/A`. So a real claude in /usr/bin or /bin can never start. This matches the review's own fix wording (guard the lines) and the existing D09:554 "skip the third run" convention.
- Re-test (/tmp/pr-640/work/FIX2/run-d12.sh; /tmp/d12 replaced by FIX2/d12; ic from src/superclaude/scripts): in a shell where the real claude is first, Step 11 and Step 12 print STOP and run nothing; with the Step 10 stub, Step 11 output matches the guide (all 7 stub lines, exit=0), Step 12 matches including `exec: claude: not found` and `exit=127` (this host has no claude in /usr/bin:/bin). The `ic: opus=...` summary lines do not appear because the test had no terminal (the guide says terminal only).

### M3 (D06 Steps 11 and 16, git state changes with no cd guard): APPLIED (4 edits)
- File: user/D06-pr-submit.md.
- Step 11 Do line: `cd /tmp/d06/sbx && { snap > /tmp/d06/before11 && git switch -q -c d06-other; }`.
- Step 11 cleanup block: wrapped in `cd /tmp/d06/sbx && { ... }`, and `"$B"` became `"${B:?}"`.
- Step 16 setup block: `cd /tmp/d06/sbx && { snap ...; git switch -q main && git worktree add -q /tmp/d06/wt "${B:?}" ...; mkdir ...; git -C ... init ...; }` (the unconditional second line is now inside the group).
- Step 16 cleanup block: wrapped in `cd /tmp/d06/sbx && { ... }`, `"$B"` became `"${B:?}"` (its `git worktree remove` and `git switch` ran in the cwd before).
- Not run: these steps need GitHub and a Claude session (as RV-2 said). `bash -n` over every bash block of the edited guides: 72 blocks, 1 failure that predates this fix (D06 block 9 contains the placeholder `N=<PR number from Step 10>`).

### N1 (D06:207-210 unconditional git init after a possibly failed cd): APPLIED
- Step 7 block: the mktemp/cd line now ends `&& cd "$G" && {` and the whole rest of the block (export, git init, README, commit, update-ref, switch, A/B/C runs, `rm -rf -- "${P:?}"`) is inside the group. Wider than the review's "the rest" only in that A, B and C are inside too (they also use relative paths `.`/`$P`).

### N2: APPLIED (2 edits)
- user/D07-ccsession.md:164: `rm "${A:?}/.claude/settings.json"`.
- user/D15-spec-panel-stoprule.md:270: `rm -f /tmp/d15/rv2.md` (absolute path, no dependence on the earlier `cd`).
- Seen and left alone (not in scope of the finding): D07:161 `printf ... > "$A/.claude/settings.json"` also uses `$A` unguarded (with A unset it writes `/.claude/settings.json`, which a normal user cannot create).

### N3: each source re-read; all six APPLIED
1. docs/developer-guide/release-pipeline.md:40: `test_parity.py:12` became `:10`. Source: tests/release_prep/test_parity.py line 10 is the "branch-role name rules" bullet; line 12 is "release.sh is read here...".
2. docs/developer-guide/pr-submit-merge-guard.md:79: source merge_guard.py:794-851 has rows 1 to 9 plus 3a and 3b, and row 9 is the fall-through `NOOP` `nothing_to_do` (line 851). Now reads "nine numbered rows, with two sub-rows 3a and 3b" and the list ends with "and, when no row matches, the fall-through row 9 (NOOP, reason nothing_to_do, line 851)". (The review's wording "nine rows without the fall-through" was too loose: the doc's list had 9 items but only 8 numbered rows plus the sub-rows.)
3. CHANGELOG.md:81: "a cron line on the host does" now says you or your admin must install a cron line that runs `superclaude engine tick --root <checkout>`, and that `superclaude install` does not install it. Checked: grep of src/superclaude for `crontab` finds only a docstring in cli/engine/cli.py:3 ("no crontab line"); the runbook says a person installs the line.
4. docs/user-guide/commands.md:775: "nothing schedules that tick yet" now says nothing in the package schedules it (a cron line you install does, see docs/developer-guide/sweep-engine-runbook.md), so the five-minute rule stays the live rule. Source: sweep-engine.md:124 and :142 (host cron since 2026-12-14).
5. docs/getting-started/upgrading.md:219: split. Source docs/testing/v6.4.0/c-e2e-transcript.txt lines 1590-1593 (upgrade from 6.1.0: commands 41, agents 46, skills 33) and 2719-2722 (upgrade from 5.0.0: commands 42, agents 45, skills 34). Now "46 agents after the upgrade from 6.1.0 and 42 commands and 34 skills after the upgrade from 5.0.0 (two separate runs)".
6. docs/user-guide/cli-groups.md:178: source src/superclaude/cli/engine/cli.py:38-55 (tick has `--module` and raises UsageError for an unknown one) and :111-118 (status has no `--module`; both commands use `click.Path(exists=True)` for `--root`). Now: a missing checkout folder is refused with exit 2 by both; an unknown `--module` only by `engine tick`.

## Checks
- `uv run pytest tests/docs tests/core -q`: 461 passed, 1 skipped (same as RV-2's run).
- Re-grep of docs/testing/v6.4.0/*.md for `rm`, `git switch|checkout|branch -D|reset|clean`, `ic`, `--dangerously-skip-permissions`, stub use. Every `rm -rf` now has a literal /tmp path, `${VAR:?}` or a `case /tmp/...` guard; every `git switch/checkout` is behind a `cd X && { }` group, `git -C`, or a mktemp repo. Residuals found, NOT fixed (outside the files and findings I was given, or no realistic hazard), for the next pass:
  1. user/D09-reflect.md:548-549 (outside my file list): `PATH=/usr/bin:/bin "$SCBIN" reflect run ... --transport stub` runs whatever `claude` is in /usr/bin:/bin; the line before only prints `command -v claude`, and the Expected text says "skip the third run" but nothing stops the run. Same class as M2. Suggested fix: wrap the 549 line in `if [ -z "$(PATH=/usr/bin:/bin command -v claude)" ]; then ... fi`.
  2. user/D06-pr-submit.md Step 8 (lines 245-281): `mkdir -p ... && cd /tmp/d06/sbx && git init` is followed by ungrouped `git add -A && git commit` and `git switch -q -c test/d06-pr-submit` (line 265). Only reachable if `cd` into a folder created one command earlier fails, and line 244 already stops if /tmp/d06 exists. Low.
  3. user/D07-ccsession.md:161 writes `"$A/.claude/settings.json"` without `${A:?}` (see N2).
  4. sysop/E06-launch-level-guard.md:233 `git -C "$R" init` where `R=$(mktemp -d ...)`: with mktemp failing, `git -C ""` would init the current folder. Practically never.
  5. user/D11-eval-harness.md:559 prose `rm -rf "$TMPHOME"` right after `TMPHOME=$(mktemp -d)`: empty value is a no-op for `rm -rf ""`.
  6. user/D12-init-lite-ic.md Step 13 (`ic --no-yolo -- --version` with the real claude, around line 551): no yolo flag, `--version` only; safe.
- No git add/commit/checkout was run; the real ~/.claude and ~/.claude/ccsession.env were not read or written (E01 test used substitute env files; the block's `live()` read /etc/aidev02/aienv.d/defaults.sh read-only, as the guide does). The three E01 test runs started no shim (fake launcher never ran: tier3 refused).
- A coordinator message during the run required `rm` on variable paths to use `${VAR:?}`: my first FIX2 cleanup command (unguarded `$W`) was declined; run-e01.sh and run-d12.sh now use `rm -rf -- "${W:?}/..."`.
