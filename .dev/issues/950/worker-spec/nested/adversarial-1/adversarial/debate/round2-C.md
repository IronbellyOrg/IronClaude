# Round 2: Advocate for Variant C

## Rebuttals and updated position

- **Timeout recovery: concede.** WC-3 requires resuming the same ID after timeout; WC-14 permits stopping while blocked, not after the wait returns. A timeout does not cancel the question, but that does not justify C's silent stop. Adopt one correlated resume reminder, never a new question. Logging alone does not deliver recovery.
- **Invalid/unreadable mode: concede.** C's `off` loses diagnostics. Adopt `log`. A's session override helps isolated testing, but env-first resolution defeats a global file kill switch when an inherited override remains `enforce`; file `off` must win.
- **Unmeasured one-second lookup and expensive locking: concede the budgets, not the integrity rules.** Use a measured five-second outer budget with an earlier internal deadline. Lock acquisition must be one nonblocking attempt; include parsing, fsync and logging in the deadline. No retry or stale-lock stealing. Failure allows.
- **Lifetime cap: concede coverage loss.** Adopt two reservations per dispatch, generation-bound, not a lifetime allowance. B's “count only emitted blocks” contradicts reserve-before-emit under crashes: persist the reservation first; a crash may spend a reminder without printing it. Never refund an uncertain emission.
- **Multiple preambles: concede coverage loss.** Fresh re-engagement is stated in the dispatch preamble, not the contract. Adopt current-dispatch matching, not C's blanket rejection. However, “last real user message” does not authenticate pasted text, and a task-scoped lookup alone does not prove which dispatch is CURRENT for a terminal. Verify that authority before enforce; ambiguity allows.
- **Message, evidence and integration: concede improvements.** Use A's short wording, a correlated timeout ID, B's conditional handoff hint and signal-risk tables, and A's installer regression discovery. Keep C's receipt correlation, exact I/O, privacy and atomic state.

A now supplies the best document skeleton; B supplies the best per-signal uncertainty analysis. Their rebuttals substantially converge with C's backend safety floor. I would adopt both rather than preserve C wholesale.

## Remaining holes

An unreadable Orca row means unknown identity: no block, cap creation or reset. A new positively verified dispatch gets its own allowance; generation changes do not silently reset it.

Readable, nonempty, stable transcript tails can still lag. An active Orca row cannot prove no recent completion was sent. Neither rival defines a completeness watermark. Require demonstrated Stop-time completeness or another trustworthy freshness signal; otherwise allow. Two stable reads alone are insufficient.

Mode-file mtime detects change, not who wrote it. Same-account permissions do not prevent self-disable; the worker ban is behavioral, not a security boundary. A future worker marker likewise proves neither identity nor accepted delivery by itself. Handoff mtime alone is also weak: correlate the current interrupt and successful subsequent write, with matching IDs; uncertain ordering allows.

## FINAL point table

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
