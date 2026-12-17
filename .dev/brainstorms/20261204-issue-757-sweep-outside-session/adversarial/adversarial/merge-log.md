# Merge Log (Step 5): issue 757, sweep outside the session

## Metadata

- Base: Variant B (`blind/variant-B.md`).
- Incorporated: Variant A (`blind/variant-A.md`), Variant C (`blind/variant-C.md`), Round 2 and Round 3 advocate files, `rounds/round-2-consensus.md`, the Round 3 resolution table in `invariant-probe.md` (C's amendments taken where stricter).
- Plan: `refactor-plan.md`, 24 planned changes, 12 rejected alternatives.
- Executor: merge-executor (plan executor; no strategic decisions).
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-757/.dev/brainstorms/20261204-issue-757-sweep-outside-session/adversarial/merged-output.md`.
- Changes applied: 24 of 24 (0 partly, 0 skipped).
- Status: complete. No repo file was edited; no live Orca action, install, crontab edit, commit or push was made.
- Timestamp: 2026-12-04.
- Length: about 8,540 words of prose (code spans counted as one word, HTML comments and table pipes excluded); 8,752 counting every whitespace token outside comments; 10,211 by raw `wc -w` including provenance comments and table pipes. Target 6,000 to 8,500: at the top of the range by the prose count, slightly over by the token counts.
- Repo facts re-read for exact quotes (read-only): `WORKER-CONTRACT.md` ("The wait.", "Per type", "The sweep.", "Ask safety net (issue 980, decision 4)", "Terminal asks (S14)", `### Run rule`, `### WC-16. Coordinator loop`), `docs/designs/orchestrator-mode.md` (`### WC-16. Coordinator loop`), `asks/relay.py` (`SWEEP_TIMEOUT_S`, `COVERAGE_MARK`, `coverage_unknown`, `run_sweep`, "no single Run to send to"), `asks/store.py` (`needs_relay`), `asks/net.py` (`PRECHECK_TIMEOUT_S`, `STALE_AFTER_S`), `sweep/probes.py` (`Budget`), `sweep/commands.py` (`HISTORY_RETENTION_SECONDS`), `observe/sweepfile.py` (`SWEEP_FILE_MAX_BYTES`), `sweep/classify.py` and `sweep/report.py` (terminal-ask rows), `scripts/merged_pr_log.py`, the two `scripts/*_orca_automation.md` files, `tests/skills/test_worker_contract.py` (the ask-net pin).

## Changes Applied

| # | Status | Before (B) | After (merged) | Provenance tag | Validation |
|---|---|---|---|---|---|
| 1 | applied | E14 sized budget, E15 stale 50-read cap | E14 adds `total_s` 90 s and "the 90 s total can still cut reads"; new E22 (110 s sweep cap, 120 s precheck, 10 s per call); D7 rejected line kept | Base (original, modified) on section 2 | `Budget` defaults re-read in `probes.py` |
| 2 | applied | D1: precheck primary, cron fallback, send without `--from` | D1: one `coord-watch tick` function; LC1 and LC2 pick precheck host or crontab line; asks-only exit code, catch-all writing `error`, hard skip under 45 s with `skipped_time`; net unchanged; retirement gated (OD-5); section 1 top decision rewritten | Variant A section 2 D1 and Variant C section 2 D1, Change #2 | Round 2 K1 and Round 3 INV-006, INV-009 wording checked |
| 3 | applied | none (N1 not in B) | New D2a, LC10 (12-observation `scope.runs` count), FR-021; Phase A blocked on owner-approved one-sweep repair if any mismatch; net arguments unchanged | Variant A, Round 2 finding N1, with Round 3 INV-002 wording from B and C | C's stricter wording used ("validates current routing authority", "calling set-run earlier is not proof") |
| 4 | applied | D2: XDG file, `write_atomic` under `locked` | D2 adds file and directory fsync, private permissions, explicit state path, `status` prints the path, test env override | Base (original, modified) | INV-003 resolved in text |
| 5 | applied | no recovery rules | Section 5 "Writes and recovery": missing state needs `bind`/`set-run`, invalid kept, `recover` with quarantine, new epoch and one capped event; 8 MiB, 100 records, bounded log; A's silent re-baseline rejected; FR-020 | Variant C section 4, Change #5 | matches Round 2 consensus item 5 |
| 6 | applied | D3: precheck tries without `--from`, cron adds it | D3: always `--from`; `{run, root, handle, epoch}`; Edit 7 `set-run` clause (idempotent, migration, `send_refused`, `run_mismatch`); LC1 wrong-handle send; FR-016, FR-017 | Variant A and Variant C section 2 D3, Change #6 | B's `run_mismatch` name used over A's `binding_stale` (Round 3 B and C) |
| 7 | applied | D4: three phases | D4 extended: `scripts/merged_pr_log.py` prior art (E26), scoped read seam, credential gate (OD-6), "new worker result" kept until OD-4, named terminal-read timeout mechanism; Phases table in section 10 | Base (original, modified) | `GH_TOKEN` text re-read in the script |
| 8 | applied | D5: 3/45 waits as approved, 15-min health | D5: 3/45 are a change to the 300000 ms contract (OD-2, LC7); wait = min(45 or 3, nearest run-notes deadline, throttle window); due deadline runs whatever the worker state; coordinator owns the 15-minute ask reminder (E24); `status` uses 55 until OD-2; LC7 gate with withdrawal rule; Edit 5 text | Base (original, modified) | contract "The wait." and `needs_relay` re-read. The 10-minute foreground shell cap is carried from the invariant probe and marked UNVERIFIED |
| 9 | applied | D6: one sweep, reused from `check()` | D6 "One producer": watcher never sweeps; in-memory payload or validated `latest.json` (schema, age 600 s, not future, scope, Run, window, 2 MiB, `rows`, unique ids); `input_unusable`; wording "one sweep per tick plus the ask relay's own sweep on ticks with an ask"; G3 reworded; FR-001, FR-015 | Base (original, modified) | `STALE_AFTER_S` and `SWEEP_FILE_MAX_BYTES` re-read |
| 10 | applied | D7: complete, partial, unreadable | D7 adds `stuck_partial` after 6 unread ticks and the once-only `watch_degraded`/`watch_recovered` | Base (original, modified) | consistent with FR-008 |
| 11 | applied | 2-tick snapshot-level hysteresis | Section 5 per-row confirmation: two consecutive eligible agreeing observations, 4-minute floor, no advance or reset when unread, unknown mapping counts as not read, row-read rule, source-name pin, positive proof of discovery for disappearance, "gone from the sweep", newer-distinct-observation rule; FR-018, T-C, T-J | Base (original, modified), Change #11 | C's amendment (transcript-only rows, positive proof) applied |
| 12 | applied | fingerprint include/exclude lists | Worktree identity by `path`, `removable`/branch only if LC3 shows them quiet, `uncommitted` excluded, `report_path` excluded, profile version bump re-baselines silently; FR-025 | Base (original, modified) | Round 2 D5 wording |
| 13 | applied | none | Section 5 terminal-ask rows: presence kept, frozen fingerprint, suppressed ask-derived decisions and class moves, silent first sight with one deferred notice, no `row_gone` for a silent row; tests T-I; FR-019; new E25 | Variant C, Round 3 INV-014 amendment | `terminal_ask` in `waiting.a` re-read in `classify.py` and `report.py` |
| 14 | applied | none | Decision ids are row ids, limit stated in section 1 (f) and section 5; token or accepted limit left to design (field UNVERIFIED); row ids may churn | Base (original, modified) | never calls a row id a decision id |
| 15 | applied | at-least-once paragraph only | New D8: pending slot written atomically with the baseline before the first send, `supersedes`, `duplicate_possible`, recompute keeping positive obligations, empty-list rule (C amendment), counters cleared, overflow reported, urgent asks not delayed; FR-005, FR-023 | Variant C section 5 and Variant A section 5, Change #15 | Round 3 INV-012/INV-015 C amendments applied |
| 16 | applied | readable id `<run>:<seq>:<fingerprint>`, `source = sweep-change` | Section 6: `[SWEEP-CHANGE] <event_id>`, SHA-256 id over root, Run, epoch, `seq`, changes; payload `source: coord-watch`, `version: 1`, `run`, `epoch`, `seq`, `kinds[]`, `changes[]`, `coverage`, `snapshot_observed_at`; 20-line cap; reserved kinds incl. `bootstrap`; `bind` seeding; asks separate; recognition before ack and S9 | Variant A section 5 and Variant C section 5, Change #16 | `coord-watch` source value backed by new E29 |
| 17 | applied | "Dedupe" by event id | Section 6 receiver `received`/`handled` and Edit 4 clause; resume on every start, resume and turn; `supersedes` rule; semantic action keys; uncertain actions reported; A's "ack a repeat with no pass" withdrawn; T-H | Variant C, Round 3 INV-023 wording | C's wording used as the stricter one |
| 18 | applied | five edits; WC-16 replacement called the outside job "The sweep" and kept no throttle | Section 8 Edits 1 to 9 with exact replacement text in block quotes: WC-16 trigger sentence, WC-16 scheduling sentences (removes "keeps that pass scheduled"), `[SWEEP-CHANGE]` "Per type" clause, receiver clause, wait/timeout rule, "The sweep." timing with the throttle kept and the re-arm rule, `set-run` clause, "Change watcher (issue 757)" block, "A lapse shows" edit; sentence-level parity test; pin replacement | Base (original, modified) | Current sentences quoted from the re-read contract and design doc. The replacement texts are assembled from A section 7 items 1 to 3, B section 8, Round 2 K7 (A and B) and Round 3 wording; no source gave a single finished paragraph. The Phase C terminal-read sentence is described, not quoted, because no source gives its wording |
| 19 | applied | open item 3 "suggested reading" | New D9 with C's sentence: Phase A does not meet the literal criterion until OD-1; spec never claims "writes no file"; G1 reworded | Variant C, Round 3 X-004 sentence | X-004 stated as OD-1 in G1, D9, section 10 item 3, OD-1 and the Phases table |
| 20 | applied | FR-011 stamp only | New D10: both status reads on start, wake, timeout; outcome stamps incl. `skipped_time` and `error`; bounded cron log; lock-free `status`; independent alarm owner-gated with "no local process can prove itself alive while stopped"; worst-case lapse time | Variant C section 7 and Variant A section 6, Change #20 | worst case stated for today's wait and after Edit 5 |
| 21 | applied | "does NOT save" (a) to (d) | Section 1 list (a) to (f): heartbeat wakes, idle timeouts conditional on LC7, ask reminder turns, paid run per ask and per fail-open tick, sweep cost, invisible second question; cold-cache figure UNVERIFIED; claim conditional on LC7 and LC8; G2 "at least once per change that survives hysteresis, combined per tick, duplicates possible"; 12 wakes an hour ceiling and LC6 cooldown rule | Base (original, modified) | The plan's "paid sonnet run" is written "paid agent run" because the merge rules forbid naming a model |
| 22 | applied | T-A to T-G, LC1 to LC6 | T-A to T-N; LC1 to LC10, all owner-gated, none run. LC2 is the timing run; B's old LC2 (ask-net install) moved to rollout step 1 and OD-3; B's old LC6 split into LC6 (turns) and LC7 (45-minute feasibility) | Base (original, modified) | every LC in the plan present |
| 23 | applied | none | Rollout order, 8 steps, from A section 9 merged with the gates (owner go in chat, crontab copy before and after, ask-net install as owner go, week-later comparison with M1) | Variant A section 9, Change #23 | step order respects LC10, LC1, LC2 before hookup |
| 24 | applied | open items 1 to 8 | Items 1 to 12 kept and updated; OD-1 to OD-6 with one line per answer; "Phases" table and "What the design stage must produce next" list added at the end as the merge instruction asks | Base (original, modified) | each OD referenced at least once outside its own line |

Executor notes (no plan item overridden):

- Evidence rows E23 to E28 are the plan's named facts. E29 (T0-cron payload with `source: coord-watch`) and E30 (Run rule quote) were added because Changes #6 and #16 cite them; both come from the Round 2 and Round 3 files and were re-read where the repo holds them.
- B's "Rejected" lines were kept per decision and extended with the plan's "Changes NOT Being Made" table rows.
- Debate ids (INV, K, C-N) were removed from the body so the spec stands alone; they remain in provenance comments. "N1" is defined in D2a.

## Post-Merge Validation

**Structure.** One H1; ten H2 sections in B's order (1 Summary and goals, 2 Evidence table, 3 Decisions, 4 Functional requirements, 5 State and fingerprint, 6 Wake protocol, 7 Failure modes, 8 Contract and doc changes, 9 Verification plan, 10 Open items, contradictions and owner decisions); two H3 subsections ("Phases", "What the design stage must produce next") under section 10. No heading level gaps. Decisions D1, D2, D2a, D3 to D10 in order. Lists followed by "Rejected:" lines are separated by a blank line so they render as paragraphs. Em dashes: 0; en dashes: 0. Line-number citations: 0. Model names: 0. Provenance: 1 header comment and 42 section or block tags, all of the three allowed forms (1 Base (original), 27 Base (original, modified), 7 Variant A, 7 Variant C).

**References** (body text, excluding comments).

| Kind | Occurrences | Distinct | Defined in the text | Broken |
|---|---|---|---|---|
| D# (incl. D2a) | 46 | 11 | D1, D2, D2a, D3 to D10 | 0 |
| FR-### | 28 | 25 | FR-001 to FR-025 | 0 |
| LC# | 73 | 10 | LC1 to LC10 (section 9 table) | 0 |
| OD-# | 32 | 6 | OD-1 to OD-6 | 0 |
| E## | 94 | 30 | E1 to E30 | 0 |
| T-x | 19 | 14 | T-A to T-N | 0 |
| Edit # | 22 | 9 | Edits 1 to 9 | 0 |
| Total | 314 | 105 | all | 0 |

One false hit was fixed during validation: the E20 source cell said "Round 2 finding D4", which would read as the spec's own D4; it now says "Round 2 prior-art finding".

**Contradiction re-scan.**

| Check | Result |
|---|---|
| Wait 3/45 minutes versus the contract's 300000 ms | Consistent: D5, Edit 5, OD-2 and open item 1 all say 3/45 is a contract change made only after LC7 and OD-2, and 300000 ms stays until then |
| 15-minute versus 55-minute health | Consistent: 15 is a proposal (D5, OD-2, open item 1); `status` uses 55 until OD-2 (D5, FR-011) |
| "One sweep per tick" versus the ask relay's own sweep | Consistent: G3 and D6 both say "one sweep per tick plus the ask relay's own sweep on ticks with an ask" |
| "Writes no file" versus state writes | Consistent: G1, FR-003, D9 and FR-010 state that the watcher writes its own health state; the phrase appears only in D9's statement that the spec never claims it |
| X-004 as an owner decision | Consistent: G1, D9, open item 3, OD-1 and the Phases table all route it to OD-1; no place calls Phase A literal compliance |
| Worst-case lapse time | Fixed during validation: D10 first said "55 plus 45 minutes today"; now "55 plus 5 minutes under today's contract wait; 55 plus 45 after Edit 5" |
| Timeout pass conditions | Fixed during validation: Edit 5 lets a timeout re-armed for a skipped pass run it whatever the worker state, but Edits 1 and 6 listed only "worker runs, outside job lapsed, deadline due"; both now add "or a pass skipped by the 5-minute bound is waiting" |
| Sender identity | Consistent: every send uses `--from` (D1, D3, section 6); E9 stays UNVERIFIED for the precheck and LC1 gates it |
| `net_lapsed` versus scope mismatch | Consistent: D6 and section 6 say `net_lapsed` is age-only; mismatches are `input_unusable` or `run_mismatch` |

**Live-action claims.** The header, section 9 and the rollout state that no live check, install, commit or push happened and that LC1 to LC10 are owner-gated and were not run. No sentence claims otherwise.

**Plan coverage.**

| Change | Status | Reason or note |
|---|---|---|
| 1 | applied | E14, E22, D7 |
| 2 | applied | D1, section 1 |
| 3 | applied | D2a, LC10, FR-021 |
| 4 | applied | D2 |
| 5 | applied | section 5, FR-020 |
| 6 | applied | D3, Edit 7, FR-016, FR-017 |
| 7 | applied | D4, Phases |
| 8 | applied | D5, Edit 5 |
| 9 | applied | D6, G3, FR-001, FR-015 |
| 10 | applied | D7 |
| 11 | applied | section 5, FR-018 |
| 12 | applied | section 5, FR-025 |
| 13 | applied | section 5, FR-019, E25 |
| 14 | applied | section 1 (f), section 5 |
| 15 | applied | D8, FR-005, FR-023 |
| 16 | applied | section 6, FR-024 |
| 17 | applied | section 6, Edit 4, T-H |
| 18 | applied | section 8 Edits 1 to 9, tests; texts assembled from the named sources |
| 19 | applied | D9, G1, OD-1 |
| 20 | applied | D10, FR-011 |
| 21 | applied | section 1; model name replaced by "paid agent run" |
| 22 | applied | section 9 tests and LC table |
| 23 | applied | section 9 rollout |
| 24 | applied | section 10, OD-1 to OD-6 |

## Summary

- Planned: 24. Applied: 24. Partly: 0. Skipped: 0.
- Rejected alternatives from the plan (12) are recorded as "Rejected" lines in the matching decisions or sections.
- Escalations: none blocking. Two wording notes for the orchestrator: the section 8 replacement texts were assembled from several partial source sentences (no source held a finished paragraph), and the plan's model name in Change #21 was replaced to obey the no-model-name rule.
- Residual gates carried into the spec, none run: LC1 to LC10 and owner decisions OD-1 to OD-6.
