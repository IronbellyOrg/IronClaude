"""Read-only: size of every skill / command description entry (names and sizes only).
Run: uv run python -I measure.py > sizes.tsv
"""
import glob, os, re, json, sys

def fm(path):
    try:
        t = open(path, encoding="utf-8", errors="replace").read()
    except Exception:
        return None
    if not t.startswith("---"):
        return {"name": None, "description": None, "raw": {}}
    end = t.find("\n---", 3)
    block = t[3:end] if end > 0 else ""
    out = {}
    key = None
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            key = m.group(1)
            out[key] = m.group(2).strip()
        elif key and line.startswith((" ", "\t")):
            out[key] += " " + line.strip()
    d = out.get("description")
    if d is not None:
        if d[:1] in "\"'" and d[-1:] == d[:1] and len(d) > 1:
            d = d[1:-1]
        elif d in (">", ">-", "|", "|-", ">+"):
            d = ""
    return {"name": out.get("name"), "description": d, "raw": {k: v for k, v in out.items() if k not in ("description",)}}

rows = []
def add(src, kind, dirname, path):
    r = fm(path)
    if r is None:
        return
    d = r["description"] or ""
    rows.append({
        "source": src, "kind": kind, "dir": dirname, "name": r["name"],
        "desc_chars": len(d), "has_desc": bool(d),
        "flags": [k for k in r["raw"] if k in ("disable-model-invocation", "user-invocable", "allowed-tools", "model", "argument-hint", "when_to_use")],
        "file_bytes": os.path.getsize(path),
    })

H = os.path.expanduser("~/.claude")
for p in sorted(glob.glob(H + "/skills/*/SKILL.md")):
    add("installed-skills", "skill", os.path.basename(os.path.dirname(p)), p)
for p in sorted(glob.glob(H + "/commands/sc/*.md")):
    add("installed-commands", "command", os.path.basename(p)[:-3], p)
M = "/home/coder/workspaces/IronClaude/.claude/skills"
for p in sorted(glob.glob(M + "/*/SKILL.md")):
    add("main-checkout-skills", "skill", os.path.basename(os.path.dirname(p)), p)
json.dump(rows, open(sys.argv[1] if len(sys.argv) > 1 else "/dev/stdout", "w"), indent=0)
