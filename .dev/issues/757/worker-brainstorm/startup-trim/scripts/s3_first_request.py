"""S3: resolve the first api-request of a transcript (shape + tail blobs) and print every block with its size and a 80-char head."""

import json
import sys


def load(p):
    shapes, blobs, reqs, first_asst = {}, {}, [], None
    with open(p, errors="replace") as fh:
        for line in fh:
            if '"api-request' not in line[:200] and '"assistant"' not in line[:400] and '"type":"assistant"' not in line:
                pass
            try:
                e = json.loads(line)
            except ValueError:
                continue
            t = e.get("type")
            if t == "api-request-shape":
                shapes[e["shapeHash"]] = e["shape"]
            elif t == "api-request-blob":
                blobs[e["hash"]] = e["message"]
            elif t == "api-request":
                reqs.append(e)
            elif t == "assistant" and first_asst is None:
                first_asst = e
            if first_asst is not None and reqs:
                break
    return shapes, blobs, reqs, first_asst


if __name__ == "__main__":
    p = sys.argv[1]
    shapes, blobs, reqs, a = load(p)
    r = reqs[0]
    print("querySource", r.get("querySource"), "params", json.dumps(r.get("params"))[:300])
    print("tail", json.dumps(r.get("tail"))[:400])
    print("cacheControl", json.dumps(r.get("cacheControl"))[:300])
    print("asst requestRef", a.get("requestRef"), "usage", json.dumps(a["message"].get("usage"))[:400])
    sh = shapes.get(r["shapeHash"], {})
    print("shape keys", list(sh.keys()))
    for i, b in enumerate(sh.get("system", [])):
        print(f"SYS[{i}] len={len(b.get('text',''))} {b.get('text','')[:80]!r}")
    tools = sh.get("tools", [])
    tot = 0
    for t in tools:
        s = len(json.dumps(t))
        tot += s
        print(f"TOOL {t.get('name')} json={s} desc={len(t.get('description',''))} keys={list(t.keys())}")
    print("TOOLS total json chars", tot, "n", len(tools))
    for k, v in sh.items():
        if k not in ("system", "tools"):
            print("SHAPE other", k, len(json.dumps(v)), json.dumps(v)[:200])
    for h in r.get("tail", []):
        hh = h if isinstance(h, str) else json.dumps(h)
        m = blobs.get(h) if isinstance(h, str) else None
        if m is None:
            print("TAIL item (not blob)", hh[:200])
            continue
        c = m.get("content")
        if isinstance(c, str):
            print(f"MSG role={m.get('role')} str len={len(c)} {c[:80]!r}")
        else:
            for b in c:
                txt = b.get("text") if isinstance(b.get("text"), str) else json.dumps(b)
                print(f"MSG role={m.get('role')} block={b.get('type')} len={len(txt)} {txt[:100]!r}")
