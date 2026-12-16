"""Build scoring-record.json from the two passes, the reconciliation rows and the quantitative layer.

Inputs (all in adversarial/adversarial/): scoring/pass{1,2}-variant-N.json, scoring/reconciliation.json
(object: variant id -> list of {id, claim, evidence, verdict}), quant-scores.json, debate-wins.json
(object: variant id -> number of diff points won in Step 2).
Outputs: scoring-record.json (for validate_scoring.py) and selection-detail.json (ranking, margin, tiebreaker).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
VARIANTS = ["variant-1", "variant-2", "variant-3"]
RUBRIC_TEXT = (
    Path.home() / ".claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md"
)
WARNING = "Edge case floor suspended: no variant meets minimum coverage"


def rubric() -> dict[str, str]:
    text = (
        RUBRIC_TEXT.read_text(encoding="utf-8")
        .split("## A.2 ", 1)[1]
        .split("## A.3 ", 1)[0]
    )
    out, dim = {}, None
    for line in text.splitlines():
        m = re.fullmatch(r"#### (.+) \(5 criteria\)", line)
        if m:
            dim = m[1]
        c = re.fullmatch(r"[1-5]\. \[([A-Z]+-[1-5])\] (.+)", line)
        if c:
            out[c[1]] = dim
    return out


def rows(path: Path) -> list[dict]:
    return [
        {k: r[k] for k in ("id", "claim", "evidence", "verdict")}
        for r in json.loads(path.read_text(encoding="utf-8"))
    ]


def main() -> int:
    dims = rubric()
    dim_names = list(dict.fromkeys(dims.values()))
    quant = json.loads((BASE / "quant-scores.json").read_text(encoding="utf-8"))
    wins = json.loads((BASE / "debate-wins.json").read_text(encoding="utf-8"))
    recon_all = json.loads(
        (BASE / "scoring" / "reconciliation.json").read_text(encoding="utf-8")
    )
    variants, detail = [], {}
    for v in VARIANTS:
        n = v.split("-")[1]
        p1 = rows(BASE / "scoring" / f"pass1-variant-{n}.json")
        p2 = rows(BASE / "scoring" / f"pass2-variant-{n}.json")
        m1, m2 = {r["id"]: r for r in p1}, {r["id"]: r for r in p2}
        diff = [i for i in dims if m1[i]["verdict"] != m2[i]["verdict"]]
        recon_rows = {r["id"]: r for r in recon_all.get(v, [])}
        if sorted(recon_rows) != sorted(diff):
            print(
                f"{v}: reconciliation ids {sorted(recon_rows)} != disagreements {sorted(diff)}"
            )
            return 1
        recon = []
        final = {}
        for i in dims:
            if i in diff:
                r = recon_rows[i]
                row = {
                    "id": i,
                    "claim": r["claim"],
                    "evidence": r["evidence"],
                    "verdict": r["verdict"],
                    "pass_1_evidence": m1[i]["evidence"],
                    "pass_2_evidence": m2[i]["evidence"],
                }
                recon.append(row)
                final[i] = row
            else:
                final[i] = m1[i]
        subtotals = {
            d: sum(final[i]["verdict"] == "MET" for i in dims if dims[i] == d)
            for d in dim_names
        }
        total = sum(subtotals.values())
        qual = total / 30
        q = quant[v]["quant_score"]
        inv = subtotals["Invariant & Edge Case Coverage"]
        variants.append(
            {
                "id": v,
                "pass_1": p1,
                "pass_2": p2,
                "reconciliation": recon,
                "subtotals": subtotals,
                "total_met": total,
                "denominator": 30,
                "qual_score": qual,
                "quant_score": q,
                "variant_score": (q + qual) / 2,
                "eligible": None,  # set below
            }
        )
        detail[v] = {
            "subtotals": subtotals,
            "total_met": total,
            "qual": qual,
            "quant": q,
            "combined": (q + qual) / 2,
            "invariant_met": inv,
            "correctness_met": subtotals["Correctness"],
            "debate_points_won": wins[v],
            "disagreements": diff,
        }
    suspended = all(detail[v]["invariant_met"] == 0 for v in VARIANTS)
    for item in variants:
        item["eligible"] = suspended or detail[item["id"]]["invariant_met"] >= 1
        detail[item["id"]]["eligible"] = item["eligible"]
    eligible = [v for v in VARIANTS if detail[v]["eligible"]]
    ranked = sorted(eligible, key=lambda v: -detail[v]["combined"])
    top = ranked[0]
    margin = (
        (detail[ranked[0]]["combined"] - detail[ranked[1]]["combined"])
        if len(ranked) > 1
        else 1.0
    )
    # Protocol A.4: the tiebreaker applies when the TOP TWO variants are within 0.05 of each other.
    tied = ranked[:2] if len(ranked) > 1 and margin < 0.05 else []
    tiebreaker = "not needed (top two differ by 0.05 or more)"
    if len(tied) > 1:
        tiebreaker = f"needed among {tied}: "
        by_debate = sorted(tied, key=lambda v: -detail[v]["debate_points_won"])
        if (
            detail[by_debate[0]]["debate_points_won"]
            > detail[by_debate[1]]["debate_points_won"]
        ):
            top = by_debate[0]
            tiebreaker += f"level 1 (debate points won): {by_debate[0]}"
        else:
            best = [
                v
                for v in tied
                if detail[v]["debate_points_won"]
                == detail[by_debate[0]]["debate_points_won"]
            ]
            by_corr = sorted(best, key=lambda v: -detail[v]["correctness_met"])
            if (
                detail[by_corr[0]]["correctness_met"]
                > detail[by_corr[1]]["correctness_met"]
            ):
                top = by_corr[0]
                tiebreaker += (
                    f"level 1 tied, level 2 (correctness criteria met): {by_corr[0]}"
                )
            else:
                top = [v for v in VARIANTS if v in best][0]
                tiebreaker += f"levels 1 and 2 tied, level 3 (input order): {top}"
    record = {
        "schema": "adversarial-scoring/1",
        "variants": variants,
        "floor_suspended": suspended,
        "floor_warning": WARNING if suspended else None,
        "selected_base": top,
    }
    (BASE / "scoring-record.json").write_text(
        json.dumps(record, indent=1) + "\n", encoding="utf-8"
    )
    (BASE / "selection-detail.json").write_text(
        json.dumps(
            {
                "ranking": ranked,
                "margin": margin,
                "tiebreaker": tiebreaker,
                "selected": top,
                "detail": detail,
            },
            indent=1,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "selected": top,
                "margin": round(margin, 6),
                "tiebreaker": tiebreaker,
                "combined": {v: round(detail[v]["combined"], 6) for v in VARIANTS},
                "totals": {v: detail[v]["total_met"] for v in VARIANTS},
            },
            indent=1,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
