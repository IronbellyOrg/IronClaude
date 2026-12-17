"""S4: offsets of section markers inside the role=system message(s) of the first request (sizes and 80-char heads only)."""

import json
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from s3_first_request import load  # noqa: E402

MARK = re.compile(r"^(SessionStart|SubagentStart|UserPromptSubmit|The following skills|Available agent types|When you launch|# MCP Server Instructions|## \w+$|<system-reminder>|</system-reminder>|[A-Z ]+MODE ACTIVE|# [A-Z]|Deferred|The following deferred|<available-deferred-tools>|Output style|.*hook (success|additional context))")

p = sys.argv[1]
shapes, blobs, reqs, a = load(p)
r = reqs[0]
for h in r.get("tail", []):
    m = blobs.get(h)
    if not m:
        continue
    c = m["content"]
    texts = [c] if isinstance(c, str) else [b.get("text", "") for b in c]
    for t in texts:
        if m["role"] != "system" and len(t) < 2000:
            continue
        print(f"--- role={m['role']} len={len(t)}")
        off = 0
        for line in t.split("\n"):
            if MARK.match(line):
                print(f"  @{off:>7} {line[:90]!r}")
            off += len(line) + 1
