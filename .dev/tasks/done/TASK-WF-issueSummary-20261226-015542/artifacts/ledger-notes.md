# Notes beside the ledger (issue 919)

`progress.md` has a closed grammar and takes no free note lines, so the notes that belong beside it are kept here.

## Deviations

### Retry advisers ran on Opus

- What: 18 adviser answers were produced on Opus.
- Why they exist: they were started by the retry procedure of the implement skill after second failed reviews. That procedure names Opus for its two advisers.
- What it deviates from: line 25 of the plan says "Two large models are never put on the same job, and no helper runs on a large model".
- Can it be undone: no. The answers exist and were used to pick the approach of the later attempts.
- Status: recorded as a necessary deviation. Decided by the coordinator on 2026-12-26 (Task task_d4082c15580f, Dispatch ctx_9c731a7a20a9). This is not an owner Ruling, and no acceptance criterion is waived.
- Where the answers are: `artifacts/retries/T<n>/advice-<attempt>-a.md` and `advice-<attempt>-b.md`. The second adviser of an attempt carries a `family-fallback:` header where no model of another family could be started.
- In the delivery file: the paragraph "Step 2" of "How this list was made" now says which helpers ran on which model.

## Coordinator order after the first final review

Received on 2026-12-26 as Task task_d4082c15580f, Dispatch ctx_9c731a7a20a9, in answer to `.dev/issues/919/final-review-hold.md`: "Fix, then one final review". It is a coordinator decision, not an owner Ruling. The first final review (line `FINAL: issues` in `progress.md`, full text in `artifacts/final-review-1-raw.md`) found every acceptance criterion met and raised four issues. What was done for each:

1. Advisers on Opus: recorded above under "Deviations". No "Ruling:" line was written.
2. Line 35 of the delivery file: the sentence that no helper ran on a large model was replaced by what is true (the step 2 file-reading helpers ran on Haiku, the Task 6 readers on Sonnet, the retry advisers on Opus).
3. Codes without an explanation: FR-4 and R-51, TFEP, FR-10, R-210, R-212 and J-13, and FR-4.4 each got one short explanation where they first appear.
4. The missing place: `src/superclaude/skills/sc-git-protocol/refs/submodule.md` line 45 is now entry P-132 with a ledger row. The same mechanical search was run over the 46 command files and the 19 skill folders the Task 4 search had not covered, and its two added patterns over the 19 Task 4 folders. It found 187 lines without a ledger row. Each has a row now: 22 belong to the fourteen new entries P-132 to P-145, one each to the existing entries P-9 and P-23 (one sentence added to each), and 163 are ruled out with a reason (these are the counts after the second fix described below; the row and the sentence of P-23 and one of the 22 rows came with that second fix). Command, counts and output: section "Family search after the final review" of `artifacts/places-ledger.md`.

Review notes corrected in the delivery file with one sentence each: "from line 12 on" in "Decide today" now reads "from line 10 on"; entry P-34 now names the optional clarifying questions. The other review notes are follow-ups for the pull request text and were not changed.

## What the changes above mean for earlier records

- The `T6: complete` line of `progress.md` points to `docs/designs/decide-call-sites.md:1688` and to lines of `artifacts/t6-checks.log`. Those pointers describe the state the Task 6 reviewer saw. `artifacts/t6-checks.log` was left as it was. The run of the same checks on the changed file is `artifacts/t6-checks-final.log` (all checks pass, exit code 0), and the question for the owner now starts further down in the delivery file.
- The delivery file grew from 131 to 145 entries. The ranking table, the two coverage tables, the count in the question for the owner and `artifacts/t6-line-files.tsv` were brought in line by `artifacts/final-build.py`; the rows it added to the line table were filled in by the session that wrote the entries, from its own reading of each source line.
- The 163 "ruled out" dispositions and the group of each new entry in the ranking are this session's reading. No helper and no second reader checked them before the final review.

## Second final review and what followed

The second final review (second line `FINAL: issues` in `progress.md`, full text in `artifacts/final-review-2-raw.md`, prompt in `artifacts/final-review-2-prompt.txt`) found every acceptance criterion met and the four earlier issues resolved; it noted the Opus deviation as not blocking. It raised one new issue: `src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 222 prints a message that ends "until the owner decides what to do with it", which is a place by the list's own definition, and the ledger had ruled it out with a wrong reason.

The coordinator's order allowed one final review, so the session asked the coordinator (msg_99058bc63482) whether to fix this and review once more. The answer was an automatic one from the run (msg_b56346dae682): the coordinator had stopped without answering, "Decide it yourself and say what you chose when you report." The session chose: fix, reread the other ruled-out rows of the last search, and run one more final review. This is the session's own choice under that message, not a coordinator decision and not an owner Ruling.

What was changed:

- Entry P-145 got one sentence that quotes line 222 of `claim.md`; the ledger row of that line now reads P-145. The count stays 145.
- On the reread, one more row of the same kind was corrected: `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` line 399 prints the hint "the owner decides, run no fifth review". Entry P-23 got one sentence that quotes it, its ledger row now reads P-23, and the coverage row of `sc-implement-protocol` lists P-23.
- The other ruled-out rows were read again for wording that leaves a decision to a person (decide, wait for, until, may, can); none was changed. The review also noted, as a borderline call that does not block, that the row for the "real-run invocation" offer of the test tool (`sc-cli-eval-protocol/SKILL.md` line 216) is ruled out while entry P-130 counts a similar offer; it was left as it is and is a follow-up for the pull request text, like the note that the short forms L1 to L3 are not spelled out.
- `artifacts/t6-checks-final.log` is the rerun after these changes (all checks pass, exit code 0).

## Coordinator answer that arrived after the third final review

The coordinator's answer to msg_99058bc63482 arrived later (msg_de355ed4f6c2): "Yes. Make the fix the reviewer names", reread the other 164 ruled-out rows and write into the ledger how many were changed, "then run one more final review. This is fix cycle 2 of at most 3." It is a coordinator decision, not an owner Ruling. It orders what the session had already done on its own choice. The count asked for (1 row changed on the reread, 163 stay ruled out) was added to the section "Family search after the final review" of `artifacts/places-ledger.md` after the package was archived; nothing else in the package was changed after the archive.

## Changes after the review of pull request 1931

Ordered by the coordinator (Task task_0f21a679d7bb, Dispatch ctx_8f82b945e63f, 2026-12-26) after a review by a GLM 5.4 session found two Medium points and one Low point. It is a coordinator order, not an owner Ruling. The package was already archived; these files changed after the archive.

- The list was made at commit `999325cec71b486caba0a71ac728a7588c369e22`; the branch was then moved forward to `311c111e66124e433fe343f2abf19196cf3833e6`. `artifacts/refresh-lines.py` found the text of every cited line again and rewrote 58 of the 674 numbers (6 files, 32 document lines); no cited line had been rewritten or removed. The delivery file now names the commit its numbers hold for.
- `artifacts/changed-since.py` searched the 391 lines added in 19 files up to `b6d0f06aac1e1cf10b9a57390b69ee64c83028cd` of `integration` (output: `artifacts/changed-since-999325cec.txt`): 6 hits, of which 2 became entries P-146 and P-147 (crash recovery skill) and 4 are ruled out with reasons in the new last section of `artifacts/places-ledger.md`. The delivery file now has 147 entries; the ranking table, the coverage row of the skill and the count in the closing question were changed by hand, and `artifacts/rekey-line-table.py` moved the document-line column of `artifacts/t6-line-files.tsv`.
- The opening sentence of the delivery file no longer says "every place".
- `artifacts/t6-checks.py` got one changed line so that it finds the package in `done/`. Its rerun is `artifacts/t6-checks-after-review.log`: seven of its eight result lines pass (rows, disk, paths and lines with 678 numbers, ledger with 1,046 rows, nothing changed, only the delivery file, file text). The read-record line fails, exit code 1: the helpers' read records were made at the review commit, and 15 of the 19 changed files are longer now than the ranges the helpers reported. No helper read those files again; the added lines were covered by the search above and one session's reading. That is stated in the delivery file under step 5 and under the limits of the method.
- `artifacts/places-ledger.md` stays out of git and now has 1,700 lines, sha256 `7b843952542bb06db04d8a199191bf414483d17bee2a021ff83fffea73e63afb`. This is an exception to the rule that a package's `artifacts/` folder is staged: the owner's rule of 2026-12-23 keeps generated records over 1,000 lines out of git and lists them with their sha256 instead. The same holds for `artifacts/retries/T6/attempt-3.diff` (1,482 lines, sha256 `da578fe6d163aecbda61f8252834007b01cd9c584863047ab5c74359e6c43075`). Both files stay in the worktree until the pull request is merged. In a checkout without the ledger, `artifacts/t6-checks.py` runs its first three checks and then stops with a message that says so; checks 4 to 8 cannot be rerun there. A rerun after the commit also fails the "only the delivery file" line, because that line expects the delivery file to be an uncommitted change; the saved log was made before the commit.
- No final review of the package was run again. The reviewers of the pull request read the new commit.
