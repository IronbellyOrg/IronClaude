"""Build artifacts/report-draft-src.md from artifacts/report-body.md.

The Pass 2 table is generated from source.md with the same row rule as wave0_1b.py, so every
quote is copied from the file, never retyped. Usage: build_report.py <run-dir> [--keep INF-001,...]
"""
import re
import sys

O = sys.argv[1]
SPEC = ".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md"
slines = open(SPEC).read().splitlines()
sent = [s.strip() for s in re.split(r"(?<=\.)\s+", slines[42]) if s.strip()]
rows = [(43, s) for s in sent] + [(61, slines[60].split("|")[2].strip())]
for n in (93, 94, 95, 96, 97, 101):
    two = re.split(r"(?<=\.)\s+", slines[n - 1].lstrip("- "))[:2]
    rows.append((n, " ".join(two)))
MATCH = [
    "Task 2 (0.750)", "Task 3 (0.733)", "unmatched (best 0.529, threshold 0.6)",
    "unmatched (best 0.583, threshold 0.6)", "Task 7 (0.833)", "Task 7 (0.667)",
    "unmatched (best 0.481, threshold 0.6)", "Task 3 (0.650)",
    "unmatched (best 0.545, threshold 0.6)", "unmatched (best 0.524, threshold 0.6)",
    "unmatched (best 0.364, threshold 0.6)",
]
assert len(rows) == len(MATCH) == 11
keep = None
if "--keep" in sys.argv:
    keep = set(sys.argv[sys.argv.index("--keep") + 1].split(","))
table = ["| INF id | Verbatim quote | Citation (file:line) | Match result |", "|---|---|---|---|"]
for i, ((line, q), m) in enumerate(zip(rows, MATCH), 1):
    iid = f"INF-{i:03d}"
    if keep is None or iid in keep:
        table.append(f'| {iid} | "{q.replace("|", chr(92) + "|")}" | `{SPEC}:{line}` | {m} |')
body = open(f"{O}/artifacts/report-body.md").read()
assert "@@INF_TABLE@@" in body
open(f"{O}/artifacts/report-draft-src.md", "w").write(body.replace("@@INF_TABLE@@", "\n".join(table)))
print("rows", len(table) - 2)
