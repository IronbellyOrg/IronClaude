"""S8: s5 measurement + (a) skill-listing and agent-listing size by source group, (b) number of real turns and
cost units per session (usage de-duplicated by message id; weights fresh 1.0, cache write 1.25, cache read 0.1, output 5.0).
Sizes only; no text is stored. Output: jsonl, one record per transcript."""

from __future__ import annotations

import json
import os
import re
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s5_measure as s5  # noqa: E402

H = Path.home()
USER_SKILLS = {p.name for p in (H / ".claude" / "skills").iterdir() if p.is_dir()}
MAIN_PROJ_SKILLS = {p.name for p in (H / "workspaces" / "IronClaude" / ".claude" / "skills").iterdir() if p.is_dir()}
USER_AGENTS = {p.stem for p in (H / ".claude" / "agents").glob("*.md")}
ENTRY = re.compile(r"^- (?P<name>\S+?)(?: \((?P<alias>[^)]*)\))?(?:: (?P<desc>.*))?$")


def skill_group(name: str) -> str:
    if name.startswith("sc:"):
        return "skills:commands_sc"
    if ":" in name:
        return "skills:plugin:" + name.split(":")[0]
    if name.startswith("bmad-") or name == "setup-bmad":
        return "skills:bmad"
    if name.startswith("sc-"):
        return "skills:our_sc_protocols"
    if name in USER_SKILLS or name in MAIN_PROJ_SKILLS:
        return "skills:our_other"
    return "skills:builtin"


def agent_group(name: str) -> str:
    if ":" in name:
        return "agents:plugin:" + name.split(":")[0]
    if name in USER_AGENTS:
        return "agents:ours"
    return "agents:builtin"


def listing_groups(text: str, kind: str, out: dict):
    cur = f"{kind}:header"
    for line in text.split("\n"):
        m = ENTRY.match(line)
        if m:
            cur = skill_group(m.group("name")) if kind == "skills" else agent_group(m.group("name"))
            out[cur + ":n"] = out.get(cur + ":n", 0) + 1
        out[cur] = out.get(cur, 0) + len(line) + 1


SKL = re.compile(r"^The following skills are available[^\n]*\n", re.M)
AGL = re.compile(r"^Available agent types for the Agent tool:\n", re.M)
NEXT = re.compile(r"^(?:\S+(?::\S+)? hook (?:success|additional context):|# MCP Server Instructions|The following skills are available|Available agent types|When you launch multiple agents|# Environment$|# Output Style:)", re.M)


def detail(path_str: str):
    rec = s5.scan(path_str)
    # listings: re-read the first request's system-role blobs
    if "parts" in rec:
        groups = {}
        with open(path_str, errors="replace") as fh:
            shapes, blobs, reqs, first = {}, {}, {}, None
            for n, line in enumerate(fh):
                if n > 4000:
                    break
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                t = e.get("type")
                if t == "api-request-blob":
                    blobs[e["hash"]] = e["message"]
                elif t == "api-request":
                    reqs[e["id"]] = e
                elif t == "assistant" and (e.get("message") or {}).get("usage"):
                    first = e
                    break
        r = reqs.get(first.get("requestRef")) if first else None
        for h in (r or {}).get("tail", []):
            m = blobs.get(h)
            if not m or m.get("role") != "system":
                continue
            c = m["content"] if isinstance(m["content"], str) else "".join(b.get("text", "") for b in m["content"])
            for rx, kind in ((SKL, "skills"), (AGL, "agents")):
                for mm in rx.finditer(c):
                    st = mm.end()
                    nx = NEXT.search(c, st)
                    listing_groups(c[st: nx.start() if nx else len(c)], kind, groups)
        rec["listing_groups"] = groups
    # turns and units over the whole file
    idx, turns = {}, []
    try:
        with open(path_str, errors="replace") as fh:
            for line in fh:
                if '"usage"' not in line:
                    continue
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get("type") != "assistant":
                    continue
                m = e.get("message") or {}
                u = m.get("usage") or {}
                mid = m.get("id") or f"_{len(turns)}"
                row = (u.get("input_tokens", 0), u.get("cache_creation_input_tokens", 0), u.get("cache_read_input_tokens", 0), u.get("output_tokens", 0))
                if mid in idx:
                    turns[idx[mid]] = tuple(max(a, b) for a, b in zip(turns[idx[mid]], row))
                else:
                    idx[mid] = len(turns)
                    turns.append(row)
    except OSError:
        pass
    rec["n_turns"] = len(turns)
    rec["units"] = sum(t[0] + 1.25 * t[1] + 0.1 * t[2] + 5 * t[3] for t in turns)
    return rec


if __name__ == "__main__":
    days = float(os.environ.get("DAYS", "100000"))
    cutoff = time.time() - days * 86400
    files = [str(f) for f in s5.ROOT.rglob("*.jsonl") if f.stat().st_mtime >= cutoff]
    files.sort(key=lambda f: -os.path.getsize(f))
    with Pool(20) as pool, open(sys.argv[1], "w") as out:
        for rec in pool.imap_unordered(detail, files, chunksize=2):
            out.write(json.dumps(rec) + "\n")
    print("files", len(files))
