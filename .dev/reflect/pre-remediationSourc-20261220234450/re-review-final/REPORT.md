review: final, outside the 4-review cap

# Final review: issue 1153 plan (stop /sc:pr-submit repair pushes to merged, closed or branch-less pull requests)

## Step 1: Evidence block

These lines come from `.dev/reflect/pre-remediationSourc-20261220234450/re-review-final/diff-w.txt` (the coordinator's whitespace-insensitive diff). Long unchanged tails are shortened with "...".

**BEFORE (baseline)**

```
< slug: TASK-WF-remediationSourc-20261221-002610
< Goal: ... pushes nothing and writes no push record; a test with a merged pull request and a deleted branch proves the halt in draft and off guard modes.
< - Branch names containing + ( ) . $ { } and | are compared by equality, a line for a different branch never matches, and the names empty, null, HEAD and None never give True even when a matching line exists
< Edit src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: ... and the head branch with ls-remote origin "refs/heads/$HEAD_BRANCH" (with git -C "$WT" in front under --worktree), using neither ... Add two tests: the whole-line classification key for the new bullet in WRITE_VERB_CLASSIFICATION of tests/skills/test_worker_contract.py (verb gh pr, ...
< - The Error Handling table of SKILL.md has a pr_not_open row naming the three causes (not OPEN, unreadable state, head branch not on origin) and the stop with nothing pushed
< Edit src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md: ... (gh pr view <N> --repo "$REPO" --json state -q .state and ls-remote origin "refs/heads/<HEAD_BRANCH>"), the helper pr_open_ok, the failure code pr_not_open preceded by the sync_concluded halted record that line 284 requires, and the local merge commit named; add a pr_not_open row ... change the wording three deltas head, parent, base ancestry at line 156 to name four deltas. Leave step 10(a) ... Add the whole-line classification key for the new state read line to WRITE_VERB_CLASSIFICATION ...
< - Step 10(d) lies between ... and its fenced block holds the two reads while the file contains none of git config, git worktree, git rebase or git stash (lines 629-645 of that test file)
< - The existing key for the step 10(a) read ... and tests/skills/test_worker_contract.py, tests/pr_submit/test_conflict_sync_protocol.py and tests/pr_submit/test_conflict_e2e.py pass
< - With a MERGED pull request and a deleted branch, ... in OFF mode run.script_calls is empty
< Append to tests/pr_submit/test_pr_open_check.py ... asserting that the new SKILL.md bullet names the first three and step 10(d) of the conflict publication reference covers the fourth, each ending in the stop terminal_halted with reason pr_not_open.
< - The replay shows the fix-reverted result ... which are the negative and positive witnesses the Pipeline Hardening block asks for
< - The consumer test fails if the new bullet stops naming the Wave 6 push, the CI repair push or the Branch B re-drive, or if step 10(d) is removed
```

**AFTER (candidate)**

```
> slug: TASK-WF-remediationSourc-20261221-003117
> Goal: ... pushes nothing and writes no push record (REQ-1153001); a test with a merged pull request and a deleted branch proves the halt in draft and off guard modes (REQ-1153002) (R2:M3).
> - Branch names containing + ( ) . $ { } and | are compared by equality, a line for a different branch never matches, and the names empty, null and HEAD and the Python value None never give True even when a matching line exists, while the string "None" is a legal branch name and is accepted (R2:M7)
> Edit src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: ... and the head branch with git ls-remote origin "refs/heads/$HEAD_BRANCH" (git -C "$WT" ls-remote origin "refs/heads/$HEAD_BRANCH" under --worktree) (R2:M4), using neither ... Add two tests: a whole-line classification key for the new bullet and for every other new line that matches the write-verb pattern (R2:M5) in WRITE_VERB_CLASSIFICATION of tests/skills/test_worker_contract.py (verb gh pr, ...
> - The Error Handling table of SKILL.md has a pr_not_open row naming the three causes (not OPEN, unreadable state, head branch not on origin) and the stop with nothing pushed (REQ-1153001, R2:M3)
> Edit src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md: ... (gh pr view <N> --repo "$REPO" --json state -q .state and git ls-remote origin "refs/heads/<HEAD_BRANCH>"; the fence holds exactly these two plain command lines, no comment and no mention of push) (R2:M4), the helper pr_open_ok, ... and the local merge commit named, and a statement that a Branch B re-drive of kind merge, sync or ci runs this open check before its push (R2:M6); add a pr_not_open row ... change the wording three deltas head, parent, base ancestry at line 156 to name four deltas: head, parent, base ancestry and, as the fourth, the open check (R2:M7). Leave step 10(a) ... Add a whole-line classification key for the new state read line and for every other new line that matches the write-verb pattern (R2:M5) to WRITE_VERB_CLASSIFICATION ...
> - Step 10(d) lies between ... and its fenced block holds exactly the two reads, gh pr view and git ls-remote, as plain command lines (R2:M4) while the file contains none of git config, git worktree, git rebase or git stash (lines 629-645 of that test file) (REQ-1153001, R2:M3)
> - The existing key for the step 10(a) read ... and tests/skills/test_worker_contract.py, tests/pr_submit/test_conflict_sync_protocol.py, tests/pr_submit/test_conflict_e2e.py and tests/pr_submit/test_pr_open_check.py (R1:R1) pass
> - tests/skills/test_worker_contract.py passes, with a key for every new line of refs/merge-guard.md that matches the write-verb pattern (R2:M5)
> - With a MERGED pull request and a deleted branch, ... in OFF mode run.script_calls is empty (REQ-1153002, R2:M3)
> Append to tests/pr_submit/test_pr_open_check.py ... step 10(d) of the conflict publication reference covers the fourth and states that a re-drive of kind merge, sync or ci runs the open check before its push (R2:M6), each ending in the stop terminal_halted with reason pr_not_open.
> - The replay shows the fix-reverted result ... asks for (REQ-1153002, R2:M3)
> - The consumer test fails if the new bullet stops naming the Wave 6 push, the CI repair push or the Branch B re-drive, or if step 10(d) is removed or stops naming the re-drive of kind merge, sync or ci (R2:M6)
> - make lint exits 0, so no new lint or type error is introduced (R2:M2)
```

## What I checked in the changed lines

- **Task 1, the "None" branch name (R2:M7).** No conflict. `_BAD_BRANCH_NAMES = ("", "null", "HEAD")` at `src/superclaude/pr_submit/fsm.py:635` does not include the string "None", so reuse of it plus the `isinstance` str check gives exactly what the new acceptance line says: the Python value None is rejected and the branch name "None" is accepted. This also matches source.md line 11.
- **Fenced command lines must start with an allowed program.** The candidate fixes a real failure. `tests/pr_submit/test_conflict_sync_protocol.py:720-746` requires the first word of every fenced command line to be one of git, gh, uv, make, jq. The baseline's `ls-remote origin ...` line would have failed it. The candidate's `git ls-remote origin ...` passes.
- **Other tests over that fence.** Each passes: the fence has no `git push`, so the one-push-form test (lines 618-624) and the one-push ceiling test (lines 754-767) still hold; `git ls-remote` matches none of the forbidden-operation patterns (lines 629-645); the `gh pr view` line keeps `--repo`, which the repo-scope test (line 596) needs.
- **Order pins.** The order test at lines 154-171 checks first occurrences of `--is-ancestor`, `The deterministic core DECIDES` and the push line. Step 10(d) goes between line 177 and line 179 of `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md` and adds none of those strings, so the order still holds.
- **Rewording line 156.** No test pins "three deltas" or "base ancestry"; the only hit for "base ancestry" in the tests is a docstring at `tests/pr_submit/test_conflict_e2e.py:310`.
- **Write-verb classification keys.** The pattern at `tests/skills/test_worker_contract.py:3242-3245` does not match `git ls-remote` or `git -C "$WT" ls-remote`, so the new SKILL.md bullet's only hit is `gh pr`, the verb the plan gives. Task 3's acceptance still forbids `git push`, `git add`, `git commit`, `git merge` and `gh api` in the bullet.
- **Task 3 acceptance still reachable.** The new bullet text contains both pinned pieces: `ls-remote origin "refs/heads/$HEAD_BRANCH"` and `git -C "$WT"`.
- **Task order (Depends on).** Every changed check can pass when its task ends: Task 4 requires `tests/pr_submit/test_pr_open_check.py` to pass and creates it, Task 7 (which depends on Task 4) appends to it; Task 5's new test line covers `refs/merge-guard.md`, which is in the audit roots and which Task 5 edits.
- **Files outside the spec.** None. Every file the changed lines touch is in source.md lines 9-22, and Task 7's lint line edits nothing.
- **Unlisted changes.** Apart from the expected slug change, every change in the diff carries a finding tag (R1:R1, R2:M2 to R2:M7). No sentence pinned by `tests/pr_submit/test_merge_guard_protocol.py` changed.

## Findings

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|---|---|---|---|---|
| F1 | Authorized expansion | Task 5 acceptance, candidate line 88 | Note: Task 5's acceptance asks for new keys in `tests/skills/test_worker_contract.py`, but Task 5's body never says to edit that file. In practice the merge-guard.md sentence names no gh or git verb, so most likely no key is needed. Related: source.md line 18 says "two new" keys, while Tasks 3 and 4 now say "every other new line", which could mean more than two in the same listed file. | candidate:82, 88; source.md:18 | LOW |
| F2 | Drift | Task 7 acceptance, candidate line 114 | Note: `make lint` runs only `lint-architecture` (the command and skill link check) and `ruff check .` (`Makefile:48-50`). It checks no types, so "so no new lint or type error is introduced" claims more than the check proves. It is also a check over the whole repo, not over new errors. I could not confirm the base is lint-clean today. | Makefile:48-50; source.md:33 | LOW |
| F3 | Drift | Task 4 body, candidate line 70 | Note: Task 3's bullet covers "the Branch B crash re-drive" of any kind. Task 4 now says step 10(d) also runs for re-drives of kind merge, sync or ci. Both texts stop with pr_not_open and push nothing, so the outcome agrees. But neither says which check owns a merge or sync re-drive, and only the step 10(d) path writes the `sync_concluded` halted record first. This overlap already existed in the baseline through Task 3's bullet. | candidate:56, 70; conflict-mechanical.md:270-276, 284 | LOW |

No blocking or Medium finding is open. No Medium finding was rejected or left open by the reviser.

## Follow-up candidates

- Say which check runs first for a Branch B re-drive of kind merge or sync: the SKILL.md bullet or step 10(d). The cycle should get its `sync_concluded` halted record exactly once (`src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:276`).
- Confirm that `make lint` passes on the current base before Task 7 is judged against it. Name a type check if the spec's "type errors" wording is meant literally.

## Self-check

- All 14 tagged changed lines are in the candidate plan, including the new slug (Grep count 14).
- The 12 distinctive BEFORE fragments are all in the baseline plan (Grep count 12).
- Three BEFORE-only fragments are absent from the candidate (Grep count 0); roles are not swapped.
- Every anchor in the findings block is copied from the candidate.

## Coverage

- Read in full: the diff, the candidate plan, source.md, and the revision log.
- Spot-checked against live files: fsm.py lines 634-668; conflict-mechanical.md lines 145-314; the test files whose checks the changed lines touch (`test_conflict_sync_protocol.py`, `test_static_grep.py` lines 60-147, `test_merge_guard_protocol.py` lines 80-178, `test_worker_contract.py`, `test_conflict_e2e.py`); and the Makefile lint target.
- Not done: the prior reports were read for context only, through the revision log, and not graded. No tests were run and the current lint state was not confirmed.

scoped PASS: changed lines + dependencies; 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "tests/skills/test_worker_contract.py passes, with a key for every new line of refs/merge-guard.md that matches the write-verb pattern (R2:M5)", "refs": ["candidate:82", "candidate:88", "source.md:18"], "claim": "Task 5's acceptance requires new classification keys in tests/skills/test_worker_contract.py while Task 5's body never says to edit that file, and 'every other new line' may exceed the 'two new keys' the spec describes."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "make lint exits 0, so no new lint or type error is introduced (R2:M2)", "refs": ["Makefile:48-50", "source.md:33"], "claim": "make lint runs only the architecture check and ruff over the whole repo, so it proves no absence of type errors and would fail on any lint error already on the base."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a statement that a Branch B re-drive of kind merge, sync or ci runs this open check before its push (R2:M6)", "refs": ["candidate:56", "conflict-mechanical.md:276", "conflict-mechanical.md:284"], "claim": "Both the SKILL.md bullet and step 10(d) now claim the merge or sync re-drive without saying which runs first, so whether the sync_concluded halted record is written before terminal_halted is left unstated."}
```
