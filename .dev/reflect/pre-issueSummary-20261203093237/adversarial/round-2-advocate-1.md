# Round 2: advocate 1 (variant 1, analyzer card)

## Response

1. **QA-03 is a functional defect, not a leak.** `first_secret` calls `file_has_secret`, which runs `open(path, "rb")` (worktree_cleanup.py:1962, :1974), and `_sha256` does the same (:1952). Only the link text is stored, so nothing leaks. But Task 6 promises the link is "never followed" (plan :108) and names only `_sha256`/`digests_now`/`_safe_sha` for the new helper, not `first_secret`. So the plan contradicts itself: a FIFO target can hang the save, and a dangling link fails it. Grade Medium. Fix: add `first_secret` to Task 6's helper list. The link text itself is never scanned.
2. **D5 anchor: I could not confirm it.** Plan Task 6 (:104-117) quotes no issue text. A grep of `source.md` and `.dev/issues/881/` for symlink, nested and "Proposed Solution" finds nothing. I did not read GitHub. If the issue's step 4 does list them, D5 becomes a traceability Note: cite the step. Its second half still stands. Rule 6 keeps any worktree that has nested checkouts (:1767-1768), so `retire --as` cannot reach the `.git-embedded` save.
3. **QA-01 holds.** `git diff HEAD` compares the HEAD tree with the working files, and the index is not part of that comparison. Staged A with working file equal to HEAD gives an empty diff for that path. Staged A with working B saves only B. The Task 8 guard compares the same command, so it passes. What I could not verify: (a) where `save_unshared_work` gets its "tracked changed paths" (plan :93 does not say); if they come from `git diff`, the staged-only path is not restored, and `git worktree remove` without force probably refuses a dirty index (not run); (b) that refusal itself. The staged-and-different case loses A on any reading, which breaks the Goal's "refuses whenever something would be lost" (plan :15). It stays Blocking (safety). Fix: also save `git diff --binary --cached HEAD`, or refuse when the index and the working file differ.
4. **QA-06 should be a wording fix.** Plan :22 and Task 8's log test (:142) say "no `rm`". The repo checks only the program name (test_safety.py:83-85) and allows `orca worktree rm` with exactly five arguments (:91, :123). Reword both lines to "no `rm` program; reuse `forbidden()` from test_safety.py". This is a Low priority.

## Updated assessment

C-007/X-003 is **Medium (decision)**. source.md:23 is a cheatsheet row, and the request (:11) does not list it. The plan's own claim that it "cannot be changed in this pull request" (:171) is a scope choice that has not been checked. Its only tracking is a note in the PR body. The owner should confirm that a separate run-evidence issue is the follow-up.

## New evidence (findings we both wrongly accept)

- **D2's mechanism is narrower than both cards say.** `--binary` encodes binary files as base85 ASCII, so the decode with "replace" (:584) only damages non-UTF-8 text files. Config such as `diff.external`, textconv, `color.diff`, `noprefix` and `mnemonicPrefix` still alter the output; only the env var is removed (:562). It stays Blocking because the guard confirms itself. The fix is a `git apply --check` of the saved patch.
- **QA-02/D11 may be overgraded.** source.md:11 explicitly asks to ignore an unreadable entry outside the worktree. Only the test used is open. Own-user entries whose cwd cannot be read are usually non-dumpable processes, which are rarely shells (not verified).

## Point table

| Point | Winner | Conf. | Evidence |
|---|---|---|---|
| C-003 | variant 1 (D3/D4 Blocking; QA-03 Medium; D5 Note if the issue anchor exists) | 75 | :1952, :1962, :1974; plan :108; :1767 |
| C-007 | variant 2 on existence, Medium | 65 | source.md:23 vs :11; plan :171 |
| X-003 | neither on Blocking; owner decision | 65 | plan :171 untested "cannot" |
| QA-01 | variant 2, Blocking | 70 | git diff HEAD ignores the index; plan :140, :15 |
| QA-06 | variant 2 as wording Low | 75 | test_safety.py:84, :91, :123; plan :22, :142 |
