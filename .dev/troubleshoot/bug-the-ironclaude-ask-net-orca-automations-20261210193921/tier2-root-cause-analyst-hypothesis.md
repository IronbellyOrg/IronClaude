# Hypothesis: M1 alone keeps check() at 0; M2 is a downstream symptom unless the 5aea13b8 ask is still detected, in which case the hold follows the contract and belongs to issue 1263

**Agent**: root-cause-analyst (troubleshoot-analyst lens, Tier 2 independent look), persisted by parent on receipt
**Tier**: 2
**Timestamp**: 2026-12-10T20:10:00Z (as returned by the worker)
**Cause class**: Performance / resource
**Claim class**: mixed (runtime_behavior + doc_contract)
**Evidence class**: runtime_repro (N4-N7, N10) + source_static
**Verdict direction**: AFFIRM (M1); REFUTE M2 as an independent cause, subject to the discriminator (parent ran it: N11, hypothesis A consistent)
**consistency_with_docs**: conflicts on M1 (report.py:902 vs probes.py:934-947); aligned on M2 (WORKER-CONTRACT.md:157)
runs-in=src/superclaude/cli/asks/relay.py:214 @ Coder workspace container aidev02
producer: P2 src/superclaude/cli/asks/relay.py:214 (P1 :210, P3 :216 excluded by N6)

## Claim

No `relaying` row occurs: send() skips a no-Run row at relay.py:238-242 before begin_relay, so it stays `delivery: open` (store.py:122) and needs_relay stays true (store.py:80). A no-Run row leaves `pending` only when a complete scan does not see it (store.py:135-145); observe runs before pending_relays in the same check() call (relay.py:190 then :213). So while M1 keeps scans incomplete, the row never closes; once M1 is fixed one complete scan closes it, unless the ask is still detected (asks.py:155-173), in which case exit 0 is contract behaviour and only delivery (issue 1263) or an answer clears it.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | src/superclaude/cli/asks/store.py:135-145 | only path that closes a row: complete scan, not seen, in scope → reply_observed |
| E2 | source_citation | src/superclaude/cli/asks/relay.py:236-242 | no-Run row skipped before begin_relay |
| E3 | source_citation | src/superclaude/cli/sweep/asks.py:155-173, probes.py:2283-2285 | selection ask open while tool_use has no tool_result; every .jsonl read |
| E4 | executed_reproducer | N6, N7 | pending=1 (5aea13b8, run_id null), single_run None, unknown_rows 311 |

## Proposed Fix

Agree with Tier 1's coverage predicate change (relay-job exclusion at probes.py:947; stale unjoined rows at classify.py:1090). No second change for M2. Extra test in tests/asks/test_asks.py: a no-Run ledger row whose ask is absent from a complete scan makes check() return 1 in the same call (pins observe-before-pending, relay.py:190, :213).

## Confidence

Self-reported 0.70 (grounding 1.0, runtime 0.5, coverage 1.0, reproducibility 1.0, fix directness 0.5, coherence 1.0).

## Risks

- A complete scan closes pending rows no longer seen as reply_observed (store.py:143), including never-answered asks that scrolled out of an excluded tail.
- Stale filter touches only unjoined rows (classify.py:1090); Orca-joined rows pass their flag at :1057.
- "check() returns 1 on the live ledger" is a valid acceptance test only in case A.

## If I'm wrong it's probably because...

The 5aea13b8 AskUserQuestion still sits in its tail with no tool_result. (Parent: refuted by N11 — not detected.)

## Falsification standard

Discriminator: is ask1:5aea13b8-...:tu:toolu_01LmVLCNSfLJpeCu4L2oZDS8 among own_project_asks(payload)? true → A refuted, B consistent; false → A consistent, B refuted. Reference-context value: n/a (first instrumented run). Parent result (N11): false → A consistent.

## Alternatives considered

Expire no-Run rows in check(): contradicts :157, overlaps 1263. Drop asks from stale sessions: hides real overnight asks (S14). Expired relaying/uncertain rows: ruled out by E2.

## Grounding gaps

Whether the 5aea13b8 terminal is still open; whether N5 rows are Orca-joined.
