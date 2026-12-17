"""S5: per-session measurement of the first model request (start-up context).

For every transcript modified in the last N days (default 3) under ~/.claude/projects:
  * start-up tokens = input + cache_creation + cache_read of the first assistant response
  * the request that produced it (api-request -> shape {system, tools} + tail blobs {messages}),
    split into parts by CHARACTER COUNT only (no text is stored).
Writes one JSON object per session to argv[1] (jsonl). Sizes only.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from multiprocessing import Pool
from pathlib import Path

ROOT = Path.home() / ".claude" / "projects"
DAYS = float(os.environ.get("DAYS", "3"))

SEC = re.compile(
    r"^(?:(?P<hook>(?:SessionStart|SubagentStart|UserPromptSubmit)(?::\S+)? hook (?:success|additional context)):"
    r"|(?P<env># Environment$|You have been invoked in the following environment)"
    r"|(?P<style># Output Style:)"
    r"|(?P<agents>Available agent types for the Agent tool)"
    r"|(?P<mcp># MCP Server Instructions)"
    r"|(?P<skills>The following skills are available)"
    r"|(?P<deferred>(?:The following deferred tools|<available-deferred-tools>))"
    r")",
    re.M,
)
# sub-sections inside hook output (several hooks concatenate)
HOOKSUB = re.compile(r"^(PRAGMATIC MODE ACTIVE|PONYTAIL MODE ACTIVE|# Bash Inspection Batching Policy|<session-context|<persisted-output>|📊 Git)", re.M)
CONTENTS = re.compile(r"^Contents of (\S+) \(", re.M)


def compact(x):
    return len(json.dumps(x, separators=(",", ":"), ensure_ascii=False))


def hook_label(head: str, body: str) -> str:
    ev = head.split(" ")[0].split(":")[0]
    kind = "ctx" if "additional context" in head else "out"
    return f"hook:{ev}:{kind}"


def sub_label(chunk: str) -> str:
    s = chunk.lstrip()
    for key, lab in (("PRAGMATIC MODE ACTIVE", "pragmatic"), ("PONYTAIL MODE ACTIVE", "ponytail"), ("# Bash Inspection Batching Policy", "bash_policy"),
                     ("<session-context", "session_context"), ("<persisted-output>", "persisted_preview"), ("📊 Git", "git_summary")):
        if s.startswith(key):
            return lab
    return "other"


def split_system_text(t: str, parts: dict):
    idx = [m for m in SEC.finditer(t)]
    bounds = [(m.start(), m) for m in idx]
    if not bounds or bounds[0][0] > 0:
        bounds.insert(0, (0, None))
    for i, (st, m) in enumerate(bounds):
        en = bounds[i + 1][0] if i + 1 < len(bounds) else len(t)
        chunk = t[st:en]
        if m is None:
            lab = "sysmsg:other"
        elif m.group("hook"):
            lab = hook_label(m.group("hook"), chunk)
            # split hook body into its known sub-blocks
            body_start = len(m.group(0))
            body = chunk[body_start:]
            subs = list(HOOKSUB.finditer(body))
            if subs:
                b2 = [(0, None)] + [(s.start(), s) for s in subs if s.start() > 0] if subs[0].start() > 0 else [(s.start(), s) for s in subs]
                for j, (s0, _) in enumerate(b2):
                    e0 = b2[j + 1][0] if j + 1 < len(b2) else len(body)
                    piece = body[s0:e0]
                    parts[f"{lab}:{sub_label(piece)}"] = parts.get(f"{lab}:{sub_label(piece)}", 0) + len(piece)
                parts[f"{lab}:header"] = parts.get(f"{lab}:header", 0) + body_start
                continue
            lab = f"{lab}:{sub_label(body)}"
        else:
            lab = "sysmsg:" + next(k for k in ("env", "style", "agents", "mcp", "skills", "deferred") if m.group(k))
        parts[lab] = parts.get(lab, 0) + len(chunk)


def classify_user_text(t: str, parts: dict, files: dict):
    if t.startswith("<system-reminder>\nCodebase and user instructions"):
        ms = list(CONTENTS.finditer(t))
        parts["instr:preamble"] = parts.get("instr:preamble", 0) + (ms[0].start() if ms else len(t))
        for i, m in enumerate(ms):
            en = ms[i + 1].start() if i + 1 < len(ms) else len(t)
            files[m.group(1)] = files.get(m.group(1), 0) + (en - m.start())
            parts["instr:files"] = parts.get("instr:files", 0) + (en - m.start())
        return
    if t.startswith("<system-reminder>\nAs you answer"):
        lab = "ctx:gitstatus+date" if "gitStatus" in t else "ctx:date_or_other"
    elif t.startswith("<system-reminder>\nAttribution"):
        lab = "ctx:attribution"
    elif t.startswith("<system-reminder>"):
        lab = "reminder:other"
    else:
        lab = "user_prompt"
    parts[lab] = parts.get(lab, 0) + len(t)


def scan(path_str: str):
    p = Path(path_str)
    rel = p.relative_to(ROOT).parts
    sub = "subagents" in rel
    rec = {"file": path_str, "project": rel[0], "sub": sub}
    if sub:
        meta = p.with_suffix(".meta.json")
        try:
            rec["agentType"] = json.loads(meta.read_text()).get("agentType")
        except (OSError, ValueError):
            rec["agentType"] = None
    shapes, blobs, reqs, first = {}, {}, {}, None
    try:
        fh = p.open(errors="replace")
    except OSError:
        return rec
    with fh:
        for n, line in enumerate(fh):
            if n > 4000:
                break
            try:
                e = json.loads(line)
            except ValueError:
                continue
            t = e.get("type")
            if t == "api-request-shape":
                shapes[e["shapeHash"]] = e["shape"]
            elif t == "api-request-blob":
                blobs[e["hash"]] = e["message"]
            elif t == "api-request":
                reqs[e["id"]] = e
            elif t == "assistant" and (e.get("message") or {}).get("usage"):
                first = e
                break
    if first is None:
        return rec
    u = first["message"]["usage"]
    rec["model"] = first["message"].get("model") or first.get("requestedModel")
    rec["ts"] = first.get("timestamp")
    rec["fresh"], rec["cwrite"], rec["cread"] = u.get("input_tokens", 0), u.get("cache_creation_input_tokens", 0), u.get("cache_read_input_tokens", 0)
    rec["s0"] = rec["fresh"] + rec["cwrite"] + rec["cread"]
    r = reqs.get(first.get("requestRef"))
    if r is None:
        rec["norequest"] = True
        return rec
    rec["querySource"] = r.get("querySource")
    sh = shapes.get(r.get("shapeHash"))
    if sh is None:
        rec["noshape"] = True
        return rec
    parts, files, tools = {}, {}, {}
    rec["sys_blocks"] = [len(b.get("text", "")) for b in sh.get("system", [])]
    parts["system_prompt"] = sum(rec["sys_blocks"])
    for tl in sh.get("tools", []):
        name = tl.get("name", "?")
        grp = "tools:builtin" if not name.startswith("mcp__") else "tools:mcp:" + name.split("__")[1]
        c = compact(tl)
        tools[name] = c
        parts[grp] = parts.get(grp, 0) + c
    other_shape = {k: compact(v) for k, v in sh.items() if k not in ("system", "tools")}
    if other_shape:
        rec["shape_other"] = other_shape
    missing = 0
    for h in r.get("tail", []):
        m = blobs.get(h) if isinstance(h, str) else None
        if m is None:
            missing += 1
            continue
        c = m.get("content")
        if m.get("role") == "system":
            split_system_text(c if isinstance(c, str) else "".join(b.get("text", "") for b in c), parts)
            continue
        if isinstance(c, str):
            classify_user_text(c, parts, files)
        else:
            for b in c:
                if b.get("type") == "text":
                    classify_user_text(b.get("text", ""), parts, files)
                else:
                    parts["msg:nontext"] = parts.get("msg:nontext", 0) + compact(b)
    rec["missing_blobs"] = missing
    rec["parts"], rec["instr_files"], rec["tools"] = parts, files, tools
    rec["n_tools"] = len(tools)
    rec["chars_tools"] = sum(v for k, v in parts.items() if k.startswith("tools:"))
    rec["chars_text"] = sum(v for k, v in parts.items() if not k.startswith("tools:"))
    return rec


if __name__ == "__main__":
    cutoff = time.time() - DAYS * 86400
    files = [str(f) for f in ROOT.rglob("*.jsonl") if f.stat().st_mtime >= cutoff]
    with Pool(16) as pool, open(sys.argv[1], "w") as out:
        n = 0
        for rec in pool.imap_unordered(scan, files, chunksize=2):
            out.write(json.dumps(rec) + "\n")
            n += 1
    print("files", len(files), "written", n)
