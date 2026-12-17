"""Pilot measure: from a session transcript's first request, report skills-listing block size, entry names,
entries with/without description, and first-turn token usage. Sizes, names, counts only (no message text).
Usage: uv run python measure.py <session-id> [more ids]"""
import json
import re
import sys
from pathlib import Path

ROOT = Path.home() / ".claude" / "projects"
SKL = re.compile(r"^The following skills are available[^\n]*\n", re.M)
NEXT = re.compile(r"^(?:\S+(?::\S+)? hook (?:success|additional context):|# MCP Server Instructions|Available agent types|When you launch multiple agents|# Environment$|# Output Style:)", re.M)
ENTRY = re.compile(r"^- (?P<name>\S+?)(?: \((?P<alias>[^)]*)\))?(?:: (?P<desc>.*))?$")


def measure(sid):
    p = next(ROOT.glob(f"*/{sid}.jsonl"))
    blobs, reqs, first = {}, {}, None
    with open(p, errors="replace") as fh:
        for n, line in enumerate(fh):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            t = e.get("type")
            if t == "api-request-blob":
                blobs[e["hash"]] = e["message"]
            elif t == "api-request":
                reqs[e["id"]] = e
            elif t == "assistant" and (e.get("message") or {}).get("usage") and first is None:
                first = e
    out = {"session": sid, "transcript": str(p), "model": (first or {}).get("message", {}).get("model")}
    u = (first or {}).get("message", {}).get("usage", {})
    out["first_turn_usage"] = {k: u.get(k) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")}
    out["first_turn_total_in"] = sum(v or 0 for v in out["first_turn_usage"].values())
    r = reqs.get(first.get("requestRef")) if first else None
    blocks = []
    for h in (r or {}).get("tail", []):
        m = blobs.get(h)
        if not m:
            continue
        c = m["content"] if isinstance(m["content"], str) else "".join(b.get("text", "") for b in m["content"])
        for mm in SKL.finditer(c):
            st = mm.start()
            nx = NEXT.search(c, mm.end())
            blocks.append(c[st: nx.start() if nx else len(c)])
    if blocks:
        b = max(blocks, key=len)
        ents = [ENTRY.match(l) for l in b.split("\n")]
        ents = [m for m in ents if m]
        names = [m.group("name") for m in ents]
        withd = [m.group("name") for m in ents if m.group("desc")]
        out.update(block_chars=len(b), n_blocks=len(blocks), n_entries=len(names), n_with_desc=len(withd),
                   desc_chars=sum(len(m.group("desc") or "") for m in ents), names=names, with_desc=withd)
    return out


if __name__ == "__main__":
    for sid in sys.argv[1:]:
        o = measure(sid)
        Path(f"{sid}.measure.json").write_text(json.dumps(o, indent=1))
        print({k: v for k, v in o.items() if k not in ("names", "with_desc")})
