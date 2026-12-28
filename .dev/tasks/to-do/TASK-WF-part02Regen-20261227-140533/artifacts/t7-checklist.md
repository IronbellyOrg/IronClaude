# Task 7 checklist: .dev submodule with Orca worktrees, scratch copy only

## What is prepared (2026-12-28)

| Path | What it is |
|---|---|
| `/tmp/r1442-t7/t7scratch` | scratch clone with the uncommitted work of Tasks 1 to 6, `.dev` mounted as a submodule, branch `integration` |
| `/tmp/r1442-t7/dev.git` | local bare repository standing in for the `.dev` repository (57,281 tracked files, one old fixture package, 3 templates) |
| `/tmp/r1442-t7/origin.git` | local bare origin of the scratch clone, so it is "not our repo" for the cleanup script |
| `/tmp/r1442-t7/gitconfig` | git settings of the scratch run (allows local submodule fetches) |
| `/tmp/r1442-t7/build.py`, `states.py` | build script (already run) and the script that sets the three states |

Nothing went to GitHub. `.gitmodules` of the real checkout is unchanged. A real removal is not exercised on this copy: the cleanup script keeps it as "not our repo".

## Step A (coordinator): register and create three worktrees

Use the id that `repo add` prints in place of `<ID>`, and note the three paths Orca prints.

```bash
orca repo add --path /tmp/r1442-t7/t7scratch
orca worktree create --repo id:<ID> --name t7-asis --base-branch integration --no-parent --agent claude --prompt "Reply ready and stop. Run no command and write no file."
orca worktree create --repo id:<ID> --name t7-holding --base-branch integration --no-parent --agent claude --prompt "Reply ready and stop. Run no command and write no file."
orca worktree create --repo id:<ID> --name t7-unsaved --base-branch integration --no-parent --agent claude --prompt "Reply ready and stop. Run no command and write no file."
orca terminal close --worktree path:<ASIS> --all
orca terminal close --worktree path:<HOLDING> --all
orca terminal close --worktree path:<UNSAVED> --all
```

Then send the worker the three paths and the output.

## Step B (worker): set the states and run the checks that need no Orca

```bash
uv run --no-project python /tmp/r1442-t7/states.py <ASIS> <HOLDING> <UNSAVED>
```

It records for each worktree whether `.dev` is present and at which commit, writes one plain plan file into HOLDING without fetching, and in UNSAVED fetches `.dev`, makes an unpushed commit with a bulky log, an untracked plan file and an ignored file.

Then, with `S=/tmp/r1442-t7/t7scratch`:

- Plan gate, each worktree: `uv run --project $S python $S/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py gate --root <WT> --base origin/integration`. Expected: refusals in HOLDING and UNSAVED.
- Evidence guard, inside `<UNSAVED>/.dev`: `uv run --project $S superclaude evidence check --range origin/integration...HEAD --dev-root`. Expected: refusal of `tasks/t7-bulky.log`.
- Sweep, each worktree: the sweep's `.dev` read (`superclaude.cli.sweep.probes._dev_unsaved`). Also try `superclaude sweep run --root $S` and record whether it lists the scratch worktrees at all.
- `dev-archive` in `$S`: `plan .dev/tasks/done --list-out`, `clean` (dry run), then `pack --write --remove-originals --stage` and `restore --write` on `TASK-WF-t7Fixture-20260101-000000`.
- Tests in `$S`: `tests/unit/test_shadow_results_rules.py`, `tests/test_precommit_evidence_exclusions.py`, `tests/dev_archive/test_ignore_rules.py`.
- Disk size of each fetched `.dev` plus its `modules/.dev`, each measured alone.

## Step C (coordinator): listing, archive, retire

Run after step B, from the scratch clone. The two variables point the evidence repository at nothing, as a second safety. No `--apply`.

```bash
cd /tmp/r1442-t7/t7scratch
RUN_EVIDENCE_DIR=/tmp/r1442-t7/no-evidence RUN_EVIDENCE_REPO=invalid/invalid uv run --no-project python scripts/worktree_cleanup.py list
RUN_EVIDENCE_DIR=/tmp/r1442-t7/no-evidence RUN_EVIDENCE_REPO=invalid/invalid uv run --no-project python scripts/worktree_cleanup.py archive <ASIS>
RUN_EVIDENCE_DIR=/tmp/r1442-t7/no-evidence RUN_EVIDENCE_REPO=invalid/invalid uv run --no-project python scripts/worktree_cleanup.py archive <HOLDING>
RUN_EVIDENCE_DIR=/tmp/r1442-t7/no-evidence RUN_EVIDENCE_REPO=invalid/invalid uv run --no-project python scripts/worktree_cleanup.py archive <UNSAVED>
RUN_EVIDENCE_DIR=/tmp/r1442-t7/no-evidence RUN_EVIDENCE_REPO=invalid/invalid uv run --no-project python scripts/worktree_cleanup.py retire <ASIS>
RUN_EVIDENCE_DIR=/tmp/r1442-t7/no-evidence RUN_EVIDENCE_REPO=invalid/invalid uv run --no-project python scripts/worktree_cleanup.py retire <HOLDING>
RUN_EVIDENCE_DIR=/tmp/r1442-t7/no-evidence RUN_EVIDENCE_REPO=invalid/invalid uv run --no-project python scripts/worktree_cleanup.py retire <UNSAVED>
```

Expected: the listing shows "holding files" for HOLDING, "unsaved work" for UNSAVED and neither for ASIS; archive and retire say "not our repo".

## Step D (coordinator, only after the worker says the report is written)

Remove the three scratch worktrees with `orca worktree rm --worktree path:<WT>` (a refusal for a fetched submodule is expected and worth recording), then hide the scratch repository in Orca, as the decision says, and tell the owner it stays registered.
