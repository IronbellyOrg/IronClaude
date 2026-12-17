# Hypothesis: the ask-net precheck can never say "nothing to relay" because the sweep counts every old cut transcript in the project as "coverage unknown"; coverage should count only sessions active in the sweep window

**Agent**: system-architect (troubleshoot-analyst lens), persisted by parent on receipt
**Tier**: 2
**Timestamp**: 2026-12-10T14:30:00Z (as returned by the worker)
**Cause class**: Performance / resource (a gate that never gates)
**Claim class**: mixed
**Evidence class**: log_evidence
**Verdict direction**: AFFIRM on mechanism (b); disagrees with the Tier 1 fix
**consistency_with_docs**: aligned (WORKER-CONTRACT.md:145 limits S14 to open worker terminals; merged-requirements.md:236; the fix narrows :157 and needs the owner's go)
runs-in=Orca 1.4.245-aidev02.5fa1a6608658 @ Coder workspace container aidev02 on the Proxmox VM

## Claim

`_read_transcripts` reads every top-level .jsonl in each in-scope Claude project folder with no age limit; a transcript whose tail is cut and has no human reply is "coverage unknown" forever, so `complete=false` on every run and check() exits 0. The sweep is already project-scoped, so Tier 1's own-project filter removes almost nothing. The fix should filter on activity, not project.
Self-feeding judged "partly": volume yes; unknown count "probably not" because relay transcripts were assumed under 256 KiB (parent note: refuted by O15/O16 — relay transcripts are ~800 KB and all 76 fresh unknown rows are relay sessions).

## Evidence

- src/superclaude/cli/sweep/probes.py:2270-2286 lists every *.jsonl per project folder, no age filter.
- probes.py:947 `ask_coverage_unknown=readable and not complete and not saw_reply`; probes.py:114 TRANSCRIPT_TAIL 256 KiB; cut at :975-979.
- classify.py:1075 `stale = last < ctx.window_start` only labels a row; classify.py:1090 keeps the flag.
- report.py:907-916 `"complete": not unknown and not unscanned`; relay.py:70-73, :214.
- scope.py:3-8, probes.py:1901, probes.py:1987: the sweep is project-scoped; relay.py:98 docstring ("host-wide") is out of date.

## Proposed Fix

Count a coverage gap only for rows active within the sweep window (default 6 h, sweep/commands.py:39): in report.py `_ask_coverage`, count a row when `ask_coverage_unknown and (last_activity is None or last_activity >= ctx.window_start)`; same filter at report.py:406; keep unscanned_sources; add one sentence to WORKER-CONTRACT.md:157 (owner's go). Tests beside tests/sweep/test_report.py:768-790.

## Confidence

Self-reported 0.6 (grounding 1.0, runtime 0.5, coverage 0.5, reproducibility 1.0, fix directness 0.5, coherence 1.0).

## Risks

- Live long-running sessions with cut tails and no owner reply still hold the gate open.
- An ask hidden before the cut in a session idle > 6 h no longer reopens the gate (report still lists it).
- Sweep file count keeps growing (40 s today, O11); a 90 s budget could later cut reads.

## If I'm wrong it's probably because...

Most unknown rows are fresh (active within 6 h), so the driver is live unattended sessions without an owner reply. (Parent: O16 shows exactly this — 76 of 76 fresh rows are relay sessions.)

## Falsification standard

Discriminator over unknown_rows: (a) any row active within 6 h on 3 consecutive runs -> this fix does not gate; (b) no row outside the own/sibling set -> Tier 1's fix is a no-op. Probe proposed: map uuids to project folder and mtime. (Parent executed it: O15, O16 — (a) true, (b) true.)

## Alternatives considered

Fail open on persistent unknown: contradicts WORKER-CONTRACT.md:157. Session reuse: blocked (merged-requirements.md:235). Disable the job: owner stopgap, not a fix.

## Grounding gaps

Row ages and projects not observed by the worker (parent observed them in O15/O16); _INJECTED_PREFIXES not read; plugin mirror of WORKER-CONTRACT.md not checked.
