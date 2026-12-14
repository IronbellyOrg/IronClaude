"""Persist the two reviewer replies (last assistant text of each agent transcript) as reviewer cards.

The orchestrator writes the cards (reviewers have no Write tool). Reply text is copied verbatim; the
only additions are the header lines persona / model_class / model (pin from panel/resolution.json) and
model_observed (what the reviewer reported about itself).
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
TASKS = Path(sys.argv[2])
AGENTS = {1: sys.argv[3], 2: sys.argv[4]}
res = json.loads((OUT / "panel" / "resolution.json").read_text())["reviewers"]
PERSONA = {1: "analyzer", 2: "qa"}
# from each card's reviewer_model_self_report line; reviewer 2 reported a different vendor and no model id
OBSERVED = {1: "claude-gw-tier1b", 2: "unknown (self-report: OpenAI ChatGPT, model id not exposed)"}


def last_text(path):
    best = None
    for line in Path(path).read_text().splitlines():
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        msg = obj.get("message") if isinstance(obj, dict) else None
        if not isinstance(msg, dict) or msg.get("role") != "assistant":
            continue
        content = msg.get("content")
        if isinstance(content, str):
            best = content
        elif isinstance(content, list):
            texts = [b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"]
            if texts:
                best = "\n".join(texts)
    return best


(OUT / "reviewer-cards").mkdir(exist_ok=True)
(OUT / "panel" / "cards").mkdir(exist_ok=True)
for n in (1, 2):
    text = last_text(TASKS / f"{AGENTS[n]}.output")
    assert text and "## Findings block" in text, n
    r = res[n - 1]
    header = (f"persona: {PERSONA[n]}\nmodel_class: {r['launch']}\nmodel: {r['model']}\n"
              f"model_observed: {OBSERVED[n]}\n\n")
    (OUT / "reviewer-cards" / f"reviewer-{n}-card.yaml").write_text(header + text.rstrip() + "\n")
    block = text[text.index("## Findings block"):]
    (OUT / "panel" / "cards" / f"reviewer-{n}.md").write_text(header + block.rstrip() + "\n")
    print(n, PERSONA[n], r["launch"], r["model"], "reply lines:", len(text.splitlines()), "block lines:", len(block.splitlines()))
