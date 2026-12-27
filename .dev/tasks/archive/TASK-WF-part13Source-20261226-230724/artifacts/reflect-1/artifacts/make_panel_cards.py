"""Write panel/cards/reviewer-<N>.md (header, the card's findings block, the calibrator's per-finding scores).
Run: uv run python make_panel_cards.py <output dir>
"""
import os
import re
import sys

O = sys.argv[1]
# per-finding confidences exactly as the two calibrators returned them
# (artifacts/calibrator-reviewer-1.md and artifacts/calibrator-reviewer-2.md)
CAL = {
    1: {"F1": 0.97, "F2": 0.90, "F3": 0.95, "F4": 0.93, "F5": 0.90, "F6": 0.45},
    2: {"F1": 0.97, "F2": 0.90, "F3": 0.55, "F4": 0.72},
}
os.makedirs(f"{O}/panel/cards", exist_ok=True)
for n, scores in CAL.items():
    card = open(f"{O}/reviewer-cards/reviewer-{n}-card.yaml", encoding="utf-8").read()
    header = card.split("\n\n", 1)[0]
    block = re.search(r"```findings-v2\n.*?\n```", card, flags=re.S).group(0)
    cal = "```yaml\ncalibration:\n  per_finding:\n" + "".join(f"    {k}: {v}\n" for k, v in scores.items()) + "```\n"
    open(f"{O}/panel/cards/reviewer-{n}.md", "w", encoding="utf-8").write(f"{header}\n\n## Findings block\n\n{block}\n\n\n{cal}")
    print("wrote reviewer", n, len(block))
