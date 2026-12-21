# Task 16 commit request (for the coordinator; the implementer holds no commit grant)

Freeze root prefix: `1b8a76f599a4...` (study `owner30-s1`, frozen 2026-12-19T20:20:33Z).
The study folder is already staged (`git add .dev/tasks .dev/decide-eval/studies/owner30-s1` was run; leak-guard exit 0 and verify exit 0 on that staged state).

Run from `/home/coder/workspaces/worktrees/IronClaude/issue-917`, on the feature branch:

```bash
git add .dev/tasks .dev/decide-eval/studies/owner30-s1
git commit -m "chore(decide-eval): freeze study owner30-s1 hash-only manifest (Refs #917)

Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

Then, after the commit:

```bash
uv run superclaude review decide eval verify --study .dev/decide-eval/studies/owner30-s1 --require-committed
git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s1/freeze.json
```

Expected: verify exits 0; the log time is earlier than the first scored call of Task 18.

Do not edit anything under `.dev/decide-eval/studies/owner30-s1/` or any frozen scorer module before Task 18: an edit means a new freeze.

Files of the study folder to be committed (repo-relative, 9 files):

- `.dev/decide-eval/studies/owner30-s1/study.json`
- `.dev/decide-eval/studies/owner30-s1/arms.json`
- `.dev/decide-eval/studies/owner30-s1/analysis-plan.md`
- `.dev/decide-eval/studies/owner30-s1/freeze.json`
- `.dev/decide-eval/studies/owner30-s1/resolved/v0-t1b.json`
- `.dev/decide-eval/studies/owner30-s1/resolved/v0-t3.json`
- `.dev/decide-eval/studies/owner30-s1/resolved/panel-wonsol.json`
- `.dev/decide-eval/studies/owner30-s1/resolved/panel-small3.json`
- `.dev/decide-eval/studies/owner30-s1/resolved/panel-small2.json`

Also staged under `.dev/tasks` (the plan package and its artifacts, as always).

Note: the working tree also shows ` M docs/testing/release/G03-review-reflect.md` (unstaged). Task 16 did not touch it; do not include it in this commit.
