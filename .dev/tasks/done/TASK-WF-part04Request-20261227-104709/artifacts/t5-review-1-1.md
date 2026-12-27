**Review of Task 5 (describe the new files, pin purity, record the checks).** There are no earlier findings on this first review. One acceptance criterion is unmet: the new rules section has three statements that do not match the code, and the saved run checks only part of the section.

**Acceptance criteria**

- **T5.AC1 (the purity and model-name tests fail on bad copies): met.** `.dev/eval-workspaces/exp-find-then-disprove/tests/test_score_purity.py:99` covers `import os` (line 101) and `formats.read_records` (line 102). Line 109 covers an added model name.
- **T5.AC2 (the README names each file, and the rules section is true and checked by a run): unmet.** See F1.1, F1.2, F1.3 and F1.4. `.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:102`. The README part holds (`.dev/eval-workspaces/exp-find-then-disprove/README.md:35-57`).
- **T5.AC3 (runs of tests, lint, sync check, ruff, and the quoted message): met.** `.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-verify-sync.md:2` records the sync check's failure (exit code 2). The tests (`t5-all-tests.md:22`), lint and ruff runs pass, and `t5-make-test.md:5` quotes the message.
- **T5.AC4 (line counts and scope check): met.** `.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-counts.md:16`. The total of 1167 matches the sum of the rows.
- **T5.AC5 (saved failing run): met.** `.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-red.md:18`.

**Findings**

F1.1 ac=T5.AC2 at=.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:102 anchor="each statement in the new `LEFT-OUT-RULES.md` section about a module is true of it" anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:148 chk=y,y,n,n family=rules-doc-truth fix=Add to D3 that a case counts in `E` only when the reader answers `yes` to the shared defect question for such a finding. covers="true of it": Blocking (Decision): the rules entry says which cases count in `E`, the number behind pass-rule line 5 (no confirmed dismissed security finding). It defines a dismissed finding by its place and outcome only and leaves out the reader's confirmation. The code sets the flag only on a `yes` answer. A reader following the text would fail a study that the code passes.

F1.2 ac=T5.AC2 at=.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:115 anchor="each statement in the new `LEFT-OUT-RULES.md` section about a module is true of it" anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:146-148 chk=y,y,n,n family=rules-doc-truth fix=Say that no catch or clean-block label is asked for such a finding, but that on a planted security case an `unproven` one at an accepted place does need a dismissed-security label. covers="true of it": Blocking (Decision): "No label is asked for a finding that only B-today would count" is false. A finding graded blocking, unprotected and `unproven` counts for B-today only (`ftd/catch.py:19-22`). On a planted security case at an accepted place, the code asks for its label and returns no verdict without it. This affects which labels the reader must give. The saved check used a case without the security flag (`/tmp/ic1671/impl6/doc_checks.py:90-92`), so it missed this.

F1.3 ac=T5.AC2 at=.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:101 anchor="each statement in the new `LEFT-OUT-RULES.md` section about a module is true of it" anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/catch.py:54-57 chk=y,y,n,n family=rules-doc-truth fix=Write "a label whose finding id names two claims in one row". covers="true of it": Blocking (Decision): the text says a finding id that names two claims in one row stops the count. The code stops only when a label names that id. With no label on it, the count goes on. This is the stated behaviour for stopping on bad records.

F1.4 ac=T5.AC2 at=.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-doc-checks.md:8 anchor="checked by running the module on made-up records; `./artifacts/t5-doc-checks.md` holds that run" chk=y,n,n,n family=rules-doc-evidence fix=Extend the run so each statement has a check, then save it again. covers="checked by running the module on made-up records": Blocking (Missing): the required run does not cover every statement. Examples with no check:
- the stops for a stored value that disagrees with the findings (only two non-stops are run);
- the stops for a doubled row, a row of no scored case, and a record of another study;
- the stops for a label naming no finding and for an id with two claims;
- the reason word when lines fail (only a passing study is run);
- what arm A's blocking findings are.

The affected step is the acceptance check for this task's documentation.

**Not checked:** I ran nothing, so the test, lint and count results rest on the saved runs. I did not read the retry folders. The approval message cited in the new rules section appears in `.dev/decisions/issue-1671.jsonl`, but its lines were too long to display, so I did not confirm what it says.
