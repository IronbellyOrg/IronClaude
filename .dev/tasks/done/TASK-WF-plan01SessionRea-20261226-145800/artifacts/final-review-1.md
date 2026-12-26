FINAL: pass
T1.AC1 met ./artifacts/t1-baseline.md:8 (40-character commit id, then the status lines at :9-21, which do not list the experiment folder)
T1.AC2 met ./artifacts/t1-test-1.md:18 (fails on import of `builders`) and ./artifacts/t1-test-2.md:8 (6 passed); my own run now gives 179 passed
T1.AC3 met .dev/eval-workspaces/exp-cost-recording/tests/test_builders.py:12-16, :19-35, :44, :52
T1.AC4 met .gitignore:171 (live `git check-ignore -v` prints `.gitignore:171:private/`)
T1.AC5 met ./artifacts/t1-baseline.md:9-21 (live `git status --short`: every path is in an allowed folder or the baseline)
T2.AC1 met ./artifacts/t2-test-1.md:18 (fails before `survey.py`) and .dev/eval-workspaces/exp-cost-recording/tests/test_survey.py:46-86 (unknown type at :63, helper id with no file at :79-80)
T2.AC2 met ./artifacts/t2-survey.md:9 (100 session files) and :11-21
T2.AC3 met ./artifacts/t2-survey.md:8-21
T2.AC4 met .dev/eval-workspaces/exp-cost-recording/tests/test_survey.py:115-122 (no `.jsonl` file exists under the experiment or package folder)
T2.AC5 met .dev/eval-workspaces/exp-cost-recording/expcost/survey.py:1
T3.AC1 met ./artifacts/t3-test-1.md:18
T3.AC2 met .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:10-29
T3.AC3 met .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:32, :38, :44, :53
T3.AC4 met .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:91-96, :115-120
T3.AC5 met .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:134-140, :143-147, :150-154
T3.AC6 met .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:157-159
T3.AC7 met .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:168-174
T4.AC1 met ./artifacts/t4-test-1.md:520 (47 failed on the missing functions) and ./artifacts/t4-test-3.md:8
T4.AC2 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:26-39
T4.AC3 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:57-60, :65 with :70-73, :77 with :84-87
T4.AC4 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:117-119
T4.AC5 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:136 with :141-144
T4.AC6 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:147-155, :158-165
T4.AC7 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:175-180
T4.AC8 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:183-187, :190-193, :196-203
T4.AC9 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:206-217, :220-231
T4.AC10 met .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:239-249
T5.AC1 met ./artifacts/t5-test-1.md:100
T5.AC2 met .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:38-42, :45-53
T5.AC3 met .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:65-70
T5.AC4 met .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:85-89, :92-96
T5.AC5 met .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:99-110 (`USAGE_FIELDS` is at .dev/eval-workspaces/exp-finding-followups/schema.py:27)
T5.AC6 met ./artifacts/t5-followups-unchanged.md:8 (I re-ran both git commands against c57711dc0; both print nothing)
T5.AC7 met .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:113-122
T6.AC1 met ./artifacts/t6-test-1.md:18
T6.AC2 met .dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:56-60, :63-66
T6.AC3 met .dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:69-81
T6.AC4 met .dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:84-86, :94-96
T6.AC5 met .dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:99-106
T6.AC6 met .dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:109-113, :116-123
T6.AC7 met .dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:126-132
T6.AC8 met .dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:135-137
T6.AC9 met .dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:140-144, :147-149
T7.AC1 met ./artifacts/t7-test-1.md:120
T7.AC2 met .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:22-25, :28-31
T7.AC3 met .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:34-39
T7.AC4 met .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:42-49
T7.AC5 met .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:52-57
T7.AC6 met .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:60-64
T7.AC7 met .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:67-70, :73-77
T7.AC8 met .dev/eval-workspaces/exp-cost-recording/tests/test_spans.py:85-89
T8.AC1 met ./artifacts/t8-test-1.md:100
T8.AC2 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:64-94
T8.AC3 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:97-106
T8.AC4 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:109-112
T8.AC5 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:115-122
T8.AC6 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:125-137, :140-148
T8.AC7 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:151-157
T8.AC8 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:160-165
T8.AC9 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:168-178
T8.AC10 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:181-190
T8.AC11 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:205-212
T8.AC12 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:88, :215-221
T8.AC13 met .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:234-241
T9.AC1 met ./artifacts/t9-test-1.md:61
T9.AC2 met .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:31-36, :39-42, :50-56
T9.AC3 met .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:59-85
T9.AC4 met .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:99-102
T9.AC5 met .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:105-109 and ./artifacts/t9-test-2.md:8
T10.AC1 met ./artifacts/t10-test-1.md:18 and .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:50-60, :63-67
T10.AC2 met .dev/eval-workspaces/exp-cost-recording/README.md:3, :9, :47, :49, :53, :85, :89, :93-105 (all ten named limits present; survey counts at :91 equal ./artifacts/t2-survey.md:8-21) and .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:90-108
T10.AC3 met ./artifacts/t10-real-package.md:12-13 (58+69895=69953, 5747493+46129495=51876988, 191172+2745097=2936269, 29031+266883=295914; my own read-only re-run printed the same five package lines)
T10.AC4 met ./artifacts/t10-real-package.md:8-13
T10.AC5 met ./artifacts/t1-baseline.md:9-21 (live `git status --short` and a search for `.jsonl` files confirm it)
T10.AC6 met .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:1
T10.AC7 met ./artifacts/t10-test-3.md:8 (my own run, cache and bytecode writing off: 179 passed; lint passes)
noted: "./artifacts/..." resolves against /home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800; every other path is relative to /home/coder/workspaces/worktrees/IronClaude/issue-1666.
noted: every entry in ./artifacts/retries/T1/notes.md:2-4, T2/notes.md:2-3, T3/notes.md:2-4, T4/notes.md:2-5, T6/notes.md:2-3, T7/notes.md:2, T8/notes.md:2-4, T9/notes.md:2-3 and T10/notes.md:2-4 answers n,n,n,n; none is an unmet criterion.
noted: all 13 saved prompts (./artifacts/retries/T1 to T10, prompt-1-1.md, plus prompt-2-1.md for T3, T4 and T10) have the task's start sha on line 1 and match the reviewer template outside the slots; the only difference is 1 or 2 extra blank lines after slot lines.
noted: the blocking lines in ./artifacts/retries/T4/review-1.md:20 and T10/review-1.md:18-20 are marked resolved at T4/review-2.md:2 and T10/review-2.md:6-7, so they are history.
noted: the two blocking lines at ./artifacts/retries/T3/review-1.md:26-27 have no saved status line, because T3 has no review-2.md. The defects are gone at the end state: .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:40-45 refuses blank lines and non-UTF-8 bytes, tested at tests/test_replies.py:99-104.
noted: T1 and T2 have no saved review file, only notes and prompt.
noted: the T5 complete line (progress.md:12) records `extras=lint:fail` (./artifacts/t5-lint-1.md:8, an import-order warning in tests/test_helpers.py). Lint is not a criterion; Task 6 fixed it and lint passes now.
noted: .dev/eval-workspaces/exp-cost-recording/README.md:91 says "writes to a task record by 1107 shell calls", but expcost/survey.py:53 counts every shell call whose command names `progress.md`, reads included. The number is an upper bound for shell writes. No criterion depends on it.
noted: the reader goes beyond the Task 4 path rule in two ways added in Task 10: it follows variables set from other variables (expcost/sessions.py:196-209) and reads files the session wrote earlier into a later shell command (expcost/sessions.py:293-317). The plan allows reader-fault fixes there; both have tests (tests/test_totals_calls.py:90-100, :267-297) and README rules (README.md:61, :63).
noted: tests/test_totals_calls.py:247 blanks `record_path` before the marker check, because the test puts the marker in a folder name; a folder name is not message text.
noted: I checked README.md:102 on the real files by counts only: for each of the four rejected packages, one session holds start lines built from a shell variable and mentions of a `q0.sh` script.
noted: the "after" entry for the second family in ./artifacts/retries/T10/probe-1-1.md:51 is empty (the search has no hits after the fix).
noted: the saved test runs add `-p no:cacheprovider` to the plan's test command, and the raw copies of t1-baseline, t2-survey and t10-real-package sit under the earlier package id 134114, as the plan's own commands name it.
noted: all 57 evidence summaries and saved prompts have a raw copy whose sha256 matches the header.
Not checked: the hand counts in the tests were not recomputed one by one beyond task 1 of the big package (I relied on the passing run); the README rule sentences at lines 55-83 were read against the code but not probed with extra cases; the survey was not re-run on real files; which exact session `realcheck` selected for each rejected package was not traced; `git diff` against each task's start sha was not run.