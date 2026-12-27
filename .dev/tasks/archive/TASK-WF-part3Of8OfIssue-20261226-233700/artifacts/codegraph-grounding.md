# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-26T23:36:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- graph tokens: none

## Resolved symbols

All in `.dev/eval-workspaces/exp-claim-preflight/collect.py` (read with Read after the lookup):

- `SEED = 1673` (line 30), `START_DATE = "2026-11-04"` (line 31), `MAX_WASTED_CASES = 30` (line 33), `TARGET_CASES = 60` (line 34), `PAGE_SIZE = 100` (line 37), `COMMENT_PAGES = 200` (line 40)
- `plan_texts(plan)` (line 987): the lines copied from `plan.md`
- `write_raw_hashes(raw, out)` (line 1267): `raw.sha256`, paths relative to the experiment folder
- `_find_claims(raw, cutoff)` (line 1746): the read of `issues/comments` with `since` set to the start date, page limit `COMMENT_PAGES`; an incomplete list raises an error
- `_record_collector(out)` (line 1825): the collector's own line in `raw.sha256`
- `round1(date, raw, out, plan=None)` (line 1870)
- `trial_unmerged(prs, raw)` (line 1958): needs three or more numbers, prints one line per pull request
- `group_of(case)` (line 1993) with the groups `PRESUMED_GOOD` and `TO_BE_READ` (line 1988)
- `check_counts(raw, out)` (line 2004)
- `seeded_order(cases, seed)` (line 2155): candidates sorted by T and issue number, then shuffled with the seed
- `draw(seed, out)` (line 2174)
- `main(argv=None)` (line 2236): the command list (`derive`, `round1`, `round2`, `trial-unmerged`, `check-counts`, `check-labels`, `draw`)

Other files named by the source, all present: `.dev/eval-workspaces/exp-claim-preflight/plan.md`, `.dev/eval-workspaces/exp-claim-preflight/test_collect.py`, `.dev/eval-workspaces/exp-claim-preflight/.gitignore` (one rule: `raw/`), `.dev/issues/1673/sub-issues/03-first-collection.md`, `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md`, `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`.

## Dependents

- `seeded_order`: one caller in code, `draw` (collect.py line 2174; call site read at line 2180). Tests that call it: `test_collect.py` lines 3360, 3369, 3380, 3416, 3437 and 3495. Task 1 adds a second caller and does not change `seeded_order` itself.
- `main`: the command list is extended by one command in Task 1; the existing commands and their tests stay as they are.
- `plan_texts`: called by `round1`, `round2` and `derive`. Task 2 changes `plan.md` and must leave the copied lines identical.
- `_record_collector` and `round2` (line 1921): the collector's hash in `raw.sha256` must equal the collector as it is at round 2, so the collector must not change after Task 8.

## Pre-check

Checked 2026-12-26 with codegraph (index fresh) and Read, no new readiness check.

- Every file a task names exists: `.dev/eval-workspaces/exp-claim-preflight/collect.py`, `.dev/eval-workspaces/exp-claim-preflight/plan.md`, the tests folder of the experiment, `.dev/issues/1673/sub-issues/03-first-collection.md`.
- Every named symbol resolves in `collect.py`: `seeded_order`, `draw`, `plan_texts`, `round1`, `trial_unmerged`, `check_counts`, `write_raw_hashes`, `main`, `SEED`, `COMMENT_PAGES`.
- `check-sample` does not exist yet: Task 1 adds it (expected).
- The only caller of `seeded_order` is `draw`; Task 1 names it as a dependent that must keep its output.
- The `gh` commands of Tasks 6 and 10 were not run (they read GitHub; the coordinator runs them).
- No dependent of a touched symbol is left unnamed.

Count: 10 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
