# Tier 1 observation (issue 1120)

Captured 2026-12-03T07:59Z, run: `bash /tmp/ic1120/repro.sh` (same git commands as `branch-landed.sh` `files_held`/`files_merged`/`same_sets`, scratch repos under /tmp/ic1120, no gh). Failing arm = this local run. Exit status 0.

## Captured output spans

```text
CASE A rebase merge, PR = add tmp.txt, edit keep.txt, delete tmp.txt (3 commits, base moved)
K=1 differs  held: keep.txt   merged: tmp.txt
K=3 differs  held: keep.txt   merged: keep.txt tmp.txt     <- correct rebase rejected (defect 1b)
CASE B squash merge that lost b.txt (truth differs); earlier base commit touched b.txt; PR had 2 commits
K=1 differs  held: b.txt keep.txt   merged: keep.txt
K=2 same                                                    <- false same (defect 1a)
CASE C two-parent merge commit (parents: 2) that dropped e.txt (truth differs); earlier base commit touched e.txt
K=1 differs  held: e.txt keep.txt   merged: keep.txt
K=2 same                                                    <- false same (defect 1a)
```

## Reading

- `branch-landed.sh:190-198` retries `same_sets "$ncommits"` whenever `ncommits > 1`, for every merge kind. With K=N, `files_merged` (lines 156-162) unions `merge~i^1 -> merge~i` for i<N, walking first-parent history. For a squash or a two-parent merge those are unrelated base commits, so their files can cover a file the merge lost: false `same`.
- For a true rebase merge the union of per-commit changes includes a file added then deleted inside the PR, while `files_held` (net three-dot diff, line 151) excludes it: false `differs`.
- Defect 2 (`settle.sh:387`): `[[ "$at" > "$MARK_AT" ]]` is strict, so a `reopened` event stamped in the same second as the marker comment is ignored. Not run live (needs gh); read from source, to be witnessed by a regression with an equal timestamp.

## Behaviour definitions

None load-bearing: every claim above was observed in this run.
