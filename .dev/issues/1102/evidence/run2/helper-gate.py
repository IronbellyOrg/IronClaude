"""Scratch helper (not part of the repo): runs the SKILL's review snapshot gate on one poll payload.

usage: gate.py PAYLOAD.json OUTDIR ELAPSED TIMEOUT SILENCE [PUSHED_SHA WATERMARK CODEX_WATERMARK]
Prints one JSON line: decision, per-reviewer states, findings, markers.
"""
import json
import sys

from superclaude.pr_submit import (
    DetectionContract, actionable_finding_comments, augment_marker_defect, augment_wait_outcome,
    classify, classify_codex, codex_finding_comments, codex_wait_outcome, finding_from_comment,
    has_augment_activity, merge_wait, poll_succeeded, remap_severity, reviewer_activity,
    reviewer_identities, route,
)
from superclaude.pr_submit.fsm import poll_outcome
from superclaude.pr_submit.run_log import RunLog

payload = json.load(open(sys.argv[1]))
outdir, elapsed, timeout, silence = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
def _arg(i):
    return sys.argv[i] if len(sys.argv) > i and sys.argv[i] not in ("-", "") else None


pushed_sha, watermark, codex_watermark = _arg(6), _arg(7), _arg(8)
pr = payload["pr"]
contract = DetectionContract.for_arming()
log = RunLog(pr, outdir)
st = log.rebuild_state()

expected_head = payload.get("head_sha") if pushed_sha is None else pushed_sha
findings, routes = [], []
if pushed_sha is not None and (payload.get("head_sha") != pushed_sha or watermark is None):
    review_state = "polling"
else:
    review_state = classify(payload, contract, watermark=watermark, current_head_sha=expected_head)
    if review_state == "findings":
        selected = actionable_finding_comments(payload, contract, watermark=watermark, current_head_sha=expected_head)
        try:
            if not selected:
                raise ValueError("findings signal without actionable root details")
            findings = [finding_from_comment(r) for r in selected]
        except ValueError:
            review_state, findings = "polling", []
        else:
            findings = [remap_severity(f) for f in findings]
            routes = [route(f) for f in findings]

codex_findings, codex_routes = [], []
if pushed_sha is not None and (payload.get("head_sha") != pushed_sha or codex_watermark is None):
    codex_state = "polling"
else:
    codex_state = classify_codex(payload, contract, watermark=codex_watermark, current_head_sha=expected_head)
    if codex_state == "findings":
        selected = codex_finding_comments(payload, contract, watermark=codex_watermark, current_head_sha=expected_head)
        try:
            if not selected:
                raise ValueError("Codex findings signal without actionable root details")
            codex_findings = [finding_from_comment(r) for r in selected]
        except ValueError:
            codex_state, codex_findings = "polling", []
        else:
            codex_findings = [remap_severity(f) for f in codex_findings]
            codex_routes = [route(f) for f in codex_findings]
activity = reviewer_activity(payload, contract)

nxt = None
if review_state == "polling":
    silent = poll_succeeded(payload) and not has_augment_activity(payload, contract)
    already = pr in st["silence_rerequest_invoked"]
    clock = st["silence_rerequested_at"]
    nxt = poll_outcome(review_state, elapsed, timeout, silent=silent, silence_timeout=silence,
                       rerequested=already, rerequested_at=clock, monitor_ordinal=3)

absent = set(st["absent_reviewers"])
marker_defect = None
if pushed_sha is None or (payload.get("head_sha") == pushed_sha and watermark is not None):
    marker_defect = augment_marker_defect(payload, contract, watermark=watermark, current_head_sha=expected_head)
aug_wait = augment_wait_outcome(review_state, nxt,
    absent="augment" in absent or not reviewer_identities(contract, "augment"), marker_defect=marker_defect)
cx_wait = codex_wait_outcome(codex_state, active=activity["codex"], elapsed=elapsed, timeout=timeout,
    silence_timeout=silence, other_settled=aug_wait != "pending",
    absent="codex" in absent or not reviewer_identities(contract, "codex"))
decision = merge_wait((aug_wait, review_state), (cx_wait, codex_state))


def brief(f, r):
    d = {k: getattr(f, k, None) for k in ("path", "line", "original_line", "severity", "reviewer")}
    d["route"] = str(r)
    d["body"] = (getattr(f, "body", "") or "")[:300]
    return d


print(json.dumps({
    "decision": decision, "aug_wait": aug_wait, "cx_wait": cx_wait, "review_state": review_state,
    "codex_state": codex_state, "nxt": str(nxt), "activity": activity,
    "head_sha": payload.get("head_sha"), "marker_defect": marker_defect,
    "findings": [brief(f, r) for f, r in zip(findings, routes)],
    "codex_findings": [brief(f, r) for f, r in zip(codex_findings, codex_routes)],
}, default=str))
