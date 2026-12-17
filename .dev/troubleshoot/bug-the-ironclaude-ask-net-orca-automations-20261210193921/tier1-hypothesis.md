# Hypothesis: the precheck can never exit 1 because (M1) every cut transcript with no human reply counts as coverage-unknown, including the job's own relay sessions and days-old sessions, and (M2) one pending ask with no Run can never be delivered

**Agent**: root-cause-analyst (troubleshoot-analyst lens), persisted by parent on receipt
**Tier**: 1
**Timestamp**: 2026-12-10T19:55:00Z (as returned by the worker)
**Cause class**: Performance / resource (self-feeding loop from a too-broad coverage rule)
**Claim class**: mixed (runtime_behavior + doc_contract)
**Evidence class**: runtime_repro (parent-captured N4-N6) + source_static
**Verdict direction**: AFFIRM
**consistency_with_docs**: conflicts (models.py:242, report.py:412, report.py:902 say "no assistant record"; code probes.py:947 and WORKER-CONTRACT.md:150 say "no human reply")
runs-in=src/superclaude/cli/asks/relay.py:214 @ Coder workspace container aidev02
producer: P2 src/superclaude/cli/asks/relay.py:214 (P1 :210, P3 :216 excluded by N6)

## Claim

check() returns through P2 (relay.py:214) with both arms true (N6). M1: `_read_transcripts` reads every .jsonl in each project folder regardless of age (probes.py:2271-2285); a file whose 256 KiB tail holds no human reply is coverage-unknown (probes.py:947). That catches every relay session the job starts (prompt near byte 25 KB, before the cut; N2) and old finished sessions (N5). M2: a ledger ask with run_id null stays in pending_relays(…, None) (store.py:150-160) but send() refuses it with "no single Run to send to" (relay.py:238-241).

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | src/superclaude/cli/asks/relay.py:213-214 | `pending = store.pending_relays(...)` / `return 0 if (pending or not complete) else 1` |
| E2 | source_citation | src/superclaude/cli/sweep/probes.py:936, :947, :2271-2285 | `saw_reply = has_human_reply(parsed)`; `ask_coverage_unknown=readable and not complete and not saw_reply`; every .jsonl read, no age filter |
| E3 | executed_reproducer | N4, N5 | 256 KiB: 310 unknown; 4 MiB: 2, both non-relay, 6.6-14 days old |
| E4 | executed_reproducer | N6, N7 | pending 1 (run_id null), single_run None; send() takes relay.py:238 |

## Proposed Fix

One change to the "coverage unknown" predicate: a cut, reply-less tail stays unknown only when (a) the session is not the ask-net job's own agent session and (b) the row's last activity is inside the sweep window.
- src/superclaude/cli/sweep/asks.py: add `is_relay_job(parsed)` — true when an assistant Bash tool_use command contains `superclaude asks relay --send` (the repo-owned net.PROMPT, net.py:22-25), not ccsession's external agent name.
- src/superclaude/cli/sweep/probes.py:947: add `and not is_relay_job(parsed)`.
- src/superclaude/cli/sweep/classify.py:1090: `ask_coverage_unknown=tail.ask_coverage_unknown and not stale` (stale exists at :1075).
- src/superclaude/cli/sweep/models.py:242, report.py:412, report.py:902: text to "no human reply in it".
- src/superclaude/core/WORKER-CONTRACT.md:157: one sentence that coverage excludes the relay job's own sessions and sessions idle past the sweep window (owner's go).
- Do not touch TRANSCRIPT_TAIL (probes.py:114; pinned by tests; changed on held 1142 branch). The fix works at 256 KiB and 4 MiB and makes the "scan complete" condition 1142's case C3 needs reachable.
- M2 not changed here: issue 1263 owns Run discovery; gating on it in check() would break :157.
- Tests: tests/sweep/test_asks.py (relay-job cut tail not unknown; worker cut tail still unknown); tests/sweep/test_classify.py (stale unjoined row not unknown, fresh one is); tests/asks/test_asks.py (check() 1 when only relay/stale unknown and nothing pending; 0 when a no-Run ask is pending); existing test_a_cut_tail_is_known_only_when_a_person_replied_in_it still passes.

## Confidence

Self-reported 0.78 (grounding 1.0, runtime 0.5, coverage 1.0, reproducibility 1.0, fix directness 0.5, coherence 0.5).

## Risks

- store.observe (store.py:135-145) closes pending rows a complete scan did not see; an ask scrolling out of a now-excluded stale tail would be marked reply_observed (already relayed once).
- A relay session later used by a person (e.g. 5aea13b8) is excluded from coverage; harmless while the person's reply is in the tail; ask detection itself unaffected.
- If the agent's Bash tool_use falls before the cut, the exclusion catches nothing. (Parent: N9 observed 147/147 inside the tail.)

## If I'm wrong it's probably because...

The relay tool_use sits before the 256 KiB cut, so content matching fails. (Parent: refuted by N9.)

## Falsification standard

Probe 1: re-run the N4 harness with the patched predicate at 262144 — expected complete=true, unknown_rows=0; disproved by any fresh relay or fresh non-relay row. (Parent: N10 ran the relay half — 75 rows remain, 74 older than 6 h, 1 fresh live worker; the stale half was not simulated.)
Probe 2: N6 on a ledger copy without the 5aea13b8 row — expected check() 1. (Not run.)
Pending probe: relay transcripts with the Bash tool_use in the last 262144 B — expected 120/120. (Parent: N9, 147/147.)

## Alternatives considered

1142's 4 MiB window alone: N5 rows remain; owner hold. Back to "no assistant record": contradicts WORKER-CONTRACT.md:150. Exit 1 when only no-Run asks pending: contradicts :157, overlaps 1263.

## Grounding gaps

Whether N5 rows are unjoined transcript rows (stale filter applies) or Orca rows; sweep cost after the fix not measured.
