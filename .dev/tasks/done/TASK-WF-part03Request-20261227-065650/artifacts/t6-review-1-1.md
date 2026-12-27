No earlier findings exist for this start, so there is nothing to mark resolved, open or regressed.

In the lines below, `R` stands for `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove`, and `P` for `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650`.

## Acceptance criteria

| AC | What it asks | Mark | Citation | Findings |
|---|---|---|---|---|
| T6.AC1 | The purity test catches `import os`, a file read and an added model name | met | `R/tests/test_arm_b_purity.py:44-47`, `R/tests/test_arm_b_purity.py:58-59` | |
| T6.AC2 | The README names each new file; the rules file records the 12 plan decisions and reader limits, and every statement is true | unmet | `R/LEFT-OUT-RULES.md:88` | F1.1, F1.2, F1.3 |
| T6.AC3 | The test, lint, sync and style runs, or the quoted answer, are saved | met | `P/artifacts/t6-all-tests.md:8`, `P/artifacts/t6-lint.md:68`, `P/artifacts/t6-verify-sync.md:67`, `P/artifacts/t6-ruff.md:8`, `P/artifacts/t6-make-test.md:5` | |
| T6.AC4 | The line counts (below 1,500) and the scope check are saved | met | `P/artifacts/t6-counts.md:23-26` | |
| T6.AC5 | The failing run of the new test file is saved | met | `P/artifacts/t6-red.md:2-18` | |

The extra instruction to protect `access_control` and `HTTPUnauthorized`, with a test for each, is carried out: `R/ftd/protect.py:25`, `R/ftd/protect.py:75-78` and `R/tests/test_protect.py:153-161`.

## Findings

F1.1 ac=T6.AC2 at=R/LEFT-OUT-RULES.md:88 anchor="each statement about a module is true of it"; R/ftd/protect.py:77-78 chk=y,y,n,n family=left-out-such-a-finding fix=Move the "access control" sentence after the "Such a finding" sentence, or write "A finding that uses an unlisted word reaches the disprove step unless..." covers="each statement about a module is true of it": The new "access control" sentence was put in front of "Such a finding reaches the disprove step". "Such a finding" now reads as the joined spelling (`access_control`). That is false, because the word list protects that spelling, so it never reaches the disprove step.

F1.2 ac=T6.AC2 at=R/LEFT-OUT-RULES.md:76 anchor="each statement about a module is true of it"; R/ftd/protect.py:70 chk=y,y,n,n family=left-out-capitals fix=Say "after a run of capitals, when the word starts with a capital followed by a small letter", and record under known limits that all-capital joins such as `DBPASSWORD` are not matched. covers="each statement about a module is true of it": The text says a listed word matches "after a run of capitals". The code also requires a small letter after the word's first letter. `secret` in `DBSECRET`, or `password` in `DBPASSWORD`, is therefore not matched by the word list.

F1.3 ac=T6.AC2 at=R/LEFT-OUT-RULES.md:87 anchor="each statement about a module is true of it"; R/ftd/reply.py:22 chk=y,y,n,n family=left-out-tag-dropped fix=Say "holds `chk=` after a space". covers="each statement about a module is true of it": The text says the safety tag is dropped whenever an earlier quoted value holds `chk=`. The reader only counts a key that follows white space. With `anchor="chk=None"`, the `chk=` follows a quote mark, so the tag is kept. The finding is still protected, because the protection check then sees the real answers as extra ones.

F1.4 ac=T6.AC2 at=R/LEFT-OUT-RULES.md:74 anchor="`LEFT-OUT-RULES.md` records D1 to D12" chk=n,n,n,n family=left-out-omitted-clauses fix=Add to decision 4 that a finding line whose four answers cannot be read makes the reply unreadable, and to decision 10 that text after the last quote mark does too. : Medium. All 12 decisions are listed, but these two refusal rules from the plan are missing from the summaries (decision 10 is at line 80).

F1.5 ac=T6.AC2 at=R/LEFT-OUT-RULES.md:76 anchor=P/artifacts/t6-make-test.md:5 chk=n,n,n,n family=left-out-attribution fix=Say the coordinator asked for `access_control` and `HTTPUnauthorized`, and that the other spellings were added by the same change. : Medium. The sentence can be read as saying the coordinator message covered every added spelling, including `accessControl`, `access-control` and `HTTPToken`. The recorded message names only two. The extra matches only add protection.

F1.6 ac=scope at=R/ftd/protect.py:24 anchor=R/ftd/protect.py:25 chk=n,n,n,n family=protect-comment fix=Change "a lower-case letter" to "a letter". : Note. The comment above the changed pattern names only the small-letter case. The pattern now accepts a capital letter too.

No verdict, as instructed. I could not run code, so F1.1 to F1.3 come from reading the sentences against the patterns, not from a run on made-up input. I also did not check the raw log files behind the saved runs or their sha256 values, and did not open the retry or troubleshoot folders.
