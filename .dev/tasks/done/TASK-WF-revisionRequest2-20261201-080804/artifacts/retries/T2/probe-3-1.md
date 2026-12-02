04cc1f9432f1c4a6247abca0577efef78a6a8634
family runrule-348-credit: defect form: a clause that credits WORKER-CONTRACT.md line 348 (the Run rule bullet of the Handoff duty) or the whole Run rule block :86-:99 plus :348 to PR #977 and PR #988 together, while git blame at pin 2 gives :348 to c19649a42 (PR #968), :86-:95 and :97-:99 to 398f97689 (PR #977) and :96 to d9ada9450 (PR #988)
command: grep -n -F -e ':348' -e '#977 and #988' -e 'PR #977 and PR #988' -e 'PRs #977 and #988' -- .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md .dev/issues/761/gap-coverage-761.draft.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md
before-output (run at 2026-12-01T10:37:15Z):
A/evidence-moved.md:644:src/superclaude/core/WORKER-CONTRACT.md:348 at pin 2: - **Run rule.** The coordinator holds exactly one Run fo
A/evidence-moved.md:2216:| 454 | premise | "`Plan approval:` at `worker-brief.txt:12` (S-13) confirmed; the all-stage pin at `tests/is
A/evidence-moved.md:2291:| 685 | cover items | "#755 (S-103, Iteration 3, story file exists) asks for a Run rule in `WORKER-CONTRACT.m
A/evidence-moved.md:2292:| 689 | state | "The one scheduled thing near them is the contract text of #755 and #790, which are not the s
A/evidence-moved.md:2312:| 781 | cover items | the #755 row, role neighbour: "Iteration 3, Backlog, size M, assignee ironbelly; OPEN" 
A/evidence-moved.md:2375:- R3: lines of the contract and other files read with `git show 6cc2e8291258e25d6fce531a72137ee8a7b0002e:<pat
A/evidence-moved.md:2399:| L919 | premise | "...the named pieces are all still there and the chain has more of them, none in a map. PR
A/evidence-moved.md:2490:| L1178 | premise / G10.c2 | "...All three facts hold at the baseline: S-142 line 12 is "2. `<command with it
A/evidence-moved.md:2559:| L1274 | premise | "...prints one line, `WORKER-CONTRACT.md:23`, and outside the closeout skill folder `clos
A/evidence-moved.md:2583:| L1309 | cover items / #771 (S-60; story S-28, `E1-ryan.md:212-225` in S-27) | "...It edits `WORKER-CONTRACT
A/evidence-moved.md:2606:| L1357 | owner decision | "...Fired after the baseline: the "Issue pipeline duties" were rewritten by PR #94
A/evidence-moved.md:2631:| L1401 | cover items / #774 part B (S-58; story S-30; `E1-ryan.md:377-391`, S-27) | "...It edits `WORKER-CON
A/evidence-moved.md:2639:| L1417 | state | "...Two pull requests changed the contract after the baseline and neither grants a restart 
A/evidence-moved.md:2936:| 1761 | coverage (search block) | check; S-153) and IronClaude #755 (matching lines: "the standing coordinat
coupled sites: the table rows and fact cells of evidence-moved.md named by F3.1 (:2606, :2399, :2291, :2312, :2583, :2631) and every other hit listed above; any D2 feed record or register note (S-255 to S-265) that repeats the credit; Part 1 blame map evidence-moved.md:595 (correct)
after: (run at 2026-12-01T10:39Z; same command; line numbers unchanged, wc -l 3220; the draft and the change feed had no hit before or after)
A/evidence-moved.md:644:src/superclaude/core/WORKER-CONTRACT.md:348 at pin 2: - **Run rule.** The coordinator holds exactly one Run fo
A/evidence-moved.md:2216:| 454 | premise | "`Plan approval:` at `worker-brief.txt:12` (S-13) confirmed; the all-stage pin at `tests/is
A/evidence-moved.md:2291:| 685 | cover items | "#755 (S-103, Iteration 3, story file exists) asks for a Run rule in `WORKER-CONTRACT.m
A/evidence-moved.md:2292:| 689 | state | "The one scheduled thing near them is the contract text of #755 and #790, which are not the s
A/evidence-moved.md:2312:| 781 | cover items | the #755 row, role neighbour: "Iteration 3, Backlog, size M, assignee ironbelly; OPEN" 
A/evidence-moved.md:2375:- R3: lines of the contract and other files read with `git show 6cc2e8291258e25d6fce531a72137ee8a7b0002e:<pat
A/evidence-moved.md:2399:| L919 | premise | "...the named pieces are all still there and the chain has more of them, none in a map. PR
A/evidence-moved.md:2490:| L1178 | premise / G10.c2 | "...All three facts hold at the baseline: S-142 line 12 is "2. `<command with it
A/evidence-moved.md:2583:| L1309 | cover items / #771 (S-60; story S-28, `E1-ryan.md:212-225` in S-27) | "...It edits `WORKER-CONTRACT
A/evidence-moved.md:2604:| L1354 | owner decision | "...whether #771 stays ahead of the other six stories that edit `WORKER-CONTRACT.md`; whether #716 C16 and C18 are kept after the R38 reconcile step." | list of stories is a story quote; #755's contract part is merged at pin 2 (Run rule :86-95 and :97-99 by PR #977, :96 by PR #988, :348 by PR #968)
A/evidence-moved.md:2606:| L1357 | owner decision | "...Fired after the baseline: the "Issue pipeline duties" were rewritten by PR #94
A/evidence-moved.md:2631:| L1401 | cover items / #774 part B (S-58; story S-30; `E1-ryan.md:377-391`, S-27) | "...It edits `WORKER-CONTRACT
A/evidence-moved.md:2639:| L1417 | state | "...Two pull requests changed the contract after the baseline and neither grants a restart 
A/evidence-moved.md:2936:| 1761 | coverage (search block) | check; S-153) and IronClaude #755 (matching lines: "the standing coordinat
what changed: in evidence-moved.md lines 2291 (Later task text), 2292 (fact cell and Later task text), 2312 (fact cell and Later task text), 2399, 2559, 2583, 2604, 2606 and 2631 every clause that credited the Run rule or :348 to PR #977 and PR #988 together now credits :86-:95 and :97-:99 to PR #977, :96 to PR #988 and :348 to PR #968, each in its own clause (2559 splits :93 to PR #977 and :96 to PR #988; 2604 was found by a wider pattern, 'PRs #977, #988'). Hits left as they are: :644, :2216 (test_brief.py:348, not the contract), :2375 (heading list, no credit), :2490 (test file line), :2639 and :2936 (block :86-:99 named for #977 and #988 together with no :348 credit, true as a block). No hit still credits :348 to #977 or #988. Blame and merge SHAs re-read at pin 2: :86 :95 :97 :99 = 398f97689 (#977, merge ded6fe01f), :96 = d9ada9450 (#988, merge a84c7af6f), :348 = c19649a42 (#968, merge 54c4440c3).
