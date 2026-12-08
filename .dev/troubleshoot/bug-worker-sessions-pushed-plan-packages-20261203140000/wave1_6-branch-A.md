# Wave 1.6 branch A (log-call inspection), persisted by the orchestrator from the analyst's returned data

query_target: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (paths below are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1147/). degraded: false. The analyst used Grep and Read only.

The analyst returned 17 hits. They are kept here in condensed form; none was dropped.

| line | call_type | what it is | captured_bytes (parent-supplied transcript sizes, not the size of the line) |
|---|---|---|---|
| remediate.py:104 | print (stdout) | `print(json.dumps({"route": r, "forced": forced}))`, the only record of route=escalate; no counts, no reason, no timestamp; written to no file | 15253012 and 26300564 |
| remediate.py:731 | print (stdout) | `_json` wrapper prints the result of mark, archive, place, restore, release, prepare; the mark FAIL result exists only in the transcript; no gate reads it | 15253012 and 26300564 |
| remediate.py:725 | print (stdout) | `reserve` subcommand result | 15253012 and 26300564 |
| remediate.py:815 | print (stderr) | `E-REMEDIATE-*` error path; fires only on an error, never on a successful escalate or FAIL mark | null |
| remediate.py:818 | print (stderr) | `E-REMEDIATE-IO` path | null |
| remediate.py:814, 817, 89, 152, 162, 207, 493, 532, 551 | exception_handler | each reports a code and message through stderr or `_fail`; richness rich | null |
| remediate.py:196/199 | exception_handler | re-raises; the inner OSError handler swallows silently (cleanup); richness minimal | null |
| remediate.py:359 | exception_handler | `except FileExistsError: continue`, an intentional retry; richness silent | null |
| sc-workflow-protocol/SKILL.md:101 | caller (lead only) | Wave 4R text that runs the helper; the analyst saw only truncated lines 101, 103, 109 | null |

Summary: no `logging`, logger or error-reporter use in the component (0 logging calls, 0 reporter inits, 0 structured log files). Its only signals are the stdout JSON at lines 104 and 731 and the stderr error lines at 815 and 818. Neither `refs/remediation.md` (line 5) nor `refs/return-contract.md` (line 31) contains a log call. The launch template has no route, escalate or remediate rule (its only grep hit is the `spec-route` line 59) and nothing in it tells a worker to stop on escalate or FAIL.
