"""Build the per-run results table of G-Q1 (issue 1007) from the score files, pool-key.json, the status files and gq3.py.

  uv run python -I build_results_table.py            print the markdown (table, then the per-arm summary)
Everything comes from files: scores/ (opus first judge), scores2/ (sonnet second judge), pool-key.json, status-*.tsv, and the
tally functions of gq3.py (so the summary agrees with `gq3.py tally`).
"""

import json
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gq3  # noqa: E402

G = gq3.G
RES = gq3.RES
NEWER_CODE = {"p11", "p12", "p13"}


def attempts():
    """run -> (attempt that counts, note) from the status files of the harness."""
    rows, notes = {}, []
    for f in sorted(G.glob("status-*.tsv")):
        if ".prev" in f.name:
            continue
        for ln in f.read_text().splitlines():
            if ln.startswith("# "):
                notes.append(ln)
                continue
            p = ln.split("\t")
            if len(p) >= 8 and re.fullmatch(r"[a-z]\d{2}", p[0]):
                m = re.search(r"attempt (\d)", p[7])
                rows.setdefault(p[0], []).append((p[7].split(" (")[0], int(m.group(1)) if m else None))
    out = {}
    for run, rs in rows.items():
        counted = None
        note = ""
        valid = [a for v, a in rs if v.startswith("VALID")]
        if any(re.search(rf"\b{run}: attempt 1 counts", n) for n in notes):
            counted, note = 1, "re-checked valid on attempt 1"
        elif any(re.search(rf"\b{run} attempt (\d) re-checked VALID", n) for n in notes):
            m = next(re.search(rf"\b{run} attempt (\d) re-checked VALID", n) for n in notes if re.search(rf"\b{run} attempt (\d) re-checked VALID", n))
            counted, note = int(m.group(1)), "re-checked valid by a departure"
        elif valid:
            counted = valid[-1]
        out[run] = (counted, note)
    return out


def main():
    pool = json.loads((RES / "pool-key.json").read_text())
    att = attempts()
    rows = []
    for rid, meta in pool.items():
        a = json.loads((RES / "scores" / f"{rid}.json").read_text())
        carried = sorted(c["id"] for c in a["carried"] if c.get("carried") is True)
        second = RES / "scores2" / f"{rid}.json"
        sd = None
        if second.is_file():
            b = json.loads(second.read_text())
            sd = sorted(c["id"] for c in b["carried"] if c.get("carried") is True)
        n, note = att.get(meta["run"], (None, ""))
        rows.append((meta["arm"], meta["kind"], meta["run"], rid, n, note, carried, sd))
    rows.sort(key=lambda r: ({"L": 0, "P": 1}[r[0]], {"main": 0, "trial": 1}[r[1]], r[2]))

    out = ["| Run | Arm | Kind | Valid on attempt | D (opus, of 18) | Defects found (opus) | Sonnet D | Notes | Pool id |", "|---|---|---|---|---|---|---|---|---|"]
    for arm, kind, run, rid, n, note, carried, sd in rows:
        notes = []
        if run in NEWER_CODE:
            notes.append("newer code (commit 401f789cb)")
        if sd is not None and sorted(sd) != carried:
            notes.append("sonnet differs on " + ", ".join(sorted(set(sd) ^ set(carried))))
        if note:
            notes.append(note)
        out.append(
            f"| {run} | {'legacy' if arm == 'L' else 'panel'} | {kind} | {n if n else '?'} | {len(carried)} | {', '.join(carried) or 'none'} | "
            f"{len(sd) if sd is not None else ''} | {'; '.join(notes)} | {rid} |"
        )
    print("\n".join(out))

    print("\n| Per-arm summary | Legacy | Panel |\n|---|---|---|")
    summaries = {}
    for label_, kinds in (("Main set", ("main",)), ("Main set plus trial runs", ("main", "trial"))):
        d = {"L": [], "P": []}
        for arm, kind, run, rid, n, note, carried, sd in rows:
            if kind in kinds:
                d[arm].append(len(carried))
        diff, se, lo, hi = gq3.interval(d["L"], d["P"])
        lab = gq3.label(d["L"], d["P"], len(gq3.b_set()))
        summaries[label_] = (d, diff, se, lo, hi, lab)
        print(f"| {label_}: n | {len(d['L'])} | {len(d['P'])} |")
        print(f"| {label_}: mean D (sd) | {statistics.mean(d['L']):.2f} ({statistics.stdev(d['L']):.2f}) | {statistics.mean(d['P']):.2f} ({statistics.stdev(d['P']):.2f}) |")
        print(f"| {label_}: panel minus legacy; one-sided 95% interval; 1.645 x SE | {diff:+.2f}; [{lo:+.2f}, {hi:+.2f}]; {1.645 * se:.2f} | frozen-rule label: {lab} |")


if __name__ == "__main__":
    main()
