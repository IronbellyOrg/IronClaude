# Issue 1142 requirements: the paid relay suite proves the `[ASK-RELAY]` message arrived, not the coordinator's wording

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant B -->
<!-- Merge date: 2026-12-04T10:16:00Z -->

<!-- Source: Base (original, modified) — purpose rewritten around the agreed claim; definitions added per Change #15 -->
## 1. Purpose, outcome and claim

The paid suite in `tests/paid/` has seven cases: the pilot C0, then C1 to C6. Today a case passes only when the model coordinator copies the line `[ASK-RELAY] <ask id>` into its own reply text (`tests/paid/test_terminal_asks_real.py:108-137`). In the last run the coordinator never printed that line, although every relay message reached its mailbox (F-2, F-3). So the cases failed on the model's wording, not on the relay.

Terms, each defined once here:

- The rule under test is S14 (the terminal ask rule, `src/superclaude/core/WORKER-CONTRACT.md:139-141`: an open worker question must reach the person within 10 minutes).
- A worker asks either through an `AskUserQuestion` selection or through a `DECISION NEEDED:` line, the marker that WC-20 requires (the contract rule that a worker needing an answer ends its message with that marker line, `WORKER-CONTRACT.md:67`).
- Every paid case runs inside one throwaway Run (an Orca orchestration session with one coordinator and its workers, id `run_<12 hex>`).
- A Dispatch row (a sweep row built from an Orca worker that has a Dispatch, row id `orca:<dispatch>`) differs from a `transcript:` row (a session the sweep saw only through its transcript).
- The coordinator reads its mailbox with `check` (the command `orca-ide orchestration check --wait --json`; its tool result is the coordinator's view of the mailbox).
- A delivery (the batch of messages one `check` returns, id `delivery_...`) is replayed until it is acknowledged with `--ack` (`WORKER-CONTRACT.md:126`).
- The relay records each ask in a ledger (the JSON file `asks.json` kept by `src/superclaude/cli/asks/store.py`, one row per ask id with `delivery`, `receipt` and `delivered_at`).
- A stand-in case (C1, C2, C4 or C6, where the harness ticker runs `asks relay --send` in place of the real automation) can run a later relay pass. C5 uses the real automation.
- U3 adds a flag (the field `test_session: true` plus an exclusion reason on a sweep row) to paid-test rows.

Outcome: the suite proves delivery from the received message itself, and the harness prints the line. Two smaller units travel with it: marker coverage for skills (U2) and a title-based skip of paid-test asks in the sweep (U3).

What the suite proves after this change: the real relay path delivers the exact ask body to the coordinator's mailbox within 10 minutes, once, and the harness prints the received body. What it does not prove: that a person saw the message. The exact wording is in D2. The suite also claims only that the printed line no longer decides a case; the later gates of C1 to C6 have never run live (INV-020) and are reported one by one (U1-R11).

<!-- Source: Base (original, modified) — section 7 replaced and moved up per Change #13 -->
## 2. Verified facts and what is still UNVERIFIED

Ids C-nnn, X-nnn, S-nnn and A-nnn name diff points in `diff-analysis.md`. INV-nnn ids name findings in `invariant-probe.md`. Both files sit next to this one. F-1 to F-4 come from `diff-analysis.md`; F-5 and F-6 come from the invariant probe and Round 3.

| Id | Verified fact | Source |
|---|---|---|
| F-1 | The `check` result holds `deliveryId` and a `messages` list. Each message has `id` (`msg_...`), `run_id`, `subject` (`Ask relay`), `type` (`status`) and a JSON-escaped `body` whose first line is `[ASK-RELAY] <ask id>`. F-5 corrects one point: the result is not always one JSON document. | attempt-3 coordinator transcript |
| F-2 | Attempt 3 recorded mailbox arrival for all five failing cases: C1 329.552 s, C2 217.215 s, C4 61.413 s, C5 415.474 s, C6 325.62 s, all under 600 s. Earlier attempts had no arrival for C1 (run 1) and C4 (attempt 2). | `results.md` |
| F-3 | The coordinator printed no assistant text for any relay in any attempt. The body shows only in tool results and thinking blocks. | `results.md` |
| F-4 | Not settled: `tests/sweep/fixtures/captured-worker-show-1.json:169` shows a title of the form `<name> · Claude Code`. Nothing ties it to `terminal create --title` (V1). | fixture |
| F-5 | A `check` result can start with `{"_keepalive":true,"_heartbeat":true,...}` lines before the envelope: 22, 10 and 3 lines in the attempt-3 results at 10:53:29 (C1), 11:04:31 (C2) and 11:15:18 (C4). The envelope is `{"id": "<uuid>", "ok": true, "result": {...}}`. The top-level `id` is a request id; messages sit under `result.messages`. The envelope also carries `acknowledged`, `replayed`, `timedOut`, `cancelled` and `connectionLost`. An interrupted `check` comes back as an `is_error` result. | INV-004, INV-005, `round-3-final-B.md` |
| F-6 | The attempt-3 C4 relay body reads `Handle: transcript:...`. The C4 ask sits on a `transcript:` row with no Orca data and so no title (`src/superclaude/cli/sweep/classify.py:1018-1036`); the unjoined `orca:` row has no asks (`classify.py:1006`). Cause: sessions start with plain `claude` (`tests/paid/harness.py:170-174`), so no join path matches. | INV-015, `round-3-final-A.md`, `round-3-final-B.md` |

Still UNVERIFIED, each with what settles it:

- **V1.** Whether a `--title` given at `terminal create` survives into the `worker-show` field `terminal.title`, and stays there for the life of the ask (INV-022). Settled by the two captures in U1-R11.
- **V2.** The `type` of C4's push message. Attempt 3 showed one push with subject `Question` and type `question` (INV-020), but no test pins it. Settled by the message the U1 rerun records (U1-R4).
- **V3.** Whether the ledger `receipt` equals the transport `msg_` id. `orca_send` falls back to the text `sent` when no id comes back (`src/superclaude/cli/asks/relay.py:163-169`, INV-007). The U1 rerun records both values and asserts no equality.
- **V4.** Where the fake paid-test asks named in the issue comment were seen (A-005). If they came from the C5 automation's real-HOME sessions, U3 does not cover them. Settled only by the capture gate in U3-R1.
- **V5.** The dashboard reader of the sweep JSON. It is not in this repository. Settled by reading the dashboard code.
- **V6.** Whether `plugins/superclaude/` mirrors the skill files U2 edits. The folder exists; its sync rule was not read. Settled by `make verify-sync` and a grep of the mirror during U2.
- **V7.** Whether an unscoped host-wide sweep (no `--run`) ever lists another Run's Dispatch rows. Settled by capture (a) in U1-R11.

<!-- Source: Base (original, modified) — D1 to D5 kept, updated per Changes #1, #8, #9, #10, #12 -->
## 3. Decisions D1 to D5

<!-- Source: Base (original, modified) — witness changed from a substring needle to the parsed reader per Change #1 -->
### D1. Relay print: option A, worded as "the harness prints the line"

The harness, not the relay script, produces the `[ASK-RELAY] <ask id>` line. It finds the relay message in a parsed `check` result (U1-R1), records the received body in the case evidence and prints it to the pytest output. No product code changes.

Reasons:

- The arrival is already measured and trusted: `tests/paid/timing.py:185-202` (`mailbox_arrival`) feeds C5's busy verdict (`timing.py:306-365`).
- Option B breaks a clean output: `superclaude asks relay --send` prints only its JSON summary (`src/superclaude/cli/asks/commands.py:61`), and C0 reads that summary (`test_terminal_asks_real.py:178-186`).
- Option B makes nothing visible to a person. The automation's agent is told to "report its output, nothing else" (`harness.py:453`), and nobody reads that report.
- Option B would rewrite contract sentences that tests pin word for word (`WORKER-CONTRACT.md:131` and `:151`, pinned in `tests/skills/test_worker_contract.py:310-311`).
- The relay body already starts with the line (`relay.py:128`). Delivery of that body is the fact under test.

A hybrid is rejected: it adds the cost of option B and buys no extra evidence.

<!-- Source: Base (original, modified) — B's text kept; A's pin test and C's limit wording added per Change #8 -->
### D2. What the suite proves, and how it says so

The module docstring of `test_terminal_asks_real.py` (today `:1-12`) carries this claim: "The suite proves that the real relay path delivers the exact ask body, first line `[ASK-RELAY] <ask id>`, once to the Run coordinator's mailbox within 10 minutes of the ask, and that the harness prints the received body. It proves arrival in the coordinator's mailbox, not that a person saw it. That step is the coordinator's per-type rule (`WORKER-CONTRACT.md:131`), and a mailbox alone is not an owner-visible relay (`WORKER-CONTRACT.md:141`). This suite does not test that leg."

- No change to `WORKER-CONTRACT.md`. S14 stays true for production; the suite narrows its own claim. The contract and its pinning tests stay unchanged.
- C5 still proves busy-coordinator delivery by the real automation: it sends during a measured busy window and the coordinator reads the message after that window (`busy_verdict`, `timing.py:306-350`). It does not prove exact network timing, because `delivered_at` is the relay-pass time.
- A free test pins two phrases in the module docstring: "coordinator's mailbox" and "not that a person saw it" (U1-R9).

<!-- Source: Base (original, modified) — plain prefix replaced by the Run-bound title, retained row, capture gate and narrowed classifier per Change #9 -->
### D3. The title source, the Run-bound prefix and the retained row

- Title: the harness titles every terminal `paid-test:<run id>:<name>`. The coordinator terminal is created before the Run exists (`harness.py:292`, then `run-create` at `:295-302`), so it uses `paid-test:pending:<name>`. That title never matches a Run and is an accepted risk (INV-002, section 8).
- Source: `terminal.title` from the `worker-show` reply the sweep already reads (allow list `src/superclaude/cli/sweep/probes.py:74`, parser `parse_worker_show` at `probes.py:560`). The sweep reads no title today, so U3 adds the field; its path is confirmed by the U1 capture. The tab map has no title (`src/superclaude/cli/sweep/models.py:232-236`), and a new probe would change the allow list.
- Match: a row gets the flag only when all three hold: the title matches `paid-test:<run id>:`, the row is an `orca:` Dispatch row, and the title's Run id equals the row's Run. A person-started session is never a Dispatch row, so a person cannot hide a real ask by typing the prefix.
- Retained row: a flagged row stays in `asks` and in the JSON, so raw enumeration is unchanged. `relay.py` and `store.py` get no diff on the `--run` path. The suite's own C4 ask sits on an untitled `transcript:` row in its isolated sweep (F-6), so the relay delivers it unchanged.
- Fail open: a missing, null, ambiguous, wrong-Run or lookalike title never sets the flag.
- U3 runs only after its gate (U3-R1).

<!-- Source: Base (original, modified) — files-only pin replaced by the scan with EXEMPT and per-branch guards per Change #10 -->
### D4. Finding and fixing the skills that lack the marker

- A scan test covers every `*.md` under `src/superclaude/skills/` and `src/superclaude/commands/`. It fails on any wait phrase that does not carry the marker instruction beside its pause branch and is not listed in an `EXEMPT` map with a reason.
- Each hit is sorted into one of three cases: (a) the pause already uses `AskUserQuestion`, which the sweep detects: no change; (b) the text never ends a main-session turn (a subagent prompt, a template, text for an issue body): no change; (c) a main-session turn ends on a person in plain prose: add the instruction "end the message with one line that starts exactly `DECISION NEEDED:` followed by the question".
- The sorted list and the reason for each hit go into the pull request body.
- Pattern of the live re-run: `(?i)wait (for|on) (the )?(user|approval|confirmation|response|person|owner)|until the (user|owner|person) (approves|confirms|answers)|approve the plan`. Over `src/superclaude/**/*.md` it matches 13 lines in 9 files, core docs included. B's earlier count of 11 lines in 7 files is corrected.

<!-- Source: Base (original, modified) — order and shared file updated per Change #12 -->
### D5. Three pull requests

U1 (the paid suite), U2 (the marker skills) and U3 (the sweep title flag). U1 lands first and is the only unit with a paid rerun. U2 is independent. U3 starts only after U1's rerun and the gate. U1 and U3 share only the harness title line, which ships in U1 (U1-R10). Each unit can be reverted alone.

<!-- Source: Base (original, modified) — flat R1 to R11 regrouped by unit per Change #12; each requirement rewritten per the change named in its tag -->
## 4. Requirements by unit

<!-- Source: Variant A, Section 2 (unit grouping) — merged per Change #12 -->
### U1: the suite counts delivery by the parsed relay message (tests/paid only)

<!-- Source: Variant A, Section 2 R1; Variant C, R1; Round 3 (debate), INV-004, INV-005, INV-014 — merged per Change #1 -->
### U1-R1. One reader of `check` results

What changes: add one reader in `tests/paid/timing.py` (A's name: `relay_messages(path)`). For each coordinator `tool_result` it:

- accepts content as a string or as an ordered list of `{type: "text"}` blocks joined in order;
- drops only leading lines that decode to objects with `_keepalive` true, then parses the rest as one document;
- counts the result only if it is not `is_error`, its `tool_use_id` joins a Bash call matching `\borchestration\s+check\b` (with or without `--ack`), `ok` is true and `result.messages` is a list;
- takes message ids only from `result.messages[].id`, never from the top-level request `id`;
- returns per message: time, `deliveryId`, `acknowledged`, message id, subject, type, body and `replayed`.

A remainder that does not parse is counted in the case notes as `unparsed_check_results: N`. It is never a pass and never silently skipped. `mailbox_arrival` becomes a thin wrapper on this reader. The substring needle and B's planned `mailbox_text` are not built.

Files: `tests/paid/timing.py`, `tests/paid/test_harness.py`.

AC: free tests on fixtures cut from the attempt-3 coordinator transcript (22, 10 and 3 keepalive lines, at 10:53:29, 11:04:31 and 11:15:18) each yield the relay message. A broken remainder yields no message and one unparsed count. A result with only a top-level `id` yields no message. An `is_error` result, `ok: false`, and a relay body quoted by a non-`check` Bash command yield no arrival. String and text-block forms give the same result.

<!-- Source: Variant C, R2 and R4; Base (original) R2 — merged per Change #2 -->
### U1-R2. The pass rule, with boundaries and two witnesses

What changes: `Suite.wait_relay` (`harness.py:526-533`) waits on the first relay message from U1-R1. `delivered_within_limit` (`test_terminal_asks_real.py:108-137`) passes only when both witnesses hold:

- the mailbox: one message has subject `Ask relay`, type `status` and the exact first body line `[ASK-RELAY] <id>`, all in the same message; its first appearance is at `0 <= seconds <= 600` from the worker's marker or tool-use time (`DELIVERY_LIMIT_S`, `harness.py:50`);
- the ledger: the row is `delivered` and has a `receipt`.

The harness then writes the received body to `notes["relay_message"]` and prints it once. `GRACE_S` (`harness.py:53`) stays: it lets a late arrival be measured, and it never extends the pass limit. On failure the message names the ask id, the mailbox seconds (or "none") and the ledger row, so "the model stopped polling" and "not sent" read differently.

Files: `tests/paid/harness.py`, `tests/paid/test_terminal_asks_real.py`, `tests/paid/test_harness.py`.

AC: a free stub-suite test replaces `test_harness.py:675-721`. A message at 600 s passes. A message at 600.x s, a negative time, a missing time and an unreadable transcript fail. A valid message with no assistant text passes. An assistant echo with no message fails. A ledger-only success and a body-only success fail. A valid-id message plus an id-less message for the same ask fails as "unverified". The failure text holds the ledger row's `delivery` value.

<!-- Source: Variant C, R1 and R4; Base (original, modified) R3; Round 3 (debate), INV-009 — merged per Change #3 -->
### U1-R3. "Relayed once": distinct ids plus a stable ledger, and a scoped later pass

What changes:

- Exactly one distinct `msg_` id per ask. A replay of the same id counts once. A missing id is "unverified", never a pass, and this holds for every relay message of the ask: one id-less message next to a valid one also fails.
- In stand-in cases (C1, C2, C4, C6) the harness runs one later relay pass after delivery. The ledger row must then keep `delivered`, the same `receipt` and the same `delivered_at`, with no `duplicate_possible` flag.
- C5 records `later_pass: not exercised in C5`. The harness relays nothing there (`harness.py:419-424`), and the automation ticks every 300 s (`timing.py:251`) against C5's 90 s wait (`test_terminal_asks_real.py:433-438`).
- C4 keeps its 90 s wait (`test_terminal_asks_real.py:357-359`) with a new comment: a second send shows in the transcript only at the coordinator's next `check`. The claim is bounded to the observed window, and the notes record that window.
- Every `relay_count(...) == 1` check (C4 at `:360-362`, C5 at `:436-438`) becomes the distinct-id count.

Files: `tests/paid/timing.py`, `tests/paid/test_terminal_asks_real.py`, `tests/paid/test_harness.py`.

AC: free tests: two distinct ids for one ask fail; the same id in two deliveries counts once; a stand-in fixture shows the later pass leaves the row unchanged; a late second-check fixture is reported as outside the window, not as "no duplicate". `grep -n relay_count tests/` returns nothing.

<!-- Source: Variant A, Section 2 R6 and R7; Variant C, R3; Round 3 (debate), INV-006 — merged per Change #4 -->
### U1-R4. The brief keeps the loop, the timeout and a type-independent ack; C4's push is measured from the received message

What changes: `COORDINATOR_BRIEF` (`harness.py:73-87`) and the comment above it (`:70-72`) are replaced. The new brief:

- loops on `orca-ide orchestration check --wait --timeout-ms 500000 --json`, with a Bash timeout of 600000 ms;
- says: "After handling every message of a delivery, acknowledge that delivery with `--ack <deliveryId>`, whatever its subject or type";
- says never stop and never answer a question.

The copy-first-line procedure and the `[PUSH-SEEN]` line are deleted. Today the only ack for a non-relay message sits inside the `[PUSH-SEEN]` sentence (`harness.py:84-85`), and an unacked delivery replays (`WORKER-CONTRACT.md:126`), which would hide C4's relay behind its push.

C4's push becomes the first non-relay message holding the worker's question in a parsed `check` result, never a Bash `worker-start` result. C4 stops calling `timing.push_seen` (`timing.py:148-156`). The 360 s bound is unchanged. The case notes record `unacked_delivery: <id>` for a delivery that carried messages and never appears in a later `acknowledged`, labelled "not observed in capture", not proof of failure. The rerun records the push message's `type` (V2).

Files: `tests/paid/harness.py`, `tests/paid/test_terminal_asks_real.py`, `tests/paid/test_harness.py`.

AC: the pin test `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` (`test_harness.py:622-642`) is replaced. It pins the loop command, `timeout of 600000 ms`, `--ack` and "every message of a delivery", and asserts the brief holds neither `[PUSH-SEEN]` nor "copied exactly". It keeps the checks for no model id, no absolute path and one use of `COORDINATOR_BRIEF`. Free fixtures: push-only delivery, ack in the next empty `check`, then the relay; an acked and an unacked delivery give the right `unacked_delivery` notes.

<!-- Source: Variant A, Section 2 R5; Variant C, per-case table C3; Base (original, modified) R4 and R5 — merged per Change #6 -->
### U1-R5. C2 and C3 read parsed messages; C3 gets a free positive control

What changes:

- C2 (`test_terminal_asks_real.py:253`) reads its option order from the parsed relay body of U1-R1, in order. A second message in the same delivery does not leak in.
- `suggestion_relayed` (the printed-line helper used at `:285`) is deleted.
- Paid C3 keeps the ledger "no row" assertion (`:284`). It adds that its sweep read the C3 transcript with complete coverage and relayed nothing.
- The positive control (a suggestion, a quote and a marker in one transcript) is a free fixture. Paid C3 adds no worker, so its 1.0 USD admission (`harness.py:64`) is unchanged (INV-019).

Files: `tests/paid/test_terminal_asks_real.py`, `tests/paid/timing.py`, `tests/paid/test_harness.py`.

AC: a free test on a two-message delivery returns the first ask's labels in order and none of the second ask's. The free positive control yields exactly one ask (the marker) and none for the suggestion or the quote. `suggestion_relayed` exists nowhere in `tests/`. A C3 run with incomplete coverage cannot pass.

<!-- Source: Variant C, R5 — merged per Change #7 -->
### U1-R6. C5 keeps its experiment intact

What changes: no harness `relay_pass` runs during C5, even when a message is missing. The only harness addition in C5 is read-and-print observation. The received-message reader works with the ticker disabled. Busy evidence is kept when an assertion fails. A missing or open busy window, a missing receipt, an unknown time or no automation run never becomes a pass.

Files: `tests/paid/test_terminal_asks_real.py`, `tests/paid/test_harness.py`.

AC: a free stub test makes `relay_pass` raise if C5 calls it. Another proves the observer finds the message with the ticker disabled. The existing busy-verdict negative fixtures stay green.

<!-- Source: Round 3 (debate), INV-001 — merged per Change #5 -->
### U1-R7. Harness hygiene: every `asks relay` call uses the suite ledger (HIGH, blocker)

What changes: the C0 sender runs `asks relay --send` with only `prefix()` (isolated HOME, real XDG folders, `harness.py:156-167`). So `store_path` falls back to the owner's real `asks.json` (`store.py:36-42`). A complete scan can then close the owner's pending Run-less rows as `reply_observed` (`store.py:135-145`). An incomplete scan can send them to the throwaway Run (`store.py:150-160`). Whether this happened before is UNVERIFIED.

- C0's sender prompt keeps the bare command at `test_terminal_asks_real.py:171`. The suite ledger reaches it through the session environment: `env_prefix` takes a `ledger` argument and `Suite.prefix()` passes the suite ledger (design-spec section 3.4, DD-11). It does not use `suite.net_command("send")` (`harness.py:430-436`), whose leading assignments may not match the suite's `Bash(uv run --project:*)` permission rule (UNVERIFIED).
- C0 finds its own ask id in the sender's accepted result, not just the summary keys. The ticker is kept out of C0's send window, so the fresh sender is the one that sends.
- A relay pass also writes `last_scan` to the owner's real Run ledger, because `SUPERCLAUDE_RUN_LEDGER` is unset (`src/superclaude/cli/sweep/ledger.py:388-407`). This existing side effect is a scope exclusion with a one-line follow-up (section 9).

Files: `tests/paid/test_terminal_asks_real.py`, `tests/paid/harness.py`, `tests/paid/test_harness.py`.

AC: a free test resolves every harness command that runs `superclaude asks relay` (relay-shell export, `net_command`, C0 prompt) through `store_path`, with default XDG, custom XDG and an inherited wrong override, and asserts the suite ledger each time. Temporary owner ledger bytes stay unchanged. Fixtures cover an empty summary, a failed summary and a ticker-only delivery for C0. The paid rerun does not start until these free tests pass.

<!-- Source: Base (original, modified) R7 — relay_count now replaced by the distinct-id count; mailbox_arrival kept as a wrapper per Change #1 -->
### U1-R8. Remove the printed-line helpers

What changes: delete `relay_lines`, `delivery_seconds`, `relay_count`, `suggestion_relayed` and `relay_text` (`timing.py:46-78`, `:132-140`), and `assistant_text_tail` with `TAIL_LINES` (`timing.py:389-405`). Keep `RELAY_PREFIX` (`timing.py:18`) for the exact first-line check, `options_in_order`, and `mailbox_arrival` as the U1-R1 wrapper.

Files: `tests/paid/timing.py`, `tests/paid/test_harness.py`, `tests/paid/test_terminal_asks_real.py`.

AC: `uv run pytest tests/paid -q` passes. The paid cases are skipped without their switches, and `uv run pytest tests/paid --collect-only -q` still lists 7.

<!-- Source: Base (original, modified) R8; Variant A, Section 2 R8 — merged per Change #8 -->
### U1-R9. The paid suite says what it proves

What changes: rewrite the module docstring of `test_terminal_asks_real.py` as in D2. Reword the `harness.py` module docstring (`:12-13`), the C5 comments about a "printed relay line" (`test_terminal_asks_real.py:443-444`), the `busy_evidence` test docstring (`test_harness.py:583-584`) and the docstring of `mailbox_arrival` ("the harness's relay witness; not proof that a person saw it").

Files: `tests/paid/test_terminal_asks_real.py`, `tests/paid/harness.py`, `tests/paid/timing.py`, `tests/paid/test_harness.py`.

AC: a free test asserts the module docstring contains "coordinator's mailbox" and "not that a person saw it". `grep -n "printed" tests/paid/test_terminal_asks_real.py` finds no pass-rule wording.

<!-- Source: Base (original, modified) R10 — Run-bound title per Change #9 -->
### U1-R10. Harness terminals carry the Run-bound title (ships in U1)

What changes: `Suite._terminal` (`harness.py:314-321`) passes `--title paid-test:<run id>:<name>`, or `paid-test:pending:<name>` before `run-create`.

Files: `tests/paid/harness.py`, `tests/paid/test_harness.py`.

AC: a free test drives `Suite._terminal` with a stub runner and asserts both title forms.

<!-- Source: Variant A, Section 2 R10; Round 3 (debate), INV-015, INV-020, INV-022 — merged per Change #9 and Change #12 -->
### U1-R11. Rerun evidence: title captures, sweep captures and per-gate reporting

What changes: during the one paid rerun the harness saves:

- the C4 worker's `worker-list` and `worker-show` replies, once at the ask and once at case end;
- two read-only real-HOME captures while C4's worker waits: (a) `superclaude sweep run --root <project root> --output <capture folder>` and (b) the same with `--run <R>`. The capture folder is a dedicated subfolder of that root's `.dev/sweeps/`. These commands read remote state but write local reports.

The rerun reports each first-time gate on its own line: C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement. A red there is a new finding, not a U1 defect, unless U1 code caused it.

Files: `tests/paid/harness.py`, `tests/paid/test_terminal_asks_real.py`, `tests/paid/test_harness.py`.

AC: a free command-runner fixture checks both capture commands and their output folder. After the rerun the four title files and two sweep reports exist in the evidence folder, and the run summary lists the five gates separately.

<!-- Source: Variant A, Section 2 U2; Variant C, R6; Base (original, modified) D4 — merged per Change #10 -->
### U2: turn-ending waits print the marker (skill and command text)

<!-- Source: Variant A, Section 2 R11; Variant C, R6 — merged per Change #10 -->
### U2-R1. Scan guard with `EXEMPT` and per-branch mutation fixtures

What changes: a new test under `tests/skills/` (A's name: `test_turn_end_marker.py`) scans every `*.md` under `src/superclaude/skills/` and `src/superclaude/commands/` with the D4 pattern. A hit passes only if the marker instruction sits beside its pause branch or the file and line are in `EXEMPT` with a reason. Delegated templates and references are in scope.

Seed list (union of the three variants and the live re-run, to be sorted into a, b or c):

- live re-run hits in skills and commands: `commands/coordinator.md:43`, `skills/sc-coordinator-protocol/SKILL.md:31` and `:104`, `skills/sc-brainstorm-protocol/SKILL.md:135`, `skills/sc-issue-protocol/refs/claim.md:201`, `skills/sc-issue-protocol/templates/launch-prompt.md:35`;
- C's confirmed sites: `skills/sc-brainstorm-protocol/SKILL.md:130-135` (question batch) and `skills/sc-auggie-review-protocol/SKILL.md:341-350` (remediation offer and sign-off);
- A's other lines: `skills/sc-cli-eval-protocol/SKILL.md:39`, `skills/sc-git-protocol/refs/submodule.md:48`, `skills/sc-troubleshoot-protocol/refs/report-template.md:171`, and `skills/sc-implement-protocol/refs/commit-step.md:98` (UNVERIFIED: the line read during this merge shows no wait phrase; settled by reading the file around that line);
- likely exempt (text for an issue body or a person-facing README): the four `sc-issue-protocol/templates/issue-*.md` files and `skills/ccsession-tag/README.md:1019`.

Files: new `tests/skills/test_turn_end_marker.py`.

AC: the test fails on an unlisted hit. A mutation fixture removes one branch's instruction while another marker stays elsewhere in the same file, and the test fails. `launch-prompt.md:35` (already compliant) passes.

<!-- Source: Variant A, Section 2 R12; Base (original, modified) R11 — merged per Change #10 -->
### U2-R2. Fix the case-(c) files

What changes: add the marker instruction to each case-(c) branch in `src/superclaude/` only. Fix only branches that really await a decision; non-interactive auto-proceed text and finished reports get no marker. Then run `make sync-dev` and `make verify-sync`. No `.claude/` path is staged. Check the `plugins/superclaude/` mirror (V6).

Files: the case-(c) files under `src/superclaude/skills/` and `src/superclaude/commands/`.

AC: U2-R1 passes. `make verify-sync` passes. `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py` pass. The PR body lists every hit with its case (a, b or c) and the reason.

<!-- Source: Base (original, modified) R9 — rewritten around the retained row, capture gate and classifier per Change #9 -->
### U3: paid-test rows are kept out of the person-facing views (gated)

<!-- Source: Round 3 (debate), INV-015 — merged per Change #9 -->
### U3-R1. Gate: start only on capture evidence

What changes: U3 starts only if both hold, read from the U1-R11 captures: the `paid-test:` prefix survives in `terminal.title` in both `worker-show` captures, and capture (b) shows a person-visible Run-R row. A failed or incomplete capture means "deferred", not "not reproduced". A complete capture with no actionable row allows only "not reproduced in this capture". If the gate fails, U3 closes as deferred and U1 and U2 land alone; the U1 title does no harm.

Files: none (a recorded decision in the U3 pull request or issue).

AC: the gate result, with the capture paths, is written in the issue before any U3 code is opened for review.

<!-- Source: Variant A, Section 2 R13 and R14; Base (original, modified) D3 — merged per Change #9 -->
### U3-R2. The title field and the flag on the retained row

What changes: `OrcaObservation` gains `title`, read from `terminal.title` in `parse_worker_show` (`probes.py:560`). A row gets `test_session: true` and an exclusion reason only under the three D3 conditions. One pattern carries the Run id (A's form: `^paid-test:(run_[0-9a-f]{12}):`); it reuses `RUN_ID_RE` (`probes.py:54`). The flagged row stays in `asks` and in the JSON. `relay.py` and `store.py` have no diff.

Files: `src/superclaude/cli/sweep/models.py`, `probes.py`, and the module that holds the pattern.

AC: parsing `captured-worker-show-1.json` yields its title. A harness-built title matches; `paid-test:` typed alone, `paid-test:` in the middle, another Run's id and `paid-test:pending:` do not. `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` pass unchanged. `git diff` shows no change to `relay.py` or `store.py`.

<!-- Source: Round 3 (debate), INV-015, INV-016 — merged per Change #9 -->
### U3-R3. The classifier suppresses only capture-shown ask classes

What changes: for a flagged row the classifier may suppress only the classes capture (b) shows for Run-R rows: `terminal_ask`, the `agent_wait` branch (a) and the ready-Task branch (b) of `waiting_signal` (`classify.py:290-311`). It never touches `blocked_contract`, `orca_exit_proof`, `fenced` or the frozen-contract branch (`classify.py:433-437`). A row with a suppressed class falls through to the next rule, so a working or finished row keeps its label.

Files: `src/superclaude/cli/sweep/classify.py`.

AC: free fixtures: a flagged row with non-null `agent_wait` is not `waiting (a)`; a flagged row with fenced evidence stays fenced; a flagged row with a frozen contract stays waiting (b); a flagged otherwise-working row stays working; an unflagged real ask beside it keeps its label.

<!-- Source: Variant A, Section 2 R15 (count line); Variant C, R7 (reason field) — merged per Change #9 -->
### U3-R4. Human projections are filtered; raw enumeration is not

What changes: the ask table, the waiting table, the Shift Brief, session labels and counts leave out flagged asks. The shared `_open_asks` enumeration (`src/superclaude/cli/sweep/report.py:323-328`) and the JSON `asks` list (`report.py:970-998`) are unchanged. The report prints one line: `Asks from paid-test sessions not listed: N`.

Files: `src/superclaude/cli/sweep/report.py`, tests under `tests/sweep/`.

AC: a free test shows a flagged ask absent from every human projection, present in the JSON `asks` list, and counted on the one line. `_waiting_a` (`report.py:410-417`) does not list a flagged row.

<!-- Source: Variant C, R7 (fail open, pending row); Round 3 (debate), INV-015 — merged per Change #9 -->
### U3-R5. Fail open, three row shapes, and pending rows stay pending

What changes: free fixtures model three shapes. (1) Isolated: an untitled `transcript:` row holding the ask plus an `orca:` row with no asks; the relay sends once and nothing is flagged. (2) Real HOME: an `orca:` row titled `paid-test:<R>:c4-worker` with no asks and non-null `agent_wait`; it is not `waiting (a)` and is counted on the test-session line. (3) Joined: a titled `orca:` row with a joined tail; the ask leaves the person-facing lines, stays in raw `asks` and is relayed once.

Files: tests under `tests/sweep/`.

AC: the three shapes pass. Missing, null, non-string, ambiguous, wrong-Run and lookalike titles leave the ask actionable. A pending ledger row stays pending through flagged and unflagged scans under complete and unknown coverage (`store.py:135-145`). A composed classify, JSON and unchanged relay test with a stub sender sends the joined-shape ask once. `uv run pytest tests/sweep tests/asks -q` passes.

<!-- Source: Base (original, modified) — section 3 table; C4 sleep row withdrawn per Change #3; reader rows updated per Change #1 and Change #4 -->
## 5. Dead code and text: deleted or kept

| Item | Where | Fate | Why |
|---|---|---|---|
| Copy-first-line procedure and `[PUSH-SEEN]` in the brief, and its comment | `harness.py:70-87` | Deleted (U1-R4) | The model's wording no longer decides any case; the ack sentence is kept in a type-independent form |
| Brief pin parts for the first line and reply-before-ack | `test_harness.py:622-642` | Replaced (U1-R4) | They pin the deleted rule |
| Tail capture `assistant_text_tail`, `TAIL_LINES`, `notes["coordinator_tail"]` | `timing.py:389-405`, `test_terminal_asks_real.py:118-127` | Deleted (U1-R8, U1-R2) | The ledger row explains a failure better (sent or not) |
| Tail test | `test_harness.py:645-672` | Deleted | It pins deleted code |
| "Missing line fails" test | `test_harness.py:675-721` | Replaced (U1-R2) | Its premise is reversed: a message with no printed line now passes |
| `relay_count` assert in the mailbox test | `test_harness.py:315` | Deleted | The function is gone |
| `relay_lines`, `delivery_seconds`, `relay_count`, `relay_text`, `suggestion_relayed` and their test | `timing.py:46-78`, `:132-140`; `test_harness.py:141-162` | Deleted; the test is rewritten on a `check` result transcript | Printed-line readers with no caller left |
| `"[ASK-RELAY]" in screen` as a ready signal | `harness.py:362` | Deleted | Nothing prints it on a screen any more; the other two signals remain |
| Grace time `GRACE_S` | `harness.py:53`, `:531` | Kept | A passing case pays nothing for it, and a late arrival becomes a measured number |
| C4's 90 s wait | `test_terminal_asks_real.py:357-359` | Kept, comment reworded (U1-R3) | A second send shows only at the next `check`; the claim is window-bounded |
| C5's 90 s wake wait | `test_terminal_asks_real.py:433-435` | Kept, comment reworded | The ledger check after the wake still needs the coordinator awake |
| `mailbox_arrival`, `busy_verdict`, `busy_facts`, `busy_evidence` | `timing.py:185-202`, `:306-386` | Kept; `mailbox_arrival` wraps U1-R1 | They are the delivery witness |
| C1's "source session not messaged" check | `test_terminal_asks_real.py:236-239` | Kept | It checks the worker side and does not depend on model wording |

<!-- Source: Variant C, per-case acceptance table — merged per Change #11, amended for the flag design and the Round 3 corrections -->
## 6. Per-case table C0 to C6

| Case | What a pass proves | False-pass risk | False-fail risk | Free guard |
|---|---|---|---|---|
| C0 | Costs and models resolve; a pending ask makes the precheck exit 0; the fresh sender sends this ask through the suite ledger within the startup bound. A pilot, not owner presentation. | Summary keys `relayed` and `skipped` seen on an empty or failed send; the ticker sends instead of the sender. | A permission or startup failure read as a relay failure. | U1-R7 ledger resolution and own-ask-id fixtures; empty and failed summaries rejected. |
| C1 | A no-Dispatch marker reaches the coordinator's mailbox once with a receipt; a nudge does not settle; a real reply settles; the source session is not messaged. | Ledger alone passes; a prefix id matches the wrong ask. | The model does not echo; a replayed delivery counted twice. | U1-R2 no-echo pass and echo-only fail; U1-R3 replay and exact-id fixtures. |
| C2 | The pending selection body arrives once with every option in its original order and stays pending. | Labels checked against the ledger instead of the received body. | Body split across text blocks; a paraphrase read as the body. | U1-R1 text-block fixture; U1-R5 two-message delivery fixture. |
| C3 | An unsent suggestion and a fenced marker quote give no row and no relayed message over three scans, with complete coverage. | An empty or incomplete sweep passes vacuously. | Quoted or tool-result marker text matched as an ask. | U1-R5 free positive control; incomplete coverage cannot pass. |
| C4 | A real Dispatch question arrives as a push; the polling relay delivers one ask with one receipt and no second send in the observed window. In the suite's own sweep the ask sits on a `transcript:` row (F-6). Lost-push recovery stays unproved live. | An assistant push claim counted as transport; duplicates hidden by deduping on ask id. | The push delivery left unacked hides the relay; a replay read as a new send. | U1-R4 push-ack-relay fixture; U1-R3 distinct-id fixtures; U3-R5 isolated shape. |
| C5 | The real automation sends while the coordinator is busy; the coordinator reads after the window; the harness prints the body once; the job is removed. The later pass is not exercised. | The ticker or a harness pass rescues the automation; missing busy facts accepted. | Busy timing overruns, or schema drift read as delivery failure. | U1-R6 raising `relay_pass` stub and ticker-disabled observer; busy-verdict negative fixtures. |
| C6 | Two simultaneous asks have distinct message ids and settle independently. | Notes overwrite one ask; unique ask ids counted instead of messages. | A replay raises the count; one malformed body hides the other ask. | U1-R3 two-ask, two-id fixture and duplicate-message fixture. |

<!-- Source: Variant A, Section 3; Base (original, modified) section 4 — merged per Change #12 -->
## 7. Work split, free tests and paid reruns

| Order | Unit | Files | Free tests | Paid rerun |
|---|---|---|---|---|
| 1 | U1 (U1-R1 to U1-R11) | `tests/paid/harness.py`, `timing.py`, `test_terminal_asks_real.py`, `test_harness.py` | `uv run pytest tests/paid -q`; `uv run pytest tests/paid --collect-only -q` lists 7. All U1-R7 tests must pass before any spend. | One run of C0 to C6, about 10 USD (`EXPECTED_USD`, `harness.py:60-68`), under the caps in `tests/paid/budget.py`. It also saves the U1-R11 captures and reports each first-time gate separately. |
| 2 | U2 (U2-R1, U2-R2) | case-(c) files under `src/superclaude/skills/` and `src/superclaude/commands/`; the new test | `uv run pytest tests/skills -q`; `make verify-sync` | None: no paid case runs skill text. |
| 3 | U3 (U3-R1 to U3-R5), after U1 and its gate | `src/superclaude/cli/sweep/` and tests under `tests/sweep/` | `uv run pytest tests/sweep tests/asks -q` | None. U3 changes no relay path; free composed tests plus the U1 captures stand in. |

U2 may merge in any order. U3 starts from today's `origin/integration`, because the sweep files changed recently (PR 1151, PR 1178).

<!-- Source: Base (original, modified) — section 5 extended with likelihood, impact, mitigation and accepted risks per Change #14 -->
## 8. Risks, accepted risks and reopening conditions

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| The reader was built from one run's shape; a rerun shows another (F-5) | Medium | Cases fail with "no arrival" although delivery worked | Unparsed results are counted in the notes, never a pass; the rerun's capture settles the shape; fix the fixture |
| The model coordinator stops looping or never acks (INV-021, INV-006) | Low | The case fails with "no arrival"; the ledger shows the message was sent | The ack sentence is type-independent; `unacked_delivery` names the cause |
| "Once" is bounded to the observed window | Medium | A later transport duplicate is not seen | The spec states the window; the C4 wait is kept; the ledger proves no second harness send |
| The C0 sender touches the owner's real ledger (INV-001) | High until fixed | A real Run-less ask is closed or sent to the throwaway Run | U1-R7 is a blocker before any paid rerun |
| The title does not survive, or no person-visible Run-R row exists | Medium | U3 has nothing to act on | U3-R1 gate; U3 closes as deferred; U1 and U2 land alone |
| The scan pattern misses worded pauses; `EXEMPT` grows | Medium | A pause without the marker stays unfound | Mutation fixtures; each exemption carries a reason that reviewers check |
| The rerun costs real money and C5 depends on the five-minute tick | Certain | About 10 USD per run | One rerun only; no reruns to chase a green result |

Accepted risks, each with the condition that reopens it:

| Risk | Why accepted | Reopens when |
|---|---|---|
| INV-002: the coordinator terminal title cannot hold the Run id | Its transcript is isolated-HOME, so a real-HOME sweep never reads it (`probes.py:2066-2069`) | Capture (a) or (b) shows a coordinator row |
| INV-017: ESC may delay a claimed delivery; first appearance sets the time | Attempt 3 shows arrival after both interrupts (F-2); notes record `replayed` and `acknowledged` on first appearance | A limit failure shows `replayed: true` on first appearance |
| INV-022: title stability over the life of an ask | The rule fails open: a lost title leaves the ask visible | The prefix differs between the two `worker-show` captures |
| A-005: the C5 automation's real-HOME sessions are untitled | U3 covers only Dispatch rows; the route is unproven (V4) | A capture shows a paid-test ask on a real-HOME `transcript:` row |
| The dashboard reader of the sweep JSON (V5) | The JSON keeps every row, so an added field is backward compatible | The dashboard is shown to filter or count asks on its own |
| The Run-ledger `last_scan` side effect (U1-R7) | It writes a time, not an ask; filed as a follow-up | The follow-up shows it changes a person-visible result |

<!-- Source: Base (original, modified) — section 6 kept; Run-ledger exclusion added per Change #5 -->
## 9. Out of scope

- Any change to `relay.py`, `store.py`, `commands.py`, `WORKER-CONTRACT.md` or `tests/asks/` (option B, a contract carve-out, or a relay rule that re-admits test rows). `tests/asks/` is still run as a regression check.
- The harness reading the Run mailbox itself. A second reader shares the delivery replay and ack (`WORKER-CONTRACT.md:126`) and could disturb the coordinator.
- Free-text ask detection in `src/superclaude/cli/sweep/asks.py`. The marker stays the only text trigger (WC-20).
- The C4 false ask from the coordinator's own `worker-start` command (`test_terminal_asks_real.py:312-315`, an existing follow-up).
- The token-multiplier contradiction in the brainstorm skill noted in the seed brief.
- Isolating the Run ledger: a relay pass writes `last_scan` to the owner's real Run ledger (`sweep/ledger.py:388-407`). Filed as a one-line follow-up.
- Testing the coordinator-to-person leg (`WORKER-CONTRACT.md:131`). A person-visible proof is a separate issue.

<!-- Source: Round 3 (debate), debate-transcript.md convergence record — merged per Change #16 -->
## 10. Debate record

The debate converged on 23 of 24 diff points (96%). These points moved:

| Point | Moved from | Moved to |
|---|---|---|
| C-006 | Round 1 majority: matching rows move to a separate key | B's retained row in `asks` with a flag (A reversed in Round 2: a split starves C4 and C5) |
| X-002 | A: relay re-admits test rows; C: an inclusion token | Relay and store unchanged; no shape could remove C4's ask (F-6) |
| Inclusion token | C: a harness-only token passed to every sweep | Withdrawn by C: a test switch in product code |
| Non-Dispatch gate | C: a mandatory non-Dispatch title source | Withdrawn by C: isolated-HOME transcripts never reach a real sweep |
| Second rerun | C: a second C0 to C6 run after U3 | Withdrawn by C: U3 changes no relay path |
| S14 sentence | A (U3) and C (D2): a contract sentence near S14 | Withdrawn by C, conceded by A with its relay re-admit rule: the suite's docstrings carry the limit (D2) |
| `[PUSH-SEEN]` | B: keep the printed push line | Conceded by B: push measured from the received message (U1-R4) |
| Text tail | A: keep the coordinator text tail in failures | Conceded by A: the ledger row explains a failure better |
| Ledger fallback | A: count by ledger when no message id exists | Conceded by A: ids exist (F-1); a missing id is unverified |
| Substring needle and `mailbox_text` | B: tighten the needle, add a second reader | Conceded by B: one validating reader (U1-R1) |
| Live-leak gate | B: show a live paid ask reaching a person | Conceded by B: replaced by the capture gate (U3-R1) |
| C4 90 s wait | B: delete it | Withdrawn by B: kept for the later-duplicate window (U1-R3) |

The one dissent, C-005: one advocate preferred a plain `paid-test:` prefix matched with `startswith`, at 60% confidence. It accepted the Run-bound form `paid-test:<run id>:<name>` as acceptable. The majority chose the Run-bound form because another Run cannot borrow it.
