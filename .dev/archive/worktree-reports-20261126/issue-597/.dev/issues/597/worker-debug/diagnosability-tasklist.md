# Diagnosability Tasklist

**Issue**: issue 597 conversational research routing
**Verdict**: insufficient
**Complexity**: trivial (score 1: inspected surface spans more than two files)
**failing_component**: src/superclaude/core/CLAUDE.md
**Round**: 1 of 3
**re-run permitted**: unknown for historical session; new paid runs, installs and outward actions refused by brief
**discriminator-required**: yes (the failing-run datum is absent from supplied captured outputs)
**capability-verdict**: blocked for historical causal diagnosis from the available artifacts, not for all future research
**branch**: ironbelly/issue-597
**repro-venue-id**: conversational-research-routing

## Emitter search
emitter-search: n/a (no single-expression predicate: the missing datum is a historical tool/delegate event sequence)
emitters-found: 0 (direct historical routing emitters in inspected instruction surfaces)
already-read-files: 9 (parent's initial source/evidence inputs: issue-summary, accuracy-check, analyze-core, scout header, core CLAUDE, core RULES, deep-research, parity test, technical-architecture; not the number of eligible sinks)
usable-capture-routes: 0 (to the actual historical event sequence in supplied artifacts)

| Candidate channel/site | Actual datum access | Transport and disposition |
|---|---|---|
| .dev/issues/597/issue-summary.md:11 | Secondhand incident description only | Read-only; not an original tool trace. |
| .dev/issues/597/accuracy-check.md:7 | Explicitly says transcript and broader cause unknown | Read-only; excludes claiming recovery from summaries. |
| Scoped .dev/issues/597/ log/JSONL lookup | No supplied failing-run log or JSONL; only this run's audit.log | No historical event sink found within the scoped evidence package. External/private transcript stores were not searched without a session identifier or grant. |
| src/superclaude/cli/eval/claude_process.py:183 | Can request stream-json for a future invocation | No historical output path supplied; future run is separate evidence and needs authorization. |
| tests/cli/eval/test_pty_lifecycle.py:221 | Persists stdout from its own child | Invocation-site sink exists, but no historical child/output provided. Does not automatically guarantee effective roster events. |
| src/superclaude/hooks/scripts/auggie-flag-clear.sh:22 | Only matching Auggie events with pending state | Does not capture Context7/Tavily selection, guide delegation or complete fallback reason. No historical log supplied. |
| Current host-provided guide tool list | Current native-only roster | Does not establish historical tools, available MCPs or the reason for that choice. |

A future capture route is not absent capability in general. The block is the inability to observe the actual disputed historical choices through this task's artifact-only access. No new run was launched and unknown permission was not converted to a refusal. Proposed future one-line summary: `research_route=<observed delegate and first tool>`; absent evidence must be `research_route=unobserved`, never the expected route.

## Discriminator rows
core-rows=2; pack-rows=0; total-rows=2; comparator=none; CONTROL-PROOF: unknown.
No surviving source producer exists, so no fabricated exact/reference producer pairs are emitted.

| ID | Role | Claim and observable | Probe/provenance | Value if claim true | Value if false | Outcome mapping | State/reason |
|---|---|---|---|---|---|---|---|
| M-route | core | A delegate without research MCP access bypassed available MCPs; observe original delegate, effective tools, available parent tools, first call and fallback reason | Read an owner-supplied original transcript with session/run identity; no executable command established | Unknown until a trace shows both availability and incompatible delegation | Unknown until a trace shows capable delegation/direct lookup or legitimate unavailability | Compatible delegation plus missing MCP with tools available is consistent, not causal proof; contrary captured event refutes that instance; missing/error/ambiguous trace is inconclusive | Pending: original transcript absent; actual historical session unobservable |
| M-control | core control | Comparable current captured run follows the preferred route | Separately authorized invocation-site capture; same question and instruction set, effective tools recorded | Unknown: no evidenced predictions for the historical cause | Unknown: no evidenced predictions for the historical cause | Current behavior alone neither proves nor refutes the past; only controls future verification; incomplete output stays unobserved | Pending: no proven comparable control, no authorized model replay; CONTROL-PROOF unknown |

## Hard Constraints
Invocation sites only; additive only; reversible. Any proposed invocation-site instrumentation must carry `# Diagnosability-tasklist instrumentation: revert after defect closed.` This is an evidence-gathering proposal, not a source-fix authorization or an executable remediation plan. Keep native/local fallback valid and redact credentials before transferring captured evidence.

## Implementation tasks
### Preserve the original observation (linked M-route)
No source edit: supply a provenance-bound historical transcript or confirm that it cannot be recovered. Verification: independently inspect actual delegate/tool events and errors, not summary text. Rollback: no change applied.

### Capture a future control only under separate authorization (linked M-control)
Candidate invocation-site sink: tests/cli/eval/test_pty_lifecycle.py:204-221 shows existing transcript persistence; src/superclaude/cli/eval/claude_process.py:170-205 exposes stream-json output. These are leads for an isolated harness, not ready-to-run commands or proof that all required events are captured. Required enablement: establish the invocation, output schema, effective roster capture, safe test HOME and authorization before writing an additive fixture. No paid run/install is authorized here. Verification: trace retains actual question, tool roster, selected delegate and first tool/error; missing fields remain unobserved. Rollback: remove only a separately approved temporary fixture, never production source.

## Verification
No routing behavior test ran. A static instruction guard can later pin intended wording, but cannot prove tool choice. Core pending rows M-route and M-control remain unobserved. No predictions were fabricated, no binary causal outcome is published, and no optional packs or numeric brackets apply.

## Rollback
No instrumentation or routing source change was applied. Keep diagnostic evidence. The per-defect round counter is durable protocol bookkeeping, not an instrumentation patch to revert automatically.

## Patch-round counter
Authoritative store: .dev/troubleshoot/diagnosability-rounds.json.
Current-run snapshot: .dev/issues/597/worker-debug/diagnosability-rounds.json.
Locked update returned round 1 and preserved the preexisting unrelated branch entry. No diagnostic probe was run by the bookkeeping command. The lock file remains for safe future locking; no lock is held after the script exits.
