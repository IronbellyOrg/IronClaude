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
