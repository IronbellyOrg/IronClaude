"""The one resume call of 1666 part 02, approved by the coordinator with --model claude-sonnet-5-6.

Checks both skips again, resumes session A once with tools off, then prints totals before and after (numbers only).
"""

import importlib.util
import json
import subprocess
import sys
import time
from pathlib import Path

spec = importlib.util.spec_from_file_location("pick", "/tmp/pick-p2.py")
pick = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pick)
from expcost import explore  # noqa: E402

IDENT = "490ea005-9034-453d-84fb-c6c4b633cade"
path = Path.home() / ".claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanupaudit-fable" / f"{IDENT}.jsonl"
why = pick.judge(path, pick.running_folders())
if why:
    sys.exit(f"not resumed: skip rule now applies: {why}")
cwd = pick.folders_of(path)[0]
if not Path(cwd).is_dir():
    sys.exit("not resumed: the first recorded folder no longer exists")
before = explore.compare(path)
print("skips passed at", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "folder", cwd)
print("BEFORE", json.dumps(before, sort_keys=True))
done = subprocess.run(
    ["claude", "-p", "--resume", IDENT, "--model", "claude-sonnet-5-6", "--tools", "", "--strict-mcp-config",
     "--disable-slash-commands", "Reply with the single word ok and do nothing else."],
    cwd=cwd, capture_output=True, text=True, timeout=500, stdin=subprocess.DEVNULL,
)
print("call rc", done.returncode, "reply is ok:", done.stdout.strip().lower().rstrip(".") == "ok",
      "reply characters", len(done.stdout.strip()), "stderr characters", len(done.stderr))
print("AFTER", json.dumps(explore.compare(path), sort_keys=True))
print("new files beside it written in the last 10 minutes",
      [p.name for p in path.parent.glob("*.jsonl") if time.time() - p.stat().st_mtime < 600])
