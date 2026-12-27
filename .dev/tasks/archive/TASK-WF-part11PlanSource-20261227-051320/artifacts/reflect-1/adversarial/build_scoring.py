"""Build scoring-record.json from pass 1 (below), pass2.json and tie.json."""

import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = Path.home() / ".claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py"
RUBRIC = runpy.run_path(str(SKILL))["load_rubric"]()
NONE = "No evidence found: searched every field and finding of the card"

# Criteria met in pass 1, with the card text that shows it; every other ID is NOT MET.
PASS1 = {
    "variant-1": {
        "COMP-2": "F4: '_copy_tree accepts backups=None; the plan's helper appends to the caller's list'",
        "COMP-3": "F1: 'install_hooks.py:307 also calls it and the plan forbids changing that file'",
        "CORR-1": "F1 cites src/superclaude/cli/install_hooks.py:307, confirmed by a code search",
        "CORR-3": "all four findings use the plan's own names (backup_if_differs, _copy_tree, Task 2)",
        "CORR-4": "F1 to F4 make separate claims; none opposes another",
        "CORR-5": "F1 gives the reason: 'so the check cannot pass'",
        "STR-1": "the blocking finding F1 is listed before the three minor ones",
        "STR-2": "every finding row has the same id, severity, blocking, claim shape",
        "STR-3": "one finding per row (F1 to F4)",
        "STR-5": "YAML card with persona, model_class, model, findings",
        "CLR-1": "claims are direct, for example 'the check cannot pass'",
        "CLR-2": "F3 names tests/cli/test_install_failures.py",
        "CLR-3": "each finding is one claim",
        "INV-3": "F4 names a missing None guard: 'without saying how None is handled'",
        "INV-5": "F1 covers the effect of the hook installer on the plan's one-caller check",
    },
    "variant-2": {
        "COMP-3": "F1: 'the excluded hook installer calls it'",
        "CORR-3": "uses the plan's names (backup_if_differs, make test, install_keep.py)",
        "CORR-4": "F1 to F3 make separate claims",
        "CORR-5": "F1 to F3 each give a reason",
        "STR-2": "every finding row has the same shape",
        "STR-3": "one finding per row",
        "STR-5": "YAML card with persona, model_class, model, findings",
        "CLR-1": "claims are direct",
        "CLR-2": "F1 names line 56 and install_hooks.py:307",
        "CLR-3": "each finding is one claim",
    },
}
QUANT = {
    "variant-1": (4 / 9) * 0.30 + 0.25 + 0.15 + 0.15 + (4 / 5) * 0.15,
    "variant-2": (2 / 9) * 0.30 + 0.25 + 0.15 + 0.15 + 0.15,
}

second = json.loads((HERE / "pass2.json").read_text())
tie_path = HERE / "tie.json"
tie = json.loads(tie_path.read_text()) if tie_path.exists() else {}


def row(key, name, verdict, evidence):
    claim = f"{RUBRIC[key]['criterion']}: {verdict.lower()} in {name}"
    return {"id": key, "claim": claim, "verdict": verdict, "evidence": evidence}


variants, open_points = [], []
for name, met in PASS1.items():
    one = {
        k: row(k, name, "MET" if k in met else "NOT MET", met.get(k, NONE))
        for k in RUBRIC
    }
    two = {k: row(k, name, *second[name][k]) for k in RUBRIC}
    reconciliation, final = [], dict(one)
    for k in RUBRIC:
        if one[k]["verdict"] == two[k]["verdict"]:
            continue
        if k not in tie.get(name, {}):
            open_points.append(
                (name, k, one[k]["verdict"], one[k]["evidence"], two[k]["evidence"])
            )
            continue
        final[k] = row(k, name, *tie[name][k])
        reconciliation.append(
            final[k]
            | {
                "pass_1_evidence": one[k]["evidence"],
                "pass_2_evidence": two[k]["evidence"],
            }
        )
    subtotals = dict.fromkeys((v["dimension"] for v in RUBRIC.values()), 0)
    for k, r in final.items():
        subtotals[RUBRIC[k]["dimension"]] += r["verdict"] == "MET"
    total = sum(subtotals.values())
    invariant = subtotals["Invariant & Edge Case Coverage"]
    variants.append(
        {
            "id": name,
            "pass_1": list(one.values()),
            "pass_2": list(two.values()),
            "reconciliation": reconciliation,
            "subtotals": subtotals,
            "total_met": total,
            "denominator": 30,
            "qual_score": total / 30,
            "quant_score": QUANT[name],
            "variant_score": (QUANT[name] + total / 30) / 2,
            "eligible": invariant >= 1,
        }
    )

if open_points:
    for point in open_points:
        print(" | ".join(point))
    raise SystemExit(f"{len(open_points)} disagreements need tie.json")

suspended = not any(v["eligible"] for v in variants)
for v in variants:
    v["eligible"] = v["eligible"] or suspended
record = {
    "schema": "adversarial-scoring/1",
    "variants": variants,
    "floor_suspended": suspended,
    "floor_warning": (
        "Edge case floor suspended: no variant meets minimum coverage"
        if suspended
        else None
    ),
    "selected_base": max(
        (v for v in variants if v["eligible"]), key=lambda v: v["variant_score"]
    )["id"],
}
(HERE / "scoring-record.json").write_text(json.dumps(record, indent=1) + "\n")
for v in variants:
    print(v["id"], v["total_met"], round(v["variant_score"], 4), v["eligible"],
          len(v["reconciliation"]))
print("selected", record["selected_base"])
