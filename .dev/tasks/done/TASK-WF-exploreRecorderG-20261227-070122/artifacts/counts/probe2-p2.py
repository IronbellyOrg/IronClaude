"""Read-only: request records against replies in the three part 02 sessions. Prints names and numbers only."""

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
    helpers = sessions.helper_files(path)
    all_sources, requests, without = Counter(), 0, 0
    helper_req_gap = Counter()
    for label, one in [("main", path), *[("helper", p) for p in helpers.values()]]:
        sources, assistant_ids, req_ids, akeys = Counter(), set(), [], set()
        replies = set()
        for _, record in sessions.records(one):
            if record["type"] == "api-request":
                req_ids.append((record.get("id"), record.get("querySource")))
                sources[str(record.get("querySource"))] += 1
            elif record["type"] == "assistant":
                akeys.update(record)
                message = record.get("message") or {}
                if message.get("model") != sessions.SYNTHETIC:
                    replies.add(message.get("id"))
                    assistant_ids.update(v for v in (message.get("id"), record.get("requestId"), record.get("uuid")) if v)
        requests += len(req_ids)
        unmatched = Counter(str(src) for rid, src in req_ids if rid not in assistant_ids)
        if label == "main":
            print("main: replies", len(replies), "request records", len(req_ids), "by source", dict(sources))
            print("main: request ids matching no reply", dict(unmatched))
            print("assistant keys", sorted(akeys))
            sample = req_ids[0][0] if req_ids else None
            print("request id prefix", str(sample).split("_")[0][:6], "reply id prefix",
                  str(next(iter(replies), "")).split("_")[0][:6])
        else:
            all_sources.update(sources)
            helper_req_gap["files where requests != replies"] += len(req_ids) != len(replies)
            helper_req_gap["requests"] += len(req_ids)
            helper_req_gap["replies"] += len(replies)
    if helpers:
        print("helpers:", dict(helper_req_gap), "by source", dict(all_sources))
        sub = D / ident / "subagents"
        print("other entries", [str(p.relative_to(sub)).split("-")[0][:20] + "... " + p.suffix
                                for p in sub.rglob("*") if p.is_file() and p.suffix not in (".jsonl", ".json")])
        print("top folders of the session", sorted(p.name for p in (D / ident).iterdir()))
