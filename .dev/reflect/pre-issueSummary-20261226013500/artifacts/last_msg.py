"""Print the last assistant text message of a helper transcript, and the model that wrote it."""
import json
import sys

last = model = None
for line in open(sys.argv[1]):
    try:
        row = json.loads(line)
    except ValueError:
        continue
    msg = row.get("message") or {}
    if row.get("type") == "assistant" and isinstance(msg.get("content"), list):
        text = "\n".join(b.get("text", "") for b in msg["content"] if b.get("type") == "text")
        if text.strip():
            last, model = text, msg.get("model")
print("model_observed:", model)
print(last)
