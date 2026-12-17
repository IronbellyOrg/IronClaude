# Round 2: advocate 2 (variant 2, qa card)

## Response

1. **C-003 / QA-03.** I accept Medium. `first_secret` ends in `file_has_secret`, which does `open(path, "rb")` (worktree_cleanup.py:1962, :1974), and `_sha256` does the same (:1952). Task 6 names `_sha256`, `digests_now` and `_safe_sha` for the one helper (plan :108) but not `first_secret`. The plan contradicts its own "never followed". Advocate 1's fix is right: add `first_secret` to that list. D3/D4 stay with variant 1.
2. **D5, with the new fact.** The real issue lists symlinks and `.git-embedded` in Proposed Solution step 4 and in its acceptance criteria. So Task 6 is required scope, and D5's "no spec anchor" is withdrawn. The gap is in the plan's input: source.md (:11) leaves both out, so the plan's traceability is thin. That is a Note. D5's second half is real and gets stronger. Rule 6 returns "holds another checkout" when `nested_checkouts` is set (:1767-1768), while `archive` is blocked only for rules below 6 (:3140). So `archive --as` can save nested git folders but `retire --as` very likely cannot remove them. The criterion says "saved and verified", so this is not a conflict. The retire path still ends kept. Medium, owner decision. I did not check what sets `nested_checkouts`.
3. **D1 is now worse.** "Local-only commits are saved and verified" is an acceptance criterion. `archive_worktree` returns "nothing to save" at :2304-2305 when no untracked or ignored `.dev` files exist, and `remove_worktree` saves only `if _has_dev_files` (:2495). Neither Task 7 nor Task 8 removes those exits. A worktree with only commits fails the issue's own criterion.
4. **QA-01 holds, Blocking.** I agree with advocate 1's mechanism. Task 8 restores only if the live `git diff --binary HEAD` equals the saved digest (plan :140), which is the same command twice. A staged A with a working B keeps B and drops A. Advocate 1's fix, also saving `git diff --binary --cached HEAD`, is correct.
5. **QA-06 is wording, Low.** I agree. Plan :22 says no `rm`, while Task 8 keeps `orca worktree rm` (:140). The repo's test checks the program name.
6. **C-007 / X-003.** I drop Blocking to Medium (decision). The plan's "cannot be changed in this pull request" (:171) is an untested choice. New point: Task 10 writes to `./artifacts/`, and the owner's rule is that the project-root `artifacts/` is never staged. If `./artifacts/` means the project root, the handover never reaches the pull request, and the criterion "files exist" passes while nothing ships. The path is ambiguous, so this is worth a one-line fix.

## Updated assessment

Variant 1 wins C-003 (D3/D4 Blocking, QA-03 Medium). I keep QA-01 Blocking. C-007 is Medium. My card's remaining value is QA-01, QA-02 and the QA-06 wording.

## New evidence (sycophancy check)

- **Wrongly accepted:** D2 narrowed. Advocate 1 is right that `--binary` encodes binary as base85. The decode "replace" (:584) hurts only non-UTF-8 text, and the config options (`diff.external`, textconv) remain. Both cards still call D2 Blocking without a git test. I accept "Blocking, pending `git apply --check`".
- **Wrongly dropped:** advocate 1 softens QA-02/D11 on an unverified guess that non-dumpable processes are rarely shells. That guess is not evidence. I did not re-read :1177-1189 this round. The rule-6 text "so everything is kept" (:1761) shows the fail-closed intent. I hold Blocking (decision) at 60.
- **Neither card has covered:** the secret scan runs over changed paths and patch lines (plan :93), not over the bundle, which holds committed history. Both now cite D3. A bundle of local-only commits is where a committed token would sit.

## Point table

| Point | Winner | Conf. | Evidence |
|---|---|---|---|
| C-003 | variant 1 (QA-03 Medium, D3/D4 Blocking) | 80 | :1952, :1962, :1974; plan :93, :108 |
| C-007 | neither, Medium decision | 65 | source.md:23; plan :171 |
| X-003 | advocate 1 (untested "cannot"), plus the `./artifacts/` path flaw | 60 | plan :171, :174 |
| QA-01 | variant 2, Blocking | 75 | plan :140; same command twice |
| QA-06 | advocate 1, wording Low | 75 | plan :22, :140 |
| D5 | Note on anchor (withdrawn); Medium on rule 6 vs retire | 65 | :1767-1768, :3140; issue step 4 |
