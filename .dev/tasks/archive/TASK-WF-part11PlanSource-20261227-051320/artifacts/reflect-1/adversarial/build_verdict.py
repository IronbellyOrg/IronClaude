"""Write merged-verdict.yaml and return-contract.yaml from merged-card.yaml."""

from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
LINES = {"F1": [56], "F2": [49, 51], "F3": [19], "F4": [57], "F5": [24]}


class Dumper(yaml.SafeDumper):
    pass


Dumper.add_representer(
    str,
    lambda d, s: d.represent_scalar(
        "tag:yaml.org,2002:str", s, style="|" if "\n" in s or "`" in s else None
    ),
)

findings = yaml.safe_load((HERE / "merged-card.yaml").read_text())["findings"]
for finding in findings:
    lines = LINES.get(finding["id"])
    if lines:
        texts = finding["recommended_fix"].split("\n")
        assert len(texts) == len(lines), finding["id"]
        finding["replaces_plan_lines"] = lines

verdict = {
    "merge_method": "adversarial",
    "verdict": "FAIL" if any(f["blocking"] for f in findings) else "PASS",
    "convergence_score": 1.0,
    "base_variant": "variant-1 (analyzer, claude-sonnet-5-6)",
    "source_cards": [
        "../reviewer-cards/reviewer-1-card.yaml",
        "../reviewer-cards/reviewer-2-card.yaml",
    ],
    "merged_findings": findings,
}
contract = {
    "return_contract": {
        "merged_output_path": str(HERE / "merged-card.yaml"),
        "convergence_score": 1.0,
        "artifacts_dir": str(HERE),
        "status": "success",
        "base_variant": verdict["base_variant"],
        "unresolved_conflicts": 0,
        "fallback_mode": False,
        "failure_stage": None,
        "invocation_method": "skill-direct",
        "unaddressed_invariants": [],
    }
}
for name, data in (("merged-verdict.yaml", verdict), ("return-contract.yaml", contract)):
    text = yaml.dump(data, Dumper=Dumper, sort_keys=False, width=10**6)
    (HERE / name).write_text(text)
    assert yaml.safe_load((HERE / name).read_text()) == data
print(verdict["verdict"], [(f["id"], f["grade"]) for f in findings])
