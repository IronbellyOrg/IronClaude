"""Scratch helper: log reply/resolve events, then S5a re-trigger one comment per present reviewer.

usage: retrigger.py CYCLE_ID FINDINGS_JSON FIXED_COMMENT_IDS(comma)
Prints: WATERMARK_AUG=<utc> WATERMARK_CODEX=<utc>
"""
import datetime
import json
import subprocess
import sys

from superclaude.pr_submit import DetectionContract, pending_retriggers, retrigger_phrase
from superclaude.pr_submit.run_log import RunLog

OUT = open("/tmp/pr1243-out.txt").read().strip()
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
log = RunLog(1243, OUT)
cycle, fjson, fixed = sys.argv[1:4]
fixed_ids = {int(x) for x in fixed.split(",") if x}
for f in json.load(open(fjson)):
    if f["comment_id"] in fixed_ids:
        log.append({"event_type": "reply_posted", "pr_number": 1243, "timestamp": now(), "cycle_id": cycle,
                    "reviewer": f["reviewer"], "comment_id": f["comment_id"], "thread_id": f["thread_id"]})
        log.append({"event_type": "thread_resolved", "pr_number": 1243, "timestamp": now(), "cycle_id": cycle,
                    "reviewer": f["reviewer"], "comment_id": f["comment_id"], "thread_id": f["thread_id"]})
contract = DetectionContract.for_arming()
marks = {}
present = [r for r in ("augment", "codex") if r not in log.rebuild_state()["absent_reviewers"]]
for r in pending_retriggers(log.read_events(), cycle, present):
    phrase = retrigger_phrase(contract, r)
    p = subprocess.run(["bash", "/home/coder/.claude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh",
                        "--pr", "1243", "--repo", "IronbellyOrg/IronClaude", "--body", phrase],
                       capture_output=True, text=True)
    if p.returncode != 0:
        print("RETRIGGER_FAIL", r, p.stderr.strip())
        sys.exit(5)
    marks[r] = now()
    log.append({"event_type": "rereview_requested", "pr_number": 1243, "timestamp": marks[r], "cycle_id": cycle,
                "reviewer": r, "phrase": phrase})
print("WATERMARK_AUG=" + marks.get("augment", "-"), "WATERMARK_CODEX=" + marks.get("codex", "-"))
