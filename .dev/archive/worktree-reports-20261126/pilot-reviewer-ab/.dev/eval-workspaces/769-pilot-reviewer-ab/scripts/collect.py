"""collect.py <agent> <tag> : read raw/<agent>/<tag>.json, find the subagent transcript, write runs/<agent>/<tag>.json (+ .out.txt).
Measures only sizes/counts/model/time from the transcript; the agent's final text is stored for the judge.
Cost units: fresh input 1.0, cache write 1.25, cache read 0.1, output 5.0 (usage de-duplicated by message id)."""
import glob, json, os, sys
from datetime import datetime
W = "/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab"
agent, tag = sys.argv[1], sys.argv[2]
raw = json.load(open(f"{W}/raw/{agent}/{tag}.json"))
sid = raw["session_id"]
cands = [p for p in glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}/subagents/agent-*.jsonl"))]
subs = []
for p in cands:
    meta = json.load(open(p.replace(".jsonl", ".meta.json")))
    if meta.get("agentType", "").startswith("ab-"):
        subs.append((p, meta))
rec = {"agent": agent, "tag": tag, "session_id": sid, "n_subagents": len(subs), "main_cost_usd": raw.get("total_cost_usd"),
       "main_wall_s": int(open(f"{W}/raw/{agent}/{tag}.wall").read()) if os.path.exists(f"{W}/raw/{agent}/{tag}.wall") else None}
if len(subs) != 1:
    rec["error"] = f"expected 1 subagent transcript, found {len(subs)}"
    json.dump(rec, open(f"{W}/runs/{agent}/{tag}.json", "w") if os.makedirs(f"{W}/runs/{agent}", exist_ok=True) is None else None, indent=1); print(rec["error"]); sys.exit(0)
path, meta = subs[0]
rec["transcript"] = path; rec["agentType"] = meta["agentType"]
msgs = {}; order = []; tool_calls = 0; first_user = None; ts = []
for l in open(path):
    e = json.loads(l)
    if e.get("timestamp"): ts.append(datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")))
    t = e.get("type")
    if t == "assistant":
        m = e["message"]; mid = m.get("id") or e.get("uuid")
        if mid not in msgs: order.append(mid); msgs[mid] = {"blocks": [], "usage": None, "model": m.get("model")}
        msgs[mid]["usage"] = m.get("usage"); msgs[mid]["model"] = m.get("model")
        for b in m.get("content", []):
            if b.get("type") == "tool_use": tool_calls += 1
            msgs[mid]["blocks"].append(b)
    elif t == "user" and first_user is None:
        c = e["message"]["content"]; first_user = c if isinstance(c, str) else "\n".join(b.get("text", "") for b in c if isinstance(b, dict))
u = lambda x, k: (x or {}).get(k) or 0
units = 0.0
for mid in order:
    us = msgs[mid]["usage"]
    units += u(us, "input_tokens") + 1.25 * u(us, "cache_creation_input_tokens") + 0.1 * u(us, "cache_read_input_tokens") + 5.0 * u(us, "output_tokens")
f = msgs[order[0]]["usage"]
rec.update(model=msgs[order[0]]["model"], models=sorted({msgs[m]["model"] for m in order}), turns=len(order), tool_calls=tool_calls,
           startup_tokens=u(f, "input_tokens") + u(f, "cache_creation_input_tokens") + u(f, "cache_read_input_tokens"),
           cost_units=round(units), wall_s=round((max(ts) - min(ts)).total_seconds(), 1) if ts else None,
           total_in=sum(u(msgs[m]["usage"], "input_tokens") + u(msgs[m]["usage"], "cache_creation_input_tokens") + u(msgs[m]["usage"], "cache_read_input_tokens") for m in order),
           total_out=sum(u(msgs[m]["usage"], "output_tokens") for m in order))
want = open(f"{W}/fixtures/{agent}/prompt.txt").read().strip()
rec["prompt_ok"] = bool(first_user) and want in first_user
txt = ""
for mid in reversed(order):
    txt = "\n".join(b["text"] for b in msgs[mid]["blocks"] if b.get("type") == "text").strip()
    if txt: break
rec["out_chars"] = len(txt)
os.makedirs(f"{W}/runs/{agent}", exist_ok=True)
open(f"{W}/runs/{agent}/{tag}.out.txt", "w").write(txt)
json.dump(rec, open(f"{W}/runs/{agent}/{tag}.json", "w"), indent=1)
print(json.dumps({k: rec[k] for k in ("tag", "model", "startup_tokens", "cost_units", "turns", "tool_calls", "wall_s", "prompt_ok", "out_chars")}))
