argv: git diff --no-renames --patch-with-stat ad6b65af77fa9d47132ebdd06e2c2541a7f9b3c4 23056ea681acd51bdb45fa66344f79a32a4ac973 -- ':(literal)src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh' ':(literal)tests/unit/test_crash_recovery_bootstrap.py' ':(literal)tests/unit/test_cli_install.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=11 of=1171 truncated=yes
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/attempt-2-20261226T231223Z-194a4409.log sha256=194a440913db64b0a47b06fb86f2f6516a9266c5928dc5f7a875f7f079e99f78 bytes=48400 lines=1171 redactions=0
@@ raw 1-6 sha256=a801b6dcf98c2edf6d5471c0bd671b5fcb3bdbdaeb17e27fdeb29ff3415c5462
 .../sc-crash-recovery/scripts/guarded_git.sh       | 435 +++++++++++++
 tests/unit/test_cli_install.py                     |   1 +
 tests/unit/test_crash_recovery_bootstrap.py        | 702 +++++++++++++++++++++
 3 files changed, 1138 insertions(+)

diff --git a/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh b/src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh
@@ raw 11-11 sha256=7f160a2516fd56659722c75e21066b50442dfe09ac2e520a78ca5a20954be5e4
@@ -0,0 +1,435 @@
@@ raw 447-447 sha256=34eab253a086ba574b01fbf1e8355774e121164241eca4395e5eacb35b96f4f4
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
@@ raw 451-451 sha256=e0228282512d40f2eeb09d2697be5caa570098f16081de1578855029132146b0
@@ -211,6 +211,7 @@ sc-crash-recovery/refs/git-guard.md
@@ raw 459-459 sha256=dbce220e830d973cbb59e733089f3c4446c274ab77cbbd3bf4435cc69ae0afc0
diff --git a/tests/unit/test_crash_recovery_bootstrap.py b/tests/unit/test_crash_recovery_bootstrap.py
@@ raw 463-463 sha256=29b56bd055a93e8ab729f41adfed2693985cdfb0e8db18ef56aaa686b680c2ae
@@ -1050,6 +1050,708 @@ def test_scan_loads_no_code_from_the_project(tmp_path):
@@ cut 1160 lines; see raw
