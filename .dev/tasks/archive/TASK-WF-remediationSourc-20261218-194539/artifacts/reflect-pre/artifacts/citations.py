"""Wave 5: fill the INF table, extract the citation manifest from REPORT.md; run: uv run python -I citations.py prepare|finalize"""
import json
import re
import sys

ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-1452"
PKG = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539"
OUT = ROOT + "/" + PKG + "/artifacts/reflect-pre"
REPORT = OUT + "/REPORT.md"
ALIAS = {"plan": PKG + "/TASK-WF-remediationSourc-20261218-194539.md", "spec": PKG + "/source.md"}

text = open(REPORT, encoding="utf-8").read()
matrix = json.load(open(OUT + "/artifacts/coverage-matrix.json", encoding="utf-8"))["matrix"]

if "{{RF_PLACEHOLDER:inf_rows}}" in text:
    rows = []
    for m in matrix:
        res = ("matched %s (%.2f)" % (", ".join(m["tasks"]), m["ratio"])) if m["match"] == "containment" else "unmatched (%.2f)" % m["ratio"]
        rows.append("| %s | %s | %s:%d | %s |" % (m["id"], m["quote"].replace("|", "\\|"), "spec", m["line"], res))
    text = text.replace("{{RF_PLACEHOLDER:inf_rows}}", "\n".join(rows))
    open(REPORT, "w", encoding="utf-8").write(text)

# citation extraction (INF rows count as citations too)
pat = re.compile(r"(?<![\w/.-])((?:src|tests|\.dev|Makefile)[\w./-]*|plan|spec):(\d+)(?:-(\d+))?")
cites = []
for ln, line in enumerate(text.split("\n"), 1):
    for m in pat.finditer(line):
        path = ALIAS.get(m.group(1), m.group(1))
        cites.append({"report_line": ln, "path": path, "start": int(m.group(2)), "end": int(m.group(3) or m.group(2)), "inf": bool(re.match(r"\| INF-", line))})
seen, uniq = set(), []
for c in cites:
    k = (c["path"], c["start"], c["end"])
    if k in seen:
        continue
    seen.add(k)
    uniq.append(c)

# high stakes = Blocking section (between '## Blocking findings' and '## Medium findings') and INF rows
b0, b1 = text.index("## Blocking findings"), text.index("## Medium findings")
b_lines = set(range(text[:b0].count("\n") + 1, text[:b1].count("\n") + 1))
for c in uniq:
    c["high"] = c["report_line"] in b_lines or c["inf"]
rest = [c for c in uniq if not c["high"]]
sampled_rest = [c for i, c in enumerate(rest) if i % 3 == 0]       # deterministic 30 percent-ish sample of the remaining citations
chosen = [c for c in uniq if c["high"]] + sampled_rest
json.dump({"total": len(uniq), "chosen": chosen, "all": uniq}, open(OUT + "/artifacts/citation-manifest.json", "w"), indent=1)
print("citations_total", len(uniq), "high", sum(c["high"] for c in uniq), "rest", len(rest), "sampled_rest", len(sampled_rest), "chosen", len(chosen))
