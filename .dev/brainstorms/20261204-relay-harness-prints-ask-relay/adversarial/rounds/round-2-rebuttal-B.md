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
