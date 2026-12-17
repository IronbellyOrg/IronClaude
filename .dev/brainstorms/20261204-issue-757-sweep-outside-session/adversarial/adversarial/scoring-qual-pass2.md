# Qualitative scoring, pass 2 (reverse order: C, B, A)

- Judge: independent; did not read `rounds/` or `scoring-qual-pass1.md`.
- Inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`; source `../../seed-brief.md` (the path `../seed-brief.md` does not exist; the brief was found one level higher).
- Repo facts checked (read-only): `src/superclaude/cli/asks/{net,relay,store}.py`, `src/superclaude/cli/sweep/{probes,commands,report}.py`, `src/superclaude/cli/observe/sweepfile.py` (`SWEEP_FILE_MAX_BYTES`), `src/superclaude/cli/issue_watch/dispatch.py` (`LOOP_CAP_S`, `fcntl.flock`), `src/superclaude/core/WORKER-CONTRACT.md` (`### Liveness supervision`, `### WC-16. Coordinator loop`), `docs/designs/orchestrator-mode.md` (`## 8`, `### WC-16`), `tests/sweep/test_probes_allowlist.py`, `tests/skills/test_worker_contract.py`.
- Rubric: 30 binary criteria, 1 = MET only with a direct quote or section reference; no partial credit. Edge-case floor: at least 1 of E1..E5.

Key repo facts used for K1:
- `probes.Budget.__init__(shows: int | None = None, total_s: float = 90.0)`; `shows=None` "sizes the show allowance from the workers the Runs hold (issue 766)". No "400" cap exists in `probes.py`.
- `ALLOWED_ORCA` has 12 templates (`# 12 templates, 7 verbs`); test asserts `len(set(probes.ALLOWED_ORCA)) == 12`. No `gh` template in `ALLOWED_ORCA` or `ALLOWED_GIT`.
- `asks/net.py`: `TRIGGER = "*/5 * * * *"`, `PRECHECK_TIMEOUT_S = 120`, `--fresh-session`, `STALE_AFTER_S = 600  # the delivery limit of WORKER-CONTRACT.md S14`.
- `asks/relay.py`: `SWEEP_TIMEOUT_S = 110`; `orca_send` passes no `--from`; `check()` returns 1 only when a complete scan found nothing; both `check` and `send` call `run_sweep` -> `superclaude sweep run`.
- `asks/store.py`: `read_store` returns an empty ledger when invalid; `payload_hash` uses `sort_keys=True`; `SUPERCLAUDE_ASK_LEDGER`.
- `sweep/commands.py`: `_publish`, `_publish_latest`, `_trim_history` are the only writers; `HISTORY_RETENTION_SECONDS = 3600`; `latest.json` swapped by rename "so a reader never sees a half file".
- Contract: wait `--timeout-ms 300000`; "The sweep. After every wake or timeout, at most once every 5 minutes"; WC-16 has "Phase 1 adds this duty, not a scheduler." plus "The one exception is the ask safety net"; `orchestrator-mode.md` line under `### WC-16` has the first sentence but not the exception.

---

## Variant C

| ID | CLAIM (criterion met/not met in Variant C) | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Met: every explicit requirement of the brief is covered: Q1 to Q7, the full 2026-12-03 owner addition, the "no new report file" success criterion and "new worker result". | D1..D7 are tagged Q1..Q7; D4 "include the full owner addition ... merged-PR and claim-without-worktree observations; bound every terminal read; retire the implement-finished watcher"; §1 "Unchanged ticks ... no wake, coordinator output, or new report"; §6 includes "authoritative worker-result revision". | MET |
| C2 | Met: edge cases and failures are addressed. | §7 "Orca down / Send refused / Partial scan / Corrupt state / Double fire / Watcher dead"; §10 fixtures "disk-full, and process death". | MET |
| C3 | Met: dependencies and prerequisites are stated. | §4 "Missing state requires bind"; §7 "Its scheduler and notification destination are deployment prerequisites, presently UNVERIFIED"; §11 "These are release gates". | MET |
| C4 | Met: success criteria are defined as acceptance checks. | §8 FR-001 "Assert all three call counts are zero" through FR-010. | MET |
| C5 | Met: out of scope is stated. | §1 "The checker cannot decide, approve, merge, restart, or message workers ... not deployment approval"; D4 "No automatic closeout or claim repair is authorized"; §10 "This session performs none of these live actions". | MET |
| K1 | Met: no wrong repo fact found. | D2 "empty-on-invalid behavior" matches `store.read_store`; D6 "each invokes `superclaude sweep run`, which always publishes" matches `relay.run_sweep` and `commands.py`; §9 headings "Liveness supervision", "WC-16. Coordinator loop", "Ask safety net (issue 980, decision 4)" exist; D5 five-minute wait matches `--timeout-ms 300000`. The "50-read budget" in D7 is cited as a past test result, not as current code. | MET |
| K2 | Met: the approach is feasible within constraints and names new work as new work. | D3 uses the measured `--from` send ("three succeeded with it"); D6 "Collection/publication separation is required new work, not an existing capability". | MET |
| K3 | Met: terms are used consistently (checker, collection, degraded, PROPOSED, UNVERIFIED). | §1 "All new interface names ... are **PROPOSED**"; §3 and §7 use "degraded" and "stale" with the same status codes. | MET |
| K4 | Met: no internal contradiction found. | D5 "fifteen-minute checker health limit" agrees with §7 "Fifteen minutes without completion means stale"; §3 "Partial ... 3" agrees with §7 "Partial scan: return 3". | MET |
| K5 | Met: each decision carries evidence or rationale. | Every D1..D7 ends with "Evidence: ..." (e.g. D3 "supplied risk results, 'T0: live wake.'"). | MET |
| S1 | Met: order runs summary, decisions, interface, state, wake, fingerprint, failures, requirements, contract, tests, open items. | Headings §1 to §11; forward references are explicit ("schema in section 5"). | MET |
| S2 | Met: one heading level for all sections; decisions as bold paragraphs. | All sections are `##`; D1..D7 bold. | MET |
| S3 | Met: each section owns one concern. | §3 command interface, §4 state file, §5 wake schema, §6 fingerprint, §7 failure modes. | MET |
| S4 | Met: ids and cross references. | D1..D7, FR-001..FR-010, "schema in section 5", Q-tags. | MET |
| S5 | Met: requirements-spec conventions. | §8 table "ID / Requirement and acceptance check"; PROPOSED/UNVERIFIED marking. | MET |
| L1 | Not met: delivery order is ambiguous. | §5 "Retry the oldest pending event once per due tick before newer delivery" next to "Drain accepted queued events within the tick deadline; an urgent ask must not wait behind a general-event backlog": which wins when the oldest event is a general one is not said, and "accepted queued events" is unclear. | NOT MET |
| L2 | Met: concrete values and commands. | §3 exit codes 0..8; §4 "120-second whole-tick bound ... ten seconds per terminal read and 90 seconds total collection"; 8 MiB cap. | MET |
| L3 | Met: each section has a stated purpose. | §3 "The following command family is PROPOSED"; §9 names the exact headings to change. | MET |
| L4 | Not met: contract ids are used undefined. | §5 "a checker report never falsely marks worker S9": S9 is never defined; §8 FR-006 "WC-19 scope" is not defined. | NOT MET |
| L5 | Met: next steps and decision points. | D5 "needs owner acceptance"; §10 "Later, with the owner's go, validate ..."; §11 release gates. | MET |
| R1 | Met: at least 3 risks with impact or probability. | D7 "the 50-read budget left about a third unscanned" (measured rate); §5 "A crash between acceptance and write permits a duplicate, never intentional loss"; §4 "state loss cannot promise duplicate suppression"; §11 "Intermediate transitions ... cannot be guaranteed by snapshot polling". | MET |
| R2 | Met: each failure has a mitigation. | §7 every bullet has a required behavior (e.g. "Corrupt state: return 5; preserve bytes and require recovery"). | MET |
| R3 | Met: failure modes and recovery. | §4 "Explicit recovery preserves a quarantine copy, creates a new epoch"; `coord-watch recover`. | MET |
| R4 | Met: external dependencies and their failure. | §7 "Orca down: retain pending payloads ... Never launch a paid fallback"; "Whole-host failure requires an independent host monitor". | MET |
| R5 | Met: monitoring mechanism. | §7 "a separately scheduled, model-free local health reader checks freshness every five minutes and sends one operator alarm"; §3 `status --json`. | MET |
| E1 | Met: collection boundaries. | §5 "A 100-event queue cap returns degraded health"; §4 "`recent_ticks` bounded array of 100"; §4 "Missing state requires bind, not a silent empty baseline"; §10 "more than 70 workers". | MET |
| E2 | Met: cross-component state interaction. | §5 "Ask-store receipt updates and checker-state updates are not one transaction: persist the envelope first, record ask delivery only after acceptance". | MET |
| E3 | Met: guard conditions. | §4 "Reject wrong types, duplicate JSON keys, oversized state above PROPOSED 8 MiB, unknown versions, and binding mismatches". | MET |
| E4 | Met: tick counting. | §6 "Require two complete consecutive observations before clearing ... Partial scans reset that clearing count"; §5 "Sequence distinguishes A-to-B-to-A transitions". | MET |
| E5 | Met: feature interactions. | §5 "Health-event acceptance never advances the substantive complete-snapshot baseline"; "deduplicate these across Dispatch and polling channels by ask ID". | MET |

| Dimension | Score |
|---|---|
| Completeness | 5/5 |
| Correctness | 5/5 |
| Structure | 5/5 |
| Clarity | 3/5 |
| Risk | 5/5 |
| Invariant | 5/5 |
| **Total** | **28/30** |

Edge-case floor: E1..E5 = 5 of 5, PASS.

---

## Variant B

| ID | CLAIM (criterion met/not met in Variant B) | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Not met: two brief success criteria are reinterpreted or left open. | §10 item 3 "'No new report file' on unchanged ticks conflicts with the ask net publishing a report ... Suggested reading: no new coordinator-facing output"; §10 item 7 "'New worker result' is a success criterion, but the sweep does not read `result.md` ... UNVERIFIED"; §6 change kinds have no worker-result kind. | NOT MET |
| C2 | Met: edge cases and failures. | §7 table, 10 failure rows (send refused, wait lacks `status`, precheck hits 120 s, crash, Orca down, net deleted, partial, flapping). | MET |
| C3 | Met: dependencies stated. | §9 LC1 "(gates D1)", LC2 "`superclaude asks install-net` (owner's U1 go)"; D1 "LC1 gates the build". | MET |
| C4 | Met: success criteria. | §1 G1..G5; §4 FR-001..FR-014 with acceptance checks. | MET |
| C5 | Met: out of scope stated. | §1 "What this design does NOT save: (a) busy-period turns ... (d) the sweep's 14 to 20 s, 54 Orca reads and report file per tick"; D4 phases B and C. | MET |
| K1 | Met: repo facts checked are correct. | E5 matches `asks/net.py` (`*/5`, 120 s, `--fresh-session`); E6 matches `orca_send` (no `--from`); E13 `HISTORY_RETENTION_SECONDS`; E14 "`Budget(shows=None)`, bounded by 90 s" matches `probes.py`; E19 matches `orchestrator-mode.md`; §7 "`SWEEP_TIMEOUT_S` 110"; FR-009 "allowlist stays 12"; D4 no GitHub read in `ALLOWED_ORCA`/`ALLOWED_GIT`. | MET |
| K2 | Met: feasible, with the unverified step gated and a measured fallback. | D1 "System cron with `--from` is the fallback if live check LC1 shows a precheck cannot send"; §7 "Sweep may use 110 s ... leaving about 10 s". | MET |
| K3 | Met: terms consistent. | "ask net", "precheck", "change check", `[SWEEP-CHANGE]` used throughout; §5 "Could not read" equated with `consecutive_unreadable`. | MET |
| K4 | Met: no internal contradiction found. | D5 "health limit 15 minutes (3 ticks)" consistent with FR-008 "4 unreadable plus 1 complete: 2 wakes"; §8 item 3 consistent with FR-014. | MET |
| K5 | Met: evidence table backs claims. | §2 E1..E21 with source and status column ("verified in code", "measured 2026-11-24", "UNVERIFIED"). | MET |
| S1 | Met: evidence before decisions, decisions before requirements and details. | §2 Evidence, §3 Decisions, §4 FRs, §5 State, §6 Wake. | MET |
| S2 | Met: one heading level; decisions bold. | All `##`; "**D1. Scheduler (Q1).**". | MET |
| S3 | Met: clear separation. | §5 state/fingerprint, §6 wake protocol, §7 failure modes, §8 contract text. | MET |
| S4 | Met: ids and cross references. | E1..E21, D1..D7, FR-001..FR-014, LC1..LC6, T-A..T-G, "(E7)". | MET |
| S5 | Met: requirements conventions. | §4 "ID / Requirement / Acceptance check" table. | MET |
| L1 | Met: language is precise; unknowns are named, not blurred. | §5 "A changed row hash counts when seen on 2 consecutive complete ticks"; "Could not read. No payload, no rows list, not exactly one Run in scope, or a lock timeout". | MET |
| L2 | Met: concrete. | §6 full `orca orchestration send ...` command; payload fields; `kind` enum. | MET |
| L3 | Met: each section has a clear purpose. | §2 evidence, §9 "Offline ... Live, each a separate owner-gated step". | MET |
| L4 | Not met: ids used undefined. | E18 "sets S9" (S9 not defined); D4 "with the owner's go (U1)" (U1 never defined); §1 "live check LC1" used before §9 defines it. | NOT MET |
| L5 | Met: decision points. | §10 item 1 "owner to confirm"; §9 LC1..LC6. | MET |
| R1 | Met: risks with probability or impact. | §7 basis column "Measured for cron (E7)", "Measured 3/3 miss (E8)"; §10 item 8 "Moving the send into the precheck is the riskiest step"; §1 cold turn "about 12.5 times a warm turn". | MET |
| R2 | Met: each failure row has a required behavior. | §7 "Required behavior" column filled for all 10 rows (e.g. "Most rows 'could not determine': ... new rows and decisions still wake"). | MET |
| R3 | Met: failure modes and recovery. | §7 "Net deleted, disabled, Orca closed: `net-status` on every start and wake; coordinator runs the pass itself". | MET |
| R4 | Met: external dependencies. | §7 "Orca runtime down: Unreadable tick; the coordinator's wait fails the same way". | MET |
| R5 | Met: monitoring. | FR-011 "Every finished tick stamps `last_tick_at` ... `net-status` flags it past the limit"; FR-008 `watch_degraded`/`watch_recovered`. | MET |
| E1 | Not met: no maximum boundary for any collection. | Empty/single covered (§5 "no rows list, not exactly one Run in scope"), but no cap on changes per wake, body length or state size. Searched: §4, §5, §6 body/payload, §7. | NOT MET |
| E2 | Met: cross-component state. | D6 "`relay --send` keeps its own sweep and never runs the change check, so the baseline has one writer"; §6 "S9 comes only from its own trigger, seen in `latest.json`". | MET |
| E3 | Met: guard conditions. | §6 "The coordinator checks `source`, `version`, its own Run ... and an unseen `event_id`"; §5 "Could not read" guards. | MET |
| E4 | Met: tick counts. | D5 "15 minutes (3 ticks)"; FR-008 "4 unreadable plus 1 complete: 2 wakes"; §5 "A vanished row counts after 2 complete ticks". | MET |
| E5 | Met: feature interactions. | FR-002 "The precheck exit code depends on asks only"; §6 "`[SWEEP-CHANGE]` is checked before the ack-line and S9 clauses, as `[ASK-RELAY]` is". | MET |

| Dimension | Score |
|---|---|
| Completeness | 4/5 |
| Correctness | 5/5 |
| Structure | 5/5 |
| Clarity | 4/5 |
| Risk | 5/5 |
| Invariant | 4/5 |
| **Total** | **27/30** |

Edge-case floor: E1..E5 = 4 of 5, PASS.

---

## Variant A

| ID | CLAIM (criterion met/not met in Variant A) | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Not met: part of the owner addition and one success criterion are not delivered. | D4 "Timeout on every `orca terminal` read: Only reads on the watcher's own path; coordinator-side reads ... go to a separate issue"; §10 "'no new report file' holds for the watcher only"; §7 item 5 "The sweep does not read `result.md`" (no worker-result wake kind in §5). | NOT MET |
| C2 | Met: edge cases and failures. | §6 table (watcher dead, Orca down, ask net lapsed, send refused, partial, double fire, baseline corrupt, coordinator restarted). | MET |
| C3 | Met: dependencies. | D4 "Deploy the ask net ... This design depends on it for `latest.json` freshness"; §9 steps 1..8. | MET |
| C4 | Met: success criteria. | §3 FR-001..FR-013 with acceptance checks. | MET |
| C5 | Met: out of scope. | D4 "coordinator-side reads (A1b, A3, L1 probes) go to a separate issue"; §10 "Changing that is a separate issue". | MET |
| K1 | Not met: a stale fact about shipped code. | D7 "The producer's `worker-show` budget is raised as approved ('shows sized to the worker count (safety cap 400)', DECISIONS-2); whether `probes.Budget` supports this is UNVERIFIED"; §10 repeats it. `probes.py` `Budget.__init__(shows: int | None = None ...)` already sizes shows from the workers by default (issue 766), and no 400 cap exists in `probes.py`. D7 also uses the pre-766 T1 numbers as a current risk. | NOT MET |
| K2 | Met: feasible. | D1 cron pattern from `cli/issue_watch/dispatch.py` (`fcntl.flock`, `LOOP_CAP_S` 270 exist); D3 measured `--from` send. | MET |
| K3 | Met: terms consistent. | "watcher", "detector", "tick", `could_not_read`, `blind`, `net_lapsed` used throughout §2..§6. | MET |
| K4 | Met: no strict contradiction found. | D5 55-minute health agrees with FR-009 and §6 "lapsed (55 minutes)"; FR-005 allows fallback sweep writes, §8 "never writes under `.dev/sweeps/` itself". | MET |
| K5 | Met: claims sourced. | D2 quotes `sweep/commands.py` "a reader never sees a half file" (verified); D6 quotes `STALE_AFTER_S` comment (verified). | MET |
| S1 | Met: summary, decisions, requirements, state, wake, failures, contract, tests, rollout, risks. | Headings §1..§10. | MET |
| S2 | Met: consistent depth; decisions as `###` under one `##`. | §2 D1..D7 `###`; other sections flat. | MET |
| S3 | Met: separation. | §4 state/fingerprint, §5 wake, §6 failures, §7 contract text, §9 rollout. | MET |
| S4 | Met: ids and cross refs. | D1..D7, FR-001..FR-013, "text in section 7, item 2". | MET |
| S5 | Met: requirements conventions. | §3 "ID / Requirement / Acceptance check" table. | MET |
| L1 | Met: unambiguous rules. | §5 event id "First 16 hex characters of SHA-256 over the canonical `changes[]` plus `seq` of the first attempt ... the old id is never sent again". | MET |
| L2 | Met: concrete. | D1 `2-59/5 * * * *`; FR-007 "proposed 270 s"; FR-008 "over 2 MiB (`SWEEP_FILE_MAX_BYTES`)". | MET |
| L3 | Met: clear purpose. | §8 "Test plan", §9 "Rollout and owner-gated steps". | MET |
| L4 | Not met: ids used undefined. | §1 "WC-16" undefined; §5 "sets S9" undefined; D4 "(A1b, A3, L1 probes)" undefined. | NOT MET |
| L5 | Met: next steps. | §9 steps 1..8, each "needs the owner's go in chat". | MET |
| R1 | Met: risks with impact or probability. | §10 "99 of 100 rows 'could not determine' ... limits what `class_changed` catches"; "the approved 3-minute busy wait raises turns an hour"; "The `2-59/5` offset assumes the ask net's sweep ends within 2 minutes (measured 14 to 20 s)". | MET |
| R2 | Not met: several listed risks have no mitigation. | §10 "99 of 100 rows ..." and "Cost (sourced): the approved 3-minute busy wait raises turns an hour" and "Excluding `detail` from the fingerprint is untested" carry no mitigation. | NOT MET |
| R3 | Met: failure and recovery. | §6 "Baseline corrupt, missing or old version: Renamed aside; first complete snapshot becomes the baseline ... every current decision id wakes once". | MET |
| R4 | Met: external dependencies. | §6 "Orca down: Stale `latest.json`, fallback sweep fails (`runtime_unavailable`)"; §10 "Merged-PR probe tool, its credentials under cron". | MET |
| R5 | Met: monitoring. | §6 "The coordinator runs `superclaude coord-watch status` beside `superclaude asks net-status` on every start, wake and timeout". | MET |
| E1 | Met: collection boundaries. | §5 "at most 20 lines plus 'and N more'"; FR-008 "over 2 MiB"; D6 "`scope.runs` equal to `[run]`"; FR-008 "Missing ... `latest.json`". | MET |
| E2 | Met: cross-component state. | D3 "The coordinator re-runs `set-run` whenever it re-runs `run-use`"; D6 "each job watches the other". | MET |
| E3 | Met: guard conditions. | FR-008 "Missing, over 2 MiB, non-JSON, wrong-root `latest.json`"; FR-010 "checks the Run id with `RUN_ID_RE`". | MET |
| E4 | Met: tick counts. | §4 "After 3 consecutive `could_not_read` or `partial` outcomes ... one `blind` event ... another only after a complete outcome in between"; D5 "never `*/25` (gaps '[25, 25, 10]')". | MET |
| E5 | Met: feature interactions. | §5 "Without that order, the current rule that a `status` 'naming a report path ...' could misfire"; §5 coalescing of pending events. | MET |

| Dimension | Score |
|---|---|
| Completeness | 4/5 |
| Correctness | 4/5 |
| Structure | 5/5 |
| Clarity | 4/5 |
| Risk | 4/5 |
| Invariant | 5/5 |
| **Total** | **26/30** |

Edge-case floor: E1..E5 = 5 of 5, PASS.

---

## Summary

| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant | Total/30 |
|---|---|---|---|---|---|---|---|
| C | 5 | 5 | 5 | 3 | 5 | 5 | 28 |
| B | 4 | 5 | 5 | 4 | 5 | 4 | 27 |
| A | 4 | 4 | 5 | 4 | 4 | 5 | 26 |
