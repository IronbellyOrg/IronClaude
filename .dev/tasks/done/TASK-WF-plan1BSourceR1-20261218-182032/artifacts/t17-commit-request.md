# Task 17 fix pass: commit request (for the coordinator; the implementer holds no commit grant)

Freeze root prefix: `45cdf3babd18...` (study `owner30-s2`, supersedes `owner30-s1`). Details: `study2-freeze.md`; guards and exit codes: `t17-fix-freeze.log`.
The study folder and `.dev/tasks` are already staged (`git add .dev/tasks .dev/decide-eval/studies/owner30-s2` was run; leak-guard exit 0 and verify exit 0 on that staged state). Nothing is committed.

Run from `/home/coder/workspaces/worktrees/IronClaude/issue-917`, on the feature branch:

```bash
git add .dev/tasks .dev/decide-eval/studies/owner30-s2
git commit -m "chore(decide-eval): freeze study owner30-s2 hash-only manifest, supersedes owner30-s1 (Refs #917)

Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

Then, after the commit:

```bash
uv run superclaude review decide eval verify --study .dev/decide-eval/studies/owner30-s2 --require-committed
git log -1 --format=%cI -- .dev/decide-eval/studies/owner30-s2/freeze.json
```

Expected: verify exits 0 (`verify ok root=45cdf3babd18...`); the log time is earlier than the first scored call (none exists; the calibration calls are not scored calls). Append both outputs and exit codes to a commit-time log (for example `artifacts/t17-committed.md`) and stage `.dev/tasks` again.

Files of the study folder to be committed (repo-relative, 9 files):

- `.dev/decide-eval/studies/owner30-s2/study.json`
- `.dev/decide-eval/studies/owner30-s2/arms.json`
- `.dev/decide-eval/studies/owner30-s2/analysis-plan.md`
- `.dev/decide-eval/studies/owner30-s2/freeze.json`
- `.dev/decide-eval/studies/owner30-s2/resolved/v0-t1b.json`
- `.dev/decide-eval/studies/owner30-s2/resolved/v0-t3.json`
- `.dev/decide-eval/studies/owner30-s2/resolved/panel-wonsol.json`
- `.dev/decide-eval/studies/owner30-s2/resolved/panel-small3.json`
- `.dev/decide-eval/studies/owner30-s2/resolved/panel-small2.json`

Also staged under `.dev/tasks` (the plan package and its artifacts, as always).

## What the new freeze hashes (code and tests are NOT in this commit, all unstaged)

The freeze hashes the private `frozen/` copies made from the working tree at freeze time, so these changes are part of the study 2 freeze and must stay as they are until Task 18 ends:

- `src/superclaude/cli/review/decide/eval/judge.py` (the `parse_reply` fix; the judge prompt `data/judge-prompt.md` is not edited) and `src/superclaude/cli/review/decide/eval/leak.py` (guard scans every `probes*` folder) are in the frozen scorer closure.
- `src/superclaude/cli/review/decide/eval/freeze.py` (`probes_folder`, the `probes_dir` study field), `runner.py` (`calibrate_main` folder), `probes.py` (`--folder`) are launchers or tools: not frozen, but `eval verify` reports a changed launcher digest of `runner.py` as an environment change (never a gate).
- Tests changed: `tests/review/decide/eval/test_judge.py`, `test_runner_judge.py`, `test_freeze.py`, `test_leak.py`, `test_probes.py`.
- The untracked tree `src/superclaude/cli/review/decide/` (and `tests/review/decide/`) is where the code lives; the three unrelated modified files (`docs/testing/release/G03-review-reflect.md`, `src/superclaude/cli/review/__init__.py`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`) were not touched by this pass and must not go into this commit.
- Edit nothing under `.dev/decide-eval/studies/owner30-s2/`, in a frozen scorer module or in a prompt before the rerun of the calibration (an edit means a new freeze).

## After the commit: rerun the calibration (coordinator's order, not done here)

```bash
uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s2
```

No `--probes-dir` is needed (`study.json` names `probes-owner30-s2`). The private root of study 2 has no `calibration.json` and no `calibration/` folder, so nothing has to be moved aside. Study 1 (`owner30-s1`) stays as the superseded record (`study1-superseded.md`).
