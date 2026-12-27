"""Pick the sessions of the part 02 exploration by the plan's rule (read-only). Prints ids, counts and folders only.

usage: pick-p2.py <how many eligible to list>
Skips: helper files; a session with no running total; one with a call (own or helper files) that writes a progress.md;
one with a recorded cwd equal to, containing or lying under the folder of a running claude process; one written in the
last hour.
"""

import hashlib
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, "/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording")
from expcost import sessions, survey  # noqa: E402


def running_folders():
    found = set()
    for proc in Path("/proc").iterdir():
        if not proc.name.isdigit():
            continue
        try:
            if (proc / "comm").read_text().strip() == "claude":
                found.add(os.readlink(proc / "cwd"))
        except OSError:
            continue
    return found


def folders_of(path):
    """Every cwd recorded in a session file, in order of first appearance."""
    seen = {}
    with open(path, "rb") as handle:
        for line in handle:
            try:
                cwd = json.loads(line).get("cwd")
            except (ValueError, AttributeError):
                continue
            if isinstance(cwd, str) and cwd:
                seen.setdefault(cwd, None)
    return list(seen)


def related(a, b):
    return a == b or a.startswith(b.rstrip("/") + "/") or b.startswith(a.rstrip("/") + "/")


def judge(path, running):
    """None when the session is eligible, else why it is skipped."""
    if time.time() - path.stat().st_mtime < 3600:
        return "written-in-last-hour"
    folders = folders_of(path)
    if not folders:
        return "no-cwd"
    if any(related(folder, other) for folder in folders for other in running):
        return "running-process"
    if not sessions.running_totals(path):
        return "no-total"
    for one in (path, *sessions.helper_files(path).values()):
        if any(call["record_path"] for call in sessions.tool_calls(one)):
            return "writes-progress"
    return None


def main(limit):
    running = running_folders()
    projects = Path.home() / ".claude/projects"
    listed = [p for p in survey.session_paths(projects) if p.parent.name != "subagents" and not p.name.startswith("agent-")]
    skipped, eligible = {}, []
    for path in listed:
        try:
            why = judge(path, running)
        except sessions.UsageError as error:
            why = "unreadable:" + str(error).split(": ", 1)[-1][:40]
        if why:
            skipped[why] = skipped.get(why, 0) + 1
            continue
        helpers = len(sessions.helper_files(path))
        eligible.append((path, helpers))
        if len(eligible) >= limit and any(h for _, h in eligible):
            break
    print("running client folders:", len(running))
    print("skipped before the list was full:", json.dumps(skipped, sort_keys=True))
    for path, helpers in eligible:
        print(json.dumps({
            "path": str(path), "helpers": helpers, "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "age_hours": round((time.time() - path.stat().st_mtime) / 3600, 1),
            "first_cwd": folders_of(path)[0],
        }))


if __name__ == "__main__":
    main(int(sys.argv[1]))
