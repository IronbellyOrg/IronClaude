# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Rounds completed: 3 (Round 1 statements, Round 2 rebuttals, Round 2.5 invariant probe, Round 3 final arguments)
- Convergence achieved: 96% (23 of 24 diff points; one dissent, C-005)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (Variants A, B, C; blind mode, so no model names appear in the debate)
- Taxonomy coverage: L1 surface 4 points (S-002, S-004, C-011, A-002), L2 structural 15 points, L3 state-mechanics 5 points (C-002, C-008, X-003, A-001, A-004). All three levels covered; no forced round needed.
- Why a third round ran: after Round 2 the diff-point agreement was already above the threshold, but the Round 2.5 invariant probe found 4 HIGH UNADDRESSED invariants (INV-004, INV-006, INV-009, INV-015), and the two advocates in Round 3 raised INV-001 to HIGH as well. The invariant gate blocks convergence while a HIGH item is open, so Round 3 was held to resolve them (status BLOCKED_BY_INVARIANTS at the end of Round 2.5, then CONVERGED at the end of Round 3).
- Orchestrator-verified facts used in the debate (read from earlier paid-run evidence before Round 1, see `diff-analysis.md` F-1 to F-4) and two more checked before Round 3 (keepalive lines before the check envelope; the live C4 ask sits on a `transcript:` row).

Per-round files (kept on disk, quoted in full below):
- `rounds/round-1-advocate-A.md`, `round-1-advocate-B.md`, `round-1-advocate-C.md`
- `rounds/round-2-rebuttal-A.md`, `round-2-rebuttal-B.md`, `round-2-rebuttal-C.md`
- `invariant-probe.md` (Round 2.5)
- `rounds/round-3-final-A.md`, `round-3-final-B.md`, `round-3-final-C.md`

## Round 1: Advocate Statements

### Variant A Advocate

# Round 1: advocate for Variant A (architect lens)

## Position

A is the best base: its requirements are grouped into three landable units with a file list each, it puts the relay witness in one parser that the other helpers call, and it is the only variant that settles the title question during the U1 rerun at no extra cost (R10). A should take B's dead-code table and C's stricter message validation, boundary fixtures and the U-008 ledger guard. A's relay change (R16) is probably not needed.

## Steelman of Variant B and Steelman of Variant C

**B.** B makes the smallest complete change and then deletes everything that change leaves dead. Section 3 gives each printed-line helper a fate and a reason. It keeps `GRACE_S` because a passing case pays nothing for it, and it removes C4's 90 s sleep, which only waited for the model to print a duplicate (`test_terminal_asks_real.py:357-359`). B's proof of "relayed once" comes from the code that actually prevents a second send: `needs_relay` refuses a delivered row (`store.py:75-82`), and `begin_relay` sets `duplicate_possible` on a retake (`store.py:174-178`). B also leaves `relay.py` alone. A `--run` sweep reads only that Run's workers (`probes.py:1456`), so changing the relay buys nothing that has been shown to be needed.

**C.** C treats every witness as something that can pass falsely and closes each gap. Its R1 checks subject, type and the exact first line, and requires a successful check result. Its R2 tests the boundaries: 600 s passes, 600 s plus a fraction fails, and a negative time fails. It requires both the received body and the ledger row (R4). C3 gets a positive control so an empty sweep cannot pass by default. C's fail-open rules (U-007) and its guard that exclusion must not turn a pending row into `reply_observed` (U-008) are real safety properties. `store.observe` closes any pending, in-scope row that is missing from a complete scan (`store.py:135-145`), so a filter placed in the wrong spot would silently settle an ask.

## Strengths of Variant A

1. **One parser with a stable shape.** R1 adds `timing.relay_messages(path)` returning `(time, ask_id, message_id, body)`, and turns `mailbox_arrival` into a thin wrapper around it. C1-C6, C2's option order, C3 and the C4 count all read the same data (A R1, R3, R5). Today `mailbox_arrival` only checks that two substrings appear somewhere in the content (`timing.py:185-202`). F-1 confirms that a per-message `id` and an exact first line exist, so A's fields can be filled.
2. **The title question is settled with no extra paid run.** R10 saves the C4 worker's `worker-list` and `worker-show` replies during the U1 rerun, and section 3 stops U3 if the title does not keep the `--title` text. F-4 says no capture on disk settles this today. B's R9 gate also asks for a live case of a fake ask reaching a person, which no free step can produce.
3. **The X-001 scope is right, and the code shows why.** The suite's sessions and its relay shell run with `HOME` set to `work/home` (`harness.py:164`, `:249-250`, `:307`). The sweep reads transcripts only under `Path.home()/.claude/projects` (`probes.py:2066-2069`). A person's sweep therefore cannot see the suite's transcript-only rows (C1, C2, C3, C6), and only Orca Dispatch rows such as C4's `_terminal("c4-worker")` (`test_terminal_asks_real.py:295`) can leak. A states the one exception honestly as U-3: the C5 automation's agent runs under the real HOME (`harness.py:471-477`).
4. **The title cannot be borrowed.** R14's `^paid-test:(run_[0-9a-f]{12}):` reuses the product's own `RUN_ID_RE` (`probes.py:54`). The skip also requires the row's Run to match the Run id in the title (R15), and a session a person started is never a Dispatch row (D3). A typed prefix, or a title copied from another Run, therefore never hides an ask. The constant lives in one place next to `MARKER` (`asks.py:31`), and the harness imports it, so the test and the product cannot drift apart.
5. **Test traffic stays visible.** R15 moves skipped asks to a `test_asks` key and adds a one-line count, which follows research finding 3 ("exclude from person-facing reporting, keep visible in backend telemetry", seed brief). Existing readers of `asks`, such as the dashboard and `superclaude observe` (A section 4), see no flagged rows they would have to learn to ignore.
6. **The marker guard is also the list.** R11 scans every skill and command file, and each hit must have a marker or an `EXEMPT` entry with a reason. A new skill that waits on a person fails the test, so the list cannot go stale (D4). B pins only today's case-(c) files (B R11), so a new skill could regress unnoticed.
7. **The claim and its pins.** R8 pins two phrases of the docstring claim and names `WORKER-CONTRACT.md:131` and `:141` as the leg the suite does not test. R9 lists the exact `test_harness.py` tests to replace (`:622-642`, `:675-710`).

## Weaknesses found in Variant B and in Variant C

1. **B R1 does not change the reader's shape.** It narrows the substring needle of `mailbox_arrival`, then adds a second reader, `mailbox_text` (R4), that slices the same tool result from a different starting point. Two readers of one message format can disagree, and neither returns a message identity, even though F-1 shows one exists.
2. **B keeps `[PUSH-SEEN]` (R6).** That keeps a wording dependency in C4: the push check still needs the model to print a line (`timing.py:148-156`). This is the same class of failure that issue 1142 removes.
3. **B's R9 gate asks for evidence no free step can produce.** "Show one live case of a paid-test ask reaching a person" means U3 may never start. A's R10 gets the same title fact during a run that is already paid for.
4. **B R3 proves only one send, not one arrival.** Checking that the ledger is unchanged shows the relay did not send again. It does not catch a duplicate on the transport side, and B gives up the distinct-`id` count that F-1 makes possible.
5. **C rests on a scope error.** X-001: "Filtering only Dispatch rows would miss the suite's main no-Dispatch cases" (C D3). Those rows sit under the isolated HOME, which a production sweep never reads (`probes.py:2066-2069`). C then blocks the title unit on a field in `worktree ps` that C itself marks UNVERIFIED (C D3). That gate may never open.
6. **C's inclusion token adds machinery to product code (C D3, R8).** A harness-only token tied to a scratch root and HOME must reach every sweep call: the ticker, C0, C4 and C5. That is a test switch inside product code, with its own tests.
7. **C is hard to implement from.** Every path is replaced by a key (H, T, P...) that must be looked up (S-002). C also asks for two full C0-C6 reruns (C-010), about double the spend of A or B.

## Concessions

1. A keeps the coordinator text tail (R2), and B shows it is now dead weight (B section 3). B's deletion table is better on C-004.
2. A's R6 measures C4's push from "the first coordinator tool result holding the worker's question text". The coordinator's own `worker-start` call passes the spec through `$(cat spec)` (`test_terminal_asks_real.py:327-331`), and its reply may echo that text, which would give an early, false push time. R6 needs C's structural check: a received message of the right type.
3. A's R3 falls back to the ledger when no message id exists. Now that F-1 shows ids exist, C's rule is better: a missing id counts as unverified, never as a pass.
4. A ignores U-008. R15 takes test asks out of `asks`, and `store.observe` closes any pending, in-scope row missing from a complete scan (`store.py:135-145`). A test with an existing pending row is required.
5. R16 (`own_project_asks` keeps own-Run test asks) changes `relay.py` for a path that has not been shown to exist. A `--run` relay already lists only its own Run's workers (`probes.py:1456`), so B's choice to leave the relay alone is smaller and does just as well. R17's contract sentence is needed only if R16 stays.
6. A has no boundary fixtures (600 s, a fraction over 600 s, negative) and no positive control for C3. C covers both.

## Shared assumptions

- **A-001 QUALIFY.** The tool result is the right witness. F-1 shows a fixed shape, and F-2 shows arrival in all five failing cases of attempt 3. Earlier attempts recorded None, so failure notes must tell apart "never polled", "malformed envelope" and "late" (C R2), and the ledger state must be included.
- **A-002 QUALIFY.** The issue's Done-when allows "the harness or relay script" to print. Printing into evidence meets the owner's option (b) only if the docstring says it is not person-visible (A R8, B D2, C D2 all say so).
- **A-003 ACCEPT.** Polling with `check` and acknowledging with `--ack` is a tool action, not wording. A coordinator that never polls should fail (A section 4, B section 5).
- **A-004 QUALIFY.** Unverified (F-4). A's R10 reads the live `worker-show` reply during the U1 rerun, and U3 stops if the title is lost. If it is lost, the skip matches nothing and asks stay visible (B section 5).
- **A-005 QUALIFY.** Unverified. A (U-3) and B (V1) say so, and C builds on it without saying so. U3 should name its target: the person-facing sweep report. If the fake asks came from the C5 real-HOME automation (`harness.py:468-488`), a title skip on Dispatch rows does not cover them, and that is a separate fix.

## Per-point table

| Point | Best approach | Confidence | Evidence |
|---|---|---|---|
| S-001 | A | 70% | Grouping by landable unit (U1-U3) maps each requirement to one PR and its files (A section 3); C's grouping by theme splits units across sections. |
| S-002 | A | 65% | A cites real paths inline; C's key table (H, T, P...) makes every requirement need a lookup. |
| S-003 | A+B+C | 75% | A's work split, B's dead-code table and C's per-case false-pass/false-fail table each answer a different implementer question. |
| S-004 | A+B | 60% | A's U-1..U-5 and B's V1..V5 are numbered and tied to requirements; C's four bullets are harder to track. |
| C-001 | A+C | 80% | A's single reader with a message-id field, plus C's subject, type and exact-first-line validation; F-1 confirms both are possible. |
| C-002 | A+B+C | 75% | Time limit and ledger receipt (A), no `duplicate_possible` flag (B, `store.py:174-178`), and C's 600 s, over-600 and negative boundary fixtures. |
| C-003 | A+C | 70% | Dropping `[PUSH-SEEN]` removes the last wording dependency (`timing.py:148-156`); a structural message check (C) avoids the worker-start echo. |
| C-004 | B | 80% | B section 3 gives each printed-line helper a fate and a reason, including keeping `GRACE_S` and deleting the C4 90 s sleep. |
| C-005 | A | 65% | A run-scoped title that reuses `RUN_ID_RE` (`probes.py:54`) cannot be borrowed by another Run or typed by a person; C's case-sensitivity rule is compatible with it. |
| C-006 | A+C | 65% | A separate `test_asks` key keeps every existing `asks` reader safe; C adds the exclusion reason and the guard against settling a pending row (`store.py:135-145`). |
| C-007 | A | 75% | R10 reads the live title during the already-paid U1 rerun; C's `worktree ps` gate rests on the X-001 error, and B's live-harm gate cannot be met for free. |
| C-008 | A+C | 65% | A's scan-as-list with `EXEMPT` catches new skills; C's mutation fixture (instruction removed beside a pause) makes the guard bite. |
| C-009 | C | 65% | Checking received bodies plus a positive control in the same sweep stops a vacuous pass; B's deletion relies on `relay.py:226` alone. |
| C-010 | B | 65% | One full C0-C6 rerun for U1; with R16 dropped, U3 is sweep-only and is covered by free tests. |
| C-011 | A+B | 70% | B's full docstring text plus A's free test that pins its two key phrases. |
| X-001 | A | 80% | Suite sessions run under the isolated HOME (`harness.py:164`, `:249-250`) and the sweep reads only `Path.home()` transcripts (`probes.py:2066-2069`). |
| X-002 | B | 60% | A `--run` relay lists only its own Run's workers (`probes.py:1456`), so leaving the relay unchanged avoids both A's R16 and C's token. |
| X-003 | A+B+C | 75% | Count distinct message ids (A; F-1 shows ids exist), treat a missing id as unverified (C), and check that the ledger is unchanged with no `duplicate_possible` (B). |
| X-004 | B | 60% | If the suite narrows its own claim in its docstrings and the relay is unchanged, no contract text needs to change; `test_worker_contract.py` pins stay intact. |
| A-001 | C | 70% | F-2 shows arrival was sometimes missing, so failure notes must separate missing, late and malformed evidence (C R2). |
| A-002 | A+B | 75% | All three print into evidence; A R8 and B D2 state plainly that this is not person-visible. |
| A-003 | A+B | 80% | Both state that a coordinator that never polls fails for the right reason (A section 4, B section 5). |
| A-004 | A | 75% | R10 captures the live `worker-show` title during the U1 rerun and stops U3 if the title is lost. |
| A-005 | A+B | 75% | A U-3 and B V1 keep the harm path UNVERIFIED and gate U3 on it; C builds on it unstated. |

### Variant B Advocate

# Round 1, advocate for Variant B (refactorer lens)

## Position

B is the lowest-risk base: it changes only `tests/paid/` for the relay unit, leaves `relay.py`, `commands.py` and `WORKER-CONTRACT.md` untouched in every unit, deletes the printed-line machinery it makes dead, and needs one paid rerun. B has two real gaps, both fixed by small grafts. It keeps the model-printed `[PUSH-SEEN]` line for C4 (A and C are right there), and its relay witness is a tightened substring match where C's parsed, validated reader is better now that F-1 shows a message id exists.

## Steelman of Variant A and Steelman of Variant C

**A, steelman.** A designs for extension. It has one parser (`relay_messages`) that every relay assertion reads, so C1 to C6 share one definition of "a relay arrived" (A R1). C4's push is measured from the tool result, so the model's wording leaves the suite completely (A R6, R7). A puts the Run id inside the title (`paid-test:<run id>:`), so another Run's title or a prefix a person types cannot hide a real ask (A R14, U-001). It gets the title evidence for free during the U1 rerun (A R10, U-002). It also keeps synthetic traffic visible as a counted separate key (A R15, U-003). A is right that F-1's message ids make a per-message count possible.

**C, steelman.** C is the strictest about false passes. The reader validates a successful check, the exact subject, type `status` and the exact first line, and it counts distinct transport ids, so a replay counts once and a real duplicate counts twice (C R1). Both the received body and the ledger row are required, so neither alone can pass (C R4). Boundary fixtures pin 600 s (C R2). C3 gets a positive control so an empty sweep cannot pass vacuously (C table, C3 row). C adds fail-open rules for titles (U-007) and a guard against a false `reply_observed` (U-008). C also has a per-case table that names the false-pass and false-fail risks of each case (U-006). C is right that "relayed once" should be checked against what actually arrived, not only against the ledger's own bookkeeping.

## Strengths of Variant B

1. **Smallest product surface.** No unit edits `relay.py`, `commands.py`, `WORKER-CONTRACT.md` or `tests/asks/` (B section 6; R9 AC "`relay.py` has no diff"). A edits `relay.py` and the contract in U3 (A R16, R17), and C adds a sweep inclusion token and a contract sentence (C D2, D3, R8). Each of those is a product change made only to serve a test.
2. **The relay needs no change, and B's row shape is why.** `own_project_asks` keeps every `orca:` row whose project key is None (`src/superclaude/cli/asks/relay.py:113-114`) and reads only `payload["asks"]` (`:108`). B keeps the test row in `asks` with a flag (B D3), so the suite's own C4 relay keeps working with zero relay edits. A must add R16, and C must add a harness-only inclusion token, to undo their own filters (X-002).
3. **No false `reply_observed` by construction.** `store.observe` closes a pending row that is missing from a complete scan (`src/superclaude/cli/asks/store.py:135-145`). B never removes a test row from `asks`, so the hazard C names (U-008) cannot occur. C has to add a guard for a problem its own design creates (C R7, last paragraph).
4. **Dead-code ledger.** B lists every printed-line helper with its fate and reason (B section 3, U-004): `relay_lines`, `delivery_seconds`, `relay_count`, `suggestion_relayed`, `relay_text` (`tests/paid/timing.py:46-78`, `:132-140`), the tail capture, and the `[ASK-RELAY]` ready signal at `tests/paid/harness.py:362`. Nothing in the screen prints that line any more. B keeps `GRACE_S` (`harness.py:53`) with a stated reason. Neither A nor C says what becomes dead, and C says helpers "may remain if still used" (C R3).
5. **Deletes 90 paid seconds with no loss.** C4's `time.sleep(90)` exists only "for the coordinator to print a duplicate" (`tests/paid/test_terminal_asks_real.py:356-359`). Once "once" is not read from printed lines, that sleep has no purpose (B R3).
6. **The ledger evidence for "once" is grounded in code.** `begin_relay` sets `duplicate_possible` on any retake (`store.py:174-178`), and `finish_relay` writes `delivered_at` and `receipt` once (`store.py:194-198`). B's rule is: receipt unchanged, `delivered_at` unchanged, no `duplicate_possible`. That is a real check, not wording (B R3, U-005).
7. **One paid rerun.** U2 and U3 need none, because U3 does not touch the relay path and the title read rides on the U1 rerun (B section 4). C asks for two full C0 to C6 reruns (C step 5).
8. **Concrete replacement text.** B gives the exact module docstring (B D2) and the docstring rewording for `mailbox_arrival` (B R8), so a reviewer can diff it word for word.
9. **Fails safe on the title.** A missing `worker-show` or a missing title is never skipped (B D3; R9 AC, four cases).

## Weaknesses found in Variant A and in Variant C

**A**
1. U3 widens into the product (`relay.py`, `WORKER-CONTRACT.md`, `tests/asks/`, `tests/skills/`) and needs a paid rerun of C0, C1 and C4 (A section 3, R16, R17). Most of that exists because A moved the rows out of `asks`; B's flag avoids it.
2. It keeps the coordinator text tail in failure messages (A R2). That is a diagnostic for a pass rule A itself deletes. The ledger row is the better failure note, because it says whether the message was sent.
3. R3 has a ledger fallback for "no message id". F-1 shows `id` (`msg_...`) is present, so that branch is dead code on day one.
4. R5 "moves" `suggestion_relayed` and `relay_text` instead of deleting the one that becomes redundant. The C3 ledger assertion (`test_terminal_asks_real.py:284`) already proves no row was relayed, because `send` relays only ledger rows (`relay.py:226`).
5. The R14 regex `run_[0-9a-f]{12}` hardcodes a Run id format that A does not cite. The harness would also import a product sweep constant into test code, coupling U1 to U3.

**C**
1. X-001 runs against the code. Harness sessions write transcripts under the isolated HOME (`harness.py:164`, `:249-250`, `:376`), and a real sweep reads only `Path.home()/.claude/projects` (`src/superclaude/cli/sweep/probes.py:2066-2069`). Non-Dispatch harness asks cannot reach a person's sweep. Blocking the whole title unit on a non-Dispatch title source (C D3, R7) blocks it on a need the evidence does not show.
2. The inclusion token (C D3, R8) adds a test-only switch to the production sweep. It must reach "every sweep invocation, including C0 and the real automation". That is a new production input and a new place to get it wrong.
3. Two full paid reruns (C steps 4 and 5) double the cost. The second one only exists because C's filter changes relay input.
4. The source-key notation (H, T, P...) makes every citation a lookup, which slows review (S-002).
5. It adds a contract sentence near S14 (C D2). WORKER-CONTRACT sentences are pinned word for word (`tests/skills/test_worker_contract.py:310-311`), and nothing in the issue requires a contract change.
6. It has no deletion list, so dead printed-line helpers can survive (C R3, "may remain").

## Concessions (B's real weaknesses)

1. **B keeps model wording in C4.** B R6 keeps `[PUSH-SEEN]`, and C4's push check reads an assistant line (`timing.push_seen`, `tests/paid/timing.py:148-156`; `test_terminal_asks_real.py:344-347`). The success criterion says no dependence on reply wording (seed brief line 39). A R6 and C R3 measure the push from the tool result, and they are right. B should take that change.
2. **B's witness is a substring needle.** B tightens the substring with an id boundary (B R1). C's reader parses and validates the message: subject, type, first line and message id (C R1). F-1 confirms that the structure and ids exist, so the parse is cheap and closes false matches that B's needle can still let through, such as a subject in one message and an id in another.
3. **B's R9 gate asks for something that may be unprovable.** "Show one live case of a paid-test ask reaching a person" may have no evidence left. A's R10 (save `worker-list` and `worker-show` during the U1 rerun) is a gate that can actually be checked.
4. **Other consumers can still show flagged rows.** B names only the report's person-facing lines. Any other consumer of `asks` (observe, the dashboard) would still show flagged rows unless it honours `test_session`. A's separate key protects them all by default.
5. **The reason for keeping C5's 90 s sleep is weak.** Under a ledger-based "once", the coordinator waking up cannot change the ledger (B R3, section 3). That sleep could likely be deleted too.
6. **B's marker guard only pins the case-(c) files** (B R11). A new skill that waits without the marker is not caught. A's scan test (A R11) maintains itself as skills are added.
7. **B's "once" leans on the ledger alone.** A send that bypassed the ledger would not show up. Adding C's distinct-message-id count closes that gap.

## Shared assumptions

- **A-001: QUALIFY.** The tool result is a witness only when the coordinator runs `check`. F-2 shows arrival in all five failing cases of attempt 3, but None in earlier attempts (one of them an ask-id mismatch). So "no arrival" must report the ledger row (sent or not), so that a model that stopped looping is not read as a transport failure. B R2 and A Risks both do this.
- **A-002: ACCEPT, with the stated limit.** The issue's Done-when allows "the harness or relay script", and the owner's option (b) names the harness. All three narrow the claim to the coordinator's mailbox and say that a person seeing it is not proven (B D2, A D2, C D2).
- **A-003: ACCEPT.** `check` and `--ack` are structured tool actions, not wording. If the model stops polling, that is a fair failure of the scaffolding, and the ledger shows the send (B section 5).
- **A-004: QUALIFY.** It is UNVERIFIED (F-4), so the title unit must be gated. The free gate is A R10, which saves `worker-show` during the U1 rerun. If the gate fails, the skip should fail safe and skip nothing (B R9).
- **A-005: QUALIFY.** The path by which a fake ask reached a person is unproven. The code shows that only Orca Dispatch rows of the throwaway Run can reach a real sweep (`probes.py:2066-2069`, `harness.py:164`). C5's real-HOME automation sessions (`harness.py:468-488`) only run the relay command; they do not ask. C builds on this assumption without proof, while A (U-3) and B (V1) gate on it.

## Per-point table

| Point | Best approach | Confidence | Evidence |
|---|---|---|---|
| S-001 | A+B | 65% | A's grouping by landable unit reads best; B's dead-code and work-split tables add what A lacks. |
| S-002 | B | 65% | B is compact and cites full paths inline; C's key forces lookups and A is about 50% longer for the same content. |
| S-003 | B+C | 75% | B's dead-code table (U-004) and C's per-case risk table (U-006) cover different gaps and do not overlap. |
| S-004 | A+B | 60% | A and B each number five claims with a consequence; C folds four into a risk list. |
| C-001 | A+C | 70% | C's validated parse (subject, type, first line, message id) in A's single-function shape, with `mailbox_arrival` as a wrapper, beats B's substring needle now that F-1 shows ids exist. |
| C-002 | B+C | 75% | B's ledger `delivered` + receipt + no `duplicate_possible` (`store.py:174-198`) plus C's 600 s boundary fixtures and body-and-ledger-both rule. |
| C-003 | A+C | 75% | B keeps `[PUSH-SEEN]`, a model-printed line (`timing.py:148-156`), which breaks the no-wording criterion; A R6 and C R3 measure from the tool result. |
| C-004 | B | 85% | Only B lists each dead helper with a fate (`timing.py:46-78`, `:132-140`, `harness.py:362`, C4 sleep at `test_terminal_asks_real.py:357-359`); A keeps a tail for a deleted rule. |
| C-005 | B | 60% | A plain `paid-test:` prefix suffices when only Dispatch rows are skipped and the relay is untouched; A's Run id earns its place only if the relay filters. |
| C-006 | B | 60% | Keeping the row in `asks` with a flag leaves `own_project_asks` (`relay.py:108-114`) and `store.observe` (`store.py:135-145`) untouched; A's separate key is safer for other consumers. |
| C-007 | A | 75% | A R10 saves `worker-show` during the U1 rerun, which can be checked; B's "show a paid ask reaching a person" may have no evidence. |
| C-008 | A+C | 65% | A's scan test maintains itself as skills change; C's per-branch adjacency check with mutation fixtures stops the "marker anywhere in the file" false pass; B pins only today's case-(c) files. |
| C-009 | B+C | 60% | Delete `suggestion_relayed` (the ledger assertion at `test_terminal_asks_real.py:284` covers it, `relay.py:226`) and add C's positive control so an empty sweep cannot pass. |
| C-010 | B | 70% | One full rerun suffices when U3 does not touch the relay path; C's second rerun exists only because its filter changes relay input. |
| C-011 | A+B | 70% | B's exact replacement text plus A's free test that pins the two claim phrases. |
| X-001 | A+B | 75% | Harness sessions use the isolated HOME (`harness.py:164`, `:249-250`) and the sweep reads only `Path.home()` (`probes.py:2066-2069`), so only Dispatch rows can leak. |
| X-002 | B | 70% | The relay already keeps `orca:` rows from `asks` (`relay.py:113-114`); B's flag leaves C4 working with no relay edit, while A and C add product logic to undo their own filter. |
| X-003 | B+C | 70% | Count distinct message ids (F-1 shows `msg_...` ids) and also require B's unchanged ledger receipt with no `duplicate_possible`. |
| X-004 | B | 65% | No unit needs a contract change if the relay is untouched; contract sentences are pinned (`test_worker_contract.py:310-311`). |
| A-001 | B | 65% | Failure output must carry the ledger row (B R2) so "model stopped polling" is told apart from "not sent", given the mixed arrival history in F-2. |
| A-002 | A+B+C | 75% | All three state the narrow mailbox claim, as the issue's Done-when allows (B D2, A D2, C D2). |
| A-003 | A+B | 80% | A and B state it explicitly; `check` and `--ack` are tool actions, and a lapse in them is a fair failure. |
| A-004 | A | 70% | F-4 leaves the title unverified; A R10's free evidence capture plus B's fail-safe skip-nothing fallback settle it with no extra spend. |
| A-005 | A+B | 70% | A and B mark the path UNVERIFIED and gate U3 on it; C builds its non-Dispatch requirement on it without proof. |

### Variant C Advocate

## Position
C supplies the strongest acceptance tests for replacing model wording with received-message evidence: exact identity, replay handling, timing boundaries, and independent receipt checks (C R1–R5; diff F-1). Keep those tests, but narrow C's title unit using A's identity checks and B's evidence-first gate; C has not justified its mandatory non-Dispatch adapter or inclusion token (C D3; A D3; B R9; X-001–X-002).

## Steelman of Variant A and Steelman of Variant B
**A.** A keeps the delivery fix in the harness, gives the received-message parser one home, and separates three rollback surfaces (A D1, D5, R1–R10). Its strongest safety argument is that isolated-HOME transcripts are not normally visible to a real-HOME sweep; its Run-bound title match protects real sessions and keeps C4 eligible for its own relay (A D3, R14–R16). Capturing C4's title during the already-required rerun is better than paying for a separate discovery run (A R10; U-002).

**B.** B makes the smallest operational change, preserves machine-readable relay output, and explicitly removes obsolete print readers and paid waiting time (B D1, R3, R7, section 3). Its ledger checks correctly distinguish a replayed mailbox batch from another send, including the uncertainty flag, and its title gate demands evidence of the actual leak before changing production behavior (B D2, R2–R3, R9). Keeping the production contract unchanged is cleaner than adding test-specific prose there (B D2; X-004).

## Strengths of Variant C
1. **The witness cannot pass on unrelated text.** C requires a successful check envelope, matching subject and type, exact first line, and same-message identity; it rejects cross-message matches and ask-id prefixes (C R1). F-1 now confirms an escaped body and per-message identity, so this is practical rather than speculative (diff F-1; C-001).
2. **Missing evidence stays a failure.** No-echo delivery passes, echo-only output fails, and a body without a delivered receipt fails independently of a ledger-only success (C R3–R4). C also rejects negative duration and distinguishes exactly 600 seconds from 600 plus a fraction (C R2; C-002).
3. **“Once” concerns messages, not a repeated batch or an overwritten ledger field.** Replayed transport identity counts once; two identities for one ask fail; missing identity cannot silently downgrade the proof (C R1, R4; X-003). B's ledger checks complement this evidence rather than replacing it (B R2–R3).
4. **C protects the experiment, not just its final assertion.** The forbidden-send stub and ticker-disabled observer guard C5 against accidental harness rescue; busy evidence survives failures (C R5; U-010). The C0 guard rejects empty/failing summary-key matches, and C3 needs a positive control so a broken sweep cannot pass a negative case (C R4; case table C0/C3; U-009).
5. **Marker coverage follows each decision branch.** C audits delegated templates as well as entry points, and its mutation fixture removes one branch's instruction while another marker remains elsewhere (C D4, R6). That directly tests a gap which file-wide marker presence cannot detect (A D4; B D4; C-008).
6. **Title exclusion has explicit safety tests.** Missing, conflicting, ambiguous, and lookalike titles retain asks; neighboring sessions in one worktree remain independent (C R7; U-007). The pending-row regression is especially important: a complete scan currently changes an absent pending ask to `reply_observed` (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/store.py:135–145; C R7; U-008).
7. **The claim has a clear limit.** C distinguishes coordinator reading from internal enqueue timing, and mailbox evidence from presentation to a person; the per-case table identifies false passes, false failures, and free guards (C D2; per-case acceptance table; U-006).

## Weaknesses found in Variant A and in Variant B
1. **A's parser acceptance is less precise than C's.** A R1 names a subject and a line starting with the marker, but does not explicitly require C's status type, successful check, exact first-line equality, and same-message negative fixtures (A R1; C R1; C-001). With F-1 confirming structured messages, these omissions buy little simplicity (diff F-1).
2. **A's fallback weakens its “once” claim.** Falling back from missing message identity to one ledger send changes the property being measured; the actual captured envelope supplies an identity (A R3, Risks; C R1; diff F-1; X-003).
3. **Both marker guards can miss a broken branch.** A accepts a marker or selection instruction anywhere in a hit file; B pins each edited file's sentence, not each pause (A D4, R11; B D4, R11). C's branch-removal mutation is the stronger regression test (C R6; C-008).
4. **B leaves a wording-dependent C4 failure.** Its brief still requires a literal `[PUSH-SEEN]` assistant line; C4 still needs that line even after relay assertions stop needing an echo (B R6; A R6–R7; C R3; C-003). A and C correctly replace this with received-question evidence, keeping the push observation distinct from the status relay (A R6; C case table C4).
5. **B's received-body slicing is not a message parser.** Cutting from one marker to the next can truncate a legitimate body containing another marker and does not establish message boundaries from the envelope (B R4; C R1; diff F-1). Its R1 text search also lacks C's successful-check and same-message validation (B R1; C R1).
6. **B's ledger-only duplicate proof and removal of C3's received-body negative lose independent checks.** Stable final ledger fields do not enumerate received transport identities, and a no-row assertion alone does not prove that the scan actually exercised detection (B R3, R5; C R1, R4; case table C3). C's positive control and receiver-side negative address different failure modes (C R4; case table C3; C-009).
7. **The title proposals answer different scopes without settling the leak.** A explicitly leaves possible real-HOME automation leakage uncovered; B leaves tagged rows in the relay's unchanged input while hiding their person-facing report (A U-3; B D3, V1; C-006). B's live-leak gate is therefore essential, and neither proposal yet proves title skipping covers the reported traffic (B R9; A-005).

## Concessions (C's real weaknesses)
1. C's claim that Dispatch-only filtering misses the main cases confuses what the suite exercises with what a real-HOME sweep can see; A's isolation argument is stronger until leakage is demonstrated (C D3; A D3, U-3; X-001). Keep C's ambiguous-title tests, not an unconditional block on an unproved non-Dispatch title source (C R7; B R9).
2. C adds a production eligibility exception and a token/root/HOME matrix before proving it is needed; A's Run-bound title routing is smaller for verified Dispatch leakage (C D3, R8; A R14–R16; X-002). C also needs A's explicit identity restriction to satisfy the seed's rule that no real person-started ask is hidden by a title (C D3; A D3; seed Constraints).
3. C omits B's explicit `duplicate_possible` rejection and stable receipt/time check across a later pass; include those alongside transport-identity counting (C R4; B R2–R3; C-002; X-003).
4. B's deletion inventory is better than C's “may remain if still used”; C does not enumerate obsolete readiness checks, helpers, and print-only waits (C R3; B section 3; C-004).
5. C's contract clarification is unnecessary when its suite wording already states the limit; B best preserves the production contract without test-specific additions (C D2; B D2; X-004).
6. C's second full paid run follows from its broad eligibility change, not a universal need; retain it only if that broad change survives the leak investigation, otherwise use A's targeted C0/C1/C4 check (C Landable work 5; A work-split table; C-010). F-1 also resolves C's mailbox-schema uncertainty, so no new paid discovery run is justified for that question (C Risks; diff F-1).

## Shared assumptions
- **A-001 — QUALIFY.** A coordinator check result is an independent witness of receipt when present, not a guaranteed arrival or proof of internal enqueue time; F-2 includes earlier missing observations, while F-1 confirms the usable envelope (diff A-001, F-1–F-2; C D2, R2).
- **A-002 — ACCEPT.** The seed explicitly allows harness printing and limits the claim to coordinator-side delivery; print only the validated received body into isolated evidence/output, without claiming presentation to a person (seed Problem Statement, Success Criteria; C D1–D2, R2).
- **A-003 — ACCEPT.** The coordinator must still read and acknowledge structured messages; this tests tool behavior rather than prescribed reply wording, and no check must remain a failure (A Risks; B Risks; C R3, R5; diff A-003).
- **A-004 — QUALIFY.** A fixture's title field does not prove preservation of the supplied title; capture that correspondence before enabling filtering, preferably during the relay rerun (diff F-4; A R10; B R9; C Risks).
- **A-005 — QUALIFY.** The reported symptom justifies investigation, not an assumed route; obtain the leaking row and command, especially because real-HOME automation sessions are an acknowledged alternative (diff A-005; A U-3; B V1, R9). C's non-Dispatch gate is not evidence of that route (C D3).

## Per-point table
| Point | Best approach (A, B, C, or combination) | Confidence 50-95% | Evidence |
|---|---|---|---|
| S-001 | A+C | 92% | A's landable units clarify implementation order; C's case table makes each required proof reviewable (A U1–U3; C per-case acceptance table). |
| S-002 | A+B | 90% | A's prose and B's deletion table are easier to apply than C's source-key lookup scheme (diff S-002; B section 3). |
| S-003 | B+C | 95% | B identifies dead behavior while C identifies false-pass and false-fail paths per case (B section 3; C per-case acceptance table). |
| S-004 | A+B+C | 90% | Keep explicit unresolved gates, remove mailbox-schema uncertainty settled by F-1, and retain title persistence uncertainty under F-4 (A U-1–U-5; B V1–V5; C Risks; diff F-1, F-4). |
| C-001 | C | 95% | C R1 validates each structured received message instead of searching concatenated text, and F-1 confirms that structure exists (C R1; diff F-1). |
| C-002 | B+C | 95% | C supplies lower/upper timing boundaries and independent body/receipt checks; B adds the uncertainty-flag rejection (C R2, R4; B R2). |
| C-003 | A+C | 95% | Both remove the C4 assistant push marker while retaining structured check/ack behavior (A R6–R7; C R3). |
| C-004 | B+C | 90% | Adopt B's deletion inventory, preserving C's missing/late/malformed/duplicate evidence rather than relying on assistant tails (B section 3; C R2). |
| C-005 | A+C | 92% | A's Run-bound identity is safer than a bare prefix, combined with C's exact-match and ambiguous-title fixtures (A R14–R16; C R7). |
| C-006 | A+C | 87% | A makes synthetic traffic separately observable and C requires retained session evidence plus an exclusion reason (A R15; C R7). |
| C-007 | A+B | 94% | Capture C4 metadata during the existing rerun and demonstrate the actual leaking row before choosing adapter scope (A R10; B R9). |
| C-008 | C | 95% | Branch-specific inventory and mutations catch a missing pause instruction even when another marker remains in the file (C D4, R6). |
| C-009 | C | 93% | Receiver-side negatives plus a same-sweep positive control prevent an empty scan from proving a clean negative (C case table C3). |
| C-010 | A+C | 85% | A's targeted title rerun fits a narrow Dispatch change; C's full rerun is warranted only if every invocation gains new eligibility rules (A work-split table; C R8, Landable work 5). |
| C-011 | B+C | 95% | B enumerates wording replacements and C distinguishes received-body evidence from owner presentation and enqueue timing (B R8; C D2). |
| X-001 | A+B | 90% | Isolated-HOME reasoning defeats C's unconditional scope claim; B's leak gate leaves room for real-HOME exceptions (A D3, U-3; B R9; C D3). |
| X-002 | A+C | 86% | Prefer A's destination-Run routing over C's extra token, while retaining C's pending-row and exclusion safety tests (A R16; C R7–R8; U-008). |
| X-003 | B+C | 95% | F-1 supports transport-identity deduplication, supplemented by B's stable ledger/uncertainty assertions (diff F-1; C R1; B R2–R3). |
| X-004 | B | 94% | Narrow suite claims without changing the production contract to document a test limitation (B D2; C D2; A R17). |
| A-001 | A+B+C | 94% | Treat receipt as observable evidence, not an arrival guarantee, because earlier observations were missing (diff F-1–F-2; A-001). |
| A-002 | A+B+C | 95% | The seed authorizes harness printing, with coordinator-side rather than person-visible delivery as the stated claim (seed Problem Statement, Success Criteria). |
| A-003 | A+B+C | 94% | Check/ack remains required structured behavior rather than a demand for assistant wording (A R7; B R6; C R3). |
| A-004 | A+B | 95% | Capture the supplied-title-to-observed-title correspondence during the relay rerun; the fixture alone does not settle it (A R10; B R9; diff F-4). |
| A-005 | A+B | 93% | A and B explicitly leave the leak route unverified, and B requires the concrete row/command before implementing the skip (A U-3; B V1, R9). |

## Round 2: Rebuttals

### Variant A Rebuttal

# Round 2 rebuttal: advocate for Variant A (architect lens)

## 1. Responses to criticisms of A

| Source | Criticism | Verdict | Reason and evidence |
|---|---|---|---|
| B weak. A1 | U3 widens into `relay.py`, the contract and `tests/asks`, and adds a C0/C1/C4 rerun | PARTLY | R17 and the C0/C1 rerun go (conceded). But R16 is not optional while R15 stays: see section 4. My round 1 concession 5 ("R16 probably not needed") was wrong, and I withdraw it. |
| B weak. A2 | The coordinator text tail is kept for a rule A deletes | CONCEDED | Already conceded in round 1. The ledger row is the better failure note (B R2). |
| B weak. A3 | The R3 ledger fallback is dead code once ids exist | CONCEDED | F-1 shows `msg_...` ids. A missing id is "unverified", never a pass (C R1). |
| B weak. A4 | R5 moves `suggestion_relayed` instead of deleting it | PARTLY | I concede deleting the printed-line helper, because `send` relays only pending ledger rows (`relay.py:226`). I keep a negative check on the parsed messages plus C's positive control (C-009), because the ledger assertion cannot show that the scan ran detection at all. |
| B weak. A5 | The R14 regex hardcodes an uncited Run id format and couples U1 to U3 | PARTLY | I concede the literal: R14 should reuse `run_ledger.RUN_ID_RE`, which the relay already uses (`relay.py:122`). I refute the coupling claim: the import lands only in U3, and U1 touches no title. |
| C weak. A1 | A's parser checks less than C's | CONCEDED | Successful envelope, subject, type `status`, exact first line and same-message fixtures (C R1) go into A's single reader. |
| C weak. A2 | The fallback weakens "once" | CONCEDED | Same as B A3. |
| C weak. A3 | "A marker anywhere in the file" misses a broken branch | PARTLY | I concede C's mutation fixture. I keep A's scan of every skill and command file as the list, with `EXEMPT` reasons (A R11): C's branch audit is a one-time inventory that a new skill can slip past (C R6). |
| C weak. A7 | A leaves the real-HOME automation leak uncovered | PARTLY | It stays UNVERIFIED (A U-3). But the automation's prompt is "Run this command once and report its output" (`harness.py:452-453`), and the `send` summary holds ask ids, not question text (`relay.py:217-244`). That agent has no reason to ask anything. |

## 2. Updated view of B and C

- **B.** B's round 1 argument about row shape is right, and it settles X-002 (B strength 2, B D3: "C4's terminal carries the prefix"). I now take B's shape for C-006. B's own concessions fix its two weak points: `[PUSH-SEEN]` goes, and the substring needle gives way to C's parsed reader.
- **C.** C's concessions 1 and 2 drop the unconditional non-Dispatch gate and the inclusion token. What remains of C is its test discipline: R1, the R2 boundaries, R4 (body and ledger both required), the C3 positive control and the U-007 fail-open fixtures. All of it fits any base.

## 3. New evidence

1. **C4's ask is a prefixed Dispatch row of the suite's own Run.** The worker terminal is `suite._terminal("c4-worker")` (`test_terminal_asks_real.py:295`). `_terminal` passes its argument as `--title` (`harness.py:314-316`), so any U3 prefix lands on it. The coordinator then makes that terminal a Dispatch worker of the suite's Run (`test_terminal_asks_real.py:327-331`).
2. **Every relay the suite runs is scoped to its own Run.** The ticker and the explicit passes run `asks relay --send --run {run_id}` (`harness.py:407-411`, `:419-424`), and so does the C5 automation (`harness.py:430-436`). So any rule that drops "paid-test rows of Run R" in a `--run R` sweep removes the suite's own C4 and C5 asks.
3. **The relay reads only `payload["asks"]`** (`relay.py:108`), and it passes only those rows to `store.observe` (`relay.py:180-186`).
4. **`store.observe` closes rows that are missing.** It sets any pending, in-scope row that is absent from a complete scan to `reply_observed` (`store.py:135-145`). A row is in scope when its `run_id` is None or the scan's Run (`:137`).
5. **A's "protects every existing reader" claim is weaker than I said** (A strength 5; B concession 4). The only Python reader of the sweep JSON `asks` key is `relay.py`. `superclaude observe` drops the key straight after parsing (`observe/sweepfile.py:262`). The remaining reader is the dashboard, named in a comment (`report.py:975`) and not found in this repo (UNVERIFIED).

## 4. Consistency check: C-006 "A+C" together with X-002 "B"

**These two choices cannot both hold.** Under C-006 A+C, a matching row leaves `asks` (A R15 moves exactly the rows whose title Run equals the row's Run). Under X-002 B, `own_project_asks` is unchanged, so it never sees that row (evidence 3). Each relay the suite runs is a `--run` sweep of its own Run (evidence 2), and C4's worker carries the prefix (evidence 1). Three things then fail:
- **C4.** The ask is never observed, so it is never relayed, and C4 fails on "not delivered" for a reason that has nothing to do with the model.
- **C5.** The automation's relay drops the same kind of row, so C5 can never pass.
- **Pending rows.** A row that was observed before U3 shipped, or before the title was read, is in scope for its own Run's scan. On the next complete scan it is absent from `asks`, so `observe` silently closes it as `reply_observed` (evidence 4; C U-008). C's proposed guard tests for exactly this, which shows the split creates the hazard.

**Combinations that are consistent:**

| Combination | Relay | `store.observe` | Extra machinery |
|---|---|---|---|
| (a) B's flag in `asks` + relay unchanged | none | none; U-008 cannot happen | person-facing report lines and count honour `test_session`; the dashboard must honour it too (UNVERIFIED reader) |
| (b) A's split + A R16 (relay re-admits own-Run `test_asks`) | `relay.py` + test | needs the U-008 regression test | Run id in the title is required (R16 matches on it) |
| (c) A/C split + C's inclusion token | token plumbing to every sweep call | needs U-008 | largest: a test switch in product code (C R8) |

**The smallest consistent design is (a).** Keep the row in `asks` with `test_session: true` (B D3), leave `relay.py` and `store.py` unchanged, and leave it out of the report's person-facing ask lines and count. Keep C's exclusion reason on the row and its U-007 fail-open fixtures (a missing, ambiguous or lookalike title is not flagged). Keep A's one-line count of hidden test asks (U-003) so the traffic stays visible. Option (b) is the fallback only if the dashboard turns out to be a reader that cannot honour a flag. A dashboard that ignores a flag shows test asks, which is a visible error. Option (b) instead risks silently closing a pending ask, and the flag cannot do that.

A free test the merged spec must carry, whatever the shape: build a sweep payload for Run R that holds a prefixed Dispatch ask for R, pass it through `relay.send` with a stub sender, and assert one send. This would have caught the inconsistency above.

## 5. Points where I still disagree with the round 1 majority

- **C-006.** The majority read is A+C. I now move to **B's shape with C's exclusion reason and A's count line**, for the reasons in section 4. This reverses my own round 1 entry.
- **X-002 = B holds only together with C-006 = B.** Any table that records C-006 A+C and X-002 B is internally inconsistent and must not reach the merged spec.
- **C-005.** I keep A's Run-bound title (`paid-test:<run id>:`, reusing `RUN_ID_RE`) at a lower confidence (55%). Under (a) the relay no longer needs it, but it still stops a title copied from another Run, or typed by a person, from hiding a real ask (seed constraint; C concession 2).
- **C-008.** C's position is "C alone" at 95%. I hold A+C: the scan of every file and the `EXEMPT` map are what keep the list current. C's mutation fixture makes the guard bite.
- **C-001.** One reader (A's shape, with `mailbox_arrival` as a wrapper) that applies C's validation. A second reader such as B's `mailbox_text` must not survive.

### Variant B Rebuttal

# Round 2 rebuttal: advocate for Variant B (refactorer lens)

## 1. Responses to criticisms of B

| Source | Criticism | Verdict | Reason and evidence |
|---|---|---|---|
| A r1 W1; C r1 W5 | R1 keeps a substring needle; R4 adds a second reader (`mailbox_text`) that slices from marker to marker | CONCEDED | `mailbox_arrival` today is two `in` tests on `str(block.get("content"))` (`tests/paid/timing.py:185-202`). F-1 gives a JSON body and a `msg_` id. One parser in A's shape with C R1's checks replaces both; `mailbox_text` is not written. |
| A r1 W2; C r1 W4 | R6 keeps `[PUSH-SEEN]`, a printed line | CONCEDED | `push_seen` reads assistant text only (`timing.py:148-156`), and C4 asserts on it (`test_terminal_asks_real.py:344-349`). Merged form in section 4. |
| A r1 W3; C r1 W7 | R9's gate ("one live case of a paid ask reaching a person") may never be met | CONCEDED | Replace it with A R10 (save the C4 worker's `worker-show` during the U1 rerun). The leak route stays UNVERIFIED (V1) in the PR body, not a blocker: the flag hides nothing unless the title matches. |
| A r1 W4; C r1 W6 | "Once" from the ledger proves one send, not one arrival | PARTLY | I keep the ledger checks (`store.py:174-178`, `:194-198`) and add the distinct-id count. New join in section 3 (evidence 3). Cost: B's deletion of C4's 90 s sleep no longer holds (section 4). |
| C r1 W6 | B drops C3's received-body negative | PARTLY | The printed-line helper `suggestion_relayed` still goes. A negative check on parsed messages plus C's positive control replaces it, because the ledger assertion cannot show that detection ran. |
| C r1 W7 | B leaves tagged rows in the relay's input while hiding them from the report | REFUTED for `--run`, PARTLY otherwise | Every suite relay is `--run`, and C4's worker carries the prefix (A r2 evidence 1-2), so tagged rows must stay relay input. Residual unscoped case: section 3, evidence 4. |
| A r2 §3.5; B r1 concession 4 | Other `asks` readers would show flagged rows | PARTLY | The only reader of the JSON `asks` key is `relay.py` (`relay.py:57`, `:108`). `observe` drops it (`observe/sweepfile.py:262`). But a reader neither side named does need the flag: section 3, evidence 1. |

## 2. Updated assessment of A and C

- **A.** A's rebuttal withdraws R16 and R17 and takes B's row shape (A r2 §4). What A still adds is the single parser shape (R1), the free title capture (R10), the self-maintaining scan with `EXEMPT` (R11) and, which I missed, "raises no `terminal_ask` row" (A R15). That clause is the one A requirement B's shape must take.
- **C.** C conceded the non-Dispatch gate and the token (C r1 concessions 1-2). Its test discipline (R1 validation, R2 boundaries, R4 body and ledger both, C3 positive control, U-007 fail-open, U-009 C0 hardening) fits any base, and I accept all of it. U-008 becomes a regression test that should stay green, not a guard against a hazard.

## 3. New evidence (read in this worktree)

1. **The classifier is a person-facing reader of the ask.** `_rule_terminal_ask` marks any row with an open ask as `waiting`, kind `a` (`src/superclaude/cli/sweep/classify.py:315-335`, rule order `:437`). That feeds the class counts (`classify.py:1085-1087`), `waiting_a` (`:1105-1107`), the JSON `rows[].class/waiting_kind/rule/evidence` (`report.py:921-928`) and `waiting.a` (`report.py:966-967`). It also feeds the Shift Brief, "Sessions waiting on a person" (`report.py:708-723`), the session table label `waiting (a)` (`report.py:636`), and the counts `/sc:sweep` prints (`skills/sc-sweep-protocol/SKILL.md:3`, `:15`). `observe` reads `class`, `rule` and `evidence` for `orca:` rows (`observe/sweepfile.py:188-197`, `:233-235`), and C4's worker is such a row. Hiding only the ask table, as B R9 says, would still show the C4 worker as waiting on a person in every one of these places.
2. **The flag cannot quarantine or leak into the ledger.** `payload_hash` hashes only `kind`, `question` and `options` (`store.py:60-67`), so adding `test_session` to an already-recorded ask causes no `conflict`. `observe` copies fields one by one (`store.py:112-124`), so the flag never enters `asks.json`.
3. **The ledger receipt is the transport id.** `orca_send` returns `result.id` or `messageId` as the receipt, or `"sent"` when there is none (`relay.py:163-169`), and `finish_relay` stores it (`store.py:196-198`). The harness can assert that the single received relay message's id equals `rows[0]["receipt"]`. That ties the mailbox witness and the ledger to one message. Whether the send-side id equals the `msg_` id in `check` is UNVERIFIED, so the U1 rerun must record both.
4. **Residual unscoped path.** Without `--run`, the sweep is not bound to a single Run (`commands.py:39-53`). `single_run` is then None (`relay.py:118-122`), and `observe` records the row with `run_id: None` (`store.py:121`). `pending_relays` keeps None-Run rows in scope for every Run (`store.py:158`). A complete later scan closes such a row first (`store.py:135-145`, before `relay.py:226`), but a coverage-unknown scan does not, so the next `--run X` pass could send a paid ask to X's coordinator. The same holds for any other Run's real ask today, so this is existing behaviour. Whether an unscoped host-wide sweep ever lists another Run's Dispatch rows is UNVERIFIED.

## 4. Verifying A's consistency claim, and the merged form

**A's claim holds.** The relay reads only `payload["asks"]` (`relay.py:108`) and passes `own_project_asks(payload)` to `store.observe` (`relay.py:180-186`). The suite's relays are all `--run R` (A r2 evidence 2, `harness.py:407-436`), and C4's worker carries the prefix (`test_terminal_asks_real.py:295`). So moving matching rows out of `asks` with `relay.py` unchanged means C4's and C5's asks are never observed or sent. A pending row already recorded would also close as `reply_observed` on the next complete scan of its Run (`store.py:135-145`). B's shape avoids all three outcomes.

**Not every reader is safe, though.** Readers and what each needs under B's shape:

| Reader | Needs the flag? | Merged rule |
|---|---|---|
| `relay.own_project_asks` / `store.observe` (`relay.py:108-114`, `:180-186`) | No (evidence 2) | Unchanged; C4 and C5 still relay |
| Report ask table `_asks` / `_open_asks` (`report.py:323-407`) | Yes | Flagged asks left out; one line "Asks from paid-test sessions not listed: N" (A U-003) with ask ids and the reason |
| Classifier `_rule_terminal_ask` (`classify.py:315-335`) | **Yes, and B missed it** | A flagged row does not fire `terminal_ask` and falls through to the next rule (A R15's clause). `_open_asks` iterates `r.row.asks` regardless of class (`report.py:326-328`), so the JSON `asks` row and the relay are unaffected |
| Counts, `waiting.a`, Shift Brief, session table, `/sc:sweep` counts, `observe` row facts | Fixed by the classifier rule | No separate change |
| `observe` `asks` key (`sweepfile.py:262`) | No | Dropped on read |
| Dashboard (comment at `report.py:977`) | UNVERIFIED, not in this repo | Reads the `test_session` field. A miss shows a test ask, which a person can see is wrong; it cannot silently close a pending row |
| Unscoped relay (evidence 4) | Optional | A free test pins today's behaviour. Add the one-line guard (drop flagged rows when `single_run(payload)` is None) only if that test shows the leak. That relaxes B's "`relay.py` has no diff" AC to "no diff on the `--run` path" |

Free tests: A's `relay.send` test (prefixed Dispatch ask for Run R, `--run R`, stub sender, one send). Also: a flagged row's class is not `waiting (a)` and its ask is absent from the Shift Brief; an already-pending flagged row stays pending (U-008); and U-007's missing, ambiguous and lookalike titles are not flagged.

**B's weaknesses, fixed in a merged form:**
- **`[PUSH-SEEN]`.** The brief keeps loop, timeout and `--ack` only. One parser, `timing.check_messages(path) -> [(time, msg_id, type, subject, body)]`, reads only successful `check` tool results (C R1). Relay = subject `Ask relay`, type `status`, exact first line `[ASK-RELAY] <id>`. Push = the first message whose subject is not `Ask relay` and whose body holds the worker's question. That is never a Bash `worker-start` result, which answers A's own concession 2. The push message's `type` value is UNVERIFIED (F-1 shows only `status`), so it is recorded in the U1 rerun. `push_seen` is deleted.
- **Substring needle.** `mailbox_arrival` becomes a wrapper (first relay message for the ask). C2 reads options from the parsed body. `mailbox_text` and `relay_text` are not kept. R1's fixtures stand, plus a cross-message negative.
- **R9 live-leak gate.** It becomes A R10: during the U1 rerun, save the C4 worker's `worker-list` and `worker-show`, and U3 starts only if the title begins `paid-test:`. V1 stays UNVERIFIED. If the title is lost, the flag matches nothing and nothing is hidden.
- **Ledger-only "once".** Pass = exactly one distinct relay `msg_` id for the ask (a replay of the same id counts once, `WORKER-CONTRACT.md:126`). A missing id is "unverified", never a pass (C). The ledger row must be `delivered` with `receipt` and `delivered_at` unchanged after the later pass and no `duplicate_possible`. Where the receipt is a `msg_` id, it equals the received id (evidence 3). Because a second send shows in the transcript only after the coordinator's next `check`, C4 keeps its 90 s wait with a new reason. I withdraw that row of B's dead-code table; every other row stands.

## 5. Where I still disagree with the round 1 majority

- **C-006 (majority A+C).** B's flag shape plus A's no-`terminal_ask` clause and count line, plus C's reason field and U-007 fixtures. A now agrees (A r2 §4). The split shape is inconsistent with an unchanged relay.
- **C-005 (majority A or A+C).** A plain `paid-test:` prefix limited to Orca Dispatch rows (60%). Under the flag shape a borrowed title only hides a row from the report; the relay still delivers the ask to its own coordinator (`relay.py:113-114`). That lowers the stakes A's Run-bound regex guards against, and it avoids the `paid-test:pending:` placeholder and a product import into the harness (A R14). A's form is acceptable if the implementer prefers it.
- **C-010 (C's advocate: A+C).** One paid rerun. U3 changes no relay path and the title read rides on the U1 rerun. The push `type` and the receipt-to-`msg_` id join (section 3) ride on it too.
- **X-003 (mixed).** B+C plus the receipt join from evidence 3. This is stronger than either the id count or the ledger alone, at no extra cost.
- **C-004 (majority B).** Agreed, with the C4 sleep row withdrawn (section 4).

### Variant C Rebuttal

# Round 2 rebuttal — C

## Position
Accept B's retained-row design, not C's inclusion token, with A's single reader and C's acceptance tests (A R1; B D3; C R1–R5). A classifier change is necessary but skipping only `terminal_ask` does not guarantee removal from every person-facing list; the free tests below must define that narrower promise precisely.

## 1. Responses to criticisms of C
| Criticism and debate point | Verdict | What changes or stays, with evidence |
|---|---|---|
| A round 1 weakness 5; B round 1 C1: non-Dispatch source gate confuses suite scope with host visibility (X-001, C-007) | CONCEDED | Withdraw C D3's mandatory non-Dispatch adapter and release block. Adopt A R10's supplied-title/observed-title capture; retain unknown-title safety (C R7). |
| A round 1 weakness 6; B round 1 C2; both rebuttals: inclusion token creates production machinery (X-002) | CONCEDED | Withdraw C D3/R8's token and root/HOME eligibility matrix. Keep rows in `asks`, as B D3 requires; C4 then remains eligible without a relay exception. |
| A round 1 weakness 7; B round 1 C3; B round 2 C-010: two full paid runs (C-010) | CONCEDED | Drop C landable-work step 5 under the narrowed design. One full delivery rerun plus free combined sweep-to-relay tests replaces it; C R5's real-automation protections remain mandatory. |
| A round 1 weakness 7; B round 1 C4: source-key lookup burden (S-002) | CONCEDED | Prefer A's unit structure and direct paths, retaining C's per-case tests rather than its notation (A U1–U3; C per-case acceptance table). |
| B round 1 C5: test-specific contract sentence (X-004) | CONCEDED | Withdraw the addition in C D2/R3. Narrow the suite's claim, not the production obligation (B D2/R8). |
| B round 1 C6: no deletion inventory (C-004) | CONCEDED | Adopt B section 3, adjusted for the parsed reader and retained duplicate-observation window; remove obsolete print readers, readiness marker and tail, not C R2's structured failure evidence. |
| A/B round 1 shared A-005; both rebuttals: actual leak route is unproved | CONCEDED | C D3 treated an assumed route as established. Metadata capture proves title propagation, not that the reported leak is fixed; keep the route UNVERIFIED (A U-3; B V1/R9). |
| A round 2 response to C weakness 3 and C-008: C's inventory can become stale | PARTLY | Add A R11's continuing discovery scan with reasoned exclusions. Keep C R6's branch-level checks and mutation with another marker still present; file-wide marker presence is not sufficient. |
| B round 1 strength 3; A round 2 consistency check; B round 2 assessment: C creates the missing-row settlement hazard (C-006, U-008) | PARTLY | The flag shape avoids deliberate removal, so no new store logic is justified. Refute retiring the regression test: an accidental shared-list filter can still remove the row; absence closes pending rows (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/store.py:135–145; C R7). |
| A/B round 2: splitting `asks` while leaving relay unchanged breaks delivery (C-006, X-002) | CONCEDED | Withdraw my round 1 A+C split/routing preference. The relay consumes only `asks` and observes that list (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/relay.py:108–114,180–186). |
| Both rebuttals accept strict evidence but add ledger uncertainty checks (C-002, X-003) | PARTLY | Add stable receipt/time and rejection of `duplicate_possible` (B R2–R3); keep distinct transport identities, same-message validation and missing-id failure (C R1/R4). Neither witness replaces the other. |

## 2. Updated assessment after A's and B's defenses
- **A:** Its reversal to the flag design resolves the split/unchanged-relay contradiction; keep A R1's shared reader, R10's capture during the existing rerun and R11's continuing discovery. Withdraw A R16/R17, but retain C R7's pending-row guard and exact-title safety tests (C-006, X-002, X-004).
- **B:** Its parser, push-marker and classifier concessions remove substantial gaps in B R1/R4/R6/R9. Its smaller product surface is now the better base. Its plain-prefix defense still tolerates hiding a real ask, which C R7 forbids; delivery to a coordinator is not a substitute for a correct person-facing report (C-005; B D2–D3).
- **Both:** Keep C R1–R5 and R6's branch mutations. Treat receipt-id equality and the push envelope's precise type as UNVERIFIED until captured; do not add an unconditional equality/type assertion based on an assumed schema (C R1/R3; /home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/relay.py:163–169).

## 3. New evidence not established in earlier rounds
1. **A shared report helper is a dangerous filter location.** The human ask table calls `_open_asks`, and JSON `asks` calls the same helper. Filtering it globally would defeat the retained-row design even with no relay diff (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/report.py:323–328,357–363,970–997). Filter the human projection, not the raw enumeration.
2. **The earlier waiting rule can bypass B's new guard.** Non-null `agent_wait` returns `waiting (a)` before `terminal_ask`; the person-wait table explicitly includes waiting rules other than `terminal_ask` (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/classify.py:290–300,432–437; /home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/report.py:410–417). Whether C4 actually supplies non-null `agent_wait` is UNVERIFIED. A blanket skip must not erase unrelated genuine freeze/fence evidence either (C R7; classifier rules at :301–311 and :432–437).
3. **C5 is not another prefixed Dispatch case.** It explicitly has no Dispatch and starts an ordinary marker worker. A/B's claim that a Dispatch-only split necessarily removes C5 is too broad; that requires C's withdrawn broader filtering. This does not rescue splitting C4 (/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/test_terminal_asks_real.py:366–392; C R7–R8).

## 4. Concrete risks and required free guards for the converged design
These are proposed free acceptance tests, not tests executed here. “False pass” means a broken implementation appears correct; “false fail” means correct delivery or a genuine ask is rejected.

| Risk | Required free guard and evidence |
|---|---|
| **False pass: a real ask is flagged by a copied prefix, stale handle, wrong Run or worktree-wide match.** | Mix synthetic and real Dispatch asks plus a person-started transcript in one worktree. Wrong-Run, missing/null/non-string, conflicting, ambiguous and lookalike titles must retain the real ask in human output and classification. Run-bound identity is stronger than the bare prefix (A R14–R15; C R7). A genuine Dispatch deliberately given the exact reserved title remains indistinguishable by title alone: UNVERIFIED provenance, not a solved identity guarantee. |
| **False fail: filtering the shared helper starves C4's relay.** | Drive real classification → JSON → unchanged relay with a flagged own-Run ask; assert raw `asks` retains body/id/flag/reason, human ask list omits it, and a stub sender receives it exactly once. Also test `project_key` present and absent: `orca:` alone does not override a foreign non-null project key (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/relay.py:108–114; C R4). |
| **False pass: an existing pending ask silently becomes answered, or flag introduction quarantines it.** | Observe an unflagged pending row; rescan identical payload flagged, then unflagged, under complete and unknown coverage. Assert pending, no conflict, same receipt/time after delivery, and real reply alone settles it. Flag is outside the payload hash; missing rows settle (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/store.py:60–67,127–145; C R7). |
| **False pass: no `terminal_ask`, but synthetic waiting labels/counts still reach a person.** | Flagged fixtures with null and non-null `agent_wait`, plus fallback/coverage-unknown states; inspect ask table, wait table, Shift Brief, session labels, JSON waiting lists and counts. Preserve independent genuine blocking evidence. The earlier-rule counterexample is verified above; its live occurrence is UNVERIFIED (C R7; /home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/classify.py:290–311,432–443). |
| **False fail: ordinary no-Dispatch C5 disappears, or harness sending rescues its automation.** | Keep an unflagged transcript-only ask relayable with the ticker disabled; make harness `relay_pass` raise during a stubbed C5. Require received body, busy facts, automation evidence and cleanup (C R5; /home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/test_terminal_asks_real.py:366–462). |
| **False pass: the report is clean but an unscoped backlog reaches another coordinator.** | Two-pass fixture: first observe a flagged ask without a single Run, then scan Run X with unknown coverage and no current ask. Pin whether the stub sender receives it. None-Run pending rows are eligible; the flag is not persisted. Actual host-wide acquisition is UNVERIFIED (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/store.py:112–124,150–159; /home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/relay.py:225–239). Do not claim relay quarantine with unchanged relay/store. |
| **False pass/fail: transport duplicates are hidden, or FIFO replay is overcounted.** | Same message twice counts once; two identities fail; absent id, echo-only and ledger-only fail; valid no-echo passes. Add a late second-check fixture: no later observation is not proof of no second message (C R1–R4; B R3). C5 currently waits 90 seconds, not an observed check barrier (/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/test_terminal_asks_real.py:433–438). |
| **False pass: unknown consumers still display flagged asks.** | Contract fixture for raw JSON flag/reason and retained question; repository report tests inspect the human projections. Dashboard compliance needs its own reader test and is UNVERIFIED here (B R9; C R7). A backend flag alone cannot prove every external view hides it. |

### C0–C6: what still depends on a person-facing view
None of the revised paid delivery passes proves presentation to a person (C D2). Free tests must separately protect ordinary human views and the synthetic exclusion; do not make every isolated-suite row invisible.

| Case | Required free check under the flag design |
|---|---|
| C0 | Own ask id must appear in an accepted sender result; empty/failed summaries cannot pass. Exercise precheck with retained synthetic raw asks, not report counts (C R4; C case C0). |
| C1 | Ordinary no-Dispatch marker remains in human output and raw asks; no echo still passes delivery. Nudge stays pending, answer settles, title-flag transitions do not settle (C R4/R7; C case C1). |
| C2 | Ordinary selection remains human-visible with original options; received-body order is checked independently of report/ledger order (C R3–R4; C case C2). |
| C3 | Negative suggestion/quote remains absent while a positive control in the same sweep survives both classification and raw relay input; empty filtered scans cannot pass (C case C3). |
| C4 | Flagged Dispatch is absent from actionable ask output but remains raw relay input; structural push and status relay are distinct; repeat pass sends once (A R6; C R1/R4/R7; C case C4). |
| C5 | No-Dispatch worker remains detectable in its isolated sweep; ticker-disabled observer and forbidden-send guard prove no rescue. No claim that Dispatch title skipping tests this branch (C R5; source in new evidence 3). |
| C6 | Mixed real/synthetic neighboring rows retain separate ids; answer one without settling the other; preserve two received bodies and replay accounting (C R4/R7; /home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/test_terminal_asks_real.py:465–491). |

## 5. Remaining disagreements by point id
- **C-005:** Reject B's claim that a bare prefix is harmless because relay still works. A real ask hidden from the human view violates C R7; require A's Run-bound check plus C's fail-open identity fixtures, with the exact-title provenance limit stated.
- **C-006 / X-002:** Accept retained rows and unchanged relay/store, but not “all person-facing readers fixed” from a `terminal_ask` guard alone. Earlier waiting rules and shared report enumeration require the combined tests above (new evidence 1–2).
- **C-007 / A-005:** Title preservation can gate implementation, not establish the actual leak route. Ship only the demonstrated title/report behavior and keep broader symptom coverage UNVERIFIED (A R10; B V1; C R7).
- **X-003 / C-004:** Retaining a 90-second sleep does not itself prove a later mailbox observation. Keep distinct-id and ledger checks, with a bounded observed-check criterion or explicit incomplete evidence; do not silently accept an unobserved second send (C R1/R4; B R3).
- **C-008:** Accept A+C, not C alone or file-level pins alone: continuing discovery plus per-branch mutation is required (A R11; C R6). **C-010:** accept one paid rerun only with the free composed-path guards; no second full rerun merely for the discarded token (C R5/R7; B R9).

Read-only debate review completed; no tests, paid runs or source changes were performed. Live title provenance, external dashboard behavior and unscoped acquisition remain UNVERIFIED as specified above.

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md` (22 findings: 9 ADDRESSED, 13 UNADDRESSED; HIGH 4, MEDIUM 6, LOW 3). Convergence was blocked until Round 3.

## Round 3: Final Arguments

### Variant A Final Position

# Round 3 final argument: advocate for Variant A (architect lens)

Units: U1 = suite proves delivery from parsed `check` results; U2 = marker coverage for skills (no finding touches it); U3 = title flag in the sweep.

## 1. Resolutions of the 13 unaddressed findings

### HIGH

**INV-004 (keepalive lines before the envelope) -> U1 requirement.** The single reader takes the tool-result text, drops every leading line that parses as a JSON object with `"_keepalive": true`, and parses the rest as one document. The envelope is `{"ok": true, "result": {"runId", "deliveryId", "messages", ...}}` (attempt-3 coordinator transcript `c4482e41-...jsonl`, grep of `\"ok\": true,\n  \"result\"`); messages sit under `result`, not at the top. A remainder that still does not parse is counted in the case notes as `unparsed_check_results: N`; it is never a pass and never silently skipped. Free test: three fixtures cut from that transcript (22, 10 and 3 keepalive lines, at 10:53:29, 11:04:31, 11:15:18) each yield the relay message; a fixture with a broken remainder yields no message and one unparsed count.

**INV-006 (ack rule lost with `[PUSH-SEEN]`) -> U1 requirement.** The brief drops the copy-first-line procedure and the `[PUSH-SEEN]` line (`harness.py:78-85`) but keeps one type-independent sentence: "After handling every message of a delivery, acknowledge that delivery with `--ack <deliveryId>`, whatever its subject or type." A delivery is a FIFO batch replayed until `--ack` (`WORKER-CONTRACT.md:126`), so C4's lone push batch must be acked before its relay can appear. Free test: a pin on `COORDINATOR_BRIEF` that it contains `--ack` and "every message of a delivery", and contains neither `[PUSH-SEEN]` nor "copied exactly". Live diagnostic (notes only, no new assert): the reader returns `deliveryId`, so the case notes record any delivery id seen in 3 or more successive check results as `unacked_delivery`, which turns a missing ack into a named cause instead of a plain timeout.

**INV-009 (the "later pass unchanged" check in C5) -> U1 requirement.** The later-pass check applies only to stand-in cases (C1, C2, C4, C6): after delivery, `delivered_within_limit` calls `suite.relay_pass()` once when `suite.stand_in` is true, then asserts the ledger row keeps `delivered`, the same `receipt` and `delivered_at`, and no `duplicate_possible`. In C5 the harness relays nothing (`harness.py:421-422`), the automation ticks every 300 s (`timing.py:251`) and C5 waits 90 s (`test_terminal_asks_real.py:433-438`), so C5 asserts the distinct-id count and the ledger state only, and records `later_pass: not exercised in C5`. The ledger is the authority for "no second send" (a second send must pass `begin_relay`, which rewrites `delivered_at`); the id count covers only the window the transcript shows, and the spec says so. Free tests: C's stub that makes `relay_pass` raise in C5 stays green; a stand-in fixture shows the later pass leaves the row unchanged.

**INV-015 (C4's ask is on a `transcript:` row, not a titled Dispatch row) -> U3 requirement, and a correction.** Mechanism: the harness starts every session with plain `claude` (`harness.py:170-174`), not the ccsession wrapper, so no tab-map entry exists under `$XDG_STATE_HOME/ccsession/orca-tabs` (`probes.py:984-1016`); path A never matches because `session_join` is the terminal handle `assigneeHandle` (`probes.py:575`, `classify.py:766`). So the tail stays unjoined and becomes `transcript:<sid>` with `orca=None` (`classify.py:1018-1036`), while the `orca:<dispatch>` row has `asks=()` (`classify.py:1006`).
- **Suite's isolated-HOME sweep** (`asks relay --run R` under `prefix()`, `harness.py:407-436`): the ask sits on an untitled `transcript:` row. Its only reader is the relay, which must deliver it. The flag never acts here, and must not need to.
- **A person's real-HOME sweep:** transcripts are read only from `Path.home()/.claude/projects` (`probes.py:2066-2069`), so the isolated-HOME ask does not exist there at all. What a person can see of Run R is the titled `orca:` Dispatch row, which can only show "waiting on a person" through `waiting_signal` when `agentWait` is non-null (`classify.py:290-300`); that value has never been captured non-null (`probes.py:529-533`, UNVERIFIED).
- **So the flag acts on `orca:` rows in the classifier, not on the C4 ask table.** A flagged `orca:` row skips both `waiting_signal` and `terminal_ask` (this also settles INV-016); the report's ask filter still applies to any flagged row that does carry asks, for a future ccsession-launched harness.
- **U3 free fixtures must model both shapes:** (1) isolated shape: untitled `transcript:` row holding the ask plus an `orca:` row with no asks -> relay sends once, nothing flagged; (2) real-HOME shape: `orca:` row titled `paid-test:<R>:c4-worker`, `asks=()`, non-null `agent_wait` -> not `waiting (a)`, counted on the test-session line; (3) titled `orca:` row with a joined tail -> ask absent from person-facing lines, present in raw `asks`, relayed once.
- **Gate:** the U1 rerun already saves the C4 worker's `worker-list`/`worker-show` (A R10); it also saves one read-only real-HOME `superclaude sweep --json` taken while C4's worker waits. If that sweep shows no person-visible row for Run R, the U3 sweep skip has nothing to act on and is closed as not reproduced; only the title capture is kept.

### MEDIUM and LOW

- **INV-001 (C0 sender uses the real ledger) -> U1.** The C0 sender prompt runs `suite.net_command("send")` (`harness.py:430-436`), which carries `SUPERCLAUDE_ASK_LEDGER`, instead of the bare command at `test_terminal_asks_real.py:171`. C0 then asserts its own ask id in the suite ledger (C U-009). Free test: the sender prompt contains the suite ledger path. The orphan Run-R row in the owner's real ledger is harmless, because `pending_relays` keeps only the scan's Run or Run-less rows (`store.py:150-160`); the PR body names it for manual cleanup.
- **INV-002 (coordinator title cannot hold the Run id) -> ACCEPTED RISK.** The coordinator is not a worker-list row, so it has no `orca:` row, and its transcript is isolated-HOME, so a real-HOME sweep never reads it (`probes.py:2066-2069`). Its false Dispatch ask is already avoided by the spec file (`test_terminal_asks_real.py:312-317`). This stops being acceptable if a real-HOME capture shows a coordinator row.
- **INV-005 (what "successful" means) -> U1.** Counted = a `tool_result` that is not `is_error`, whose `tool_use_id` joins to a Bash tool use matching `\borchestration\s+check\b` (same style as `timing.py:176`), whose envelope has `ok is true` and a list `result.messages`. `timedOut`, `cancelled` and `connectionLost` do not gate a message that is present; `replayed` is recorded. Free fixtures: an `is_error` "The user doesn't want to proceed" result, `ok: false`, and a relay body quoted by a non-check Bash command all give no arrival.
- **INV-014 (content as string or list) -> U1.** The reader accepts a string or a list of `{type: "text", text}` blocks joined in order; one fixture per form.
- **INV-016 (earlier `waiting_signal` rule) -> U3.** Settled under INV-015: a flagged row skips `waiting_signal` and `terminal_ask`; `blocked_contract`, `orca_exit_proof` and `fenced` stay ahead and unchanged (`classify.py:432-437`). Free fixtures: flagged row with non-null `agent_wait` is not `waiting (a)`; flagged row with fenced evidence is still fenced.
- **INV-017 (ESC may delay a claimed delivery) -> ACCEPTED RISK with a note.** Arrival is the first appearance of the message id; notes record that appearance's `replayed` flag, and a limit failure says so. Attempt 3 shows arrival after both interrupts (C4 61 s, C5 415 s, F-2). Not acceptable once a rerun fails the limit with `replayed: true` on first appearance.
- **INV-019 (C3 positive control costs a worker) -> U1, cause removed.** The positive control is a free fixture (suggestion, quote and marker in one transcript). Paid C3 adds no worker; it asserts that its sweep read the C3 transcript completely (row present, coverage complete) and relayed nothing, so the 1.0 USD admission (`harness.py:64`) is unchanged.
- **INV-020 (later gates never ran live) -> spec wording.** The spec claims only that the printed line no longer decides a case. The U1 rerun lists each first-time gate (C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement) and reports each separately; a red there is a new finding, not a U1 defect, unless U1 code caused it.
- **INV-022 (title stability) -> ACCEPTED RISK.** The rule fails open. The rerun takes the `worker-show` capture twice (at the ask and at case end); if the prefix changes between them, the U3 title source must change.

## 2. Consensus points that no longer hold

- **A round 2 evidence 1 / B round 2 section 4 ("C4's ask is a prefixed Dispatch row") is false** (INV-015). X-002 (relay unchanged) still holds, now for a simpler reason: no shape could have removed C4's ask, so the relay must not be touched. C-006 (flag in `asks`) holds, but its main person-facing effect moves to the classifier on `orca:` rows. C-010 (one paid rerun) holds only if that rerun also takes the read-only real-HOME sweep capture. C-003 (drop `[PUSH-SEEN]`) holds only with the type-independent ack sentence. F-1 ("one JSON string") is corrected by INV-004. No other point fails.

## 3. Final recommendation

- U1: one reader of `check` results (str or text-block list; keepalive lines dropped; `ok` true; joined to an `orchestration check` Bash call; `is_error` ignored) returning time, delivery id, message id, subject, type, body, replayed.
- U1 pass: subject `Ask relay`, exact first line `[ASK-RELAY] <id>`, `0 <= seconds <= 600`, exactly one distinct message id, missing id = unverified, plus ledger `delivered` with receipt.
- U1 later pass only in stand-in cases (C1, C2, C4, C6); C5 states it is not exercised there.
- U1 brief: loop, timeout, and "ack every delivery whatever its type"; no echo rule, no `[PUSH-SEEN]`; C4 push = first non-relay message holding the worker's question.
- U1: C0 sender uses the suite ledger; C3 positive control is a free fixture; B's dead-code table applies.
- U1 rerun saves `worker-list`/`worker-show` twice and one read-only real-HOME sweep during C4.
- U2: A's scan of every skill and command file with an `EXEMPT` map, plus C's per-branch mutation fixtures.
- U3 (only if the real-HOME capture shows a person-visible Run-R row): Run-bound title `paid-test:<run id>:<name>`; flag on the row in `asks`; flagged rows skip `waiting_signal` and `terminal_ask`; one count line; relay and store unchanged.
- U3 free fixtures: isolated shape, real-HOME shape, joined shape, fail-open titles, pending row stays pending.
- Accepted risks named in the PR body: INV-002, INV-017, INV-022, the C5 automation route (A-005), the dashboard reader.

**Base document: B**, because its retained-row shape, unchanged relay and store, and dead-code table already match the merged design, so the merge mostly adds A's unit grouping and C's tests instead of deleting text.

### Variant B Final Position

# Round 3 final argument: advocate for Variant B (refactorer lens)

Units as in A: U1 = suite proves delivery from parsed `check` results; U2 = marker coverage; U3 = title flag in the sweep. Every cite below was read in this worktree or in the attempt-3 evidence during this round.

## 1. The 13 unaddressed findings

### HIGH

**INV-004 (keepalive lines) -> AGREE with A, plus one correction.** Attempt-3 coordinator transcript: 7 `check` results start with `{"_keepalive"...`, 320 keepalive-to-keepalive joins, and 0 keepalive lines after an envelope, so "drop leading keepalive lines, parse the rest" matches the evidence. Correction: the envelope is `{"id": "<uuid>", "ok": true, "result": {"runId", ...}}` (3 results open with `{\n  "id": "86fcb42b-..."`). That top-level `id` is a request id. The reader takes message ids only from `result.messages[].id` and never the top-level `id`. Free test: A's three cut fixtures, plus one where only the top-level `id` is present, which yields no message.

**INV-006 (ack lost with `[PUSH-SEEN]`) -> AGREE with A's brief sentence. Replace A's "seen 3 or more times" diagnostic with an exact one.** The model folds the ack into the next wait: 10 of 23 check commands are `check --ack delivery_X --wait ...`, and the next envelope carries `"acknowledged": "delivery_5f300b43505f"` (the C4 push batch). So the reader also returns `result.acknowledged`, and the case notes give `unacked_delivery: <id>` for any delivery that carried messages and is never named in a later `acknowledged`. That is exact, it adds no new assert, and it removes A's arbitrary threshold. Free test: a brief pin (contains `--ack` and "every message of a delivery"; contains neither `[PUSH-SEEN]` nor "copied exactly"), plus a fixture pair with an acked and an unacked delivery.

**INV-009 (later-pass check in C5) -> AGREE with A.** I verified: the ticker skips when `stand_in` is false (`harness.py:419-422`), `TICK_S = 300` (`timing.py:251`), and C5 sleeps 90 s and then calls `relay_count` (`test_terminal_asks_real.py:433-438`). The later pass runs in C1, C2, C4 and C6 only, and C5 records `later_pass: not exercised`. C5's old `relay_count` line becomes the distinct-id count from the parsed reader, as in B's dead-code table.

**INV-015 (C4's ask is on a `transcript:` row) -> AGREE with A's mechanism. CORRECT A's gate and narrow where the flag acts.** Verified: sessions start with `<prefix> claude ...` (`harness.py:170-174`). Path A compares `session_join` (= `dispatch.assigneeHandle`, `probes.py:575`) with the Claude session id (`classify.py:766`), so it never matches a terminal handle. Path B needs a ccsession tab entry (`classify.py:776-781`). The tail therefore becomes `transcript:<sid>` with `orca=None` (`classify.py:1018-1036`), and the `orca:` row gets `asks=()` (`:1006`). A real-HOME sweep reads tails only from `Path.home()/.claude/projects` (`probes.py:2066-2069`). Three corrections to A:
- **The sweep reads no title today.** `title` has zero hits in `classify.py`, `probes.py` and `report.py`. The only captured title is `terminal.title` = `"issue-504-... · Claude Code"` (`tests/sweep/fixtures/captured-worker-show-1.json:169`), which suggests Claude Code rewrites it. U3 therefore includes a `parse_worker_show` field (`probes.py:560-600`) whose path the U1 capture must confirm.
- **Run R is in a person's sweep only by `--run R`, a bound Run, or a ledger Run in scope** (`commands.py:384-406`, `probes.py:1442-1474`). There is no `superclaude sweep --json`: the command is `superclaude sweep run [--run] [--root] [--output]` (`commands.py:338-364`). The U1 rerun takes two read-only captures under the real HOME while C4's worker waits: (a) `superclaude sweep run --root <main checkout>` with no `--run` (what a person gets), and (b) the same with `--run R` (upper bound). Both outputs go under `<root>/.dev/sweeps/`.
- **The flag acts only on the classes that capture (b) shows for Run-R rows.** It may suppress `terminal_ask`, the `agent_wait` (a) branch and the ready-Task (b) branch (`classify.py:290-311`). It never touches `blocked_contract`, `orca_exit_proof`, `fenced` or the frozen-contract (b) branch, which are not asks. A whole-rule skip of `waiting_signal`, as A proposes, would also hide frozen-plan evidence. A suppressed row ends in `fallback` with the evidence "paid-test session" and is counted on the one test-session line.
- **The U3 gate is two conditions.** The prefix survives in `terminal.title` in both captures, AND capture (b) shows a person-visible Run-R row. If either fails, U3 closes as not reproduced. A's three fixture shapes stand.

### MEDIUM and LOW

- **INV-001 -> AGREE with A's fix (C0 uses `net_command("send")`). DISAGREE that the orphan is harmless: this is HIGH.** `env_prefix` keeps the real XDG folders (`harness.py:156-167`). The C0 sender's `--run R` scan therefore observes into the owner's real `asks.json` (`store.py:36-42`). A complete scan closes every pending owner row whose `run_id` is None as `reply_observed` (`store.py:135-145`). An incomplete scan leaves those rows pending, and `pending_relays(R)` then sends them to the throwaway coordinator (`store.py:158`, `relay.py:225-239`). Either way a real Run-less ask can be lost. Whether this happened before is UNVERIFIED. Free test: every harness command that runs `superclaude asks relay` (relay-shell export, `net_command`, C0 prompt) names the suite ledger. With the fix, C0's "one distinct id" holds (the probe's two ids came from two ledgers).
- **INV-002 -> AGREE, accepted risk.** Every session starts with the isolated `HOME` (`harness.py:330`), so a real-HOME sweep never reads the coordinator's tail. The acceptance ends if capture (a) or (b) shows a coordinator row.
- **INV-005 -> AGREE with A.** One addition: the `\borchestration\s+check\b` join also covers the folded form `check --ack X --wait`.
- **INV-014 -> AGREE with A.**
- **INV-016 -> Resolved by my INV-015 narrowing**, not by A's whole-rule skip. Free fixtures: a flagged row with non-null `agent_wait` is `fallback` and not `waiting (a)`; a flagged row with fenced evidence stays fenced; a flagged row with a frozen contract stays waiting (b).
- **INV-017 -> AGREE, accepted risk.** The notes record `replayed` and `acknowledged` on first appearance. The acceptance ends when a limit failure shows `replayed: true` on first appearance.
- **INV-019 -> AGREE with A.** The positive control is a free fixture, and paid C3 asserts complete coverage plus "nothing relayed".
- **INV-020 -> AGREE with A.** The spec wording claims only that the printed line no longer decides a case, and each first-time gate is reported separately.
- **INV-022 -> AGREE, accepted risk, folded into the U3 gate above.** The `· Claude Code` suffix makes this likelier than LOW, but the rule fails open.

## 2. Consensus points that no longer hold

- **F-1 / C-001:** "messages have `id`" holds, but the envelope also has a top-level request `id`. The reader must name `result.messages[].id`.
- **A r3 INV-001 "harmless orphan":** false (section 1). C U-009 stands only together with the ledger fix.
- **A r2 evidence 1 / B r2 section 1 ("C4 is a prefixed Dispatch ask"):** false, as A says. X-002 (relay unchanged) still holds. A's r2 free test (prefixed Dispatch ask, one send) models a shape not seen live, so it stays only as the "joined shape" fixture.
- **B r2 section 4 table (classifier needs the flag on `terminal_ask`):** it matters only for the joined shape. For real-HOME rows the relevant branches are `agent_wait` and ready-Task, and only if the capture shows them.
- **C-010 (one paid rerun):** holds only with the two real-HOME sweep captures and the title captured twice.

## 3. Final recommendation

- U1 reader: str or text-block content; leading keepalives dropped; `ok` true; joined to an `orchestration check` Bash call (with or without `--ack`); `is_error` ignored. It returns time, `deliveryId`, `acknowledged`, `result.messages[].id`, subject, type, body and `replayed`.
- U1 pass: subject `Ask relay`; exact first line `[ASK-RELAY] <id>`; `0 <= s <= 600`; exactly one distinct message id (a missing id = unverified); ledger `delivered` with a receipt.
- U1 later pass in C1, C2, C4 and C6 only; C5 records "not exercised".
- U1 brief: loop, timeout, and "ack every delivery whatever its type"; no echo rule, no `[PUSH-SEEN]`. Notes record `unacked_delivery` from `acknowledged`.
- U1 harness hygiene: every `asks relay` call, C0 included, uses the suite ledger (pinned by a free test). The C3 positive control is a free fixture. B's dead-code table applies.
- U1 rerun: `worker-show` captured twice, plus `sweep run` real-HOME captures with and without `--run R` during C4.
- U2: A's scan with `EXEMPT` plus C's per-branch mutation fixtures (unchanged).
- U3 only if the title survives AND capture (b) shows a person-visible Run-R row: read `terminal.title`, use a Run-bound `paid-test:<run id>:<name>`, and keep the flag on rows in `asks`.
- U3 suppresses only the capture-shown ask classes (`terminal_ask`, the `agent_wait` (a) branch, the ready-Task (b) branch). The row ends in `fallback` with "paid-test session"; there is one count line; relay and store are unchanged.
- U3 fixtures: isolated, real-HOME and joined shapes; fail-open titles; a pending row stays pending; fenced and frozen-contract rows unaffected.
- Accepted risks in the PR body: INV-002, INV-017, INV-022, A-005 (C5 automation's real-HOME tails are untitled), the dashboard reader. Out of scope: relay passes also write `last_scan` to the owner's real Run ledger (`SUPERCLAUDE_RUN_LEDGER` is unset; `sweep/ledger.py:388-407`); filed as a one-line follow-up.
- Where this differs from A: INV-001 severity and reason; the exact ack diagnostic; the message-id source; the capture command and its two forms; a narrowed flag scope instead of a whole `waiting_signal` skip.

**Base document: B.** Its retained-row shape, unchanged relay and store, and dead-code table already match the merged design, so the merge adds A's unit grouping and C's tests rather than deleting text.

### Variant C Final Position

# C — final QA argument

**Verdict:** Use B as the base, with the mandatory corrections below. INV-001 is HIGH, not a harmless orphan. The four original HIGH findings have workable design resolutions; none should be accepted merely because the last run contained an arrival. Free tests below are requirements, not tests executed in this review.

## Evidence key
All paths are absolute; references below give source lines or a bounded transcript fragment.
- H = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/harness.py`.
- T = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/test_terminal_asks_real.py`.
- S = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/store.py`.
- L = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/relay.py`.
- K = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/classify.py`.
- P = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/probes.py`.
- R = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/report.py`.
- W = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/commands.py`.
- M = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/timing.py`.
- J = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/ledger.py`.
- E = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/attempt-3/transcripts/c4482e41-bf11-423c-b16d-9ffff13a5b08.jsonl`; only small matching fragments were printed.
- D = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/.dev/brainstorms/20261204-relay-harness-prints-ask-relay/adversarial/diff-analysis.md`, F-1–F-4; F-4 remains explicitly unverified.
- V = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/.dev/tasks/done/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/results.md`, lines 14–32.
- F = `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/sweep/fixtures/captured-worker-show-1.json`, lines 159–169.

## 1. Decisions where A and B differ
“False pass” includes wrongly declaring the sweep safe; “false fail” includes rejecting valid delivery or hiding a genuine actionable state.

| Point | Choice, verified reason | A's risk; chosen B/corrected risk | Required free guard |
|---|---|---|---|
| INV-001 severity and C0 ledger | **B: HIGH; adopt `net_command("send")`.** H:156–167 preserves real XDG; H:252–253/330 applies that prefix to the sender; T:169–174 supplies no ledger override; S:36–42 selects real XDG by default. S:135–145 can close missing Run-less rows; S:150–159 and L:225–241 can send eligible ones to the test Run. | A's “harmless” assessment falsely passes host-state safety; B correctly identifies possible loss, not proof loss happened. Merely checking a command substring can falsely pass isolation; requiring this sender to send without excluding the ticker can falsely fail because another sender won. | Resolve the generated sender environment through `store_path` with both default and custom XDG, plus an inherited wrong ledger override; all suite relay entry points must select the suite ledger. Use temporary owner/suite ledgers and complete/unknown scans; owner bytes and sender calls must remain unchanged. Serialize C0 sending and require its own ask in the sender's successful `relayed` result. |
| INV-006 ack diagnostic | **B's `result.acknowledged`, but call absence `ack_not_observed_in_capture`, not proven `unacked`.** E:79 explicitly acknowledges the preceding push delivery; E:43 acknowledges a delivery in a timed-out, empty result. | A's three-replay threshold misses a once-seen unacked batch and can falsely accuse a batch later acknowledged. B's field avoids that threshold, but a truncated capture can still falsely accuse an ack that happened outside it. Neither diagnostic may decide delivery success. | Fixture sequence: push-only batch, ack in the next empty/timed-out check, then relay; replay three times then ack; EOF before ack; failed ack; ack-only check. Retain acknowledgments even when there are no messages, and label incomplete observation honestly. |
| INV-004 / C-001 message identity | **B: only non-empty string `result.messages[].id`.** E:70 has a top-level request UUID; E:32/47 have nested message ids. | A's unspecified id source risks a request UUID falsely proving delivery or making one replay look like two messages. B must not replace a missing message id with the request id or receipt; invalid identity remains unverified rather than an apparent pass. | Top-level id only fails; valid nested id passes without an echo; same message in two delivery envelopes counts once; two message ids for one ask fail; wrong type, split-message marker/subject and wrong ask fail. |
| INV-015 sweep capture and two forms | **B's syntax and two scopes, with safe output placement.** W:338–364 defines `superclaude sweep run`, not `sweep --json`; W:388–406 chooses bound/ledger Runs without `--run`; P:1463–1474 also applies project scope. | A's nonexistent command falsely fails the gate; explicit Run only can falsely pass a claim about normal discovery. B's two forms distinguish discovery from forced scope, but failed/incomplete captures must not be called “not reproduced.” Default output also updates the observer's latest report and trims history (W:441–451). | Command-runner fixture verifies both `superclaude sweep run --root <project-root> --output <capture-folder>` and the same with `--run R`; `<capture-folder>` is a dedicated subfolder of that root's `.dev/sweeps/`. Check success, scope, project admission and coverage; simulate absent Run, binding failure and incomplete reads. These are remote read-only probes but write local reports (W:431–435), not zero-write commands. |
| INV-016 narrowed title flag | **B's branch-specific suppression, not A's whole-rule skip; do not force every flagged row to fallback.** K:290–311 combines agent wait, frozen contract and ready Task in one rule; K:432–442/457–465 then permits working/finished/other rules. | A's blanket skip hides genuine frozen-plan waiting: a false clean sweep. B's narrowed form preserves it, but an unconditional fallback would wrongly erase later working/finished states. Suppressing only `terminal_ask` falsely passes while agent-wait rows still appear (R:410–417). | Flagged non-null agent wait and capture-demonstrated ready Task lose only their synthetic actionable reason; flagged frozen/blocked/fenced states remain; flagged otherwise-working row stays working; ordinary real asks and unrelated neighbors retain labels, counts and questions. |

## 2. INV-001: the C0 sender really can reach the owner's ledger
- **Path and access verified, not inferred from HOME.** Current shell inspection returned HOME `/home/coder` with no XDG-state or ask-ledger override; read/write checks found `/home/coder/.local/state/superclaude/asks.json` readable and its file and parent writable by the current account. No ledger contents were read or modified. H:156–167 therefore directs this environment's C0 sender to that real ledger through S:36–42; an inherited explicit override could change the target, which is why the test must cover it.
- **Both read and write are possible through the normal command.** The sender runs `--send` (T:171); `_scan` calls `observe` (L:175–186), which reads, closes eligible absent rows and writes atomically (S:102–146). With complete coverage a missing pending Run-less owner ask can be closed; with incomplete coverage an eligible unsent Run-less ask can instead reach the throwaway coordinator (S:135–159; L:225–241). Prior damage is **not established**.
- **Smallest ask-ledger fix:** replace C0's embedded bare relay command with `suite.net_command("send")` (H:430–436 already sets isolated HOME, suite ask ledger and Run). Keep the relay shell's explicit export (H:306–309); no production store change or permission broadening is needed. Test actual path resolution and untouched temporary owner state, not only presence of the variable name.
- **U-009 needs a sender witness, not just a row.** T:178–187 currently accepts summary key words; the ticker also sends (H:419–424), and delivered rows are excluded from `pending_relays` (S:75–82/158). A delivered suite row alone cannot prove the fresh sender sent. Exclude concurrent ticker sending during C0's opportunity and inspect that sender's successful result for its own ask id; fixtures cover empty/failed summaries and a ticker-only delivery. Separately, setting only the ask ledger does **not** isolate the Run ledger: J:388–408 and L:223–224 still permit a real `last_scan` write. Record that existing side effect as an explicit scope exclusion, not “all state isolated.”

## 3. Disposition of all 13 findings
| Finding | Final disposition and evidence-backed acceptance/free test |
|---|---|
| INV-001 | **Mandatory HIGH fix**, section 2. Host ledger safety blocks the paid rerun until the isolation guard passes. |
| INV-002 | **Accepted limited risk.** Coordinator precedes Run creation (H:292–302), but isolated HOME plus P:2066–2069 keeps its transcript out of a real-HOME sweep. Free fixture models both HOMEs; the two real-HOME captures must report any coordinator row. Such a row reopens this decision; no invented valid Run title for the pre-Run terminal. |
| INV-004 | **Mandatory HIGH parser fix.** E:32 starts with escaped keepalive objects before the envelope; E:70 distinguishes request id from result. Strip only leading lines decoding to objects with `_keepalive is true`, then parse the entire remainder. Use the verified 22/10/3-prefix relay examples and a corrupt remainder; corruption yields no arrival and a diagnostic, never silent success. |
| INV-005 | **Define the guard.** Require non-error `tool_result`, `tool_use_id` joined to an actual Bash check command, `ok is true`, result object and message list; no message means no arrival. Record timeout/cancel/connection/replay fields, but a present valid message is still mailbox evidence. E:43 shows empty timeout plus ack. Free fixtures cover errors, empty results, flags with/without messages and quoted check text; a bare regex substring in an `echo` is not a command witness (M:205–213). |
| INV-006 | **Mandatory HIGH brief fix.** Keep loop/timeout and acknowledge every handled delivery regardless of subject/type; remove both print demands (H:73–86). E:79 acknowledges the preceding push before receiving the relay. Brief pin plus the push→ack→relay fixture protects FIFO progress; diagnostic as section 1. |
| INV-009 | **Mandatory HIGH scope correction.** Later-pass unchanged state/receipt/time and no `duplicate_possible` apply to stand-in cases C1/C2/C4/C6. C5's 90 seconds (T:433–438) is shorter than M:251's 300-second tick and cannot prove another automation pass. Record C5's later pass as unexercised; ticker-disabled observer and raising `relay_pass` stub must pass (H:419–424). |
| INV-014 | **Parser requirement.** Accept string or ordered text-block list without stringifying dictionaries; join text fragments without inventing newlines. Equivalent string/list fixtures, split text fragments and unsupported-block fixtures protect against false misses or fabricated content (M:189–200 currently stringifies content). |
| INV-015 | **Corrected route; gated U3.** E:79 says `Handle: transcript:...`; K:1018–1039 gives that row no Orca title, while K:1006 leaves an unjoined Orca row ask-free. Test isolated transcript-only, real-HOME Orca-only and genuinely joined shapes. Read title through the observation parser (P:560 onward; F:169 shows its candidate field), but do not invent a join or switch session launchers just to make the fixture pass. |
| INV-016 | **Mandatory branch guards**, section 1. Check all human projections and JSON waiting lists/counts, not merely the ask table; preserve raw asks (R:323–328/970–997). |
| INV-017 | **Accepted observation risk.** ESC kills an in-flight wait (T:323–325/385), while V:20–21 records later arrivals. First observed appearance, including replay, sets arrival time; do not backdate a delayed replay. Free interrupted-check→replay fixture counts one id; record first-appearance replay and reopen if this causes a live timing failure. |
| INV-019 | **Remove added paid cost.** Positive control stays in the free composed detection/classification/relay fixture; paid C3 adds no control worker and must prove complete coverage of its actual sessions (T:268–279; H:64). Empty, missing-transcript or coverage-unknown negatives cannot pass. |
| INV-020 | **Narrow the promise.** V:17–22 and T:123 establish where runs stopped, not that later gates pass. One rerun must separately report nudge/answer, C2 pending, C4 one-row, C5 automation history and C6 independent settlement (T:217–235/260–261/351–355/439–441/487–491). Free per-case fixtures remain; new live failures are reported, not waived because the old print failure disappeared. |
| INV-022 | **Accepted fail-open risk, not lifetime proof.** F:169 does not establish title propagation or stability. Capture supplied/observed title at ask and end; changing/missing/wrong-Run titles must restore actionable visibility in a free fixture. Require successful captures and a person-visible Run-R row before U3; two snapshots still do not prove lifetime stability. |

## 4. Consensus that still needs correction
- **C-001:** A and B's final pass bullets omit the agreed message `type == status`; retain it, the exact subject/first-line checks in the same message, and actual-command joining. A quoted `orchestration check` is not sufficient. Evidence: E:32/47 and L:143–151; reusable command-position guard M:205–213.
- **C-006 / X-002:** Keep raw enumeration unchanged; `_open_asks` serves both human output and JSON (R:323–363/970–997). Filter only human projections and annotate retained rows; compose classification→JSON→unchanged relay with a stub sender, plus pending→flagged→unflagged tests under complete/unknown coverage (S:60–67/127–145). No claim of relay quarantine.
- **C-007 / A-005 / C-010:** Title preservation alone does not demonstrate the leak; failed or incomplete capture is “unverified/deferred,” not “not reproduced” or “fixed.” A complete successful capture with no actionable row permits “not reproduced in this capture” only. The dashboard and untitled real-HOME automation route remain explicit unverified exclusions (R:975–977; D:A-005).
- **X-003 / C-004:** A sleep plus no second observed id proves no duplicate only in that observed window; unchanged ledger proves no second accepted harness send through that store, not absence of a future transport duplicate. Add a late-check duplicate fixture and record the observation window; C5 explicitly does not exercise a second automation tick (T:356–362/433–438; S:75–82/163–198).
- **U-009:** C0's own ledger row is necessary but not sufficient to prove its fresh sender; apply section 2's sender/ticker guard. B's unconditional fallback claim also needs the section 1 correction (K:432–465).
- **Unresolved HIGH:** None in this amended design, conditional on adopting the mandatory guards; INV-001 remains an execution blocker until its free tests pass. Accepted risks are INV-002/017/022, external dashboard behavior, unproved automation leak coverage and the existing Run-ledger side effect. A genuine session deliberately given the exact reserved Run-bound title is indistinguishable by title alone; accept that provenance limit explicitly, not as a solved identity guarantee (D:C-005/U-007).

## 5. FINAL merged recommendation
- U1: one check-result reader, string/text-block handling, leading keepalive removal, valid envelope/command join and visible parse diagnostics; ids only from `result.messages[].id`.
- Pass requires same-message `status` + `Ask relay` + exact `[ASK-RELAY] <id>` first line, valid timestamp, `0 <= seconds <= 600`, one distinct id and delivered ledger receipt; no id or ledger-only evidence never passes (D:F-1; S:194–198).
- Harness prints the validated received body into evidence/output; retire print-based readers per B, retain grace and structured failure notes; owner presentation remains unproved (T:108–137; D:F-2/F-3).
- Keep the generic check/ack loop, drop both print demands, record acknowledgments and observation limits without treating missing captured ack as proven transport failure.
- C0 uses the existing isolated relay command, verifies untouched temporary owner state and proves its own sender's result without ticker competition; disclose separate Run-ledger writes.
- Stand-in cases check a later pass and stable ledger state; C5 forbids harness rescue and explicitly leaves another automation tick unexercised; transport once-only claims stay window-bounded.
- C3 positive control is free; paid C3 requires actual complete coverage; retain each later C0–C6 gate and report it separately in one paid rerun.
- U2 combines A's continuing skill/command scan and reasoned exclusions with C's branch-local mutation guards, including delegated pause instructions; no file-wide marker shortcut (D:C-008).
- During that rerun capture titles twice plus successful real-HOME default-scope and explicit-Run sweeps into dedicated report subfolders; preserve scope/coverage evidence.
- U3 needs stable Run-bound title evidence and a demonstrated actionable row; unknown/ambiguous/wrong-Run titles fail open; never infer a title for an unjoined transcript.
- Keep asks raw and relay/store unchanged; suppress only demonstrated synthetic actionable branches in human views, preserve independent blocking/normal states, and emit one clearly defined test-session count.
- Gate the merge on free parser/isolation/composed-report→relay/pending-state tests, then the paid results; list accepted risks and deferred scope honestly instead of promising five green cases in advance.

**Base document: B**, because its retained-row design and deletion inventory need the least structural change while accepting A's grouping and C's stronger guards.

Review only: no tests, paid runs, source edits, ledger writes or Git writes were performed; capture-based title/leak behavior remains unverified until the specified rerun.

## Scoring Matrix

Winner = the approach the debate settled on after Round 3 (a letter with "+" means the base approach plus the named graft). Confidence is calibrated: no 100% because no point was conceded by all three in every round.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L2 | A (grouping by landable unit) with B's tables | 75% | All three round 1 tables name A as part of the winner; A's U1/U2/U3 grouping maps to PRs. |
| S-002 | L1 | B (compact, paths inline) | 70% | A and C both concede the key-lookup burden of C; B is shortest per fact. |
| S-003 | L2 | B+C (dead-code table and per-case table) | 85% | A's round 1 table lists A+B+C; B and C tables answer different implementer questions. |
| S-004 | L1 | A+B (numbered unverified claims) | 70% | Numbered, tied to requirements; C's bullets are harder to track. |
| C-001 | L2 | C's validation in A's single-reader shape | 90% | F-1 shows ids and shape exist; INV-004 and INV-005 add keepalive stripping and the command join. |
| C-002 | L3 | B+C | 90% | C's 0..600 s boundaries and body-plus-ledger rule, B's `duplicate_possible` and stable receipt; INV-009 limits the later-pass check to stand-in cases. |
| C-003 | L2 | A+C (no `[PUSH-SEEN]`, type-independent ack sentence) | 90% | B conceded in Round 2; INV-006 shows the ack rule must survive. |
| C-004 | L2 | B (dead-code inventory), C4 sleep kept with a new reason | 90% | B withdrew the sleep row in Round 2 (later duplicate window). |
| C-005 | L2 | A (Run-bound title) with C's fail-open fixtures | 70% | A and C favour it; B kept a plain prefix at 60% and accepted A's form as acceptable. The one dissent. |
| C-006 | L2 | B (flag in `asks`) with A's count line and C's reason field | 90% | A reversed in Round 2 after verifying that a split would starve C4 and C5 (`relay.py:108`, `store.py:135-145`). |
| C-007 | L2 | A (R10 capture in the U1 rerun) plus B's two sweep captures | 85% | B's live-leak gate was conceded unprovable; Round 3 added real-HOME sweep captures with and without `--run`. |
| C-008 | L3 | A+C (scan with EXEMPT plus per-branch mutation fixtures) | 85% | All three accepted both halves by Round 2. |
| C-009 | L2 | C (negative check plus free positive control) | 80% | Paid C3 adds no worker (INV-019). |
| C-010 | L2 | B (one paid rerun) with extra captures | 80% | C dropped its second rerun; the rerun also saves titles and sweeps. |
| C-011 | L1 | A+B (B's text, A's pin test, C's limit wording) | 80% | All three wording proposals are compatible. |
| X-001 | L2 | A (isolated HOME means only Orca rows can reach a real sweep) | 85% | C conceded; Round 3 refined which row type each sweep sees (INV-015). |
| X-002 | L2 | B (relay and store unchanged) | 90% | A verified the split breaks C4 and C5; no shape could remove C4's ask because it is a `transcript:` row. |
| X-003 | L3 | B+C (message ids from `result.messages[].id`, ledger stable) | 85% | F-1 gives ids; Round 3 fixed the id source and the ack diagnostic. |
| X-004 | L2 | B (no contract change) | 90% | C withdrew its S14 sentence. |
| A-001 | L3 | QUALIFY (arrival is evidence; failure notes separate missing, late, malformed) | 85% | F-2 shows arrival in 5 of 5 failing cases but None earlier. |
| A-002 | L1 | ACCEPT with limit (claim worded as coordinator's mailbox) | 90% | Issue Done-when allows harness or relay script. |
| A-003 | L2 | ACCEPT | 90% | `check` and `--ack` are tool actions; INV-006 added the ack rule. |
| A-004 | L3 | QUALIFY (capture the title twice before U3) | 85% | F-4 unverified; fail open. |
| A-005 | L2 | QUALIFY (leak route unproven; U3 gated on a person-visible Run row) | 85% | A U-3 and B V1 mark it unverified; C conceded. |

## Invariant Probe Resolution (Round 2.5, closed in Round 3)

| Finding | Severity after Round 3 | Resolution agreed by all three advocates |
|---------|------------------------|------------------------------------------|
| INV-004 keepalive lines before the envelope | HIGH | Drop leading `{"_keepalive":true,...}` lines, parse the rest; message ids only from `result.messages[].id`; corrupt remainder is counted and never a pass |
| INV-006 ack lost with `[PUSH-SEEN]` | HIGH | Brief keeps one type-independent ack sentence; diagnostic from `result.acknowledged` |
| INV-009 later-pass check cannot run in C5 | HIGH | Later pass only in stand-in cases (C1, C2, C4, C6); C5 records "not exercised" |
| INV-015 C4's ask sits on a `transcript:` row | HIGH | Relay unchanged; the flag acts on `orca:` rows in the classifier on capture-shown branches; U3 gated on real-HOME captures |
| INV-001 C0 sender uses the owner's real ledger | HIGH (raised in Round 3) | C0 sender runs `net_command("send")` (suite ledger); free isolation test; Run-ledger write named as a scope exclusion |
| INV-002, 017, 022 | LOW to MEDIUM | Accepted risks with a stated reopening condition |
| INV-005, 014, 016, 019, 020 | MEDIUM or LOW | Resolved by requirements (command join, string or text-block content, narrowed classifier flag, free positive control, per-gate reporting) |

## Convergence Assessment
- Points resolved: 23 of 24 with a unanimous final approach; 24 of 24 with a majority
- Alignment: 96%
- Threshold: 75%
- Status: CONVERGED (taxonomy gate passed; invariant gate passed after Round 3: 0 HIGH UNADDRESSED remain at the level of the agreed resolutions; the resolutions are specifications and are not yet proven in code)
- Unresolved points: C-005 (one advocate keeps a plain `paid-test:` prefix at 60%, and accepts the Run-bound form as acceptable)
- Position changes worth recording: C-006 moved from "A+C" (round 1 majority) to B's retained-row shape in Round 2; X-002 stayed B; C withdrew its non-Dispatch gate, inclusion token, second paid rerun and contract sentence; B conceded `[PUSH-SEEN]`, the substring needle and the live-leak gate; A conceded its text tail, the ledger fallback and R16/R17.
