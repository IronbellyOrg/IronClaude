# Summary of attempt-2.diff, a failed attempt of Task 5
Replaces: attempt-2.diff, 1606 lines, sha256 de199dfbfda371830582de54755850562043be552f538b33df68159e38d16d86.
The full copy is the only copy: no commit holds it. Its path is on the `raw:` line below, in the ignored log folder of this worktree.
Changed files, with added and removed lines:
- src/superclaude/cli/evidence/summarize.py +804 -0
- tests/evidence/conftest.py +112 -0
- tests/evidence/test_summarize_command.py +72 -0
- tests/evidence/test_summarize_diff.py +41 -0
- tests/evidence/test_summarize_lint.py +53 -0
- tests/evidence/test_summarize_never_pass.py +128 -0
- tests/evidence/test_summarize_prompt.py +93 -0
- tests/evidence/test_summarize_pytest.py +191 -0
- tests/evidence/test_summarize_review.py +30 -0
- tests/evidence/test_summarize_transcript.py +22 -0

argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=diff kept=20 of=1606 truncated=yes
raw: .dev/evidence/TASK-WF-designSpecR1-20261223-034832/attempt-2-20261223T121932Z-de199dfb.log sha256=de199dfbfda371830582de54755850562043be552f538b33df68159e38d16d86 bytes=61601 lines=1606 redactions=unknown
@@ raw 1-1 sha256=3873296e962f692e8d848fef1f7b77dc43278cbb995674a97990c8a8d9212c90
diff --git a/src/superclaude/cli/evidence/summarize.py b/src/superclaude/cli/evidence/summarize.py
@@ raw 6-6 sha256=b19c4134b36a12a20dfb8d8a59376ae2bc906c7f15d87c1fcef005b1bc4facb3
@@ -0,0 +1,804 @@
@@ raw 811-811 sha256=ba012578c4d44d8dbbcee5487c5a2e4f6331d3af7c11742a32fadc9c75e791bf
diff --git a/tests/evidence/conftest.py b/tests/evidence/conftest.py
@@ raw 816-816 sha256=d68a480670ac9a83cde270254f75bde984c90c7d9ecccc2ffdc06ec9de0609a4
@@ -0,0 +1,112 @@
@@ raw 929-929 sha256=b31500aeac383f322794ab80edfcef452fb61264e7afe9206be9ad59a3198918
diff --git a/tests/evidence/test_summarize_command.py b/tests/evidence/test_summarize_command.py
@@ raw 934-934 sha256=de9a7feda80a3b721a1df552db5a5866cffbb830816f822a4686ba010fdd7031
@@ -0,0 +1,72 @@
@@ raw 1007-1007 sha256=a88449756e9d7562783212a201d7d9504216819f1899673e270e1eb66a52e84d
diff --git a/tests/evidence/test_summarize_diff.py b/tests/evidence/test_summarize_diff.py
@@ raw 1012-1012 sha256=cf5704d3c1f4ee73b3840c8940a21f495ae9a6645a178e4186a691d49a8793b3
@@ -0,0 +1,41 @@
@@ raw 1054-1054 sha256=74047e9bc8e4258232d25df1f76f073f9062443a7b4c111b09ad08e8c341cfd6
diff --git a/tests/evidence/test_summarize_lint.py b/tests/evidence/test_summarize_lint.py
@@ raw 1059-1059 sha256=384c626b442d6d585b56150b56e07fedea8dd739c66ec94688a8867372870239
@@ -0,0 +1,53 @@
@@ raw 1113-1113 sha256=dc83583dcd6cb5bbcfef1b568e25d59555205f179fc3e8553530495792d30921
diff --git a/tests/evidence/test_summarize_never_pass.py b/tests/evidence/test_summarize_never_pass.py
@@ raw 1118-1118 sha256=f219931d93253c6f9ca4785a521408702f235ca27b696aabd4e6b473d09e5e72
@@ -0,0 +1,128 @@
@@ raw 1247-1247 sha256=9492f0537ee5c0ceba525ed0bd66701dbe1ca770770cd58c586d9aa02051f8ae
diff --git a/tests/evidence/test_summarize_prompt.py b/tests/evidence/test_summarize_prompt.py
@@ raw 1252-1252 sha256=95efcf1ba8b98abaa722fcf6aee3b27c268aee8896819b3d4c9ffd8e0a3556c6
@@ -0,0 +1,93 @@
@@ raw 1346-1346 sha256=b01c7b3a53aea6bba824419b4b7ec6b759ed87e6777d56fcf07adaa4dd545bba
diff --git a/tests/evidence/test_summarize_pytest.py b/tests/evidence/test_summarize_pytest.py
@@ raw 1351-1351 sha256=4ec33dcccd16989083e4dcd1f6f3da891c6c6dc2ff314ee843424f6794a9a147
@@ -0,0 +1,191 @@
@@ raw 1543-1543 sha256=561ab7413326bef2bb2461e948e678db10869352138e79da69fcf3610efe7ba3
diff --git a/tests/evidence/test_summarize_review.py b/tests/evidence/test_summarize_review.py
@@ raw 1548-1548 sha256=8d40434e4b8f139f2bcf96e74e59383e157357c85a89a2caaf849a5a097653b9
@@ -0,0 +1,30 @@
@@ raw 1579-1579 sha256=87b8393d6cac4289b91022ff43bb128072c7e897b97d407dd86515bb3470fb8c
diff --git a/tests/evidence/test_summarize_transcript.py b/tests/evidence/test_summarize_transcript.py
@@ raw 1584-1584 sha256=9849049d0137c479ab8f824570e5fe0ecbdab8877bf32590107bae066f4e0e1b
@@ -0,0 +1,22 @@
@@ cut 1586 lines; see raw
