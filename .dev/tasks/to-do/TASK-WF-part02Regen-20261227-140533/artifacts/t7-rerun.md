argv: cat /tmp/r1442-t7/rerun.log
exit code: 0
result: pass
complete: yes
summary: kind=command kept=36 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/t7-rerun-20261228T084846Z-f0cf4ac0.log sha256=f0cf4ac07e682c6ea1b4c269fff6a5803e3fa1b6188b494140d3e5e6a92ae16c bytes=1016 lines=36 redactions=0
@@ raw 1-36 sha256=f0cf4ac07e682c6ea1b4c269fff6a5803e3fa1b6188b494140d3e5e6a92ae16c
===== asis: sweep run
exit 0
"path": "/tmp/r1442-t7/clone-asis"
"status_read": true
"uncommitted": false
"dev_tasks_unsaved": false
"removable": "could not determine"
"removable_reason": "report read
===== asis: evidence guard from inside .dev
/tmp/r1442-t7/clone-asis
exit 0
===== holding: sweep run
exit 0
"path": "/tmp/r1442-t7/clone-holding"
"status_read": true
"uncommitted": true
"dev_tasks_unsaved": true
"removable": "no"
"removable_reason": "uncommitted changes"
===== holding: evidence guard from inside .dev
/tmp/r1442-t7/clone-holding
exit 0
===== unsaved: sweep run
exit 0
"path": "/tmp/r1442-t7/clone-unsaved"
"status_read": true
"uncommitted": true
"dev_tasks_unsaved": true
"removable": "no"
"removable_reason": "uncommitted changes"
===== unsaved: evidence guard from inside .dev
/tmp/r1442-t7/clone-unsaved/.dev
EVIDENCE-E1: tasks/t7-bulky.log 1500 lines > 1000 lines; write raw output with 'superclaude evidence capture' and commit the summary
exit 1
===== holding: guard on the plain file
exit 0
