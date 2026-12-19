# Diagnosability Context Card

**Issue**: Closeout script steps do not refuse a pull request that has not merged, so a hand-run on an open pull request prints a result as if it merged
**failing_component**: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
**Verdict**: partial
**Complexity**: trivial (score 0: one file, no intermittent or performance words, stack-trace rule not applicable)
**Hard-stop fired**: false
**Round**: 1 of 3
**Captured bytes (failing run)**: n/a (no run was captured; re-run permitted is unknown)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | partial | One stdout line per step; no timestamps. Not needed for a missing guard, which is a static fact of the source. |
| Where | yes | Branch A: every success-like printer is a known `settle.sh:<line>` (producers.md P1-P11); Branch B: reachability reaches_sink for the stderr lines. |
| Why   | partial | The result lines carry no merge-state field and gh/orca stderr is discarded, so a run cannot show why a line was printed; the source can (no `mergedAt` test, entry has no PR argument, task never reads PR state). |

## Branch A - Log-call inventory

Worker returned 29 hits (condensed in wave1_6-branch-A.md). Mostly `print` result lines (issue_out, task_out, EVIDENCE, ENTRY printf) and silent handlers (`2>/dev/null`). Exception-handler richness: silent for the gh/orca/jq reads. `degraded`: false.

## Branch B - Log-config reachability

No verbosity switch exists in settle.sh (no DEBUG/VERBOSE/LOG_*); `TMPDIR` only moves scratch dirs. Stderr lines at 62, 287, 1195, 1232 all reach_sink (terminal on a hand run). `degraded`: false.

## Sufficiency rubric application

Row fired: S8-like (few result lines, silent handlers, no merge-state field) gives `partial` because the symptom is deterministic and its cause is statically readable. The discriminator trigger (`discriminator-required: yes`, producers.md has 11 surviving rows) also forces at least `partial`. Interpretation note: the trigger's purpose is to separate competing explanations for one observed value. Here the 11 rows are independent sites that each lack the same guard, not competing explanations, and every one is observed in source in this run; the literal clause is nevertheless applied (verdict partial, tasklist emitted) and the limit is recorded in Grounding Gaps.

## Implication for diagnosis confidence

Existing signal: one fixed-token stdout line per step; no merge-state field and discarded gh/orca stderr.
Gap: a live run cannot show why a line was printed, and none was executed (re-run permission unknown).
Consequence: the diagnosis rests on static source reading, which is complete for "no step tests the merge state"; it does not prove what a live open-PR run prints.
Next step: proceed to hypothesis; validate the fix by the regression matrix with fake gh/orca commands, not live calls.

## Tasklist reference

.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/diagnosability-tasklist.md
