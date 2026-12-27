"""Read-only structure counts of the three part 02 sessions. Prints type names, key names and numbers only."""

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, "/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording")
from expcost import sessions  # noqa: E402

D = Path.home() / ".claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanupaudit-fable"
IDS = ("490ea005-9034-453d-84fb-c6c4b633cade", "33970e3d-5db9-4f0d-8c8f-839fea6f16d9",
       "34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4")

for ident in IDS:
    path = D / f"{ident}.jsonl"
    print("=====", ident[:8])
    types, subtypes, keys, stops = Counter(), Counter(), {}, Counter()
    last_line = {}
    totals_raw = []
    for number, record in sessions.records(path):
        kind = record["type"]
        types[kind] += 1
        keys.setdefault(kind, set()).update(record)
        if kind == "system":
            subtypes[str(record.get("subtype"))] += 1
            if record.get("compactMetadata"):
                meta = record["compactMetadata"]
                print("compact at line", number, {k: v for k, v in meta.items() if isinstance(v, (int, float))})
        if record.get("isCompactSummary"):
            types["compact-summary-line"] += 1
        if record.get("isApiErrorMessage"):
            types["api-error-line"] += 1
        if kind == "assistant":
            message = record.get("message") or {}
            last_line[message.get("id")] = number
        if kind == "cost-state":
            totals_raw.append((number, record))
    print("types", dict(types))
    print("system subtypes", dict(subtypes))
    for kind in ("cost-state", "api-request", "api-request-blob", "api-request-shape", "api-request-route",
                 "call-started", "tools-used", "queue-operation"):
        if kind in keys:
            print(kind, "keys", sorted(keys[kind]))
    replies = sessions.replies(path)
    helpers = sessions.helper_files(path)
    merged = sessions.merge_replies([replies, *[sessions.replies(p) for p in helpers.values()]])
    for number, record in totals_raw:
        usage = record.get("modelUsage") or {}
        extra = {k: v for k, v in record.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
        print("total at line", number, "numbers", extra)
        for model, counts in usage.items():
            print("  ", model, {k: v for k, v in counts.items() if isinstance(v, (int, float))})
        before = [r for r in replies if last_line[r["call_id"]] <= number]
        print("   main replies up to here", len(before),
              {n: sum(r[n] for r in before) for n in sessions.TOKEN_NAMES})
    print("main replies", len(replies), "helper files", len(helpers), "all replies", len(merged))
    print("zero-usage replies", sum(all(r[n] == 0 for n in sessions.TOKEN_NAMES) for r in merged),
          "zero-output replies", sum(r["tokens_out"] == 0 for r in merged))
    links = sessions.helper_links(path)
    print("helper links", len(links), "links without a file",
          len([k for k in (links if isinstance(links, dict) else []) if k not in helpers]))
    sub = D / ident / "subagents"
    if sub.is_dir():
        names = [p.name for p in sub.rglob("*") if p.is_file()]
        print("files under subagents", len(names), "suffixes",
              dict(Counter(n.split(".", 1)[-1] for n in names)),
              "compact files", sum("compact" in n for n in names),
              "nested folders", sum(1 for p in sub.rglob("*") if p.is_dir()))
        total_types = Counter()
        for p in helpers.values():
            for _, record in sessions.records(p):
                if record["type"] == "system":
                    total_types["system:" + str(record.get("subtype"))] += 1
                if record.get("isCompactSummary"):
                    total_types["compact-summary-line"] += 1
                if record.get("isApiErrorMessage"):
                    total_types["api-error-line"] += 1
        print("helper notices", dict(total_types))
