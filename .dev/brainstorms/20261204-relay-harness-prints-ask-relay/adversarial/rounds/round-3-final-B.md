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
