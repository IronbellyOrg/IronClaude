# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 statements, Round 2 rebuttals), plus Round 2.5 invariant probe (see invariant-probe.md)
- Round 3: skipped (depth=standard)
- Convergence threshold: 0.75
- Focus areas: All
- Advocate count: 3 (blind labels A, B, C; model identity stripped from the copies the advocates read)
- Diff-point denominator: 24 (S 3, C 13, X 5, A 3)
- Taxonomy tags: L1 surface S-002, S-003, C-007, C-009; L3 state mechanics C-003, C-008, X-001, X-002, X-003, X-005, A-001, A-002, A-003; all other points L2 structural. All three levels were debated (no forced round needed).

## Round 1: Advocate Statements

### Variant A advocate

#### Round 1: Advocate for Variant A

##### Position
Variant A should be the base because its resolver, exception-table and decision-core split (A lines 7-13) lets a new identity source or exception land as one function and one row without touching the core. It is also the only variant that found the existing test that breaks (`tests/cli/test_install_hooks.py:999`).

##### Steelman
**B:** B's I1-I4 and D1-D3 tables give every signal a false-positive column, a false-negative column and an "on doubt" action (B lines 20-37). That is the best reviewer aid of the three. B also adds a cheap extra check (`CLAUDE_CODE_SESSION_ID` equals payload `session_id`) and an exact promotion rule: zero would-block lines on non-worker sessions.
**C:** C is the most rigorous on runtime state. It uses a lock directory, an fsync atomic replace, reserves a block before printing it, and makes event keys idempotent (C lines 48-50). It reads only named input fields and never mixes JSON with exit 2 (C line 46). It treats more than one preamble candidate as unknown (C line 14), which is the right answer to A-002.

##### Strengths claimed
1. Extension scaffolding. C-011 and the 949 nonce fit "as one more resolver under the same rule" (A line 23), and the E1-E9 table is ordered and testable one row at a time (A lines 38-48, 90).
2. Real breakage found. Line 999 asserts `settings["hooks"]["Stop"] == [user_stop]` against the real hooks.json (line 969), and I read that line. Line 1184 checks only `[0]` and survives. A is the only variant that names this (A line 88).
3. Correct installer list. `_FRESHNESS_SCRIPTS` is at `install_hooks.py:42` and is iterated at `:269`. Neither B's `_SCRIPTS` nor B's `:99` exists; line 100 is `_LEGACY_SCRIPTS`.
4. Timeout parity. hooks.json gives `launch-level-guard.sh` `"timeout": 5` (lines 120-121, verified), and A matches it.
5. Safety. E8 requires the typed interrupt AND a handoff file (A line 50), which closes B's OR loophole for ordinary WC-15 writes.

##### Weaknesses identified in B and C
1. B: the installer list name and line are wrong (X-004). B also misses the line-999 break, so following B as written turns CI red.
2. B: S6 uses OR (B line 44), so any handoff write excuses a stop in the middle of a chain, which WC-14 forbids.
3. C: allowing a timed-out ask silently (C line 38) repeats the stranded timeout the brief reports. Recovery then depends on coordinator supervision that C itself says it "cannot guarantee" (C line 42).
4. C: an invalid mode value turns the guard off (C line 54), so one typo silently disables it. A treats an invalid value as `log`, which never blocks and keeps the record.
5. C: a 1-second Orca budget (C line 29) has not been measured. It risks leaving identity permanently unknown.

##### Concessions
- A's plain `.count` file has no lock and no reserve-before-emit. Merge in C's design.
- Reading "first user entry only" fails on re-engagement (A-002). Merge in C's "multiple candidates mean unknown" rule.
- A does not prevent worker self-disable mechanically; it only raises it as an owner question (A line 98).
- A should copy B's FP/FN columns and C's rule that the log holds no transcript text.

##### Shared assumptions
- **A-001 QUALIFY.** `command -v orca` in my shell resolves to `/home/coder/.config/orca/linux-orca-cli-shim/orca`, a shim directory in the user's config. The hook subprocess PATH is not observed. A logs the raw failure and allows, so the P2 phase must confirm the call works from the hook.
- **A-002 QUALIFY.** The contract does say "an answer that arrives after the worker has settled is carried by a new Task" (WORKER-CONTRACT.md:64), which supports a fresh session. I did not find the "fresh preamble" re-engage text in the contract. A re-engaged session is plausible, so the identity check should be "exactly one preamble, else unknown".
- **A-003 QUALIFY.** I ran no live Stop event. Every variant allows when the transcript is unreadable. A lagging file causes a false block only in enforce mode, and the P2 live check plus the Orca-row authority (A line 29) are the guard.

##### Point table
| id | superior | evidence |
|---|---|---|
| S-001 | MERGE | A's layers, with B's FP/FN columns attached to each resolver. |
| S-002 | A | Inline `file:line` can be checked directly; C's tags give few line numbers. |
| S-003 | A | A table maps each criterion to a named rule. |
| C-001 | MERGE | A's all-agree rule, plus B's session-id match and C's multiple-candidate check. |
| C-002 | MERGE | All three allow on doubt; C's receipt correlation tightens A's `done_sent`. |
| C-003 | C | Lock and reserve-before-emit prevent duplicate blocks; A has neither. |
| C-004 | A | Env plus file gives per-session and global control; invalid means log. |
| C-005 | A | 5 s matches the sibling guard (hooks.json:121); C's 1 s is unmeasured. |
| C-006 | A | Only A names the line-999 break and the correct list. |
| C-007 | A | Two sentences plus a separate timed-out-ask message. |
| C-008 | C | Reading only named fields and never mixing JSON with exit 2 is the cleaner contract. |
| C-009 | MERGE | A's per-resolver facts, with C's exclusion of transcript text. |
| C-010 | MERGE | A's P1-P3 phases, using B's zero-would-block metric as the P3 gate. |
| C-011 | A | A marker is one more resolver; the core is unchanged. |
| C-012 | C | The owner alone flips the mode; A only asks the question. |
| C-013 | C | A real user event only, and multiple candidates mean unknown. |
| X-001 | A | Block once per ID addresses the brief's stranded timeout. |
| X-002 | MERGE | A's AND rule plus C's matching Task and Dispatch IDs. |
| X-003 | A | `log` never blocks and keeps telemetry; `off` hides a typo. |
| X-004 | A | `_FRESHNESS_SCRIPTS` is at `install_hooks.py:42`, verified. |
| X-005 | A | A cap of 3 leaves room for the per-ask block; it is a single constant. |
| A-001 | MERGE | Unverified for all three; each fails open and the live check must confirm it. |
| A-002 | C | "Multiple candidates mean unknown" survives re-engagement. |
| A-003 | MERGE | Unverified for all three; Orca-row authority plus live checks before enforce. |

### Variant B advocate

##### Position
Variant B is the best base. Its per-signal false-positive and false-negative table (I1-I4, D1-D3) names the action on doubt for each signal, and the root cause it states (WC-14 is prose, so identity has to be built from weak signals) drives every later choice. B has real slips, which I fix below, but they are cheap to repair.

##### Steelman
Variant A is the strongest on structure. Its resolvers, ordered exception table (E1-E9) and decision core mean a new identity source or exception is one function and one row. A is also the only variant that found that `tests/cli/test_install_hooks.py:999` asserts `settings["hooks"]["Stop"] == [user_stop]`. I checked it: line 999 says exactly that, so registering `Stop` breaks that test. A also names the right list, `_FRESHNESS_SCRIPTS`, which I confirmed at `install_hooks.py:42`. A's rule that an invalid mode counts as `log` is a safe choice.

Variant C is the strongest on state safety. It uses a lock directory, an fsync atomic replace, reserve-before-emit and event-key idempotency. It requires a matching tool result before it believes a send, and it treats several candidate preambles as unknown. Its handoff rule (S6) needs the same Task and Dispatch IDs, which is precise. Its log field list leaves out transcript text and tokens. It is also right that a send without a receipt should not count as proof.

##### Strengths claimed
1. Each signal has a false-positive and a false-negative column plus an action on doubt (B, "Worker identity" table). Neither A nor C gives this.
2. I2 requires `CLAUDE_CODE_SESSION_ID` to equal the payload `session_id`. That ties the env handle to this session. A and C only check that the handle is non-empty.
3. I4 makes a pasted preamble fail, because Orca holds the assignee handle. B also says the preamble regex must be copied from a live dispatch before implementation.
4. The cap of 2 blocks and the "block once" handling of a timed-out ask answer the stranded-timeout evidence without adding C's lock machinery. The counter increments only when a block is actually emitted in enforce mode, and a write failure allows.
5. The promotion rule is measurable: zero would-block lines on person, coordinator and settled sessions over an owner-set window, plus a live check.
6. `disabled` file, env and mode file give three off switches, with the file as the global one.
7. The spec forbids a worker from flipping the mode by text (WC-9 reasoning), which closes the self-disable question A left open.

##### Weaknesses identified in A and C
1. A reads only the first user entry (C-013) with no cross-check against a pasted preamble. B's I4 covers that.
2. A's E8 requires both an interrupt and a file. If the interrupt wording is UNVERIFIED, E8 is rarely true, so mid-turn handoff stops get blocked.
3. A's cap of 3 and C's lifetime cap of 1 are arbitrary numbers. C's cap of 1 spends its only block on the first stop and then never helps again.
4. C allows a timed-out ask silently, so the stranded timeout from the brief is not fixed. Its escalation relies on coordinator supervision that C itself says it cannot guarantee.
5. C's lock, hashed directory and `state.json` are heavy for a hook with a 3 s budget (C-005). C also sets a 1 s Orca call with no live timing evidence.
6. C treats an unreadable mode as `off` (X-003). That hides the guard silently.

##### Concessions
- B names the installer list `_SCRIPTS`. I checked: `install_hooks.py` has only `_FRESHNESS_SCRIPTS` (line 42) and `_LEGACY_SCRIPTS` (line 100). That must be corrected.
- B missed the breaking test at `test_install_hooks.py:999`. Its test plan must add it.
- B does not state what an invalid mode value means (X-003). Use A's rule.
- B's hook timeout of 6 s is long for a Stop hook.

##### Shared assumptions
- **A-001: QUALIFY.** I did not run `dispatch-show` from a hook shell. Every variant fails open to allow when it fails, which is safe. The log phase must record Orca exit codes first, and enforce must stay gated on a live run.
- **A-002: REJECT** as written. The first user entry is not the current preamble for a re-engaged worker. Use the last preamble, require its Task and Dispatch IDs to match `dispatch-show`, and treat a mismatch as unknown. I did not check live transcripts.
- **A-003: QUALIFY.** The transcript may lag at Stop time. Treat "no `worker_done` seen" as unknown if the tail is empty, and let D1 (the Orca row) decide first.

##### Point table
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

### Variant C advocate

##### Position
C is the strongest backend foundation because it treats identity, delivery and duplicate suppression as explicit contracts. Merge A’s regression-test discovery and B’s risk tables into C, but keep enforcement gated on live evidence.

##### Steelman
A wins maintainability: resolver/exception/core separation localizes changes (§Decision summary). Its installer regression discovery strengthens integration safety.

B wins failure analysis: I1–I4 and D1–D3 expose misclassification risks and uncertainty actions. Its session-ID cross-check and zero-false-block promotion target strengthen safety.

##### Strengths claimed
1. C distinguishes an attempted completion from acceptance: “invocation alone proves an attempt” (§Delivery). Correlated receipts and dispatch/generation matching reduce stale evidence and duplicate reporting.
2. C reserves state before emitting a block, with locking, atomic replacement and event keys (§Block). This states crash behavior instead of assuming counters update safely.
3. C specifies processing bounds, exact input/output and privacy-conscious logs (§Delivery, §Block, §Rollout): operational contracts, not hints.

##### Weaknesses identified in A and B
1. A’s `done_sent` and B’s D2 command evidence are weaker than correlated results (§Delivery). C correctly labels ambiguous attempts unknown rather than accepted.
2. B permits S6 on interrupt text OR a newer handoff (§Exceptions); verified WC-15 requires handoffs after ordinary chain steps too. A and C correctly require both signals for confirmed S6.
3. A’s three and B’s two plain-file counter allowances lack C’s stated concurrency/crash protocol (§Block). B also names the wrong installer list; the permitted source read confirms `_FRESHNESS_SCRIPTS`.

##### Concessions
C’s lifetime cap sacrifices coverage; locking/fsync needs measurement. Logs do not notify coordinators, mode ownership is not worker-proof, and multiple preambles disable coverage. I verified A’s Stop-equality regression; C misses it.

##### Shared assumptions
- A-001 **QUALIFY**: neither hook-shell PATH nor lookup latency is demonstrated; require hook-context capture before enforcement. No live check ran.
- A-002 **REJECT**: the diff’s fresh-preamble counterexample defeats first-entry identity. C safely allows ambiguity but still misses re-engaged workers; current-dispatch selection needs design.
- A-003 **QUALIFY**: readability is insufficient without completeness/freshness evidence. No Stop-time transcript capture ran; C’s incomplete-scan allow must include lagging snapshots.

##### Point table
| id | superior approach (A, B, C or MERGE) | one-sentence evidence |
|---|---|---|
| S-001 | MERGE | A’s layers complement C’s contracts and B’s tables. |
| S-002 | A | Inline evidence is easier to audit than C’s tags. |
| S-003 | MERGE | A’s mapping complements C’s operational questions. |
| C-001 | MERGE | Combine C’s generation binding with B’s session cross-check. |
| C-002 | C | Delivery requires correlated results. |
| C-003 | C | Block reservation explicitly handles crashes. |
| C-004 | C | One mode source reduces precedence ambiguity. |
| C-005 | C | Proposed budgets bound output and total time. |
| C-006 | MERGE | A identifies the regression; C adds concurrency fixtures. |
| C-007 | C | Its reason avoids potentially stale identifiers. |
| C-008 | C | Exact I/O separates blocking from errors. |
| C-009 | MERGE | Combine C’s privacy exclusions with B’s signal diagnostics. |
| C-010 | MERGE | B’s false-block target strengthens C’s live matrix. |
| C-011 | C | Worker markers cannot independently prove delivery. |
| C-012 | MERGE | C assigns control; A exposes self-disable risk. |
| C-013 | MERGE | C’s structured matching needs current-dispatch selection. |
| X-001 | C | Timeout does not establish question cancellation. |
| X-002 | C | Confirmed handoff binds both dispatch identifiers. |
| X-003 | C | Invalid control data cannot enable enforcement. |
| X-004 | MERGE | A and C name the verified list. |
| X-005 | C | Lifetime reservation prioritizes storm prevention. |
| A-001 | MERGE | Hook-context lookup remains untested. |
| A-002 | MERGE | No variant fully handles fresh-preamble reuse. |
| A-003 | MERGE | All require Stop-time freshness evidence. |

## Round 2: Rebuttals

### Variant A advocate (rebuttal)

#### Round 2: Advocate for Variant A (rebuttal)

##### 1. Answers to criticism of A
- **First user entry only (B1, C-013, A-002): concede.** The dispatch preamble says a re-engaged worker gets "a fresh preamble + TASK block ... as new input", so the first entry goes stale. C's "several candidates mean unknown" would leave every re-engaged worker unguarded. Use B's rule with C's filters (see C-013).
- **E8 is rarely true if the interrupt wording is unverified (B2): counter.** The wording is in the contract's S6 row: "write your handoff file now, then end your turn" (WORKER-CONTRACT.md, S6 row, read this round). The coordinator types exactly that text. If the hook misses it, the cost is one block, and then `stop_hook_active` allows the next stop.
- **A cap of 3 is arbitrary (B3): partly concede.** Use 2 per dispatch ID (see X-005).
- **`done_sent` is weaker than a correlated result (C1): concede.** Adopt C's rule: an attempt with no successful receipt counts as unknown.
- **The plain counter has no lock (C3): concede.** Adopt C's lock, reserve-before-emit and event key.
- **One mode source is less ambiguous (C, C-004): counter.** Precedence is fixed and every log row records `mode_source`, so there is nothing to guess afterwards. A per-session env var is the only way to run enforce on one test worker in P2 without turning it on for everyone.
- **Ids in the message can be stale (C, C-007): counter.** The default message has no ids. The timeout message names the ask ID read from this turn's transcript, and the contract says to resume "the same message ID". That ID is the useful part.
- **Self-disable is left open (B7): concede.** See C-012.

##### 2. Updated view
B is right that the re-engagement fix is "take the latest preamble and check it against Orca". C is right on state safety and on read and write rules. On X-001 my position is stronger now: WC-14 lets a turn end only "while blocked in the preamble's `ask`". A timed-out ask has already returned, so the worker is not blocked. Without the block, the coordinator's A2 to A4 timeline gives the first probe at 5 minutes. That probe types into the terminal only if it sees an idle prompt; otherwise the case goes to the person at 15 minutes. This is the stranded timeout the brief reports.

##### 3. What I adopt
- **From B:** the FP/FN/on-doubt columns, the session-id match, latest-preamble-plus-Orca, the zero-would-block promotion metric, the text ban on a worker writing the mode, and the handoff hint.
- **From C:** the lock, reserve-before-emit and event key; correlated receipts; exact I/O; the no-transcript log; S6 ID matching; the output and scan caps; the live coexistence test.

##### 4. Final point table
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

### Variant B advocate (rebuttal)

#### Round 2: Advocate for Variant B (rebuttal)

##### 1. Answers to criticism of B
- **Wrong list name `_SCRIPTS`, missed `test_install_hooks.py:999` (A, C): concede.** `_FRESHNESS_SCRIPTS` at `install_hooks.py:42`; the `:999` equality test must be rewritten.
- **S6 uses OR (A, C): concede.** WC-15 handoffs happen after ordinary chain steps, so a file alone cannot excuse a stop. Use AND with matching IDs.
- **6 s hook timeout: concede.** Use 5 s.
- **Invalid mode unstated: concede.** Invalid or unreadable means `log`.
- **Three off switches are redundant (A, round2-A drops `disabled`): concede.** Mode file value `off` does the same job; one fewer file to misread.
- **Plain count file is not crash safe (C): concede** for the reserve-before-emit and lock; keep B's count semantics (count only emitted blocks).
- **Cap of 2 is arbitrary (A, C): counter.** It is the smallest number that fits one omitted-completion block plus one timed-out-ask block; round2-A now agrees.

##### 2. Updated view
A's resolver/exception layering is the better document skeleton, and its line-999 find is real. C's state and I/O contract is the right safety floor. B's value is the signal-level doubt analysis, which A has now absorbed. Round2-A's merge is mostly complete and correct.

##### 3. What I adopt
From A: layering, `:999` fix, 5 s, ordered exception table, S3/S4 false-block notes. From C: lock, reserve-before-emit, event key, named fields only, no transcript text in logs, receipt correlation.

##### 4. Holes in the round2-A merged rules
1. **Finding the CURRENT dispatch.** "Latest preamble" is ambiguous: a pasted or quoted preamble in a later real user message would win. Rule: collect preambles from real user-message events only; take the last; accept it only if its Task and Dispatch IDs equal the dispatch Orca lists for this handle as active. Orca is authority; the transcript only names the candidate. Mismatch or zero or unreadable means unknown, allow.
2. **Cap keyed by dispatch ID when the Orca row is unreadable.** Unreadable row means identity unknown, so no block is ever emitted and no counter is touched. The cap key is read only after identity is confirmed, so there is no state to corrupt. Log `orca_exit` and the unknown reason.
3. **`stop_hook_active`.** Round2-A says it allows the next stop, which makes a cap of 2 unreachable within one chain. State: true means allow and do not count; the cap bounds blocks across separate Stop events.
4. **Re-engagement.** A new dispatch ID gets a fresh cap. Say so, so a reviewer does not read it as a bypass.
5. **Handoff file "after" the interrupt.** Define it by file mtime later than the interrupt's transcript event, not wall clock alone.

##### 5. Final point table
| id | superior | rule or reason |
|---|---|---|
| S-001 | MERGE | A's layers; each resolver carries B's FP/FN/on-doubt row; C's I/O and state as a section |
| S-002 | A | Inline file:line is checkable |
| S-003 | MERGE | A's criteria table plus B's longer owner-question list |
| C-001 | MERGE | No `agent_id`; handle set and `CLAUDE_CODE_SESSION_ID` = payload `session_id`; preamble per C-013; Orca assignee = handle, status dispatched, generation consistent |
| C-002 | MERGE | Orca row first; transcript `worker_done` counts only with a matching successful result; else unknown, allow |
| C-003 | C | Lock dir, fsync replace, reserve before emit, event key |
| C-004 | MERGE | Env, then mode file, default `log`; invalid or unreadable means `log`; value `off` is the kill switch; log `mode_source` |
| C-005 | MERGE | 5 s hook, Orca `timeout 3`, 64 KiB stdout and 4 MiB scan caps; P1 logs elapsed ms |
| C-006 | MERGE | `_FRESHNESS_SCRIPTS`, rewrite `:999` (recheck `:217`, `:1184`), C's concurrency and crash fixtures |
| C-007 | MERGE | Two sentences, no ids by default; timeout variant names the ask ID; handoff hint only when this turn is the S6 interrupt |
| C-008 | C | Named fields only; never JSON plus exit 2 |
| C-009 | MERGE | B's yes/no/unknown per signal and Orca duration; C's exclusions |
| C-010 | MERGE | A's P1-P3; B's zero would-block on person, coordinator and settled sessions over an owner-set window; C's live matrix |
| C-011 | MERGE | No contract change; any marker is a new WC row and a resolver that cannot alone prove delivery |
| C-012 | MERGE | Only owner or maintainer flips the mode; spec forbids worker writes; log mode-file mtime per row |
| C-013 | MERGE | Real user events only; last preamble; IDs must match the Orca-active dispatch; else unknown |
| X-001 | MERGE | Block once per timed-out ask ID, "resume the same ID"; unknown ID allows; counts toward the cap; log the ID |
| X-002 | MERGE | Interrupt text AND handoff file written after it, naming the same Task and Dispatch IDs |
| X-003 | A | Invalid means `log` |
| X-004 | A | `_FRESHNESS_SCRIPTS`, `install_hooks.py:42` |
| X-005 | MERGE | 2 emitted blocks per dispatch ID in `state.json`; `stop_hook_active` true allows and is not counted |
| A-001 | MERGE | Fail open; P1 logs `orca_exit` and duration; enforce waits for a live hook-shell check |
| A-002 | MERGE | Same as C-013 |
| A-003 | MERGE | Orca row first; empty or lagging tail means unknown; capture Stop-time transcripts in P2 |

### Variant C advocate (rebuttal)

#### Round 2: Advocate for Variant C

##### Rebuttals and updated position

- **Timeout recovery: concede.** WC-3 requires resuming the same ID after timeout; WC-14 permits stopping while blocked, not after the wait returns. A timeout does not cancel the question, but that does not justify C's silent stop. Adopt one correlated resume reminder, never a new question. Logging alone does not deliver recovery.
- **Invalid/unreadable mode: concede.** C's `off` loses diagnostics. Adopt `log`. A's session override helps isolated testing, but env-first resolution defeats a global file kill switch when an inherited override remains `enforce`; file `off` must win.
- **Unmeasured one-second lookup and expensive locking: concede the budgets, not the integrity rules.** Use a measured five-second outer budget with an earlier internal deadline. Lock acquisition must be one nonblocking attempt; include parsing, fsync and logging in the deadline. No retry or stale-lock stealing. Failure allows.
- **Lifetime cap: concede coverage loss.** Adopt two reservations per dispatch, generation-bound, not a lifetime allowance. B's “count only emitted blocks” contradicts reserve-before-emit under crashes: persist the reservation first; a crash may spend a reminder without printing it. Never refund an uncertain emission.
- **Multiple preambles: concede coverage loss.** Fresh re-engagement is stated in the dispatch preamble, not the contract. Adopt current-dispatch matching, not C's blanket rejection. However, “last real user message” does not authenticate pasted text, and a task-scoped lookup alone does not prove which dispatch is CURRENT for a terminal. Verify that authority before enforce; ambiguity allows.
- **Message, evidence and integration: concede improvements.** Use A's short wording, a correlated timeout ID, B's conditional handoff hint and signal-risk tables, and A's installer regression discovery. Keep C's receipt correlation, exact I/O, privacy and atomic state.

A now supplies the best document skeleton; B supplies the best per-signal uncertainty analysis. Their rebuttals substantially converge with C's backend safety floor. I would adopt both rather than preserve C wholesale.

##### Remaining holes

An unreadable Orca row means unknown identity: no block, cap creation or reset. A new positively verified dispatch gets its own allowance; generation changes do not silently reset it.

Readable, nonempty, stable transcript tails can still lag. An active Orca row cannot prove no recent completion was sent. Neither rival defines a completeness watermark. Require demonstrated Stop-time completeness or another trustworthy freshness signal; otherwise allow. Two stable reads alone are insufficient.

Mode-file mtime detects change, not who wrote it. Same-account permissions do not prevent self-disable; the worker ban is behavioral, not a security boundary. A future worker marker likewise proves neither identity nor accepted delivery by itself. Handoff mtime alone is also weak: correlate the current interrupt and successful subsequent write, with matching IDs; uncertain ordering allows.

##### FINAL point table

| id | superior (A, B, C or MERGE) | the concrete merged rule if MERGE or the reason |
|---|---|---|
| S-001 | MERGE | A's resolver/exception/core layers, B's false-positive/false-negative/doubt rows, C's operational contracts. |
| S-002 | A | Checkable inline source citations, refreshed before publication. |
| S-003 | MERGE | A's criterion mapping plus B/C's operational and owner questions. |
| C-001 | MERGE | Valid top-level payload, handle, matching environment/payload session IDs, and C-013's authoritative dispatch/generation binding; doubt allows. |
| C-002 | MERGE | Terminal/fenced Orca state allows; completion requires correlated successful receipt; ambiguous attempt or incomplete evidence allows, never prompts a duplicate. |
| C-003 | C | Nonblocking lock, atomic durable reservation and event-key idempotency define concurrency/crash behavior. |
| C-004 | MERGE | File `off` overrides env; otherwise env then file then `log`; invalid/unreadable control means `log`. Use one env name, `SUPERCLAUDE_WORKER_STOP_GUARD`; record source. |
| C-005 | MERGE | Five-second hook, four-second internal deadline including all work, Orca at most three seconds within it; 64 KiB output/4 MiB scan limits; measure before enforce. |
| C-006 | MERGE | A's installer regression/coexistence checks plus C's concurrency, corruption and crash fixtures. |
| C-007 | MERGE | Two sentences: continue the chain or follow preamble reporting/wait rules; forbid duplicate delivery. Timeout names only the correlated ID; handoff hint only for current S6. |
| C-008 | C | Named input fields, empty allow output, block JSON with exit 0 only; never exit 2 plus JSON. |
| C-009 | MERGE | Resolver tri-state facts, selected mode/source, timing and uncertainty codes; no transcript, tokens or report contents. |
| C-010 | MERGE | Log/live/owner-enforce phases; zero false would-blocks over owner-set window; test coverage as well as false positives, including parallel Stop hooks. |
| C-011 | MERGE | No initial contract change. Future marker needs separately specified semantics and a resolver; never independently proves identity or accepted delivery. |
| C-012 | MERGE | Owner/authorized maintainer controls mode; forbid worker writes; log changes without claiming mtime identifies authorship or prevents self-disable. |
| C-013 | MERGE | Parse bounded, structured real-user preambles, excluding quotes/examples; latest eligible candidate must match Orca's unique current handle-bound dispatch/generation. Unsupported currentness, mismatch or ambiguity allows; never fall back to an older candidate. |
| X-001 | MERGE | Once per correlated timed-out ask ID, remind “resume this same ID”; no later successful resume/result, fresh evidence and confirmed active identity required. Unknown allows; reservation counts toward cap. |
| X-002 | MERGE | Current S6 interrupt AND subsequent successful handoff write with matching Task/Dispatch IDs; uncertain intent/order allows. |
| X-003 | A | Invalid/unreadable means nonblocking `log`, preserving diagnostics. |
| X-004 | A | Correct installer list is `_FRESHNESS_SCRIPTS`. |
| X-005 | MERGE | Two durable reservations per session/dispatch, generation validated; new verified dispatch gets fresh allowance, generation change alone does not. Recursive Stop allows without spending; unreadable Orca means no cap mutation. |
| A-001 | MERGE | QUALIFY: verify hook-shell lookup access and latency live; failures allow and record reason/duration. |
| A-002 | MERGE | REJECT first-entry identity; fresh dispatch preambles require C-013 currentness selection. |
| A-003 | MERGE | QUALIFY: completeness/freshness must be established, not inferred from readability or active row; lag/unknown allows. |

## Scoring Matrix

Winner = the approach all three final tables (round2-A/B/C) support; MERGE names the merged rule recorded in `debate/consensus-after-round2.md`. Confidence is calibrated: never 100%, lowered where the final tables differ in detail.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L2 | MERGE (A layers + B per-signal rows + C contracts) | 90% | All three final tables name the same merge |
| S-002 | L1 | A | 92% | Inline file:line unanimous in Round 2 |
| S-003 | L1 | MERGE (A table + B questions) | 90% | Unanimous |
| C-001 | L2 | MERGE | 88% | Same signals in all three; currentness rule still needs live proof |
| C-002 | L2 | MERGE (Orca row first, receipt-correlated transcript) | 90% | A conceded C's receipt rule |
| C-003 | L3 | C | 92% | A and B conceded lock, reserve-before-emit |
| C-004 | L2 | MERGE | 78% | Same modes; precedence of file `off` vs env differs (C wants file `off` to win) |
| C-005 | L2 | MERGE (5 s hook, 3 s Orca, caps) | 88% | All three converge on 5 s |
| C-006 | L2 | MERGE (A list and :999 fix + C fixtures) | 92% | Line 999 verified by A, B and C |
| C-007 | L1 | MERGE | 88% | Two sentences, timeout variant, conditional handoff hint |
| C-008 | L3 | C | 92% | Unanimous |
| C-009 | L1 | MERGE | 90% | C's privacy exclusions adopted |
| C-010 | L2 | MERGE | 88% | P1 to P3 plus zero would-block and live matrix |
| C-011 | L2 | MERGE (no contract change now) | 88% | Unanimous |
| C-012 | L2 | MERGE | 82% | Mtime logging does not prove authorship (C hole) |
| C-013 | L2 | MERGE (latest real-user preamble matched to Orca row) | 80% | Currentness authority unverified |
| X-001 | L3 | A approach (block once per timed-out ask ID) | 86% | C conceded in Round 2; B and A agree |
| X-002 | L3 | MERGE (interrupt AND later handoff with same IDs) | 92% | Unanimous |
| X-003 | L3 | A (invalid means log) | 92% | Unanimous |
| X-004 | L2 | A (`_FRESHNESS_SCRIPTS`, `install_hooks.py:42`) | 96% | Verified by file read |
| X-005 | L3 | MERGE (2 per dispatch ID) | 84% | Key detail (dispatch vs session plus generation) differs slightly |
| A-001 | L3 | MERGE (QUALIFY, fail open, live hook-shell check) | 85% | No one ran a hook-shell call |
| A-002 | L3 | MERGE (REJECT first-entry; currentness rule) | 86% | Re-engage text is in the dispatch preamble, not the contract file |
| A-003 | L3 | MERGE (QUALIFY, lag means unknown) | 84% | No Stop-time capture exists |

## Round 2.5: Invariant Probe (summary; full table in `invariant-probe.md`, dispositions in `debate/probe-resolution.md`)

20 findings: 3 ADDRESSED, 17 UNADDRESSED (HIGH 6, MEDIUM 11, LOW 0). The six HIGH items: INV-006 session-id env in the hook, INV-007 live dispatch status values, INV-012 transcript window for the preamble, INV-018 turns that never reach Stop, INV-019 a block only forces another turn, INV-020 no trace of a real worker passing every gate. Standard depth has no Round 3, so the orchestrator disposed of each item with evidence gathered afterwards (observed `dispatch-show` and `worker-list` output in a worker shell). Result: INV-006 and INV-012 resolved by a design rule, INV-007 resolved by evidence with a hook-shell gate, INV-018 and INV-019 accepted limits, INV-020 gated on a live positive and negative control.

## Post-debate input (not debated)

The coordinator's addendum for issue 950 (message msg_a00e11671d0b, file `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/950/addendum-468-case.md`) arrived after Round 2.5. It reverses a rule all three variants and all three Round 2 tables shared: "a pending ask is permitted". At a Stop event a pending ask means the worker abandoned the wait, so the hook must block with the resume command. It also adds a coordinator-side work item (screen check and nudge after each reply). The orchestrator applied it as authoritative in `refactor-plan.md` (R-06, R-07, R-18, R-19); no advocate argued for or against it. Flagged High risk there.

## Convergence Assessment

- Points resolved: 24 of 24 at the winner level (each point has a majority winner or merged rule in all three final tables)
- Points with identical rule detail in all three tables: 21 of 24; the other three (C-004 mode precedence, X-005 cap key, C-013 currentness authority) were settled by the orchestrator (file `off` wins; cap per verified dispatch ID; latest preamble matched to the Orca row)
- Alignment reported as convergence_score: 0.88 (21/24, the stricter reading); winner-level agreement is 1.00
- Threshold: 0.75
- Diff-point status: CONVERGED on points
- Invariant gate: BLOCKED_BY_INVARIANTS until dispositions: 6 HIGH UNADDRESSED items, now 3 ACCEPTED or GATED (INV-018, INV-019, INV-020) plus 1 with a remaining hook-shell gate (INV-007). The run therefore reports `partial`, not `success`.
- Unresolved points: none open as unknowns; accepted or gated limits listed above; the addendum change is undebated
