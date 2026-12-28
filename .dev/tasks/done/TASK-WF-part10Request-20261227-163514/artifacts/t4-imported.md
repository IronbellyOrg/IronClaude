argv: uv run python -c 'import sys,pathlib; sys.path.insert(0,'"'"'.dev/eval-workspaces/exp-find-then-disprove'"'"'); from ftd import freeze; print('"'"'\n'"'"'.join(sorted(map(str, freeze._imported(pathlib.Path.cwd(), '"'"'.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py'"'"')))))'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=8 of=8 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/t4-imported-20261227T171511Z-08e515ee.log sha256=08e515ee0894800ca2a97e33fb0a4fe084b2190a83780c0d149f6c8756339117 bytes=360 lines=8 redactions=0
@@ raw 1-8 sha256=08e515ee0894800ca2a97e33fb0a4fe084b2190a83780c0d149f6c8756339117
src/superclaude/__init__.py
src/superclaude/cli/__init__.py
src/superclaude/cli/review/__init__.py
src/superclaude/cli/review/decide/__init__.py
src/superclaude/cli/review/decide/eval/__init__.py
src/superclaude/cli/review/decide/eval/evidence.py
src/superclaude/cli/review/decide/eval/runner_env.py
src/superclaude/cli/review/decide/eval/runner_supervisor.py
