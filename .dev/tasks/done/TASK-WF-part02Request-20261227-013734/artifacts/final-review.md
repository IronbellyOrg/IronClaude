FINAL: pass

I found no blocking defect at the end state. One process gap is below, under "Judgement call".

Paths starting `tests/`, `ftd/`, `prompts/`, `README.md` or `LEFT-OUT-RULES.md` are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`. Paths starting `artifacts/` are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/`.

**Task 1 (shared line walk and numbered display)**
- T1.AC1 met: `artifacts/t1-start.md:5,7,9` (written 01:49:32, before the first change at 01:50).
- T1.AC2 met: `ftd/difflines.py:40`, `:90-93`. The three named test files are unchanged and pass.
- T1.AC3 met: `tests/test_numbered_diff.py:54-57`.
- T1.AC4 met: `tests/test_numbered_diff.py:60-79`.
- T1.AC5 met: `tests/test_numbered_diff.py:82-85`.
- T1.AC6 met: `tests/test_numbered_diff.py:88-105`.
- T1.AC7 met: `artifacts/t1-red.md:2-3`, `artifacts/t1-green.md:2-3`.

**Task 2 (prompt copy)**
- T2.AC1 met: `tests/test_arm_a_prompt.py:18-22`, `artifacts/t2-copy.md`. I recomputed the checksum of the copy and of live lines 322 to 351; both match the plan.
- T2.AC2 met: `tests/test_arm_a_prompt.py:25-27`.
- T2.AC3 met: `tests/test_arm_a_prompt.py:36-49`.
- T2.AC4 met: `tests/test_arm_a_prompt.py:52-56`.
- T2.AC5 met: `tests/test_arm_a_prompt.py:59-67`.
- T2.AC6 met: `tests/test_arm_a_prompt.py:70-79`.
- T2.AC7 met: `tests/test_arm_a_prompt.py:82-90`.
- T2.AC8 met: `tests/test_arm_a_prompt.py:132-139`.
- T2.AC9 met: `tests/test_arm_a_prompt.py:145-153`.
- T2.AC10 met: `artifacts/t2-red.md:2`, `artifacts/t2-green.md:2`.

**Task 3 (reply reader)**
- T3.AC1 met: `tests/test_reply.py:41-45`.
- T3.AC2 met: `tests/test_reply.py:48-63`.
- T3.AC3 met: `tests/test_reply.py:30-34`, `:66-69`.
- T3.AC4 met: `tests/test_reply.py:72-77`.
- T3.AC5 met: `tests/test_reply.py:80-104`.
- T3.AC6 met: `tests/test_reply.py:107-113`.
- T3.AC7 met: `tests/test_reply.py:116-132`.
- T3.AC8 met: `tests/test_reply.py:135-150`.
- T3.AC9 met: `tests/test_reply.py:153-157`.
- T3.AC10 met: `tests/test_reply.py:160-176`.
- T3.AC11 met: `tests/test_reply.py:179-200`.
- T3.AC12 met: `tests/test_reply.py:203-215`.
- T3.AC13 met: `tests/test_reply.py:218-235`.
- T3.AC14 met: `artifacts/t3-red.md:2`, `artifacts/t3-green.md:2`.

**Task 4 (grading)**
- T4.AC1 met: `tests/test_grade.py:29-41`.
- T4.AC2 met: `tests/test_grade.py:44-48`.
- T4.AC3 met: `tests/test_grade.py:51-53`.
- T4.AC4 met: `tests/test_grade.py:56-58`.
- T4.AC5 met: `tests/test_grade.py:61-64`.
- T4.AC6 met: `tests/test_grade.py:67-76`.
- T4.AC7 met: `tests/test_grade.py:79-91`.
- T4.AC8 met: `tests/test_grade.py:94-97`.
- T4.AC9 met: `tests/test_grade.py:100-118`.
- T4.AC10 met: `tests/test_grade.py:121-125`.
- T4.AC11 met: `artifacts/t4-red.md:2`, `artifacts/t4-green.md:2`.

**Task 5 (left-out rules, README, whole-change checks)**
- T5.AC1 met: `LEFT-OUT-RULES.md:3`, `:9-33`, `:27-28`, `:38-40`, `:43-65`.
- T5.AC2 met: `README.md:12-24`.
- T5.AC3 met: `tests/test_arm_a_purity.py:23-45`.
- T5.AC4 met: `tests/test_arm_a_purity.py:48-52`.
- T5.AC5 met: `artifacts/t5-all-tests.md:2`, 563 passed.
- T5.AC6 met: `artifacts/t5-make-lint.md:2`, `artifacts/t5-make-verify-sync.md:2`, `artifacts/t5-ruff-folder.md:2`, all exit code 0.
- T5.AC7 met: `artifacts/t5-make-test.md` quotes the coordinator's answer (message `msg_dba541805178`) that the pull request's checks serve instead of the full test run. `artifacts/t5-counts.md:3` cites it.
- T5.AC8 met: `artifacts/t5-counts.md`, 1,242 changed lines, under 1,500. My own count agrees.
- T5.AC9 met: `artifacts/t5-counts.md` (scope check). I re-ran it: nothing is changed outside the allowed folders, the live rules file has the same hash, and `SPEC.md`, `DESIGN.md` and `ftd/formats.py` are unchanged.

**Judgement call: no saved failing run for Task 5**
- The plan's constraint says that in every task the tests are written first and seen to fail, and that the failing run is saved "before the code that makes them pass is written".
- Task 5 added `tests/test_arm_a_purity.py`, and I found no failing run for it in `artifacts/` or in the evidence spool.
- I graded this as a note, not blocking. Task 5 writes no code that makes those tests pass (they check modules already built and documents), and its own criteria ask for no failing run, unlike Tasks 1 to 4.
- A stricter reading would call it a broken constraint. No delivered file would change either way, and a failing run made now would not show test-first order.

**Notes entries** (under `artifacts/retries/`)
- Task 2: F1.2 and F2.1 noted.
- Task 3: F1.5, F1.6, F1.7, F3.1 and F3.2 noted. F1.4 (slow pattern) is superseded history, and its long-input test now passes.
- Task 4: F1.1 noted.
- Task 5, F3.2 of review 3-1 (README line 3 still says "part 01"): this one has a confirmed `yes` answer (false claim). The inherited limit holds: the sentence was there before the task, no criterion or constraint covers it, and no added sentence depends on it. So it is capped at note: noted.
- Task 5, F3.2 of review 3-2 (a known limit not listed): noted.
- Task 5, F2.3: superseded history.

**Checked**
- I read all 13 delivery files, the plan, the ledger and the Task 5 and Task 3 retry briefs.
- I ran the folder's tests (563 passed) and the lint check on the folder (clean).
- All 11 saved reviewer prompts carry the correct start commit and match the template outside the slots. There is no superseded-prompts folder.
- The blocking findings from earlier reviews of Tasks 2, 3 and 5 are fixed in the current files.
- No delivered file changed after the final check records were made, and no commit was made.

**Not checked**
- I did not run the full test suite, or re-run `make lint` and `make verify-sync` (I read their saved records).
- I could not check the quoted coordinator message against its source.
- I did not re-test every sentence of the known-limits list by running it.
- I did not read every attempt, advice or probe file line by line.
- I changed no file.
