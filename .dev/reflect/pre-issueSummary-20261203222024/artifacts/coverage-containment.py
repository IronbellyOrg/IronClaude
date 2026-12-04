"""Deterministic containment match of the inferred requirements (refs/coverage-mapping.md stage 3)."""

import re
import sys

plan = open(sys.argv[1], encoding="utf-8").read()
STOP = set(
    "a an the and or but nor of to in on at by for with from into onto as is are was were be been "
    "being has have had do does did that this these those it its which who whom whose when where "
    "while than then so if not no only also may must can will shall should would could one each any "
    "all some both either such there their they them his her our your we you i about over under "
    "after before between per via".split()
)


def words(text):
    return [w for w in re.findall(r"[a-z0-9_]+", text.lower()) if w not in STOP]


tasks = {}
for part in re.split(r"(?m)^(?=## Task \d+:)", plan):
    m = re.match(r"## Task (\d+):", part)
    if m:
        body = re.split(r"(?m)^## Phase", part)[0]
        tasks[int(m.group(1))] = set(words(body))

rows = {
    "INF-001": "when the coordinator's `claim-status` read at a wake shows that an issue with a live worker is closed, assigned to someone other than the own login, or edited since approval, the coordinator reports it to the person once and stops further sends and advances for that issue.",
    "INF-002": "Add that sentence to the Wake order in `WORKER-CONTRACT.md`",
    "INF-003": "make sure a test with a fake `gh` shows `claim-status` ok is false for a closed, a reassigned and an edited issue (those three cases mostly exist already)",
    "INF-004": "Do not add a body hash or a per-issue state file: both were dropped.",
    "INF-005": "Existing closed, reassigned and edited cases; check they assert `ok` is false, add what is missing",
    "INF-006": "Pins contract sentences; a pin for the new sentence belongs here",
    "INF-007": "Coordinator skill text that may need to agree with the new Wake order sentence",
    "INF-008": "The read that reports state, assignee and `edited_since_approval`; no change expected",
}

matched = 0
for rid, quote in rows.items():
    uniq = list(dict.fromkeys(words(quote)))
    # best ratio wins; ties go to the first task in tasklist order
    best_ratio, best_task = -1.0, None
    for tid in sorted(tasks):
        ratio = len([w for w in uniq if w in tasks[tid]]) / len(uniq)
        if ratio > best_ratio:
            best_ratio, best_task = ratio, tid
    ok = best_ratio >= 0.6
    matched += ok
    print(rid, f"ratio={best_ratio:.2f}", f"task={best_task}", "containment" if ok else "none")
total = len(rows)
print("matched", matched, "total", total)
print("coverage_pct_union", round(matched / total, 4), "S_dev_density", round((total - matched) / total, 4))
