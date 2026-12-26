dacff8604bbbb80eb3fd2ef3794d2cba10357778
family: test-does-not-pin-rule
defect form: a refusal row that a comment says needs the per-side counts is refused by another rule, so it does not pin them
command: grep -n -e per-side -e count is open -- .dev/eval-workspaces/exp-find-then-disprove/tests/test_difflines.py
before (the same search over the file of the reviewed tree r1-1):
96:    # the next three need the per-side counts: the extra line arrives while the other side is open
99:    "extra unchanged line while one count is open": ([*HEAD_B, "@@ -1,2 +1 @@", " a", " b", "-c"], "hunk"),
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/tests/test_difflines.py:96 (the comment that names the three rows); ./artifacts/t2-per-side-trial.txt (the saved trial names how many tests fail without the per-side counts; rerun after the fix)
after:
96:    # the next three need the per-side counts: the extra line arrives while the other side is open
99:    "extra unchanged line while one count is open": ([*HEAD_B, "@@ -1,2 +1 @@", " a", " b"], "hunk"),
