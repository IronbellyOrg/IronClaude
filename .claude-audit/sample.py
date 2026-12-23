"""Audit helper: draw the 10% spot-check sample and split it between validators."""

import random
from pathlib import Path

from tally import load

found = load()
rng = random.Random(20261223)
deletes = sorted(p for p, v in found.items() if v[0] == "DELETE")
review = sorted(p for p, v in found.items() if v[0] == "REVIEW" and "[wiring]" not in v[2])
keep = sorted(p for p, v in found.items() if v[0] == "KEEP")
sample = deletes + rng.sample(review, 66) + rng.sample(keep, 331 - len(deletes) - 66)
rng.shuffle(sample)
out = Path(".claude-audit/pass1/validation")
out.mkdir(exist_ok=True)
for i in range(6):
    rows = [f"- `{p}` | claimed {found[p][0]} | batch {found[p][1]:02d} | {found[p][2]}" for p in sample[i::6]]
    (out / f"sample-{i + 1}.md").write_text(
        f"# Spot-check sample {i + 1} of 6 ({len(rows)} findings)\n\n" + "\n".join(rows) + "\n"
    )
print(len(sample), "sampled:", len(deletes), "DELETE, 66 REVIEW,", len(sample) - len(deletes) - 66, "KEEP")
