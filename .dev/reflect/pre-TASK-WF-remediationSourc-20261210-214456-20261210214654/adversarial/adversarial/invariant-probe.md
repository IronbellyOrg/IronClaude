# Invariant Probe Results

<!-- Round 2.5 fault-finder (general-purpose agent, read-only), persisted by the orchestrator 2026-12-10T22:17Z. Orchestrator spot-check of INV-001: /tmp/recheck/out/sweep-stdout.json has 16 orca: rows with no join note, and 387 transcript rows carry "could not join Orca workers to transcripts (tab map empty or stale)" (classify.py:917-918); confirmed. -->

## Round 2.5 — Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Option (a) (`stale and idx not in joins.left`) keeps Orca workers strict in production, and the live rows are not Orca workers | UNADDRESSED | HIGH | sweep-stdout.json: none of 16 `orca:` rows has a join note (classify.py:56-61, :773-801); all 387 transcript rows carry NOTE_COULD_NOT_JOIN, added only when not in `joins.left` and the join failed (classify.py:917-918); so live `joins.left` and `joins.joined` are empty and (a) changes nothing; "Orca pane session, not in scoped Runs" (:923-924) only means a tab-map entry and no join (231 sessions, none matched the 16 workers). Only option (b) describes live behaviour. |
| INV-002 | guard_conditions | `joins.left` contains every Orca worker transcript whose tail is cut | UNADDRESSED | MEDIUM | Entry needs a worker-show handle (probes.py:581; None filtered at classify.py:827-829; show cut by cap/time budget :1019-1026), a current tab-map entry (latest session per pane only, :64-65, :921-922) and the single scoped Run (:1031-1035; asks/commands.py:38-55). 156 live rows carry the "earlier pane session" note. |
| INV-003 | state_variables | "Long-idle" means days, like the live rows | UNADDRESSED | MEDIUM | Stale = older than `ctx.window_start` = now minus window (sweep/commands.py:573); default window 6h (commands.py:39 `DEFAULT_WINDOW = "6h"`); relay passes no `--window` (asks/relay.py:51). Plan title/Goal and merged-output.md:63 never say 6h; no test pins the default. |
| INV-004 | state_variables | The new `stale` agrees with the row's freshness and always settles | UNADDRESSED | LOW | Exclusion uses `stale` without `age_ok` (classify.py:1074-1075 vs :1087): excluded rows show freshness "unknown"; a future-timestamp session is never stale; strict `<` at the boundary. |
| INV-005 | count_divergence | Excluded rows are visible wherever unknown rows are reported | UNADDRESSED | LOW | Markdown report lists only unknown rows (report.py:406-414); send summary counts only `unknown_rows` (asks/relay.py:363-366); Task 4 adds `excluded_rows` to JSON only (plan:64). |
| INV-006 | interaction_effects | Once a scan is complete, only `coverage_excluded` closes an unanswered ask | UNADDRESSED | MEDIUM | First complete scans make the existing rule "pending, unseen, in scope -> `reply_observed`" (store.py:135-145) run live: asks-sim.json closes `85860f2c` (no transcript, no row) and undelivered `5aea13b8` (13.4 MB file; answered or scrolled out of 4 MiB not shown) as `reply_observed`; that closing is what lets the live check exit 1 (result.json pending_after). |
| INV-007 | interaction_effects | Tasks 5 and 6 are needed for exit 1 | ADDRESSED | LOW | Exit depends only on `complete` and `pending_relays` (relay.py:337-340); unseen in-scope asks close either way (store.py:135-145); live excluded rows hold no asks (asks-copy.json, result.json); plan:93's `coverage_excluded` assertion is the one that catches `_scan` not passing `excluded=`. |
| INV-008 | collection_boundaries | Row ids are unique and match the session part of ask ids | UNADDRESSED | LOW | Transcripts sorted by `(session_id, path)` (classify.py:1032) allow one sid in two files -> same `transcript:<sid>` in both lists; ask ids use the file name (probes.py:935), row ids the sid (classify.py:1076); ids sanitized in JSON (report.py:908). |
| INV-009 | sufficiency_challenge | "Plan + option (a) lets `check()` exit 1 on the live data" | UNADDRESSED | HIGH | Gates: G0 fixed code installed for both check and child sweep (relay.py:48) — not shown (source.md:13 rollout limit missing from plan:15); G1 Run resolution in the automation's terminal (asks/commands.py:50-52, :94-96) — not shown; G2 sweep 23.2 s within 30 s budget — shown; G3 live rows via unjoined loop — shown, vacuously (INV-001); G4 both stale — shown; G5 coverage complete — snapshot only; G6 relay reads complete (relay.py:77-80) — shown; G7 `5aea13b8` closes `reply_observed` — shown with INV-006 caveat; G8 nothing left to relay — shown; G9 no lock/ledger error — not data-dependent. Falsifiers: (i) live sessions over 4 MiB (`5aea13b8` 13.4 MB, `9615084a` 23.5 MB) become unknown after 4 MiB of output with no owner message and hold exit 0 up to 6 h after going idle; (ii) a new undelivered ask; (iii) G0 or G1 failing. |
| INV-010 | sufficiency_challenge | The recheck simulation proves the classifier change works | UNADDRESSED | LOW | The simulation forced coverage complete at the relay level only (asks-sim.json); result.json still `simulated_check_exit: 0`; the classifier change and option (a) were never run on live data. |

## Summary

- **Total findings**: 10
- **ADDRESSED**: 1 (INV-007)
- **UNADDRESSED**: 9
  - HIGH: 2 (INV-001, INV-009)
  - MEDIUM: 3 (INV-002, INV-003, INV-006)
  - LOW: 4 (INV-004, INV-005, INV-008, INV-010)

Not checked by the fault-finder: why none of the 16 workers matched a tab-map entry (handle/tab-key format mismatch or missing tab files); no tests run.
