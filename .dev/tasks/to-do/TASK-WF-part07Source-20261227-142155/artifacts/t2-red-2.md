argv: timeout 120 uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q --timeout 20
exit code: 4
result: fail
complete: no
summary: kind=pytest kept=4 of=5 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t2-red-2-20261227T143533Z-68f55f20.log sha256=68f55f20c2f232e8cc64f3bcc70b602e02500079fb64f249561e19f9eb315fa0 bytes=265 lines=5 redactions=0
@@ raw 1-4 sha256=85f5e38e0d354f5b89d91081b31d5386793f1d0eed62704244788af20a38daf7
ERROR: usage: pytest [options] [file_or_dir] [file_or_dir] [...]
pytest: error: unrecognized arguments: --timeout 20
  inifile: /home/coder/workspaces/worktrees/IronClaude/issue-1670/pyproject.toml
  rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1670
