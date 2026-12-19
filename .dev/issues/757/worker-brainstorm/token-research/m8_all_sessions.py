"""M8: token and tool-output profile of ALL Claude Code sessions on this host (every worktree, every worker, every subagent).
Aggregates only: no message text is stored or printed. Usage is de-duplicated by message id (a response with several content
blocks is written as several lines that repeat the same usage; counting every line over-counts)."""

from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

ROOT = Path.home() / ".claude" / "projects"
W = {"fresh": 1.0, "create": 1.25, "read": 0.1, "out": 5.0}
FILTERABLE_FIRST = {"git", "gh", "pytest", "ruff", "make", "npm", "pnpm", "yarn", "cargo", "go", "tsc", "eslint", "docker",
                    "kubectl", "ls", "find", "grep", "rg", "tree", "diff", "mypy", "jest", "vitest"}


def rchars(b):
    c = b.get("content")
    if isinstance(c, str):
        return len(c)
    return sum(len(x.get("text", "")) for x in (c or []) if isinstance(x, dict))


def bash_cat(cmd: str) -> str:
    s = cmd.strip()
    for _ in range(4):  # drop leading `cd X;`/`cd X &&`/env assignments/`umask`
        m = re.match(r"^(cd\s+\S+\s*(;|&&)\s*|[A-Za-z_][A-Za-z0-9_]*=\S*\s+|umask\s+\d+\s*(;|&&)\s*)", s)
        if not m:
            break
        s = s[m.end():]
    w = s.split()
    if not w:
        return "?"
    first = os.path.basename(w[0])
    if first == "uv" and len(w) > 2 and w[1] == "run":
        first = os.path.basename(w[2]) if w[2] != "python" else "uv run python"
        if first == "pytest":
            return "pytest"
    if first in ("gh", "git", "orca", "orca-ide", "superclaude", "make") and len(w) > 1:
        return f"{first} {w[1]}"
    return first


def scan(path_str: str) -> dict:
    path = Path(path_str)
    rel = path.relative_to(ROOT).parts
    out = {"project": rel[0], "sub": "subagents" in rel, "bytes": path.stat().st_size}
    turns, idx, names = [], {}, {}
    results = []
    try:
        fh = path.open(errors="replace")
    except OSError:
        out["error"] = "open"
        return out
    with fh:
        for line in fh:
            if '"usage"' not in line and '"tool_result"' not in line and '"tool_use"' not in line:
                continue
            try:
                e = json.loads(line)
            except ValueError:
                continue
            m = e.get("message") or {}
            t = e.get("type")
            if t == "assistant":
                u = m.get("usage") or {}
                mid = m.get("id") or f"_{len(turns)}"
                row = (u.get("input_tokens", 0), u.get("cache_creation_input_tokens", 0), u.get("cache_read_input_tokens", 0), u.get("output_tokens", 0))
                if mid in idx:
                    old = turns[idx[mid]]
                    turns[idx[mid]] = tuple(max(a, b) for a, b in zip(old, row))
                else:
                    idx[mid] = len(turns)
                    turns.append(row)
                c = m.get("content")
                for b in c if isinstance(c, list) else []:
                    if b.get("type") == "tool_use":
                        nm = b.get("name", "?")
                        names[b["id"]] = (nm, bash_cat((b.get("input") or {}).get("command", "")) if nm == "Bash" else nm)
            elif t == "user":
                c = m.get("content")
                for b in c if isinstance(c, list) else []:
                    if b.get("type") == "tool_result":
                        nm, cat = names.get(b.get("tool_use_id"), ("?", "?"))
                        results.append((len(turns), rchars(b), nm, cat))
    n = len(turns)
    fresh = sum(t[0] for t in turns); create = sum(t[1] for t in turns); read = sum(t[2] for t in turns); outp = sum(t[3] for t in turns)
    resets = [0]
    for i in range(1, n):
        prev = turns[i - 1][2] + turns[i - 1][1]
        if prev > 50_000 and turns[i][2] < 0.6 * prev:
            resets.append(i)
    resets.append(n)
    big = full = 0
    big_tokens = 0
    for i in range(1, n):
        if turns[i][1] > 100_000:
            big += 1
            big_tokens += turns[i][1]
            prev = turns[i - 1][2] + turns[i - 1][1]
            if turns[i][2] < 0.2 * prev:
                full += 1
    def nxt(i):
        for r in resets:
            if r > i:
                return r
        return n
    chars_tool, chars_cat = Counter(), Counter()
    num_tool, num_cat = Counter(), Counter()
    for pos, ch, nm, cat in results:
        tok = ch / 4
        chars_tool[nm] += ch
        k = nxt(pos) - pos
        num_tool[nm] += tok * k
        if nm == "Bash":
            chars_cat[cat] += ch
            num_cat[cat] += tok * k
    out.update(turns=n, fresh=fresh, create=create, read=read, out_tok=outp, big_writes=big, big_write_tokens=big_tokens, full_rewrites=full,
               resets=len(resets) - 2, chars_tool=dict(chars_tool), chars_cat=dict(chars_cat), rnum_tool=dict(num_tool), rnum_cat=dict(num_cat),
               tool_calls=len(results))
    return out


def units(d):
    return W["fresh"] * d["fresh"] + W["create"] * d["create"] + W["read"] * d["read"] + W["out"] * d["out_tok"]


def agg(rows):
    a = Counter()
    ct, cc, nt, nc = Counter(), Counter(), Counter(), Counter()
    for d in rows:
        for k in ("turns", "fresh", "create", "read", "out_tok", "big_writes", "big_write_tokens", "full_rewrites", "tool_calls", "bytes"):
            a[k] += d.get(k, 0)
        ct.update(d.get("chars_tool", {})); cc.update(d.get("chars_cat", {})); nt.update(d.get("rnum_tool", {})); nc.update(d.get("rnum_cat", {}))
    a["sessions"] = len(rows)
    tot_u = W["fresh"] * a["fresh"] + W["create"] * a["create"] + W["read"] * a["read"] + W["out"] * a["out_tok"]
    tot_chars = sum(ct.values()) or 1
    bash_chars = sum(cc.values()) or 1
    def cats(top):
        out = []
        for k, v in cc.most_common(top):
            tok = v / 4
            out.append({"cat": k, "pct_of_all_tool_chars": round(100 * v / tot_chars, 2), "tokens": round(tok), "R": round(nc[k] / tok, 1) if tok else None})
        return out
    first = lambda k: (k.split() or ["?"])[0]
    filt = sum(v for k, v in cc.items() if first(k) in FILTERABLE_FIRST or k in ("pytest",))
    filt_num = sum(nc[k] for k in cc if first(k) in FILTERABLE_FIRST or k in ("pytest",))
    filt_tok = sum(v / 4 for k, v in cc.items() if first(k) in FILTERABLE_FIRST or k in ("pytest",))
    return {
        "sessions": a["sessions"], "turns_unique": a["turns"], "gb": round(a["bytes"] / 1e9, 2),
        "tokens": {"fresh": a["fresh"], "cache_write": a["create"], "cache_read": a["read"], "output": a["out_tok"]},
        "units_M": round(tot_u / 1e6, 1),
        "cost_share_pct": {"cache_read": round(100 * W["read"] * a["read"] / tot_u, 1), "cache_write": round(100 * W["create"] * a["create"] / tot_u, 1),
                           "fresh_input": round(100 * a["fresh"] / tot_u, 1), "output": round(100 * W["out"] * a["out_tok"] / tot_u, 1)},
        "tool_result_tokens_M": round(tot_chars / 4 / 1e6, 2), "tool_result_share_of_units_pct_at_1x": round(100 * (tot_chars / 4) / tot_u, 2),
        "tool_share_pct": {k: round(100 * v / tot_chars, 1) for k, v in ct.most_common(8)},
        "R_by_tool": {k: round(nt[k] / (v / 4), 1) for k, v in ct.most_common(5) if v},
        "bash_categories": cats(16),
        "rtk_filterable_bash_tokens_M": round(filt_tok / 1e6, 3), "rtk_filterable_pct_of_tool_chars": round(100 * filt / tot_chars, 1),
        "R_filterable": round(filt_num / filt_tok, 1) if filt_tok else None,
        "big_writes": {"count": a["big_writes"], "full_rewrites_after_short_or_any_gap": a["full_rewrites"], "tokens_M": round(a["big_write_tokens"] / 1e6, 1),
                       "share_of_all_cache_write_pct": round(100 * a["big_write_tokens"] / max(1, a["create"]), 1)},
    }


if __name__ == "__main__":
    files = [str(p) for p in ROOT.rglob("*.jsonl")]
    files.sort(key=lambda f: -os.path.getsize(f))
    res = []
    with Pool(24) as pool:
        for i, d in enumerate(pool.imap_unordered(scan, files, chunksize=4), 1):
            res.append(d)
            if i % 2000 == 0:
                print(f"{i}/{len(files)}", file=sys.stderr, flush=True)
    res = [d for d in res if "turns" in d]
    Path(sys.argv[1] + ".perfile.jsonl").write_text("\n".join(json.dumps({k: v for k, v in d.items() if k not in ("chars_tool", "chars_cat", "rnum_tool", "rnum_cat")}) for d in res))
    groups = {
        "ALL": res,
        "main_sessions": [d for d in res if not d["sub"]],
        "subagent_sessions": [d for d in res if d["sub"]],
        "coordinator_dirs_main": [d for d in res if not d["sub"] and "oordinator" in d["project"]],
        "non_coordinator_main": [d for d in res if not d["sub"] and "oordinator" not in d["project"]],
        "non_coordinator_all": [d for d in res if "oordinator" not in d["project"]],
    }
    summary = {k: agg(v) for k, v in groups.items()}
    # distribution of session length and where the money is
    mains = sorted((d for d in res if not d["sub"]), key=lambda d: d["turns"])
    def share(lo, hi):
        sel = [d for d in res if lo <= d["turns"] < hi]
        tot = sum(units(d) for d in res) or 1
        return {"sessions": len(sel), "units_share_pct": round(100 * sum(units(d) for d in sel) / tot, 1)}
    summary["by_session_length_turns"] = {f"{lo}-{hi}": share(lo, hi) for lo, hi in ((0, 20), (20, 100), (100, 500), (500, 2000), (2000, 10**9))}
    proj = Counter()
    for d in res:
        proj[d["project"]] += units(d)
    totu = sum(proj.values()) or 1
    summary["top_projects_by_cost"] = [[k[-60:], round(100 * v / totu, 1)] for k, v in proj.most_common(10)]
    out_path = Path(sys.argv[1])
    out_path.write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary)[:9000])
