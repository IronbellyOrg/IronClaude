"""Assemble scoring-record.json from the two independent passes (+ my reconciliation rows).

Step "diff": uv run python assemble_scoring.py diff      -> prints disagreements per variant
Step "build": uv run python assemble_scoring.py build    -> reads reconcile.json, writes scoring-record.json
"""
import json
import pathlib
import sys

ADV = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/reflect/pre-remediationSourc-20261220234450/adversarial/adversarial")
IDS = [f"{p}-{i}" for p in ("COMP", "CORR", "STR", "CLR", "RISK", "INV") for i in range(1, 6)]
DIMS = {"COMP": "Completeness", "CORR": "Correctness", "STR": "Structure", "CLR": "Clarity", "RISK": "Risk Coverage", "INV": "Invariant & Edge Case Coverage"}
p1 = json.loads((ADV / "scoring-pass-1.json").read_text())
p2 = json.loads((ADV / "scoring-pass-2.json").read_text())
V = ["variant-1", "variant-2"]


def by_id(rows):
    d = {r["id"]: r for r in rows}
    assert list(d) == IDS or set(d) == set(IDS) and len(rows) == 30, "bad id set"
    return d


mode = sys.argv[1]
dis = {}
for v in V:
    a, b = by_id(p1["rows"][v]), by_id(p2["rows"][v])
    dis[v] = [i for i in IDS if a[i]["verdict"] != b[i]["verdict"]]
if mode == "diff":
    for v in V:
        print(v, "pass1 MET", sum(r["verdict"] == "MET" for r in p1["rows"][v]), "pass2 MET", sum(r["verdict"] == "MET" for r in p2["rows"][v]), "disagree", dis[v])
        a, b = by_id(p1["rows"][v]), by_id(p2["rows"][v])
        for i in dis[v]:
            print(f"  [{v} {i}] P1={a[i]['verdict']}: {a[i]['evidence'][:260]!r}\n      P2={b[i]['verdict']}: {b[i]['evidence'][:260]!r}")
else:
    rec = json.loads((ADV / "reconcile.json").read_text())
    quant = json.loads((ADV / "quant-metrics.json").read_text())
    variants = []
    all_inv = {}
    for v in V:
        a, b = by_id(p1["rows"][v]), by_id(p2["rows"][v])
        recon = []
        final = {}
        for i in IDS:
            if i in dis[v]:
                r = rec[v][i]
                recon.append({"id": i, "claim": r["claim"], "evidence": r["evidence"], "verdict": r["verdict"],
                              "pass_1_evidence": a[i]["evidence"], "pass_2_evidence": b[i]["evidence"]})
                final[i] = r["verdict"]
            else:
                final[i] = a[i]["verdict"]
        sub = {name: sum(final[f"{k}-{n}"] == "MET" for n in range(1, 6)) for k, name in DIMS.items()}
        total = sum(sub.values())
        q = quant[v]["quant_score"]
        variants.append({"id": v, "pass_1": p1["rows"][v], "pass_2": p2["rows"][v], "reconciliation": recon,
                         "subtotals": sub, "total_met": total, "denominator": 30, "qual_score": total / 30,
                         "quant_score": q, "variant_score": 0.5 * q + 0.5 * total / 30,
                         "eligible": sub["Invariant & Edge Case Coverage"] >= 1})
        all_inv[v] = sub["Invariant & Edge Case Coverage"]
    suspended = all(x == 0 for x in all_inv.values())
    elig = [x for x in variants if x["eligible"] or suspended]
    sel = max(elig, key=lambda x: (x["variant_score"], -V.index(x["id"])))["id"]
    record = {"schema": "adversarial-scoring/1", "variants": variants, "floor_suspended": suspended,
              "floor_warning": "Edge case floor suspended: no variant meets minimum coverage" if suspended else None,
              "selected_base": sel}
    (ADV / "scoring-record.json").write_text(json.dumps(record, indent=1))
    print("selected", sel, [(x["id"], x["total_met"], round(x["variant_score"], 4)) for x in variants], "suspended", suspended)
