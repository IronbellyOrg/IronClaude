"""Wave 5.x drift guard: recompute the input tree hash from the snapshot's own file list and compare. Read-only."""
import hashlib
import json
import pathlib
import re

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
snap = (ROOT / ".dev/reflect/pre-remediationSourc-20261220234450/artifacts/input-snapshot.yaml").read_text()
old = dict(re.findall(r"- path: (\S+)\n    sha256: (\w+)", snap))
want = re.search(r"input_tree_sha256: (\w+)", snap).group(1)
now = []
diff = []
for rel, sha in sorted(old.items()):
    p = ROOT / rel
    cur = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
    if cur != sha:
        diff.append({"path": rel, "old_sha": sha, "new_sha": cur, "change_kind": "removed" if cur is None else "modified"})
    now.append((rel, cur))
tree = hashlib.sha256(json.dumps(sorted(now), separators=(",", ":")).encode()).hexdigest()
print(json.dumps({"input_tree_sha256_snapshot": want, "input_tree_sha256_now": tree, "input_drift_detected": tree != want, "diff": diff, "file_count": len(old)}, indent=1))
