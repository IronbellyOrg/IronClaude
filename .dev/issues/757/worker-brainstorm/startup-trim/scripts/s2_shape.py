"""S2: structure of api-request-shape / api-request-blob / api-request entries (keys and sizes only, short heads)."""

import json
import sys


def walk(x, path="", depth=0, maxdepth=5):
    if depth > maxdepth:
        return
    if isinstance(x, dict):
        for k, v in x.items():
            s = len(json.dumps(v))
            head = ""
            if isinstance(v, str):
                head = repr(v[:70])
            print("  " * depth + f"{path}.{k} [{type(v).__name__}] len={s} {head}")
            if isinstance(v, (dict, list)) and s > 300:
                walk(v, f"{path}.{k}", depth + 1, maxdepth)
    elif isinstance(x, list):
        print("  " * depth + f"{path} list n={len(x)}")
        for i, v in enumerate(x[:6]):
            s = len(json.dumps(v))
            head = repr(v[:70]) if isinstance(v, str) else (repr(json.dumps(v)[:90]))
            print("  " * depth + f"{path}[{i}] len={s} {head}")
            if isinstance(v, (dict, list)) and s > 300:
                walk(v, f"{path}[{i}]", depth + 1, maxdepth)


p = sys.argv[1]
with open(p, errors="replace") as fh:
    for i, line in enumerate(fh):
        e = json.loads(line)
        if e.get("type", "").startswith("api-request"):
            print("=== line", i, e["type"], len(line))
            walk({k: v for k, v in e.items()}, "", 0, int(sys.argv[2]) if len(sys.argv) > 2 else 3)
        if e.get("type") == "assistant":
            break
