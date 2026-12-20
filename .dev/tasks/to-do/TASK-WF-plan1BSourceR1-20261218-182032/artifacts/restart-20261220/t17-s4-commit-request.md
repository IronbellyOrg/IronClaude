# Task 17, Option B: commit request for study owner30-s4 (for the coordinator; this worker holds no commit grant)

Freeze root prefix: `e7f284a62f28...` (study `owner30-s4`, supersedes `owner30-s3`). Details: `s4-freeze.log` and `study3-superseded.md` in this folder.
Checks: `tests/review` 1880 passed, 1 skipped, ruff clean; `eval freeze` exit 0; `eval verify` exit 0; leak-guard result is in the message that carried this request.
The study folder and `.dev/tasks` are already staged. Nothing is committed.

Run from `/home/coder/workspaces/worktrees/IronClaude/issue-917`, on the feature branch:

```bash
git add .dev/tasks .dev/decide-eval/studies/owner30-s4
git commit -m "chore(decide-eval): freeze study owner30-s4 hash-only manifest, supersedes owner30-s3 (Refs #917)

Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

Then: `uv run superclaude review decide eval verify --study .dev/decide-eval/studies/owner30-s4 --require-committed` (expect exit 0, `verify ok root=e7f284a62f28...`) and `git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s4/freeze.json`.

Study folder files (9, under `.dev/decide-eval/studies/owner30-s4/`): `study.json`, `arms.json`, `analysis-plan.md`, `freeze.json`, `resolved/{v0-t1b,v0-t3,panel-wonsol,panel-small3,panel-small2}.json`. Keep the three unrelated modified files (`docs/testing/release/G03-review-reflect.md`, `src/superclaude/cli/review/__init__.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`) out of the commit.

## What changed in code (all unstaged; the `decide/` tree is untracked)

- `src/superclaude/cli/review/decide/eval/data/judge-prompt.md`, line 8 only: the two sentences on `equal` and `insufficient_evidence` (frozen by this freeze).
- `tests/review/decide/eval/test_judge.py`: new prompt pin and two phrase checks (outside the frozen set).
Edit nothing under the study folder, in a frozen module or in a prompt until Task 18 ends.

## After the commit

`uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s4` (56 calls, about 77 seconds). On a fourth failure I stop and ask.
