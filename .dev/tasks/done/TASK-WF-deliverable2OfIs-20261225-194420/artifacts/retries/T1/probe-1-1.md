3bbf5e5ed20fc95456960c824925ae361336002f
family: outline-line-text
defect form: a line number of `src/superclaude/pr_submit/fsm.py` written in the frozen file beside quoted text that is on another line of that file.
command: grep -n -F -e "245" -e "244" .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/t1-frozen-cases.md
before:
226:- The line a diff is taken to have changed: L = 245 (`authorized = bool(p1 and p2 and p3 and p4 and p5 > 0)`).
coupled sites: none in the frozen file (lines 227 and 254 to 256 name L only by the letter; the range 221 to 252 on line 227 is correct against the live file). `t1-frozen-cases.sha256` depends on the frozen file's bytes and is retaken after the fix.
after:
226:- The line a diff is taken to have changed: L = 244 (`authorized = bool(p1 and p2 and p3 and p4 and p5 > 0)`).
after (hash file): retaken at 2026-12-25T19:58:20Z, sha256 b50d0b26febaa90c84e2c032f3109f707918f533b5587ff09fbbb462dc64bc46
