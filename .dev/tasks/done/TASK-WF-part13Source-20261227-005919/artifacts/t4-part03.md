argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.28WTYWSC3J PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_install_user_setup.py -k 'odd_orca_output or playwright_browser or version_pinned' -v -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=8 of=29 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t4-part03-20261227T012157Z-3ad45dd8.log sha256=3ad45dd819d8e221eac3b22d3219e3182081544f1176caa37580fa21fe60c3c8 bytes=2475 lines=29 redactions=0
@@ raw 1-7 sha256=656c852f6d99b86a8de140fae6c99810404840a70c480b30a0d87fd7e2168142
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1766/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1766
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 83 items / 70 deselected / 13 selected
@@ raw 29-29 sha256=19e05b83ce16e59c6e25c9eb02bbdbcbe9f9322fb3450af3064db2628f42ad37
================= 13 passed, 70 deselected, 1 warning in 0.93s =================
