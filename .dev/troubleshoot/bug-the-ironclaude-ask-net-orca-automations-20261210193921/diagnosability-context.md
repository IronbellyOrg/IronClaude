# Diagnosability Context Card

**Issue**: ironclaude-ask-net precheck never exits 1, starting a Claude session every 5 minutes
**failing_component**: src/superclaude/cli/asks/relay.py check() (relay.py:200-216) and its coverage producers src/superclaude/cli/sweep/probes.py:947, src/superclaude/cli/sweep/report.py:899-919
**Verdict**: sufficient (S4, with caveat)
**Complexity**: non-trivial (scope spans >2 files +1; cause class performance/resource +1)
**Hard-stop fired**: false
**Round**: n/a (no tasklist emitted; discriminator-required: no)
**Captured bytes (failing run)**: n/a (production output keeps only the exit code; the parent captured the arms directly, N4-N6)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | yes | Orca automation run history (prior O8) and timestamped sweep JSON (sweep/commands.py:595, 1 h retention) |
| Where | yes | sweep JSON ask_coverage.unknown_rows lists row ids (report.py:907-909); ask ledger lists pending rows |
| Why   | partial | no per-row reason and no recorded check() branch (relay.py:208, probes.py:947); recovered for this run by direct probes N4-N6 |

## Branch A — Log-call inventory

26 hits; no logging framework; every exit-0 branch of check() silent; per-row coverage reason collapsed to one flag; report reason line misstates the rule (report.py:412 vs probes.py:947). `degraded`: false.

## Branch B — Log-config reachability

No log level; latest.json (last-writer-wins) and 1 h timestamped JSON are the reachable sinks; check() reasons filtered_out. `degraded`: false.

## Sufficiency rubric application

Row fired: S4 (When yes, Where yes, Why partial; sinks reach disk). S14 not applicable: the disputed datum (which arm of relay.py:214 and which rows) was observed directly in N6 and N4-N5. One producer survives (P2), so discriminator-required: no.

## Implication for diagnosis confidence

Existing sinks (sweep JSON, ask ledger, Orca run history) answer when and where; the parent's in-process probes answered why for this run.
Gap: production never records which check() arm passed or why a row is coverage-unknown, and the report text misdescribes the rule.
Consequence: the diagnosis rests on direct observation this run, not on persisted history; earlier runs' reasons are inferred.
Next step: proceed to hypotheses; recording the reason is a follow-up, not a prerequisite.

## Tasklist reference

n/a (verdict=sufficient)
