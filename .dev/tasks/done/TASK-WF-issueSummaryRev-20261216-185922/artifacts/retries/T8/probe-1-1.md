4d2ed8f089260419102ca99212ee97620a20f6e3
family: stale-bare-test-citation (failing review r1-1, finding F1.1)
defect form: a `tests/...py:<line>` citation in the ledger that carries no test name, so the renumbering script (which rewrote only `path:line test_name` tokens) left it at an old line.
search command: grep -nE 'tests/[A-Za-z0-9_/]+\.py:[0-9]+' .dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md
before-output (the matching sites, read with /tmp/ic1416-cites.py because the rows are very long; one line per site: row, cited line, live text at that line):
- R-06 tests/skills/test_release_testing_step_files.py:102 -> live "# helpers.md must say the same thing about this row." (a comment; the def is at 127)  [the finding]
- A-01 tests/skills/test_release_testing_record.py:1043 -> live "then escalate to the owner ..." (middle of the CAP_SENTENCE literal; the sentence starts on 1042)  [sibling, F1.2]
- A-01 tests/skills/test_release_testing_step_files.py:381 -> live `assert "at most 3 fix cycles" in phrases` (correct)
- R-10 tests/skills/test_release_testing_protocol.py:1, :8, :17, :23 (docstring; re-read, correct)
- R-09 and R-25 lines under the label "Historical account, written while pull request 1381 was open; not the current state" (caps and empty headings that no longer exist; kept as history, listed in t8-citations.log Step 7)
after: R-06 now cites `tests/skills/test_release_testing_step_files.py:127 test_row_a5_has_both_halves_and_agrees_with_helpers` (def on that line; the bare R-06 site is gone); A-01 now cites `tests/skills/test_release_testing_record.py:1042` (first line of the sentence, "at most 2 fix cycles (3 passes)"); every other named test citation reads OK (71 of 71, t8-citations.log Step 8).
coupled sites: the A5 sentence of R-06 that says `:102` pins that the two agree; row R-04, which names the same test with its def line (already 127).
