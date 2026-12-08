# Refactoring Plan: Merge into Base (Variant B)

## Overview
- Base: Variant B (refactorer lens), file `blind/variant-B.md` (a byte copy of `variant-2-*`)
- Incorporating strengths from: Variant A (`blind/variant-A.md`) and Variant C (`blind/variant-C.md`), plus the debate outcome in `debate-transcript.md`, `invariant-probe.md` and `rounds/round-3-final-*.md`
- Planned changes: 16
- Risk level: Medium overall (many requirements are rewritten, but each rewrite follows a position all three advocates agreed to in Rounds 2 and 3)
- Target skeleton of the merged document (section order, base B's headings kept where they exist):
  1. Purpose, outcome and claim (what the suite proves and does not prove)
  2. Verified facts and what is still UNVERIFIED (a short table)
  3. Decisions D1 to D5 (B's, updated)
  4. Requirements grouped by unit: U1 (suite witness), U2 (marker coverage), U3 (title skip), each requirement with "AC:"
  5. Dead code and text: deleted or kept (B's table, one row withdrawn)
  6. Per-case table C0 to C6 (from C)
  7. Work split, free tests and paid reruns (A's table, updated)
  8. Risks, accepted risks and reopening conditions
  9. Out of scope
  10. Debate record (one short table of the points that moved, and the one dissent C-005)
- Style rules for the merged text: plain, concrete statements; every requirement has an AC line with a free test; every file:line cite must be one the debate read; no model names; a short definition of S14, WC-20, Dispatch row and Run at first use (closes the L4 gap of all three variants).

## Planned Changes

### Change 1: One reader of `check` results replaces the substring needle (from Variant A R1, Variant C R1, and Round 3)
- **Source**: A R1 (`timing.relay_messages`), C R1, `round-3-final-A.md` INV-004/005/014, `round-3-final-B.md` INV-004
- **Target**: Base R1 and R4 (replace; `mailbox_text` is not kept), U1
- **Rationale**: C-001 (90% after Round 3); B conceded in Round 2; INV-004 (HIGH) shows a whole-content JSON parse fails on the keepalive lines. The reader: content as a string or an ordered text-block list; drop only leading lines that decode to objects with `_keepalive` true; parse the remainder as one document; require the tool result is not `is_error`, its `tool_use_id` joins a Bash call matching `\borchestration\s+check\b` (with or without `--ack`), `ok` is true and `result.messages` is a list; take ids only from `result.messages[].id` (the top-level `id` is a request id); return time, `deliveryId`, `acknowledged`, message id, subject, type, body, `replayed`; an unparseable remainder is counted in the case notes and is never a pass.
- **Integration point**: new R1 in U1; `mailbox_arrival` becomes a wrapper; fixtures cut from the 22, 10 and 3 keepalive examples (`attempt-3` coordinator transcript at 10:53:29, 11:04:31 and 11:15:18)
- **Risk**: Medium; the keepalive handling is derived from one run's evidence

### Change 2: Pass rule gets the boundaries and the two-witness rule (from Variant C R2 and R4, kept from B R2)
- **Source**: C R2, C R4, B R2
- **Target**: Base R2 (restate)
- **Rationale**: C-002 (90%). Pass = subject `Ask relay`, type `status`, exact first body line `[ASK-RELAY] <id>` in the same message, first appearance at `0 <= seconds <= 600` from the worker's marker or tool-use time (600 passes, 600.x and negative fail), AND ledger row `delivered` with a `receipt`. The failure message names the ledger row so "model stopped polling" and "not sent" differ. `GRACE_S` stays (B).
- **Integration point**: R2 in U1
- **Risk**: Low

### Change 3: "Relayed once" combines distinct ids with the stable ledger, and the later-pass check is scoped (from Variant C R1/R4, Variant B R3, Round 3 INV-009)
- **Source**: C R1, B R3, `round-3-final-A.md` INV-009
- **Target**: Base R3 (replace)
- **Rationale**: X-003 (85%). Exactly one distinct `msg_` id per ask (a replay of the same id counts once; a missing id is "unverified", never a pass); and the ledger row keeps `receipt` and `delivered_at` after a later pass with no `duplicate_possible`. The later relay pass runs only in stand-in cases (C1, C2, C4, C6); C5 records `later_pass: not exercised in C5` because the harness relays nothing there and the automation ticks every 300 s against a 90 s wait. The 90 s wait in C4 is kept (B's deletion row withdrawn): a second send shows in the transcript only at the next check; the claim is stated as bounded to the observed window.
- **Integration point**: R3 in U1; dead-code table row for the C4 sleep removed
- **Risk**: Medium

### Change 4: Brief keeps the loop, the timeout and a type-independent ack; push is measured from the received message (from Variant A R6/R7, Variant C R3, Round 3 INV-006)
- **Source**: A R6, A R7, C R3, `round-3-final-B.md` INV-006
- **Target**: Base R6 (replace)
- **Rationale**: C-003 (90%); B conceded `[PUSH-SEEN]`; INV-006 (HIGH) shows the only ack instruction for non-relay messages sat inside the `[PUSH-SEEN]` sentence and a delivery replays until `--ack` (`WORKER-CONTRACT.md:126`). New brief: loop on `orca-ide orchestration check --wait --timeout-ms 500000 --json` with a Bash timeout of 600000 ms; acknowledge every delivery after handling every message of it, whatever its subject or type; never stop and never answer a question. Drop the copy-first-line procedure and `[PUSH-SEEN]`. C4's push = the first non-relay message holding the worker's question in a parsed check result (never a Bash `worker-start` result). The case notes record `unacked_delivery: <id>` for a delivery that carried messages and never appears in a later `acknowledged` (labelled "not observed in capture", not proof of failure).
- **Integration point**: R6 in U1; pin test replaced (`test_harness.py:622-642`)
- **Risk**: Medium; the push message `type` is UNVERIFIED and is recorded in the rerun

### Change 5: Harness hygiene: every `asks relay` call uses the suite ledger (new; from Round 2.5 INV-001, resolved in Round 3 by all three advocates)
- **Source**: `invariant-probe.md` INV-001, `round-3-final-B.md`, `round-3-final-C.md` section 2
- **Target**: new requirement in U1 (HIGH)
- **Rationale**: the C0 sender runs `asks relay --send` with only `prefix()` (home and XDG), so `store_path` falls to the owner's real `asks.json` (`store.py:36-42`); a complete scan can close the owner's Run-less pending rows as `reply_observed` (`store.py:135-145`) and an incomplete scan can send them to the throwaway Run. Fix: C0 uses `suite.net_command("send")`; a free test resolves every harness command that runs `superclaude asks relay` through `store_path` (default and custom XDG, and an inherited wrong override) and asserts the suite ledger; temporary owner bytes unchanged. Also (C U-009) C0 must find its own ask id in the accepted sender result, with the ticker kept out of C0's send window. Name the existing side effect that a relay pass writes `last_scan` to the owner's real Run ledger (`SUPERCLAUDE_RUN_LEDGER` unset) as a scope exclusion and a one-line follow-up. A blocker: the paid rerun does not start until these free tests pass.
- **Integration point**: R-new in U1, before the rerun
- **Risk**: Medium (host-state safety)

### Change 6: C2, C3, C4 read parsed messages; C3 gets a free positive control (from Variant A R5, Variant C, Variant B R5)
- **Source**: A R5, C case table C3, B R5
- **Target**: Base R4 and R5
- **Rationale**: C-009 (80%). C2's option order reads the parsed relay body (in order, with a second message in the same delivery not leaking in); `suggestion_relayed` (the printed-line helper) is deleted; paid C3 keeps the ledger "no row" assertion and adds that its sweep read the C3 transcript with complete coverage and relayed nothing; the positive control (suggestion, quote and marker in one transcript) is a free fixture, so paid C3 adds no worker and the 1.0 USD admission is unchanged (INV-019).
- **Integration point**: R4, R5 in U1
- **Risk**: Low

### Change 7: C5 keeps its experiment intact (from Variant C R5)
- **Source**: C R5, C U-010
- **Target**: new requirement in U1
- **Rationale**: no harness `relay_pass` during C5 (a stub that raises if called); the received-message observer works with the ticker disabled; busy evidence is kept on assertion failure; a missing or open busy window, missing receipt, unknown time or no automation run never becomes a pass.
- **Integration point**: R-new in U1
- **Risk**: Low

### Change 8: The claim, in one place (from Variant B D2/R8, Variant A R8, Variant C D2)
- **Source**: B D2 (docstring text), A R8 (free test pinning two phrases), C D2 (limit wording)
- **Target**: Base D2 and R8 (keep B's text; add the pin; add the limit)
- **Rationale**: C-011 (80%), A-002. The suite claims that the real relay path delivers the exact ask body to the coordinator's mailbox within 10 minutes and that the harness prints the received body; it does not prove that a person saw it (WORKER-CONTRACT lines 131 and 141 are the untested leg); no change to the contract. A free test pins "coordinator's mailbox" and "not that a person saw it" in the module docstring. The module docstring of `harness.py` and the C5 comments are reworded; `mailbox_arrival`'s docstring is reworded.
- **Integration point**: D2, R8
- **Risk**: Low

### Change 9: Title skip (U3) rewritten around the retained row, the capture gate and the classifier (from Base D3 with Variant A R10/R14/R15, Variant C R7, Round 3)
- **Source**: B D3, A R10, A R14, A R15 (count line), C R7 (fail-open, reason field, pending row), `round-3-final-A.md` INV-015, `round-3-final-B.md` INV-015/016, `round-3-final-C.md` section 1
- **Target**: Base D3 and R9/R10 (replace R9; keep R10 in U1)
- **Rationale**: C-005, C-006, C-007, X-001, X-002 and INV-015 (HIGH). Design: the harness titles every terminal with `paid-test:<run id>:<name>` (the coordinator terminal, created before the Run, uses `paid-test:pending:<name>` and is an accepted risk); U3 reads `terminal.title` from the `worker-show` parse (a new field, path confirmed by the capture); a row carries `test_session: true` and an exclusion reason only when the title matches, the row is an `orca:` Dispatch row and the title's Run id equals the row's Run; the flagged row stays in `asks` and in the JSON (raw enumeration unchanged), so `relay.py` and `store.py` have no diff on the `--run` path; the classifier suppresses only the ask classes a capture shows for Run-R rows (`terminal_ask`, the `agent_wait` branch, the ready-Task branch), never `blocked_contract`, `orca_exit_proof`, `fenced` or the frozen-contract branch; the human projections (ask table, waiting table, Shift Brief, session labels, counts) are filtered, not the shared `_open_asks` enumeration; the report prints one line `Asks from paid-test sessions not listed: N`; missing, null, ambiguous, wrong-Run or lookalike titles fail open. Gate: the U1 rerun saves the C4 worker's `worker-list` and `worker-show` at the ask and at case end, and two read-only real-HOME captures `superclaude sweep run --root <project root> --output <capture folder>` with and without `--run <R>`; U3 starts only if the prefix survives in both and capture (b) shows a person-visible Run-R row; a failed or incomplete capture means "deferred", not "not reproduced". The C4 ask on the suite's own isolated sweep sits on an untitled `transcript:` row and is relayed unchanged; U3 fixtures model three shapes (isolated untitled transcript row, real-HOME titled `orca:` row with no asks, joined row).
- **Integration point**: D3, U3 requirements, work-split table
- **Risk**: High (largest rewrite; gated)

### Change 10: Marker coverage (U2) combines the self-maintaining scan with branch-level guards (from Variant A R11, Variant C R6, Base D4)
- **Source**: A R11 (scan with `EXEMPT`), C R6 (per-branch instruction, mutation fixtures, delegated templates), B D4 (cases a, b, c and the PR-body list)
- **Target**: Base D4 and R11 (replace the files-only pin)
- **Rationale**: C-008 (85%). A scan test over every `*.md` under `src/superclaude/skills` and `src/superclaude/commands` fails on any hit not carrying the instruction beside the pause branch or listed in `EXEMPT` with a reason; a mutation fixture removes one branch's instruction while another marker remains elsewhere and the test must fail; each hit is sorted into case a (`AskUserQuestion`), b (never ends a main-session turn) or c (plain prose pause) and the sorted list goes in the PR body; seed list = the union of the three variants plus the live re-run of the pattern (13 lines in 9 files, including `launch-prompt.md:35` and `claim.md:201`; B's "11 lines in 7 files" is corrected); initial sites `sc-brainstorm-protocol/SKILL.md:130-135`, `sc-auggie-review-protocol/SKILL.md:341-350` and the coordinator, cli-eval, git, implement and troubleshoot lines A listed; fixes in `src/superclaude/` only, then `make sync-dev` and `make verify-sync`; no `.claude/` path staged; check the `plugins/superclaude/` mirror (UNVERIFIED V5).
- **Integration point**: D4, R11 in U2
- **Risk**: Medium

### Change 11: Add the per-case table (from Variant C)
- **Source**: C per-case table (what a pass proves, false-pass, false-fail, free guard), amended for the flag design and the Round 3 corrections
- **Target**: new section after the requirements
- **Rationale**: S-003 (85%), U-006. One row per case C0 to C6; the C4 row says the ask sits on a `transcript:` row in the suite's own sweep.
- **Integration point**: new section 6
- **Risk**: Low

### Change 12: Work split by unit, with one paid rerun and its captures (from Variant A section 3, Base section 4)
- **Source**: A work-split table, B section 4, C landable work
- **Target**: Base section 4 (replace)
- **Rationale**: S-001, C-010. U1 first (needs the free tests, including Change 5, green before spending); one paid rerun of C0 to C6 (about 10 USD, `EXPECTED_USD`, `harness.py:60-68`) that also saves the title captures; U2 independent, no paid run; U3 after U1 and its gate, free tests only. The rerun reports each first-time gate separately (C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement) so a red there is a new finding.
- **Integration point**: work-split section
- **Risk**: Low

### Change 13: Consolidated verified facts and unverified list (from the three variants, `diff-analysis.md`, `invariant-probe.md`)
- **Source**: all three UNVERIFIED lists, F-1 to F-4, the keepalive and `transcript:` row checks
- **Target**: Base section 7 (replace)
- **Rationale**: all three variants flagged the check envelope shape UNVERIFIED; it is now verified (ids, keepalive lines, request id, `acknowledged`). Remaining UNVERIFIED: whether `--title` survives into `worker-show` (and the push message `type`, and whether the send-side receipt equals the `msg_` id); where the fake paid-test asks of the issue comment were seen; the dashboard reader (not in this repo); whether `plugins/superclaude/` mirrors the edited skills; whether an unscoped host-wide sweep ever lists another Run's Dispatch rows.
- **Integration point**: section 2 and the unverified list
- **Risk**: Low

### Change 14: Risk section with accepted risks and reopening conditions (new; from Round 3)
- **Source**: `round-3-final-A.md` and `-B.md`
- **Target**: Base section 5 (extend)
- **Rationale**: R1/R2 of the rubric were not met by any variant. Give each risk a rough likelihood and impact and a mitigation. Accepted risks, each with the condition that reopens it: INV-002 (coordinator terminal title cannot hold the Run id), INV-017 (ESC may delay a claimed delivery; first appearance sets the time), INV-022 (title stability), A-005 (the C5 automation's real-HOME sessions are untitled), the dashboard reader, the Run-ledger side effect.
- **Integration point**: risks section
- **Risk**: Low

### Change 15: Definitions at first use (new; closes the L4 gap)
- **Source**: Variant A's parenthetical definitions as the model
- **Target**: whole document
- **Rationale**: S14 (terminal ask rule), WC-20 (marker rule), Dispatch row, Run, `check`, `delivery`, ledger, stand-in cases, flag. One short parenthetical each at first use.
- **Integration point**: section 1
- **Risk**: Low

### Change 16: Debate record and the dissent (new)
- **Source**: `debate-transcript.md`
- **Target**: last section
- **Rationale**: a table of points that moved (C-006, X-002, the withdrawn inclusion token, non-Dispatch gate, second rerun, S14 sentence, `[PUSH-SEEN]`, text tail, ledger fallback) and the one dissent: C-005, where one advocate preferred a plain `paid-test:` prefix and accepted the Run-bound form.
- **Integration point**: last section
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-006 / X-002 | A R15/R16/R17: matching rows move to a separate `test_asks` key and `relay.py` re-admits them | A reversed in Round 2: the split starves the suite's own C4 and C5 asks and silently closes pending rows (`relay.py:108`, `store.py:135-145`); the retained row needs no relay change |
| X-004 | C D2: a scope clarification in `WORKER-CONTRACT.md` near S14 | C withdrew it in Round 2; contract sentences are pinned word for word and the suite's docstrings carry the limit |
| X-001 / C-007 | C D3: a mandatory non-Dispatch title source, and a harness-only inclusion token passed to every sweep | C conceded: harness transcripts are isolated-HOME and a real sweep never reads them; the token is a test switch in product code |
| C-010 | C: a second full C0 to C6 rerun after the title unit | C conceded: U3 changes no relay path; free composed tests plus one rerun with captures |
| C-005 | C: prefix `[IC-PAID] ` plus a suite token | The Run-bound `paid-test:` form is stronger (cannot be borrowed from another Run) and reuses `RUN_ID_RE` |
| C-004 | A R2: keep the coordinator text tail in the failure message | A conceded: with the printed-line pass rule gone the ledger row explains a failure better |
| C-001 | B R1/R4: a tightened substring needle and a second reader `mailbox_text` | B conceded: ids and envelope exist (F-1), one validating reader is smaller and safer |
| C-002 / X-003 | A R3: ledger fallback when no message id exists | Dead branch: ids exist; a missing id is "unverified", never a pass |
| C-007 | B R9: a gate that needs a live case of a paid ask reaching a person | B conceded: may have no evidence left; replaced by the capture gate |
| C-005 | B: plain `paid-test:` prefix, `startswith` | Majority chose the Run-bound form; B accepted it as acceptable (the one dissent, recorded) |
| S-002 | C's source-key notation (H, T, P, ...) | Every cite becomes a lookup; plain `file:line` cites are kept |
| C-003 | B R6: keep `[PUSH-SEEN]` | Keeps a wording dependency in C4; replaced by structural measurement |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | Parser built from one run's shape; a rerun shows another shape | Reader returns "unparsed" counts; the rerun's capture settles the shape; fix the fixture |
| 3 | Medium | "Once" claim is window-bounded | The spec states the window; C4 sleep kept |
| 4 | Medium | Push `type` unknown; ack sentence ignored by the model | Notes record `unacked_delivery`; the rerun records the push message |
| 5 | Medium | Real ledger exposure if not fixed | Blocker before any paid rerun |
| 9 | High | Title does not survive, or no person-visible Run-R row | U3 closes as deferred; U1 and U2 land alone |
| 10 | Medium | Regex misses worded pauses; EXEMPT grows | Mutation fixtures; reasons reviewed in the PR |
| others | Low | Additive or wording | Revert the paragraph |

## Review Status
- [x] Auto-approved (default; `--interactive` not set)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-04T10:20:00Z
