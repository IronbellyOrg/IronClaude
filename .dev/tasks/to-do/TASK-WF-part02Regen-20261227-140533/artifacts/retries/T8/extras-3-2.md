argv: uv run pytest tests/cli/test_verify_sync_hooks.py tests/test_precommit_evidence_exclusions.py tests/unit/test_shadow_results_rules.py -v -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=8 of=88 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/extras-3-2-20261228T112805Z-9749dd45.log sha256=9749dd45a00c99e71d47a9b7a18358b4db8b741d1b945a4db3c56fae0dab8444 bytes=12205 lines=88 redactions=0
@@ raw 1-7 sha256=31181b4b8460eb761f80ab65751b1c0c1666042f39e9dd7a3fcd36762f7faac1
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1442/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1442
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 72 items
@@ raw 88-88 sha256=f9f2589bf2d021339b2e703080ad58f45f77bf9c3fb10eb648198e8de7f854ab
======================== 72 passed, 1 warning in 12.04s ========================
