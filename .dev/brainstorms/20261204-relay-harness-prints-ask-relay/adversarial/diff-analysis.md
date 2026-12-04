# Diff Analysis: spec Comparison (issue 1142, relay harness prints the line)

Blind mode: variants are named A, B and C in input order. A = architect lens, B = refactorer lens, C = qa lens (variant files `variant-1-*`, `variant-2-*`, `variant-3-*`; anonymized copies in `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, checked: zero model names).

## Metadata
- Generated: 2026-12-04T09:45:00Z
- Variants compared: 3
- Total differences found: 31 (diff points debated: 4 + 11 + 4 + 5 = 24; 10 unique contributions are not debated points)
- Categories: structural (4), content (11), contradictions (4), unique (10), shared assumptions (5)

## Verified facts added by the orchestrator (read from disk before the debate)

These close claims all three variants marked UNVERIFIED. Source: `.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/` (attempt-3 coordinator transcript `transcripts/c4482e41-...jsonl`, and `results.md`).

- **F-1 (shape of a relay in the coordinator transcript).** The `check` tool result is a JSON string with `deliveryId` (`delivery_...`) and a `messages` array. Each message has `id` (`msg_...`), `run_id`, `subject` ("Ask relay"), `type` ("status") and `body`, whose first line is `[ASK-RELAY] <ask id>`, then `Kind: ... Handle: ... First seen: ...`, a blank line and the question. The body is a JSON-escaped string (`\n` as the two characters backslash-n) inside the tool result content. So a per-message id exists, and an exact first-line parser is feasible.
- **F-2 (arrival evidence in the last run).** `results.md` records mailbox arrival for all five failing cases in attempt 3: C1 329.552 s, C2 217.215 s, C4 61.413 s, C5 415.474 s, C6 325.62 s. All are under the 600 s limit. In earlier attempts some arrivals were None (`run-1.log` C1; `attempt-2/run-2.log` C4, where the ask id also did not match the worker), so arrival was not always recorded.
- **F-3 (what the model did).** The coordinator printed no assistant text for the relay in any attempt. The body shows in tool results and in thinking blocks only (`results.md`, "Cause of the remaining five FAILs").
- **F-4 (title).** Not settled by evidence on disk: `tests/sweep/fixtures/captured-worker-show-1.json:169` shows a title of the form `<name> · Claude Code`; no capture ties it to `terminal create --title`. All three variants keep this UNVERIFIED, and it stays so.

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Organization of requirements | Grouped by landable unit (U1, U2, U3), R1 to R17 | One flat list R1 to R11, plus a dead-code table and a work-split table | Source-key table first, then R1 to R8 by theme, then a per-case table | Medium |
| S-002 | Size and density | About 240 lines, readable prose and file:line cites | About 160 lines, dense, tables | About 166 lines, very dense; paths replaced by a key (H, T, P...) that a reader must look up | Medium |
| S-003 | Tables that only one variant has | Work split table | Dead code and text table with a fate per item | Per-case table C0 to C6 (what it proves, false pass, false fail, free guard) | Low |
| S-004 | Unverified-claims section | Five numbered claims (U-1 to U-5) | Five (V1 to V5) | Four bullets inside "Risks, exclusions and unverified claims" | Low |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity |
|---|-------|--------------------|--------------------|--------------------|----------|
| C-001 | Design of the relay witness reader | New `timing.relay_messages(path)` returning time, ask id, message id and body per tool-result message; `mailbox_arrival` becomes a thin wrapper (R1) | Keep `mailbox_arrival`, tighten its needle to the exact line plus an id boundary (R1); new `mailbox_text` for C2 (R4) | One pure reader that validates a successful check result, exact subject, type `status` and exact first line, with transport identity and first-seen time (R1) | Medium |
| C-002 | Pass rule | First message time minus ask time at most `DELIVERY_LIMIT_S`, plus ledger `delivered` with a receipt (R2) | Arrival within the limit, ledger `delivered` with a receipt, and no `duplicate_possible` flag (R2) | `0 <= seconds <= 600` with boundary fixtures (600 passes, 600.x fails, negative fails), plus received body AND ledger row both required (R2, R4) | Medium |
| C-003 | Coordinator brief | Drop the copy-first-line rule AND the `[PUSH-SEEN]` rule; keep loop, 600000 ms timeout, `--ack` (R7); measure push from the first tool result holding the worker's question (R6) | Keep the loop, timeout, `--ack` AND the `[PUSH-SEEN]` line (C4 needs it); drop only the print procedure (R6) | Keep the check and ack loop, remove the exact-echo demand; measure C4's push from the received question message, not a printed line (R3) | Medium |
| C-004 | Dead code and failure diagnostics | Keep the coordinator text tail in the failure message (R2); no list of deletions | Delete tail capture, `TAIL_LINES`, `relay_lines`, `delivery_seconds`, `relay_count`, `suggestion_relayed`, `relay_text`, the `[ASK-RELAY]` ready-signal, the C4 90 s duplicate-print sleep; keep `GRACE_S` (R3, R7, section 3) | Keep unrelated assistant-text helpers "if still used"; no deletion list | Medium |
| C-005 | Title prefix | `paid-test:<run id>:<name>`, matched by a regex that carries the Run id (`paid-test:pending:<name>` before the Run exists) | `paid-test:` plain prefix, `startswith` | `[IC-PAID] ` exact, case-sensitive, followed by a suite token and role | Medium |
| C-006 | Shape of the sweep skip | Matching rows move from `asks` to a new JSON key `test_asks`; report prints "Asks from paid-test sessions not listed: N"; no `terminal_ask` row | Row stays in `asks` with `"test_session": true`; left out of the person-facing ask lines and count; listed once under "test sessions" | Excluded from actionable ask reporting and relay input; session row and raw evidence kept with an explicit exclusion reason | High |
| C-007 | Gate before the title unit | R10 saves `worker-list` and `worker-show` of the C4 worker during the U1 rerun; stop U3 if the title does not start with the `--title` text | Show one live case of a paid-test ask reaching a person, and read a live title; if the gate fails U3 stops | Capture a title-bearing field from the existing `worktree ps` read for non-Dispatch sessions; if absent the title unit is blocked | Medium |
| C-008 | Finding and guarding the marker-less skills | Scan test with a phrase regex over skills and commands; each hit file must contain `DECISION NEEDED:` or `AskUserQuestion` anywhere, or sit in an `EXEMPT` map with a reason; seed list of 7 files named | One search regex (11 lines in 7 files across `src/superclaude`), each hit sorted into case a, b or c; sorted list goes in the PR body; guard test pins only the case-c files and their marker sentence | Branch-level audit of every entry point and delegated template; tests check the instruction adjacent to each pause branch, with mutation fixtures; initial sites `sc-brainstorm-protocol/SKILL.md:130-135` and `sc-auggie-review-protocol/SKILL.md:341-350` | Medium |
| C-009 | C3 (no relay for a suggestion or a quote) | Move `suggestion_relayed` to the new message reader (R5) | Delete the `suggestion_relayed` assertion; the ledger assertion already proves it (R5) | Keep a negative check on received bodies, add a positive control in the same sweep so an empty sweep cannot pass vacuously | Low |
| C-010 | Paid reruns and cost | U1: one full C0 to C6 run (about 10 USD); U3: C0, C1, C4 | U1: one full C0 to C6 run (about 10 USD); U2, U3: none (title read happens in the U1 rerun) | After the relay unit a full C0 to C6 rerun; after the title unit another full C0 to C6 rerun | Medium |
| C-011 | Wording of the claim the suite makes | Docstrings state the coordinator's-mailbox claim and name WORKER-CONTRACT lines 131 and 141 as the untested leg; a free test pins two phrases | Full replacement text for the module docstring (quoted); also reword the C5 comments and the `mailbox_arrival` docstring | One sentence for suite description and evidence: the real relay path delivers the exact body to the coordinator-side mailbox, the harness prints it, presentation to the owner is not verified | Low |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | Is title filtering of non-Dispatch (transcript-only) sessions needed? | No. Harness sessions run with an isolated `HOME`, and the sweep reads only `Path.home()/.claude/projects` (`probes.py:2066-2069`), so only Orca Dispatch rows of the throwaway Run can leak. Only Dispatch rows are skipped. | Same reasoning, held as "suggests", gated by V1 (no proof a test ask ever reached a person). Only the `worker-show` title is used. | Yes. "Filtering only Dispatch rows would miss the suite's main no-Dispatch cases" (C1, C2, C3, C6). The unit needs a non-Dispatch title source and is blocked without one. | High |
| X-002 | Should the relay (`own_project_asks`) also drop title-matched rows? | The relay keeps test rows whose title Run id equals its own Run (R16, edits `relay.py`); a plain prefix skip would hide the suite's own C4 ask from itself | The relay is NOT changed; the skip applies to the person-facing view only, because a relay skip would block C4 | Matching rows leave "relay input" too, and the suite re-admits its own through a harness-only inclusion token bound to the scratch root and isolated HOME, passed to every sweep invocation | High |
| X-003 | What proves "relayed once" | Count distinct message ids per ask; if the check output carries no id, fall back to the ledger (one successful send) | The ledger alone: row `delivered`, `receipt` and `delivered_at` unchanged across a later pass, no `duplicate_possible`; counting inbox arrivals would overcount because a batch replays until `--ack` | Count distinct transport message identities; replay counts once; a missing identity is "unverified evidence, never a pass"; do not dedupe by ask id | Medium |
| X-004 | Does WORKER-CONTRACT.md change in the relay unit? | No change in U1 (docstring pins only); one contract sentence is added later, in U3 (R17) | No change at all; "No carve-out goes into WORKER-CONTRACT.md" | Add a paid-test scope clarification near S14 (D2); keep line 131 and 141 as they are | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | Run id inside the title (`paid-test:<run id>:`), so another Run's title or a person-typed prefix cannot hide an ask | High |
| U-002 | A | R10: save the C4 worker's `worker-list` and `worker-show` replies in the U1 rerun, which settles the title question with no extra paid run | High |
| U-003 | A | Keep synthetic traffic visible: skipped asks go to a separate key and a one-line count (research finding 3) | Medium |
| U-004 | B | Dead code and text table with a fate and a reason per item, including keeping `GRACE_S` (a passing case pays nothing for it) and deleting the C4 90 s sleep | High |
| U-005 | B | "Once" from the ledger with `store.py` references (`needs_relay`, `finish_relay`), including the `duplicate_possible` flag | Medium |
| U-006 | C | Per-case table C0 to C6: what a pass proves, false-pass risk, false-fail risk, free guard | High |
| U-007 | C | Fail-open rules: unknown, missing, conflicting or ambiguous titles keep the ask actionable; a worktree title never suppresses all sessions in it | High |
| U-008 | C | Exclusion must not turn an already pending ledger row into `reply_observed`; prove it with an existing pending row | High |
| U-009 | C | C0 hardening: tie the fresh-sender check to its own ask id, so the summary keys "relayed" and "skipped" on an empty or failing send cannot pass (`test_terminal_asks_real.py:177-186`) | Medium |
| U-010 | C | A stub test that makes `relay_pass` raise if C5 calls it, and a test that the observer works with the ticker disabled | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The relay message always reaches the coordinator transcript as a tool result, so it is a model-independent witness | All three pick the suite-side witness | If arrival is sometimes missing, the new rule fails cases for reasons other than the model. Evidence is mixed: arrival recorded in all five failing cases of the last attempt (F-2), None in two earlier attempts | UNSTATED, partly CONTRADICTED by F-2; promoted |
| A-002 | Printing the received body into the case evidence and pytest output satisfies the owner's choice that "the harness prints the line itself" | All three | If the owner meant a visible line for a person, a stdout print in a test run does not deliver it. The issue's own Done-when allows "the harness or relay script" | UNSTATED; promoted |
| A-003 | A model coordinator in the suite still has to run `check` and `--ack`; failing to do so is the right failure | All three | The suite still depends on the model's tool use, not its wording; stated by A and B, implicit in C | STATED |
| A-004 | The title given to `terminal create --title` is visible in Orca's `worker-show` title field | All three mark it UNVERIFIED | The whole title skip rests on it; F-4 does not settle it | STATED as UNVERIFIED; promoted |
| A-005 | Paid-test fake asks reach a person through the sweep or relay | The issue comment says so; A (U-3) and B (V1) mark the path UNVERIFIED; C builds on it | If the fake asks came from the C5 automation's real-HOME sessions (`harness.py:468-488`), a title skip on Dispatch rows does not cover them | UNSTATED in C, UNVERIFIED in A and B; promoted |

## Summary
- Total structural differences: 4
- Total content differences: 11
- Total contradictions: 4
- Total unique contributions: 10
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 1 in part)
- Highest-severity items: C-006, X-001, X-002 (High); unique U-001, U-002, U-004, U-006, U-007, U-008 (High value)
- Debate points for convergence: S (4) + C (11) + X (4) + A (5) = 24
