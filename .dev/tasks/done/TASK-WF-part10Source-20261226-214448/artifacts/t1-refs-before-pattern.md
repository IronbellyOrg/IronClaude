argv: git grep -n -F _SESSION_ID_PATTERN -- . ':!.dev' ':!.claude-audit'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=2 of=2 truncated=no
raw: .dev/evidence/TASK-WF-part10Source-20261226-212827/t1-refs-before-pattern-20261226T215712Z-a37736b2.log sha256=a37736b23313d9ac193bdb899d3b74f35323fd896b94b56fe1f04597dab00a51 bytes=197 lines=2 redactions=0
@@ raw 1-2 sha256=a37736b23313d9ac193bdb899d3b74f35323fd896b94b56fe1f04597dab00a51
src/superclaude/cli/install_hooks.py:650:_SESSION_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]+$")
src/superclaude/cli/install_hooks.py:662:    return bool(_SESSION_ID_PATTERN.match(session_id or ""))
