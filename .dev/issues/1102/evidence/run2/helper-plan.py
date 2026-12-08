"""Scratch helper: normalise the current findings of a poll payload, dump them in full and plan the dispatch.

usage: plan.py PAYLOAD.json OUTDIR CURRENT_ROUND [PUSHED_SHA WATERMARK CODEX_WATERMARK]
Writes OUTDIR/findings-round-<n>.json and prints the batches.
"""
import dataclasses
import json
import sys

from superclaude.pr_submit import (
    DetectionContract, actionable_finding_comments, codex_finding_comments, dedup_groups,
    finding_from_comment, remap_severity, route,
)
from superclaude.pr_submit.fsm import plan_dispatch


def _arg(i):
    return sys.argv[i] if len(sys.argv) > i and sys.argv[i] not in ("-", "") else None


payload = json.load(open(sys.argv[1]))
outdir, cur = sys.argv[2], int(sys.argv[3])
pushed_sha, wm, cwm = _arg(4), _arg(5), _arg(6)
head = pushed_sha or payload["head_sha"]
contract = DetectionContract.for_arming()
fs = [remap_severity(finding_from_comment(r)) for r in actionable_finding_comments(payload, contract, watermark=wm, current_head_sha=head)]
fs += [remap_severity(finding_from_comment(r)) for r in codex_finding_comments(payload, contract, watermark=cwm, current_head_sha=head)]
plan = plan_dispatch(fs, max_rounds=4, current_round=cur)
dump = []
for f in fs:
    d = dataclasses.asdict(f)
    d["route"] = str(route(f))
    dump.append(d)
json.dump(dump, open(f"{outdir}/findings-round-{cur}.json", "w"), indent=1, default=str)
print("findings:", len(fs))
for d in dump:
    print(f'  {d["reviewer"]:6} {d["path"]}:{d["line"]} sev={d["remapped_severity"]} route={d["route"]} comment={d["comment_id"]} thread={d["thread_id"]}')
print("dedup groups:", [[(f.reviewer, f.path, f.line) for f in g] for g in dedup_groups(fs)])
print("batches:", [[(f.reviewer, f.path) for f in b] for b in plan.batches])
print("truncated:", plan.truncated, "|", plan.summary)
