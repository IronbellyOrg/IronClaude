# Debate round 2: advocate for V2 (sonnet, refactorer)

"T" is the moment of the past claim. A "hold" is an answer of "needs a look" or "unknown". Section numbers refer to the variant named beside them.

## Response to criticisms
**From V1**

1. **V2 can pass while holding every good issue. Conceded.** V2 section 6 only reports "needs a look". Take V1's limit of one quarter of good starts, with the owner's approval of the number.
2. **V2 drops edited issues against its own rule. Conceded** in round 1. Edited text only feeds the file check, so the case stays.
3. **The force-push rule can flood the results. Conceded.** V2 section 2.5 throws away the whole file list even when commits dated before T remain. Take V1's test: the list is lost only when no such commit remains.
4. **A merged branch name closes too easily. Conceded** in round 1.
5. **The sample has no clear step, and no cap. Conceded.** V2's D3 delivers `cases.jsonl` before D4 has labelled anything, so the wasted cases cannot be known yet. The draw belongs at the end of D4: from saved data and the saved seed, at most 30 wasted cases, good starts from all claims, and every drawn claim read by both readers.
6. **V1's round 2: two collection rounds need not delay coding. Accepted in part.** The second wait can run beside the coding. It is still a second coordinator run and a second command to build, so I keep one round.

**From V3**

1. **A commit date does not show when the commit reached the branch. True, harm limited.** It feeds only holds, so it can never earn B a catch. The replay should state the limit and not demand proof of each branch head.
2. **A branch name alone does not prove cover. Disputed for open pull requests.** An open `issue-<N>` branch means somebody is probably still working on that issue. Also requiring a written mention would miss pull requests that never write the number. List every good start refused on a branch name alone. For merged pull requests I concede.
3. **Excluded edited issues and uncounted warnings. Conceded** (V1 points 1 and 2).
4. **V2 asks about earlier cover before asking what the claim delivered. Conceded** in round 1; take V1's order.
5. **Thirty checks cannot give an exact count of wasted starts. True, but an exact count is not needed.** The rule needs at least 6. A missed wasted start lowers the count, which cannot produce a false PASS, and every claim drawn into the 60 is still read twice. With V1's order, a claim whose own work merged is "good" at question 1, which matches the filter.
6. **The freeze list leaves out the test files. Conceded.** V2 section 5 must list all three.

## Updated assessment of V1 and V3
**V1** is strongest on the rules that protect the verdict: claim time, merged cover, label order, the limit on holds, the cap of 30 and the early stop. Its round 2 gave up local git, the numbers file and the lost-history "unknown", which leaves its rules close to V2's three-file shape. Its path rule remains its weak spot: it misses shortened paths and files that do not exist yet.

**V3** is better than I said. Its advocate gave up credit for warnings, the "unknown" for an issue with no named file, and the two human readers, so my claim of up to 56 human hours no longer applies to the position now defended. Its reordering test and its tests on the exact limits are the best of the three. Two faults remain: "needs a look" spends the single allowed refusal while busy shared files are not excluded, and the required proof of past branch heads may often be missing, which its own risk section admits.

## New evidence
From rereading the variants; nothing was run or measured.

- **Borrowing the hold limit makes two V2 sentences false.** Section 8 says a late-uploaded commit changes no pass number, and section 2.5 implies the same for force pushes. Once holds are limited, both can change a pass number. The merged spec should say a late upload can only make PASS harder, and that holds caused only by lost history are left out of the limit and counted beside the verdict.
- **Merge commits (raised by V1) do apply to V2.** Skipping commits with more than one parent is a cheap fix with one made-up test. It would also skip changes made while resolving a conflict, which can only remove a hold. How GitHub lists files for merge commits is not verified.

## Split points
| Point | Best approach now | Reason, and what the merged spec should say |
|---|---|---|
| C-002 (which issue paths count) | V2 | It finds shortened paths and new files, and a wrong match can only cause a hold. **Spec:** "A path counts when it contains a slash and matches a changed file that equals it or ends with a slash followed by it, after removing a trailing line number and ignoring absolute paths, `..`, wildcards and web addresses." |
| C-005 (a case whose past cannot be rebuilt) | V2 | Hard cases stay in without lost file history becoming a refusal. **Spec:** "A case leaves only when its issue or timeline cannot be read; a pull request with no commit left from before T gives 'needs a look' (not counted in the hold limit, reported beside the verdict), any other lost fact gives 'unknown', and no case is swapped for an easier one." |
| C-012 (freeze stages) | V2 | The first hash comes before any data is collected, which is the earliest protection of the three. **Spec:** "The plan's hash is recorded before collection, and a full manifest including every test file and the raw evidence hashes is committed with its own hash before the scored run and checked before and after it." |
| C-015 (repeat runs) | V3 | Moved from V2. A reordering test is the concrete test I asked for in round 1 but did not name. **Spec:** "The scored run evaluates each case once, a test shows that reordering input rows changes no answer, and the time spread is reported across the 60 cases." |
| C-016 (where the pass numbers live) | V2 | A few fixed numbers need no file of their own. **Spec:** "The pass numbers are written in `plan.md` and once as named constants in `score.py`, and V3's tests on the exact limits check them." |
| C-017 (early stop output) | V1 | Moved from V2. V1 closes all later deliverables, including the scorer that V2 would still build. **Spec:** "With fewer than 6 wasted starts, hash the plan, labels and claim list, write result files that give the counts, say whether waste was too rare or not measurable, mark unrun lines 'not measured: stopped early' (accepted by the owner in the plan), state that the full replay never ran, end in FAIL and close the later deliverables." |
| A-001 (files of pull requests closed without a merge) | V2 | Reading from GitHub avoids depending on local git holding unmerged commits; that GitHub still returns them is unverified. **Spec:** "Files come from each pull request's dated commits on GitHub, the collector is first tried on at least 3 pull requests closed without a merge, and an unreadable list is counted and gives 'needs a look', never an empty list." |

## Changed positions on other points
none
