"""Sizes only: tools present, the three Artifact tools' size, skills-listing size, in the first request of a transcript.
usage: measure.py <transcript.jsonl>"""
import json, sys
A = {"Artifact", "ArtifactComments", "ArtifactData"}
shapes, blobs, req = {}, {}, None
with open(sys.argv[1], errors="replace") as fh:
    for line in fh:
        try: e = json.loads(line)
        except ValueError: continue
        t = e.get("type")
        if t == "api-request-shape": shapes[e["shapeHash"]] = e["shape"]
        elif t == "api-request-blob": blobs[e["hash"]] = e["message"]
        elif t == "api-request" and req is None: req = e
        if t == "assistant" and req is not None: break
sh = shapes.get(req["shapeHash"], {}) if req else {}
tools = sh.get("tools", [])
names = [t.get("name") for t in tools]
art = {t["name"]: len(json.dumps(t)) for t in tools if t.get("name") in A}
texts = [b.get("text", "") for b in sh.get("system", [])]
for h in (req or {}).get("tail", []):
    m = blobs.get(h) if isinstance(h, str) else None
    if m:
        c = m.get("content")
        texts += [c] if isinstance(c, str) else [b.get("text", "") for b in c if isinstance(b.get("text"), str)]
sk = 0
for x in texts:
    i = x.find("The following skills are available")
    if i >= 0: sk += len(x) - i if False else len(x[i:].split("\n\n\n")[0]) if False else len(x[i:])
sysch = sum(len(x) for x in [b.get("text","") for b in sh.get("system", [])])
print(json.dumps({"file": sys.argv[1].split("/")[-1], "n_tools": len(names), "tools_json_chars": sum(len(json.dumps(t)) for t in tools),
  "artifact_tools_present": sorted(art), "artifact_json_chars": sum(art.values()), "artifact_by_tool": art,
  "skills_listing_chars_upper_bound": sk, "system_chars": sysch, "total_text_chars": sum(len(x) for x in texts)}))
