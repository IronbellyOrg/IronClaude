argv: uv run python .dev/tasks/done/TASK-WF-part05Request-20261227-150617/artifacts/t4-doc-checks.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=75 of=94 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/after-final-doc-checks-20261227T154204Z-49db1935.log sha256=49db1935ed5ebe5afb971f0743c5d4f46e9c12faacba0765406e5d3db027ec4e bytes=4349 lines=94 redactions=0
@@ raw 1-31 sha256=cab790e8e9934753f58f23e80cc04fec941d9de8b464a6870d0a2f4a532a47e9
refused: /tmp/tmp58x4y578/repo: git cat-file failed: fatal: path 'exp/markers/s1.json' exists on disk, but not in 'HEAD'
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
@@ raw 51-94 sha256=295deb4dd75a610eb6d66331d9a4640c16b42dd6169d268312a4fe997e471f16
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
passed: s1 c2849ac939a9d530e950c6319c1d0b4524da8beaf44200f23251290194629c87
s1: no result
ok   P10 the four commands
ok   P11 no check record is written
ok   limit: an import of an import is not frozen
ok   limit: a dynamic import is not frozen
ok   limit: an unreadable private folder is skipped
ok   limit: a linked results folder is read from disk
ok   limit: a late failure leaves a marker without its freeze file, start refused
ok   limit: a damaged freeze file makes the scorer exit 2 with no result
ok   limit: a replaced freeze file makes the scorer exit 2 with no result
ok   P10 verify takes the root hash of the marker
ok   P10 there is no other command
ok   P5 recorded files in path order
ok   P5 linked exp/wordlist.txt is reported as exp/wordlist.txt
ok   P6 linked exp/wordlist.txt refuses a freeze
ok   P5 linked src/superclaude/cli is reported as src/superclaude/cli
ok   P6 linked src/superclaude/cli refuses a freeze
ok   P5 linked exp/plan/freeze.json is reported as exp/plan/freeze.json
ok   P6 linked exp/plan/freeze.json refuses a freeze
ok   P5 linked exp/plan is reported as exp/plan/freeze.json
ok   P6 linked exp/plan refuses a freeze
ok   P9 the scorer uses the same function
ok   limit: a full disk on restore leaves the new freeze file beside the earlier marker
ok   limit: a start is then refused for both
ok   limit: a newer list in the user's cache is the one loaded
ok   limit: the proxy loads its list through that function (source read)

0 missed
