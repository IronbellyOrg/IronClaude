Task 3 first review (spec compliance) of the reviewer-reply reader, issue 1671 (the review experiment), part 02. All 14 criteria are met. Three findings have a "yes" answer and four do not. There are no earlier findings, so there are no status lines. This is returned here because a launch-level hook blocked my message to `team-lead`.

Repository root for the paths below: `/home/coder/workspaces/worktrees/IronClaude/issue-1671`

T3.AC1 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:41-45
T3.AC2 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:48-63
T3.AC3 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:66-69
T3.AC4 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:72-77
T3.AC5 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:80-102
T3.AC6 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:105-111
T3.AC7 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:114-130
T3.AC8 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:133-148
T3.AC9 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:151-155
T3.AC10 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:158-170
T3.AC11 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:173-188
T3.AC12 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:191-203
T3.AC13 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py:206-222
T3.AC14 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t3-red.md:2-3; T3.AC14@.dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t3-green.md:2-8

F1.1 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:24 anchor="Any run of `*`, `_` and backticks between the criterion id and that separator, directly after the separator, and directly before and directly after the word is skipped" chk=n,n,n,y family=underscore-marks fix=let underscores follow met or unmet (for example end the pattern with (?![A-Za-z0-9]|_+[A-Za-z0-9])) and add test rows for __met__ and __unmet__: The end check of the mark pattern rejects an underscore right after the word, so underscore bold is not read. Run today: "AC2: __met__ a.py:4" gives no-mark. "AC1: met a.py:1" then "AC2: __unmet__ b.py:2 F1.1" on the next line returns no error and only the AC1 mark, so the unmet mark vanishes silently. On one line with a semicolon, the unmet mark's citation and finding id move onto the met AC1 mark.

F1.2 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:21 anchor="Its finding ids are every finding id in the rest of the joined mark and in its continuation lines" chk=n,n,n,y family=underscore-marks fix=stop counting an underscore as a word character before a finding id (look-behind (?<![A-Za-z0-9])) and add a test row: The finding-id pattern skips an id written in underscore bold. Run today: "AC1: unmet a.py:1 __F1.1__" with a finding line F1.1 gives unmet-no-finding. The line "## __F1.1__ chk=y,n,n,n" returns no error and no finding, although the plan says such a heading line gives finding-no-answers, so a finding is lost silently.

F1.3 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:5 anchor=.dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/TASK-WF-part02Request-20261227-013734.md:154 chk=n,y,n,n family=docstring-pointer fix=drop the claim that the accepted differences are listed in that file, or name them in this docstring and keep the pointer for the limits only: The module docstring says the accepted differences and the limits are listed in LEFT-OUT-RULES.md (the list of left-out review rules). That file does not exist yet (Task 5 writes it), and the content Task 5 requires includes the reader's known limits but no list of accepted differences.

Follow-up candidates (all four answers no, not blocking):

F1.4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:24 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:24 chk=n,n,n,n family=slow-regex fix=never place two runs of marks next to each other without a required separator, for example _RUN(?:\s*[:=-]_RUN(?:\s+_RUN)?|\s+_RUN): Time grows with the square of the length for "AC1:" followed by many "*". Measured: 10,000 stars 1.1 s, 20,000 4.3 s, 40,000 17.9 s. By extrapolation one million takes about 3 hours. It still returns and raises nothing, and the required million-character test uses a line of "x".

F1.5 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:133 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:146 chk=n,n,n,n family=key-in-text fix=record it as a known limit, or ask the planner whether keys may be read after the closing colon: A key name in the free text after the colon is read as a key. Run today: "fix=f: No covers= value was written" gives fix "f: No", covers "value was written" and empty text. The plan's key rule allows this reading, but its known limits name only a look-alike inside a value.

F1.6 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:102 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:102 chk=n,n,n,n family=bold-line fix=record it as a known limit, or accept ** after a closing quote at the end of the line: A whole finding line in bold with a quoted anchor that holds a colon and a space is cut. Run today with anchor="a: b", the finding's text comes out as b"**.

F1.7 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:26 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:26 chk=n,n,n,n family=code-path-citation fix=record it as a known limit: A citation with code marks around the path only, "`src/a.py`:12", is not read, so the reply gives mark-no-citation. This follows the plan's citation rule.

| Status | Result |
|---|---|
| DONE | Reviewed both new files against all 14 criteria. The folder's tests pass (512, the same count as the saved passing run). Findings 1.1, 1.2 and 1.4 to 1.7 were reproduced by running the reader. |
| NEXT | The orchestrator works out the verdict from the answers above. |

Not checked: lint (Task 5 runs it). I changed no files and did not read the retry folders.
