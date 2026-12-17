# Diagnosability Context Card

**Issue**: Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker
**failing_component**: src/superclaude/core/WORKER-CONTRACT.md
**Verdict**: insufficient
**Complexity**: trivial (score 0: one file in scope, no intermittent or performance keywords, no multi-module trace, cause class not in the heavy set)
**Hard-stop fired**: false (insufficient + trivial is a soft-warn)
**Round**: 1 of 3
**Captured bytes (failing run)**: n/a (audit-time only; the incident was never captured)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | no | The contract requires no record of a held-back message (wave1_6-branch-A.md: :165 logs sends only; :107 one run-note line per message ID with no hold reason). |
| Where | partial | Six written gates can produce "send nothing" (producers.md P1-P6); which one fired in the incident is unknown. |
| Why   | no | The coordinator's screen-read result (`tail`, `draft`) is not recorded; "empty prompt" is undefined (:124). |

## Branch A, log-call inventory

15 hits, none a logger call for this decision. By type: contract-described run-note writes and gates (markdown rules), launch-time `behind_ccsession` read (keeps `tail`, drops `draft`), silent exception conversions in orca_worktree.py. No logger or error reporter in scope. `degraded`: true.

## Branch B, log-config reachability

No configuration governs the decision. Only transcript retention (`cleanupPeriodDays`, installer raises to 90 days) and report/ledger paths exist. reachability: none to map. `degraded`: true.

## Sufficiency rubric application

Row fired: S10 (no logger calls, no print, no error reporter near the symptom site) → insufficient. S14 not applied: no evidence yet that a layer dropped the datum, although `behind_ccsession` discards `draft` (that function is not the coordinator's decision path).

## Implication for diagnosis confidence

Existing instrumentation: none for this decision; the model's reading of the input box is unrecorded.
Gap: what `orca terminal read --screen --json` returns for an empty prompt, a suggestion, a real draft and both.
Consequence: any cause beyond "the contract has no definition of an empty prompt" is a hypothesis, not an observation; confidence is capped by the discriminator rows.
Next step: proceed (soft-warn); run tasklist rows D1-D6 on a disposable session to settle whether a plain-text distinction exists. Until then keep the veto.

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/diagnosability-tasklist.md
