"""Build reviewer-cards/reviewer-N-card.yaml (legacy path, read by the Wave 4 debate) and
panel/cards/reviewer-N.md (findings block + per-finding calibration) from the saved raw cards.

Usage: uv run python build_cards.py            -> cards without calibration
       uv run python build_cards.py --calib    -> also reads panel/calib-<N>.json and attaches it
The raw cards are the reviewers' replies saved verbatim; nothing in them is edited.
"""
import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
OUT = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450"
res = json.loads((OUT / "panel/resolution.json").read_text())
PERSONA = {1: "analyzer", 2: "qa"}
use_calib = "--calib" in sys.argv

summary = {}
for n in (1, 2):
    raw = (OUT / f"panel/raw/reviewer-{n}.raw.md").read_text()
    rv = res["reviewers"][n - 1]
    cls = rv["launch"]
    m = re.search(r"```findings-v2\n(.*?)\n```", raw, re.S)
    findings = [json.loads(l) for l in m.group(1).splitlines() if l.strip()] if m else []
    sr = re.search(r"^reviewer_model_self_report:\s*(.*)$", raw, re.M)
    selfrep = sr.group(1).strip() if sr else ""
    verdict = re.search(r"^## Verdict\s+(\w+)", raw, re.M).group(1)
    calib = None
    cf = OUT / f"panel/calib-{n}.json"
    if use_calib and cf.exists():
        calib = json.loads(cf.read_text())
    card = {
        "reviewer": n,
        "reviewer_id": rv["reviewer_id"],
        "persona": PERSONA[n],
        "model_class": cls,
        "model": rv["model"],
        "reviewer_model_self_report": selfrep,
        "verdict": verdict,
        "findings": findings,
        "card_markdown": raw,
    }
    if calib:
        card["calibrated_confidence"] = calib["calibrated_confidence"]
        card["calibration"] = {"per_finding": calib["per_finding"], "calibrator_class": calib.get("calibrator_class")}
    (OUT / f"reviewer-cards/reviewer-{n}-card.yaml").write_text(yaml.safe_dump(card, sort_keys=False, width=100000, allow_unicode=True))

    # panel card: header lines, blank, findings block section, then calibration yaml fence
    head = f"persona: {PERSONA[n]}\nmodel_class: {cls}\nmodel: {rv['model']}\n"
    if selfrep:
        head += f"model_observed: {selfrep}\n"
    block = "## Findings block\n\n```findings-v2\n" + "\n".join(json.dumps(f, separators=(",", ":")) for f in findings) + "\n```\n\n"
    block += f"reviewer_model_self_report: {selfrep}\n"
    if calib:
        pf = "\n".join(f"    {k}: {v}" for k, v in calib["per_finding"].items())
        block += f"\n```yaml\ncalibration:\n  per_finding:\n{pf}\n```\n"
    (OUT / f"panel/cards/reviewer-{n}.md").write_text(head + "\n" + block)
    summary[n] = {"findings": len(findings), "verdict": verdict, "self_report": selfrep, "calibrated": bool(calib)}
print(json.dumps(summary, indent=1))
