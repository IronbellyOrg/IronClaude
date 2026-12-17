"""M9: how much of the bill is the fixed start-up context of each session, and how much of Read output is a repeat read.
Aggregates only; usage de-duplicated by message id. Weights: fresh 1.0, cache write 1.25, cache read 0.1, output 5.0."""

from __future__ import annotations

import json
import os
import statistics as st
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

ROOT = Path.home() / ".claude" / "projects"


def rchars(b):
    c = b.get("content")
    if isinstance(c, str):
        return len(c)
    return sum(len(x.get("text", "")) for x in (c or []) if isinstance(x, dict))


def scan(path_str: str) -> dict:
    path = Path(path_str)
    rel = path.relative_to(ROOT).parts
    out = {"sub": "subagents" in rel, "project": rel[0]}
    turns, idx = [], {}
    reads_by_id = {}
    read_chars_first = read_chars_repeat = read_chars_big = read_chars_all = 0
    seen = set()
    try:
        fh = path.open(errors="replace")
    except OSError:
        return out
    with fh:
        for line in fh:
            if '"usage"' not in line and '"tool_result"' not in line:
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
                    turns[idx[mid]] = tuple(max(a, b) for a, b in zip(turns[idx[mid]], row))
                else:
                    idx[mid] = len(turns)
                    turns.append(row)
                c = m.get("content")
                for b in c if isinstance(c, list) else []:
                    if b.get("type") == "tool_use" and b.get("name") == "Read":
                        i = b.get("input") or {}
                        reads_by_id[b["id"]] = (i.get("file_path"), i.get("offset"), i.get("limit"))
            elif t == "user":
                c = m.get("content")
                for b in c if isinstance(c, list) else []:
                    if b.get("type") == "tool_result" and b.get("tool_use_id") in reads_by_id:
                        ch = rchars(b)
                        key = reads_by_id[b["tool_use_id"]]
                        read_chars_all += ch
                        if ch > 80_000:  # about 20,000 tokens
                            read_chars_big += ch
                        if key in seen:
                            read_chars_repeat += ch
                        else:
                            seen.add(key)
                            read_chars_first += ch
    n = len(turns)
    if not n:
        return out
    f0, c0, r0, o0 = turns[0]
    s0 = f0 + c0 + r0
    first_cost = f0 + 1.25 * c0 + 0.1 * r0 + 5 * o0
    units = sum(t[0] + 1.25 * t[1] + 0.1 * t[2] + 5 * t[3] for t in turns)
    out.update(n=n, s0=s0, s0_create=c0, s0_read=r0, first_cost=first_cost, prefix_cost=first_cost - 5 * o0 + 0.1 * s0 * (n - 1), units=units,
               read_all=read_chars_all, read_repeat=read_chars_repeat, read_big=read_chars_big)
    return out


def summarize(rows):
    rows = [d for d in rows if "n" in d]
    if not rows:
        return {}
    units = sum(d["units"] for d in rows)
    pref = sum(d["prefix_cost"] for d in rows)
    s0 = sorted(d["s0"] for d in rows)
    ra = sum(d["read_all"] for d in rows) or 1
    return {
        "sessions": len(rows), "units_M": round(units / 1e6, 1),
        "startup_context_tokens": {"median": s0[len(s0) // 2], "p10": s0[len(s0) // 10], "p90": s0[len(s0) * 9 // 10], "mean": round(sum(s0) / len(s0))},
        "startup_prefix_share_of_units_pct": round(100 * pref / units, 1),
        "median_turns": st.median(d["n"] for d in rows),
        "read_tokens_M": round(ra / 4 / 1e6, 1), "read_repeat_pct_of_read": round(100 * sum(d["read_repeat"] for d in rows) / ra, 1),
        "read_over_20k_tokens_pct_of_read": round(100 * sum(d["read_big"] for d in rows) / ra, 1),
    }


if __name__ == "__main__":
    files = [str(p) for p in ROOT.rglob("*.jsonl")]
    files.sort(key=lambda f: -os.path.getsize(f))
    res = []
    with Pool(24) as pool:
        for d in pool.imap_unordered(scan, files, chunksize=4):
            res.append(d)
    out = {"ALL": summarize(res), "main": summarize([d for d in res if not d["sub"]]), "subagent": summarize([d for d in res if d["sub"]])}
    # how a 10k-token smaller start-up context would change the bill (read at 0.1 for every later turn, write at 1.25 once)
    def save(rows, tokens=10_000):
        return sum(tokens * (1.25 + 0.1 * (d["n"] - 1)) for d in rows if "n" in d and d["s0"] > tokens)
    allu = sum(d["units"] for d in res if "n" in d) or 1
    out["saving_if_startup_context_10k_tokens_smaller"] = {"units_M": round(save(res) / 1e6, 1), "pct_of_all_units": round(100 * save(res) / allu, 2)}
    out["saving_if_startup_context_20k_tokens_smaller"] = {"units_M": round(save(res, 20_000) / 1e6, 1), "pct_of_all_units": round(100 * save(res, 20_000) / allu, 2)}
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1))
    print(json.dumps(out))
