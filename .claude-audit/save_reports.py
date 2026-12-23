"""Audit helper: save each scanner's final reply, word for word, as its batch report."""

import json
import re
from pathlib import Path

SUB = Path(
    "/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanup-audit/"
    "2696450c-2e62-40a3-ab55-513bfd3cc5f8/subagents"
)
saved = set()
for log in sorted(SUB.glob("agent-a*.jsonl")):
    batch = re.search(r"You are batch (\d+) of 67", log.read_text()[:4000])
    if not batch:
        continue
    num = f"{int(batch.group(1)):02d}"
    last = None
    for line in log.read_text().split("\n"):  # splitlines() also cuts at U+2028
        if not line:
            continue
        msg = json.loads(line).get("message") or {}
        if msg.get("role") != "assistant" or not isinstance(msg.get("content"), list):
            continue
        for part in msg["content"]:
            text = part.get("text") if part.get("type") == "text" else None
            if part.get("type") == "tool_use" and part.get("name") == "SendMessage":
                text = part["input"].get("message")
            if isinstance(text, str) and "## Keep (verified legitimate)" in text:
                last = text
    if last:
        start = last.find("# Batch")
        Path(f".claude-audit/pass1/batch-{num}.md").write_text(last[max(start, 0) :].strip() + "\n")
        saved.add(int(num))

listed = {}
for report in Path(".claude-audit/pass1").glob("batch-*.md"):
    num = int(report.stem.split("-")[1])
    wanted = re.findall(r"^(\S.*)\n  live_referrers=", Path(f".claude-audit/pass1/input/batch-{num:02d}.txt").read_text(), re.M)
    text = report.read_text()
    missing = [p for p in wanted if f"`{p}`" not in text]
    if missing:
        listed[num] = missing
print("saved", len(saved), "missing files by batch:", {n: len(m) for n, m in sorted(listed.items())})
for n, m in sorted(listed.items()):
    print(n, m[:5])
