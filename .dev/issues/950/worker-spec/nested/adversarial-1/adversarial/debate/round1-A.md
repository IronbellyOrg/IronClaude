# Round 1: Advocate for Variant A

## Position
Variant A should be the base because its resolver, exception-table and decision-core split (A lines 7-13) lets a new identity source or exception land as one function and one row without touching the core. It is also the only variant that found the existing test that breaks (`tests/cli/test_install_hooks.py:999`).

## Steelman
**B:** B's I1-I4 and D1-D3 tables give every signal a false-positive column, a false-negative column and an "on doubt" action (B lines 20-37). That is the best reviewer aid of the three. B also adds a cheap extra check (`CLAUDE_CODE_SESSION_ID` equals payload `session_id`) and an exact promotion rule: zero would-block lines on non-worker sessions.
**C:** C is the most rigorous on runtime state. It uses a lock directory, an fsync atomic replace, reserves a block before printing it, and makes event keys idempotent (C lines 48-50). It reads only named input fields and never mixes JSON with exit 2 (C line 46). It treats more than one preamble candidate as unknown (C line 14), which is the right answer to A-002.

## Strengths claimed
1. Extension scaffolding. C-011 and the 949 nonce fit "as one more resolver under the same rule" (A line 23), and the E1-E9 table is ordered and testable one row at a time (A lines 38-48, 90).
2. Real breakage found. Line 999 asserts `settings["hooks"]["Stop"] == [user_stop]` against the real hooks.json (line 969), and I read that line. Line 1184 checks only `[0]` and survives. A is the only variant that names this (A line 88).
3. Correct installer list. `_FRESHNESS_SCRIPTS` is at `install_hooks.py:42` and is iterated at `:269`. Neither B's `_SCRIPTS` nor B's `:99` exists; line 100 is `_LEGACY_SCRIPTS`.
4. Timeout parity. hooks.json gives `launch-level-guard.sh` `"timeout": 5` (lines 120-121, verified), and A matches it.
5. Safety. E8 requires the typed interrupt AND a handoff file (A line 50), which closes B's OR loophole for ordinary WC-15 writes.

## Weaknesses identified in B and C
1. B: the installer list name and line are wrong (X-004). B also misses the line-999 break, so following B as written turns CI red.
2. B: S6 uses OR (B line 44), so any handoff write excuses a stop in the middle of a chain, which WC-14 forbids.
3. C: allowing a timed-out ask silently (C line 38) repeats the stranded timeout the brief reports. Recovery then depends on coordinator supervision that C itself says it "cannot guarantee" (C line 42).
4. C: an invalid mode value turns the guard off (C line 54), so one typo silently disables it. A treats an invalid value as `log`, which never blocks and keeps the record.
5. C: a 1-second Orca budget (C line 29) has not been measured. It risks leaving identity permanently unknown.

## Concessions
- A's plain `.count` file has no lock and no reserve-before-emit. Merge in C's design.
- Reading "first user entry only" fails on re-engagement (A-002). Merge in C's "multiple candidates mean unknown" rule.
- A does not prevent worker self-disable mechanically; it only raises it as an owner question (A line 98).
- A should copy B's FP/FN columns and C's rule that the log holds no transcript text.

## Shared assumptions
- **A-001 QUALIFY.** `command -v orca` in my shell resolves to `/home/coder/.config/orca/linux-orca-cli-shim/orca`, a shim directory in the user's config. The hook subprocess PATH is not observed. A logs the raw failure and allows, so the P2 phase must confirm the call works from the hook.
- **A-002 QUALIFY.** The contract does say "an answer that arrives after the worker has settled is carried by a new Task" (WORKER-CONTRACT.md:64), which supports a fresh session. I did not find the "fresh preamble" re-engage text in the contract. A re-engaged session is plausible, so the identity check should be "exactly one preamble, else unknown".
- **A-003 QUALIFY.** I ran no live Stop event. Every variant allows when the transcript is unreadable. A lagging file causes a false block only in enforce mode, and the P2 live check plus the Orca-row authority (A line 29) are the guard.

## Point table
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
