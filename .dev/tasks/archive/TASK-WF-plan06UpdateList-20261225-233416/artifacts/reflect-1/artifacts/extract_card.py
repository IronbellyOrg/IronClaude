"""Save a reviewer's final reply (read from its session record) as a card file with the orchestrator's header.

The reply shown to the orchestrator is cut off and a follow-up message to a helper is blocked, so the
full text is taken from the record. Run: uv run python extract_card.py <record.jsonl> <out> <persona> <class> <pinned model>
With out "-" the text is printed and no header is added.
"""
import json
import sys

record, out, persona, klass, pinned = (sys.argv[1:] + ["", "", ""])[:5]
text, model = "", ""
for line in open(record, encoding="utf-8"):
    try:
        row = json.loads(line)
    except ValueError:
        continue
    msg = row.get("message") or {}
    if row.get("type") == "assistant" and isinstance(msg.get("content"), list):
        parts = [c.get("text", "") for c in msg["content"] if c.get("type") == "text"]
        if any(p.strip() for p in parts):
            text, model = "\n".join(parts), msg.get("model", "")
if out == "-":
    print("model_observed:", model)
    print(text)
    sys.exit(0)
head = f"persona: {persona}\nmodel_class: {klass}\nmodel: {pinned}\n"
if model and model != pinned:
    head += f"model_observed: {model}\n"
open(out, "w", encoding="utf-8").write(head + "\n" + text.rstrip() + "\n")
print("saved", out, "observed", model, "chars", len(text), "has block", "```findings-v2" in text)
