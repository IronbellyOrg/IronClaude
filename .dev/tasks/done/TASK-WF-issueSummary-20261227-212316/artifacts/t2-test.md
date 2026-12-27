argv: uv run pytest tests/contracts tests/roadmap/test_threshold_registry.py -q
exit code: 4
result: fail
complete: no
summary: kind=pytest kept=10 of=10 truncated=no
raw: .dev/evidence/T2/t2-test-20261227T214358Z-346e527a.log sha256=346e527a15ff85e5589a523b9e97c7329c5a302915ccd3e49230e33be604ceb3 bytes=680 lines=10 redactions=0
@@ raw 1-10 sha256=346e527a15ff85e5589a523b9e97c7329c5a302915ccd3e49230e33be604ceb3
ERROR: file or directory not found: tests/roadmap/test_threshold_registry.py


=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1776/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1776/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1776
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 warning in 0.01s
