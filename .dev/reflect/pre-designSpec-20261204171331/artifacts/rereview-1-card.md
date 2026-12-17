review: 2 of 3

## Step 1: Evidence block

### BEFORE (baseline)

```text
< slug: TASK-WF-designSpec-20261204-170618
< Edit `scripts/worktree_cleanup.py`. Add `_old_binary_hit(runner, worktree, sections) -> str | None` where each section is `(patch name, patch, binary paths)`: build `{old id: path}` from `_index_blob_ids(patch, 0)`, skip all-zero ids and deduplicate, read the ids in one `_read(runner, worktree, ["cat-file", *_CAT_FILE_TAIL], stdin)` call, iterate records with `_batch_objects`, return the path of the first record whose bytes match `_URL_CONTEXT_BYTES_RE` (tokens accepted, documentation hosts exempt), and refuse when the set of ids read differs from the set requested. Failure modes: a binary path with no complete old id refuses with `<path> could not be matched in <patch name>`; output over the cap refuses through `_read`; unreadable output or a missing object refuses with `git objects could not be read back`. In `_scan_tracked`, after the staged-binary check (3042-3045), call it over the working and staged patches and raise `_Refuse("possible secret in the HEAD version of " + hit)`. Do not change `_git_object_hit`, `_object_hit` or the existing staged reason at 3009. Tests in `tests/worktree_cleanup/test_archive.py` after the gap 1 tests (MR section 5): the red test parametrized over deleted-working, deleted-staged and modified-working (the HEAD blob of `urlbin.dat` committed and pushed through `prep`), the two controls (clean deleted binary, documentation-host binary), and the edit of `test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only` (near 1910-1920): replace `assert read == []` with one batch read of the shared HEAD blob and rename it as MR section 18 says, keeping its acceptance assertions.
```

### AFTER (candidate)

```text
> slug: TASK-WF-designSpec-20261204-175620
> Edit `scripts/worktree_cleanup.py`. Add `_old_binary_hit(runner, worktree, sections) -> str | None` where each section is `(patch name, patch, binary paths)`: build `{old id: path}` from `_index_blob_ids(patch, 0)`, skip all-zero ids and deduplicate (after that, read nothing and return None when no id remains, as `_object_hit` does, keyed on the id set that is left and not on the list of binary paths (F1)), read the ids in one `_read(runner, worktree, ["cat-file", *_CAT_FILE_TAIL], stdin)` call, iterate records with `_batch_objects`, return the path of the first record whose bytes match `_URL_CONTEXT_BYTES_RE` (tokens accepted, documentation hosts exempt), and refuse when the set of ids read differs from the set requested. Failure modes: a binary path with no complete old id refuses with `<path> could not be matched in <patch name>`; output over the cap refuses through `_read`; unreadable output or a missing object refuses with `git objects could not be read back`. In `_scan_tracked`, after the staged-binary check (3042-3045), call it over the working and staged patches and raise `_Refuse("possible secret in the HEAD version of " + hit)`. Do not change `_git_object_hit`, `_object_hit` or the existing staged reason at 3009. Tests in `tests/worktree_cleanup/test_archive.py` after the gap 1 tests (MR section 5): the red test parametrized over deleted-working, deleted-staged and modified-working (the HEAD blob of `urlbin.dat` committed and pushed through `prep`), the two controls (clean deleted binary, documentation-host binary), and the edit of `test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only` (near 1910-1920): replace `assert read == []` with one batch read of the shared HEAD blob and rename it as MR section 18 says, keeping its acceptance assertions.
> - A save with no changed binary file and a save whose only changed binary is a newly added file (old id all zeros) are both accepted without an empty cat-file read: `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` is the unchanged text-only case and a new control test "a staged new binary only is saved" is the all-zero case (F1).
```

**Role self-check:** Grep found the BEFORE lines in the baseline at lines 6 and 100, and the AFTER lines in the candidate at lines 6, 100 and 105. The supplied complete diff contains only those changes.

## Reflect Reviewer: Deviation Findings

**Reviewer persona:** Repair verification and affected-behaviour consistency  
**Grounding root:** `/home/coder/workspaces/worktrees/IronClaude/issue-1168`  
**Diff scope:** Supplied baseline-to-candidate `diff -w`  
**Timestamp:** 2026-12-04  
**Total deviations:** 0

## Verdict

**PASS. The empty-object-list defect (prior finding F1) is resolved. No new finding.**

| Status | Result |
|---|---|
| DONE | Checked the repair, its acceptance criteria, the affected reader and runner checks, and consistency with the surrounding plan. |
| NEXT | None for this re-review. Implementation and its test runs remain future work. |

## Prior blocking finding

**F1: resolved.**

- **The empty-list rule is explicit and correctly placed.** The candidate requires skipping all-zero ids, removing duplicates, and then returning `None` without reading when the remaining id set is empty. It explicitly rejects using the binary-path list as the guard. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/TASK-WF-designSpec-20261204-175620.md:100`.
- **Both requested controls are acceptance criteria.** The added bullet preserves acceptance of a text-only save and requires a new staged-new-binary-only control, without an empty object read. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/TASK-WF-designSpec-20261204-175620.md:105`.
- **The repair matches the existing reader and avoids the runner refusal.** The sibling object reader already returns before reading for an empty list. The runner rejects both missing input and an empty decoded id list. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:2957`, `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:533`, and `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:603`.

**Consistency check:** The changed rule at candidate line 100 does not exempt malformed or missing old ids: the same paragraph still requires those paths to refuse. A complete all-zero id is instead deliberately skipped. Nonempty sets still receive one batch read and retain the output-size, unreadable-object and requested-versus-read checks. The deleted/modified-binary refusals and clean-binary controls remain required at candidate lines 103-104.

The new staged-binary control does not require eliminating the existing read of the new staged object. It requires avoiding an **empty** read of old objects, so it remains consistent with the staged scanner at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:3000`.

## Deviations

| # | Category | Location | What diverged | Evidence | Severity |
|---|----------|----------|---------------|----------|----------|
| None | | | No new deviation found in the reviewed repair. | | |

## Adherence summary

- Repair requirements audited: **3**: remaining-id-set guard, text-only acceptance, staged-new-binary-only acceptance.
- Fully adherent: **3**.
- Authorized expansion: **0** | Necessary deviation: **0** | Drift: **0** | Regression: **0**.

## Follow-up candidates

No new Medium or minor findings. Prior findings F2 to F9 were not reopened or regraded.

## Coverage and limits

Read both plans, the complete supplied diff, the prior report including F1 and Recommendation R-001, the affected runner and object-reader code, and the existing text-only and binary tests in `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/worktree_cleanup/test_archive.py`.

No files were changed and no commands or tests were run. This verifies the repaired plan, not a completed implementation; supplied hashes were not independently recomputed.

## Findings block

```findings-v1
{"prior":"F1","status":"resolved"}
```