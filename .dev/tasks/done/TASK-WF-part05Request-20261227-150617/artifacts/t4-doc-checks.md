argv: uv run python .dev/tasks/to-do/TASK-WF-part05Request-20261227-150617/artifacts/t4-doc-checks.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=72 of=81 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/t4-doc-checks-20261227T152900Z-f5709ba5.log sha256=f5709ba53393df787b20b721361cf297bb8ddf18aaabf253593720db135ceea3 bytes=3548 lines=81 redactions=0
@@ raw 1-32 sha256=b449d7d7350d5bc1f74cf4d2db656dac0b4b7e7c9c2025ab7cfcda0a15f136db
refused: exp/markers/s1.json: is missing or is not a marker
refused: /tmp/tmpawgl7lb2/repo: git cat-file failed: fatal: path 'exp/markers/s1.json' exists on disk, but not in 'HEAD'
refused: exp/markers/s1.json: the study already has a marker
ok   P1 the five named files
ok   P1 scored cases and prompts
ok   P1 every ftd python file and every top python file
ok   P1 nothing else: no pilot case, no other file
ok   P1 refused without plan/analysis-plan.md
ok   P1 refused without plan/pass-rule.json
ok   P1 refused without plan/arms.json
ok   P1 refused without cases/case-list.jsonl
ok   P1 refused without wordlist.txt
ok   P1 refused with an empty folder of cases/scored/c01/task.md
ok   P1 refused with an empty folder of prompts/find.txt
ok   P2 a direct import and its package files
ok   P2 the fixed list
ok   P2 an import that is no file refuses
ok   P2 refused without src/superclaude/cli/review/decide/eval/runner_supervisor.py
ok   P2 refused without src/superclaude/cli/review/decide/eval/runner_env.py
ok   P2 refused without src/superclaude/cli/review/decide/eval/evidence.py
ok   P2 refused without src/superclaude/cli/review/decide/eval/proxy.py
ok   P2 refused without src/superclaude/cli/review/decide/eval/calls.py
ok   P2 refused without src/superclaude/cli/pipeline/process.py
ok   P2 refused without src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
ok   P2 refused without src/superclaude/skills/ccsession-tag/models.py
ok   P2 refused without src/superclaude/skills/ccsession-tag/ccsession-models.json
ok   P3 the root hash
ok   P3 without the study name
ok   P4 the keys, sorted
ok   P4 a failed replace keeps the old file
ok   P4 plain study names
ok   P5 expected values come back
@@ raw 42-81 sha256=e9437acb46dec71b3fc4d317993d907ce3d5b770f10e2156b62fba546809d29e
ok   P6 shallow clone
ok   P6 file under private
ok   P6 link under private
ok   P6 scored row
ok   P6 unscored row is accepted
ok   P6 unreadable rows
ok   P6 outside a repository
ok   P6 link under cases/scored at freeze
ok   P6 link under prompts at freeze
ok   P6 link under ftd at freeze
ok   P7 marker content
ok   P7 a marker is never replaced
ok   P7 failed marker write, earlier freeze file False
ok   P7 failed marker write, earlier freeze file True
ok   P7 the freeze file first
ok   P8 refused before a commit
ok   P8 passes after it
ok   P8 other bytes than HEAD: markers/s1.json
ok   P8 other bytes than HEAD: plan/freeze.json
ok   P8 verify must pass
ok   P8 superclaude from elsewhere
ok   P8 a marker of another study
ok   P9 not committed shows no result
ok   P9 file-name order, last line, the HEAD copy
ok   P9 outside git the disk
ok   P9 the scorer uses the same function
ok   P10 verify takes the marker's root hash
passed: s1 c2849ac939a9d530e950c6319c1d0b4524da8beaf44200f23251290194629c87
s1: no result
ok   P10 the four commands
ok   P11 no check record is written
ok   limit: an import of an import is not frozen
ok   limit: a dynamic import is not frozen
ok   limit: an unreadable private folder is skipped
ok   limit: a linked results folder is read from disk
ok   limit: a late failure leaves a marker without its freeze file, start refused
ok   limit: the scorer reads --freeze
ok   limit: the proxy model list can come from a cache

0 missed
