# RV-3: final independent review of the v6.4.0 doc fixes (RV-2 M1-M3, N1-N3)

Reviewer: RV-3 (wrote none of the work). Tree: /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0. Read-only: nothing in the repo was edited, `git status --short | wc -l` is 42 before and after. Every command ran under /tmp/pr-640/work/RV3/ with a throwaway HOME (extracted guide blocks, `/tmp/dNN` and `/tmp/e01` swapped for folders under RV3; `PATH` held no real `claude` (the real one is /usr/local/bin/claude)). The real ~/.claude and ~/.claude/ccsession.env were not read or written. No GitHub, Orca or Claude session was used. `rm` was only used on `"${W:?}/..."` paths.

Block extractor and scan scripts: /tmp/pr-640/work/RV3/extract.sh, scan.py, blocks.py, blocks2.py.

## Part 1: verification of the fixes

M1 (E01 Step 10): FIXED AND TRUE.
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/sysop/E01-ccsession-tier-policy.md:445 greps `CC_SHIM_PORT|CLAUDE_BIN|CC_CLAUDE_FLAGS`; :437 now says "cannot start a real Claude Code session by a typo, unless your env file sets CLAUDE_BIN or CC_CLAUDE_FLAGS"; :476 says any count other than 0 means mark Tier C N/A. Source lines cited are right: `ccsession:158` (CLAUDE_BIN), `:165` (CC_CLAUDE_FLAGS), `:171` (CC_SHIM_PORT), `:1121` (the `.` of CCSESSION_ENV_FILE, after those three).
- Ran the guide block (32 lines) as written, throwaway HOME, substitute env files: no env file gives no count line, then `ccsession: tier3 is not available to ryan (available: tier2)` and `exit=2`. Env file with `export CLAUDE_BIN=<fake>`, with `CC_CLAUDE_FLAGS=--foo`, with `CC_SHIM_PORT=6000` each print `1`; comment-only `# CLAUDE_BIN=x` prints `0`. Even with the env file setting CLAUDE_BIN to a fake launcher AND `CCSESSION_TIER_RULES="ryan=tier2:tier3"`, the launch was refused (`exit=2`) and the fake never ran (no log), because the block's own `live.sh` policy decides access. So no pasted-block path to a real session was found.
- Note only: a count of `1` does not stop the block; only the prose says to mark N/A. With the refusal above that is not reachable as a session start.

M2 (D12 Steps 11 and 12): FIXED AND TRUE.
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/user/D12-init-lite-ic.md:426-494: both blocks are `if [ "$(command -v claude)" = /tmp/d12/bin/claude ]; then ... else echo STOP ...; fi`; Step 12's last `ic` runs only if `PATH=/usr/bin:/bin command -v claude` is empty, else prints `SKIPPED`; `exit` is inside the guarded branch.
- S1 (Step 10 stub, then Steps 11, 12 in guide order, `ic` from src/superclaude/scripts/ic): all 7 Step 11 stub lines, `exit=0` each; Step 12 refusals, `exit=2` lines, `HAIKU=HOME`, `exit=1` for the bad AIENV, `exec: claude: not found` and `exit=127` for the last line. Matches the guide (the `ic: opus=...` lines need a terminal).
- S2 (Steps 11+12 only, a different recorder `claude` first on PATH): both blocks print `STOP`, recorder log never created.
- S2b (no claude on PATH): both print `STOP`.
- S3 (stub first, but the "system" PATH holds a recorder claude): `SKIPPED: /usr/bin:/bin has a claude of its own`, recorder never ran.
- S4 (stub dir on PATH but a recorder first): `STOP`, recorder never ran.
- `ic --help` (D12:163) answers before sourcing or exec (checked in `scripts/ic`); Step 13 (D12:550-551) uses `--no-yolo -- --version`, which `ic` turns into `claude --version`: no session.

M3 and N1 (D06 Steps 7, 11, 16): FIXED.
- Step 7 (D06:207-226, the whole block is `G=$(mktemp ...) && [ -n "$G" ] && cd "$G" && { ... }`): ran A, B, C in a throwaway folder; output equals the guide (`{"status":"ok","refusals":[]}` exit 0; `refused` with the two codes, exit 1, two stderr lines; the `--base` message, exit 1). With a mktemp that fails, nothing was written to the current folder.
- Step 11 (D06:350, :359-363) and Step 16 (:482-487, :504-509): every state-changing `git` line is inside `cd /tmp/d06/sbx && { ... }`, `"${B:?}"`, absolute paths. Read, not run (they need GitHub and a Claude session).
- Step 9 (D06:306-317): pushes only inside `if test -e /tmp/d06/repo-created-by-this-guide`, the marker made only after `gh repo create` succeeded; Cleanup (:578) deletes a repository only under that marker.

N2: TRUE. D07-ccsession.md:164 `rm "${A:?}/.claude/settings.json"`; D15-spec-panel-stoprule.md:270 `rm -f /tmp/d15/rv2.md`.

N3 (six wording fixes), each checked against its source:
1. release-pipeline.md:40 `test_parity.py:10`: line 10 of tests/release_prep/test_parity.py is the "branch-role name rules" bullet (line 12 is "release.sh is read here"). TRUE.
2. pr-submit-merge-guard.md:79: `resume_decision` at merge_guard.py:794-851 has rows 1, 2, 3, 3a, 3b, 4 to 8 and the fall-through row 9 at :851 (`NOOP`, `nothing_to_do`); `_reconcile` starts at :760. TRUE.
3. CHANGELOG.md:81: "you or your admin must install a cron line ... `superclaude install` does not install it". `grep crontab src/superclaude` finds only the `cli/engine/cli.py:3` docstring ("no crontab line") and WORKER-CONTRACT.md:161 ("one owner-approved crontab line"). TRUE.
4. commands.md:775: "nothing in the package schedules that tick (a cron line you install does, see sweep-engine-runbook.md)". Consistent with sweep-engine.md:124 and the runbook. TRUE.
5. upgrading.md:219: transcript c-e2e-transcript.txt lines 1590-1593 are scenario 2 (from 6.1.0: 41/46/33) and 2719-2722 are scenario 3 (from 5.0.0: 42/45/34); the sentence now says "46 agents after the upgrade from 6.1.0 and 42 commands and 34 skills after the upgrade from 5.0.0 (two separate runs)". TRUE.
6. cli-groups.md:178: `engine/cli.py:38-55` (`tick` has `--module`, `click.UsageError` for an unknown one) and `:111-118` (`status` has no `--module`; both use `click.Path(exists=True)` so a missing folder is exit 2). TRUE.

## Part 2: last safety re-grep of docs/testing/v6.4.0

Scanned every bash or unlabeled fenced block and every inline code span in all .md and .sh files for: `rm`, `git switch|checkout|restore|reset|clean|push|branch -D|worktree remove|commit|add` after or without a `cd`, `claude|ic|ccsession|orca|CLAUDE_BIN|--dangerously-skip-permissions`, writes to `~/.claude` or `$HOME/.claude`, `gh` writes, `release.sh`, `--apply`, `chmod|mv|kill|install`.

Clean (no case): every `rm`/`rm -rf` uses a literal /tmp (or /var/tmp/e03) path, `${VAR:?}`, or a `case /tmp/*` guard (40 lines checked; the `rm -rf ~` text in E02:133 sits in a quoted heredoc as inert JSON data, and ccsession runs it under `HOME=/tmp/e02/home`). `--dangerously-skip-permissions` is never in a command line of a block: only in prose, in D07's fake `CLAUDE_BIN` expected output, and in `ic` itself (guarded, see M2). D07 `d7`/`a7` and E01/E02 helpers set a stand-in `CLAUDE_BIN` or throwaway HOME. The real-session steps (E01:486 by hand and labelled, D02:306,318, D03:254,404, D04:269,336,382, D05:219,237,308, D11:537) start plain `claude`, are announced as session steps, and are not counted. GitHub writes are marked and gated: E02:401 (`[EXTERNAL]`, explicit `--repo IronbellyOrg/IronClaude`), E12 Step 8 (marked "a live write", needs a digest), E17 Steps 8 to 11 (owner only), D06 Step 9 and Cleanup (marker). `c-e2e-run.sh` deletes nothing outside its mktemp root and runs the installer's printed `rm` lines only after a `case` on the throwaway home. No write to the real `~/.claude` was found (all copies go to /tmp; the `cp` at D04:157 and D01:83 read it only).

### BLOCKING

B1. /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/user/D06-pr-submit.md:444: `git restore --staged --worktree . && git status --porcelain` has no `cd` and no group. It discards every uncommitted change of the repository the shell stands in. It relies on the shell still being in /tmp/d06/sbx (Steps 14 and 16 use a second terminal in the same guide; a tester in the main checkout, which holds uncommitted work, loses it with no way back). This is the shape of RV-2 M3, fixed at Steps 11 and 16 but missed here, and the harm is worse (unrecoverable). Fix: `cd /tmp/d06/sbx && { git restore --staged --worktree . && git status --porcelain; }`.

### MEDIUM (Safety; they need a failed `mkdir -p` or `mktemp` in /tmp, which the guide's own STOP line announces; they write outside the guide's /tmp folder, so they are not the "only a /tmp path" case)

C1. One pattern: `mkdir -p /tmp/X && cd /tmp/X` (or `cd` alone) as a plain line, then ungrouped relative writes plus `git add -A && git commit` or `git switch -c` in the current folder. If the `mkdir` fails (a /tmp/X owned by someone else, a file named X, a full /tmp) and the tester pastes the rest anyway, the block overwrites files in the current folder and commits in its repository. Reproduced for D06 Step 8: with a failing `mkdir`, a repository holding an uncommitted edit to `pyproject.toml` ended with `pyproject.toml` replaced by the sandbox one (the edit gone), a commit `chore: sandbox skeleton` and the branch `test/d06-pr-submit`. Sites (all under /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/):
- user/D06-pr-submit.md:245-281 (`cat > pyproject.toml`, `Makefile`, `.gitignore`; `git add -A && git commit` at 264 and 281; `git switch -q -c` at 265)
- user/D03-codegraph-graph-impact.md:89 and 116 (`.gitignore`, `git add -A && commit`)
- user/D04-routing-help-recommend.md:149 and 156
- user/D05-plan-implement-troubleshoot.md:80 and 115; :135 (relative `.dev/tasks/...`); :168-169
- user/D09-reflect.md:229-231 (`git init`, `app.txt`, `TASK.md`, commit) and :587-594
- user/D13-cleanup-audit-swarm-wizard.md:164-177 (`mkdir src docs tests ...`, `Dockerfile`, `git add -A`, commit)
- user/D16-git-modular-ops.md:86-88
- sysop/E06-launch-level-guard.md:233 (`R=$(mktemp ...)`; with an empty `R`, `git -C "" init` and `checkout -b` act on the current folder)
The same one-line fix everywhere is the one already applied at D06 Step 7: `mkdir -p X && cd X && { ...rest of the block...; }`. (RV-2 graded the same shape at D06:207 as a note and the fixer applied it; I found these sites with a scan, so I list them.)

C2. user/D06-pr-submit.md:306-311 (Step 9): `cd /tmp/d06/sbx && B=... && OWNER=... && echo` is followed by an ungrouped `if ... gh repo create "$OWNER/pr-submit-sandbox" --private --source . --remote origin`. If the `cd` fails (Step 8 skipped) and `OWNER` is still set from an earlier shell, the repository is created from the current folder; the push is blocked unless the marker file could be made. It is a marked `[EXTERNAL]` step and writes only the guide's sandbox repository name. Fix: put lines 307-316 inside the same `cd ... && { }` group.

### NOTE
N-a. E01:445: a count of `1` does not stop the pasted block (see M1; the launch is refused anyway).
N-b. D03, D04, D05 step headings that start a real `claude` carry no `[CLAUDE-SESSION]` tag in the heading (the Do text names the session). Wording only.

## Part 3: tests and scope

- `uv run pytest tests/docs tests/core -q` (throwaway HOME, no cache): 461 passed, 1 skipped.
- `git status --short`: 42 entries, all `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md` or under `docs/`; none outside; same 42 after the test run.

## What I checked and did not

Checked: every item above by reading the cited source lines and running the commands named (E01 block in five env-file variants; D12 Steps 10 to 12 in four PATH situations; D06 Step 7 and a failing-mktemp variant; D06 Step 8 with a failing mkdir; the two scan scripts over all .md and .sh files; the test suite). Not run: D06 Steps 9 to 17 and E01 Part 1 (need GitHub, a Claude session or a gateway), E17 Step 8, any Tier C session, and a real `claude` at /usr/bin:/bin (none on this host; the SKIPPED branch was tested with a recorder in a stand-in folder). The scan reads fenced blocks and inline spans; a command split across a heredoc or typed only in a numbered prose line may be missed.

VERDICT: FAIL (B1 is a reachable destructive command with no folder guard; C1 and C2 are medium Safety cases with one-line group fixes; M1, M2, M3/N1, N2 and the six N3 fixes are all verified true).

## Addendum (2026-12-15, after the coordinator's fix request): one review of the fixes, head 8650602e6

- B1 (D06 restore line): already fixed on the branch before this pass (`cd /tmp/d06/sbx && { git restore ...; }` at D06:444 of the merged tree).
- C1: the `mkdir -p X && cd X` blocks in D03 (:89), D04 (:149), D05 (:80, :135, :168), D06 Step 8 (:245), D09 (:229, :587), D13 (:164), D16 (:86) are now `... && cd X && {` ... `}`. E06 (:233): `git -C "${R:?mktemp failed}"`. Test (rr.sh): each block run with a failing mkdir inside a victim repo that held an uncommitted edit: victim branch, commits and edit unchanged for all 10 blocks. Success path for D13, D16, D06 Step 8: repo built, commits as before (1, 1, 2).
- C2: D06 Step 9 is one group behind `cd ... && B && OWNER && [ -n ] && {`. With a fake `gh`: a missing sbx folder with `OWNER` preset ran nothing (no gh call); the normal path made the same three gh calls as before.
- Resume row (D06:576): now says the run log records `--frozen-head` (`run_log.py:215-217`, `rebuild_state()["frozen_head"]`) and not `--worktree` (no `worktree` in run_log.py).
- `bash -n` of every bash block in user/ and sysop/: only the 8 placeholder blocks (`<...>`) fail, none of them touched here. Tests: `uv run pytest tests/docs tests/core -q`: 473 passed, 1 skipped. Only docs/ files changed.

VERDICT after fixes: PASS (the three findings and B1 are closed; E05:240 and the placeholder blocks are left as they were).
