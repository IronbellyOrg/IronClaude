argv: cat /tmp/r1442-t7/files.log
exit code: 0
result: pass
complete: yes
summary: kind=command kept=3 of=3 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/t7-files-20261228T085056Z-766edac0.log sha256=766edac02bf4536b6a46e2d59afe9cff0f8163fcc3ce829f0caeb8158a26048b bytes=250 lines=3 redactions=0
@@ raw 1-3 sha256=766edac02bf4536b6a46e2d59afe9cff0f8163fcc3ce829f0caeb8158a26048b
$ (cd /tmp/r1442-t7/clone-holding/.dev) superclaude evidence check --files tasks/t7-bulky.log --dev-root
EVIDENCE-E1: .dev/tasks/t7-bulky.log 1500 lines > 1000 lines; write raw output with 'superclaude evidence capture' and commit the summary
exit 1
