"""S16: render the ranked table and the top-5 JSON from s13-all.json / s13-recent.json plus fixed metadata
(who controls each part, where it loads, source paths). Numbers are copied by the script, not by hand.
Writes scripts/s16-tables.md and ../00-top5.json."""

import json
from pathlib import Path

HERE = Path(__file__).parent
A = json.load(open(HERE / "s13-all.json"))
R = {g["group"]: g for g in json.load(open(HERE / "s13-recent.json"))["groups"]}

# group -> (short name, controlled_by, changeable, loaded, how obtained, confidence, source paths)
M = {
    "Artifact tools (Artifact, ArtifactComments, ArtifactData)": ("Artifact tool definitions", "harness built-in; removable only by a user-level deny rule (UNVERIFIED) or by agent `tools:` allowlists (our repo)", True,
        "main (interactive sessions, not `sdk`) and subagents without a tools allowlist; always when present", "measured", "high (size); low (that a deny rule removes it)",
        "Claude Code 2.1.331 built-in tools; would be `permissions.deny` in `~/.claude/settings.json` (no `permissions` key today); `tools:` lines in `src/superclaude/agents/*.md` (20 of 50 agents have none)"),
    "IronClaude project CLAUDE.md": ("IronClaude project CLAUDE.md", "our repository file", True, "main and subagent, every session in an IronClaude checkout", "measured", "high",
        "`<checkout>/CLAUDE.md` (27,339 characters in the Coordinator checkout)"),
    "Skills listing: our entries (sc-* protocols, sc:* commands, other ours, BMad)": ("Skills listing, our entries", "our repository files (skill and command frontmatter); BMad skills installed into the main checkout", True,
        "main always; subagents whose tools include Skill (6,884 of 9,599)", "measured", "high",
        "`description:` frontmatter of `src/superclaude/skills/*/SKILL.md` -> `~/.claude/skills/`, `src/superclaude/commands/*.md` -> `~/.claude/commands/sc/`, and `/home/coder/workspaces/IronClaude/.claude/skills/` (sync-dev copies plus 47 `bmad-*`)"),
    "User ~/.claude/CLAUDE.md": ("User ~/.claude/CLAUDE.md", "our repository file (installed by `superclaude install`)", True, "main and subagent, always", "measured", "high",
        "`~/.claude/CLAUDE.md` (10,591 characters) from `src/superclaude/core/CLAUDE.md` (13,513 characters in this checkout, not yet installed)"),
    "Custom agent definition body (subagent system prompt)": ("Custom agent prompt bodies", "our repository files", True, "subagents of custom types only (5,677 of 9,599)", "measured", "high",
        "`src/superclaude/agents/<name>.md` -> `~/.claude/agents/`; largest bodies: rf-qa-qualitative 102,476 characters, rf-qa 56,283, rf-analyst 33,488, reflect-reviewer 17,880, confidence-calibrator 14,983"),
    "Playwright plugin MCP tool definitions": ("Playwright plugin tools (24 tools)", "plugin, enabled by a user-level setting", True, "main and subagents with all tools; always when enabled", "measured", "high",
        "`enabledPlugins` `playwright@claude-plugins-official` in `~/.claude/settings.json`"),
    "Built-in tools: core (Bash, Read, Write, Edit, Glob, Grep, NotebookEdit)": ("Built-in core tools", "harness", False, "every session", "measured", "high", "Claude Code built-in"),
    "BASH_INSPECTION_POLICY.md (CLAUDE.md import + SubagentStart hook copy)": ("BASH_INSPECTION_POLICY.md (twice in subagents)", "our repository files", True,
        "main once (import); subagents twice (import + hook)", "measured", "high",
        "`src/superclaude/core/BASH_INSPECTION_POLICY.md` (4,835 characters) imported by `~/.claude/CLAUDE.md`; copied again into every subagent by `src/superclaude/hooks/scripts/freshness-subagent-start.sh`"),
    "Output style 'Pragmatic' (main: full; subagent: hook preview)": ("Output style Pragmatic", "our repository file + user-level setting", True,
        "main: full text; subagents: 2 KB preview only (the harness stores the 34 KB hook output in a file)", "measured", "high",
        "`src/superclaude/output-styles/pragmatic.md` (33,908 characters) -> `~/.claude/output-styles/`; `outputStyle` in `~/.claude/settings.json`; subagents: `src/superclaude/hooks/scripts/pragmatic-subagent.js`"),
    "litellm MCP tool definitions (augment, context7, Tavily)": ("litellm MCP tools (9 tools)", "MCP server config (user-level)", True, "main and subagents with all tools", "measured", "high", "`mcpServers.litellm` in `~/.claude.json`"),
    "Task prompt and its attachments (not overhead)": ("Task prompt and @-file attachments (not overhead)", "the caller", False, "every session", "measured", "high", "the first user message"),
    "Built-in tools: team/messaging (SendMessage, ListAgents)": ("Built-in SendMessage, ListAgents", "harness", False, "main; most subagents", "measured", "high", "Claude Code built-in"),
    "codegraph MCP tool definitions": ("codegraph MCP tools (7 tools)", "MCP server config (user-level)", True, "main; subagents with all tools or listed codegraph tools", "measured", "high", "`mcpServers.codegraph` in `~/.claude.json`"),
    "Built-in tools: other (Web*, Skill, TaskStop, ReportFindings, MCP resource, AskUserQuestion, SendFeedback, LSP)": ("Built-in other tools", "harness", False, "varies", "measured", "high", "Claude Code built-in"),
    "Skills listing: harness built-in skills": ("Skills listing, harness built-in skills", "harness", False, "main; subagents with Skill", "measured", "high", "Claude Code built-in skills (claude-api, dataviz, artifact-design, ...)"),
    "Built-in tools: Monitor": ("Built-in Monitor", "harness", False, "main; most subagents", "measured", "high", "Claude Code built-in"),
    "Built-in tools: plan/worktree mode (Enter/ExitPlanMode, Enter/ExitWorktree)": ("Built-in plan/worktree tools", "harness", False, "main; subagents with all tools", "measured", "high", "Claude Code built-in"),
    "Retired MCP servers seen in older sessions (serena, codebase-memory-mcp, tavily, context7, gw)": ("Retired MCP servers (older sessions only)", "MCP server config (already removed)", False, "none in the recent set", "measured", "high", "former `mcpServers` entries"),
    "Built-in tools: Agent": ("Built-in Agent tool", "harness", False, "main; most subagents", "measured", "high", "Claude Code built-in"),
    "Harness context blocks (environment, git status + date, attribution, instruction preamble)": ("Harness context blocks", "harness", False, "every session", "measured", "high", "Claude Code built-in"),
    "Other repositories' instruction files (other projects' CLAUDE.md, PROJECT_INDEX.md, AGENTS.md)": ("Other repositories' instruction files", "other repositories", False, "sessions in other projects", "measured", "high", "other projects"),
    "Ponytail plugin (SessionStart + SubagentStart hook text, skills listing)": ("Ponytail plugin text", "plugin (user-level setting)", True, "main (SessionStart) and subagents (SubagentStart)", "measured", "high", "`enabledPlugins` `ponytail@ironclaude`; hooks `ponytail-instructions.js`"),
    "Agents listing: our agents (main sessions only)": ("Agents listing, our agents", "our repository files", True, "main only", "measured", "high", "`description:` of `src/superclaude/agents/*.md` (50 agents)"),
    "Built-in tools: scheduling (Cron*, ScheduleWakeup, PushNotification)": ("Built-in scheduling tools", "harness", False, "main; few subagents", "measured", "high", "Claude Code built-in"),
    "Harness system prompt (main, built-in agents, custom-agent header)": ("Harness system prompt", "harness", False, "every session", "measured", "high", "Claude Code built-in"),
    "Built-in tools: DesignSync": ("Built-in DesignSync", "harness", False, "main; few subagents", "measured", "high", "Claude Code built-in"),
    "Dropbox + Notion plugin MCP auth tools": ("Dropbox and Notion auth tools", "plugin (user-level setting)", True, "main and subagents with all tools", "measured", "high", "`enabledPlugins` dropbox, notion"),
    "Memory index MEMORY.md": ("Memory index", "user-level file", True, "sessions of the IronClaude project", "measured", "high", "`~/.claude/projects/-home-coder-workspaces-IronClaude/memory/MEMORY.md` (3,472 characters)"),
    "Skills listing: other plugins (Notion, dropbox, GCS, understand-anything, typesafe, frontend-design, ...)": ("Skills listing, other plugins", "plugins (user-level setting)", True, "main; subagents with Skill", "measured", "high", "`enabledPlugins` in `~/.claude/settings.json`"),
    "Built-in tools: Workflow": ("Built-in Workflow", "harness", False, "main only", "measured", "high", "Claude Code built-in"),
    "Agents listing: built-in + plugin (understand-anything) + header": ("Agents listing, built-in and plugin", "harness + plugin", False, "main only", "measured", "high", "Claude Code built-in; understand-anything plugin"),
    "MCP server instructions (codegraph, litellm)": ("MCP server instructions", "MCP servers (their own instruction text)", True, "main only", "measured", "high", "codegraph and litellm server instructions"),
    "Residual (measured start-up tokens minus sum of parts)": ("Residual", "-", False, "-", "derived by difference", "high", "-"),
    "Our session hooks: session-context (SessionStart, UserPromptSubmit), git summary, SubagentStart header": ("Our session hooks (freshness, git summary)", "our repository files", True, "main", "measured", "high",
        "`src/superclaude/hooks/scripts/freshness-session-start.sh`, `freshness-user-prompt.sh`, `session-init.sh`"),
    "Unclassified hook or system text": ("Unclassified", "-", False, "-", "measured", "high", "-"),
    "Other MCP tool definitions": ("Other MCP tools", "MCP server config", True, "rare", "measured", "high", "-"),
}

lines = []
lines.append("| Rank | Part | Tokens low / middle / high (p10 / median / p90 per session where present) | Fleet mean per session | Recent mean per session | Share of whole bill (main + sub) | Present in main / sub sessions | How obtained | Confidence | Who controls it | Loaded | Source |")
lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
ranked = [g for g in A["groups"] if g["group"] != "Residual (measured start-up tokens minus sum of parts)"]
for i, g in enumerate(ranked, 1):
    m = M[g["group"]]
    rec = R.get(g["group"], {})
    lines.append(f"| {i} | {m[0]} | {g['p10_present']:,} / {g['median_present']:,} / {g['p90_present']:,} | {g['mean_all']:,} | {rec.get('mean_all', 0):,} | {g['bill_pct']:.2f}% ({g['bill_pct_from_main']:.2f} + {g['bill_pct_from_sub']:.2f}) | {g['present_main']:,} / {g['present_sub']:,} | {m[4]} | {m[5]} | {m[1]} | {m[3]} | {m[6]} |")
res = next(g for g in A["groups"] if g["group"].startswith("Residual"))
lines.append(f"| - | Residual (measured minus sum of parts) | {res['p10_present']:,} / {res['median_present']:,} / {res['p90_present']:,} | {res['mean_all']:,} | {R.get(res['group'], {}).get('mean_all', 0):,} | {res['bill_pct']:.2f}% | - | derived by difference | high | - | - | - |")
tot = sum(g["mean_all"] for g in A["groups"])
lines.append("")
lines.append(f"Sum of fleet means including the residual: {tot:,} tokens = fleet mean start-up tokens (main mean {A['s0']['main']['mean']:,} x {A['sessions']['main']:,} + subagent mean {A['s0']['sub']['mean']:,} x {A['sessions']['sub']:,}, divided by {A['sessions']['main'] + A['sessions']['sub']:,}).")
(HERE / "s16-tables.md").write_text("\n".join(lines) + "\n")

changeable = [g for g in ranked if M[g["group"]][2]]
top5 = []
for i, g in enumerate(changeable[:5], 1):
    m = M[g["group"]]
    rec = R.get(g["group"], {})
    paid = "main and subagent" if g["present_main"] and g["present_sub"] else ("subagent only" if g["present_sub"] else "main only")
    top5.append({"rank": i, "name": m[0], "tokens_mid": g["median_present"], "tokens_low": g["p10_present"], "tokens_high": g["p90_present"],
                 "tokens_definition": "per session where present: p10 / median / p90, all models (Claude tokenizer about 2.72 characters per token, others about 4.1-4.6)",
                 "fleet_mean_tokens_per_session": g["mean_all"], "recent_3day_mean_tokens_per_session": rec.get("mean_all", 0),
                 "bill_share_pct_if_removed": g["bill_pct"], "bill_share_pct_from_main": g["bill_pct_from_main"], "bill_share_pct_from_sub": g["bill_pct_from_sub"],
                 "controlled_by": m[1], "paid_by": f"{paid} ({g['present_main']} of {A['sessions']['main']} main, {g['present_sub']} of {A['sessions']['sub']} subagent sessions)",
                 "source_paths": m[6], "how_loaded": m[3], "confidence": m[5]})
(HERE.parent / "00-top5.json").write_text(json.dumps(top5, indent=1) + "\n")
print("top5 bill sum", round(sum(t["bill_share_pct_if_removed"] for t in top5), 2), "fleet mean sum", sum(t["fleet_mean_tokens_per_session"] for t in top5))
for t in top5:
    print(t["rank"], t["name"], t["fleet_mean_tokens_per_session"], t["bill_share_pct_if_removed"], t["paid_by"])
print("unchangeable largest:")
for g in [g for g in ranked if not M[g["group"]][2]][:8]:
    print(" ", M[g["group"]][0], g["mean_all"], g["bill_pct"])
print("harness built-in tools total mean", sum(g["mean_all"] for g in ranked if g["group"].startswith("Built-in tools")), "bill", round(sum(g["bill_pct"] for g in ranked if g["group"].startswith("Built-in tools")), 2))
