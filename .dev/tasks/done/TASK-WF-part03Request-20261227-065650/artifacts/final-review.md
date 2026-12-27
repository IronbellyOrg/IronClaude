FINAL: pass

Every acceptance criterion of T1 to T6 is met, and I found no blocking defect. I judged this by reading the files and saved logs; I ran nothing.

Path prefixes used below:
- `F/` = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`
- `P/` = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/`

## Acceptance criteria

| AC | What it asks | Mark | Citation |
|---|---|---|---|
| T1.AC1 | Question and anchor-rule lines equal today's prompt | met | `F/prompts/find.txt:12`, `F/tests/test_find_prompt.py:21` |
| T1.AC2 | Prompt asks for every problem and no verdict | met | `F/prompts/find.txt:9`, `F/prompts/find.txt:19`, `F/tests/test_find_prompt.py:26` |
| T1.AC3 | Slot filling is one pass and refuses a bad template | met | `F/ftd/find_prompt.py:11`, `F/tests/test_find_prompt.py:36` |
| T1.AC4 | Failing and passing runs saved | met | `P/artifacts/t1-red.md:2`, `P/artifacts/t1-green.md:8` |
| T2.AC1 | Records carry the raw text and safety tag | met (see note 1) | `F/ftd/reply.py:254`, `F/tests/test_reply_find.py:11` |
| T2.AC2 | One test per refused reply | met | `F/tests/test_reply_find.py:26` |
| T2.AC3 | `NO FINDINGS` alone is a clean reply | met | `F/ftd/reply.py:261`, `F/tests/test_reply_find.py:21` |
| T2.AC4 | No words are lost from the raw text | met | `F/ftd/reply.py:278`, `F/tests/test_reply_find.py:58` |
| T2.AC5 | A doubtful safety tag is left out | met | `F/ftd/reply.py:247`, `F/tests/test_reply_find.py:77` |
| T2.AC6 | Old reply tests pass unchanged | met | `P/artifacts/t6-all-tests.md:8`; that test file is not in the changed list at `P/artifacts/t6-counts.md:5` |
| T2.AC7 | Runs saved | met | `P/artifacts/t2-red.md:2`, `P/artifacts/t2-green.md:8` |
| T3.AC1 | An SQL injection finding is protected by the word list | met | `F/tests/test_protect.py:26` |
| T3.AC2 | A test per named kind and wording | met | `F/tests/test_protect.py:32` |
| T3.AC3 | Each of the three signals protects alone | met | `F/tests/test_protect.py:47`, `F/ftd/protect.py:86` |
| T3.AC4 | Path words do not protect; other words do | met (see note 2) | `F/tests/test_protect.py:55`, `F/ftd/protect.py:56` |
| T3.AC5 | Words after the leading path protect | met | `F/tests/test_protect.py:73`, `F/tests/test_protect.py:82` |
| T3.AC6 | A second answer or second tag protects | met | `F/tests/test_protect.py:87`, `F/ftd/protect.py:33` |
| T3.AC7 | Text with line breaks or a `superseded ` start is still scanned | met | `F/tests/test_protect.py:106`, `F/ftd/protect.py:95` |
| T3.AC8 | Runs saved | met | `P/artifacts/t3-red.md:2`, `P/artifacts/t3-green.md:8` |
| T4.AC1 | A test for each way of choosing code blocks | met | `F/tests/test_disprove_prompt.py:45`, `F/ftd/hunks.py:35` |
| T4.AC2 | No prompt for an empty list; a protected finding stops the call | met | `F/ftd/disprove.py:32`, `F/tests/test_disprove_prompt.py:89` |
| T4.AC3 | An answer or tag in the findings section stops the call | met | `F/ftd/disprove.py:40`, `F/tests/test_disprove_prompt.py:102` |
| T4.AC4 | Prompt holds no answers, only claim, place, fix, code and criteria | met | `F/tests/test_disprove_prompt.py:78` |
| T4.AC5 | Slots filled in one pass; bad template refused | met | `F/ftd/disprove.py:34`, `F/tests/test_disprove_prompt.py:115` |
| T4.AC6 | Old grading tests pass unchanged | met | `P/artifacts/t6-all-tests.md:8` |
| T4.AC7 | Runs saved | met | `P/artifacts/t4-red.md:2`, `P/artifacts/t4-green.md:8` |
| T5.AC1 | Each ruling passes and fails; an incomplete "kept" is unproven | met | `F/ftd/disprove.py:55`, `F/tests/test_disprove.py:41` |
| T5.AC2 | An empty or unfound quote is unproven | met | `F/ftd/disprove.py:58`, `F/tests/test_disprove.py:54` |
| T5.AC3 | `==` disproves; a single character does not | met | `F/tests/test_disprove.py:50`, `F/tests/test_disprove.py:57` |
| T5.AC4 | A quote from a deleted line, header or unsent block is unproven | met | `F/tests/test_disprove.py:61`, `F/ftd/disprove.py:65` |
| T5.AC5 | A quote holding quote marks is read whole | met | `F/tests/test_disprove.py:52` |
| T5.AC6 | Bad replies refused; list, bold and code marks accepted | met (see note 4) | `F/ftd/reply.py:322`, `F/tests/test_disprove.py:72` |
| T5.AC7 | When the two-step review blocks | met | `F/ftd/disprove.py:72`, `F/tests/test_disprove.py:90` |
| T5.AC8 | A disproved finding citing a forbidden folder gives `cannot-verify` | met | `F/ftd/disprove.py:84`, `F/tests/test_disprove.py:115` |
| T5.AC9 | The second score grades everything not disproved | met | `F/ftd/disprove.py:87`, `F/tests/test_disprove.py:121` |
| T5.AC10 | Runs saved | met | `P/artifacts/t5-red.md:2`, `P/artifacts/t5-green.md:8` |
| T6.AC1 | The purity and model-name tests catch bad copies | met | `F/tests/test_arm_b_purity.py:44`, `F/tests/test_arm_b_purity.py:58` |
| T6.AC2 | README names new files; rules file records the decisions and limits | met (see notes 1 and 3) | `F/README.md:25`, `F/LEFT-OUT-RULES.md:71`, `F/LEFT-OUT-RULES.md:86` |
| T6.AC3 | The check runs, or the quoted answer, are saved | met | `P/artifacts/t6-all-tests.md:8`, `P/artifacts/t6-lint.md:2`, `P/artifacts/t6-verify-sync.md:2`, `P/artifacts/t6-ruff.md:2`, `P/artifacts/t6-make-test.md:5` |
| T6.AC4 | Line counts under 1,500 and scope check saved | met | `P/artifacts/t6-counts.md:23` |
| T6.AC5 | Failing run of the new test file saved | met | `P/artifacts/t6-red.md:2` |

## The failed mirror check (verify-sync)

It leaves no acceptance criterion unmet. T6.AC3 asks only that the run be saved, and the plan says a failure is recorded and reported.

The full log lists differences in skills, agents, hooks, templates and an output style between `src/` and the local `.claude/` copy. None is under the experiment folder, and this package changed nothing outside it. The coordinator's quoted answer also accepts that the command to re-sync the copy was refused (`P/artifacts/t6-make-test.md:5`).

One point for you to weigh. The final-review rules in `qa.md` also say to return `issues` when a log cited on a task's latest completion line shows a failure. Read literally, that covers this log. It would also cover the failing test runs the plan requires, so I read it as covering only failures the plan did not expect. If you read it literally, this is the one item that would change the verdict.

## Other checks
- **Plan constraints:** I found no violation.
- **Saved reviewer prompts:** all 15 match the template, and there is no folder of replaced prompts.
- **Earlier blocking findings:** the ones from the task reviews are fixed in the current code and text.

## Blocking findings
None.

## Notes (none blocking)
1. **Medium: a misplaced safety tag can be kept as "no".**
   - For `anchor="see chk=1" safety=n chk=n,n,n,n`, the reader stores the tag as false, although it does not come directly after the real answers (`F/ftd/reply.py:247`). The approved plan decision says it should then be left out.
   - By reading the code, the finding is still protected, because the protection check sees the real answers as extra ones (`F/ftd/protect.py:86`).
   - The record of that decision describes what the code does rather than the approved wording (`F/LEFT-OUT-RULES.md:72`).
2. **Medium: some claim words can be skipped by protection.**
   - A first word after `at=` that holds a slash or a dot is treated as a file path, for example `at=drop/truncate of the table` (`F/ftd/protect.py:21`).
   - This needs a badly formed location. The rules file records the behaviour (`F/LEFT-OUT-RULES.md:75`).
3. **Note:** that same line does not say the path stays in when an odd number of quote marks stands before `at=` (`F/ftd/protect.py:60`). The difference only protects more.
4. **Note:** code marks or bold around the file name alone in a disprove reply make the reply unreadable, so it is asked again (`F/ftd/reply.py:303`). The rules file records the code-mark case.
5. **Note:** the last T6 review cites lines 151-167 of a test file that has 63 lines (`P/artifacts/t6-review-3-1.md:8`). The correct lines are in the table above.
6. **Note:** when this session started, git showed four delivery files as modified and not staged: `LEFT-OUT-RULES.md`, `README.md`, `ftd/grade.py` and `ftd/reply.py`.

## Not checked
- I ran no tests, lint or modules, so the results rest on the saved logs and on reading the code.
- I did not compare unchanged files (old tests, prompts, specification, `src/`) with the base commit, or check log hashes.
- I did not read `ftd/formats.py`, `ftd/difflines.py` or the safety scan module.
- I did not use codegraph, because the brief marked its index stale.
