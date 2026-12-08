"""Mechanical comparison of the two qualitative passes (scoring-protocol.md A.5).

Usage: uv run python -I compare_passes.py <qual-pass-1.md> <qual-pass-2.md> [<re-eval.md>]

Parses every rubric row `| <CritID> ... | V<n> | claim | evidence | MET/NOT MET |`. Agreed verdicts are
final. Disagreements are listed; when a re-evaluation file is given, its rows (same shape, one per
disagreement) supply the final verdict. Prints per-dimension totals, qual_score and the edge-case floor.
"""
import re
import sys

ROW = re.compile(r"^\|\s*([CKTLRE][1-5])\b[^|]*\|\s*(V[123])\s*\|.*\|\s*(MET|NOT MET)\s*\|\s*$")
DIMS = [("C", "Completeness"), ("K", "Correctness"), ("T", "Structure"), ("L", "Clarity"),
        ("R", "Risk Coverage"), ("E", "Invariant & Edge Case")]


def parse(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        m = ROW.match(line.rstrip("\n"))
        if m:
            out[(m.group(1), m.group(2))] = m.group(3)
    return out


def main(argv):
    p1, p2 = parse(argv[1]), parse(argv[2])
    rev = parse(argv[3]) if len(argv) > 3 else {}
    keys = sorted(set(p1) | set(p2), key=lambda k: ("CKTLRE".index(k[0][0]), k[0], k[1]))
    assert len(p1) == 90 and len(p2) == 90, (len(p1), len(p2))
    final, dis, changed = {}, [], 0
    for k in keys:
        a, b = p1.get(k), p2.get(k)
        if a == b:
            final[k] = a
        else:
            dis.append(k)
            final[k] = rev.get(k)
            if final[k] is not None and final[k] != a and final[k] != b:
                changed += 1
    print("# Position-Bias Comparison\n")
    print(f"Rows parsed: pass 1 {len(p1)}, pass 2 {len(p2)}; disagreements {len(dis)}\n")
    print("| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |")
    print("|---|---|---|---|---|---|")
    for k in dis:
        print(f"| {k[0]} | {k[1]} | {p1.get(k)} | {p2.get(k)} | DISAGREE | {final[k] or 'PENDING RE-EVAL'} |")
    pending = [k for k in dis if final[k] is None]
    print(f"\nDisagreements re-evaluated: {len(dis) - len(pending)} of {len(dis)}; pending: {len(pending)}")
    if pending:
        return
    print("\n## Final qualitative totals\n")
    print("| Dimension | V1 | V2 | V3 |")
    print("|---|---|---|---|")
    tot = {v: 0 for v in ("V1", "V2", "V3")}
    edge = {}
    for d, name in DIMS:
        row = []
        for v in ("V1", "V2", "V3"):
            n = sum(1 for i in range(1, 6) if final[(f"{d}{i}", v)] == "MET")
            tot[v] += n
            if d == "E":
                edge[v] = n
            row.append(f"{n}/5")
        print(f"| {name} | " + " | ".join(row) + " |")
    print("| **qual_score** | " + " | ".join(f"**{tot[v]}/30 = {tot[v]/30:.4f}**" for v in ("V1", "V2", "V3")) + " |")
    print("\nEdge-case floor (>=1/5): " + ", ".join(f"{v} {edge[v]}/5 {'eligible' if edge[v] >= 1 else 'INELIGIBLE'}" for v in edge))
    print(f"Verdicts changed by re-evaluation (differs from both passes): {changed}")


if __name__ == "__main__":
    main(sys.argv)
