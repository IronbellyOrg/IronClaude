# Codegraph grounding

This package is the regeneration of `TASK-WF-part3Of8OfIssue-20261226-233700` in the same run; the readiness check below is the one check of that run and was not repeated.

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-26T23:36:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- graph tokens: none

## Resolved symbols

All in `.dev/eval-workspaces/exp-claim-preflight/collect.py` (read with Read or a local print after the lookup):

- `SEED = 1673` (line 30), `START_DATE = "2026-11-04"` (line 31), `MAX_WASTED_CASES = 30` (line 33), `TARGET_CASES = 60` (line 34), `PAGE_SIZE = 100` (line 37), `COMMENT_PAGES = 200` (line 40)
- `_finish` (line 205) and `read_github` (line 217): every saved read folder under `raw/` gets an `end.json` with `state` (`complete`, `failed`, `incomplete`) and `reason` (`ok`, `runner_error`, `runner_failed`, `not_json`, `missing_field`, `page_limit`)
- `load_read(raw_dir, key)` (line 269): reads a saved folder back without any call
- `last_edit_value(reply)` (line 820): the `lastEditedAt` of a saved reply, `None` when never edited
- `plan_texts(plan)` (line 987): the lines copied from `plan.md`
- `write_raw_hashes(raw, out)` (line 1267): `raw.sha256`, one line per file under `raw/` (every file, so nothing else is saved there)
- `READ_FLAGS = ("issue", "timeline", "blockers", "pr_list")` (line 1303): the values of `read_failed`
- `TRIAL_PREFIX = "trial-"` (line 1512), `saved_commits(raw, prefix, number)` (line 1547), `_read_commits` (line 1903): the trial folders `trial-pr-<N>-commits` and `trial-commit-<sha>`
- `READER_HASHES = "reader-cases.sha256"` (line 1700), written in the output folder (line 1846)
- `_find_claims(raw, cutoff)` (line 1746), `_collect_round1` (line 1771: no commit list and no file list is read in round 1), `_record_collector(out)` (line 1825), `round1(date, raw, out, plan=None)` (line 1870)
- `trial_unmerged(prs, raw)` (line 1958): needs three or more numbers, prints one line per pull request
- `group_of(case)` (line 1993) with the groups `PRESUMED_GOOD` and `TO_BE_READ` (line 1988)
- `check_counts(raw, out)` (line 2004): with a claim removed from the collection file its error says "the recounted first claims are not the claims of the collection file"; `main` returns 1 on a `CollectError` (line 2273)
- `seeded_order(cases, seed)` (line 2155), `draw(seed, out)` (line 2174), `main(argv=None)` (line 2236)

In `.dev/eval-workspaces/exp-claim-preflight/plan.md`: the status paragraph (line 15), section 5 "Freeze" (lines 220 to 224), `text_last_edited` in part 8.2 (line 331, a field of `prs.jsonl`), `commits` (line 332).

Other files named by the source, all present: `.dev/eval-workspaces/exp-claim-preflight/test_collect.py`, `.dev/eval-workspaces/exp-claim-preflight/.gitignore` (one rule: `raw/`), `.dev/issues/1673/sub-issues/03-first-collection.md`, `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md`, `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`.

## Dependents

- `seeded_order`: one caller in code, `draw` (collect.py line 2174; call site read at line 2180). Tests that call it: `test_collect.py` lines 3360, 3369, 3380, 3416, 3437 and 3495. Task 1 adds a second caller and does not change `seeded_order` itself.
- `main`: the command list is extended by one command in Task 1; the existing commands and their tests stay as they are.
- `plan_texts`: called by `round1`, `round2` and `derive`. Task 2 changes `plan.md` and must leave the copied lines identical.
- `_record_collector` and `round2` (line 1921): the collector's hash in `raw.sha256` must equal the collector as it is at round 2, so the collector must not change after Task 8.
- `write_raw_hashes`: lists every file under `raw/`, so Task 10 saves the hand-check outputs outside the repository.

## Pre-check

Checked 2026-12-27 with Read and local prints of the named lines, no new readiness check.

- Every file a task names exists: `.dev/eval-workspaces/exp-claim-preflight/collect.py`, `.dev/eval-workspaces/exp-claim-preflight/plan.md`, `.dev/eval-workspaces/exp-claim-preflight/test_collect.py`, `.dev/issues/1673/sub-issues/03-first-collection.md`, the design file.
- Every named symbol and field resolves: `seeded_order`, `draw`, `group_of`, `PRESUMED_GOOD`, `MAX_WASTED_CASES`, `plan_texts`, `check_counts`, `read_failed` with its four flags, `end.json` with `state` and `reason`, `lastEditedAt`, `text_last_edited`, `text_edited_after_t`, `reader-cases.sha256`.
- `check-sample` does not exist yet: Task 1 adds it (expected).
- The sentence Task 2 rewords is on line 15 of `plan.md`, word for word.
- The `gh` commands of Tasks 6 and 10 were not run (they read GitHub; the coordinator runs them).
- No dependent of a touched symbol is left unnamed.

Count: 10 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
