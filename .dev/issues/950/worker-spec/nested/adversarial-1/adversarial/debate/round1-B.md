## Position
Variant B is the best base. Its per-signal false-positive and false-negative table (I1-I4, D1-D3) names the action on doubt for each signal, and the root cause it states (WC-14 is prose, so identity has to be built from weak signals) drives every later choice. B has real slips, which I fix below, but they are cheap to repair.

## Steelman
Variant A is the strongest on structure. Its resolvers, ordered exception table (E1-E9) and decision core mean a new identity source or exception is one function and one row. A is also the only variant that found that `tests/cli/test_install_hooks.py:999` asserts `settings["hooks"]["Stop"] == [user_stop]`. I checked it: line 999 says exactly that, so registering `Stop` breaks that test. A also names the right list, `_FRESHNESS_SCRIPTS`, which I confirmed at `install_hooks.py:42`. A's rule that an invalid mode counts as `log` is a safe choice.

Variant C is the strongest on state safety. It uses a lock directory, an fsync atomic replace, reserve-before-emit and event-key idempotency. It requires a matching tool result before it believes a send, and it treats several candidate preambles as unknown. Its handoff rule (S6) needs the same Task and Dispatch IDs, which is precise. Its log field list leaves out transcript text and tokens. It is also right that a send without a receipt should not count as proof.

## Strengths claimed
1. Each signal has a false-positive and a false-negative column plus an action on doubt (B, "Worker identity" table). Neither A nor C gives this.
2. I2 requires `CLAUDE_CODE_SESSION_ID` to equal the payload `session_id`. That ties the env handle to this session. A and C only check that the handle is non-empty.
3. I4 makes a pasted preamble fail, because Orca holds the assignee handle. B also says the preamble regex must be copied from a live dispatch before implementation.
4. The cap of 2 blocks and the "block once" handling of a timed-out ask answer the stranded-timeout evidence without adding C's lock machinery. The counter increments only when a block is actually emitted in enforce mode, and a write failure allows.
5. The promotion rule is measurable: zero would-block lines on person, coordinator and settled sessions over an owner-set window, plus a live check.
6. `disabled` file, env and mode file give three off switches, with the file as the global one.
7. The spec forbids a worker from flipping the mode by text (WC-9 reasoning), which closes the self-disable question A left open.

## Weaknesses identified in A and C
1. A reads only the first user entry (C-013) with no cross-check against a pasted preamble. B's I4 covers that.
2. A's E8 requires both an interrupt and a file. If the interrupt wording is UNVERIFIED, E8 is rarely true, so mid-turn handoff stops get blocked.
3. A's cap of 3 and C's lifetime cap of 1 are arbitrary numbers. C's cap of 1 spends its only block on the first stop and then never helps again.
4. C allows a timed-out ask silently, so the stranded timeout from the brief is not fixed. Its escalation relies on coordinator supervision that C itself says it cannot guarantee.
5. C's lock, hashed directory and `state.json` are heavy for a hook with a 3 s budget (C-005). C also sets a 1 s Orca call with no live timing evidence.
6. C treats an unreadable mode as `off` (X-003). That hides the guard silently.

## Concessions
- B names the installer list `_SCRIPTS`. I checked: `install_hooks.py` has only `_FRESHNESS_SCRIPTS` (line 42) and `_LEGACY_SCRIPTS` (line 100). That must be corrected.
- B missed the breaking test at `test_install_hooks.py:999`. Its test plan must add it.
- B does not state what an invalid mode value means (X-003). Use A's rule.
- B's hook timeout of 6 s is long for a Stop hook.

## Shared assumptions
- **A-001: QUALIFY.** I did not run `dispatch-show` from a hook shell. Every variant fails open to allow when it fails, which is safe. The log phase must record Orca exit codes first, and enforce must stay gated on a live run.
- **A-002: REJECT** as written. The first user entry is not the current preamble for a re-engaged worker. Use the last preamble, require its Task and Dispatch IDs to match `dispatch-show`, and treat a mismatch as unknown. I did not check live transcripts.
- **A-003: QUALIFY.** The transcript may lag at Stop time. Treat "no `worker_done` seen" as unknown if the tail is empty, and let D1 (the Orca row) decide first.

## Point table
| id | superior approach | one-sentence evidence |
|---|---|---|
| S-001 | B | Signal tables carry doubt actions that A's layers and C's contract lack. |
| S-002 | MERGE | Inline citations plus A's evidence line numbers. |
| S-003 | MERGE | A's table with B's longer owner-question list. |
| C-001 | B | I2 binds the handle to the session id. |
| C-002 | MERGE | B's three sources plus C's receipt matching. |
| C-003 | B | Plain count file is enough for a cap of 2. |
| C-004 | B | Env, mode file and `disabled` file give three switches. |
| C-005 | A | 5 s hook with a 3 s Orca limit leaves headroom; C's 1 s is unmeasured. |
| C-006 | A | A has the correct list name and the `:999` breakage. |
| C-007 | B | The handoff-file hint helps the S6 case. |
| C-008 | C | C names the read fields and bans mixing JSON with exit 2. |
| C-009 | C | C's log excludes transcript text and tokens. |
| C-010 | B | B sets a measurable zero-would-block rule. |
| C-011 | MERGE | All three keep the contract unchanged. |
| C-012 | B | B forbids a worker flipping the mode, and A leaves it open. |
| C-013 | B | I4 defeats a pasted preamble beyond A and C's bounds. |
| X-001 | B | One resume block answers the stranded timeout, and C leaves it unfixed. |
| X-002 | MERGE | B's OR allows more but is imprecise; use C's matching IDs. |
| X-003 | A | An invalid value counts as `log`, never `off` or `enforce`. |
| X-004 | A | `_FRESHNESS_SCRIPTS` verified at `install_hooks.py:42`. |
| X-005 | B | A cap of 2 balances recovery against spam. |
| A-001 | B | QUALIFY: fail-open plus a log phase handles it. |
| A-002 | MERGE | REJECT: use the latest preamble checked against Orca. |
| A-003 | B | QUALIFY: the Orca row decides before the transcript. |
