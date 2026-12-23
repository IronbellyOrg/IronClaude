"""Write return-contract.yaml and metrics.json of the second review from the first review's files (same keys) with this run's values."""
import json
import sys
from pathlib import Path

import yaml

R1 = Path(sys.argv[1])
R2 = Path(sys.argv[2])
c = yaml.safe_load((R1 / "return-contract.yaml").read_text())
base = "/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/reflect/" + R2.name
c.update(
    {
        "report_path": f"{base}/REPORT.md",
        "audit_log_path": f"{base}/audit.log",
        "confidence_calibrated": 0.68,
        "escalation_rule_matched": 4,
        "coverage_pct": 1.0,
        "coverage_pct_union": 0.9322,
        "coverage_degraded": "parsed-sparse",
        "unmapped_requirements": [],
        "unmapped_requirements_union": ["INF-005", "INF-034", "INF-037", "INF-047"],
        "input_sha256": {
            "tasklist": "243a97848277498f451c02371fd12cbe0908f71e28151c5bff90e1b614c169bb",
            "spec": "df9256a1c9e00f33154e35a9cbdd5b2b5b6240e2dc9896f98ed03102194e5794",
        },
        "input_tree_sha256": "cc1b06deee63ffbee54db5a891e15d618829c71c8f138a07affda164f4a9b9a5",
        "input_tree_file_count": 2,
        "input_tree_snapshot_path": f"{base}/artifacts/input-snapshot.yaml",
        "input_drift_detected": False,
        "input_drift_diff": None,
        "citations_total": 122,
        "citations_revalidated": 122,
        "citations_dropped": 0,
        "citations_dropped_extrapolated": 0,
        "citations_inferred": 1,
        "reviewer_cards": [f"{base}/reviewer-cards/reviewer-1-card.yaml", f"{base}/reviewer-cards/reviewer-2-card.yaml"],
        "adversarial_artifacts_dir": f"{base}/adversarial/adversarial",
        "adversarial_convergence_score": 0.952,
        "finding_counts": {"blocking": 11, "label_high": 0, "medium": 5, "note": 4},
    }
)
(R2 / "return-contract.yaml").write_text(yaml.safe_dump(c, sort_keys=False, width=1000))

m = json.loads((R1 / "metrics.json").read_text())
m.update(
    {
        "run_id": "20261222T205009Z-pre-designSpecR1",
        "calibration": {"calibrator_diversity": "full", "calibrated_confidence_initial": 0.68, "calibrated_confidence_final": 0.79},
        "evidence_validator": {
            "ran": True,
            "citations_total": 122,
            "citations_revalidated": 122,
            "citations_dropped": 0,
            "citations_dropped_extrapolated": 0,
            "drop_rate": 0.0,
            "budget_policy": "full_reread",
        },
        "adversarial": {"convergence_score": 0.952, "merge_method": "adversarial", "adversarial_unavailable": False, "fallback_path": None},
    }
)
(R2 / "metrics.json").write_text(json.dumps(m, separators=(",", ":")) + "\n")
print("ok", c["status"], c["finding_counts"], m["run_id"])
