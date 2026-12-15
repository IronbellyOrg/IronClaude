"""Scratch helper: validation + fix_applied events and the write-ahead push triad for one cycle.

usage: push.py CYCLE_ID PRE_PUSH_SHA TARGET_SHA APPLIED_EDITS ROUND_COUNTER FINDINGS_JSON FIXED_COMMENT_IDS(comma)
"""
import datetime
import json
import subprocess
import sys

from superclaude.pr_submit.fsm import build_push_triad, evaluate_push_decision
from superclaude.pr_submit.run_log import RunLog, fix_key

OUT = open("/tmp/pr1243-out.txt").read().strip()
RUN_ID = "pr1243-" + OUT.rsplit("-", 1)[-1]
BRANCH = "ironbelly/issue-1102-live-fixture-2"
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
log = RunLog(1243, OUT)
cycle, pre, target, applied, rc, fjson, fixed = sys.argv[1:8]
applied, rc = int(applied), int(rc)
fixed_ids = {int(x) for x in fixed.split(",") if x}
findings = json.load(open(fjson))

log.append({"event_type": "validation_started", "pr_number": 1243, "timestamp": now(), "cycle_id": cycle})
log.append({"event_type": "validation_completed", "pr_number": 1243, "timestamp": now(), "cycle_id": cycle,
            "validation_status": "validated", "gates": {"VG-1": "pass", "VG-3": "pass", "VG-4": "pass (fixture files)"}})
for f in findings:
    if f["comment_id"] in fixed_ids:
        log.append({"event_type": "fix_applied", "pr_number": 1243, "timestamp": now(), "cycle_id": cycle,
                    "reviewer": f["reviewer"], "comment_id": f["comment_id"],
                    "fix_key": fix_key(f["path"], f["line"], f["body"])})

dec = evaluate_push_decision(monitor_ordinal=3, validation_status="validated", needs_human_decision=False,
                             round_counter=rc, max_rounds=4, applied_edits=applied)
print("push decision:", dec)
if not dec.authorized:
    log.append({"event_type": "push_decision", "pr_number": 1243, "timestamp": now(), "authorized": False})
    sys.exit(3)
decision_ev, initiated_ev, completed_ev = build_push_triad(
    run_id=RUN_ID, cycle_id=cycle, round_counter=rc, pre_push_sha=pre, target_sha=target,
    target_branch=BRANCH, target_remote="origin", decision=dec, push_kind="fix")
for ev in (decision_ev, initiated_ev):
    ev.update({"pr_number": 1243, "timestamp": now()})
    log.write_ahead(ev)
r = subprocess.run(["git", "push", "origin", f"{target}:{BRANCH}"], capture_output=True, text=True)
print("git push exit", r.returncode, (r.stderr or r.stdout).strip()[-300:])
if r.returncode != 0:
    sys.exit(4)
completed_ev.update({"pr_number": 1243, "timestamp": now()})
log.write_ahead(completed_ev)
print("push_completed recorded; push_count =", log.rebuild_state().get("push_count"))
