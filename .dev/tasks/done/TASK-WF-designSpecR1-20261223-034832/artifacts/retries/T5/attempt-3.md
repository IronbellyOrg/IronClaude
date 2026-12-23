# Summary of attempt-3.diff, a failed attempt of Task 5
Replaces: attempt-3.diff, 1756 lines, sha256 6523270fec3b619360ae59ab6ff20f703cf26efc7c18a99d5529648f48a2df6b.
The full copy is the only copy: no commit holds it. Its path is on the `raw:` line below, in the ignored log folder of this worktree.
Changed files, with added and removed lines:
- src/superclaude/cli/evidence/summarize.py +859 -0
- tests/evidence/conftest.py +112 -0
- tests/evidence/test_summarize_command.py +87 -0
- tests/evidence/test_summarize_diff.py +41 -0
- tests/evidence/test_summarize_lint.py +61 -0
- tests/evidence/test_summarize_never_pass.py +174 -0
- tests/evidence/test_summarize_prompt.py +93 -0
- tests/evidence/test_summarize_pytest.py +200 -0
- tests/evidence/test_summarize_review.py +38 -0
- tests/evidence/test_summarize_transcript.py +31 -0

argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=diff kept=20 of=1756 truncated=yes
raw: .dev/evidence/TASK-WF-designSpecR1-20261223-034832/attempt-3-20261223T121933Z-6523270f.log sha256=6523270fec3b619360ae59ab6ff20f703cf26efc7c18a99d5529648f48a2df6b bytes=67486 lines=1756 redactions=unknown
@@ raw 1-1 sha256=3873296e962f692e8d848fef1f7b77dc43278cbb995674a97990c8a8d9212c90
diff --git a/src/superclaude/cli/evidence/summarize.py b/src/superclaude/cli/evidence/summarize.py
@@ raw 6-6 sha256=03586f742d09fa2bf819cf9e32e0f2dbe57c04323d021dca0686e0e3bcc1bb46
@@ -0,0 +1,859 @@
@@ raw 866-866 sha256=ba012578c4d44d8dbbcee5487c5a2e4f6331d3af7c11742a32fadc9c75e791bf
diff --git a/tests/evidence/conftest.py b/tests/evidence/conftest.py
@@ raw 871-871 sha256=d68a480670ac9a83cde270254f75bde984c90c7d9ecccc2ffdc06ec9de0609a4
@@ -0,0 +1,112 @@
@@ raw 984-984 sha256=b31500aeac383f322794ab80edfcef452fb61264e7afe9206be9ad59a3198918
diff --git a/tests/evidence/test_summarize_command.py b/tests/evidence/test_summarize_command.py
@@ raw 989-989 sha256=012afcae0f54455d66a0f6f7609f1cc0107ccc84378aea80aad14f74ea989fe5
@@ -0,0 +1,87 @@
@@ raw 1077-1077 sha256=a88449756e9d7562783212a201d7d9504216819f1899673e270e1eb66a52e84d
diff --git a/tests/evidence/test_summarize_diff.py b/tests/evidence/test_summarize_diff.py
@@ raw 1082-1082 sha256=cf5704d3c1f4ee73b3840c8940a21f495ae9a6645a178e4186a691d49a8793b3
@@ -0,0 +1,41 @@
@@ raw 1124-1124 sha256=74047e9bc8e4258232d25df1f76f073f9062443a7b4c111b09ad08e8c341cfd6
diff --git a/tests/evidence/test_summarize_lint.py b/tests/evidence/test_summarize_lint.py
@@ raw 1129-1129 sha256=11a7f501c972727af489286136cf41f48302444ba43d6b9ada7f892f733c97ea
@@ -0,0 +1,61 @@
@@ raw 1191-1191 sha256=dc83583dcd6cb5bbcfef1b568e25d59555205f179fc3e8553530495792d30921
diff --git a/tests/evidence/test_summarize_never_pass.py b/tests/evidence/test_summarize_never_pass.py
@@ raw 1196-1196 sha256=d20726cbb9711ec8370e89667275322e1b329d8f383310f61cc6ed4e878a49e2
@@ -0,0 +1,174 @@
@@ raw 1371-1371 sha256=9492f0537ee5c0ceba525ed0bd66701dbe1ca770770cd58c586d9aa02051f8ae
diff --git a/tests/evidence/test_summarize_prompt.py b/tests/evidence/test_summarize_prompt.py
@@ raw 1376-1376 sha256=95efcf1ba8b98abaa722fcf6aee3b27c268aee8896819b3d4c9ffd8e0a3556c6
@@ -0,0 +1,93 @@
@@ raw 1470-1470 sha256=b01c7b3a53aea6bba824419b4b7ec6b759ed87e6777d56fcf07adaa4dd545bba
diff --git a/tests/evidence/test_summarize_pytest.py b/tests/evidence/test_summarize_pytest.py
@@ raw 1475-1475 sha256=d6fc54334192b2a67d5efeb314dd9697e0f214dffa73fd22b1f0c993b2a519d0
@@ -0,0 +1,200 @@
@@ raw 1676-1676 sha256=561ab7413326bef2bb2461e948e678db10869352138e79da69fcf3610efe7ba3
diff --git a/tests/evidence/test_summarize_review.py b/tests/evidence/test_summarize_review.py
@@ raw 1681-1681 sha256=7075d2914b8e1c0e1f946edbecb5fbbb997be6c7b65d123aaf648b9af99949a8
@@ -0,0 +1,38 @@
@@ raw 1720-1720 sha256=87b8393d6cac4289b91022ff43bb128072c7e897b97d407dd86515bb3470fb8c
diff --git a/tests/evidence/test_summarize_transcript.py b/tests/evidence/test_summarize_transcript.py
@@ raw 1725-1725 sha256=bd847fddcb13358155dd9ca2507df4dcc58928882ed263f4f9c56d7f41c1ea3e
@@ -0,0 +1,31 @@
@@ cut 1736 lines; see raw
