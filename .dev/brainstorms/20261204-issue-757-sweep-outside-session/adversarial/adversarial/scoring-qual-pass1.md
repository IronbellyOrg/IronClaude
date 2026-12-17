# Qualitative scoring, pass 1 (order A, B, C)

- Judge: independent; did not read `rounds/` or `scoring-qual-pass2.md`.
- Inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`; source `../../seed-brief.md`.
- Repo facts checked for K1 (read 2026-12-04): `src/superclaude/cli/asks/{net,relay,store}.py`, `src/superclaude/cli/sweep/{probes,commands}.py`, `src/superclaude/core/WORKER-CONTRACT.md` (`### Liveness supervision`, `### WC-16. Coordinator loop`), `docs/designs/orchestrator-mode.md` (`## 8`, `### WC-16`), `src/superclaude/cli/issue_watch/dispatch.py`, `src/superclaude/cli/observe/sweepfile.py`.
- Rubric: 30 binary criteria, 1 = MET only with a quote or section reference; no partial credit.

## Variant A

| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Met in A: Q1 to Q7 and the whole owner addition are answered | §2 headings "D1 ... (Q1)" through "D7 ... (Q6)"; D4 table covers merged PR, claim without worktree, deploy ask net, terminal-read timeout, implement-finished watcher; §7 item 5 covers "new worker result" ("The sweep does not read `result.md`") | MET |
| C2 | Met in A: edge cases and failures covered | §6 table: watcher dead, Orca down, ask net lapsed, send refused, partial scan, double fire, baseline corrupt, coordinator restarted | MET |
| C3 | Met in A: prerequisites listed | §9 "Re-run T0-cron", "Install the ask net ... ('The first creation needs the owner's go in chat')", "Run `superclaude coord-watch set-run`" | MET |
| C4 | Met in A: completion criteria defined | §1 "Goals: no model turn, no wake ..."; §3 FR table with an "Acceptance check" column for FR-001 to FR-013 | MET |
| C5 | Met in A: out of scope stated | D4: "coordinator-side reads (A1b, A3, L1 probes) go to a separate issue"; §10 "Changing that is a separate issue" | MET |
| K1 | Not met in A: one stale premise about the repo | D7: "The producer's `worker-show` budget is raised as approved ... whether `probes.Budget` supports this is UNVERIFIED"; §10 repeats "whether `probes.Budget` can be sized by worker count". Code: `probes.py` `Budget.__init__` "``shows`` None (the default, issue 766) sizes the show allowance from the workers the Runs hold". The raise already exists; A treats it as open and leans on the pre-766 T1 figure ("20 to 23 sources came back `unscanned`") as current. Other facts checked are correct (`STALE_AFTER_S = 600`, `LOOP_CAP_S = 270.0`, `SWEEP_FILE_MAX_BYTES` 2 MiB, `_publish_latest` "a reader never sees a half file", WC-16 and design-doc wording) | NOT MET |
| K2 | Met in A: approach feasible | D3 rests on the measured "with `--from <coordinator terminal handle>` it succeeded 3/3"; D1 reuses the `issue_watch/dispatch.py` cron pattern (verified: "One cron entry runs a sweep", `fcntl.flock`) | MET |
| K3 | Met in A: terms used consistently | Outcomes `complete`, `partial`, `could_not_read` used identically in D7, §4, FR-008, §6; "delivered baseline" used throughout §4 and §5 | MET |
| K4 | Met in A: no internal contradiction found | FR-002 "no new file under `.dev/sweeps/`" is reconciled with the fallback in FR-005 and the ask-net report in §10 ("holds for the watcher only"); 55-min health limit is flagged "Loose for a 5-minute tick" rather than contradicted | MET |
| K5 | Met in A: claims carry evidence | D1 to D7 each cite a source (`results.md` T1/T2, `asks/net.py`, DECISIONS-2, research section numbers); unsourced items marked UNVERIFIED (status line) | MET |
| S1 | Met in A: prerequisites before dependents | Order: decisions (§2), FRs (§3), state and fingerprint (§4), wake protocol using them (§5), failures (§6), contract (§7), tests (§8), rollout (§9) | MET |
| S2 | Met in A: consistent depth | `##` numbered sections; `###` only for D1 to D7 inside §2 | MET |
| S3 | Met in A: concerns separated | State and fingerprint (§4), wake protocol (§5), failure modes (§6), contract text (§7) are distinct sections | MET |
| S4 | Met in A: navigation aids | IDs D1 to D7, FR-001 to FR-013; cross references "(text in section 7, item 2)", "Carry forward (section 4)", "Only if D5 is confirmed" | MET |
| S5 | Met in A: requirements-spec conventions | §3 table `ID / Requirement / Acceptance check`; status line "requirements, no code"; UNVERIFIED marking | MET |
| L1 | Met in A: unambiguous | Exact values: "`2-59/5 * * * *`", "`observed_at` no older than 600 s", "at most 20 lines plus 'and N more'", "First 16 hex characters of SHA-256" | MET |
| L2 | Met in A: concrete | Exact send argv in §5, state file fields in §4, exact replacement contract text in §7 item 1 | MET |
| L3 | Met in A: each section has a clear purpose | Section titles match content (e.g. "## 6. Failure modes" is one table of failure / required behavior) | MET |
| L4 | Not met in A: domain terms used before definition | "S9" (§5 "Recognition, S9 and acks") never defined; test ids "T0b", "T1", "T2", "M1" used without definition; "Nagios SOFT to HARD" unexplained | NOT MET |
| L5 | Met in A: next steps and decision points | §9 eight owner-gated steps; D5 "This re-use of an approved value needs the owner's confirmation in chat" | MET |
| R1 | Met in A: at least 3 risks with impact | §10: "99 of 100 rows ... limits what `class_changed` catches"; "Cost ... raises turns an hour"; "The `2-59/5` offset assumes the ask net's sweep ends within 2 minutes (measured 14 to 20 s)" | MET |
| R2 | Not met in A: not every listed risk has a mitigation | §10 "Excluding `detail` from the fingerprint is untested", "Merged-PR probe tool, its credentials under cron", "Whether every claim leaves `.dev/issues/<N>/`" carry no mitigation or gating step in §9 | NOT MET |
| R3 | Met in A: failure modes with recovery | §6 e.g. "Send refused ... retried each tick ... `status` says to re-run `set-run`"; "Baseline corrupt ... Renamed aside" | MET |
| R4 | Met in A: external dependencies and their failure | §6 "Orca down ... fallback sweep fails (`runtime_unavailable`)"; "Ask net lapsed, Orca up"; §10 cron credentials for the PR probe | MET |
| R5 | Met in A: monitoring | FR-009 `status` with `lapsed`; §6 "The coordinator runs `superclaude coord-watch status` ... on every start, wake and timeout"; §4 `blind` event; §9 step 8 compare turns an hour | MET |
| E1 | Met in A: collection boundaries | §5 body "at most 20 lines plus 'and N more'"; FR-008 "over 2 MiB"; D6 "`scope.runs` equal to `[run]`"; FR-003 "Three changes give one send" | MET |
| E2 | Met in A: cross-component state | D6 one producer two consumers with `net_lapsed` "so each job watches the other"; D3 "re-run `set-run` whenever it re-runs `run-use`"; decision ids filtered "with the same rule as `relay.own_project_asks`" | MET |
| E3 | Met in A: guard gaps | FR-008 "Missing, over 2 MiB, non-JSON, wrong-root `latest.json`"; FR-010 "Unset env gives exit 2" and `RUN_ID_RE` check | MET |
| E4 | Met in A: count divergence | §4 "After 3 consecutive `could_not_read` or `partial` outcomes ... one `blind` event"; "after 2 consecutive snapshots"; D7 "`bound_reached` ... 'a count, not a yes/no'" | MET |
| E5 | Met in A: feature interaction | §5 "Without that order, the current rule that a `status` 'naming a report path ...' sets S9 could misfire"; pending-event coalescing "replaced by one combined event with a new id" | MET |

| Dimension | Score |
|---|---|
| Completeness | 5/5 |
| Correctness | 4/5 |
| Structure | 5/5 |
| Clarity | 4/5 |
| Risk | 4/5 |
| Invariant | 5/5 |
| **Total** | **27/30** |

Edge-case floor: E1 to E5 = 5 of 5; floor (1 of 5) passed.

## Variant B

| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Met in B: Q1 to Q7 and owner addition covered | §3 "D1. Scheduler (Q1)" through "D7. Unscanned sources (Q6)"; D4 phases A/B/C cover deploy, both checks, terminal-read timeout, implement-finished watcher; §10 item 7 covers "new worker result" | MET |
| C2 | Met in B: edge cases and failures | §7 table of ten failures (send refused, wait lacks `status`, precheck hits 120 s, crash between send and write, Orca down, net deleted, partial, flapping, could-not-determine) | MET |
| C3 | Met in B: prerequisites | §9 LC1 "(gates D1)", LC2 "`superclaude asks install-net` (owner's U1 go)"; E9, E21 UNVERIFIED prerequisites | MET |
| C4 | Met in B: completion criteria | §1 goals G1 to G5; §4 FR table "Acceptance check" column | MET |
| C5 | Met in B: out of scope stated | §1 "What this design does NOT save: (a) busy-period turns ... (b) idle wait timeouts ... (c) the paid ... run per relayed ask ... (d) the sweep's 14 to 20 s" | MET |
| K1 | Met in B: facts match the repo | E5 matches `net.py` (`TRIGGER = "*/5 * * * *"`, `PRECHECK_TIMEOUT_S = 120`, `--fresh-session`); E6 matches `relay.orca_send` (no `--from`, `sender_not_assignee`); E14 matches `Budget(shows=None)` and 90 s; E13 `HISTORY_RETENTION_SECONDS = 3600`; E19 matches WC-16 and the design doc (exception sentence absent there); §7 "`SWEEP_TIMEOUT_S` 110"; FR-009 allowlist 12 matches `ALLOWED_ORCA` comment "12 templates" | MET |
| K2 | Met in B: feasible with a gated fallback | D1 "Fallback if LC1 fails: one cron entry ... sending with `--from` (E7)"; LC1 "gates D1" | MET |
| K3 | Met in B: terms consistent | "unreadable" is defined under "Could not read" (§5) and used the same way in FR-007, FR-008, §7 | MET |
| K4 | Not met in B: goal contradicts a decision | G3 "one model-free job, one sweep per tick" and D6 "Rejected: two sweeps ... two writers of `latest.json`", yet D6 also says "`relay --send` keeps its own sweep", so every tick on which the paid agent runs (pending ask or fail-open, §1 (c)) performs two sweeps and two `latest.json` writes (`relay.send` calls `_scan(sweep, ...)` which runs `superclaude sweep run`) | NOT MET |
| K5 | Met in B: claims supported | §2 evidence table E1 to E21 with source and status; decisions cite E-ids | MET |
| S1 | Met in B: logical order | Evidence (§2) before decisions (§3); state and fingerprint (§5) before wake protocol (§6) that uses `fingerprint` | MET |
| S2 | Met in B: consistent depth | All `##` sections, bold run-in labels below | MET |
| S3 | Met in B: separation | Evidence, decisions, FRs, state, wake, failures, contract, verification, open items each separate | MET |
| S4 | Met in B: navigation aids | E1 to E21, D1 to D7, FR-001 to FR-014, LC1 to LC6, G1 to G5; "per section 6", "D7 rule" | MET |
| S5 | Met in B: spec conventions | §4 `ID / Requirement / Acceptance check`; status line "Design requirements, not code" | MET |
| L1 | Met in B: unambiguous | "`event_id` = `<run>:<seq>:<fingerprint>`"; "health limit 15 minutes (3 ticks)"; FR-008 "4 unreadable plus 1 complete: 2 wakes" | MET |
| L2 | Met in B: concrete | Excluded-field table with reasons (§5); exact contract replacement text (§8 item 5) | MET |
| L3 | Met in B: clear purpose per section | §2 "Evidence table", §10 "Open items and contradictions" match content | MET |
| L4 | Not met in B: terms used before definition | "LC1" used in §1 ("if live check LC1 shows") but defined only in §9; "S9" (E18 "sets S9") never defined; "U1" undefined | NOT MET |
| L5 | Met in B: actionable steps | §9 LC1 to LC6 "each a separate owner-gated step"; §10 item 1 "owner to confirm" | MET |
| R1 | Met in B: 3+ risks with impact/likelihood | §10 item 8 "Moving the send into the precheck is the riskiest step"; §7 "Precheck hits 120 s ... leaving about 10 s"; §7 "Most rows 'could not determine': Class wakes catch little" | MET |
| R2 | Met in B: mitigation per risk | §7 "Required behavior" column filled for every row; item 8 risk mitigated by the cron fallback (D1) | MET |
| R3 | Met in B: failure and recovery | §7 "Send refused ... Keep baseline, retry next tick; persistent ... switch to the cron fallback"; FR-008 `watch_degraded` / `watch_recovered` | MET |
| R4 | Met in B: external dependencies | §7 "Orca runtime down", "Net deleted, disabled, Orca closed"; E9 precheck sender identity | MET |
| R5 | Met in B: monitoring | FR-011 "`net-status` flags it past the limit"; FR-008 degraded/recovered wakes; LC3, LC5, LC6 live validation | MET |
| E1 | Met in B: collection boundaries | §5 "Could not read. No payload, no rows list, not exactly one Run in scope" | MET |
| E2 | Met in B: cross-component state | D6 "`relay --send` ... never runs the change check, so the baseline has one writer"; §6 "reads `latest.json` itself (the message is a hint, the state is re-read)" | MET |
| E3 | Met in B: guard gaps | §6 coordinator checks "`source`, `version`, its own Run ... and an unseen `event_id`"; §5 lock timeout as unreadable | MET |
| E4 | Met in B: count divergence | §5 "seen on 2 consecutive complete ticks"; "An id leaves `delivered_decisions` only after 2 complete ticks without it"; FR-008 tick count test | MET |
| E5 | Met in B: feature interaction | FR-002 "Every (asks, change sent/failed/none) pair gives today's code"; §6 `[SWEEP-CHANGE]` "checked before the ack-line and S9 clauses" | MET |

| Dimension | Score |
|---|---|
| Completeness | 5/5 |
| Correctness | 4/5 |
| Structure | 5/5 |
| Clarity | 4/5 |
| Risk | 5/5 |
| Invariant | 5/5 |
| **Total** | **28/30** |

Edge-case floor: E1 to E5 = 5 of 5; floor (1 of 5) passed.

## Variant C

| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Met in C: Q1 to Q7 and owner addition covered | §2 "D1, Q1" through "D7, Q6"; D4 "include merged-PR and claim-without-worktree observations; bound every terminal read; retire the implement-finished watcher"; §6 includes "authoritative worker-result revision" | MET |
| C2 | Met in C: edge cases and failures | §7 Orca down, send refused, partial scan, corrupt state, double fire, watcher dead; §4 disk/size limits | MET |
| C3 | Met in C: prerequisites | §7 "Its scheduler and notification destination are deployment prerequisites"; §10 "Verify deployment status first"; §11 release gates | MET |
| C4 | Met in C: completion criteria | §8 FR table "Requirement and acceptance check", e.g. FR-001 "Assert all three call counts are zero" | MET |
| C5 | Met in C: out of scope stated | §1 "The checker cannot decide, approve, merge, restart, or message workers"; "This is a requirements document, not deployment approval"; D4 "No automatic closeout or claim repair is authorized" | MET |
| K1 | Met in C: facts match the repo | D2 "empty-on-invalid behavior" matches `store.read_store` (returns an empty ledger on bad JSON or version); D6 "each invokes `superclaude sweep run`" matches `relay._scan` in both `check` and `send`; D5 five-minute busy wait matches `--timeout-ms 300000`; S14 "10 minutes ... (15 minutes when degraded)" and "re-reported every 15 minutes" match the contract | MET |
| K2 | Met in C: feasible, new work named | D6 "Collection/publication separation is required new work, not an existing capability"; D3 relies on measured `--from` sends | MET |
| K3 | Met in C: terms consistent | `coord-watch` checker, `epoch`, `generation`, `sequence` used the same way in §3, §4, §5 | MET |
| K4 | Met in C: no contradiction found | §1 "no ... new report" agrees with D6 "Publish only when a notification or health transition needs evidence" and §9 "Quiet ticks publish no new report"; 15-min health in D5 matches §7 | MET |
| K5 | Met in C: claims supported | Each decision ends with "Evidence: ..." (e.g. D3 "supplied risk results, 'T0: live wake.'") | MET |
| S1 | Not met in C: dependent section before its prerequisite | §5 "Wake schema" uses `previous_fingerprint`, `fingerprint` and "target fingerprint" for the event id before §6 "Fingerprint rules" defines them; §4 defers to "schema in section 5" | NOT MET |
| S2 | Met in C: consistent depth | All `##` numbered sections; no deeper headings | MET |
| S3 | Met in C: separation | Command interface (§3), state (§4), wake (§5), fingerprint (§6), health (§7) separate | MET |
| S4 | Met in C: navigation aids | D1 to D7, FR-001 to FR-010, exit codes 0 to 8, "schema in section 5" | MET |
| S5 | Met in C: spec conventions | §8 FR table with acceptance checks; PROPOSED marking per §1 | MET |
| L1 | Not met in C: key trigger term undefined | Proposed contract text "It wakes the coordinator only for a material change, a due ask relay, or a health transition"; "material change" is never defined (§6 gives fields, not that term); FR-003 "Each stable transition" likewise undefined | NOT MET |
| L2 | Met in C: concrete | Exit codes "0 ... 8"; "oversized state above PROPOSED 8 MiB"; "A 100-event queue cap"; "120-second whole-tick bound" | MET |
| L3 | Met in C: clear purpose per section | "## 3. Command interface", "## 4. State file schema, writes, and recovery" match content | MET |
| L4 | Not met in C: terms used before definition | §5 "falsely marks worker S9" (S9 undefined); "WC-19", "S14" used without definition | NOT MET |
| L5 | Met in C: next steps | §10 "Later, with the owner's go, validate ..."; "Disable the old ask automation ... only after the shared checker passes" | MET |
| R1 | Not met in C: risks listed without probability or impact | §11 lists UNVERIFIED items ("current ask-net installation; new probe source contracts ...") as "release gates" with no likelihood or impact stated; §7 gives behaviors, not impact | NOT MET |
| R2 | Met in C: mitigation for each | §7 each failure has a behavior; §11 "These are release gates, not permission to call missing data unchanged" | MET |
| R3 | Met in C: failure and recovery | §4 "Explicit recovery preserves a quarantine copy, creates a new epoch, and sends a recovery/full-current-state event"; §7 "Corrupt state: return 5; preserve bytes and require recovery" | MET |
| R4 | Met in C: external dependencies | §7 "Orca down"; "Whole-host failure requires an independent host monitor"; D1 Orca precheck semantics | MET |
| R5 | Met in C: monitoring | §7 "a separately scheduled, model-free local health reader checks freshness every five minutes"; `status --json`; `recent_ticks` | MET |
| E1 | Met in C: collection boundaries | §4 "`recent_ticks` bounded array of 100"; §5 "A 100-event queue cap"; §10 "Include more than 70 workers" | MET |
| E2 | Met in C: cross-component state | §5 "Ask-store receipt updates and checker-state updates are not one transaction: persist the envelope first, record ask delivery only after acceptance"; §4 "Ask-store locks remain separate and must never be held while acquiring this lock" | MET |
| E3 | Met in C: guard gaps | §4 "Reject wrong types, duplicate JSON keys, oversized state ..., unknown versions, and binding mismatches" | MET |
| E4 | Met in C: count divergence | §5 "Sequence distinguishes A-to-B-to-A transitions"; §6 "Require two complete consecutive observations"; "Partial scans reset that clearing count" | MET |
| E5 | Met in C: feature interaction | §5 "an urgent ask must not wait behind a general-event backlog"; "deduplicate these across Dispatch and polling channels by ask ID"; "precedes generic report-path status handling, so a checker report never falsely marks worker S9" | MET |

| Dimension | Score |
|---|---|
| Completeness | 5/5 |
| Correctness | 5/5 |
| Structure | 4/5 |
| Clarity | 3/5 |
| Risk | 4/5 |
| Invariant | 5/5 |
| **Total** | **26/30** |

Edge-case floor: E1 to E5 = 5 of 5; floor (1 of 5) passed.

## Summary

| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant | Total/30 |
|---|---|---|---|---|---|---|---|
| A | 5 | 4 | 5 | 4 | 4 | 5 | 27 |
| B | 5 | 4 | 5 | 4 | 5 | 5 | 28 |
| C | 5 | 5 | 4 | 3 | 4 | 5 | 26 |
