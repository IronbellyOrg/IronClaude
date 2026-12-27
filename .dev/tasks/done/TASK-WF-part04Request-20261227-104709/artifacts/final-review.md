FINAL: pass

I found no blocking problem. In the paths below, F is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove` and P is `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709`.

**Task 1, the six pass-rule lines: all criteria met.**
- The rule numbers and the comparisons, all in whole numbers, are at `F/ftd/passrule.py:4-34`.
- The edge cases are tested at `F/tests/test_passrule.py:37-61`, and the token and stand-in limits at `:64-75`. A stand-in is the token count substituted for a call that timed out.
- The reason wording is tested at `:78-95`.

**Task 2, what counts as a catch and which findings need a reader's label: all criteria met.**
- The code is at `F/ftd/catch.py:17-61`.
- Place matching is tested at `F/tests/test_catch.py:36-45`, the three blocking sets at `:48-59`, and the label answers and stops at `:62-94`.

**Task 3, counting a study: all criteria met.**
- The code is at `F/ftd/robustness.py:57-169`.
- The tests are at `F/tests/test_counts.py:115-343`. They cover each missing-label case (`:174-203`), stand-ins (`:214-246`) and each stop for contradicting records (`:290-326`).

**Task 4, the four robustness checks and the verdict: all criteria met.**
- The code is at `F/ftd/robustness.py:31-46` and `:172-214`, and it matches `F/SPEC.md:322-328`.
- The tests are at `F/tests/test_verdict.py:49-214`. I worked the token example at `:184-195` by hand: the token line is met in the first four computations and fails in the fourth check, as expected.

**Task 5, documents, purity test and recorded checks: all criteria met.**
- The purity and model-name tests are at `F/tests/test_score_purity.py:15-50`.
- The new files are named at `F/README.md:35-43`, and the new rules section is at `F/LEFT-OUT-RULES.md:96-118`.
- The coordinator's approval cited there (message `msg_eaae042cb1d3`) also appears in the issue's decision log, `.dev/decisions/issue-1671.jsonl:267`.
- The changed-line count is 1,168, under the 1,500 limit (`P/artifacts/t5-counts.md:16`).
- The tests (971 passed), `make lint` and ruff passed. `make verify-sync` (the check that the source folders and their local copies agree) **failed with exit code 2** (`P/artifacts/t5-verify-sync.md:2-3`). It is recorded as a failure, and the differences shown are in skill folders, which this work does not touch. Say so when you report the run.

**Saved reviewer prompts:** all nine have the same 15 fixed instruction lines, word for word. Only the filled slots differ.

**Findings (notes only, none blocking)**
1. `F/LEFT-OUT-RULES.md:117` says the message "names every missing row". If a label also points at a finding in a missing row, the label check runs first (`F/ftd/robustness.py:70-73`). The scorer then stops with "a label names no finding" and names no row. It still gives no verdict, and the same document says such a label stops the count (line 101), so I did not grade it blocking. I got this from reading the code, not from running it.
2. `F/tests/test_catch.py:44-59` passes hand-made findings straight to the functions without the format validator that the task text asks for. The rows and labels are validated.
3. `F/ftd/passrule.py:49-50`: when arm B has too many stand-ins and also uses too many tokens, the reason reads only "incomplete". This follows `F/SPEC.md:272`, and the line's numbers still show the token overrun.
4. `P/artifacts/t5-doc-checks.md` shows only part of the check output, and its script is in `/tmp/ic1671/impl6/doc_checks.py`, which will not last. I read the script: it runs the modules on made-up records, clause by clause.

**What I did not check**
- I ran nothing: no tests, lint, the purity test or the document check script. Pass results come from the saved run records.
- I did not diff against the start commit, so "no existing module under `F/ftd/` changed" and "nothing outside the allowed folders changed" rest on `P/artifacts/t5-counts.md`.
- I did not open most of the failing-run records beyond their exit codes and summary lines, or the older review files.
