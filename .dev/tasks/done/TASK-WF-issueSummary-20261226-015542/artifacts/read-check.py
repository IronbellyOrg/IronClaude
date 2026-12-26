"""Check the helper read records and merge the places they list into the ledger.

usage (from the repository root):
  read-check.py <artifacts dir> <prefix: t2|t3|t4> <file with one expected path per line> [--merge]

For every expected file it takes the latest answer (the read file with the highest -r<n> that names it,
else the first), and checks that the ranges it reports run from 1 to the file's length with no gap
(byte ranges for a BYTES answer; an empty file needs no range). With --merge it adds one ledger row per
listed place (found by: helper) and writes <prefix>-places.tsv (file, line, kind, quote) for the triage.
Exit 0 when every expected file has a complete latest answer, else 1.
"""
import pathlib
import re
import sys

art = pathlib.Path(sys.argv[1])
prefix = sys.argv[2]
expected = [p for p in pathlib.Path(sys.argv[3]).read_text(encoding="utf-8").split("\n") if p]
merge = "--merge" in sys.argv


def clean(line):
    return line.strip().strip("*`").strip()


def parse(path):
    """Return {file: {"n": int|None, "bytes": bool, "ranges": [(a, b)], "empty": bool, "places": [(line, kind, quote)]}}"""
    out, cur = {}, None
    for raw in path.read_text(encoding="utf-8").split("\n"):
        line = clean(raw)
        m = re.match(r"^(?:#+\s*)?FILE:\s*`?([^`\s]+)`?", line)
        if m:
            cur = {"n": None, "bytes": False, "ranges": [], "empty": False, "places": []}
            name = m.group(1)
            name = name[name.index("src/superclaude/") :] if "src/superclaude/" in name else name  # an absolute path names the same file
            out[name] = cur
            continue
        if cur is None:
            continue
        m = re.match(r"^(LINES|BYTES):\s*`?(\d+)", line)
        if m:
            cur["n"], cur["bytes"] = int(m.group(2)), m.group(1) == "BYTES"
            continue
        if line.startswith("RANGES:"):
            cur["empty"] = "none" in line.lower()
            cur["ranges"] = [(int(a), int(b)) for a, b in re.findall(r"(\d+)\s*-\s*(\d+)", line)]
            for single in re.findall(r"(?<![\d-])(\d+)(?![\d-])(?=\s*(?:,|$))", line.split(":", 1)[1]):
                cur["ranges"].append((int(single), int(single)))
            continue
        m = re.match(r"^-\s*`?(\d+)`?\s*\|\s*([^|]+?)\s*\|\s*(.*)$", line)
        if m:
            cur["places"].append((int(m.group(1)), m.group(2).strip(), m.group(3).strip()))
    return out


def rank(p):
    m = re.search(r"-r(\d+)\.md$", p.name)
    return int(m.group(1)) if m else 0


answers = {}
for f in sorted(art.glob(f"{prefix}-read-*.md"), key=rank):
    for name, rec in parse(f).items():
        answers[name] = (f.name, rec)  # later (higher -r) wins

bad = []
for name in expected:
    data = pathlib.Path(name).read_bytes()
    if name not in answers:
        bad.append((name, "not named in any read file"))
        continue
    src, rec = answers[name]
    if not data:
        continue  # an empty file has no line to read
    if rec["bytes"]:
        total = len(data)
    else:
        total = data.count(b"\n") + (0 if data.endswith(b"\n") else 1)
    pos = 0
    for a, b in sorted(rec["ranges"]):
        if a > pos + 1:
            break
        pos = max(pos, b)
    if pos < total:
        bad.append((name, f"ranges reach {pos} of {total} in {src}"))

print(f"{prefix}: expected {len(expected)} files, answered {sum(1 for n in expected if n in answers)}, incomplete {len(bad)}")
for name, why in bad:
    print("INCOMPLETE", name, why)
extra = sorted(set(answers) - set(expected))
for name in extra:
    print("UNEXPECTED", name, answers[name][0])

if merge:
    ledger = art / "places-ledger.md"
    lines = ledger.read_text(encoding="utf-8").split("\n")
    head = [l for l in lines if not l.startswith("| src/")]
    rows = {}
    for l in lines:
        if l.startswith("| src/"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            rows[(c[0], int(c[1]))] = [c[2], c[3] if len(c) > 3 else ""]
    places = []
    # every place of every read file of this prefix gets a row, also from an earlier, incomplete answer
    for f in sorted(art.glob(f"{prefix}-read-*.md")):
        for name, rec in parse(f).items():
            for line, kind, quote in rec["places"]:
                places.append((name, line, kind, quote))
                key = (name, line)
                if key not in rows:
                    rows[key] = ["helper", ""]
                elif "helper" not in rows[key][0]:
                    rows[key][0] += "; helper"
    while head and head[-1] == "":
        head.pop()
    with open(ledger, "w", encoding="utf-8") as out:
        out.write("\n".join(head) + "\n")
        for (name, line), (found, disp) in sorted(rows.items()):
            out.write(f"| {name} | {line} | {found} | {disp} |\n")
    with open(art / f"{prefix}-places.tsv", "w", encoding="utf-8") as out:
        for rec in sorted(set(places)):
            out.write("\t".join(map(str, rec)) + "\n")
    print("ledger rows", len(rows), "helper places", len(set(places)))
sys.exit(1 if bad else 0)
