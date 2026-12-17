"""S13: final grouped breakdown of the start-up context, per part: tokens (fleet mean per session, main mean,
subagent mean, p10/median/p90 when present), presence, and share of the whole bill split by main and subagent
sessions. Characters are converted with the per-model measured ratio (s7). Prefix cost as in m9:
fresh + 1.25*cache_write + 0.1*cache_read of the first response + 0.1*start-up tokens*(turns-1).
usage: s13_final.py <s8.jsonl> <s7-calibration.json> <out.json>"""

import json
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from s10_aggregate import fine_parts  # noqa: E402

GROUPS = [
    # (group name, matcher(fine_key) -> bool)
    ("Artifact tools (Artifact, ArtifactComments, ArtifactData)", lambda k: k.startswith("builtin_tool:Artifact tools")),
    ("IronClaude project CLAUDE.md", lambda k: k == "instr_file:IronClaude project CLAUDE.md (any checkout)"),
    ("Custom agent definition body (subagent system prompt)", lambda k: k == "agent_body"),
    ("User ~/.claude/CLAUDE.md", lambda k: k == "instr_file:~/.claude/CLAUDE.md (user)"),
    ("Playwright plugin MCP tool definitions", lambda k: k == "tools:mcp:plugin_playwright_playwright"),
    ("Output style 'Pragmatic' (main: full; subagent: hook preview)", lambda k: k in ("sysmsg:style", "hook:SubagentStart:ctx:pragmatic", "hook:SubagentStart:ctx:persisted_preview")),
    ("Skills listing: our entries (sc-* protocols, sc:* commands, other ours, BMad)", lambda k: k in ("skills_listing:our_sc_protocols", "skills_listing:commands_sc", "skills_listing:our_other", "skills_listing:bmad", "skills_listing:header+gap", "skills_listing:header")),
    ("BASH_INSPECTION_POLICY.md (CLAUDE.md import + SubagentStart hook copy)", lambda k: k in ("instr_file:~/.claude/BASH_INSPECTION_POLICY.md (user import)", "hook:SubagentStart:ctx:bash_policy")),
    ("litellm MCP tool definitions (augment, context7, Tavily)", lambda k: k == "tools:mcp:litellm"),
    ("Harness system prompt (main, built-in agents, custom-agent header)", lambda k: k == "system_prompt"),
    ("Built-in tools: core (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)", lambda k: k.startswith("builtin_tool:Core file")),
    ("Built-in tools: team/messaging (SendMessage, ListAgents)", lambda k: k.startswith("builtin_tool:Team/messaging")),
    ("codegraph MCP tool definitions", lambda k: k == "tools:mcp:codegraph"),
    ("Skills listing: harness built-in skills", lambda k: k == "skills_listing:builtin"),
    ("Built-in tools: Monitor", lambda k: k == "builtin_tool:Monitor tool"),
    ("Built-in tools: plan/worktree mode (Enter/ExitPlanMode, Enter/ExitWorktree)", lambda k: k.startswith("builtin_tool:Plan/worktree")),
    ("Built-in tools: Agent", lambda k: k == "builtin_tool:Agent tool"),
    ("Agents listing: our agents (main sessions only)", lambda k: k == "agents_listing:ours"),
    ("Built-in tools: scheduling (Cron*, ScheduleWakeup, PushNotification)", lambda k: k.startswith("builtin_tool:Scheduling")),
    ("Built-in tools: DesignSync", lambda k: k == "builtin_tool:DesignSync tool"),
    ("Built-in tools: Workflow", lambda k: k == "builtin_tool:Workflow tool"),
    ("Built-in tools: other (Web*, Skill, TaskStop, ReportFindings, MCP resource, AskUserQuestion, SendFeedback, LSP)", lambda k: k.startswith("builtin_tool:")),
    ("Ponytail plugin (SessionStart + SubagentStart hook text, skills listing)", lambda k: k in ("hook:SessionStart:out:ponytail", "hook:SubagentStart:ctx:ponytail", "skills_listing:plugin:ponytail")),
    ("Skills listing: other plugins (Notion, dropbox, GCS, understand-anything, typesafe, frontend-design, ...)", lambda k: k.startswith("skills_listing:plugin:")),
    ("Agents listing: built-in + plugin (understand-anything) + header", lambda k: k.startswith("agents_listing:")),
    ("MCP server instructions (codegraph, litellm)", lambda k: k == "sysmsg:mcp"),
    ("Memory index MEMORY.md", lambda k: k == "instr_file:memory index MEMORY.md (auto-memory)"),
    ("Dropbox + Notion plugin MCP auth tools", lambda k: k in ("tools:mcp:plugin_dropbox_claude_app_mcp", "tools:mcp:plugin_Notion_notion")),
    ("Retired MCP servers seen in older sessions (serena, codebase-memory-mcp, tavily, context7, gw)", lambda k: k in ("tools:mcp:serena", "tools:mcp:codebase-memory-mcp", "tools:mcp:tavily", "tools:mcp:context7", "tools:mcp:gw")),
    ("Other MCP tool definitions", lambda k: k.startswith("tools:mcp:")),
    ("Our session hooks: session-context (SessionStart, UserPromptSubmit), git summary, SubagentStart header", lambda k: k in ("hook:SessionStart:ctx:session_context", "hook:UserPromptSubmit:ctx:session_context", "hook:SessionStart:out:git_summary", "hook:SubagentStart:ctx:header")),
    ("Harness context blocks (environment, git status + date, attribution, instruction preamble)", lambda k: k in ("sysmsg:env", "ctx:gitstatus+date", "ctx:attribution", "instr:preamble", "ctx:date_or_other")),
    ("Other repositories' instruction files (other projects' CLAUDE.md, PROJECT_INDEX.md, AGENTS.md)", lambda k: k.startswith("instr_file:")),
    ("Task prompt and its attachments (not overhead)", lambda k: k in ("user_prompt", "reminder:other", "msg:nontext")),
    ("Unclassified hook or system text", lambda k: True),
]


def q(v, f):
    v = sorted(v)
    return v[min(len(v) - 1, int(len(v) * f))] if v else 0


def main():
    rows = [json.loads(l) for l in open(sys.argv[1])]
    cal = json.load(open(sys.argv[2]))
    rows = [r for r in rows if "parts" in r and not r.get("missing_blobs") and r.get("s0")]
    ratio = lambda m: (cal.get(m) or {}).get("chars_per_token_overall_median") or (2.72 if str(m).startswith("claude") else 4.4)
    units = sum(r["units"] for r in rows)
    units_kind = {"main": sum(r["units"] for r in rows if not r["sub"]), "sub": sum(r["units"] for r in rows if r["sub"])}
    agg = defaultdict(lambda: {"main": [], "sub": [], "bill_main": 0.0, "bill_sub": 0.0, "parts": set()})
    n = {"main": 0, "sub": 0}
    s0 = {"main": [], "sub": []}
    for r in rows:
        k = ratio(r.get("model"))
        kind = "sub" if r["sub"] else "main"
        n[kind] += 1
        s0[kind].append(r["s0"])
        nt = max(r.get("n_turns", 1), 1)
        prefix = r["fresh"] + 1.25 * r["cwrite"] + 0.1 * r["cread"] + 0.1 * r["s0"] * (nt - 1)
        fp = fine_parts(r)
        # split custom-agent body out of the system prompt
        if r["sub"] and str(r.get("querySource", "")).startswith("agent:custom") and len(r.get("sys_blocks", [])) > 1:
            body = sum(r["sys_blocks"][1:])
            fp["system_prompt"] -= body
            fp["agent_body"] = body
        gsum = defaultdict(float)
        tot = 0.0
        for key, c in fp.items():
            g = next(name for name, m in GROUPS if m(key))
            gsum[g] += c / k
            agg[g]["parts"].add(key)
            tot += c / k
        gsum["Residual (measured start-up tokens minus sum of parts)"] = r["s0"] - tot
        for g, t in gsum.items():
            agg[g][kind].append(t)
            agg[g]["bill_" + kind] += prefix * t / r["s0"]
    out = {"sessions": n, "units_total": units, "units_main": units_kind["main"], "units_sub": units_kind["sub"],
           "s0": {k: {"p10": q(v, .1), "median": q(v, .5), "p90": q(v, .9), "mean": round(sum(v) / len(v))} for k, v in s0.items() if v}, "groups": []}
    N = n["main"] + n["sub"]
    for g, d in agg.items():
        pres = [x for x in d["main"] + d["sub"] if abs(x) > 0.5]
        out["groups"].append({
            "group": g, "mean_all": round((sum(d["main"]) + sum(d["sub"])) / N), "mean_main": round(sum(d["main"]) / n["main"]) if n["main"] else 0,
            "mean_sub": round(sum(d["sub"]) / n["sub"]) if n["sub"] else 0,
            "present_main": sum(1 for x in d["main"] if abs(x) > 0.5), "present_sub": sum(1 for x in d["sub"] if abs(x) > 0.5),
            "p10_present": round(q(pres, .1)), "median_present": round(q(pres, .5)), "p90_present": round(q(pres, .9)),
            "bill_pct": round(100 * (d["bill_main"] + d["bill_sub"]) / units, 3), "bill_pct_from_main": round(100 * d["bill_main"] / units, 3),
            "bill_pct_from_sub": round(100 * d["bill_sub"] / units, 3), "fine_parts": sorted(d["parts"])})
    out["groups"].sort(key=lambda x: -x["mean_all"])
    json.dump(out, open(sys.argv[3], "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "groups"}))
    print(f"{'group':100s} {'mean':>6} {'main':>6} {'sub':>6} {'prM':>5} {'prS':>5} {'p10':>6} {'med':>6} {'p90':>6} {'bill%':>6} {'%main':>6} {'%sub':>6}")
    s = 0
    for x in out["groups"]:
        s += x["mean_all"]
        print(f"{x['group'][:100]:100s} {x['mean_all']:6d} {x['mean_main']:6d} {x['mean_sub']:6d} {x['present_main']:5d} {x['present_sub']:5d} {x['p10_present']:6d} {x['median_present']:6d} {x['p90_present']:6d} {x['bill_pct']:6.2f} {x['bill_pct_from_main']:6.2f} {x['bill_pct_from_sub']:6.2f}")
    print("sum of group means", s)


if __name__ == "__main__":
    main()
