"""S9: disk-side sizes only. Instruction files and @imports, memory index, skills/commands/agents frontmatter,
output styles, enabled plugins, MCP server NAMES, hook script names per event. Never prints setting values."""

import json
import re
from pathlib import Path

H = Path.home()
C = H / ".claude"
PROJ = Path("/home/coder/workspaces/worktrees/IronClaude/Coordinator")
out = {}


def fm(path: Path):
    try:
        t = path.read_text(errors="replace")
    except OSError:
        return None
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    d = {"file_chars": len(t)}
    if m:
        block = m.group(1)
        d["frontmatter_chars"] = len(block)
        for key in ("name", "description", "tools", "model"):
            mm = re.search(rf"^{key}:\s*(.*(?:\n[ \t]+.*)*)", block, re.M)
            if mm:
                d[f"{key}_chars"] = len(mm.group(1).strip())
                if key == "name":
                    d["name"] = mm.group(1).strip().strip("\"'")[:80]
    return d


# instruction files and imports
inst = {}
for p in [C / "CLAUDE.md", PROJ / "CLAUDE.md", PROJ / ".claude" / "CLAUDE.md", PROJ / "CLAUDE.local.md"]:
    if p.exists():
        t = p.read_text(errors="replace")
        imps = re.findall(r"^@(\S+)", t, re.M)
        inst[str(p)] = {"chars": len(t), "imports": {}}
        for i in imps:
            ip = (p.parent / i) if not i.startswith("~") else Path(i.replace("~", str(H), 1))
            inst[str(p)]["imports"][i] = ip.stat().st_size if ip.exists() else None
mem = C / "projects"
inst["memory_indexes"] = {str(m): m.stat().st_size for m in mem.glob("*IronClaude*/memory/MEMORY.md")}
out["instructions"] = inst

# skills
def skills_in(base: Path):
    res = {}
    for s in sorted(base.glob("*/SKILL.md")):
        res[s.parent.name] = fm(s)
    return res

out["skills_user"] = skills_in(C / "skills")
out["skills_project"] = skills_in(PROJ / ".claude" / "skills")
# plugin skills: any SKILL.md under plugins cache (installed plugins), grouped by plugin dir
plug = {}
for s in (C / "plugins").glob("**/skills/*/SKILL.md"):
    parts = s.relative_to(C / "plugins").parts
    plug.setdefault("/".join(parts[:4]), {})[s.parent.name] = fm(s)
out["skills_plugins"] = {k: {"n": len(v), "desc_chars": sum((x or {}).get("description_chars", 0) for x in v.values())} for k, v in plug.items()}

# commands
cmds = {}
for f in sorted((C / "commands").glob("**/*.md")):
    cmds[str(f.relative_to(C / "commands"))] = fm(f)
out["commands_user"] = cmds
out["commands_project"] = {str(f.relative_to(PROJ / ".claude" / "commands")): fm(f) for f in sorted((PROJ / ".claude" / "commands").glob("**/*.md"))}

# agents
out["agents_user"] = {f.stem: fm(f) for f in sorted((C / "agents").glob("*.md"))}
out["agents_project"] = {f.stem: fm(f) for f in sorted((PROJ / ".claude" / "agents").glob("*.md"))}

# output styles
out["output_styles"] = {str(f): f.stat().st_size for d in (C / "output-styles", PROJ / ".claude" / "output-styles") for f in sorted(d.glob("*.md"))}

# settings: names only
def settings_names(p: Path):
    try:
        s = json.loads(p.read_text())
    except (OSError, ValueError):
        return None
    d = {"keys": sorted(s.keys())}
    if "outputStyle" in s:
        d["outputStyle"] = str(s["outputStyle"])[:40]
    if "enabledPlugins" in s:
        d["enabledPlugins"] = {k: bool(v) for k, v in s["enabledPlugins"].items()}
    if "hooks" in s:
        hk = {}
        for ev, lst in s["hooks"].items():
            names = []
            for grp in lst:
                for h in grp.get("hooks", []):
                    cmd = h.get("command", "") or ""
                    m = re.findall(r"[\w./~-]+\.(?:sh|py|js|mjs|ts)", cmd)
                    names.append(Path(m[0]).name if m else ("<" + h.get("type", "?") + ">"))
            hk[ev] = names
        d["hooks"] = hk
    if "permissions" in s:
        d["permissions_deny_count"] = len(s["permissions"].get("deny", []))
    if "mcpServers" in s:
        d["mcpServers"] = sorted(s["mcpServers"].keys())
    for k in ("enableAllProjectMcpServers", "enabledMcpjsonServers", "disabledMcpjsonServers"):
        if k in s:
            d[k] = s[k] if isinstance(s[k], bool) else sorted(s[k])
    return d


out["settings"] = {str(p): settings_names(p) for p in [C / "settings.json", C / "settings.local.json", PROJ / ".claude" / "settings.json", PROJ / ".claude" / "settings.local.json"] if p.exists()}
cj = H / ".claude.json"
try:
    j = json.loads(cj.read_text())
    out["claude_json"] = {"mcpServers_user": sorted((j.get("mcpServers") or {}).keys()),
                          "projects_with_mcp": {k: sorted((v.get("mcpServers") or {}).keys()) for k, v in (j.get("projects") or {}).items() if (v.get("mcpServers") or {}) and "IronClaude" in k}}
except (OSError, ValueError):
    out["claude_json"] = None
for mp in [PROJ / ".mcp.json"]:
    if mp.exists():
        out[".mcp.json"] = sorted(json.loads(mp.read_text()).get("mcpServers", {}).keys())

Path(__file__).with_name("s9-disk.json").write_text(json.dumps(out, indent=1))
# short console summary
def tot(d, key):
    return sum((v or {}).get(key, 0) for v in d.values())
print("instructions", json.dumps(inst, indent=0)[:1500])
for k in ("skills_user", "skills_project", "commands_user", "commands_project", "agents_user", "agents_project"):
    d = out[k]
    print(k, "n", len(d), "name+desc chars", tot(d, "name_chars") + tot(d, "description_chars"), "tools chars", tot(d, "tools_chars"))
print("skills_plugins", json.dumps(out["skills_plugins"])[:1500])
print("output_styles", out["output_styles"])
print("settings", json.dumps(out["settings"])[:3000])
print("claude_json", json.dumps(out["claude_json"])[:1500])
print(".mcp.json", out.get(".mcp.json"))
