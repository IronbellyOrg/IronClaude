# Summary of attempt-4.diff, a failed attempt of Task 5
Replaces: attempt-4.diff, 1887 lines, sha256 9304853b33a70750e334c6d9cbd79a6f4b84d8ea0e69561a841469fa27a7a95a.
The full copy is the only copy: no commit holds it. Its path is on the `raw:` line below, in the ignored log folder of this worktree.
Changed files, with added and removed lines:
- src/superclaude/cli/evidence/summarize.py +883 -0
- tests/evidence/conftest.py +150 -0
- tests/evidence/test_summarize_command.py +100 -0
- tests/evidence/test_summarize_diff.py +41 -0
- tests/evidence/test_summarize_lint.py +85 -0
- tests/evidence/test_summarize_never_pass.py +174 -0
- tests/evidence/test_summarize_prompt.py +93 -0
- tests/evidence/test_summarize_pytest.py +224 -0
- tests/evidence/test_summarize_review.py +46 -0
- tests/evidence/test_summarize_transcript.py +31 -0

argv: (none)
exit code: none
result: not-run
complete: yes
summary: kind=diff kept=20 of=1887 truncated=yes
raw: .dev/evidence/TASK-WF-designSpecR1-20261223-034832/attempt-4-20261223T121933Z-9304853b.log sha256=9304853b33a70750e334c6d9cbd79a6f4b84d8ea0e69561a841469fa27a7a95a bytes=73524 lines=1887 redactions=unknown
@@ raw 1-1 sha256=3873296e962f692e8d848fef1f7b77dc43278cbb995674a97990c8a8d9212c90
diff --git a/src/superclaude/cli/evidence/summarize.py b/src/superclaude/cli/evidence/summarize.py
@@ raw 6-6 sha256=1d633bbf4b9fe312bf98e2e49966f5e77b4501b088736fad59ef34c02df78071
@@ -0,0 +1,883 @@
@@ raw 890-890 sha256=ba012578c4d44d8dbbcee5487c5a2e4f6331d3af7c11742a32fadc9c75e791bf
diff --git a/tests/evidence/conftest.py b/tests/evidence/conftest.py
@@ raw 895-895 sha256=b3d8e36677379ca0cfda6ae6d3b92c998edf17f578ff0c33bc85921a8c93cd3c
@@ -0,0 +1,150 @@
@@ raw 1046-1046 sha256=b31500aeac383f322794ab80edfcef452fb61264e7afe9206be9ad59a3198918
diff --git a/tests/evidence/test_summarize_command.py b/tests/evidence/test_summarize_command.py
@@ raw 1051-1051 sha256=4e53b0f6eb08d791648c3c7ceda8757c1e3019d53a94a6a9e61150f72be65551
@@ -0,0 +1,100 @@
@@ raw 1152-1152 sha256=a88449756e9d7562783212a201d7d9504216819f1899673e270e1eb66a52e84d
diff --git a/tests/evidence/test_summarize_diff.py b/tests/evidence/test_summarize_diff.py
@@ raw 1157-1157 sha256=cf5704d3c1f4ee73b3840c8940a21f495ae9a6645a178e4186a691d49a8793b3
@@ -0,0 +1,41 @@
@@ raw 1199-1199 sha256=74047e9bc8e4258232d25df1f76f073f9062443a7b4c111b09ad08e8c341cfd6
diff --git a/tests/evidence/test_summarize_lint.py b/tests/evidence/test_summarize_lint.py
@@ raw 1204-1204 sha256=d80fcfdff6f57dee7699da7dc98911cf2191692028e8c42b1a74677091faffdf
@@ -0,0 +1,85 @@
@@ raw 1290-1290 sha256=dc83583dcd6cb5bbcfef1b568e25d59555205f179fc3e8553530495792d30921
diff --git a/tests/evidence/test_summarize_never_pass.py b/tests/evidence/test_summarize_never_pass.py
@@ raw 1295-1295 sha256=d20726cbb9711ec8370e89667275322e1b329d8f383310f61cc6ed4e878a49e2
@@ -0,0 +1,174 @@
@@ raw 1470-1470 sha256=9492f0537ee5c0ceba525ed0bd66701dbe1ca770770cd58c586d9aa02051f8ae
diff --git a/tests/evidence/test_summarize_prompt.py b/tests/evidence/test_summarize_prompt.py
@@ raw 1475-1475 sha256=95efcf1ba8b98abaa722fcf6aee3b27c268aee8896819b3d4c9ffd8e0a3556c6
@@ -0,0 +1,93 @@
@@ raw 1569-1569 sha256=b01c7b3a53aea6bba824419b4b7ec6b759ed87e6777d56fcf07adaa4dd545bba
diff --git a/tests/evidence/test_summarize_pytest.py b/tests/evidence/test_summarize_pytest.py
@@ raw 1574-1574 sha256=2a4ee24a3244f7323c1a77eacc628fe8733bdf48f36247192c5b6cbad368fd96
@@ -0,0 +1,224 @@
@@ raw 1799-1799 sha256=561ab7413326bef2bb2461e948e678db10869352138e79da69fcf3610efe7ba3
diff --git a/tests/evidence/test_summarize_review.py b/tests/evidence/test_summarize_review.py
@@ raw 1804-1804 sha256=b4b0f3a8bfe275e276978ba0c2148e4eedc36814a6f6928a9a449669cce1f197
@@ -0,0 +1,46 @@
@@ raw 1851-1851 sha256=87b8393d6cac4289b91022ff43bb128072c7e897b97d407dd86515bb3470fb8c
diff --git a/tests/evidence/test_summarize_transcript.py b/tests/evidence/test_summarize_transcript.py
@@ raw 1856-1856 sha256=bd847fddcb13358155dd9ca2507df4dcc58928882ed263f4f9c56d7f41c1ea3e
@@ -0,0 +1,31 @@
@@ cut 1867 lines; see raw
