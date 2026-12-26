"""Write panel/cards/reviewer-<N>.md from the legacy cards and the calibrator replies.

Copies the findings block as the reviewer wrote it; changes no finding.
"""
import re
import sys
from pathlib import Path

out = Path(sys.argv[1])
CAL = {
    1: {"F1": 0.85, "F2": 0.86, "F3": 0.80, "F4": 0.74},  # reviewer-cards/reviewer-1-calibration.md
    2: {"F1": 0.82, "F2": 0.77},  # reviewer-cards/reviewer-2-calibration.md
}
for n, cal in CAL.items():
    text = (out / "reviewer-cards" / f"reviewer-{n}-card.yaml").read_text()
    header = text.split("\n\n", 1)[0]
    block = re.search(r"```findings-v2\n.*?\n```", text, re.S).group(0)
    ids = re.findall(r'"id":"([^"]+)"', block)
    assert ids == list(cal), (ids, list(cal))
    lines = "\n".join(f"    {k}: {v}" for k, v in cal.items())
    card = f"{header}\n\n## Findings block\n\n{block}\n\n```yaml\ncalibration:\n  per_finding:\n{lines}\n```\n"
    (out / "panel" / "cards" / f"reviewer-{n}.md").write_text(card)
    print(n, ids)
