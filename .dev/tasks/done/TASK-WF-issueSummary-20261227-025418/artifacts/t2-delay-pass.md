argv: uv run pytest tests/hooks/test_launch_job_identity.py::test_signal_cancellation_cleans_ordinary_descendants_only -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=8 of=17 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-025418/t2-delay-pass-20261227T041553Z-f9a7f58d.log sha256=f9a7f58d9f4ba8c1aac6533ec8ad2e9ed897666bb837e9441a382066703742b9 bytes=1056 lines=17 redactions=0
@@ raw 1-7 sha256=6f14410e7dbb164da63ac3a56474c02ccf5d6f9f09812a09cc4ccf9e0a4af635
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1953
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 3 items
@@ raw 17-17 sha256=8d37861f040f58454b9cd935dbffd8cc3c7b5c309e66b61bb055cb5fb4d37f7b
========================= 3 passed, 1 warning in 3.73s =========================
