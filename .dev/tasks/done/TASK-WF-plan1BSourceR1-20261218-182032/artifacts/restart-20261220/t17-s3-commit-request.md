# Task 17, Option A: commit request for study owner30-s3 (for the coordinator; this worker holds no commit grant)

Freeze root prefix: `f04699e35b64...` (study `owner30-s3`, supersedes `owner30-s2`). Details: `s3-freeze.log` and `study2-superseded.md` in this folder.
Checks before the freeze: `tests/review` 1880 passed, 1 skipped; ruff clean. After it: `eval freeze` exit 0, `eval verify` exit 0 for `owner30-s3` and `owner30-s2`; `eval leak-guard` on the staged state exit 0 (19 staged files, 58 private sources, 0 hits).
The study folder and `.dev/tasks` are already staged (`git add .dev/tasks .dev/decide-eval/studies/owner30-s3`). Nothing is committed.

Run from `/home/coder/workspaces/worktrees/IronClaude/issue-917`, on the feature branch:

```bash
git add .dev/tasks .dev/decide-eval/studies/owner30-s3
git commit -m "chore(decide-eval): freeze study owner30-s3 hash-only manifest, supersedes owner30-s2 (Refs #917)

Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

Then, after the commit:

```bash
uv run superclaude review decide eval verify --study .dev/decide-eval/studies/owner30-s3 --require-committed
git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s3/freeze.json
```

Expected: verify exits 0 (`verify ok root=f04699e35b64...`); the log time is earlier than the first scored call (none exists; calibration calls are not scored calls).

Files of the study folder to be committed (repo-relative, 9 files): `study.json`, `arms.json`, `analysis-plan.md`, `freeze.json` and `resolved/{v0-t1b,v0-t3,panel-wonsol,panel-small3,panel-small2}.json`, all under `.dev/decide-eval/studies/owner30-s3/`. Also staged: `.dev/tasks` (the plan package and its artifacts). Keep the three unrelated modified files (`docs/testing/release/G03-review-reflect.md`, `src/superclaude/cli/review/__init__.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`) out of the commit.

## What the freeze hashes

No source, test or prompt file was edited in this pass, so the frozen scorer closure is the same code as in `owner30-s2` (`judge.py`, `leak.py`, `data/judge-prompt.md`, ...), still unstaged and untracked. Edit nothing under `.dev/decide-eval/studies/owner30-s3/`, in a frozen scorer module or in a prompt until Task 18 ends (an edit means a new freeze).

## After the commit: rerun the calibration

```bash
uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s3
```

56 calls, about 73 seconds. No `--probes-dir` is needed (`study.json` names `probes-owner30-s3`). The private root of `owner30-s3` has no `calibration.json`. If the coordinator wants this worker to run it after the commit, say "continue".
