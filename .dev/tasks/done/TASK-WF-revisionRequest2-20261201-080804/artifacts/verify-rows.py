"""Task 2 defect checks (b), (d) and (e) on the register rows S-255 to S-265 (read-only).

(b) re-runs the search the rows S-256 to S-264 state (pattern, scope: the draft lines after the register section,
    no limit) and prints count and total; (d) lists the directories of the bare file names the rows use at pin 2;
(e) prints the line at pin 2 for every `path:line` the rows cite, so that it can be read against the cited purpose.
Usage: uv run python -I verify-rows.py <draft>
"""
import re
import subprocess
import sys

PIN2 = "6cc2e8291258e25d6fce531a72137ee8a7b0002e"
draft = open(sys.argv[1], encoding="utf-8").read().split("\n")


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, errors="replace").stdout


# (b)
end = max(i for i, l in enumerate(draft) if "<!-- /section:register -->" in l)
after = draft[end + 1 :]
print(f"(b) draft lines after the register section: {len(after)}")
for n in (966, 967, 968, 977, 978, 981, 987, 988, 990):
    pat = re.compile(r"(#|PR |pull request |pulls/)%d([^0-9]|$)" % n, re.I)
    hits = [i + end + 2 for i, l in enumerate(after) if pat.search(l)]
    print(f"(b) #{n}: count={len(hits)} total={len(hits)} lines={hits[:5]}")

# (d)
tree = git("ls-tree", "-r", "--name-only", PIN2).split("\n")
for name in ("WORKER-CONTRACT.md", "SKILL.md", "claim.md", "labels.md", "issue.md", "worker-brief.txt", "hooks.json",
             "launch-prompt.md", "test_worker_contract.py", "chains.md", "orca_worktree.py", "test_issue_protocol.py",
             "test_issue_orca_worktree.py", "brief.py", "cli.py"):
    dirs = [t for t in tree if t.split("/")[-1] == name]
    print(f"(d) {name}: {len(dirs)} file(s) at pin 2" + ("" if len(dirs) == 1 else ": " + ", ".join(dirs[:5])))

# (e)
CORE = "src/superclaude/core/WORKER-CONTRACT.md"
CLAIM = "src/superclaude/skills/sc-issue-protocol/refs/claim.md"
ISSUE = "src/superclaude/commands/issue.md"
LABELS = "src/superclaude/skills/sc-issue-protocol/refs/labels.md"
BRIEF = "src/superclaude/cli/issue_pipeline/templates/worker-brief.txt"
LAUNCH = "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md"
HOOKS = "src/superclaude/hooks/hooks.json"
TEST = "tests/skills/test_worker_contract.py"
cites = [
    (CORE, [23, 86, 93, 95, 96, 97, 99, 149, 174, 279, 323, 330, 333, 334, 350, 359]),
    (TEST, [223, 235, 1286, 1413]),
    (CLAIM, [66, 67, 83, 124, 127, 128, 168]),
    (ISSUE, [95, 97, 99, 102]),
    (LABELS, [56, 65]),
    (BRIEF, [1, 9, 33, 35]),
    (LAUNCH, [16]),
    (HOOKS, [190, 200]),
]
for path, nums in cites:
    text = git("show", f"{PIN2}:{path}").split("\n")
    for n in nums:
        l = text[n - 1] if n - 1 < len(text) else "<no such line>"
        print(f"(e) {path.split('/')[-1]}:{n}: {l[:150]}")
