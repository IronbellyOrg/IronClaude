# Task 9: results of the checks

All commands were run from the repository root on 2026-12-26, after the last edit of `.dev/eval-workspaces/exp-claim-preflight/plan.md`. The package is `.dev/tasks/to-do/TASK-WF-amendTheFrozenPl-20261226-223033`.

## Check 1: the fingerprint file

`artifacts/plan.sha256` holds one line, the output of `sha256sum .dev/eval-workspaces/exp-claim-preflight/plan.md`:

```text
4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164  .dev/eval-workspaces/exp-claim-preflight/plan.md
```

## Check 2: the fingerprint check answers OK for the plan

Command: `sha256sum -c .dev/tasks/to-do/TASK-WF-amendTheFrozenPl-20261226-223033/artifacts/plan.sha256`

```text
.dev/eval-workspaces/exp-claim-preflight/plan.md: OK
```

Exit code 0.

## Check 3: it answers FAILED for a copy with one character changed

A copy of the plan was written to a temporary folder with the first letter of its title changed from `A` to `a` (one byte differs). A copy of the fingerprint line that names this copy was checked with `sha256sum -c`:

```text
<temporary folder>/plan.md: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

Exit code 1. The temporary folder was removed afterwards.

## Check 4: the collector reads the same fixed text from the amended plan

`collect.plan_texts` was called on the amended plan and on the text of `git show HEAD:.dev/eval-workspaces/exp-claim-preflight/plan.md` saved to a temporary file. Both results are equal:

```text
plan_texts equal: True | rule chars 442 | labels 12 | form 8
```

## Check 5: the tests of the folder

Command: `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q -p no:cacheprovider`. Result: `343 passed`. The summary of this run is `artifacts/t9-test-1.md`.

## Check 6: only the plan changed

`git status --short`, without the untracked lines and without the lines under `.dev/tasks`:

```text
 M .dev/eval-workspaces/exp-claim-preflight/plan.md
```

`git diff --stat`:

```text
 .dev/eval-workspaces/exp-claim-preflight/plan.md | 36 +++++++++++++++++-------
 1 file changed, 26 insertions(+), 10 deletions(-)
```

Neither `collect.py` nor `test_collect.py` is named.

## Check 7: the change list and the plan agree

`artifacts/change-list.md` lists changes 1 to 12 in the same order and with the same plan-faults entries as the twelve parts of the "Plan changes" entry of 2026-12-26 in the plan (lines 28 to 40), and the same comment list figure (line 42).
