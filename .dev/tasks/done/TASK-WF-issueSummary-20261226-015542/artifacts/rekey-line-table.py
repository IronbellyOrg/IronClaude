"""One-off: after text was inserted into the document, move the document-line column of t6-line-files.tsv.
Each recorded document line is found again by its exact text (it must occur exactly once), then rows for the new
entries are appended. usage: rekey.py <document before the insertions> <document now> <table>
"""
import sys

before = open(sys.argv[1], encoding="utf-8").read().split("\n")
now = open(sys.argv[2], encoding="utf-8").read().split("\n")
rows = open(sys.argv[3], encoding="utf-8").read().split("\n")
where = {}
for i, l in enumerate(now, 1):
    where.setdefault(l, []).append(i)
out, moved = [], 0
for row in rows:
    if not row or row.startswith("#"):
        out.append(row)
        continue
    c = row.split("\t")
    text = before[int(c[0]) - 1]
    assert len(where.get(text, [])) == 1, f"document line {c[0]} is not found exactly once: {where.get(text)}"
    new = where[text][0]
    moved += new != int(c[0])
    out.append("\t".join([str(new), c[1], c[2]]))
F = "src/superclaude/skills/sc-crash-recovery/SKILL.md"
tail = out.pop() if out and out[-1] == "" else None
out.append("# Rows added for entries P-146 and P-147 (Task task_0f21a679d7bb), filled in by the session that wrote the entries, from its own reading of each source line.")
for head, n in (("### P-146:", "25"), ("### P-147:", "26")):
    start = next(i for i, l in enumerate(now, 1) if l.startswith(head))
    for i in range(start, start + 9):
        if f"line {n}" in now[i - 1]:
            out.append(f"{i}\t{n}\t{F}")
if tail is not None:
    out.append(tail)
open(sys.argv[3], "w", encoding="utf-8").write("\n".join(out))
print(f"rows moved: {moved}; rows now: {sum(1 for r in out if r and not r.startswith('#'))}")
