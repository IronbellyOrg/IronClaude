# Diagnosability Context Card

**Issue**: /sc:pr-submit pushes a remediation without checking that the pull request is still open, so a fix can reach a merged or closed pull request's obsolete branch
**failing_component**: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md (Wave 6 pre-push head guard, lines 338-339), with src/superclaude/pr_submit/fsm.py and refs/conflict-mechanical.md section 7
**Verdict**: partial
**Complexity**: trivial (score 1: scope spans more than 2 files; no intermittent, performance, stack-trace or security signal)
**Hard-stop fired**: false
**Round**: 1 of 3 (the counter is not incremented: `discriminator-required: no`)
**Captured bytes (failing run)**: n/a (audit-time only; there is no failing run to capture, the defect is a missing check in protocol prose)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | partial | `RunLog.append` stamps `timestamp: None` unless the caller supplies one (`run_log.py:115`); push events are ordered by event id. |
| Where | yes | `push_decision`, `push_initiated`, `push_completed` and `terminal_halted` name the cycle, SHAs and branch (`fsm.py:362-377`). |
| Why   | no | No event records the PR state or branch presence at push time; in off mode no signal says the state was never checked (branch A answer). |

## Branch A, log-call inventory

0 stdlib logger calls, 0 prints, 0 error-reporter inits in `src/superclaude/pr_submit/`. The signal is the run log (JSONL audit events): 3 push events plus recovery and halt events, none carrying PR state. One console notice ("Remediation is unprotected", `SKILL.md:329`). `degraded`: false (analyst used Grep/Read; codegraph index was stale and was not used).

## Branch B, log-config reachability

No logging config, no environment variable and no disable switch for the run log; the sink is reached whenever the SKILL opens a run log (`reaches_sink` 5, `filtered_out` 2: the Wave 0 guard events in off mode and the draft-only `pr_not_open` gate, `unknown` 1). `degraded`: false.

## Sufficiency rubric application

Row fired: S8 analogue (structured events exist but none carry the missing datum; deterministic, so `partial`). S14 does not apply: the datum is not dropped by an intermediate layer, it is never read. Reason the audit does not block the diagnosis: the claim is a static defect, evidenced by reading `SKILL.md:338-339`, `merge_guard.py:515-516,578-579` and `fsm.py:665-689`, and by the executed driver observation (`repro/test_repro_unchecked_state.py`, 3 passed).

## Implication for diagnosis confidence

Existing instrumentation: run-log push events with SHAs and branch, no PR state.
Gap: after the fact, nothing shows whether the PR was open when a push happened.
Consequence: root-cause evidence comes from source, not from a failing run; a runtime capture of `gh pr view` for a merged PR with a deleted branch was not made (no live PR, no outward action).
Next step: proceed to the hypothesis; the fix should also record the checked state in the stop event (a proposal, see the report).

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/diagnosability-tasklist.md
