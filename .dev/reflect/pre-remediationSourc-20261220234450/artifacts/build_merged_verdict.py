"""Write <output>/adversarial/merged-verdict.yaml by copying values from the adversarial return contract and the merged card.
Nothing is invented: the findings list is the merged card's own yaml block."""
import pathlib
import re

import yaml

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
OUT = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450"
rc = yaml.safe_load((OUT / "adversarial/adversarial/return-contract.yaml").read_text())["return_contract"]
merged = (OUT / "adversarial/merged-output.md").read_text()
block = re.search(r"```yaml\n(.*?)\n```", merged, re.S).group(1)
findings = yaml.safe_load(block)["merged_findings"]
doc = {
    "merge_method": "adversarial",
    "verdict": "FAIL",
    "verdict_basis": "one blocking merged finding (M1)",
    "convergence_score": rc["convergence_score"],
    "adversarial_status": rc["status"],
    "base_variant": rc["base_variant"],
    "merged_output_path": rc["merged_output_path"],
    "adversarial_artifacts_dir": rc["artifacts_dir"],
    "source_cards": [
        ".dev/reflect/pre-remediationSourc-20261220234450/reviewer-cards/reviewer-1-card.yaml",
        ".dev/reflect/pre-remediationSourc-20261220234450/reviewer-cards/reviewer-2-card.yaml",
    ],
    "unaddressed_invariants": rc["unaddressed_invariants"],
    "unresolved_conflicts": rc["unresolved_conflicts"],
    "merged_findings": findings,
}
(OUT / "adversarial/merged-verdict.yaml").write_text(yaml.safe_dump(doc, sort_keys=False, width=200, allow_unicode=True))
from collections import Counter
print(Counter(f["grade"] for f in findings), len(findings))
