# Diagnosability Context Card

**Issue**: Worker sessions pushed plan packages with review_verdict FAIL into pull requests 1129, 1132 and 1137
**failing_component**: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
**Verdict**: partial
**Complexity**: trivial (score 1: scope spans more than 2 files; no intermittent, performance or security signal)
**Hard-stop fired**: false
**Round**: 0 of 3 (the counter only counts tasklists with `discriminator-required: yes`; none here)
**Captured bytes (failing run)**: 15253012 (issue-881 transcript) and 26300564 (issue-706 transcript), whole-session sizes supplied by the parent

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | partial | The helper prints no timestamp. The session transcripts timestamp every tool call, so each `route` and `mark` call is placed in time (tier1-observation.md). That is a property of the capture, not of the component. |
| Where | yes | `route` and `mark` results are printed by name at remediate.py:104 and :731, and the transcripts record the command and its output together. |
| Why | partial | The printed route carries no counts or reason; the counts appear only in the command line the worker typed. The reason a worker went on to publish is not recorded anywhere (reasoning is absent from the transcripts). |

## Branch A — Log-call inventory

17 hits near `remediate.py`. Total: 17. call_type: print 5 | exception_handler 11 | logger_call 0 | error_reporter_init 0 | caller lead 1. Exception-handler richness: rich 9 | minimal 1 | silent 1. `degraded`: false.

## Branch B — Log-config reachability

Effective log level for `remediate.py`: none (no logging, no verbosity flag). Source: none; the repository hook files register no PostToolUse hook on Bash. Per-Branch-A-hit reachability_verdict: reaches_sink 0 | filtered_out 0 | unknown 0 (empty list returned); the stdout reaches the worker's session transcript unfiltered. `degraded`: false.

## Sufficiency rubric application

Row fired: S9 (only `print()` statements, no structured logger) → `partial` (deterministic). S14 did not apply: the disputed datum (the route result) is not dropped or substituted; it is printed and captured. S1 to S3 did not match.
Reason: the incident itself is fully observed in the captured transcripts, so evidence for diagnosis is sufficient for the question asked; the audit verdict describes the component's own instrumentation, which is thin. The verdict is `partial` as the rubric gives it.

## Implication for diagnosis confidence

Existing instrumentation: two stdout prints and error-path stderr lines; no log file, no timestamp, no counts in the printed route.
Gap: the helper leaves no durable record of an escalate or FAIL, and nothing reads the one it prints.
Consequence: the diagnosis rests on the transcripts, not on the component's own signal; a worker's reasons stay unobserved.
Next step: proceed to hypothesis work; the tasklist records the capture routes (a durable record of route and mark results is also part of the fix proposal).

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/diagnosability-tasklist.md
