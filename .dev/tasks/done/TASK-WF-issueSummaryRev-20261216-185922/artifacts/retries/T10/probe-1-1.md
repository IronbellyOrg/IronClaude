1238c90c57741b82c5b823416201dc947e6e90fb
family: change-list-numbers-misattributed (failing review r1-1, finding F1.1)
defect form: a row or note that names the review's change-list numbers (change 1, 4, 5, 6) as asking for a design or issue edit when the review's change list does not.
search command: grep -n -E 'changes? [0-9]' .dev/issues/1385/findings-ledger.md .dev/issues/1385/progress.md .dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/t10-reads.log
before-output: see the sites below, read on 2026-12-16.
- .dev/issues/1385/findings-ledger.md:32 OG-1 "changes 1, 4, 5 and 6" (wrong: change 5 is the M6 owner question, change 6 restores the clause in SKILL.md)
- .dev/issues/1385/progress.md:35 "review changes 1 and 4" (the original note, correct; kept)
- .dev/issues/1385/progress.md:96 (my dated line) names no change numbers (correct)
- .dev/issues/1385/findings-ledger.md:33 OG-2 "The review's change 1" (correct: change 1 names issue line 24)
coupled sites: none besides the OG-1 row.

family: og1-coverage (failing review r1-1, finding F1.2)
defect form: a required passage of the task's list that the OG-1 row never names.
search command: grep -n -o -E 'relay[a-z ]*' .dev/issues/1385/findings-ledger.md
before-output: only the M8 row (line 20) and the progress note mention the relay clause; the OG-1 row does not.
coupled sites: none.
