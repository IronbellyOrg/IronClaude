# Merge Execution Log

## Metadata
- Base: Variant B (`blind/variant-B.md`)
- Executor: merge-executor
- Changes applied: 16 of 16
- Status: success
- Timestamp: 2026-12-04T10:16:00Z
- Output: `merged-output.md` (422 lines, 10 sections in the planned order)

## Changes Applied

### Change 1: One reader of `check` results replaces the substring needle
- Status: Applied
- Source: Variant A R1, Variant C R1, `round-3-final-A.md` INV-004/005/014, `round-3-final-B.md` INV-004
- Target: Base R1 and R4, now U1-R1
- Before: B R1 tightened the substring needle in `mailbox_arrival`; B R4 added a second reader `mailbox_text`.
- After: one reader (string or text-block content, leading keepalive lines dropped, `is_error` and `ok` gates, join to an `orchestration check` Bash call, ids only from `result.messages[].id`, unparsed count never a pass); `mailbox_arrival` is a wrapper; `mailbox_text` is not built. Fixtures cut from the 22, 10 and 3 keepalive results.
- Provenance tag: `<!-- Source: Variant A, Section 2 R1; Variant C, R1; Round 3 (debate), INV-004, INV-005, INV-014 — merged per Change #1 -->`
- Validation: `timing.py:185-202` and `timing.py:176` (the Bash command regex style) confirmed on disk.

### Change 2: Pass rule with boundaries and the two-witness rule
- Status: Applied
- Source: Variant C R2 and R4, Base R2
- Target: Base R2, now U1-R2
- Before: arrival within the limit plus ledger `delivered` with a receipt and no `duplicate_possible`.
- After: same-message subject, type `status` and exact first line; `0 <= seconds <= 600` with 600 passing and 600.x or negative failing; ledger `delivered` with a receipt; failure text names the ledger row; `GRACE_S` kept; harness prints the body into `notes["relay_message"]`.
- Provenance tag: `<!-- Source: Variant C, R2 and R4; Base (original) R2 — merged per Change #2 -->`
- Validation: `harness.py:50`, `:53`, `:526-533` and `test_harness.py:675-721` confirmed.

### Change 3: "Relayed once" with distinct ids and a stable ledger; scoped later pass
- Status: Applied
- Source: Variant C R1/R4, Base R3, `round-3-final-A.md` INV-009
- Target: Base R3, now U1-R3; dead-code table row for the C4 sleep
- Before: "once" from the ledger only; C4's 90 s sleep deleted.
- After: one distinct `msg_` id per ask plus stable ledger; later pass only in C1, C2, C4, C6; C5 records `later_pass: not exercised in C5`; C4's 90 s wait kept with a window-bounded claim; the C4 deletion row is now "Kept, comment reworded".
- Provenance tag: `<!-- Source: Variant C, R1 and R4; Base (original, modified) R3; Round 3 (debate), INV-009 — merged per Change #3 -->`
- Validation: `test_terminal_asks_real.py:356-362`, `:433-438`, `harness.py:419-424`, `timing.py:251` confirmed.

### Change 4: Brief keeps the loop, the timeout and a type-independent ack; push measured from the received message
- Status: Applied
- Source: Variant A R6/R7, Variant C R3, `round-3-final-B.md` INV-006
- Target: Base R6, now U1-R4
- Before: brief kept `[PUSH-SEEN]`; pin test pinned that template.
- After: loop, 600000 ms timeout, "acknowledge every delivery whatever its subject or type", never stop; `[PUSH-SEEN]` and copy-first-line removed; C4 push from the first non-relay message in a parsed result; `unacked_delivery` note labelled "not observed in capture"; push `type` recorded (V2).
- Provenance tag: `<!-- Source: Variant A, Section 2 R6 and R7; Variant C, R3; Round 3 (debate), INV-006 — merged per Change #4 -->`
- Validation: `harness.py:73-87` (ack inside the `[PUSH-SEEN]` sentence at `:84-85`), `test_harness.py:622-642`, `WORKER-CONTRACT.md:126` confirmed.

### Change 5: Harness hygiene: every `asks relay` call uses the suite ledger
- Status: Applied
- Source: `invariant-probe.md` INV-001, `round-3-final-B.md`, `round-3-final-C.md` section 2
- Target: new requirement U1-R7 (HIGH, blocker); section 9 scope exclusion
- Before: not in the base.
- After: C0 uses `suite.net_command("send")`; free test resolves every relay command through `store_path` (default XDG, custom XDG, inherited wrong override); owner bytes unchanged; C0 finds its own ask id with the ticker kept out; Run-ledger `last_scan` named as a scope exclusion and follow-up; paid rerun blocked until green.
- Provenance tag: `<!-- Source: Round 3 (debate), INV-001 — merged per Change #5 -->`
- Validation: `store.py:36-42`, `:135-145`, `:150-160`, `harness.py:156-167`, `:430-436`, `test_terminal_asks_real.py:171`, `sweep/ledger.py:388-407` confirmed.

### Change 6: C2, C3, C4 read parsed messages; C3 gets a free positive control
- Status: Applied
- Source: Variant A R5, Variant C case table C3, Base R5
- Target: Base R4 and R5, now U1-R5
- Before: C2 used `mailbox_text`; C3 deleted the `suggestion_relayed` assert only.
- After: C2 reads the parsed body in order without leakage; `suggestion_relayed` deleted; paid C3 adds the complete-coverage and nothing-relayed checks; positive control is a free fixture; 1.0 USD admission unchanged (INV-019). C4's part is carried in U1-R4.
- Provenance tag: `<!-- Source: Variant A, Section 2 R5; Variant C, per-case table C3; Base (original, modified) R4 and R5 — merged per Change #6 -->`
- Validation: `test_terminal_asks_real.py:253`, `:284-285`, `harness.py:64` confirmed.

### Change 7: C5 keeps its experiment intact
- Status: Applied
- Source: Variant C R5, C U-010
- Target: new requirement U1-R6
- Before: not in the base.
- After: no harness `relay_pass` in C5 (raising stub), observer works with the ticker disabled, busy evidence kept on failure, no unknown input becomes a pass.
- Provenance tag: `<!-- Source: Variant C, R5 — merged per Change #7 -->`
- Validation: C5 body `test_terminal_asks_real.py:366-449` read.

### Change 8: The claim, in one place
- Status: Applied
- Source: Base D2/R8, Variant A R8, Variant C D2
- Target: D2 and U1-R9
- Before: B's docstring text without a pin or the mailbox-only limit.
- After: B's text reworded to the coordinator's mailbox, names `WORKER-CONTRACT.md:131` and `:141` as the untested leg, no contract change; free test pins "coordinator's mailbox" and "not that a person saw it"; docstrings of `harness.py`, the C5 comments and `mailbox_arrival` reworded.
- Provenance tag: `<!-- Source: Base (original, modified) — B's text kept; A's pin test and C's limit wording added per Change #8 -->`
- Validation: both pinned phrases appear verbatim in the D2 quote (Grep). `WORKER-CONTRACT.md:131`, `:141` confirmed.

### Change 9: Title skip (U3) rewritten around the retained row, the capture gate and the classifier
- Status: Applied
- Source: Base D3, Variant A R10/R13/R14/R15, Variant C R7, `round-3-final-A.md` INV-015, `round-3-final-B.md` INV-015/016, `round-3-final-C.md` section 1
- Target: D3, U1-R10, U1-R11, U3-R1 to U3-R5
- Before: plain `paid-test:` prefix with `startswith`, a live-leak gate, flag on `terminal_ask` only.
- After: Run-bound title (`paid-test:pending:<name>` for the coordinator), `terminal.title` field, flag only on matching `orca:` rows of the same Run, retained row, `relay.py` and `store.py` unchanged, classifier limited to capture-shown classes, human projections filtered, one count line, fail open, capture gate (deferred on a failed capture), three row-shape fixtures.
- Provenance tag: several, each ending `merged per Change #9` (D3, U1-R11, U3-R1 to U3-R5)
- Validation: `probes.py:54` (`RUN_ID_RE`), `:74`, `:560`, `classify.py:290-311`, `:433-437`, `:1006`, `:1018-1036`, `report.py:323-328`, `:410-417`, `:970`, sweep `commands.py:338-357` confirmed.

### Change 10: Marker coverage (U2) combines the scan with branch-level guards
- Status: Applied
- Source: Variant A R11/R12, Variant C R6, Base D4
- Target: D4, U2-R1, U2-R2
- Before: files-only pin of case-(c) files; "11 lines in 7 files".
- After: scan over skills and commands with `EXEMPT`, per-branch mutation fixture, cases a, b, c in the PR body, seed list from the union; count corrected to 13 lines in 9 files; fixes in `src/superclaude/` then `make sync-dev` and `make verify-sync`; mirror check (V6).
- Provenance tag: `<!-- Source: Variant A, Section 2 R11; Variant C, R6 — merged per Change #10 -->` and siblings
- Validation: live re-run of the pattern (case-insensitive, `*.md` under `src/superclaude`) returned 13 lines in 9 files, including `launch-prompt.md:35` and `claim.md:201`. A's `sc-implement-protocol/refs/commit-step.md:98` shows no wait phrase on that line: marked UNVERIFIED in U2-R1.

### Change 11: Per-case table
- Status: Applied
- Source: Variant C per-case table, amended
- Target: new section 6
- Before: not in the base.
- After: rows C0 to C6; C0 uses the suite ledger; C3 has the free control; C4 notes the `transcript:` row (F-6); C5 notes the later pass is not exercised; no inclusion token.
- Provenance tag: `<!-- Source: Variant C, per-case acceptance table — merged per Change #11, amended for the flag design and the Round 3 corrections -->`
- Validation: every guard in the table names a requirement id that resolves.

### Change 12: Work split by unit, with one paid rerun and its captures
- Status: Applied
- Source: Variant A section 3, Base section 4, Variant C landable work
- Target: section 7 and the unit grouping of section 4
- Before: flat R1 to R11; U3 gate read live during the rerun.
- After: U1 first with U1-R7 green before spend; one C0 to C6 rerun (about 10 USD, `harness.py:60-68`) that saves the captures and reports each first-time gate; U2 independent; U3 after U1 and its gate, free tests only.
- Provenance tag: `<!-- Source: Variant A, Section 3; Base (original, modified) section 4 — merged per Change #12 -->`
- Validation: `EXPECTED_USD` sums to 10.0 at `harness.py:60-68`.

### Change 13: Consolidated verified facts and unverified list
- Status: Applied
- Source: the three UNVERIFIED lists, `diff-analysis.md` F-1 to F-4, `invariant-probe.md`
- Target: section 2 (replaces base section 7)
- Before: V1 to V5 in the base, with the `check` shape UNVERIFIED.
- After: F-1 to F-6 (F-5 keepalive and request id, F-6 `transcript:` row); V1 to V7 (title survival and stability, push `type`, receipt versus `msg_` id, fake-ask source, dashboard reader, plugins mirror, unscoped sweep), each with what settles it.
- Provenance tag: `<!-- Source: Base (original, modified) — section 7 replaced and moved up per Change #13 -->`
- Validation: F-5 and F-6 trace to INV-004/005/015 and Round 3 files; no plan statement turned into a fact.

### Change 14: Risk section with accepted risks and reopening conditions
- Status: Applied
- Source: `round-3-final-A.md`, `round-3-final-B.md`
- Target: section 8 (extends base section 5)
- Before: five bullet risks without likelihood or reopening conditions.
- After: risk table with likelihood, impact, mitigation; accepted risks INV-002, INV-017, INV-022, A-005, dashboard reader, Run-ledger side effect, each with a reopening condition.
- Provenance tag: `<!-- Source: Base (original, modified) — section 5 extended with likelihood, impact, mitigation and accepted risks per Change #14 -->`
- Validation: all six accepted risks listed in the plan are present.

### Change 15: Definitions at first use
- Status: Applied
- Source: Variant A's parenthetical style
- Target: section 1
- Before: terms used without definition.
- After: S14, WC-20, Run, Dispatch row, `check`, delivery, ledger, stand-in case and flag defined once in a short parenthetical each, before any other use (title reworded so "delivery" is not used first there).
- Provenance tag: `<!-- Source: Base (original, modified) — purpose rewritten around the agreed claim; definitions added per Change #15 -->`
- Validation: Grep shows no earlier use of the nine terms above their definition lines.

### Change 16: Debate record and the dissent
- Status: Applied
- Source: `debate-transcript.md`, `rounds/_transcript-part3-matrix.md`
- Target: section 10
- Before: not in the base.
- After: table of 12 moved points (C-006, X-002, inclusion token, non-Dispatch gate, second rerun, S14 sentence, `[PUSH-SEEN]`, text tail, ledger fallback, needle, live-leak gate, C4 wait) and the C-005 dissent.
- Provenance tag: `<!-- Source: Round 3 (debate), debate-transcript.md convergence record — merged per Change #16 -->`
- Validation: matches the convergence record (23 of 24, 96%).

## Post-Merge Validation

### Structural Integrity
- Heading levels: one `#` title, ten `##` sections, `###` for decisions, units and requirements. No level gaps (Grep of `^#+ `).
- Order: sections 1 to 10 match the plan's target skeleton.
- Provenance: three header comments; every `##` and `###` heading has a `<!-- Source: ... -->` comment directly above it (awk check, 0 missing).
- Blind mode: zero hits for the three banned model words in both files.
- Em dashes: none in prose. They appear only inside the provenance tags, in the exact form the artifact template gives.
- Result: PASS

### Internal References
- Total: 203 reference occurrences checked (requirement ids U1-R1 to U3-R5, headings included: 65; D1 to D5: 17; INV ids: 28; F-1 to F-6: 19; V1 to V7: 12; section numbers: 19; C-, X-, A- diff ids: 5 occurrences of 4 ids; plan change numbers in tags: 38 occurrences of all 16)
- Resolved: 203. Requirement ids resolve to the 18 defined `###` requirements; D ids to section 3; F and V ids to section 2; INV ids to rows in `invariant-probe.md` (15 of 15 found); diff ids to `diff-analysis.md` (4 of 4); lowercase "section N" in prose to this document's sections 8 and 9; "Section N" inside provenance tags to existing sections of Variant A or Base B.
- Broken: 0
- Result: PASS

### Contradiction Re-Scan
- New contradictions introduced: 0 (one found during drafting and fixed before this log: U3-R5 named `tests/asks/` as a file location while section 9 excludes changes to `tests/asks/`; U3 test files now sit under `tests/sweep/` only, and `tests/asks/` is run as a regression check).
- `relay.py`/`store.py` unchanged vs U3: D3, U3-R2 AC and section 9 agree; U3-R5 uses a stub sender with the relay unchanged.
- No contract change vs U3: D2 and section 9 exclude `WORKER-CONTRACT.md`; no U3 requirement edits it.
- Brief vs push measurement and ack sentence: U1-R4, section 5 row 1, and the C4 row of section 6 agree (no `[PUSH-SEEN]`, type-independent ack, push from the parsed result).
- Later-pass scope vs C5: U1-R3, U1-R6, the stand-in definition in section 1 and the C5 row of section 6 agree (stand-in cases only; C5 "not exercised").
- C0 ledger fix vs paid rerun order: U1-R7 AC, section 7 order 1 and the section 8 risk row agree (blocker before any spend).
- "Changes NOT being made": none reappears as a requirement. `test_asks` key, relay re-admit, contract sentence, inclusion token, mandatory non-Dispatch source, second rerun, `[IC-PAID] ` prefix, text tail, needle and `mailbox_text`, ledger fallback, live-leak gate, plain `startswith` prefix, source-key notation and kept `[PUSH-SEEN]` appear only as rejected or conceded items in section 5, section 9 or section 10.
- Result: PASS

## Summary
- Planned: 16
- Applied: 16
- Failed: 0
- Skipped: 0
- Validation: PASS (structure PASS, references 203 of 203 resolved, 0 new contradictions)
