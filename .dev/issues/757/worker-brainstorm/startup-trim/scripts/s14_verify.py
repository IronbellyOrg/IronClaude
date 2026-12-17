"""S14: disk checks cited in the report (sizes only)."""

import re
from pathlib import Path

H = Path.home()
R = Path("/home/coder/workspaces/worktrees/IronClaude/Coordinator")
for p in [H / ".claude/CLAUDE.md", R / "src/superclaude/core/CLAUDE.md", H / ".claude/BASH_INSPECTION_POLICY.md", R / "src/superclaude/core/BASH_INSPECTION_POLICY.md",
          R / "CLAUDE.md", H / ".claude/output-styles/pragmatic.md", R / "src/superclaude/output-styles/pragmatic.md",
          H / ".claude/hooks/pragmatic-subagent.js", R / "src/superclaude/hooks/scripts/pragmatic-subagent.js",
          H / ".claude/hooks/freshness-subagent-start.sh", R / "src/superclaude/hooks/scripts/freshness-subagent-start.sh"]:
    print(f"{p}: {p.stat().st_size if p.exists() else 'MISSING'}")

print("agents: body chars (installed vs src), tools line present")
rows = []
for f in sorted((H / ".claude/agents").glob("*.md")):
    t = f.read_text(errors="replace")
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    body = len(t) - (m.end() if m else 0)
    tools = bool(m and re.search(r"^tools:", m.group(1), re.M))
    src = R / "src/superclaude/agents" / f.name
    rows.append((body, f.stem, tools, src.exists()))
rows.sort(reverse=True)
print(" agents without a tools line:", sum(1 for r in rows if not r[2]), "of", len(rows), "; with src copy:", sum(1 for r in rows if r[3]))
for b, n, t, s in rows[:10]:
    print(f"  {n:28s} body={b:7d} tools_line={t} src={s}")

def desc_total(paths):
    tot = n = 0
    for f in paths:
        t = f.read_text(errors="replace")
        m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
        if m:
            d = re.search(r"^description:\s*(.*(?:\n[ \t]+.*)*)", m.group(1), re.M)
            if d:
                tot += len(d.group(1).strip()); n += 1
    return n, tot

print("skill descriptions ~/.claude/skills:", desc_total((H / ".claude/skills").glob("*/SKILL.md")))
print("skill descriptions main-checkout .claude/skills:", desc_total((H / "workspaces/IronClaude/.claude/skills").glob("*/SKILL.md")))
print("command descriptions ~/.claude/commands:", desc_total((H / ".claude/commands").glob("**/*.md")))
print("longest skill descriptions:")
L = []
for f in list((H / ".claude/skills").glob("*/SKILL.md")) + list((H / "workspaces/IronClaude/.claude/skills").glob("*/SKILL.md")):
    t = f.read_text(errors="replace")
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    d = re.search(r"^description:\s*(.*(?:\n[ \t]+.*)*)", m.group(1), re.M) if m else None
    if d:
        L.append((len(d.group(1).strip()), str(f.parent)))
for n, p in sorted(set(L), reverse=True)[:8]:
    print(f"  {n:5d} {p}")
