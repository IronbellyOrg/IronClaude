# Hypothesis: Tier 1 has the cause right, but its fix as written can quietly lose asks; exclusions should only stop rows counting as "unknown", never close a pending ask, and the relay-session match must be exact

**Agent**: quality-engineer (troubleshoot-analyst lens), persisted by parent on receipt
**Tier**: 2
**Timestamp**: 2026-12-10T20:10:00Z (as returned by the worker)
**Cause class**: Performance / resource; safety-of-fix review
**Claim class**: mixed (runtime_behavior + doc_contract)
**Evidence class**: source_static (fix safety) + runtime_repro (N6, N9, N10)
**Verdict direction**: AFFIRM (M1, M2), extends the fix
**consistency_with_docs**: conflicts (Tier 1's fix as written breaks WORKER-CONTRACT.md:150, :157 in edge cases; the safer variant keeps both)
runs-in=src/superclaude/cli/asks/relay.py:214 @ Coder workspace container aidev02
producer: P2 src/superclaude/cli/asks/relay.py:214

## Claim

store.observe treats a complete scan as permission to close every pending ask it did not see (store.py:135-145), so an undelivered ask (no Run, or failed send) on an excluded row would be marked reply_observed with no person's reply — silently lost, against WORKER-CONTRACT.md:150, :157. The relay-session match is a plain substring, so it also exempts long-lived sessions that run or mention the relay command (developer and test forms), where an earlier ask can sit before the cut.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | src/superclaude/cli/asks/store.py:135-145 | complete scan closes unseen pending in-scope rows; run_id None in scope for every scan (:137) |
| E2 | source_citation | src/superclaude/cli/sweep/report.py:331-336; classify.py:1057, :1090 | asks collected from every row whatever its age; :1090 changes only unjoined rows; Orca-joined keep their flag (:1057) |
| E3 | source_citation | tests/paid/test_terminal_asks_real.py:285; tests/paid/harness.py:490; net.py:22-25 | developer/test forms `uv run --project … superclaude asks relay --send [--run …]`; substring covers them all |
| E4 | executed_reproducer | N6, N9, N10 | pending 1; 147/147 relay transcripts with the command in the tail; 1 fresh worker row after exclusion |

## Proposed Fix

Tier 1's two exclusions with two safety changes: (1) exact match — `is_relay_job` true only when the trimmed Bash command equals `superclaude asks relay --send`; (2) excluded rows never close an ask — sweep lists excluded rows in `ask_coverage.excluded_rows` (report.py:899-919) and store.observe gains `keep: set[str]` with `and row.get("row_id") not in keep` (store.py:138-142), passed from relay.py:190-196. Wording fixes report.py:412, :902; WORKER-CONTRACT.md:157 sentence (owner's go). Tests: existing tests/sweep/test_asks.py:436-455, tests/asks/test_asks.py:173-187, :241-263, tests/sweep/test_probes_allowlist.py:1983 still pass; tests/sweep/test_cli_contract.py:1051-1055 gains `"excluded_rows": [str]`; new: a cut tail with `uv run --project X superclaude asks relay --send --run R` stays unknown; observe(..., coverage_complete=True, keep={"transcript:S9"}) leaves S9 pending.

## Confidence

Self-reported 0.70 (grounding 1.0, runtime 0.5, coverage 1.0, reproducibility 0.5, fix directness 0.5, coherence 1.0).

## Risks

- M2 remains while the 5aea13b8 row is pending (parent: N11 — no longer detected, so a complete scan would close it; with the keep guard it closes only if its row is not excluded).
- A fresh long worker with no reply in its tail keeps exit 0 (correct under S14).
- With the guard an undelivered ask on an excluded row keeps the precheck at 0 until delivered (what :157 requires).
- Stale filter tied to the sweep window (models.py:141); ledger row_id must equal the sanitized unknown_rows id (unchecked).

## If I'm wrong it's probably because...

Every ask scrolling past the cut was already delivered with a Run, so closure only updates records; then Tier 1's fix is safe without the guard.

## Falsification standard

Probe A: observe(L, [], NOW, coverage_complete=True) on a ledger with one pending open ask row_id transcript:S9, run_id None → expected reply_observed under Tier 1's fix (not run). Probe B: exact-command count over N9's 147 relay transcripts → expected 147/147. (Parent: N12, 147/147; and this troubleshooting session's own Bash contains the substring, confirming the substring risk.)

## Alternatives considered

Substring without guard: rejected (E1, E3). Stale filter alone: ~72 fresh relay rows per 6 h stay unknown. Head read for net.PROMPT: extra read per file against WORKER-CONTRACT.md:139; prompt position depends on startup hooks (N2).

## Grounding gaps

Probe A not run; sanitize() effect on transcript:<uuid> not read; Orca-joined status of stale rows not checked.
