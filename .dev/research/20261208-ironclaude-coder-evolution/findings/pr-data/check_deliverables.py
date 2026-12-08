#!/usr/bin/env python3
"""Check the three CSV deliverables for shape and self-consistency.

    uv run python -I check_deliverables.py <folder>

Read-only. Exits non-zero when a check fails. Treats every CSV cell as data.
"""

import csv
import pathlib
import sys

STATUSES = {"proposed", "merged", "tagged", "promoted", "tested on real work", "broadly adopted"}
PROJECTS = {"IronClaude", "Coder", "IronOrca"}
ALLOWED_HOSTS = ("https://github.com/IronbellyOrg/",)
FORBIDDEN_IN_URL = ("SuperClaude-Org", "SuperClaude_", "superclaude-org")
EM_DASH = "—"
EN_DASH = "–"
MILESTONE_COLS = ["date", "project", "milestone", "previous_constraint", "capability_unlocked",
                  "practical_implication", "evidence_status", "source_url", "limitation"]
MONTH_COLS = ["month", "ironclaude_merged_prs", "coder_merged_prs", "combined", "month_completeness", "coverage_note"]
MONTHS = [f"2026-{m:02d}" for m in range(1, 13)]


def fail(msg, problems):
    problems.append(msg)


def check_milestones(path, problems):
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if rows and list(rows[0].keys()) != MILESTONE_COLS:
        fail(f"{path.name}: header is {list(rows[0].keys())}", problems)
    for i, r in enumerate(rows, start=2):
        if None in r or any(v is None for v in r.values()):
            fail(f"{path.name} line {i}: wrong number of columns", problems)
            continue
        for col, expected in (("project", PROJECTS), ("evidence_status", STATUSES)):
            value = r[col]
            if value not in expected:
                fail(f"{path.name} line {i}: {col} is '{value}'", problems)
        if not r["source_url"].startswith(ALLOWED_HOSTS):
            fail(f"{path.name} line {i}: url '{r['source_url'][:60]}'", problems)
        for bad in FORBIDDEN_IN_URL:
            if bad.lower() in r["source_url"].lower():
                fail(f"{path.name} line {i}: forbidden host in url", problems)
        for col in MILESTONE_COLS:
            if r[col] != r[col].strip():
                fail(f"{path.name} line {i}: untrimmed cell in '{col}'", problems)
            for mark in (EM_DASH, EN_DASH):
                if mark in r[col]:
                    fail(f"{path.name} line {i}: dash character in '{col}'", problems)
        d = r["date"]
        if not (d[:4] == "2026" and d[4] == "-"):
            fail(f"{path.name} line {i}: date '{d}'", problems)
    if len({(r["project"], r["milestone"]) for r in rows}) != len(rows):
        fail(f"{path.name}: duplicate project + milestone rows", problems)
    return rows


def check_months(path, problems):
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if rows and list(rows[0].keys()) != MONTH_COLS:
        fail(f"{path.name}: header is {list(rows[0].keys())}", problems)
    total_ic = total_co = total_all = 0
    for i, r in enumerate(rows, start=2):
        if None in r or any(v is None for v in r.values()):
            fail(f"{path.name} line {i}: wrong number of columns", problems)
            continue
        ic, co, all_ = (int(r["ironclaude_merged_prs"]), int(r["coder_merged_prs"]), int(r["combined"]))
        if ic + co != all_:
            fail(f"{path.name} line {i}: {ic} + {co} != {all_}", problems)
        if r["month_completeness"] not in ("full", "partial"):
            fail(f"{path.name} line {i}: completeness '{r['month_completeness']}'", problems)
        if (r["month"] == "2026-12") != (r["month_completeness"] == "partial"):
            fail(f"{path.name} line {i}: partial flag does not match the month", problems)
        for mark in (EM_DASH, EN_DASH):
            if mark in r["coverage_note"]:
                fail(f"{path.name} line {i}: dash character in the note", problems)
        total_ic += ic
        total_co += co
        total_all += all_
    if [r["month"] for r in rows] != MONTHS:
        fail(f"{path.name}: months are {[r['month'] for r in rows]}", problems)
    return total_ic, total_co, total_all


def check_by_author(path, problems):
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    sum_all = 0
    month_totals = {}
    for r in rows:
        n = int(r["merged_prs_all_repositories"])
        sum_all += n
        month_totals[r["month"]] = month_totals.get(r["month"], 0) + n
        per_repo = sum(int(v) for k, v in r.items() if k.endswith("_merged_prs") and k != "merged_prs_all_repositories")
        if per_repo != n:
            fail(f"{path.name}: {r['account']} {r['month']} split {per_repo} != {n}", problems)
    return sum_all, month_totals


def main():
    folder = pathlib.Path(sys.argv[1])
    problems = []
    mrows = check_milestones(folder / "milestone-evidence.csv", problems)
    ic, co, all_ = check_months(folder / "monthly-pr-activity.csv", problems)
    asum, amonths = check_by_author(folder / "monthly-pr-activity-by-author.csv", problems)

    text = (folder / "evolution-report.md").read_text(encoding="utf-8")
    if "RF_PLACEHOLDER" in text:
        fail("evolution-report.md still holds RF_PLACEHOLDER", problems)
    for mark in (EM_DASH, EN_DASH):
        if mark in text:
            fail(f"evolution-report.md holds a dash character U+{ord(mark):04X}", problems)
    for table in ("| 2026-11 | 282 | 78 | 360 |", "| **2026 total** | **757** | **387** | **1,144** |"):
        if table not in text:
            fail(f"evolution-report.md lacks the line {table}", problems)

    from collections import Counter
    print(f"milestone rows: {len(mrows)}; by status: {dict(Counter(r['evidence_status'] for r in mrows))}; "
          f"by project: {dict(Counter(r['project'] for r in mrows))}")
    print(f"monthly totals: IronClaude {ic}, Coder {co}, combined {all_}")
    print(f"by-author total across repositories: {asum}; December {amonths.get('2026-12')}")
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print(" -", p)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
