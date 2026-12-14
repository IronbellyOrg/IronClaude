"""Append the blind calibration of each reviewer card (C and per-finding confidences) to both card copies."""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
CAL = {
    1: (0.72, {"F1": 0.88, "F2": 0.85, "F3": 0.75, "F4": 0.55, "F5": 0.85, "F6": 0.80, "F7": 0.60}),
    2: (0.70, {"F1": 0.90, "F2": 0.88, "F3": 0.55}),
}
for n, (c, per) in CAL.items():
    rows = "\n".join(f"    {k}: {v:.2f}" for k, v in per.items())
    yaml_block = f"```yaml\ncalibration:\n  per_finding:\n{rows}\n```\n"
    panel = OUT / "panel" / "cards" / f"reviewer-{n}.md"
    panel.write_text(panel.read_text().rstrip() + "\n\n" + yaml_block)
    card = OUT / "reviewer-cards" / f"reviewer-{n}-card.yaml"
    card.write_text(card.read_text().rstrip() + "\n\n## Calibration (blind, calibrator class opus)\n\n"
                    f"calibrated_confidence_C: {c:.2f}\n\n" + yaml_block)
    print(n, c, len(per))
