# Refactoring Plan: Merge into Base (Variant 1, opus:architect)

## Overview
- Base: `variant-1-opus-architect.md` (same directory).
- Incorporating strengths from: V2 (sonnet:analyzer, `variant-2-sonnet-analyzer.md`), V3 (haiku:backend, `variant-3-haiku-backend.md`), and the settled Round 2 and 2.5b text in `debate-transcript.md`.
- Output: `merged-output.md` (same directory) with these top-level sections, in this order and with these exact numbers:
  0. Preface: scope and the four fixed decisions, status line, one-paragraph "what changed from the three variants" (no more than 8 lines).
  1. Mechanism and ask id (include 1.1 build options table, 1.2 units, 1.3 id format and alias map, 1.4 marker rule and settlement, 1.5 ledger and states, 1.6 channel suppression, 1.7 claimed sessions).
  2. Delivery limit per channel.
  3. Pending-selection detection.
  4. The re-arming job and the command that creates it (4.1 choice and rejects, 4.2 command, 4.3 precheck exit contract, 4.4 relay verb and permission gates, 4.5 health surface, 4.6 who creates it and when).
  5. The paid suite (5.1 harness, 5.2 cases table with pass and fail columns, 5.3 budget and models, 5.4 stop rules, 5.5 invariant gates INV-001 to INV-014 table).
  6. Residual UNVERIFIED list.
  7. Owner decisions that remain.
  Plus provenance tags per Section 6 of the artifact templates.
- Planned changes: 14. Overall risk: Medium (no code is built; every statement is a decision text; gates not yet run are labelled UNVERIFIED).
- Facts the merge executor must NOT contradict (orchestrator-verified 2026-12-02): `orca automations create --help`: a non-zero precheck exit, error or timeout skips the run (`skipped_precheck`), default `--precheck-timeout` 60 s, `--extra-agent-args` only for fresh runs and cannot combine with `--reuse-session`, accepts only model, effort and a few safe options; `orca automations list --json` is empty today; `orca orchestration ask --help`: timeout leaves the question pending, `--resume <message_id>`; `orca orchestration send --help`: a sender in no Run must use `run:<id>` or `dispatch:<id>`, `--type escalation` valid; `orca worktree set --help`: `--comment <text>`; refs/claim.md:125: since issue 949 the coordinator starts a claimed work agent with `worker-start` (one Task, one Dispatch id); probes.py: `TRANSCRIPT_TAIL` 256 KiB at line 107, `Budget total_s=90.0` at line 169, `_tail_from_bytes` 873, `read_transcript_tail` 952, `read_tab_map` 985; classify.py `RULES` 346 with `waiting_signal` at 350; ledger.py `locked` 437 (fixed lock file name), `write_atomic` 463; WORKER-CONTRACT.md: WC-3 :55/:60, WC-14 :66, WC-16 :324, WC-17 :61, `check --wait ... --timeout-ms 300000` :120, S3 :140, S4 :141, S5 :142, S13 :150; worker-stop-guard.sh exits at line 29 and writes `pending_ask: "unknown"` (239) and `ask_message_id: null` (245); launch-prompt.md lines 31 and 64 have no marker; `grep DECISION NEEDED src tests` finds nothing; `cap_reached` is absent from `src/superclaude/cli/sweep`. The CLI executable is `orca`.
- Do not name any `src/superclaude/...` path as something an installed primitive must read; paths in this spec are decision-record citations only.

## Planned Changes

### Change 1: Root cause paragraph (from V2, section 1)
- **Source**: V2 section 1 (classify.py:227-249, probes.py:873-903, WORKER-CONTRACT.md :141 :142 :324 :66, launch-prompt.md).
- **Target**: Preface of merged output, as "Why the sweep misses these asks" (6 to 8 lines, with the three cited facts).
- **Rationale**: U-004 (High); no variant but V2 ties the loss to code.
- **Risk**: Low, additive.

### Change 2: Build options table (base 1, keep) with one edit
- **Source**: V1 section 1 table; edit option E reason to cite refs/claim.md:125 (V2's contrary claim is wrong, orchestrator-verified).
- **Target**: 1.1.
- **Risk**: Low.

### Change 3: Units and detector design (base 2, trimmed by V3)
- **Source**: V1 section 2 "Shape". Replace "ordered tuple of detector classes" with: one pure module with three plain detector functions (marker, selection, Bash `ask`), added to a list; no class hierarchy (V3 objection, INV drop list). Keep the new sweep rule `pending_ask` right after `waiting_signal` (classify.py:346-356 order) and waiting kind "a"; keep relay outside the sweep (read-only tests stay green).
- **Target**: 1.2.
- **Risk**: Medium (a new Rule placed before `working` so a working row cannot hide an ask, V3 point on RULES first-match).

### Change 4: Id format with alias map (base 2 plus Round 2 text)
- **Source**: V1 Round 2 point 1 and V3 Round 2 point 1 (debate-transcript.md).
- **Target**: 1.3. Canonical ids `ask1:<session_id>:tu:<tool_use.id>` and `ask1:<session_id>:rec:<assistant record uuid>#<n>`; failed join: `ask1:dispatch:<message_id>` state `unjoined`, retried on every pass, alias set on success; resume mapping message_id to ask1 via the timeout `tool_result` and the `--resume <message_id>` text of a later Bash `tool_use`; optional `[ask_id=...]` in the marker line is an alias only and never the id source; an alias reused for a conflicting payload (payload hash) is refused; V2's text hash is dropped and says so. State clearly that no field is shared between channels by construction and the join is the bridge.
- **Risk**: Medium.

### Change 5: Marker rule and settlement (merge V1 Round 2 points 3 and 4, V2 point 4, V3 point 3)
- **Target**: 1.4. Marker opens an ask when: line start `DECISION NEEDED:` in a text block of a `type: assistant` record that has a uuid, outside fenced code (an unbalanced fence is treated as "unknown, relay it" not "hidden") and outside lines starting with `>`; the record is the last assistant text-bearing record and no later assistant record of any kind precedes a human user record; the file read is stable (two reads of the same transcript inside one scan agree, using the sweep's existing stable-read helper), which replaces the 60-second age gate (INV-010 arithmetic, see Change 8); `stop_reason` is a confirming signal only. Styled forms (`**DECISION NEEDED:**`, list item, heading) are documented non-coverage, pinned by fixtures (INV-007). A later assistant record marks the row "worker moved on", keeps it open, reported at first sight and every 15 minutes (INV-013).
- Settlement: a later `type: user` record with a uuid whose content is not a `tool_result`, after the marker in the `parentUuid` chain, with no injected prefix; wording is always "reply observed; no longer pending; never approved" (approval stays with WC-17 `check-approval`, :61); unmatched stays open, re-reported every 15 minutes (S4 cadence :141); session end gives `closed_unanswered`, reported once; a bare `continue` or nudge is ambiguous and does not settle; the prefix list (`<system-reminder>`, `<command-`, `<local-command`, "Stop hook feedback", "[Request interrupted", "Caveat:") is UNVERIFIED and is captured live by step C1b, run BEFORE the genuine answer: an unrelated yes/no ask, a bare `continue` injected with `orca terminal send`, scan, assert pending, then a genuine answer, assert closure. A worker's own answer never settles. A Bash `orca orchestration ask` settles only on a `tool_result` that carries a reply; a timeout or error result settles nothing (X-008).
- **Rationale**: X-004, X-008, C-006, C-007, A-002, A-006, A-009; debate confidence 100%.
- **Risk**: High (wrong settlement hides an ask); mitigated by the safe default "stay open".

### Change 6: Ledger, states and lock (V1 section 2 Ledger edited by V3)
- **Source**: V1 Ledger paragraph; V3 Round 2 point 4 and INV-009.
- **Target**: 1.5. Location `$XDG_STATE_HOME/superclaude/asks.jsonl` (outside the repo); reuse `write_atomic`; lock: an ask-specific sidecar lock file, not `ledger.locked`'s fixed run-ledger lock name (ledger.py:443) because that name would be shared; delivery state `open|relaying|delivered|uncertain` and separate resolution `pending|reply_observed|cancelled|closed_unanswered`; minimal fields (canonical id, aliases, payload hash, source session/record/tool reference, source timestamp, last observation, delivery state/time/channel receipt, resolution evidence reference); one locked transition to `relaying` before sending; an expired `relaying` becomes `uncertain`, retried with the same id and reported "duplicate possible", never answered; dropped as too much: per-attempt history, event sourcing, orphan state.
- **Risk**: Medium.

### Change 7: Channel suppression with receipt (INV-001)
- **Target**: 1.6. S5 suppression applies per ask, only while a durable delivery receipt for its canonical id or alias exists; with no receipt the poll channel relays the ask; the join reconciliation window (`unjoined`) expires 10 minutes after first sight, which is the acceptance limit; C4 includes a lost-push case (an open `question` whose push never reached the coordinator: the poll relay must still deliver within the limit). Also 1.7: claimed sessions get the push channel through `worker-start` (refs/claim.md:125); an unconfirmed bind uses the poll limit; the `Waiting for approval` (launch-prompt.md:31) and `Waiting for the coordinator` (:64) lines gain a `DECISION NEEDED:` line; a test pins the marker in both the contract and the rendered launch prompt; both edits need the owner's go in chat.
- **Risk**: Medium.

### Change 8: Delivery limits (merge V1 section 3 with Round 2)
- **Target**: 2. Clock starts at the marker record timestamp, or the `tool_use` timestamp for a selection or a Bash ask. Acceptance 10 minutes on BOTH channels, independent of what the coordinator does; push target with an idle coordinator 5 to 6 minutes (up to 5 to return to `check --wait`, about 1 to write `[ASK-RELAY]`; V2's 2 is only a logged expected value); degraded bound 15 (one run failed or skipped); stale-scan indicator fires when the last complete scan is older than 10 minutes; pilot rule: if C0 measures automation start plus send over 3 minutes, both limits are declared as 15 and 20 BEFORE C1 to C6 start and are never relaxed after a failed case. Poll arithmetic: 5 (schedule) + 2 (precheck including the scan) + 3 (fresh session start and send, UNVERIFIED) = 10, zero margin, so the 60-second marker age gate of V1 is replaced by the stable-read rule (Change 5), otherwise the sum is 11 (INV-010); cron jitter is not included, so C0 and C5 must show the full path at 10 or the 15/20 declaration applies. State that these are acceptance targets, not guarantees. "Delivered" = an owner-visible `[ASK-RELAY] <id>` line containing the question on the verified owner-facing surface (V3); mailbox acceptance is not delivery.
- **Risk**: High (numbers unmeasured); labelled UNVERIFIED.

### Change 9: Pending-selection detection (V1 section 4 plus V2 plus V3)
- **Target**: 3. Read only `type: assistant` and `type: user` records that carry a uuid (`api-request-blob` copies have none); candidate: an assistant `tool_use` named `AskUserQuestion`; pending until a user `tool_result` with the same `tool_use_id` exists (parentUuid is a confirming check); relay the question text, every option label and description in array order and `multiSelect`; an error or cancel result is cancellation, not approval; no age cutoff (the real answer came 94 minutes later, 17:09:12Z to 18:43:55Z) and the 15-minute re-report; superseded (a later assistant record without a result) is reported once and stays open; orphaned is dropped; tail rule: the sweep's 256 KiB tail (probes.py:107) is the first read; if the candidate is not in view, read backward in 256 KiB chunks up to 8 (2 MiB), carrying raw bytes across chunk boundaries (a multi-byte character can straddle a boundary) and the partial first line, only for sessions whose first tail lacks the last assistant record, inside the 90 s sweep budget (probes.py:169); exhaustion or partial JSON yields "ask coverage unknown: <reason>", counted in the summary, never "no ask", never relayed as an ask, never clearing a ledger row. The real 21 MB transcript has single records of about 298 KB (fault-finder probe), so the tail alone can miss the ask. One AskUserQuestion with several questions is one ask holding an ordered array. Fixtures: large intervening blobs, a partial final JSON record, the 94-minute fixture instead of a paid wait. Selections are poll-only (no Orca message).
- **Risk**: Medium.

### Change 10: The re-arming job (V1 section 5 edited)
- **Target**: 4. Choice `orca automations create` (rejects: CronCreate dies with its session, Monitor is session-bound and expires at 30 minutes, an external runner adds a host dependency and has no entry to a Claude session). Command (placeholders in angle brackets; the executable is `orca`):
  `orca automations create --name ironclaude-ask-net --trigger "*/5 * * * *" --provider claude --workspace <observer workspace selector> --fresh-session --extra-agent-args="--model sonnet" --precheck "superclaude asks relay --check" --precheck-timeout 120 --prompt "<relay prompt>" --enabled --json`. The relay prompt tells the agent to run `superclaude asks relay --send`, report its output, and change nothing else (never answer, type into, restart or close a worker). `--fresh-session` because `--extra-agent-args` cannot combine with `--reuse-session`.
  4.3 precheck exit contract (INV-004): exit 0 on unrelayed ask OR coverage unknown OR scan failed OR lock contention; non-zero only on a complete successful scan that found nothing to relay; outer timeout 120 s versus the sweep budget 90 s, an internal watchdog at 110 s that returns 0, at most 2 s waiting for the ask lock; SIGKILL or host failure can bypass the wrapper, so skipped and error history (`orca automations runs --id <automation-id>`, `skipped_precheck`) and stale health are the signal, not a promise of fail-open; the precheck's PATH, cwd and environment are UNVERIFIED and checked by C0.
  4.4 relay verb and permission (INV-002): `orca orchestration send --to run:<validated run id> --type escalation --subject "Ask relay" --body "<[ASK-RELAY] id and question>" --json`; the automation agent is not a bound worker so the WC-3 `--to` guard (:61, :69) does not apply, UNVERIFIED; C0 runs this verb from the real fresh session under its existing permissions with no bypass and halts on any permission prompt; recipient receipt is separate from owner-visible output.
  4.5 health (INV-003, C-014): the model-free precheck wrapper writes `last complete scan <UTC>; stale after <UTC+10m>` to the observer workspace card with `orca worktree set --worktree <selector> --comment "<text>"` after each complete successful scan, including empty ones that skip the paid agent; never for a mere invocation, a partial scan or an error; coordinator start and wakes check the job exists and is enabled (`orca automations list --json`) and the scan age; a static comment raises no alarm when the job dies; M2 acceptance fails if stopping or deleting the job leaves no independently visible last-success and expiry evidence, or if a failed or partial scan refreshes the success time.
  4.6 who and when: a new idempotent command `superclaude asks install-net` (runs `orca automations list --json`, does nothing if `ironclaude-ask-net` exists, otherwise creates it); run by the coordinator only after the owner's go is recorded in chat. `orca automations list` is empty today.
- **Risk**: High (nothing in this chain has run).

### Change 11: INV-003 six gates with pass or fail checks
- **Target**: 4.4 or 5.5 table. Gate 1 precheck runs and exits per contract: C0 records the exit code and run history entry, pass = exit 0 with a pending ask present, fail = `skipped_precheck`; gate 2 fresh session starts: C0 start time, pass within 3 minutes; gate 3 send permitted: C0, pass = the send returns an id with no permission prompt; gate 4 recipient receives: the coordinator's mailbox shows the escalation; gate 5 owner-facing output: the relay line is visible on the verified surface, C5 with coordinator consumption disabled; gate 6 dead coordinator: no verified surface exists besides the passive card comment, so this gate is UNADDRESSED. Coverage limits of decision 2 stated: unmarked prose, an unbound permission prompt and an ExitPlanMode wait are not detected.
- **Risk**: High.

### Change 12: Paid suite (V1 section 6 table, V2 numbers, V3 reserve)
- **Target**: 5. Cases: C0 pilot (20 calls: real model ids behind `claude-gw-tier1b`, precheck PATH and cwd, automation start-plus-send time, the send verb and permission, counters, cost field availability), C1 (70, with C1b), C2 (100), C3 (50, typed unsent text via `orca terminal send --text` with no Enter stands in for a grey suggestion, plus a worker that quotes the contract), C4 (70, includes the lost-push case), C5 (90, coordinator consumption disabled or occupied), C6 (90, two simultaneous asks plus a crash and concurrency fixture), each with pass and fail evidence from V1's table plus V3's visible-delivery condition. Total 490 planned, 110 spare, hard cap 600 calls including at most 2 retries (retries only for infrastructure failure and only if the spare covers that case's cap; two big retries may not fit, which is accepted). Models: Haiku workers; Sonnet for the C2 worker, the coordinator and the automation agent; no Opus. Money: admission ceiling 22 USD with an in-flight reserve (admit a case only if spent + expected cost + in-flight reserve is at most 22), absolute cap 25. Stop rules: any `message.model` containing `opus`; a model id the pilot cannot resolve; `hasUnknownModelCost` true (fail closed; the suite may then not start and that is reported as a blocker); two failed cases; call counters (`api-request` records and assistant records) take the higher, stop admitting at 540; the 6 passes are required, skipped or stopped cases are not passes. The suite runs `superclaude asks relay --send` itself every 5 minutes as a stand-in only for cases that do not test the job; C0, C4 and C5 use the real automation (creating it in a throwaway workspace is an owner-gated action).
- **Risk**: Medium.

### Change 13: Residual UNVERIFIED list and owner decisions (new; from V1 section 7, V2 section 8, V3 section 7, INV table)
- **Target**: 6 and 7. UNVERIFIED: precheck shell, cwd and PATH; automation start time and cron jitter; permission of the unbound agent to send; owner-visible surface and the dead-coordinator path; injected user-record prefix list and unprefixed nudges; one assistant record per content block; `end_turn` for text turns; gateway alias in `message.model` and unknown cost for an alias; automation overlap and a closed Orca app; compaction effect on transcripts; the issue 950 design (not on integration); whether `orca-ide` and `orca` differ in behaviour; call counter uniqueness. Settled with evidence: record shape of a pending AskUserQuestion; no `draft` for Claude terminals (12 of 12); cost fields in transcripts. Owner decisions remaining: contract edit and launch-prompt marker (go in chat); running `install-net`; choice of the owner-visible surface for relays and the dead-coordinator alarm; confirming the 10-minute acceptance or the 15/20 alternative after C0; accept that unmarked questions are out of coverage (decision 2).
- **Risk**: Low.

### Change 14: Provenance and merge hygiene
- Tag each section with `<!-- Source: ... -->` per template Section 6; keep the status line "partial: INV-002 and INV-003 not closed".

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|----------------------------|
| C-001 | V2 hash id, V3 allocated occurrence UUID | Both advocates withdrew; a worker cannot know its tool_use id; a helper does not exist and person-started sessions never run it |
| C-008 | V3 no precheck | A paid session every 5 minutes (288 per day) for no reason; V3 withdrew |
| C-006 | V2 settle on any later assistant record | Wake prompts, nudges and Stop-hook blocks produce assistant records; V2 withdrew |
| C-006 | V3 "correlated owner response" | No mechanism exists for a no-Dispatch session; V3 conceded |
| C-003 | V2 20-minute safety-net bound | Equals two missed runs; replaced by a degraded 15 plus a stale-scan indicator |
| X-012 | `orca-ide` | The repo and the contract use `orca`; both exist on PATH |
| C-010 | V3 class-free store without detectors module | V1's pure module keeps the sweep read-only |
| S-003 | V2 section order (root cause first) | Only the root-cause paragraph moves into the preface (Change 1) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 5 | High | An ask marked answered too early | Keep default "stay open"; remove the offending rule only |
| 8 | High | Wrong limits promised | Declare 15 and 20 before the suite |
| 10 | High | Safety net never fires silently | Health indicator and run history |
| 11 | High | Claim "every ask reaches the owner" unsupported | Keep INV-002 and INV-003 UNADDRESSED |
| others | Low to Medium | Additive text | Remove the inserted subsection |

## Review Status
- [x] Auto-approved (default; not interactive)
- Approved by: auto
- Approval timestamp: 2026-12-02T20:20:00Z
