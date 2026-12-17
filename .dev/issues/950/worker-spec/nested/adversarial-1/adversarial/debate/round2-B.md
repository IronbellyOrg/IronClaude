# Round 2: Advocate for Variant B (rebuttal)

## 1. Answers to criticism of B
- **Wrong list name `_SCRIPTS`, missed `test_install_hooks.py:999` (A, C): concede.** `_FRESHNESS_SCRIPTS` at `install_hooks.py:42`; the `:999` equality test must be rewritten.
- **S6 uses OR (A, C): concede.** WC-15 handoffs happen after ordinary chain steps, so a file alone cannot excuse a stop. Use AND with matching IDs.
- **6 s hook timeout: concede.** Use 5 s.
- **Invalid mode unstated: concede.** Invalid or unreadable means `log`.
- **Three off switches are redundant (A, round2-A drops `disabled`): concede.** Mode file value `off` does the same job; one fewer file to misread.
- **Plain count file is not crash safe (C): concede** for the reserve-before-emit and lock; keep B's count semantics (count only emitted blocks).
- **Cap of 2 is arbitrary (A, C): counter.** It is the smallest number that fits one omitted-completion block plus one timed-out-ask block; round2-A now agrees.

## 2. Updated view
A's resolver/exception layering is the better document skeleton, and its line-999 find is real. C's state and I/O contract is the right safety floor. B's value is the signal-level doubt analysis, which A has now absorbed. Round2-A's merge is mostly complete and correct.

## 3. What I adopt
From A: layering, `:999` fix, 5 s, ordered exception table, S3/S4 false-block notes. From C: lock, reserve-before-emit, event key, named fields only, no transcript text in logs, receipt correlation.

## 4. Holes in the round2-A merged rules
1. **Finding the CURRENT dispatch.** "Latest preamble" is ambiguous: a pasted or quoted preamble in a later real user message would win. Rule: collect preambles from real user-message events only; take the last; accept it only if its Task and Dispatch IDs equal the dispatch Orca lists for this handle as active. Orca is authority; the transcript only names the candidate. Mismatch or zero or unreadable means unknown, allow.
2. **Cap keyed by dispatch ID when the Orca row is unreadable.** Unreadable row means identity unknown, so no block is ever emitted and no counter is touched. The cap key is read only after identity is confirmed, so there is no state to corrupt. Log `orca_exit` and the unknown reason.
3. **`stop_hook_active`.** Round2-A says it allows the next stop, which makes a cap of 2 unreachable within one chain. State: true means allow and do not count; the cap bounds blocks across separate Stop events.
4. **Re-engagement.** A new dispatch ID gets a fresh cap. Say so, so a reviewer does not read it as a bypass.
5. **Handoff file "after" the interrupt.** Define it by file mtime later than the interrupt's transcript event, not wall clock alone.

## 5. Final point table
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
