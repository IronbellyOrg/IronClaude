"""Copy a reviewer's final message, word for word, out of its transcript into raw-cards/."""
import json
import os
import sys

transcript, dest = sys.argv[1], sys.argv[2]
last = None
model = None
for line in open(transcript):
    try:
        row = json.loads(line)
    except ValueError:
        continue
    msg = row.get("message") or {}
    if row.get("type") == "assistant" and isinstance(msg.get("content"), list):
        text = "\n".join(b.get("text", "") for b in msg["content"] if b.get("type") == "text")
        if "## Findings block" in text:
            last = text
            model = msg.get("model")
assert last, "no message with a findings block"
os.makedirs(os.path.dirname(dest), exist_ok=True)
open(dest, "w").write(last if last.endswith("\n") else last + "\n")
print("model_observed:", model, "lines:", len(last.splitlines()))
