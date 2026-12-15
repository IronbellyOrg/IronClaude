"""Scratch helper: merge-guard Engage / Release steps (refs/merge-guard.md sections 1, 2, 4).

usage: guard.py engage CYCLE_ID
       guard.py release CYCLE_ID APPLIED_EDITS TARGET_SHA
"""
import datetime
import json
import subprocess
import sys

from superclaude.pr_submit import merge_guard as mg
from superclaude.pr_submit.run_log import RunLog

OUT = open("/tmp/pr1243-out.txt").read().strip()
RUN_ID = "pr1243-" + OUT.rsplit("-", 1)[-1]
SCRIPT = "/home/coder/.claude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh"
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
log = RunLog(1243, OUT)


def call(*args):
    r = subprocess.run(["bash", SCRIPT, "--pr", "1243", "--repo", "IronbellyOrg/IronClaude", *args],
                       capture_output=True, text=True)
    return json.loads(r.stdout.strip().splitlines()[-1])


def read():
    j = call("--read")
    return j, mg.GuardRead(ok=j["ok"], state=j["state"], is_draft=j["isDraft"], head_sha=j["headRefOid"],
                           auto_merge_armed=j["autoMergeRequest"], transitions=j["transitions"], complete=j["complete"])


def request_and_mutate(to, cycle_id, j, first):
    k = 1 + sum(1 for e in log.read_events() if e.get("event_type") == "draft_guard_requested"
                and e.get("cycle_id") == cycle_id and e.get("to") == to)
    key = f"guard:{RUN_ID}:{cycle_id}:{to}:a{k}"
    ev = {"event_type": "draft_guard_requested", "pr_number": 1243, "timestamp": now(), "run_id": RUN_ID,
          "cycle_id": cycle_id, "to": to, "idempotency_key": key}
    if first:
        ev["timeline_baseline"] = j["transitions"]
        ev["original_is_draft"] = j["isDraft"]
    log.write_ahead(ev)
    res = call("--to", to)
    log.append({"event_type": "draft_guard_settled", "pr_number": 1243, "timestamp": now(), "run_id": RUN_ID,
                "cycle_id": cycle_id, "to": to, "idempotency_key": key,
                "outcome": "confirmed" if res.get("ok") else "failed", "changed": res.get("changed"),
                "cause": res.get("error")})
    return res


mode, cycle_id = sys.argv[1], sys.argv[2]
st = log.rebuild_state()
guard = st.get("draft_guard")
j, rd = read()
if mode == "engage":
    d = mg.engage_decision(mode="draft", ordinal=3, cycle_id=cycle_id, guard=guard, read=rd)
    print("decision:", d)
    if str(d.action).endswith("ENGAGE") and not str(d.action).endswith("REENGAGE"):
        first = guard is None or not guard.get("requests")
        print("mutate:", request_and_mutate("draft", cycle_id, j, first))
else:
    d = mg.release_decision(mode="draft", ordinal=3, cycle_id=cycle_id, guard=guard, read=rd,
                            applied_edits=int(sys.argv[3]), target_sha=sys.argv[4], push_completed=True)
    print("decision:", d)
    if str(d.action).endswith("RELEASE"):
        print("mutate:", request_and_mutate("ready", cycle_id, j, False))
st = log.rebuild_state()
print("guard state:", st.get("draft_guard"), "| status:", mg.guard_status(st.get("draft_guard"), "draft", 3))
