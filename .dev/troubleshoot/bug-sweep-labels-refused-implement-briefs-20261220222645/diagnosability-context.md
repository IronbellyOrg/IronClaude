# Diagnosability Context Card

**Issue**: Sweep labels refused /sc:implement briefs as frozen plans although the worker contract exempts those input and review refusals from a freeze
**failing_component**: src/superclaude/cli/sweep/classify.py (policy_of, _freeze_codes, _rule_waiting_signal)
**Verdict**: insufficient (static instrumentation); the disputed datum was observed directly by an executed probe, see below
**Complexity**: trivial (score 0: one file, no stack trace, no intermittent or performance keywords, no cause class from the race, stale-state, resource or substituted-primitive rows)
**Hard-stop fired**: false
**Round**: 1 of 3
**Captured bytes (failing run)**: n/a (audit-time only; no log stream exists)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | no | no timestamped logger calls in the sweep package (Branch A) |
| Where | yes | policy label printed at report.py:652 and :1028; evidence text at classify.py:307-310 names the code |
| Why   | partial | the label carries no reason; the STOP code is re-derivable from contract reason and blocked_question text (classify.py:184-186) |

## Branch A — Log-call inventory

Total: 5. Breakdown by call_type: logger_call: 0 | print: 0 | exception_handler: 5 | error_reporter_init: 0. Exception-handler richness: rich: 0 | minimal: 4 | silent: 1. `degraded`: false. None of them is on the path from a STOP code to `policy_of`.

## Branch B — Log-config reachability

Effective log level for `classify.py`: none (the sweep package has no logging). Source: n/a. Per-Branch-A-hit reachability_verdict summary: reaches_sink: 0 | filtered_out: 0 | unknown: 0 for logs; the datum itself reaches the report file and stdout JSON (commands.py:668). `degraded`: false.

## Sufficiency rubric application

Row fired: S10 (no logger calls, no print, no error reporter near the symptom site). Reason: pure functions with no diagnostic output (Branch A). S14 does not apply: no layer drops or substitutes the datum; the label is the function's own return value. After the provenance-bound observation (artifacts/probe_before.txt, artifacts/probe_before_ref.txt, same shell, 2026-12-20) S10 still matches statically, so the verdict stays `insufficient`; trivial complexity makes it a soft-warn. `discriminator-required: yes` (3 surviving producers); the 7 discriminator rows were all executed in this run.

## Implication for diagnosis confidence

Existing instrumentation: none; the sweep package has no logging.
Gap: nothing records which STOP code made a row frozen.
Consequence: the missing logging does not limit this diagnosis, because the label is a deterministic return value that an executed probe captured at the production boundary for every code in question.
Next step: proceed to hypothesis formation; no instrumentation patch is needed.

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/diagnosability-tasklist.md
