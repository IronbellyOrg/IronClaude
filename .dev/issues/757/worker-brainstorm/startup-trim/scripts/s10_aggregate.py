"""S10: convert the per-session character measurements (s8 output) into tokens with the per-model measured
chars-per-token ratio (s7), and aggregate every part: presence, mean tokens per session (fleet, main, subagent),
p10/median/p90 when present, and share of the bill (start-up prefix cost: written once, read on every later turn,
as in m9). Also the residual (measured start-up tokens minus the sum of parts).
usage: s10_aggregate.py <s8.jsonl> <s7-calibration.json> <out.json>"""

import json
import statistics as st
import sys
from collections import defaultdict

FAMILY = {
    "Artifact": "Artifact tools (Artifact, ArtifactComments, ArtifactData)", "ArtifactComments": "Artifact tools (Artifact, ArtifactComments, ArtifactData)",
    "ArtifactData": "Artifact tools (Artifact, ArtifactComments, ArtifactData)",
    "DesignSync": "DesignSync tool",
    "Agent": "Agent tool", "SendMessage": "Team/messaging tools (SendMessage, ListAgents)", "ListAgents": "Team/messaging tools (SendMessage, ListAgents)",
    "Monitor": "Monitor tool", "CronCreate": "Scheduling tools (Cron*, ScheduleWakeup, PushNotification)", "CronDelete": "Scheduling tools (Cron*, ScheduleWakeup, PushNotification)",
    "CronList": "Scheduling tools (Cron*, ScheduleWakeup, PushNotification)", "ScheduleWakeup": "Scheduling tools (Cron*, ScheduleWakeup, PushNotification)",
    "PushNotification": "Scheduling tools (Cron*, ScheduleWakeup, PushNotification)", "Workflow": "Workflow tool",
    "EnterPlanMode": "Plan/worktree mode tools (Enter/ExitPlanMode, Enter/ExitWorktree)", "ExitPlanMode": "Plan/worktree mode tools (Enter/ExitPlanMode, Enter/ExitWorktree)",
    "EnterWorktree": "Plan/worktree mode tools (Enter/ExitPlanMode, Enter/ExitWorktree)", "ExitWorktree": "Plan/worktree mode tools (Enter/ExitPlanMode, Enter/ExitWorktree)",
    "AskUserQuestion": "AskUserQuestion tool",
    "Read": "Core file and shell tools (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)", "Write": "Core file and shell tools (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)",
    "Edit": "Core file and shell tools (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)", "Glob": "Core file and shell tools (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)",
    "Grep": "Core file and shell tools (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)", "Bash": "Core file and shell tools (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)",
    "NotebookEdit": "Core file and shell tools (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)",
    "WebFetch": "Web tools (WebFetch, WebSearch)", "WebSearch": "Web tools (WebFetch, WebSearch)",
    "ListMcpResourcesTool": "MCP resource tools (ListMcpResources, ReadMcpResource*, WaitForMcpServers)", "ReadMcpResourceTool": "MCP resource tools (ListMcpResources, ReadMcpResource*, WaitForMcpServers)",
    "ReadMcpResourceDirTool": "MCP resource tools (ListMcpResources, ReadMcpResource*, WaitForMcpServers)", "WaitForMcpServers": "MCP resource tools (ListMcpResources, ReadMcpResource*, WaitForMcpServers)",
}


def instr_group(f: str) -> str:
    if f == "/home/coder/.claude/CLAUDE.md":
        return "instr_file:~/.claude/CLAUDE.md (user)"
    if f.startswith("/home/coder/.claude/") and f.endswith("/memory/MEMORY.md"):
        return "instr_file:memory index MEMORY.md (auto-memory)"
    if f.startswith("/home/coder/.claude/"):
        return "instr_file:~/.claude/" + f.rsplit("/", 1)[1] + " (user import)"
    if f.endswith("/CLAUDE.md") and "IronClaude" in f:
        return "instr_file:IronClaude project CLAUDE.md (any checkout)"
    if f.endswith("/CLAUDE.md"):
        return "instr_file:other repos' project CLAUDE.md"
    return "instr_file:other (" + f.rsplit("/", 1)[1] + ")"


def fine_parts(r):
    """Return {part_name: chars} with listings, tools and instruction files broken down."""
    p = dict(r["parts"])
    out = {}
    lg = r.get("listing_groups") or {}
    for k, v in p.items():
        if k == "sysmsg:skills" and any(x.startswith("skills:") for x in lg):
            sk = {g: c for g, c in lg.items() if g.startswith("skills:") and not g.endswith(":n")}
            # header line was matched by the section regex, so the remainder is the gap
            out["skills_listing:header+gap"] = v - sum(sk.values())
            for g, c in sk.items():
                out["skills_listing:" + g.split(":", 1)[1]] = out.get("skills_listing:" + g.split(":", 1)[1], 0) + c
        elif k == "sysmsg:agents" and any(x.startswith("agents:") for x in lg):
            ag = {g: c for g, c in lg.items() if g.startswith("agents:") and not g.endswith(":n")}
            out["agents_listing:header+footer"] = v - sum(ag.values())
            for g, c in ag.items():
                out["agents_listing:" + g.split(":", 1)[1]] = out.get("agents_listing:" + g.split(":", 1)[1], 0) + c
        elif k == "tools:builtin":
            for name, c in r["tools"].items():
                if not name.startswith("mcp__"):
                    fam = "builtin_tool:" + FAMILY.get(name, name + " tool")
                    out[fam] = out.get(fam, 0) + c
        elif k == "instr:files":
            for f, c in r["instr_files"].items():
                g = instr_group(f)
                out[g] = out.get(g, 0) + c
        else:
            out[k] = out.get(k, 0) + v
    return out


def q(v, f):
    v = sorted(v)
    return v[min(len(v) - 1, int(len(v) * f))] if v else 0


def main():
    rows = [json.loads(l) for l in open(sys.argv[1])]
    cal = json.load(open(sys.argv[2]))
    rows = [r for r in rows if "parts" in r and not r.get("missing_blobs") and r.get("s0")]
    ratio = lambda m: (cal.get(m) or {}).get("chars_per_token_overall_median") or (2.72 if str(m).startswith("claude") else 4.4)
    agg = defaultdict(lambda: {"main": [], "sub": [], "bill": 0.0})
    tot_units = sum(r["units"] for r in rows) or 1
    resid = {"main": [], "sub": []}
    s0s = {"main": [], "sub": []}
    prefix_units = 0.0
    for r in rows:
        k = ratio(r.get("model"))
        n = max(r.get("n_turns", 1), 1)
        prefix = r["fresh"] + 1.25 * r["cwrite"] + 0.1 * r["cread"] + 0.1 * r["s0"] * (n - 1)
        prefix_units += prefix
        fp = fine_parts(r)
        kind = "sub" if r["sub"] else "main"
        tsum = 0
        for name, c in fp.items():
            tok = c / k
            tsum += tok
            agg[name][kind].append(tok)
            agg[name]["bill"] += prefix * tok / r["s0"]
        resid[kind].append(r["s0"] - tsum)
        s0s[kind].append(r["s0"])
        agg["(residual: measured start-up minus sum of parts)"][kind].append(r["s0"] - tsum)
        agg["(residual: measured start-up minus sum of parts)"]["bill"] += prefix * (r["s0"] - tsum) / r["s0"]
    nm, ns = len(s0s["main"]), len(s0s["sub"])
    res = {"sessions": {"main": nm, "sub": ns}, "units_total": tot_units, "startup_prefix_share_pct": round(100 * prefix_units / tot_units, 2),
           "s0": {k: {"p10": q(v, .1), "median": q(v, .5), "p90": q(v, .9), "mean": round(sum(v) / len(v))} for k, v in s0s.items() if v},
           "residual": {k: {"p10": round(q(v, .1)), "median": round(q(v, .5)), "p90": round(q(v, .9)), "mean": round(sum(v) / len(v))} for k, v in resid.items() if v},
           "parts": {}}
    for name, d in agg.items():
        allv = d["main"] + d["sub"]
        pres = [x for x in allv if x]
        res["parts"][name] = {
            "present_main": sum(1 for x in d["main"] if x), "present_sub": sum(1 for x in d["sub"] if x),
            "mean_per_session_all": round(sum(allv) / (nm + ns)), "mean_main": round(sum(d["main"]) / nm) if nm else 0, "mean_sub": round(sum(d["sub"]) / ns) if ns else 0,
            "p10_present": round(q(pres, .1)), "median_present": round(q(pres, .5)), "p90_present": round(q(pres, .9)),
            "bill_share_pct": round(100 * d["bill"] / tot_units, 3),
            "bill_share_main_pct": None,
        }
    res["parts"] = dict(sorted(res["parts"].items(), key=lambda kv: -kv[1]["mean_per_session_all"]))
    json.dump(res, open(sys.argv[3], "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "parts"}))
    print(f"{'part':85s} {'meanAll':>7} {'meanMain':>8} {'meanSub':>7} {'presM':>6} {'presS':>6} {'p10':>6} {'med':>6} {'p90':>6} {'bill%':>6}")
    for name, d in res["parts"].items():
        print(f"{name[:85]:85s} {d['mean_per_session_all']:7d} {d['mean_main']:8d} {d['mean_sub']:7d} {d['present_main']:6d} {d['present_sub']:6d} {d['p10_present']:6d} {d['median_present']:6d} {d['p90_present']:6d} {d['bill_share_pct']:6.2f}")


if __name__ == "__main__":
    main()
