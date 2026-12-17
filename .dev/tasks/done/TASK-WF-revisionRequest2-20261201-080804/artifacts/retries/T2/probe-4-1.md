04cc1f9432f1c4a6247abca0577efef78a6a8634
family runrule-348-credit: defect form: a clause that includes PR #968's line WORKER-CONTRACT.md:348 (the Run rule bullet of the Handoff duty of issue 949) in text described as #755's contract text, change, part or Run rule; #755's merged contract text is PR #977 (:86-:95, :97-:99) and PR #988 (:96) only
command: grep -n -F -e 'contract text of #755' -e "#755's contract" -e 'Run rule of #755' -e '(the Run rule)' -- .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md .dev/issues/761/gap-coverage-761.draft.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md
before-output (run at 2026-12-01T11:38:12Z):
A/evidence-moved.md:2292:| 689 | state | "The one scheduled thing near them is the contract text of #755 and #790, which are
A/evidence-moved.md:2293:| 704 | story mapping | "#786, #787, #792, #790 and #755 (`does not cover`: each assumes the skill 
A/evidence-moved.md:2583:| L1309 | cover items / #771 (S-60; story S-28, `E1-ryan.md:212-225` in S-27) | "...It edits `WORKE
A/evidence-moved.md:2604:| L1354 | owner decision | "...whether #771 stays ahead of the other six stories that edit `WORKER-
A/evidence-moved.md:2606:| L1357 | owner decision | "...Fired after the baseline: the "Issue pipeline duties" were rewritten
A/evidence-moved.md:2631:| L1401 | cover items / #774 part B (S-58; story S-30; `E1-ryan.md:377-391`, S-27) | "...It edits `
.dev/issues/761/gap-coverage-761.draft.md:700:**state**: `planned-unscheduled` (#782 and #785: on the board with no Iteration; the story and the `volatile` Iteration 4 plan say "Iteration 4"
coupled sites: the rows named by F5.1 (:2292 fact cell and Later task, the Later task of :2312, :2583, :2604, :2631) and every other hit above; the S-103 and S-255 to S-264 register rows if a hit is there; any feed record that repeats the credit
family duties-scope: defect form: a clause that lists PR #977 or PR #988 (the Run rule section :86-:99, line :23) among rewrites of the Issue pipeline duties (### Issue pipeline duties, lines :325-:360); the duties' new lines at pin 2 are PR #968 (:330, :334-:350) and PR #966 (:333)
command: grep -n -F -e 'the duties have new lines' -e 'pin 2 rewrites' -e 'Fired after the baseline' -- .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-moved.md .dev/issues/761/gap-coverage-761.draft.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md
before-output:
A/evidence-moved.md:2204:| 440 | re-check when | "`src/superclaude/commands/issue.md:98` to `:103` and `refs/labels.md` are 
A/evidence-moved.md:2229:| 537 | re-check when | "and `worker-brief.txt:12` (`git diff --stat 44e877319 02076ed80ce47ac078d1
A/evidence-moved.md:2274:| 634 | re-check when | "at the pin, ... `worker-brief.txt` line 17 or `WORKER-CONTRACT.md` lines 3
A/evidence-moved.md:2323:| 817 | re-check when | "a match for `result.md` appears in `src/superclaude/cli/sweep/`, `src/supe
A/evidence-moved.md:2606:| L1357 | owner decision | "...Fired after the baseline: the "Issue pipeline duties" were rewritten
A/evidence-moved.md:2658:| L1451 | owner decision | "...the contract change of PR #965 (merged after the pin, named in #950'
A/evidence-moved.md:2757:- gap-11 L1357 (owner decision): gap-11 re-check when, closing sentence: add the pin 2 rewrites (PR
A/evidence-moved.md:3033:| 1999 | re-check when | rows for #823 change. Fired after the baseline: the owner answered #774 qu
.dev/issues/761/gap-coverage-761.draft.md:451:**re-check when**: #773 gets an Iteration on the board or a story file; #722 or #698 is closed or answered; someone answers #773's questions or 
.dev/issues/761/gap-coverage-761.draft.md:548:**re-check when**: #776 gets an Iteration, a story file or an owner answer; #722 is decided or closed; #698 is reopened, or its answers of 2026-
.dev/issues/761/gap-coverage-761.draft.md:645:**re-check when**: #772 gets an answer to (a) to (d) or a pull request; #891 is reopened, or an issue takes the parts of its criteria that are n
.dev/issues/761/gap-coverage-761.draft.md:828:**re-check when**: #770 gets a chosen option, an Iteration, a story file, a pull request or a comment that answers its Open question 1; #757 ans
.dev/issues/761/gap-coverage-761.draft.md:1097:**re-check when**: #775 gets an Iteration, a story file, a pull request or an owner answer to its three questions; R37 (`requirements.md:63`) o
.dev/issues/761/gap-coverage-761.draft.md:1178:**re-check when**: #776 gets an Iteration, a story file, a pull request or an owner answer to its report-stage question; `worker-brief.txt` lin
.dev/issues/761/gap-coverage-761.draft.md:1276:**re-check when**: #772 gets an answer to (b), (c) or (d) or a pull request; #891 is reopened, or an issue takes the parts of its first criteri
.dev/issues/761/gap-coverage-761.draft.md:1368:**re-check when**: #771 gets an answer to question 1, 2 or 3, a pull request or a story change; Clay or Ryan rules on R38 (D) or the `requireme
.dev/issues/761/gap-coverage-761.draft.md:1462:**re-check when**: Ryan or Clay answers #774 part B or #716 item 3, or `E1-ryan.md:388` changes; #772 closes (the start condition of #774); `WO
.dev/issues/761/gap-coverage-761.draft.md:1916:**re-check when**: the owner answers #722 or slot S17, or Clay replies to the comment of 2026-11-24 (id 7140370845); #698 is reopened, or its a
.dev/issues/761/gap-coverage-761.draft.md:2010:**re-check when**: the owner answers #772 (d) or #774 question 4, or slot S18; #774, #772 or #823 gets a plan, a pull request or an Iteration c
A/change-feed.md:361:change | T7 | git diff -U0 44e877319 <pin> hunk lists of complete.py, cycle.py, predicates.py, launch.p
A/change-feed.md:418:change | T8 | ./artifacts/evidence-891.md lines 10 (R-4), 37 (Q4); ./artifacts/evidence-other.md line 9
A/change-feed.md:456:change | T9 | ./artifacts/evidence-698.md line 159 (T-111; R-1, R-7); ./artifacts/evidence-891.md line 
A/change-feed.md:490:change | T10 | ./artifacts/evidence-698.md line 69 (T-21; read R-7 at line 13); git diff -U0 44e877319 
A/change-feed.md:507:change | T10 | ./artifacts/evidence-891.md line 60 (E-10), ./artifacts/evidence-698.md line 110 (T-62) 
A/change-feed.md:539:change | T11 | ./artifacts/evidence-698.md line 94 (T-46); register S-63, S-241, S-243; git grep -n unc
A/change-feed.md:544:change | T11 | the gap 11 reads at the pin (S-253); register S-243, S-250 | draft line 1352 before, 135
A/change-feed.md:584:change | T12 | #901 state (S-69); git blame at the pin (S-253); #950 comment (S-248) | draft line 1446 
A/change-feed.md:648:change | T13 | gh api repos/IronbellyOrg/IronClaude/pulls/938 (GET); git diff -U0 44e877319 <pin> hunk 
A/change-feed.md:667:change | T13 | git blame of WORKER-CONTRACT.md 313, 314 and 319 at the pin; git grep -n 'command("' ove
A/change-feed.md:703:change | T14 | gh api of #774 and its comment 7301654958 and gh project item-list 2 (S-58); git diff --
coupled sites: :2605, :2606 (fact and Correct text) and :2757 of evidence-moved.md; the gap-11 and gap-12 rows that copy the sentence; any feed record that repeats it
after: family runrule-348-credit (both commands re-run at 2026-12-01T11:40:35Z; evidence-moved.md still 3220 lines; credit-lint.sh ends failures=0):
after-output runrule-348-credit:
A/evidence-moved.md:2292 (689 state: fact cell now credits #755's contract text to PR #977 and PR #988 only; PR #968 :348 in its own clause as the Handoff duty's Run rule bullet of issue 949; the Later task names PR #968 in its own clause too)
A/evidence-moved.md:2293 (704 story mapping: unchanged, true, carries no :348)
A/evidence-moved.md:2583, :2604, :2631 (same split: PR #977 and PR #988 for #755's contract change or part; PR #968 :348 in its own clause, not part of #755's text)
.dev/issues/761/gap-coverage-761.draft.md:700 (unchanged; no #968 or :348 in the line, so no wrong attribution)
also changed, not a probe hit: A/evidence-moved.md:2291 Later task and :2312 fact cell and Later task (PR #968 :348 had sat in the list of who owns #755's Run rule lines; now in its own clause)
after: runrule-348-credit changed: every clause that put PR #968 (:348) inside #755's contract text, change, part or Run rule now credits #755's merged text to PR #977 (:86-95, :97-99) and PR #988 (:96) only, and gives PR #968 (:348) its own clause as the Handoff duty's Run rule bullet of issue 949.
after: family duties-scope:
after-output duties-scope:
A/evidence-moved.md:2204, :2229, :2274, :2323, :2658, :3033 (unchanged; none lists PR #977 or PR #988 among duties rewrites; :2274 already lists PR #968 :330, :334-350 and PR #966 :333)
A/evidence-moved.md:2606 (fact cell "the duties have new lines": PR #968 :330, :334-350 and PR #966 :333 only; Correct text: the same two clauses)
A/evidence-moved.md:2757 (same Correct text as :2606)
A/evidence-moved.md:2605 (not a probe hit: duties row now lists PR #968 :330, :334-350 and PR #966 :333)
draft and change-feed hits: unchanged (draft lines 451 to 2010 and feed lines 361 to 703 are outside the files this repair may touch; they match "Fired after the baseline" in other gaps)
after: duties-scope changed: the duties' pin 2 rewrites are now only PR #968 (:330, :334-350) and PR #966 (:333), each in its own clause; PR #977 and PR #988 are dropped from every duties list because they touch the Run rule (:86-99), not the duties or line 23.
