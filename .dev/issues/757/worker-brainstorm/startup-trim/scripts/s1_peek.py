"""S1: structure of the entries before the first assistant response in a transcript (types and sizes, 60-char heads only)."""

import json
import sys
from pathlib import Path


def heads(c):
    if isinstance(c, str):
        return [("str", len(c), c[:60].replace("\n", " "))]
    out = []
    for b in c or []:
        if isinstance(b, dict):
            t = b.get("type")
            txt = b.get("text") or b.get("content") or ""
            if not isinstance(txt, str):
                txt = json.dumps(txt)
            out.append((t, len(txt), txt[:60].replace("\n", " ")))
    return out


for p in sys.argv[1:]:
    print("=====", p)
    with open(p, errors="replace") as fh:
        for i, line in enumerate(fh):
            e = json.loads(line)
            t = e.get("type")
            keys = sorted(k for k in e if k not in ("message", "uuid", "parentUuid", "sessionId", "timestamp", "cwd", "version", "gitBranch", "userType", "isSidechain"))
            m = e.get("message") or {}
            att = e.get("attachment")
            info = ""
            if att:
                s = json.dumps(att)
                info = f"attachment.type={att.get('type')} len={len(s)} head={s[:80]!r}"
            elif t in ("user", "assistant"):
                info = repr(heads(m.get("content")))[:400]
                if t == "assistant":
                    info += " usage=" + json.dumps(m.get("usage", {}))[:300]
            elif t == "system":
                info = f"subtype={e.get('subtype')} len={len(json.dumps(e))} {str(e.get('content',''))[:80]!r}"
            else:
                info = f"len={len(line)}"
            print(i, t, keys, info)
            if t == "assistant":
                break
            if i > 80:
                break
