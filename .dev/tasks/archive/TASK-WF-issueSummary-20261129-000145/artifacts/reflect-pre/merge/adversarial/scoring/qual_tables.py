"""Generate the per-dimension CEV tables for base-selection.md from the two passes and the re-evaluation.

Usage: uv run python -I qual_tables.py <qual-pass-1.md> <qual-pass-2.md> <qual-reeval.md>

Final verdict: the agreed verdict when both passes agree, else the re-evaluation verdict. Evidence shown:
the Pass 1 evidence cell when the passes agree (Pass 2 holds an equivalent independent cell), else the
re-evaluation evidence cell. Cells are cut at 200 characters with an explicit pointer to the full row.
"""
import re
import sys

ROW = re.compile(r"^\|\s*(([CKTLRE])([1-5])\b[^|]*)\|\s*(V[123])\s*\|(.*)\|\s*(MET|NOT MET)\s*\|\s*$")
DIMS = [("C", "Completeness"), ("K", "Correctness"), ("T", "Structure"), ("L", "Clarity"),
        ("R", "Risk Coverage"), ("E", "Invariant & Edge Case Coverage")]


def parse(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        m = ROW.match(line.rstrip("\n"))
        if m:
            cells = [c.strip() for c in m.group(5).split("|")]
            evidence = cells[-1] if cells else ""
            out[(f"{m.group(2)}{m.group(3)}", m.group(4))] = (m.group(1).strip(), evidence, m.group(6))
    return out


def cut(s, n=200):
    s = s.replace("\n", " ")
    return s if len(s) <= n else s[: n - 1] + "…"


def main(argv):
    p1, p2, rv = parse(argv[1]), parse(argv[2]), parse(argv[3])
    for d, name in DIMS:
        print(f"### {name} (5 criteria)\n")
        print("| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |")
        print("|---|---|---|---|---|---|---|")
        subtot = {"V1": 0, "V2": 0, "V3": 0}
        for i in range(1, 6):
            cid = f"{d}{i}"
            label = p1[(cid, "V1")][0]
            cells = []
            for v in ("V1", "V2", "V3"):
                a, b = p1[(cid, v)], p2[(cid, v)]
                if a[2] == b[2]:
                    verdict, ev, src = a[2], a[1], "P1=P2"
                else:
                    r = rv[(cid, v)]
                    verdict, ev, src = r[2], r[1], "re-eval"
                subtot[v] += verdict == "MET"
                cells += [f"{verdict} ({src})", cut(ev) + f" [full: qual-pass-1.md {cid}/{v}" + (", qual-reeval.md" if src == "re-eval" else "") + "]"]
            print(f"| {label} | " + " | ".join(cells) + " |")
        print(f"| **Subtotal** | **{subtot['V1']}/5** | | **{subtot['V2']}/5** | | **{subtot['V3']}/5** | |\n")


if __name__ == "__main__":
    main(sys.argv)
