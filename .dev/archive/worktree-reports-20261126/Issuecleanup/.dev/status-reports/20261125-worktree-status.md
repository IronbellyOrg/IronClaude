# Worktree status: Issuecleanup (2026-11-25)

Worktree: /home/coder/workspaces/worktrees/IronClaude/Issuecleanup
Branch: `ironbelly/Issuecleanup`

## Sources (session logs read, newest first)
All in /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Issuecleanup/:
1. `ead4c82c-e4d2-4b8d-be65-63a9d6d7241f.jsonl` (modified 13:41): this status-scout run itself; no work content.
2. `735f47d9-578c-4c98-9a13-dcc7c89bff07.jsonl` (modified 12:11): Orca worker, task_1f77dd54a2b5, reviewing issue 825.
3. `d8d014d5-9401-411f-aa42-c44f177cade8.jsonl` (modified 12:11): Orca worker, task_c1041a59c31e, reviewing issue 826.

## What this worktree is for
A shared "issue cleanup" checkout. Orca workers are dispatched here by a coordinator (terminal term_9ead3c7f-ffc2-48a8-a62a-725f6f33223c) to run `/sc:analyze` on one GitHub issue each, write `findings.md`, get an independent QA review, and report back. Output lives under `.dev/issuecleanup/g1` to `g8/<issue>/`. Groups g1 to g8 hold roughly 150 issue folders (g8 is the newest: 825 and 826). Also untracked: `.dev/issues/597/worker-debug-2`.

## What was done (both sessions finished at 01:01 and 00:59 UTC, 2026-11-25)
- **Issue 825** (launch guard does not protect `integration`): verdict still-relevant, complexity simple, size S, priority P2. Findings: `launch-level-guard.sh:736` lists only `master` and `main` as protected; PR 824 (merged) fixed only the git pre-push layer; guard version stamp is still 2 (bump to 3 not done); tests and design doc still describe the two-branch list. QA: FAIL, FAIL, then PASS on the third review (two fix cycles used). Open note: a version bump also needs a `CHANGELOG.md` entry.
- **Issue 826** (define the release path from `integration` to `master`): verdict still-relevant, medium, M, P2. Owner chose (comment on issue, 2026-11-25): release PR `integration` to `master`, merged as a merge commit, tag on that merge commit. Findings: `docs/developer-guide/release-procedure.md` still assumes `master` (lines 22, 59, 71, 88); `sc-post-release-protocol/SKILL.md:91` checks the tag is an ancestor of the default branch (now `integration`), which would raise a false release-integrity finding until `master` is merged back. QA: PASS on first review, two non-blocking notes corrected.
- Both workers sent `worker_done` (outcome succeeded). Nothing committed or posted.

## In progress
Nothing running in these sessions. Each worker's last action was `worker_done`.

## Open decisions
- 826: whether `master` is merged back into `integration` after each release tag (the worker recommends deciding this while rewriting the procedure doc).
- 825 and 826: the coordinator decides what happens to each issue next; no worker was told to implement.

## Open questions
- 826: local `origin/integration` and `origin/master` refs were not fetched by that worker, so its branch facts may be stale (UNVERIFIED).
- 826: post-tag merge-back precedent is unclear (PR 663 closed unmerged; 6.1.0 was a squash, unlike the chosen merge-commit rule).
- 826: the "tag is ancestor of default branch" failure comes from git semantics, not a run.

## Last recommendation per session
- 735f47d9 (825): no action for the worker; coordinator decides. Worth acting on: add a `CHANGELOG.md` entry with the guard version bump to 3; next steps are in the 825 `findings.md`.
- d8d014d5 (826): start step 2, the `release-procedure.md` rewrite, and decide in that step whether `master` is merged back into `integration` after the tag.
- ead4c82c: none (this scout).

## Blockers
None recorded in the sessions.

## Git state (read-only checks)
- `git status`: clean for tracked files; two untracked folders: `.dev/issuecleanup/` and `.dev/issues/597/`. This report adds `.dev/status-reports/`.
- HEAD `a7ae3dd30` "docs: drop person-opened from the remaining coordinator descriptions (#754)".
- No upstream is configured for the branch, so there is no "unpushed vs upstream" count. Against `origin/master` and `origin/integration` the branch is 0 commits ahead and 7 behind (local refs, no fetch). No unpushed commits of its own.
- No stashes listed.
- Reminder from the project rules: `.dev/tasks/` is always staged; `.dev/issuecleanup/` is not covered by that rule, so whether to commit it is the owner's call.
