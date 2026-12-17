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
