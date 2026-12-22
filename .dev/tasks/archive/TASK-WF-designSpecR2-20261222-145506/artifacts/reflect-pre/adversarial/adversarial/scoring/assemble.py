"""Assemble scoring-record.json from the two evaluation passes (run 2).

Usage (from the repo root):
  uv run python -I <this file> diff     # list per-criterion disagreements between pass 1 and pass 2
  uv run python -I <this file> build    # needs scoring/reconcile.json; writes ../scoring-record.json

pass-1.json holds V1 then V2 (input order), pass-2.json holds V2 then V1 (reverse order); rows are
matched by criterion ID, never by position. Subtotals, totals and scores are computed here from the
final verdicts only (pass 1 where the passes agree, the reconciliation verdict where they disagree).
No LLM judgement happens in this script.
"""
import json
import re
import sys
from pathlib import Path

D = Path(
    "/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/"
    "TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/adversarial/adversarial"
)
S = D / "scoring"
RUBRIC = Path.home() / ".claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md"
ORDER = ["V1", "V2"]
WARNING = "Edge case floor suspended: no variant meets minimum coverage"


def load_rubric():
    dims, cur, ids = {}, None, []
    for line in RUBRIC.read_text().splitlines():
        m = re.match(r"^#### (.+?) \(5 criteria\)", line)
        if m:
            cur = m.group(1)
            dims[cur] = []
            continue
        m = re.match(r"^\d+\. \[([A-Z]+-\d)\] ", line)
        if m and cur:
            dims[cur].append(m.group(1))
            ids.append(m.group(1))
    assert len(ids) == 30 and len(dims) == 6, (len(ids), len(dims))
    return dims, ids


def by_id(rows):
    out = {r["id"]: r for r in rows}
    assert len(out) == len(rows) == 30
    return out


def main(mode):
    dims, ids = load_rubric()
    p1 = json.loads((S / "pass-1.json").read_text())
    p2 = json.loads((S / "pass-2.json").read_text())
    quant = json.loads((S / "quant.json").read_text())
    dis = {}
    for v in ORDER:
        a, b = by_id(p1[v]), by_id(p2[v])
        dis[v] = [k for k in ids if a[k]["verdict"] != b[k]["verdict"]]
    if mode == "diff":
        for v in ORDER:
            a, b = by_id(p1[v]), by_id(p2[v])
            print(f"{v}: pass1 MET={sum(r['verdict']=='MET' for r in p1[v])} pass2 MET={sum(r['verdict']=='MET' for r in p2[v])} disagreements={dis[v]}")
            for k in dis[v]:
                print(f"  {k}: p1={a[k]['verdict']} | p2={b[k]['verdict']}")
                print(f"     p1 ev: {a[k]['evidence'][:300]}")
                print(f"     p2 ev: {b[k]['evidence'][:300]}")
        return
    rec_rows = json.loads((S / "reconcile.json").read_text())  # {"V1": [rows], "V2": [rows]}
    variants = []
    for v in ORDER:
        a, b = by_id(p1[v]), by_id(p2[v])
        recon = []
        res = {r["id"]: r for r in rec_rows.get(v, [])}
        assert set(res) == set(dis[v]), (v, sorted(res), dis[v])
        for k in dis[v]:
            r = res[k]
            recon.append(
                {
                    "id": k,
                    "claim": r["claim"],
                    "evidence": r["evidence"],
                    "verdict": r["verdict"],
                    "pass_1_evidence": a[k]["evidence"],
                    "pass_2_evidence": b[k]["evidence"],
                }
            )
        final = {k: (res[k] if k in res else a[k]) for k in ids}
        subtotals = {d: sum(final[k]["verdict"] == "MET" for k in keys) for d, keys in dims.items()}
        total = sum(subtotals.values())
        qual = total / 30
        q = quant[v]["quant_score"]
        inv_met = sum(final[k]["verdict"] == "MET" for k in ids if k.startswith("INV-"))
        variants.append(
            {
                "id": v,
                "pass_1": p1[v],
                "pass_2": p2[v],
                "reconciliation": recon,
                "subtotals": subtotals,
                "total_met": total,
                "denominator": 30,
                "qual_score": qual,
                "quant_score": q,
                "variant_score": (q + qual) / 2,
                "eligible": None,
                "_inv": inv_met,
            }
        )
    suspended = all(x["_inv"] == 0 for x in variants)
    for x in variants:
        x["eligible"] = suspended or x["_inv"] >= 1
    ranked = sorted((x for x in variants if x["eligible"]), key=lambda x: -x["variant_score"])
    record = {
        "schema": "adversarial-scoring/1",
        "variants": [{k: v for k, v in x.items() if k != "_inv"} for x in variants],
        "floor_suspended": suspended,
        "floor_warning": WARNING if suspended else None,
        "selected_base": ranked[0]["id"],
    }
    (D / "scoring-record.json").write_text(json.dumps(record, indent=2) + "\n")
    for x in variants:
        print(x["id"], "total", x["total_met"], "qual", round(x["qual_score"], 6), "quant", x["quant_score"], "score", round(x["variant_score"], 9), "inv_met", x["_inv"], "eligible", x["eligible"])
    print("margin", round(ranked[0]["variant_score"] - ranked[1]["variant_score"], 9), "selected", record["selected_base"])


main(sys.argv[1])
