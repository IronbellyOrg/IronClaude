"""Build panel/cards/reviewer-<N>.md from the raw cards: header, findings block, self-report, calibration."""
import re
import sys

O = sys.argv[1]
CARDS = {
    1: ("persona: analyzer\nmodel_class: sonnet\nmodel: claude-sonnet-5-6\nmodel_observed: claude-sonnet-5-6\n",
        0.81, {"F1": 0.76, "F2": 0.74, "F3": 0.57, "F4": 0.85, "F5": 0.70, "F6": 0.60}),
    2: ("persona: qa\nmodel_class: haiku\nmodel: claude-haiku-5-5\nmodel_observed: gpt-6.1-sol\n",
        0.63, {"F1": 0.65}),
}
for n, (header, card_c, per) in CARDS.items():
    raw = open(f"{O}/raw-cards/reviewer-{n}.md").read()
    block = re.search(r"```findings-v2\n.*?\n```", raw, re.S).group(0)
    report = re.search(r"^reviewer_model_self_report:.*$", raw, re.M).group(0)
    cal = "".join(f"    {k}: {v:.2f}\n" for k, v in per.items())
    open(f"{O}/panel/cards/reviewer-{n}.md", "w").write(
        f"{header}\n## Findings block\n{block}\n{report}\n\n```yaml\ncalibration:\n  card_C: {card_c:.2f}\n  per_finding:\n{cal}```\n"
    )
    print(n, block.count("\n") - 1, "findings")
