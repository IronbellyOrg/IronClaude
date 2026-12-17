"""S11: checks used by the report.
(1) presence of harness-optional tool families by query source and by day;
(2) system prompt size by agent type (subagents) vs the agent file body on disk;
(3) by-difference check: Claude-model sessions of agent types with few tools vs many tools;
(4) start-up tokens on Claude vs non-Claude models; (5) sessions with no instruction files."""

import json
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

rows = [json.loads(l) for l in open(sys.argv[1])]
rows = [r for r in rows if "parts" in r and r.get("s0")]
cal = json.load(open(sys.argv[2]))


def ratio(m):
    return (cal.get(m) or {}).get("chars_per_token_overall_median") or 2.72


fam = ["Artifact", "DesignSync", "Workflow", "Monitor", "AskUserQuestion", "CronCreate", "ScheduleWakeup", "SendMessage", "EnterWorktree"]
print("(1) presence by querySource class")
bucket = defaultdict(Counter)
for r in rows:
    qs = r.get("querySource") or "?"
    qs = "agent:custom:*" if qs.startswith("agent:custom") else qs
    bucket[qs]["n"] += 1
    for f in fam:
        bucket[qs][f] += f in r["tools"]
for qs, c in sorted(bucket.items(), key=lambda kv: -kv[1]["n"]):
    print(f"  {qs:45s} n={c['n']:5d} " + " ".join(f"{f}={c[f]}" for f in fam))
print("(1b) Artifact presence by day (main | sub)")
day = defaultdict(Counter)
for r in rows:
    d = (r.get("ts") or "")[:10]
    k = "sub" if r["sub"] else "main"
    day[d][k] += 1
    day[d][k + "_art"] += "Artifact" in r["tools"]
for d in sorted(day)[-30:]:
    c = day[d]
    print(f"  {d} main {c['main_art']}/{c['main']}  sub {c['sub_art']}/{c['sub']}")

print("(2) system prompt tokens by agent type (Claude-model sessions only), vs agent .md body chars on disk")
AG = Path.home() / ".claude" / "agents"
by = defaultdict(list)
for r in rows:
    if r["sub"] and str(r.get("model", "")).startswith("claude"):
        by[r.get("agentType")].append(r["parts"]["system_prompt"])
tot_sp = defaultdict(float)
for r in rows:
    if r["sub"]:
        tot_sp[r.get("agentType")] += r["parts"]["system_prompt"] / ratio(r.get("model"))
nsub = sum(1 for r in rows if r["sub"])
for a, v in sorted(by.items(), key=lambda kv: -tot_sp[kv[0]])[:25]:
    f = AG / f"{a}.md"
    body = None
    if f.exists():
        t = f.read_text(errors="replace")
        m = re.match(r"^---\n.*?\n---\n", t, re.S)
        body = len(t) - (m.end() if m else 0)
    print(f"  {str(a):28s} n_claude={len(v):5d} sys_chars_median={int(st.median(v)):6d} tokens~{int(st.median(v)/2.72):5d} disk_body_chars={body} fleet_mean_contrib_tokens_per_sub_session={tot_sp[a]/nsub:.0f}")
print("  main sessions system prompt chars median", st.median(r["parts"]["system_prompt"] for r in rows if not r["sub"]))

print("(3) by difference: Claude-model subagents, few tools vs many")
cl = [r for r in rows if r["sub"] and str(r.get("model", "")).startswith("claude")]
few = [r for r in cl if r["n_tools"] <= 5]
many = [r for r in cl if r["n_tools"] >= 55]
for lab, g in (("<=5 tools", few), (">=55 tools", many)):
    print(f"  {lab}: n={len(g)} s0_median={st.median(r['s0'] for r in g):.0f} tools_chars_median={st.median(r['chars_tools'] for r in g):.0f} text_chars_median={st.median(r['chars_text'] for r in g):.0f}")
if few and many:
    ds0 = st.median(r['s0'] for r in many) - st.median(r['s0'] for r in few)
    dtc = st.median(r['chars_tools'] for r in many) - st.median(r['chars_tools'] for r in few)
    dtx = st.median(r['chars_text'] for r in many) - st.median(r['chars_text'] for r in few)
    print(f"  difference: s0 {ds0:.0f} tokens; tools chars {dtc:.0f}; text chars {dtx:.0f}; implied chars/token if text diff at 2.8: tools {dtc/(ds0 - dtx/2.8):.2f}")

print("(4) start-up tokens by model family")
for lab, g in (("claude", [r for r in rows if str(r.get('model','')).startswith('claude')]), ("other", [r for r in rows if not str(r.get('model','')).startswith('claude')])):
    for k in (False, True):
        v = sorted(r["s0"] for r in g if r["sub"] == k)
        if v:
            print(f"  {lab:7s} {'sub ' if k else 'main'} n={len(v):5d} p10={v[len(v)//10]} median={v[len(v)//2]} p90={v[len(v)*9//10]}")

print("(5) sessions with no instruction files:", sum(1 for r in rows if not r["parts"].get("instr:files")))
noinst = [r for r in rows if not r["parts"].get("instr:files")]
print("   projects", Counter(r["project"] for r in noinst).most_common(5))

print("(6) reminder:other presence main", sum(1 for r in rows if not r["sub"] and r["parts"].get("reminder:other")), "median chars when present",
      st.median([r["parts"]["reminder:other"] for r in rows if not r["sub"] and r["parts"].get("reminder:other")] or [0]))
print("(7) querySource of main sessions", Counter(r.get("querySource") for r in rows if not r["sub"]).most_common(6))
print("(8) output style in subagents by agentType", Counter(r.get("agentType") for r in rows if r["sub"] and r["parts"].get("sysmsg:style")).most_common(8))
print("(9) Artifact in subagents by model family", Counter((str(r.get('model','')).startswith('claude'), 'Artifact' in r['tools']) for r in rows if r['sub']))
