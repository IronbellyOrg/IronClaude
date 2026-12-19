# Round 2 rebuttal: Variant B (refactorer persona: technical debt, simplification, minimal-risk transformation)

- Order: second in the rebuttal order (A has rebutted).
- Inputs: `debate/round1-A.md`, `debate/round1-B.md`, `debate/round1-C.md`, `debate/round2-A.md`, `diff-analysis.md`, `blind/variant-B.md`.
- Code re-read this turn (read-only): `audit.py` 24-165; `cycle.py` 712-740, 1436-1466, 1560-1636; `cli.py` 80-140, 150-198; `tests/issue_watch/test_cli.py` 890-912; `docs/designs/issue-watcher-setup.md` 544-559. One interpreter check: `json.loads` on 200000 `[` raises `RecursionError`, which is not a `ValueError`.

## Responses to criticisms

| # | Criticism of B | Source advocate | Response | Concede Y/N |
|---|---|---|---|---|
| 1 | Oldest-first open order can lose the newest lines when a rotation runs between the two opens (FR-2; NFR-2 covers only a vanished file). | A (R1 W1; R2 N2); C (W4) | Correct. `rotate_if_needed` renames the current file to `.1` (`audit.py:163`); B holds the old `.1` and then opens a new, tiny current file, so the old current tail is skipped for that poll. The window is microseconds once per 5 MiB (`ROTATE_BYTES`, `audit.py:114`) and the next poll self-heals, but the fix is free: open the current file first. B's FR-2 changes. | Y |
| 2 | B's NFR-2 wording ("vanishes between `stat` and `open`") suggests sizing from the path. | A (R2) | Fair reading of the wording. Fix: size comes from `os.fstat` on the open handle, never `os.stat(path)`. | Y |
| 3 | No W6 acceptance check is built; a wording change plus a reader test does not meet "W6 acceptance check exists". | A (R1 W2); C (W5) | Concede. My D-6 itself admits the log names are not in the files read, so B cannot even write the check. Take A's pure reducer with C's pass/inconclusive verdict and counts-only output. B keeps the shared reader as the only reader. | Y |
| 4 | Torn lines skipped silently; no completeness flag; fewer than three lines is indistinguishable from a recovered watcher. | A (R1 W3); C (S1) | Concede the flag: add one bool, because neutral lines can also push proof of a streak out of the window (New evidence E3). Torn lines: count mid-file unparseable lines in the reader result. Keep the final unterminated line skipped and uncounted (A's own N1c). | Y |
| 5 | Unknown exits are unspecified; no pin test; a new exit falls silently outside `ALERT_EXITS`. | A (R1 W4); C (W6) | Concede. FR-7 plus NFR-4 are also ambiguous for exit 3-7 with an unknown reason ("unknown reasons are ignored" vs exit-keyed bad). Fix: classify on the int `exit` only (and `cycle_complete` for 0); an int outside the table is neutral and counted; add a pin test that `{e for _, e in REASON_TABLE.values()}` is a subset of the classified exits (that set is exactly 0,1,2,3,4,5,6,7,75, `audit.py:26-110`). | Y |
| 6 | FR-1 says "one pure function" but FR-4 and section 4 make it a method that does I/O and returns a flag. | A (R1 W5); diff X-015 | Concede the wording. The method on `AuditLog` does I/O; `consecutive_bad(lines)` is the pure part. | Y |
| 7 | 512 KiB read on every call (two files at 256 KiB each). | A (R1 W6; R2 N3) | Concede for the tighter bound: one total budget, current first, `.1` gets the remainder. It is still one constant, and it makes the race harmless when the budget stays below `ROTATE_BYTES` (A's N3). I would keep it a plain subtraction, not a branch. | Y |
| 8 | Premise text overclaims (three bad cycles "already push the stamp past 900 s"), and D-5 cites line 548 for text at 554. | A (R1 W7); diff X-021, X-022 | Concede both. Neither A's "fourth tick" nor A's R2 "within seconds" is exact: the third bad cycle ends at about 900 s + d3 - dG after the last good stamp, so the age rule can fire before, at or one tick after W8 depending on run durations. The safe wording is: at the 5-minute cadence W8 adds the reason, not a reliable lead. | Y (partly) |
| 9 | Dry-run handling is decided without asking the owner. | A (R1 W8) | Concede: add it to the owner questions. The behavior (excluded both ways) is now agreed by A. | Y |
| 10 | B's claim that five flat keys match the report's convention is false. | A (R2 row 12) | Verified. The report already has structured `counts` (dict), `stale` and `retry` (lists of dicts) (`cycle.py:1588-1596, 1631-1634`), 3 of 8 keys. And `test_status_json_has_exactly_the_design_fields` asserts both `set(report)` (line 901) and the whole dict (line 911), so 5 new keys cost five edits in each and one nested key costs one. Concede, 65%. | Y |
| 11 | `dry_run` is tested as "not true", so a string `"false"` enters the eligible stream; a bool `exit` handling is only stated for exit. | C (W6) | Concede. Eligible only when `dry_run is False` and `type(exit) is int`. Every real cycle line has both typed fields (`audit.cycle_line`). | Y |
| 12 | Nothing about hostile log text. | C (C-028) | Worse than stated: FR-11 `alert_reason` echoes "the reason string of the newest bad cycle" straight from the log. Concede. Emit it only when it is a key of `audit.REASONS`, else a fixed code. | Y |
| 13 | A/B exit 0 on an unreadable audit log with a fresh stamp (observation failure looks like success). | C (W2) | Hold, as default, with an owner question. `audit.jsonl` is created 0600 in the same `state_dir` as the store (`audit.py:141`), so a status user who cannot read it usually cannot read the store and gets exit 6 first. The hidden case needs three consecutive bad cycles with a fresh stamp, i.e. a cadence under 5 minutes, plus a read failure on the audit file alone. `audit_readable=false` is exposed. | N (default), Y (list it) |
| 14 | B silent on rotation-loss diagnosis (X-013); C's identity check and `limited` state. | C (W4) | Partly. With current-first order and one total budget below `ROTATE_BYTES` the race cannot open the same file twice or skip the newest (A's N3, which I verified against `audit.py:155-163`), so C's `(st_dev, st_ino)` and bounded-reopen machinery is not needed for W8. | Partly |
| 15 | Exits 1 and 2 counted: `ALERT_EXITS={1..7}` widens the issue's set {3..7}. | C (W6); A (R2 row 8) | Concede the default. `setup.md:558` literally says "exit 3, 4, 5, 6 or 7". Exit 1 never reaches `audit.jsonl` (`cli.py:130-136` writes only the stderr fallback), so counting it was dead weight. Exit 2 in-cycle stops do reach the log (`cycle.py:722-728`), so exit 2 stays an owner question. The one-constant design is what makes that question cheap. | Y (default) |
| 16 | Uncapped `consecutive_bad_cycles` depends on the budget (4 under one, 9 under another). | A (R2 row 17, aimed at A) | Applies equally to B's FR-11. Cap at 3 and document "3 means 3 or more". | Y |
| 17 | A's `AuditTail` result type is needed for W6 and W12; B's list plus one flag will have to grow. | A (R1, R2 row 4) | Partly. Once the flag, the skipped count and the read error are in, B's return value is the same four facts. Name it a small frozen result type. I still oppose a public cron reader and `min_cycle_lines`, and A has dropped both. | Partly |

## Updated assessment

**A.** After A's concessions (method on `AuditLog`, no public cron reader, no `min_cycle_lines`, no `cycle_id` de-duplication, unconditional `.1`, dry runs excluded, literal 3-7 default, capped count) the repaired A is close to B plus four additions: a completeness flag, a pin test, one total byte budget with current-first order, and one nested key. I accept all four. A's N1 to N8 are mostly right and I verified N5 (stderr-only list), N6 (read-only constraint) and N8 (boundary byte). What I still contest in A: N7's "within seconds" timing (it is `900 + d3 - dG`, not fixed), and the claim that a final unterminated line is "usually an append in flight" (a single `os.write` on an `O_APPEND` fd, `audit.py:143`, is not normally seen half-written; I treat it as unknown and uncounted, which A's rule (c) also reaches).

**C.** C's own advocate has conceded the planned-stop reset, the `healthy` redefinition, the null/integer contradictions, the Q2 reference and the W12 timing. What stays: the E1 to E26 matrix, bool/type rejection, the 3-7 default, the untrusted-input rules, the stopped-workspace caveat, the W6 verdict classes and the `exit 2` owner question. What I reject: the five-state evidence enum with a nullable `alert` (the exit must stay a function of age plus a proven streak), the identity and reopen machinery (not needed under one total budget), and W12 built now.

## New evidence

- **E1. Exit-keyed classification needs no kind lookup, and the pin test must cover all exit values.** Exit 7 appears on cycle lines only through entry reasons (`audit.py:92-96`, kind `entry`), while B's rule keys on `kind=="cycle"` lines and the int `exit`, so 7 works with no table walk. A pin written over cycle-kind rows would miss 7 (A conceded); a pin over every value in `REASON_TABLE` (`{0,1,2,3,4,5,6,7,75}`) covers it in one line, and non-cycle lines (for example warning `reset_refused`, exit 2) are already filtered by `kind`.
- **E2. The three-in-a-row transition table, final form.** Exit 0 with `cycle_complete` clears; exit 0 with `disabled`, `disabled_mid_cycle` or `not_enabled` is neutral (those are all the cycle-kind exit-0 reasons, `audit.py:59-64`); 75 neutral; 3, 4, 5, 6, 7 bad; 1 and 2 per owner answer (`ALERT_EXITS` constant; 1 is unreachable in the log, so its row exists only for the pin test); any other int neutral and counted; dry-run, bool exit, non-cycle lines ignored. Exit 6 on a cycle line comes from `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`; `state_dir_unwritable` is stderr only.
- **E3. Neutral floods slide proof out of the window.** With `enabled=false` the watcher writes one `not_enabled` line per tick (`cycle.py:720-721`, `_conclude(locked=False)`), and a stuck lock holder produces one `lock_held` per tick. At roughly 300 bytes per line (unsourced) 256 KiB holds about three days of ticks, so bad, bad, bad followed by days of neutral lines leaves no bad line in view and B reports run 0, no flag. The exit is unaffected in practice (a planned stop already makes the stamp stale), but the completeness bool is the only thing that tells an operator the window ran out. This is why I now back A's `window_complete`.
- **E4. Torn lines have one real source.** `AuditLog.append` raises `OSError` after a short `os.write` and leaves the partial bytes (`audit.py:143-147`); `_conclude` then writes the stderr fallback and stops appending (`cycle.py:1456-1459`). A short write on a regular file needs `ENOSPC`, quota or `EIO`, which is also the condition where the store write fails and the age rule trips. So torn-line damage to the streak is confined to a disk-full episode already covered by exit 6/age. The glued next line is one unparseable line, dropped; never resync by searching for `{` (agree with A N1a and C NFR-3.3). Because the cycle line is appended last (`cycle.py:1450`), a short write on a decision line also removes that cycle's cycle line, hiding a bad cycle; a false "three" is possible only if a clearing cycle line is the lost one.
- **E5. A hostile or corrupt line can crash `status` into the alert exit.** `json.loads` on a deeply nested line raises `RecursionError` (checked: not a `ValueError`). `status_command` catches only `StoreError` (`cli.py:190`), so any other exception escapes as a Python traceback with exit 1, the same code as "unhealthy". B's NFR-4 ("no line raises") must name `RecursionError`, `UnicodeError` and `OSError`, and AC needs a deep-nesting line and an injected `PermissionError`. Lines are ASCII by construction (`_encode`, `audit.py:126-128`), so a non-ASCII byte is damage and is skipped.
- **E6. Bounded read: B's slice already covers C's "huge line" rule.** B reads at most `max_bytes` as one slice and splits it, so a single multi-MiB line is never buffered beyond the budget; no separate code path is needed for C NFR-2.2. One refinement from A's N8 is right: seek to `offset - 1` and drop the first line only if that byte is not `\n`, otherwise a boundary-aligned slice discards a valid line and the skip count depends on the budget.
- **E7. FR-021 and lock-free are properties of the read path.** `status_command` already builds `audit.AuditLog(config.state_dir)` (`cli.py:188`) and the constructor creates nothing (`audit.py:134-136`), so wiring needs no new object. The reader must use `open(path, "rb")` and treat `FileNotFoundError` as empty; it must never call `append` (`O_CREAT`, `audit.py:141`) or `rotate_if_needed` ("call only with the lock held", `audit.py:150`) and must not take `store.lock()`. Pin it with the existing no-mtime test plus "no `audit.jsonl` is created when absent" and a status-while-`once`-holds-the-lock case.
- **E8. Call-order makes exit 6 precedence structural.** `status_report` calls `_read_store_doc(store)` first (`cycle.py:1585`); put the audit read after it, so a `StoreError` raises before any audit I/O and exit 6 beats the alert with no extra `if` (C's E24).
- **E9. Stderr-only and invisible cycles, complete list.** Not in `audit.jsonl`: exit 1 (`cli.py:134-136`); exit 2 from config load (`cli.py:84-88`); exit 6 `state_dir_unwritable` (`cycle.py:1452-1453`); any `OSError` on rotate/append (`cycle.py:1458-1459`); and, new to my FR-10, a cycle killed mid-run (SIGKILL, OOM, reboot) which leaves decision lines but no cycle line because the cycle line is appended last (`cycle.py:1450, 1456-1457`) and never writes the stamp. All of them are caught only by the age rule, so W8 cannot be the only alarm and the exit must stay `not healthy or alert` with `healthy` unchanged.
- **E10. B's unconditional `.1` already passed C's counterexample.** C's case (current: bad, 75, 75; end of `.1`: bad, bad) breaks A's old conditional fetch, but B reads both files every call and skips neutral lines in the walk, so it gets run 3. That is a real point for "no conditional" and A adopted it.

## Revised superiority table

| Point | Superior | Confidence % | Evidence |
|---|---|---|---|
| C-001 Shared reader design | Hybrid: B's `AuditLog` method + A's small frozen result (lines, skipped, exhausted, read_error) | 65 | Row 17; `cycle.py:1564` shadowing; A's `exhausted` is needed for the completeness bool (E3). |
| C-002 Reader location | B | 95 | A agreed in writing; `audit.py:131-136`; constructor creates nothing (E7). |
| X-020 Shadowed module call | B | 100 | Conceded by A (R2 row 1); `cycle.py:1564`. |
| C-003 / X-008 Byte budget | A | 60 | Row 7; A's N3 total budget below `ROTATE_BYTES` removes the race. |
| C-004 Line tolerance | Hybrid A + C (B's slice bound covers the huge line) | 75 | E4, E5, E6; bool exit and `dry_run is False`. |
| C-005 / X-002 Planned-stop exit 0 | Hybrid A + B | 100 | C's advocate conceded; `setup.md:556`; `audit.py:59-64`. |
| C-006 / X-001 Exits 1 and 2 | Hybrid C + A default 3-7; B's constant for the owner flip | 65 | `setup.md:558` text; exit 1 unreachable in the log (E9); exit 2 reaches it (`cycle.py:722-728`). |
| C-007 / X-011 Unknown exit | Hybrid C + A (ignore, count, pin test) | 70 | Row 5; E1; a false alert after a downgrade is worse than a diagnosed ignore. |
| C-008 / X-003 Dry-run | Hybrid B + C | 100 | Conceded by A; `dry_run is False`. |
| C-009 Classification mechanism | Hybrid A + B (A's pin over all exits, B's single constant) | 80 | E1. |
| C-010 Rotation window | Hybrid: B's unconditional `.1` + A's open order and total budget | 75 | E10; row 1; A's R2 row 6. |
| C-011 Completeness | A (boolean) with C's codes as diagnostic only | 70 | E3; C's null `alert` is the source of X-017. |
| C-012 / X-013 Rotation race | A (order + budget invariant); C's identity check not needed for W8 | 65 | Row 14; `audit.py:155-163`. |
| C-013 / X-009 JSON placement | A (one nested key) | 65 | Row 10: report already structured; 1 key vs 5 in both assertions at `test_cli.py:901, 911`. |
| C-014 / X-007 `healthy` meaning | Hybrid A + B | 100 | C's advocate conceded; `cycle.py:1627`; E9. |
| C-016 / X-006 Unreadable audit log | A/B default, listed as an owner question | 55 | Row 13; C's fail-closed is a fair alternative. |
| C-018 Alert sink caveats | C | 80 | `setup.md:557` matches the stopped-workspace caveat; B's exit-only sink stays. |
| C-020 / X-004 W12 timing | Hybrid A + B | 95 | C's advocate called deferral the lower-regression default. |
| C-022 W15 split | B | 80 | FU-4 runbook part now (`setup.md:558`), full rewrite after live tests; A and C hybrid agree. |
| C-023 / X-012 W6 check | Hybrid A reducer + C verdict | 75 | Row 3; B's no-checker route under-delivers. |
| C-025 / S-005 Test plan | Hybrid A + C, B's "edit existing files" where no new boundary | 70 | C's regression inventory; A's cut-point property test and byte counter; B avoids new files for reducers. |
| C-027 Count cap | C | 70 | Row 16: uncapped run depends on the budget. |
| C-028 Untrusted input | C | 85 | Row 12 (B's `alert_reason` echo); E5. |
| C-029 Import boundary | Hybrid A + B | 85 | Both cite `test_module_boundaries.py`; `audit.py` stays stdlib-only. |
| S-004 Edge-case matrix | C | 85 | E1 to E26 relabelled for the merged rules. |
| S-006 Do-NOT-build / order of work | B | 85 | A and C's advocates both credit it. |
| X-010 Cron-log format | C | 95 | Conceded by A; `audit.py:389-411`. |
| X-019 Q2 reference | A | 100 | C's advocate conceded. |
| X-024 Exact-field-set test | C | 100 | Conceded by A and B; `test_cli.py:901, 911`. |
| A-017 / X-022 Premise | Hybrid B + C | 70 | Direction right, certainty wrong; timing is `900 + d3 - dG`, so neither "third tick" nor "within seconds" is exact. |
| A-006 Budget holds three cycles | Hybrid A + C | 75 | Unmeasured; flag plus counted bytes make failure safe. |
| New: reader must not raise into the alert exit | B (NFR-4 extended) | 85 | E5; `cli.py:190` catches only `StoreError`. |

## Agreement list

- AGREE X-020 / C-002 -> B (method on `AuditLog`, called after the store read).
- AGREE X-024 -> C (update `test_cli.py:901` and `911` on purpose).
- AGREE C-010 / C-012 -> hybrid: B's unconditional `.1`, A's current-first order from the open handle, one total budget below `ROTATE_BYTES`.
- AGREE C-003 -> A (single total budget).
- AGREE C-011 -> A (`window_complete` boolean; C's codes diagnostic only).
- AGREE C-013 / X-009 -> A (one nested key).
- AGREE C-006 / X-001 -> hybrid C + A (default 3-7, exit 2 as owner question, B's constant).
- AGREE C-007 / X-011 and C-009 -> hybrid: ignore-and-count plus A's pin test over all exits.
- AGREE C-008 / X-003 -> hybrid B + C (and A's OQ-3 stays as an owner question).
- AGREE C-005 / X-002 and C-014 / X-007 -> hybrid A + B.
- AGREE C-023 / X-012 -> hybrid A reducer + C verdict (B concedes).
- AGREE C-027 -> C (cap at 3).
- AGREE C-028 / C-004 -> C (bool exit, `dry_run is False`, closed reason output, no resync of glued lines), plus `RecursionError` handling.
- AGREE S-004 -> C (E1 to E26 as test rows).
- AGREE X-010 -> C (cron capture is mixed text, counts and fixed codes only).
- AGREE C-018 -> C (stopped-workspace caveat, deduplication left to the monitor).
- AGREE C-020 / X-004 -> hybrid A + B (W12 deferred).
- AGREE A-017 / X-022 -> hybrid B + C (premise challenged, certainty softened).
- AGREE S-006 / C-022 -> B.
- AGREE X-014 -> fix A (reader, W8 and W6 in one change).
- NOT AGREED: C-016 default (keep A/B exit unchanged, owner question); C's nullable `alert` and five-state evidence; identity/reopen machinery for W8.
