"""Census of the text a task added to the draft (read-only).

Usage: uv run python -I census.py <start copy> <draft> <out.tsv> [section ids that may hold added text, comma separated]

Splits every changed line of the draft into fragments at '. ', '; ', ': ', ' and ' and unescaped ' | ' (not inside
parentheses or backtick spans), drops each fragment that is a substring of the start copy, and writes one row per
remaining fragment: id, draft line, section id, fragment.
"""
import re
import sys

start = open(sys.argv[1], encoding="utf-8").read()
draft = open(sys.argv[2], encoding="utf-8").read().split("\n")
allowed = set(sys.argv[4].split(",")) if len(sys.argv) > 4 else None
slines = set(start.split("\n"))
sec = None
rows = []


def split_frags(line):
    out, buf, depth, tick, i = [], [], 0, False, 0
    while i < len(line):
        ch = line[i]
        if ch == "`":
            tick = not tick
        if not tick:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth = max(0, depth - 1)
        buf.append(ch)
        if not tick and depth == 0:
            tail = "".join(buf)
            for sep in (". ", "; ", ": ", " and ", " | "):
                if tail.endswith(sep) and not tail.endswith("\\| "):
                    out.append(tail[: -len(sep)])
                    buf = []
                    break
        i += 1
    if buf:
        out.append("".join(buf))
    return [f.strip() for f in out if f.strip()]


for n, line in enumerate(draft, 1):
    m = re.match(r"<!-- section:([\w-]+) -->", line)
    if m:
        sec = m.group(1)
    if line in slines:
        continue
    if allowed is not None and sec not in allowed:
        continue
    for f in split_frags(line):
        if f in start:
            continue
        rows.append((len(rows) + 1, n, sec, f))
with open(sys.argv[3], "w", encoding="utf-8") as o:
    for r in rows:
        o.write("%d\t%d\t%s\t%s\n" % r)
print("census rows", len(rows))
