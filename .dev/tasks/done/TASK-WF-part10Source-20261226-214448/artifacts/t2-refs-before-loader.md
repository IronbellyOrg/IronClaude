argv: git grep -n -F load_bash_inspection_policy -- . ':!.dev' ':!.claude-audit'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=4 of=4 truncated=no
raw: .dev/evidence/TASK-WF-part10Source-20261226-212827/t2-refs-before-loader-20261226T220250Z-a7b5f2a1.log sha256=a7b5f2a1e400bca1dde134e80567d3474e8617ab5e8fb99c92fa3544c18096ba bytes=340 lines=4 redactions=0
@@ raw 1-4 sha256=a7b5f2a1e400bca1dde134e80567d3474e8617ab5e8fb99c92fa3544c18096ba
src/superclaude/cli/prompt_policy.py:8:def load_bash_inspection_policy() -> str:
src/superclaude/cli/prompt_policy.py:17:BASH_INSPECTION_POLICY = load_bash_inspection_policy()
tests/cli/test_bash_inspection_policy.py:10:    load_bash_inspection_policy,
tests/cli/test_bash_inspection_policy.py:18:    policy = load_bash_inspection_policy()
