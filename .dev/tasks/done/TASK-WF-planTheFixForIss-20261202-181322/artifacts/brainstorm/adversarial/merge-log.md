# Merge Execution Log

## Metadata
- Base: Variant 1 (opus:architect)
- Executor: merge-executor agent
- Changes applied: 14 of 14 planned
- Status: success
- Timestamp: 2026-12-02T20:15:49Z
- Output: merged-output.md (same directory)

## Changes Applied

### Change 1: Root cause paragraph
- **Status**: Applied
- **Source**: Variant 2, Section 1
- **Target**: Merged output, section 0 (Preface), "Why the sweep misses these asks"
- **Before**: Base had no root cause section
- **After**: Three bullets with the cited facts (probes.py:873-903 and models.py:167-178; classify.py:227-249; WORKER-CONTRACT.md :141 :142 :324 :66 and launch-prompt.md:31/:64)
- **Provenance tag**: `<!-- Source: Variant 2 (sonnet:analyzer), Section 1, merged per Change #1 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: Build options table with option E edit
- **Status**: Applied
- **Source**: Variant 1, Section 1 table (option E reason edited)
- **Target**: Merged output, 1.1
- **Before**: Option E reason cited PR 968 only
- **After**: Option E cites refs/claim.md:125 (worker-start since issue 949). A Decision column was added to every row to tie each option to the owner decisions
- **Provenance tag**: `<!-- Source: Base (original, modified) — option E reason edited per Change #2 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: Units and detector design
- **Status**: Applied
- **Source**: Variant 1, Section 2 "Shape", trimmed by Variant 3 objection
- **Target**: Merged output, 1.2
- **Before**: An ordered tuple of detector classes (`MarkerDetector`, `SelectionDetector`, `OrcaAskDetector`)
- **After**: One pure module with three plain detector functions in a list, no class hierarchy; `pending_ask` rule right after `waiting_signal` (classify.py:346-356) and before `working`, waiting kind "a"; relay outside the sweep
- **Provenance tag**: `<!-- Source: Base (original, modified) — "ordered tuple of detector classes" replaced per Change #3 (V3 objection: no class hierarchy) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: Id format with alias map
- **Status**: Applied
- **Source**: Variant 1 Round 2 point 1 and Variant 3 Round 2 point 1 (debate-transcript.md)
- **Target**: Merged output, 1.3
- **Before**: Base had ids plus a join with `unjoined` fallback and no alias or resume rule
- **After**: Canonical ids, failed-join id `ask1:dispatch:<message_id>` state `unjoined`, retry each pass, alias on success, resume mapping through the timeout `tool_result` and `--resume <message_id>`, optional `[ask_id=...]` alias only, conflicting-payload alias refused, V2 hash dropped (stated), and the "no field shared by construction, the join is the bridge" statement
- **Provenance tag**: `<!-- Source: Base (original, modified) — id format plus alias map per Change #4 (V1 Round 2 point 1, V3 Round 2 point 1; V2 hash dropped) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 5: Marker rule and settlement
- **Status**: Applied
- **Source**: Variant 1 Round 2 points 3 and 4, Variant 2 point 4, Variant 3 point 3
- **Target**: Merged output, 1.4
- **Before**: Base required `stop_reason: end_turn` and settled a `rec:` ask on any later human prompt
- **After**: Marker opening conditions (assistant record with uuid, fences, `>` lines, last text-bearing record, stable read in place of the 60 s age gate, `stop_reason` confirming only); styled forms as non-coverage; "worker moved on" row (15-minute report); positive-match settlement with "reply observed; no longer pending; never approved"; `closed_unanswered`; bare `continue` ambiguous; prefix list UNVERIFIED with step C1b run before the genuine answer; Bash `ask` settles only on a reply
- **Provenance tag**: `<!-- Source: Base (original, modified) — merged per Change #5 (V1 Round 2 points 3 and 4, V2 point 4, V3 point 3) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 6: Ledger, states and lock
- **Status**: Applied
- **Source**: Variant 1 Ledger paragraph, edited by Variant 3 Round 2 point 4 and INV-009
- **Target**: Merged output, 1.5
- **Before**: Ledger reused `ledger.locked` and held channel and time columns
- **After**: Sidecar ask lock (not the fixed run-ledger lock name, ledger.py:443), `write_atomic` reuse, delivery and resolution state sets, minimal fields, one locked transition to `relaying`, expired `relaying` becomes `uncertain`, drop list stated
- **Provenance tag**: `<!-- Source: Base (original, modified) — ledger edited per Change #6 (V3 Round 2 point 4, INV-009) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: Channel suppression with receipt, claimed sessions
- **Status**: Applied
- **Source**: Orchestrator settlement of INV-001 (debate-transcript.md), Variant 1 section 3 claimed-session text
- **Target**: Merged output, 1.6 and 1.7
- **Before**: S5 suppressed the whole session while a Dispatch question was open
- **After**: Suppression per ask and only with a durable receipt; `unjoined` expires after 10 minutes; C4 lost-push case; claimed sessions bound through `worker-start` (refs/claim.md:125); launch-prompt lines 31 and 64 gain the marker; a test pins the marker in the contract and the rendered prompt; both edits need the owner's go
- **Provenance tag**: `<!-- Source: Base (original, modified) — S5 suppression now needs a receipt, per Change #7 (INV-001) -->` and `<!-- Source: Base (original, modified) — per Change #7 (decision 3) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: Delivery limits
- **Status**: Applied
- **Source**: Variant 1 section 3 merged with Round 2
- **Target**: Merged output, section 2
- **Before**: Push 5, poll 10 with 1.5 + 2 + 0.5 + 0.5 arithmetic
- **After**: Clock start; acceptance 10 on both channels; push target 5 to 6; degraded 15; stale-scan indicator at 10; pilot rule (15 and 20, declared before C1); poll sum 5 + 2 + 3 = 10 with zero margin, stable-read rule replacing the age gate, jitter excluded; targets not guarantees; "delivered" defined as an owner-visible `[ASK-RELAY] <id>` line
- **Provenance tag**: `<!-- Source: Base (original, modified) — Variant 1 section 3 merged with Round 2 per Change #8 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅
- **Note**: The plan says the pilot declares "15 and 20". Variant 1 Round 2 says "every limit moves up 5 (to 15 and 20)", so I wrote it as acceptance 10 to 15 and degraded 15 to 20. The plan does not spell out the mapping, so this reading is mine.

### Change 9: Pending-selection detection
- **Status**: Applied
- **Source**: Variant 1 section 4 plus Variant 2 plus Variant 3
- **Target**: Merged output, section 3
- **Before**: Tail-only read, "could not determine" when `tail_complete` was false, orphaned state with a 30-minute rule
- **After**: uuid filter, candidate and pending rule, relay content, error or cancel is cancellation, no age cutoff (94 minutes), superseded reported once and stays open, orphaned dropped, 256 KiB first read plus up to 8 backward chunks (2 MiB) carrying raw bytes, 90 s budget, "ask coverage unknown: <reason>", 298 KB records, one ask with an ordered array, fixtures, poll-only
- **Provenance tag**: `<!-- Source: Base (original, modified) — Variant 1 section 4 plus Variant 2 and Variant 3, merged per Change #9 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 10: The re-arming job
- **Status**: Applied
- **Source**: Variant 1 section 5, edited
- **Target**: Merged output, section 4 (4.1 to 4.6)
- **Before**: `--extra-agent-args="--model <sonnet tier id>"`, `--workspace <coordinator worktree selector>`, no precheck exit contract, no health surface, no relay verb
- **After**: Choice and rejects; the command exactly as in the plan (executable `orca`); precheck exit contract (INV-004); relay verb and the unbound-sender caveat (INV-002); card-comment health surface and M2 acceptance (INV-003); `superclaude asks install-net` after the owner's go
- **Provenance tag**: `<!-- Source: Base (original, modified) — Variant 1 section 5 edited per Change #10 (INV-004), with V3 health surface per Change #10 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 11: INV-003 six gates
- **Status**: Applied
- **Source**: Orchestrator settlement of INV-003 and Variant 3 Round 2.5b
- **Target**: Merged output, 5.5 (sub-heading "INV-003 gates")
- **Before**: Not present
- **After**: Six-row gate table with check, pass, fail and status; gate 6 UNADDRESSED; the decision 2 coverage limits (unmarked prose, an unbound permission prompt, `ExitPlanMode`)
- **Provenance tag**: `<!-- Source: Base (original, modified) — table built per Changes #10, #11 and #12 from invariant-probe.md and Round 2.5b -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅
- **Note**: The plan says "4.4 or 5.5". I placed the table in 5.5 and cross-referenced it from 4.4. I added a sub-heading level (####) under 5.5; the plan's section list stops at 5.5, so this is a small structural addition.

### Change 12: Paid suite
- **Status**: Applied
- **Source**: Variant 1 section 6 table, Variant 2 numbers, Variant 3 reserve
- **Target**: Merged output, section 5 (5.1 to 5.5)
- **Before**: Cases C1 to C6 at about 70 calls each, 420 plus 140 retries, stop at 22 USD or 560 requests
- **After**: Harness; cases C0 to C6 with pass and fail columns; 490 planned plus 110 spare, cap 600 with at most 2 retries; models; admission ceiling 22 USD with in-flight reserve and cap 25; stop rules (opus, unresolved model id, unknown cost, two failed cases, 540 admission stop); six passes required
- **Provenance tag**: `<!-- Source: Base (original, modified) — Variant 1 section 6 table, Variant 2 numbers, Variant 3 reserve, per Change #12 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅
- **Note**: The per-case Pass and Fail wording of C0, C1 (C1b part), C3 (contract-quoting part), C5 and C6 (crash and concurrency fixture) is composed from the plan's one-line descriptions plus the V1 and V3 tables. The plan gives the setups for these cases, but the exact pass and fail sentences are my wording, not quoted from it.

### Change 13: Residual UNVERIFIED list and owner decisions
- **Status**: Applied
- **Source**: Variant 1 section 7, Variant 2 section 8, Variant 3 section 7, invariant table
- **Target**: Merged output, sections 6 and 7
- **Before**: Base section 7 held eight risks; no owner-decision list
- **After**: UNVERIFIED list and "settled with evidence" list as the plan states; five remaining owner decisions
- **Provenance tag**: `<!-- Source: Base (original, modified) — new section per Change #13 -->` (two tags)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 14: Provenance and merge hygiene
- **Status**: Applied
- **Source**: Template Section 6
- **Target**: Whole merged output
- **Before**: Base had no tags
- **After**: Header (Provenance, Base, Merge date) and a `<!-- Source: ... -->` tag on every section and block. The status line reads "partial: INV-002 and INV-003 are not closed", as the task requested. The plan's own wording is "not closed"; the task wording was used.
- **Provenance tag**: header comments at lines 1 to 3
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ✅ Title is H1; sections 0 to 7 are H2; subsections 1.1 to 1.7, 4.1 to 4.6 and 5.1 to 5.5 are H3; "INV-003 gates" is H4 under 5.5. No level is skipped.
- Section ordering: ✅ 0 Preface, 1 Mechanism and ask id, 2 Delivery limit, 3 Pending-selection detection, 4 The re-arming job, 5 The paid suite, 6 Residual UNVERIFIED, 7 Owner decisions. This is the plan's order and numbering.
- Document flow: ✅ Each item names the decision it serves. Section 5 depends on 1 to 4, and sections 6 and 7 close the record.

### Internal References
- Total references: 14 (to 1.4, 1.6, 1.7, 2, 3, 4.2, 4.3, 4.4, 5.3, 5.4, 5.5, 6, C0, C1b)
- Resolved: 14
- Broken: 0

### Contradiction Re-Scan
Checked against the plan's "facts you must not contradict" list.
- New contradictions introduced: 0
- Details:
  - `skipped_precheck`, default `--precheck-timeout` 60 s, `--extra-agent-args` fresh-only: stated as in the plan (4.2).
  - `orca automations list --json` empty: stated (4.1, 0).
  - `ask` timeout leaves the question pending and `--resume <message_id>`: stated (1.3).
  - `send` needs `run:<id>` or `dispatch:<id>`, `--type escalation` valid: stated (4.4).
  - `orca worktree set --comment`: stated (4.5).
  - refs/claim.md:125 `worker-start`: stated (1.1, 1.7).
  - probes.py 107, 169, 873, 952, 985 (985 only implied; not cited), classify.py 346-356 and `waiting_signal`, ledger.py 437, 443 and 463, WORKER-CONTRACT lines, worker-stop-guard lines 29, 239 and 245, launch-prompt lines 31 and 64, `grep DECISION NEEDED` finding nothing, `cap_reached` absent: all match the plan.
  - `read_tab_map` (probes.py:985) is in the plan's facts list but is not cited in the merged output. That is an omission, not a contradiction.
  - Executable is `orca` everywhere; `orca-ide` appears only as a rejected name in section 6.
  - No `src/superclaude` path is written as something an installed primitive reads. All such paths are decision-record citations.
  - The plan itself has a small tension: Change 11 says INV-003 has "six gates" and calls gate 6 UNADDRESSED, while the INV table settles INV-003 as UNADDRESSED overall. I kept both, so gates 1 to 5 are labelled UNVERIFIED and gate 6 UNADDRESSED. This is consistent but it is my labelling of gates 1 to 5.

## Summary
- Total changes planned: 14
- Successfully applied: 14
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
- Judgement calls to review: the "15 and 20" mapping (Change 8), the placement of the six-gate table in 5.5 with an H4 (Change 11), and the Pass and Fail wording of some cases (Change 12). None of them adds a fact beyond the plan.
