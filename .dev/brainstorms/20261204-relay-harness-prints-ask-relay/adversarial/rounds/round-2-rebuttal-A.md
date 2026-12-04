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
