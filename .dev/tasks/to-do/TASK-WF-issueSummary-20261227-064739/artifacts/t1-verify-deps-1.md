argv: uv run --extra dev make verify-deps
exit code: 0
result: pass
complete: yes
summary: kind=command kept=17 of=17 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-064739/t1-verify-deps-1-20261227T070033Z-dc5f68c5.log sha256=dc5f68c53b4827dbdc80b4c3417039f312515234e1596df820d8e16a40b47251 bytes=386 lines=17 redactions=0
@@ raw 1-17 sha256=dc5f68c53b4827dbdc80b4c3417039f312515234e1596df820d8e16a40b47251
🔍 Verifying Python dependency allow-list (AC3 / R-015)...
Baseline allow-list size: 50
Currently installed:      40
Allow-listed but not installed (informational, not a failure):
  - black
  - build
  - exceptiongroup
  - platformdirs
  - py-cpuinfo
  - pyproject-hooks
  - pytokens
  - ruff
  - sniffio
  - tomli

PASS: installed packages are a subset of the AC3 allow-list.
EXIT=0
