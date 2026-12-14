"""Replace reviewer 1's findings block with the one its bounded re-ask returned (card body untouched)."""
import json
import sys
from pathlib import Path

OUT, TASKS, AGENT = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]


def last_text(path):
    best = None
    for line in Path(path).read_text().splitlines():
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        msg = obj.get("message") if isinstance(obj, dict) else None
        if isinstance(msg, dict) and msg.get("role") == "assistant" and isinstance(msg.get("content"), list):
            texts = [b.get("text", "") for b in msg["content"] if isinstance(b, dict) and b.get("type") == "text"]
            if texts:
                best = "\n".join(texts)
    return best


new = last_text(TASKS / f"{AGENT}.output")
assert new and new.lstrip().startswith("## Findings block"), "re-ask reply is not a findings block"
new = new[new.index("## Findings block"):].rstrip() + "\n"

card = OUT / "reviewer-cards" / "reviewer-1-card.yaml"
old = card.read_text()
(OUT / "panel" / "notes.md").write_text(
    "# Panel notes\n\n- reviewer-1 first findings block was invalid (citation quote under 12 characters, plus a stray empty findings-v1 fence); "
    "one bounded re-ask for the block only returned the block now in the card. Original block kept below.\n\n```text\n"
    + old[old.index("## Findings block"):] + "```\n")
body = old[:old.index("## Findings block")]
card.write_text(body + new)
header = body[:body.index("# Reflect Reviewer")]
(OUT / "panel" / "cards" / "reviewer-1.md").write_text(header + new)
print("spliced", len(new.splitlines()), "lines")
