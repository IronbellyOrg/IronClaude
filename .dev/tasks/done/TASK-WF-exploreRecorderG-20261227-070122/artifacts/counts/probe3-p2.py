"""Read-only: reply sizes around the places a call could be missing. Prints numbers and field names only."""

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, "/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording")
from expcost import sessions  # noqa: E402

D = Path.home() / ".claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanupaudit-fable"


def size(reply):
    return {n.replace("tokens_", ""): reply[n] for n in sessions.TOKEN_NAMES}


for ident in ("490ea005-9034-453d-84fb-c6c4b633cade", "33970e3d-5db9-4f0d-8c8f-839fea6f16d9",
              "34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4"):
    path = D / f"{ident}.jsonl"
    print("=====", ident[:8])
    replies = sessions.replies(path)
    print("first reply", size(replies[0]))
    print("last three replies", [size(r) for r in replies[-3:]])
    print("largest context (in+read+write)",
          max(r["tokens_in"] + r["tokens_cache_read"] + r["tokens_cache_write"] for r in replies))
    refs, requests, boundary = Counter(), [], None
    line_of = {}
    for number, record in sessions.records(path):
        if record["type"] == "api-request":
            requests.append((number, record.get("id")))
        elif record["type"] == "assistant":
            refs[str(record.get("requestRef"))] += 1
            line_of[(record.get("message") or {}).get("id")] = number
        elif record["type"] == "system" and record.get("subtype") == "compact_boundary":
            boundary = number
        if record.get("isCompactSummary"):
            content = (record.get("message") or {}).get("content")
            length = len(content) if isinstance(content, str) else sum(len(b.get("text", "")) for b in content)
            print("compaction summary characters", length, "at line", number)
        if record.get("isApiErrorMessage"):
            print("error notice line", number, "status", record.get("apiErrorStatus"), "type",
                  record.get("apiErrorType"), "streamCut", record.get("streamCutCause") is not None)
    unused = [number for number, rid in requests if str(rid) not in refs]
    print("request records no reply points at", len(unused), "at lines", unused[:12])
    if boundary:
        before = [r for r in replies if line_of[r["call_id"]] < boundary]
        after = [r for r in replies if line_of[r["call_id"]] > boundary]
        print("compact boundary line", boundary, "reply before", size(before[-1]), "reply after", size(after[0]))
