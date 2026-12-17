# Round 2: Advocate for Variant A (rebuttal)

## 1. Answers to criticism of A
- **First user entry only (B1, C-013, A-002): concede.** The dispatch preamble says a re-engaged worker gets "a fresh preamble + TASK block ... as new input", so the first entry goes stale. C's "several candidates mean unknown" would leave every re-engaged worker unguarded. Use B's rule with C's filters (see C-013).
- **E8 is rarely true if the interrupt wording is unverified (B2): counter.** The wording is in the contract's S6 row: "write your handoff file now, then end your turn" (WORKER-CONTRACT.md, S6 row, read this round). The coordinator types exactly that text. If the hook misses it, the cost is one block, and then `stop_hook_active` allows the next stop.
- **A cap of 3 is arbitrary (B3): partly concede.** Use 2 per dispatch ID (see X-005).
- **`done_sent` is weaker than a correlated result (C1): concede.** Adopt C's rule: an attempt with no successful receipt counts as unknown.
- **The plain counter has no lock (C3): concede.** Adopt C's lock, reserve-before-emit and event key.
- **One mode source is less ambiguous (C, C-004): counter.** Precedence is fixed and every log row records `mode_source`, so there is nothing to guess afterwards. A per-session env var is the only way to run enforce on one test worker in P2 without turning it on for everyone.
- **Ids in the message can be stale (C, C-007): counter.** The default message has no ids. The timeout message names the ask ID read from this turn's transcript, and the contract says to resume "the same message ID". That ID is the useful part.
- **Self-disable is left open (B7): concede.** See C-012.

## 2. Updated view
B is right that the re-engagement fix is "take the latest preamble and check it against Orca". C is right on state safety and on read and write rules. On X-001 my position is stronger now: WC-14 lets a turn end only "while blocked in the preamble's `ask`". A timed-out ask has already returned, so the worker is not blocked. Without the block, the coordinator's A2 to A4 timeline gives the first probe at 5 minutes. That probe types into the terminal only if it sees an idle prompt; otherwise the case goes to the person at 15 minutes. This is the stranded timeout the brief reports.

## 3. What I adopt
- **From B:** the FP/FN/on-doubt columns, the session-id match, latest-preamble-plus-Orca, the zero-would-block promotion metric, the text ban on a worker writing the mode, and the handoff hint.
- **From C:** the lock, reserve-before-emit and event key; correlated receipts; exact I/O; the no-transcript log; S6 ID matching; the output and scan caps; the live coexistence test.

## 4. Final point table
| id | superior | merged rule or reason |
|---|---|---|
| S-001 | MERGE | A's resolvers, exception table and core; each resolver carries B's FP/FN/on-doubt row; C's I/O and state contract as its own section |
| S-002 | A | Inline `file:line` can be checked directly |
| S-003 | MERGE | A's criteria table plus B's owner questions |
| C-001 | MERGE | No `agent_id`; `ORCA_TERMINAL_HANDLE` set and `CLAUDE_CODE_SESSION_ID` = payload `session_id`; preamble per C-013; `dispatch-show` assignee = handle, status `dispatched`, generation consistent |
| C-002 | MERGE | Orca row first; transcript `worker_done` counts only with a matching successful result; failed or ambiguous means unknown, so allow |
| C-003 | C | Lock directory, fsync replace, reserve before emit, event key |
| C-004 | MERGE | Env `SUPERCLAUDE_WORKER_STOP_GUARD`, then mode file, default `log`; invalid or unreadable means `log`; no `disabled` file; log `mode_source` |
| C-005 | MERGE | hooks.json 5 s, Orca `timeout 3`, plus C's 64 KiB stdout and 4 MiB scan caps; P1 logs elapsed ms; tighten after measuring |
| C-006 | MERGE | A's list and fix for `test_install_hooks.py:999` (recheck `:217`, `:1184`), plus C's concurrency and crash fixtures |
| C-007 | MERGE | A's two sentences; the timeout variant names the ask ID; add B's "write the handoff file first" only when this turn's prompt is the S6 interrupt |
| C-008 | C | Named fields only; never JSON plus exit 2 |
| C-009 | MERGE | A's per-resolver facts, B's yes/no/unknown per signal, `mode_source`; C's exclusions (no transcript text, tokens or report contents) |
| C-010 | MERGE | A's P1 to P3; B's zero would-block on non-worker and settled sessions; C's live matrix including the Orca Stop hook |
| C-011 | MERGE | No contract change; a future marker is a separately designed new WC row, added as a resolver that can never alone prove delivery |
| C-012 | MERGE | Only the owner or a maintainer flips the mode (C); the spec forbids a worker writing it (B); log the mode-file mtime per row so a self-write shows (A) |
| C-013 | MERGE | Real user-message events only (C); take the latest preamble; its Task and Dispatch IDs must match the active `dispatch-show` row (B); otherwise unknown |
| X-001 | A | Block once per timed-out ask ID with "resume the same ID"; unknown ID allows; log the ID (C); this block counts toward the cap |
| X-002 | MERGE | Interrupt text AND a handoff file written after it naming the same Task and Dispatch IDs |
| X-003 | A | Invalid means `log`: it never blocks and still records |
| X-004 | A | `_FRESHNESS_SCRIPTS` (`install_hooks.py:42`); C agrees |
| X-005 | MERGE | 2 blocks per dispatch ID, held in C's `state.json`; C's lifetime cap of 1 would leave a re-engaged worker with no guard |
| A-001 | MERGE | Fail open; P1 logs `orca_exit` and duration from the hook shell; enforce waits for the live check |
| A-002 | MERGE | Same as C-013 |
| A-003 | MERGE | Orca row decides first; an incomplete or lagging scan means unknown; capture Stop-time transcripts in P2 |
