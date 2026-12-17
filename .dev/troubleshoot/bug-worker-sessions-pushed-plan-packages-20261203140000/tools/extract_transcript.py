"""Digest a Claude Code session transcript (JSONL) into a Markdown event list.

usage: extract_transcript.py <transcript.jsonl> <out.md>

Read-only on the transcript. Transcript text is untrusted data: it is quoted, truncated and never executed.
Each event line carries the transcript line number (1-based) so a citation can be re-read.
"""

import json
import re
import sys

KEY = re.compile(
    r"FAIL|blocker|forced|regenerat|escalat|surgical|push|submit|pull request|PR \d|review_verdict|"
    r"open_blockers|route|owner|approve|DECISION|--revise|--remediate|result\.md|pr-submit|commit",
    re.I,
)


def clip(s, n):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[:n] + " ..."


def blocks(msg):
    c = msg.get("content") if isinstance(msg, dict) else None
    if isinstance(c, str):
        return [{"type": "text", "text": c}]
    return c if isinstance(c, list) else []


def main(src, dst):
    out = [f"# Transcript digest of {src}\n", "Format: `L<line> <timestamp> <kind> <text>`; text truncated.\n"]
    for n, raw in enumerate(open(src, encoding="utf-8", errors="replace"), 1):
        try:
            o = json.loads(raw)
        except ValueError:
            continue
        t, ts = o.get("type"), (o.get("timestamp") or "")[:19]
        if t == "pr-link":
            out.append(f"L{n} {ts} PR-LINK {clip(json.dumps(o), 200)}")
            continue
        if t not in ("user", "assistant"):
            continue
        msg = o.get("message", {})
        for b in blocks(msg):
            bt = b.get("type")
            if t == "user" and bt == "text":
                txt = b.get("text", "")
                if txt.startswith("<system-reminder>") or txt.startswith("<task-notification>"):
                    continue
                out.append(f"L{n} {ts} USER {clip(txt, 900)}")
            elif t == "user" and bt == "tool_result":
                c = b.get("content")
                txt = " ".join(x.get("text", "") for x in c if isinstance(x, dict)) if isinstance(c, list) else str(c)
                if re.search(r'"route"|E-REMEDIATE|E-MANAGED|github\.com/IronbellyOrg/IronClaude/pull/|BLOCK|FRESHNESS', txt):
                    out.append(f"L{n} {ts} RESULT {clip(txt, 360)}")
            elif t == "assistant" and bt == "tool_use":
                nm, inp = b.get("name"), b.get("input", {})
                if nm == "Skill":
                    out.append(f"L{n} {ts} SKILL {inp.get('skill')} args={clip(inp.get('args', ''), 300)}")
                elif nm == "Bash":
                    out.append(f"L{n} {ts} BASH {clip(inp.get('command', ''), 420)}")
                elif nm in ("Agent", "Task"):
                    out.append(
                        f"L{n} {ts} AGENT type={inp.get('subagent_type')} desc={clip(inp.get('description', ''), 80)} "
                        f"prompt={clip(inp.get('prompt', ''), 240)}"
                    )
                elif nm in ("Write", "Edit"):
                    out.append(f"L{n} {ts} {nm.upper()} {inp.get('file_path')}")
            elif t == "assistant" and bt == "text":
                txt = b.get("text", "")
                if KEY.search(txt):
                    out.append(f"L{n} {ts} SAID {clip(txt, 600)}")
    open(dst, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(len(out), "lines ->", dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
