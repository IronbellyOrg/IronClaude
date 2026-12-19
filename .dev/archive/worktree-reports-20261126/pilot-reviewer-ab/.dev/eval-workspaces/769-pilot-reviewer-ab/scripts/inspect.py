"""Print the turn structure of one transcript (names, sizes, model, usage). No message text beyond 80 chars of a tool result."""
import json, sys
for l in open(sys.argv[1]):
    e = json.loads(l); t = e.get("type")
    side = e.get("isSidechain"); aid = e.get("agentId")
    if t in ("assistant", "user"):
        m = e["message"]; c = m.get("content")
        if isinstance(c, str): print(t, side, aid, "STR", len(c)); continue
        for b in c:
            bt = b.get("type")
            if bt == "tool_use": print(t, side, aid, "tool_use", b["name"], json.dumps(b["input"])[:100])
            elif bt == "tool_result": print(t, side, aid, "tool_result", len(json.dumps(b.get("content"))))
            else: print(t, side, aid, bt, len(json.dumps(b)), m.get("model"), json.dumps(m.get("usage"))[:160] if t == "assistant" else "")
    elif t == "api-request": print("REQ", e.get("querySource"), e.get("shapeHash"), "tail", len(e.get("tail", [])), [k for k in e if k not in ("tail", "type")])
