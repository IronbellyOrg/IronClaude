# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Mode: B (generated variants), blind (variants anonymised as A, B, C)
- Rounds completed: Round 1, Round 2, Round 2.5 invariant probe. Round 3 skipped because depth is standard.
- Convergence achieved: 100% of debated points (72 of 72); strict 90% (72 of 80)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (Variant A: architect persona; Variant B: refactorer persona; Variant C: QA persona)
- Diff points in scope: 80 (12 S + 31 C + 25 X + 12 promoted [SHARED-ASSUMPTION] A rows), from `diff-analysis.md`
- Invariant probe: `invariant-probe.md` (27 rows, INV-001 to INV-027)
- Status: BLOCKED_BY_INVARIANTS

## Round 1: Advocate Statements

### Variant A Advocate (architect persona)

# Round 1 advocate statement: Variant A

- Persona: architect (priority: maintainability and extension scaffolding, code domain)
- Inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, `diff-analysis.md`, `seed-brief.md`
- Code re-read this turn (read-only): `audit.py` 26-105, 131-165, 389-412; `cycle.py` 27, 45, 493, 528-541, 855-876, 1421-1464, 1562-1601, 1659; `cli.py` 86, 131-135, 179-197; `tests/issue_watch/test_cli.py` 893, 901, 1006, 1031, 1079, 1140; `docs/designs/issue-watcher.md` 120, 406, 727, 733; `docs/designs/issue-watcher-setup.md` 546-558

## Position Summary

Variant A should be the base of the merge. It is the only variant that fixes the architecture as two named seams: one byte-bounded reader in `audit.py`, and pure reducers in `cycle.py`. It lists the extension points W12, a new exit code and an outside alert sink, and backs the classification table with a pin test, so a new exit code fails a test until someone classifies it. Its state rules are correct in the places where C contradicts the runbook and the code: planned stops are neutral, `healthy` keeps its meaning, the window carries a completeness flag, and the reader opens the current file first. A has real defects that must be fixed in the merge: the call to `read_tail` is shadowed by the `audit` parameter (X-020), the exact-field-set test is missed (X-024), dry-run cycles can clear a live streak, and a Python bool passes as an int `exit`.

## Steelman of B

B's strongest argument is that it is the smallest change that meets the issue. B is the only variant that challenges the premise (section 1.1, U-010). The health stamp is written only by a `cycle_complete` cycle, and `setup.md:548` says the 900 s rule "is three missed 5-minute cycles". So at the 5-minute cadence a run of bad cycles already makes `status` exit 1, and W8 adds the reason and independence from the cadence, not a first signal. That reframing is right in direction (A-017). B also finds the shadowing trap that A missed (U-011, verified at `cycle.py:1564`: `audit: audit.AuditLog | None`). Inside `status_report` the name `audit` is the instance, so a module-level `audit.read_tail` cannot be called there, and B puts the reader on `AuditLog` (section 4, "add one method `read_lines`"). B's `ALERT_EXITS` constant makes the owner's answer to Q2 a one-token change. Its "Do NOT build" list and four-step order of work are good discipline for whoever implements the spec. Its document catches are real: `issue-watcher.md:127`, the section 10.3 sentence, and the runbook phrase "reads only the local store", which is actually at `setup.md:554`. Splitting W15 into "FU-4 part now, full rewrite later" (U-015) is also the right split.

## Steelman of C

C's strongest argument is that the requirements are stated as behavior that can be tested. The E1-E26 matrix (U-016) is the most complete list of edge cases in any variant: a bool `exit` (E18), a string `dry_run` (E20), a single huge line (E21), store-error precedence (E24), and "never completed" combined with three bad cycles (E25). C alone names the test that A and B break: `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`) asserts `set(report) == {...}` at line 901, so every added key fails it (U-017, X-024). Excluding dry runs in both directions (FR-2, A4) means a manual `once --dry-run` cannot wipe a live streak. Keeping exits 1 and 2 neutral matches the literal issue set {3..7}. For the rotation race, C's file-identity check (FR-3) does not depend on a `cycle_id` that only cycle lines carry. C's untrusted-input rules (NFR-3.3, NFR-3.4, A15), its R-7 (exit 1 now has a wider meaning for existing consumers) and its stopped-workspace caveat (FR-5, which matches `setup.md:557`) are all correct additions that A lacks.

## Strengths claimed

1. **Two seams, each with one owner (L2: C-001, C-002, U-007).** A section 1 says: "W8, W6 and later W12 are reducers; none of them opens a file itself. New consumers add a reducer, not a reader." The reader sits beside the writer, which owns the format and the rotation constants (`audit.py:114` `ROTATE_BYTES`, `AuditLog` at 131-164). The reducers sit beside `status_report` (1562) and `slo_numbers` (1659). Each reducer is a pure function of `(lines, now)` (NFR-5), so it can be tested without a `state_dir`. The `AuditTail` return value carries `skipped`, `files_read`, `exhausted` and `read_error`. Those are exactly the facts W6 needs for its coverage verdict and W12 needs for completeness. B returns a list plus one `readable` flag, so W6 and W12 would have to change the reader later. C states the same facts as behavior but gives no signature and no location, which leaves room for two readers to be written.
2. **Extension scaffolding is stated explicitly (L2).** The end of A section 4 lists four extension points, and none of them changes the reader: W12 calls `read_tail` with a 7-day budget; a new exit code adds one row and fails the pin test until it does; an outside sink wraps `status --json`; a check for the cron-log blind spot reuses `read_jsonl_tail`. No other variant names its extension points.
3. **A pin test forces every exit to be classified (L3: C-009, U-002).** AC-13 says every cycle-kind exit in `REASON_TABLE` must have a class. I verified that the cycle-kind exits are 0, 1, 2, 3, 4, 5, 6 and 75 (`audit.py:26-64`). Exit 7 comes only from entry reasons (`audit.py:92-96`) through `_cycle_reason` (`cycle.py:1421-1425`), and A's row 7 says exactly that: "resolved from entry reasons". B has no pin test, so a new exit falls silently outside `ALERT_EXITS`. C's A3 pins a fixed list of exits, so it does not catch a new reason that arrives with a new exit.
4. **Planned stops are neutral (L3: C-005, X-002).** A gives exit 0 with reason `disabled`, `disabled_mid_cycle` or `not_enabled` the class "neutral, unchanged (planned stop says nothing about health)". B agrees. The runbook (`setup.md:556`) says "A planned stop raises the alert too", and these cycles do not write the stamp. Under C's reset rule, turning the kill switch on wipes a live streak. Then, after the switch is turned off again, the same fault needs three more ticks before it alerts. Under A, the fault alerts on its first tick after the restart. C's document item 7 also misquotes line 556 (X-016).
5. **Exit 2 counts as bad, and the code supports it (L3: C-006, X-001).** In-cycle stops with exit 2 are written to `audit.jsonl` in the cycle line. `origin_mismatch` is raised at `cycle.py:757` and 1314, `account_id_mismatch` at 804, and `orca_not_found` at 1287. `_conclude` appends the cycle line at 1437-1457. These failures repeat on every tick and need a person to fix them, which is exactly what W8 is for, and C's "ignore" means W8 never fires on them. Exit 1 (`cycle_crashed`) is written to stderr only (`cli.py:134`), so A's "bad" row for exit 1 costs nothing on `audit.jsonl`. A keeps the decision answerable by the owner (OQ-2, R-4: "one table row each to flip").
6. **One completeness flag, with no contradictions (L3: C-011, U-001).** In FR-6, `window_complete` is false when the visible lines run out before the walk reaches a good line or three bad lines: "a log cut by rotation therefore never invents an alert and never hides one that the visible lines prove." C's five-state `audit_evidence` plus an `alert` that can be null produces its own contradictions (X-017: E3 and E14 report an integer streak under `short`, while FR-4 says the streak is null). B has no flag at all, so a short history looks the same as a good one.
7. **`healthy` keeps its meaning (L3: C-014, X-007).** A FR-7 says: "`healthy` keeps its current meaning ... `status` exits 1 when `not healthy or cycle_streak.alert`". The existing test that the exit code follows the age (`test_cli.py:1079`) and every consumer that reads `healthy` keep their meaning. C redefines `healthy` while its NFR-4.2 promises that "Existing JSON field names and shapes stay" (X-018).
8. **The rotation read is correct against the real rename order (L3: C-010, C-012).** `rotate_if_needed` renames `.1` to `.4` downward and then the current file to `.1` (`audit.py:157-163`). A opens `audit.jsonl` first (FR-3). If a rotation runs between the two opens, the worst case is a duplicate line, which `cycle_id` removes; no line can be lost. B opens the oldest file first ("`audit.jsonl.<rotations>` down to `audit.jsonl.1`, then `audit.jsonl`", FR-2). If a rotation runs between B's opens, B holds the old `.1` and then opens a new, empty current file, so it loses the newest lines, which are the ones that decide the streak.
9. **The tightest byte bound (L3: C-003, X-008).** A NFR-3 sets one total budget, `STATUS_TAIL_BYTES` = 256 KiB, read from the current file first, with `.1` read only for the remainder. AC-9 proves the bound with a file wrapper that counts bytes. B reads at most 512 KiB on every call, because it always reads both files. C allows 1 MiB per file. All three are cheap, but A's single constant is the easiest bound to reason about and to tune after FU-1.
10. **The test plan follows the writer (L2: C-025, U-005).** Fixtures are built with `audit.cycle_line` (`audit.py:300`). A property test cuts a real stream at random points. AC-10 also proves that `status` runs while another process holds the `once` lock (U-009).
11. **W12 is deferred and gets its own budget (L2: C-020, X-004).** OQ-8 says: "build the `slo_numbers` caller after 7 days live, through `read_tail` with its own budget, so `status` keeps its 256 KiB bound." C's build-now design either reads seven days of log on every 5-minute `status` call or shows `slo_complete: false` most of the time.
12. **The W6 check is code that can be tested (L2: C-023, X-012).** `cycle.shadow_acceptance(lines, cron_lines)` is a pure reducer, and AC-15 tests it. "Named reason" means a key of `audit.REASONS` (`audit.py:112`), which also accepts the exit-7 entry reasons. B builds no check at all, only new wording and a reader test, so the success criterion "W6 acceptance check exists" is not met.
13. **The Q2 reference is correct (U-003).** A R-6 says that design Q2 (`issue-watcher.md:873`) is the question about the retry argv, not the alert sink, and that the sink belongs to FU-4. C's OQ-1 says Q2 "answered 'default: no new infrastructure'", which is wrong (X-019).

## Weaknesses identified in B and C

### Variant B

1. **Reading the oldest file first can lose the newest lines (L3: C-010, C-012).** FR-2 opens `.1` before `audit.jsonl`. `rotate_if_needed` renames the current file to `.1` (`audit.py:163`), and the writer creates a new current file on its next append (`audit.py:141`, `O_CREAT`). If a rotation runs between B's two opens, B reads the old `.1` and then an empty or near-empty new current file, so the newest cycle lines are not read. NFR-2 covers only a file that vanished, not a rename.
2. **No W6 check is built (L2: C-023, X-012).** B section 1.2 says "build now, as a doc change plus a test over the reader". The brief's success criterion is "W6 acceptance check exists"; a change to the wording is not a check.
3. **Torn lines are skipped silently, and there is no completeness flag (L3: C-004, C-011).** FR-4 says "skipped silently", so an operator cannot see a torn-line rate or tell a cut window from a clean one. Under FR-9, fewer than three lines gives "no alert", which looks the same as a recovered watcher.
4. **Unknown exits are not defined, and no pin test exists (L3: C-007, X-011).** An exit outside `ALERT_EXITS` is silently not bad. B does not say whether it clears the streak, and nothing fails when `REASON_TABLE` gains a new exit.
5. **The spec contradicts itself on the reader's form (L2: X-015).** FR-1 says "one pure function" that returns a list, but FR-4 adds a `readable` flag and section 4 makes it a method that does I/O.
6. **It reads more than it needs (L3: C-003).** FR-5 says "Both files are always read", which is up to 512 KiB on every call, even when the current file alone decides the streak.
7. **It overstates the current alert, with a wrong line (L1/L3: X-021, X-022).** Section 1.1 says three bad cycles "already push the stamp past 900 s". The rule is "above 900" (`setup.md:548`), so exit 1 appears at about the fourth tick, and only at the 5-minute cadence. D-5 cites line 548 for wording that is at line 554.
8. **Dry runs are decided without asking the owner (L3: C-008, U-006).** B ignores dry-run lines inside the definition of FR-6 and never raises it as an owner question.

### Variant C

1. **Exit 2 is ignored, but in-cycle exit-2 lines do reach the log (L3: C-006, X-001).** `origin_mismatch` (`cycle.py:757, 1314`), `account_id_mismatch` (804) and `orca_not_found` (1287) end the cycle through `_Stop`, and the cycle line is appended at 1456-1457. A watcher stuck on one of these fails on every tick, and C's rule never fires. C's OQ-2 reasons that "the existing age check ... already surface[s] them", which is true only at the 5-minute cadence and gives no reason.
2. **Planned stops reset the streak, against the runbook (L3: C-005, X-002, X-016).** C's table row 0 says "Good, including disabled, not-enabled ... Reset". `setup.md:556` says "A planned stop raises the alert too"; a cycle that ends `disabled` writes no stamp. C's document item 7 claims to be consistent with that line, but it is not.
3. **`healthy` is redefined (L3: C-014, X-007, X-018).** FR-4 says "`healthy` shall mean ... with no alert or evidence read failure", while NFR-4.2 says existing shapes stay. C's own R-7 admits that existing consumers change meaning.
4. **The null and integer rules contradict each other (L3: X-017).** FR-4 says "`consecutive_bad_cycles` ... null when evidence is incomplete", but E3 and E14 return integers under `short`, and E16 says "alert false (or null with short)". An implementer cannot pass all of these at once.
5. **An unreadable log makes `status` exit 1 (L3: C-016, X-006).** A file with permission mode 000 (E23) makes the runbook one-liner (`setup.md:551`) report "needs attention" while the watcher itself is healthy, and the problem is in the monitor's access, not in the watcher.
6. **W12 is built now inside `status` (L2: C-020, X-004).** Adding `slo` and `slo_complete` to every `status` call pulls a seven-day read into the hot path, which conflicts with C's own NFR-2.1 bound, or it reports `slo_complete: false` most of the time. The brief leaves W12 as an open question, and its trigger is "7 days live".
7. **There is no interface (L2: S-001, S-002, C-002).** "Observable behavior only" leaves the reader's location and signature open. That is the main maintainability risk for a reader meant to serve three consumers.
8. **A wrong reference (L2: X-019).** OQ-1 cites Q2 at `issue-watcher.md:873` as the answer about the sink. Q2 is the question about the retry argv.
9. **The reader carries generations `.1` to `.4` (L3: C-010).** FR-1 says "Generations are the current log and rotations 1 through 4". That widens the reader W8 needs with no consumer that needs it now. Minor points: the test line is cited as 1078 instead of 1079, and "~300 bytes per line" has no source (X-023).

## Concessions about A

1. **X-020 is a real bug in the sketch (L2).** `status_report(store, audit: audit.AuditLog | None, ...)` (`cycle.py:1562-1564`) shadows the module, so `audit.read_tail(audit.state_dir, ...)` as A section 4 writes it would raise `AttributeError`. Fix: take B's placement and make `read_tail` an `AuditLog` method (`self.state_dir` already exists, `audit.py:135`). Keep `read_jsonl_tail` as a module function that the method calls. The seam stays the same.
2. **X-024: AC-11 is wrong.** It says the existing tests "pass untouched", but `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`, set equality at 901) fails on any new key. The merge must update that test deliberately and add a pin for the new key (C's R-6).
3. **X-003: dry runs should not clear a live streak.** A's "classified like live" lets a manual `once --dry-run` success clear a real alert. During the shadow run `healthy` is already false (`setup.md:556`), so counting dry runs adds a reason but no change to the exit. I accept C's rule (excluded in both directions) as the default and keep OQ-3 as the owner's question.
4. **A Python bool passes as an int (L3, A-015).** FR-4 says "an `int` `exit`", but `isinstance(True, int)` is true. Adopt C's E18: a bool `exit` is invalid, skipped and counted.
5. **Rotation identity (L3: C-012, X-013).** Removing duplicates by `cycle_id` covers only cycle lines. Decision lines, which W12 and W6 also read, have no unique id, so a rotation between the opens can count them twice. A merged design should keep A's open order and add C's file-identity check (`st_dev`, `st_ino`), dropping the second handle when both name the same file.
6. **X-010: the cron log is not JSON lines.** A calls the cron log JSON lines. It is mixed text, and only the `stderr_fallback` lines are JSON (`audit.py:410-411`). `read_jsonl_tail` still works, because FR-2 skips non-JSON lines, but its skip count would mean nothing there. Adopt C's framing: report counts and fixed codes only, never raw cron text (NFR-3.4, A15). Also, fallback lines have no `cycle_id` (`audit.py:410`).
7. **X-014: A contradicts itself on packaging.** Section 1 says "W6 same PR as the reader", while OQ-7 says W6 goes in a second PR. I keep section 1, because a second consumer is what proves the seam, and OQ-7 should be removed.
8. **The pin test leaves gaps.** AC-13 pins only cycle-kind exits. It should also cover non-zero entry-kind exits (exit 7, `audit.py:92-96`), because those resolve into the cycle line.
9. **The premise is not challenged (A-017).** A does not say that the age rule already fires at about the fourth bad tick at the 5-minute cadence. B's section 1.1 point belongs in the merged scope text.
10. **There is no edge-case matrix (S-004).** A's AC list is thinner than C's E1-E26. The merge should take C's rows as test cases, under A's classification.
11. **No untrusted-input rule (C-028).** A's NFR-7 covers what goes out, not what comes in. Add C's rules: no eval, no backtracking regex, and a line longer than the bound is skipped without being buffered.
12. **The fail-loud rule for an unknown exit can cause false alerts.** If the writer is newer than the reader, every cycle counts as bad. The pin test makes this rare inside one package version, so I keep the rule, with medium confidence.

## Shared-assumption responses

A-001: QUALIFY - The exit-code sink is the right default and needs nothing new, but the spec must say the poller has to run outside the workspace it watches. `setup.md:557` already says this, and C's FR-5 states it; A should add it.
A-002: QUALIFY - Reusing exit 1 is right, but its meaning gets wider. Document this (C's R-7) and expose `cycle_streak.alert` and its reason so a consumer can tell an old stamp from a bad streak.
A-003: ACCEPT - `lock_held` is a skipped overlap, and the exit-75 path never rotates (`issue-watcher.md:727`). A lock holder that is stuck is still caught by the 900 s age rule.
A-004: QUALIFY - Treating 3 to 7 as bad is the right default, but `rate_limit_clamped` (5) and a single issue's `launch_unknown` (7) may repeat in normal running. FU-1 live data should confirm this, and each exit is one table row to change.
A-005: ACCEPT - `resolve_exit` (`cycle.py:493`) is the only place exits are combined, and `_conclude` appends exactly one cycle line per cycle (`cycle.py:1437-1457`).
A-006: QUALIFY - This is not guaranteed, because decision lines grow with the number of issues looked at. A's R-2 and `window_complete` cover the case where it fails: no false alert. The budget is one constant, to tune after FU-1.
A-007: ACCEPT - Each line is written with one `os.write` on an append fd (`audit.py:139-147`), and a rename keeps the order inside a file. Exit-75 lines are appended without the lock, but they are still single atomic appends.
A-008: ACCEPT - `status` builds one `AuditLog(config.state_dir)` (`cli.py:188`). W6's two logs must be reduced separately and never merged into one streak. That is C's rule, and A should state it.
A-009: ACCEPT - Rotation renames files and never truncates them, so open handles stay valid. This holds only if the current file is opened first (A FR-3); B's order breaks it.
A-010: QUALIFY - Having no time window is right, because the age rule is the time guard. A should say this explicitly, as B and C do.
A-011: QUALIFY - A trigger needs something that observes it. `gh_calls` is already in every cycle line (`cycle.py:1445`), and the store size is one `stat`. Each new issue for W9 or W13 must name how its trigger is observed.
A-012: ACCEPT - `launch.py:76` still marks the operation-id keys `[PROPOSAL, UNVERIFIED]`. W10 and W11 cannot be accepted without a live test.
A-013: QUALIFY - The #814 comment is not in the files read. The spec should quote the comment or link to it, as B's D-6 admits, and not rely on wording taken from memory.
A-014: ACCEPT - A read with `open(..., "rb")` changes no mtime, and `test_cli.py:1140` pins that `status` leaves every mtime unchanged and creates no audit file.
A-015: QUALIFY - This holds for lines written by `cycle_line`. The reader must still reject a bool `exit` (C's E18), and `stderr_fallback` lines have no `cycle_id` (`audit.py:410`).
A-016: ACCEPT - The signature is `slo_numbers(lines: Iterable[dict], doc, now)` (`cycle.py:1659`), and an oldest-first list of dicts fits it unchanged. A's AC-14 proves that.
A-017: QUALIFY - B is right that at the 5-minute cadence the age rule fires at about the fourth bad tick (`setup.md:548`). W8 still adds the reason, independence from the cadence and an earlier signal; A should say so in its scope text.

## Final table

| Point | Superior | Confidence % | One-line evidence |
|---|---|---|---|
| C-001 Shared reader design | A, with B's method placement | 75 | `AuditTail` carries `skipped`, `files_read`, `exhausted` and `read_error`, which W6 and W12 need. B returns a list plus a flag; C gives no signature. Placing the reader on `AuditLog` fixes X-020. |
| C-005 Exit 0 | A (= B) | 80 | `setup.md:556`: a planned stop writes no stamp. C's reset lets the kill switch wipe a live streak. |
| C-006 Exits 1 and 2 | A (= B) | 70 | In-cycle exit-2 stops reach `audit.jsonl` (`cycle.py:757, 804, 1287, 1314` -> 1456). Exit 1 goes to stderr only (`cli.py:134`), so counting it costs nothing. |
| C-008 Dry-run cycles | C | 65 | Under A, a dry-run success clears a live streak. During the shadow run `healthy` is already false (`setup.md:556`). |
| C-010 Rotation window | A | 70 | Current file opened first, then `.1` from the remainder of the budget. B's oldest-first order loses the newest lines when a rotation runs between opens (`audit.py:163`). |
| C-013 Status JSON fields | A | 60 | One nested additive key keeps the change to the field-set test at `test_cli.py:901` to one key, and has room for later fields. Five or seven flat keys spread across the contract. |
| C-014 `healthy` meaning | A (= B) | 80 | `test_cli.py:1079` and existing consumers rely on the age-only meaning. C contradicts its own NFR-4.2 (X-018). |
| C-016 Unreadable audit log | A | 55 | A permission problem in the monitor is not a fault in the watcher. A records `read_error` without flipping the exit; C's exit 1 at E23 is defensible but noisy. |
| C-020 W12 scope | A (= B) | 75 | Seven-day SLO numbers on every 5-minute `status` call conflict with the byte bound. The trigger is "7 days live". |
| C-023 W6 acceptance check | Hybrid A + C | 65 | A's pure reducer and runbook snippet, plus C's inconclusive class, rule never to merge two repos' logs, and counts-only cron report. B builds no check. |
| X-001 Do exits 1 and 2 count | A (= B) | 70 | Same as C-006. OQ-2 keeps it the owner's choice, and it is one table row to change. |
| X-002 Planned-stop exit 0 | A (= B) | 80 | Same as C-005. C's document item 7 misquotes `setup.md:556` (X-016). |
| X-003 Dry-run cycles | C | 65 | Concession 3: excluded in both directions is safer, and costs no exit signal during the shadow run. |
| X-004 W12 timing | A (= B) | 75 | Same as C-020. |
| X-006 Unreadable log and exit | A | 55 | Same as C-016. The JSON field still exposes the problem. |
| X-007 Meaning of `healthy` | A (= B) | 80 | Same as C-014. |
| A-006 Budget always holds 3 cycles | A | 70 | Only A states the assumption (R-2) and makes failure safe with `window_complete`, so a cut window never produces a false alert. |
| C-009 Classification mechanism | A | 75 | The AC-13 pin against `REASON_TABLE` fails when a new exit arrives; B has no pin, and C pins a fixed list. |
| C-011 Completeness flag | A | 65 | One boolean with no contradictions, against C's five-state enum, which contradicts itself (X-017). |
| C-012 / X-013 Rotation race | Hybrid A + C | 70 | A's open order (no lost lines) plus C's `st_ino` identity check, which also removes duplicate decision lines. |
| X-008 Byte budget | A | 60 | One total of 256 KiB, current file first, proven by a counting wrapper (AC-9). |
| X-010 Cron-log format | C | 70 | Cron captures mixed text, and only `stderr_fallback` lines are JSON (`audit.py:410-411`). |
| X-020 Shadowed module call | B | 90 | `cycle.py:1564`: the `audit` parameter is the instance, so the call must be a method. |
| X-024 Exact-field-set test | C | 90 | `test_cli.py:893/901` asserts set equality, so it must be updated deliberately. |
| C-028 Untrusted input | C | 70 | No eval, no backtracking regex, a huge line skipped without buffering, and the A15 hostile-text test. |
| S-004 Edge-case matrix | C | 80 | E1-E26 covers the bool `exit`, the string `dry_run` and store precedence. Use it as test cases under A's classification. |
| A-017 Premise | B | 70 | `setup.md:548`: the age rule already fires at about the fourth bad tick at the 5-minute cadence. |


### Variant B Advocate (refactorer persona)

# Round 1 advocacy: Variant B (refactorer persona)

Debate inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, `diff-analysis.md`. Code spot-checked read-only under `src/superclaude/cli/issue_watch/`.

## Position Summary

Variant B is the lowest-risk transformation path. It adds one read method on an existing class, one pure rule, five flat additive fields and no new exit code, module or verb. It leaves `healthy` unchanged and defers W9 to W15 with named triggers. Its real gaps are narrow and cheap to patch: no completeness flag, no pin test for exit classes, an unstated rotation-race note, and a missed exact-field-set test. I would merge A's `window_complete` and pin test into B, not adopt A's or C's larger surface.

## Steelman of A

A's strongest argument is that one layer should own format and rotation (`audit.py`) while pure reducers own meaning (`cycle.py`), so W8, W6 and W12 each add a reducer and never a reader (A section 1). That seam is real, and I agree with it.

What A gets right, with evidence:
- `window_complete` (U-001, C-011): a log cut by rotation or a spent budget can never invent an alert or hide a proven one. A states it as FR-6 and risk R-2.
- AC-13, the pin test (U-002): every cycle-kind exit in `REASON_TABLE` must have a streak class, so a new exit fails until someone classifies it. This closes the gap behind C-009 and C-007.
- "Fail loud" on unknown int exits (C-007, U-008): a writer newer than the reader still raises the alert.
- R-6 (U-003): the design's Q2 at `issue-watcher.md:873` is the retry-argv question, not the sink. I checked the design text and A's reading is the careful one.
- OQ-3 (U-006): A is the only variant that raises dry-run counting as an owner decision instead of fixing it silently.
- Rotation race handling (C-012, U-004): open order plus `cycle_id` de-duplication.

## Steelman of C

C's strongest argument is that an alert that can be silently wrong is worse than none, so every undecidable case should be made visible. Its tri-state `alert` (null when undecidable) and `audit_evidence` enum (`complete/short/missing/limited/error`) do that (U-019). The E1 to E26 matrix (S-004, U-016) is the most testable artefact of the three. It covers a boolean `exit`, a string `dry_run`, a huge line, never-completed plus three bad, and store-error precedence. Strengths beyond that:
- The regression-surface table (U-017) names the real tests and flags `test_status_json_has_exactly_the_design_fields`. I confirmed it at `tests/issue_watch/test_cli.py:893`, where `set(report) == {...}` pins the exact key set.
- Untrusted-input rules (U-020, C-028): no eval, no backtracking regex, hostile text never echoed.
- Stopped-workspace caveat (U-022) and "dedup belongs to the monitor".
- R-7 (U-021): exit 1 now means "needs attention".
- The W6 checker's inconclusive class (U-018).
- Its fail-closed instinct on unreadable evidence (C-016, X-006) is defensible for a health check.

## Strengths claimed

1. Smallest structural footprint (S-001, C-002, S-006). B adds `AuditLog.read_lines` on the existing class (B section 4). I verified that `AuditLog` (`audit.py:131`) already owns `state_dir`, `path` and the `.1` to `.4` naming, so the reader needs no new module, dataclass or boundary rule. A adds a frozen `AuditTail` dataclass, `read_jsonl_tail`, `classify_cycle`, `CycleStreak` and `shadow_acceptance`. C adds five test files and seven fields.
2. B found a call-site trap the others missed or got wrong (U-011, X-020). In `status_report` the parameter `audit` is annotated `audit.AuditLog | None` (`cycle.py:1564`). Inside the function `audit` is the instance, not the module. A's FR-7 call, `audit.read_tail(audit.state_dir, ...)`, would therefore raise AttributeError, because `AuditLog` has no `read_tail`. B's method-on-the-instance design avoids this, and the parameter was already unused (`cycle.py:1579`: "accepted for the fixed signature and not read"). Using it is the least invasive change.
3. B tested the premise (S-003, U-010). Section 1.1 notes that `HEALTH_AGE_S = 900` (`cycle.py:45`) and `issue-watcher-setup.md:548` ("900 seconds is three missed 5-minute cycles") already trip exit 1. That reframes W8 as reason plus cadence independence, and it justifies "no new exit code".
4. `healthy` keeps its meaning (C-014, X-007). B exits 1 on `not healthy or alert` (FR-12) and changes `cli.py:197` only. C redefines `healthy` while NFR-4.2 says "Existing JSON field names and shapes stay" (X-018), which is C's own contradiction. Changing `healthy` also changes what every existing consumer of the field reads.
5. `ALERT_EXITS` is a single constant (U-012, X-001). Owner question Q2 (exits 1 and 2) becomes a one-token change. A and C also say each row is "one-line" to flip, but B's form is the most direct.
6. Neutral planned stops (C-005, X-002). B and A agree that `disabled`, `disabled_mid_cycle` and `not_enabled` leave the run unchanged. C resets the streak on them, so flipping the kill switch would clear a live crash alert. That is also hard to square with the runbook's own `setup.md:556` ("A planned stop raises the alert too"). C's doc item 7 cites that line for the opposite promise (X-016).
7. Dry-run lines are ignored (C-008, X-003). Dry-run cycles never write the health stamp, so letting them move the streak would mix shadow-run noise into the live alert. B and C agree here; A is the outlier.
8. Rotation window is one fixed rule (C-010). B always reads `.1` then current, at 256 KiB each, for at most 512 KiB (FR-5, NFR-3). It is deterministic and bounded, with no conditional "read `.1` only if fewer than three lines and budget remains" branch (A) and no generations `.1` to `.4` loop (C). Fewer branches means fewer states to test.
9. Reduced scope is argued, not asserted (C-020, X-004, C-022). W12 is deferred with a trigger (7 days live), and `slo_numbers` stays pure (B section 1.2). W15 is split: the FU-4 runbook part now, the full rewrite after S17 live tests. C ships `slo` and `slo_complete` inside `status` before any live numbers exist.
10. Operational discipline (U-013, U-014). B has an explicit Do-NOT-build list and a four-step order of work with the tree green after each step (section 4). It also catches stale docs the others skip: `issue-watcher.md:127`, section 10.3 and the "reads only the local store" wording. The last one is real: I found it at `issue-watcher-setup.md:554` (B cites 548, see Concessions).
11. The five flat fields fit the existing shape (C-013, X-009). `status_report` returns flat typed scalars (`cycle.py:1580`). Five flat keys follow that convention. A nests an object, and C adds seven keys including a null-able tri-state.

## Weaknesses identified in A and C

1. A, X-020: `audit.read_tail(audit.state_dir, ...)` is wrong as written (verified above). It is easy to fix, but it shows the spec was not run against the real signature.
2. A, X-014: A says W6 is "same PR as the reader" in section 1 and "second PR" in OQ-7. That is an internal contradiction in the delivery plan.
3. A, X-024 (shared with B): AC-11 says existing tests "pass untouched", yet `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`) asserts `set(report) == {...}` and will fail on any new key. This is the same miss as B's.
4. A, C-001 and C-023: `AuditTail`, `read_jsonl_tail` for the cron log and `shadow_acceptance` add three public interfaces. A reads the cron log "as JSON lines" (X-010), but `stderr_fallback` (`audit.py:389`) writes mixed text to stderr. The reducer's input contract is unproven.
5. A, C-008: it counts dry-run lines like live ones. A dry-run success (exit 0, `cycle_complete`) then clears a live alert, which is the exact case C's A4 forbids.
6. C, X-001/C-006 (the worst one): C ignores exits 1 and 2. Its own E10 ("Bad, exit 1, bad, exit 2, bad ... alert true") shows a crash/config loop can never alert by itself. Exit 1 is the most obvious failure signal a watcher has. B and A count it, and B can flip the choice with one constant.
7. C, C-005/X-002: all exit 0 reset, including `disabled` and `not_enabled`. This lets a planned stop erase a real alert.
8. C, X-017: `consecutive_bad_cycles` is "null when evidence is incomplete" in FR-4 but an integer under `short` in E3 and E14. E2 labels a good cycle `short` although FR-3 says a recent good cycle "is decisive". E16 says "alert false (or null with short)". The tri-state is not self-consistent.
9. C, X-018: FR-4 redefines `healthy`; NFR-4.2 says existing shapes stay. `healthy` is wider than "age only" for every consumer after the change (R-7 admits the meaning shift).
10. C, X-019: OQ-1 and doc item 3 say Q2 at `issue-watcher.md:873` answered "default: no new infrastructure", but no sink answer exists at that line. A's R-6 has it right.
11. C, C-003 and NFR-2: a 1 MiB per-file default is justified by "roughly 300 bytes per cycle line", which has no source in the files read (X-023). Also C's mid-read file-identity check, bounded re-open and `limited` state add concurrency machinery that a lock-free tail read on a periodic poll does not need (see Concession 5).
12. C, C-020: W12 built now with no live data. A's own reason (a 7-day window needs a larger byte budget than `status` should spend) argues against loading it into the 256 KiB `status` path.
13. A and C, scope: a refactorer would not accept either as a first PR. Each adds a new public API or test file set that becomes legacy surface before FU-1 supplies real line sizes.

## Concessions about B

1. X-022: section 1.1 overclaims. "Three bad cycles already push the stamp past 900 s" is true only around the fourth 5-minute tick, and only at that cadence. The direction of the argument (the premise is weaker than the brief says) holds, but the certainty does not.
2. X-024 (shared with A): B does not name `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`), which fails on any new key. B's test table lists the field set only as a new test. C's R-6 is the only variant that gets it right.
3. X-021: D-5 cites runbook line 548 for "reads only the local store"; the text is at `issue-watcher-setup.md:554`. Minor, but a citation error.
4. X-015: B's FR-1 says "one pure function ... returns a list of dicts", but FR-4 and section 4 make it a method that does I/O and returns a `readable` flag too. The wording is inconsistent.
5. C-011/U-001: B has no completeness flag. On a short or cut window B simply gives no alert. That is safe against a false alert, but it hides why. A's `window_complete` is better and should be merged in.
6. C-007/X-011 and U-002: an unlisted int exit is outside `ALERT_EXITS`, so its effect is unspecified. A's pin test (AC-13) plus "fail loud" is the better answer.
7. C-012/U-004: B is silent on the rotation race. A rotation between the two opens can drop lines, so a status call may miss one alert. This is low impact because `status` is polled repeatedly and the next call self-heals, but B should say so.
8. C-016/X-006: with a fresh stamp and an unreadable audit file, B gives exit 0. The age rule still fires within about 900 s, so I judge B acceptable. C's fail-closed choice is a legitimate owner decision that B should list.
9. C-023/X-012 and X-025: B's W6 is a doc change plus a reader test, with no checker, and B admits (D-6) that the log names are not in the files it read. If #814 requires a runnable check, B underdelivers.
10. C-028: B says nothing about hostile log text. NFR-4 (tolerant) covers parsing but not output hygiene. It is cheap to add one line ("only ints, bools and closed-table reasons are emitted").

## Shared-assumption responses

A-001: QUALIFY - exit-code sink is right and needs no new infrastructure, but a poller must stay alive; adopt C's stopped-workspace caveat in the runbook.
A-002: QUALIFY - reusing exit 1 is the least-change path, but its meaning widens from "stale" to "needs attention" (C's R-7); document it and leave the runbook one-liner untouched.
A-003: QUALIFY - neutral is right for an overlap skip, but a stuck lock holder is caught only by the 900 s age rule, so say so in the runbook.
A-004: QUALIFY - exits 3 to 7 as bad is the issue's own set, but `rate_limit_clamped` (5) and one issue's `launch_unknown` (7) may be steady state; keep the constant easy to edit and re-tune after FU-1.
A-005: ACCEPT - `resolve_exit` (`cycle.py:493`) is the one combiner, so keying on the written `exit` is correct; stderr-only cycles stay a documented blind spot.
A-006: QUALIFY - 256 KiB per file plus `.1` very likely holds three cycle lines, but nobody measured line size; add A's `window_complete` as the safety net and tune after FU-1.
A-007: ACCEPT - single writer, one `os.write` on an `O_APPEND` fd (`audit.py:141`), rename-based rotation; append order is time order.
A-008: ACCEPT - one config, one `state_dir`, one stream per call; no repo merging.
A-009: ACCEPT - each line is one append and rotation is a rename, so open handles stay valid; the residual race is lost lines, not corruption (Concession 7).
A-010: QUALIFY - a line-count rule with no time window is simplest, but old bad lines can alert long after the event; the age rule is the only time guard and the spec should say so.
A-011: QUALIFY - triggers are only useful if observed; `status` shows neither call counts nor store size, so each follow-up issue should name how the trigger is observed.
A-012: ACCEPT - `launch.py:76` still marks the operation-id key paths `[PROPOSAL, UNVERIFIED]`; W10 and W11 need live tests.
A-013: QUALIFY - the #814 comment is the authority for W6 wording, but B (and the diff-analysis) say it was not in the files read; the spec author must fetch it before wording is final.
A-014: ACCEPT - a plain `open(..., "rb")` of an existing file changes no mtime; `test_cli.py:1140` pins it and docs change in the same PR.
A-015: ACCEPT - per the diff-analysis spot-check, cycle lines carry int `exit`, bool `dry_run` and closed-table reasons; B's FR-6 still defensively ignores a bool `exit`.
A-016: ACCEPT - hand-built lines in `test_slo_helper.py` match the parsed shape, and B's AC-12 tests exactly that.
A-017: REJECT - as stated it is contradicted: `HEALTH_AGE_S = 900` and `setup.md:548` already trip exit 1 near the fourth missed tick, so W8's value is reason and cadence independence, not a first signal (B's point, with the X-022 caveat on certainty).

## Final table

| Point | Superior | Confidence % | One-line evidence |
|---|---|---|---|
| C-001 reader design | Hybrid (B method + A's completeness fields) | 60 | B's `AuditLog.read_lines` avoids the shadowing trap; A's `skipped`/`exhausted` info is worth keeping. |
| C-005 / X-002 exit-0 planned stops | B (A equal) | 80 | Neutral stops cannot clear a crash alert; C's reset-all contradicts `setup.md:556`. |
| C-006 / X-001 exits 1 and 2 | B (A equal) | 75 | C's own E10 shows a crash/config loop never alerts; B's one constant flips it. |
| C-008 / X-003 dry-run | B (C equal) | 70 | Dry-run cycles never write the stamp; A lets a dry run clear a live alert. |
| C-010 rotation window | B | 60 | Fixed `.1` plus current is deterministic; A is conditional, C loops to `.4`. |
| C-013 / X-009 JSON placement | B | 60 | Flat typed scalars match `cycle.py:1580`; A nests, C adds seven keys. |
| C-014 / X-007 `healthy` meaning | B (A equal) | 85 | C redefines it against its own NFR-4.2 (X-018). |
| C-016 / X-006 unreadable audit log | B (A equal), owner to confirm | 55 | Age rule still fires within about 900 s; C's fail-closed is a fair alternative. |
| C-020 / X-004 W12 timing | B (A equal) | 85 | Reducer needs live data and a larger budget than `status` should spend. |
| C-023 / X-012 W6 deliverable | Hybrid (A's reducer, B's reuse) | 50 | B's no-checker route may underdeliver on #814; A's reducer is pure but couples the cron log. |
| A-006 byte window holds 3 cycle lines | A (via `window_complete`) | 65 | Nobody measured; A's flag turns a wrong guess into a safe no-alert. |
| C-011 short history / completeness | A | 70 | `window_complete` says why there is no alert (U-001). |
| C-009 / C-007 classification mechanism | Hybrid (B constant + A pin test) | 70 | AC-13 pin makes an unknown exit fail loudly; B's set is smaller. |
| C-012 rotation race | A (minor) | 55 | `cycle_id` de-dup and open order; low impact because next poll self-heals. |
| X-020 wrong call on `audit.read_tail` | B | 90 | Verified: `audit` is the `AuditLog` instance in `status_report` (`cycle.py:1564`). |
| X-024 exact-field-set test | C | 90 | Verified at `test_cli.py:893`; only C names it. |
| X-016/X-017/X-018 (C internal contradictions) | A or B over C | 80 | C contradicts its own planned-stop, null-streak and field-stability claims. |
| X-022 stamp-already-alerts claim | A and C over B (as stated) | 60 | `setup.md:548` supports "near the fourth tick", not "three". Direction right, certainty overstated. |

### Variant C Advocate (QA persona)

# Round 1 — Variant C — QA advocate

## Position Summary

Variant C is the strongest acceptance-test basis because its E1–E26 matrix makes missing, malformed, rotated and unreadable evidence observable rather than equating all of them with success (S-004, C-011, C-016). I advocate C's evidence contract and input boundaries, not its contradictions: retain A/B's established age-only `healthy` meaning and neutral planned stops, and repair C's ambiguous short-history results before implementation (X-002, X-007, X-017).

## Steelman of A

A's strongest argument is architectural separation: its Scope and split says, “New consumers add a reducer, not a reader,” and FR-1/FR-6 give bounded input and an explicit completeness flag (C-001, C-011). This creates independently testable file handling and decision rules rather than three unrelated parsers. Its FR-4 table distinguishes a completed cycle from a planned stop; that distinction protects recovery semantics (C-005). Its AC-13 reason-table pin and AC-9 byte-counting fixture are excellent regression gates; its Test plan also proposes random truncation tests (C-009, C-025). These are real strengths worth importing into C, even though the proposed call wiring needs correction.

## Steelman of B

B's strongest argument is reducing the changed surface. Its Smallest-diff implementation path reuses the existing audit object and signature, explicitly rejects another reader and another command, and orders reader → rule → status → docs (S-006, C-002). Its AC-1 and AC-2 correctly test alert and recovery with a fresh health stamp, preventing an old-age failure from falsely proving the new rule works. Its scope table also separates the immediate W8 runbook update from the full W15 live-test rewrite (C-022). B is right to ask what W8 adds beyond the existing age alarm; that premise check deserves retention even though the precise timing claim needs qualification (S-003, X-022).

## Strengths claimed

1. **L3: distinguish evidence loss from a healthy result.** C FR-3 says, “A budget that hides the cycle needed to decide is incomplete history, not proven recovery”; FR-4 separately names `missing`, `short`, `limited` and `error` (C-010, C-011, C-016). This gives QA a checkable difference between a new installation with two failures and a truncated view hiding a third. Acceptance should pair identical visible lines with different coverage metadata and require different evidence diagnoses. A's completeness flag helps, but B's simple run length cannot express this distinction.

2. **L3: decide on eligible outcomes, not merely three physical cycle records.** C FR-3 explicitly says, “A neutral exit does not count toward the three-outcome target” (C-010). That guard is essential when overlaps or dry runs occupy the current tail: the reader must continue into the previous generation if the live rule remains undecidable. C's FR-2 also states the counter is reconstructed without persistent state; repeat calls cannot themselves increment it (C-027).

3. **L3: precise type and dry-run boundaries.** C FR-2 explicitly rejects boolean exits and requires boolean `dry_run`; E18/E20 and A3/A4 turn those rules into fixtures (C-004, C-008, X-003). Its wording, “A dry-run success cannot clear a live alert,” covers the dangerous direction as well as false alarms from dry-run failures. The writer's actual schema has separate bool and int types in `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py`, `_TYPES`, and requires both fields for cycle records. A is less explicit about bool rejection, and its FR-4 deliberately mixes shadow and live outcomes.

4. **L3: rotation safety has an explicit identity and retry budget.** C FR-3 requires file identity, no duplicate capture after rename, and bounded reopens (C-012, X-013). This matches the real writer's rename operation in `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py`, `AuditLog.rotate_if_needed`. The acceptance fixture should rotate between opens and prove each opened file contributes once, while the byte and open counters remain bounded. C does not require trusting a log-supplied identifier to establish file identity.

5. **L2: W6 has a real verdict, not merely successful parsing.** C FR-6 requires supplied would-launch/refusal expectations, separates the two audit sources from the live streak, and makes missing sources, unknown reasons and truncated coverage inconclusive (C-023, X-012). “A known failure reason is still a failure” prevents the weak acceptance oracle “every reason has a known name.” A11/A12 test the checker without turning it into permission to enable the watcher. This is stronger than B's wording-only delivery and more explicit than A's reducer about absence of evidence.

6. **L1/L2: requirements map to observable outcomes and existing regression risks.** C's Edge-case matrix defines E1–E26, while Test plan and regression surface and R-6 specifically identify the exact-field-set assertion as requiring deliberate update (S-004, S-005, C-025, X-024). This is a stronger implementation handoff than saying existing keys stay unchanged: an additive key still breaks an exact-set assertion. This claim credits C's cited regression inventory and the diff analysis's verification; I did not independently inspect the test files or run tests.

7. **L1/L3: closed diagnostic codes protect the output boundary.** C FR-4 and NFR-3.4 require fixed codes rather than copied log text; A15 tests hostile content, and NFR-2.2 forbids buffering a multi-MiB physical line whole (C-028). These are measurable acceptance conditions, not a general instruction to be tolerant. A has useful output hygiene too; C adds the explicit cron-text and oversized-line test surfaces.

8. **L2: delivery is not confused with observation.** C FR-5 says every unhealthy check remains non-zero and leaves deduplication to the monitor; it also admits a stopped workspace cannot deliver a check (C-018). This avoids adding hidden alert state or claiming that a local exit code alone reaches an operator. These delivery limits belong beside acceptance, not behind an assumption that cron mail is configured.

## Weaknesses identified in A and B

1. **A's rotation trigger counts the wrong population (C-010).** FR-1 stops fetching older history when it has three `kind=cycle` records, whereas FR-5 skips neutral outcomes. Counterexample: the current generation contains bad, 75, 75; the previous generation ends with bad, bad. A's trigger can omit the two failures needed to prove the streak. C FR-3 instead stops when the rule is decidable. Acceptance must include this counterexample, not only two bad current records plus one previous record.

2. **A/B permit an observation failure to look successful to an exit-only monitor (C-016, X-006).** A FR-8 expressly leaves the exit unchanged on a read error; B FR-4/FR-12 records a flag but likewise keeps the exit rule. With a fresh age and unreadable audit history containing three failures, both can return 0. C's separate evidence-failure exit condition is superior, provided it does not redefine `healthy` and does not call an unreadable stream a proven bad streak. Test permission failure and mid-read failure with a fresh store, not only with an already stale one.

3. **A's example call is not executable as written (X-020).** Its Module and interface sketch calls `audit.read_tail(...)` inside `status_report`; in `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/cycle.py`, `status_report` binds `audit` to an `AuditLog` instance or None, not the module. B correctly catches this. C should adopt B's method placement or an unambiguous import name, then keep reducers free of file access (C-001, C-002).

4. **B has no adequate rotation-loss diagnosis (C-012, X-013).** FR-2 opens oldest first and NFR-2 treats a vanished generation as skipped; it does not specify how to detect history lost when rotation occurs between opens. A short result can therefore be an incomplete capture rather than genuinely short retained history. C FR-3's file identities and `limited` result directly expose that ambiguity; QA should exercise rename between every pair of opens, not assume lock-free means race-free.

5. **B under-delivers W6, while A under-specifies mixed cron evidence (C-023, X-010, X-012).** B's scope row promises a doc change plus a reader test, not the repeatable expectation checker required by the brief. A FR-10 sends cron input through a JSON-lines reader, but a cron capture can also hold the plain `cycle:` and `exit:` output described in Shadow rollout of `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher-setup.md`. In `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py`, `stderr_fallback` produces JSON with only kind/time/host/exit/reason, without `cycle_id` or `dry_run`. C's raw-text framing and separate fallback diagnosis avoid assuming the normal audit schema applies to all cron evidence. Acceptance needs mixed text plus fallback JSON and must not silently bless unexplained text.

6. **B's type and unknown-exit rules are incomplete; A widens classification (C-004, C-006, C-007, X-001, X-011).** B tests `dry_run` not true, so a string `"false"` can enter its eligible stream; unlisted integer exits have no stated transition. A treats every unknown integer as bad and includes exits 1/2, expanding the named failure set. C is preferable as a scope-preserving default: invalid types are rejected, unknown integers are diagnosed without claiming they are known failures, and 1/2 stay neutral pending an owner answer. A/B are right that repeated crashes/config failures deserve attention; that argument supports an explicit policy decision, not pretending the brief already made it.

## Concessions about C

1. **Planned stops should not prove recovery (C-005, X-002, X-016).** A/B have the superior rule: only a completed live cycle clears; disabled/not-enabled/disabled-mid-cycle remain neutral. C FR-2 clears on every exit 0, while Documentation changes item 7 muddles streak and age alarms. Alerting in `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher-setup.md` expressly says, “A planned stop raises the alert too.” Preserve that age warning and add a fixture showing a planned stop after three failures does not certify recovery. This is a genuine correction, not a wording preference.

2. **C changes an existing field's meaning (C-014, X-007, X-018).** Design 10.2 of `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher.md` defines `healthy` as age <= 900. C FR-4 makes it depend on alert and evidence errors while NFR-4.2 promises compatibility. Keep the age-only field as A/B do; compose the exit from age failure, proven streak, and C's explicit evidence-failure policy. Test the intentionally possible combination `healthy=true`, `alert=true`, exit 1.

3. **C's nullability is not a deterministic acceptance oracle yet (X-017).** FR-3 calls a recent good cycle decisive, but E2 labels it `short`; E16 allows “false (or null with short).” Resolve to one rule: a decisive good cycle gives count 0/alert false; completely consumed short retained history gives its exact count 0–2/alert false; truly unavailable or limited undecidable history gives null count/null alert. Keep evidence coverage and decision certainty separate. E14 must distinguish exhausted retained history from budget exhaustion. E11 should also state chronological ordering unambiguously: its text says good after bad while its tuple begins with 0.

4. **C invents an owner answer (X-019).** Owner questions in `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher.md` concern the full-argv retry form under Q2, not a chosen alert sink. C OQ-1 and Documentation changes item 3 are wrong. Adopt A's R-6: record exit-only delivery as a proposed default under FU-4, not as permission already granted.

5. **W12 is defensible preparation, not an approved scope expansion (C-020, X-004).** C correctly separates building a caller from reviewing seven live days, and Design 10.3 already describes the four-number reducer. But the brief explicitly leaves W12's scope open, and the existing FU-10 row says “after 7 days live.” A/B's deferral is the lower-regression default. Keep C's partial-history labeling and reader compatibility test; add the production SLO surface only after the owner chooses it. Even then, a single oldest timestamp cannot prove gap-free seven-day coverage; C needs an explicit coverage oracle before claiming `slo_complete=true`.

6. **C needs a concrete boundary and numeric resource caps (S-001, S-002, C-001, C-002, C-003, C-029).** “Small fixed cap” is not a testable number, and 1 MiB per file is not a total-call budget when reopens are allowed. Import A's reader/result/reducer separation and B's instance-call wiring; declare exact total bytes, files and attempts for each consumer. C's larger default does not prove three relevant outcomes fit. The diff's X-023 also correctly flags C's unsupported approximate line size and inaccurate test-line citation; remove the size claim and cite tests by name.

7. **Skipping corruption proves a filtered streak, not the true lost outcome (C-004, S-004).** C E7 intentionally ignores a torn intervening line; R-3 admits that the lost line might have been a clearing cycle. Do not describe this as proof of uninterrupted real failures. Retain deterministic skip/count behavior required by the brief, but say explicitly that the streak is over valid observed eligible records. Likewise, “same logs give identical reports” in A14 needs fixed `now` and fixed store input because age and SLO windows are time-dependent; C's reader-only determinism is the narrower valid claim.

## Shared-assumption responses

A-001: QUALIFY - Exit-only is the appropriate proposed default, not guaranteed delivery; C FR-5 explicitly requires a running consumer and admits stopped-workspace silence (Strength 8).
A-002: QUALIFY - Reuse exit 1 but publish its broader attention-needed meaning and preserve age-only `healthy`; C R-7 identifies the consumer risk and Concession 2 preserves compatibility.
A-003: QUALIFY - Keep 75 neutral as C FR-2 and A/B's exit tables require, but never let repeated overlaps reset stale age; neutral does not mean the lock holder is healthy.
A-004: ACCEPT - The brief's Success Criteria explicitly name exits 3–7; classify the one cycle result, without exemptions for an operationally expected rate limit or partial success (C FR-2).
A-005: QUALIFY - Count one recorded resolved result, not individual entry reasons; verified `resolve_exit` is the combiner, but verified `stderr_fallback` means not every attempted cycle reaches the normal stream.
A-006: REJECT - No proposed byte tail guarantees three eligible live outcomes; neutral/dry-run traffic and cut coverage defeat that assumption, so use C FR-3's explicit limited-evidence result (Weakness 1, Concession 6).
A-007: QUALIFY - Use append order within a captured stream, not timestamp order or an assumed global clock; verified `_conclude` appends even when not locked, so a single always-locked writer is not a safe premise (C FR-1/FR-3).
A-008: ACCEPT - Keep each configured stream separate; C FR-6 expressly forbids merging two repositories into a W8 streak even though W6 compares evidence from two sources.
A-009: QUALIFY - Verified single append writes and rename rotation support a lock-free design, not a transactionally consistent snapshot; require C FR-3 identity checks and NFR-3.1 torn-line handling (Strength 4).
A-010: ACCEPT - C FR-2 explicitly defines no time window; old failures persist until a qualifying recovery and age remains an independent health check, not an implicit streak timeout.
A-011: QUALIFY - Keep the triggers in the scope table, but require named observation evidence before opening implementation scope; the verified design Follow-up table specifies call pressure and store size, not automatic trigger detection.
A-012: ACCEPT - Preserve live-test gates and the no-second-session invariant; verified operation-id paths remain marked PROPOSAL/UNVERIFIED, matching C Scope and delivery gates and R-10.
A-013: QUALIFY - Follow the brief's corrected W6 wording and caller-supplied source paths; the actual issue-814 comment was not independently read, so do not invent filenames or claim deployment acceptance (C FR-6, B D-6).
A-014: ACCEPT - Retain read-only/no-lock/no-created-file behavior and update the documented read set in the same change; C NFR-1 and A6 make this an observable requirement rather than an assumption.
A-015: QUALIFY - The verified normal writer schema has these typed fields, but logs are untrusted and verified stderr fallback lacks cycle identity and dry-run fields; C FR-2 rejects malformed normal records and FR-6 handles fallback separately.
A-016: QUALIFY - The verified SLO reducer accepts oldest-first dicts, including decision records; compatibility tests must preserve launched/claimed decisions, not feed only W8-eligible cycles (C FR-1/FR-7, A AC-14).
A-017: REJECT - There is already an age-based exit-1 alarm, not a three-failure-specific alarm; the verified age comparison remains healthy at exactly 900 seconds, so B's exact third-tick assertion is also too strong (S-003, X-022).

## Final table

Confidence concerns the comparative recommendation, not owner approval of an unsettled default. “Hybrid” names the specific combination in the evidence column; no row treats a proposed policy as an existing decision. This table includes every S-/C-/X- item in the Summary's highest-severity list, plus other points on which I hold a firm view.

| Point | Superior | Confidence % | One-line evidence |
|---|---|---|---|
| C-001 | Hybrid (A+B+C) | 97 | A separates reader/reducers; B avoids the shadowed module call; C adds explicit coverage and bounded cron-text evidence. |
| C-005 | Hybrid (A+B) | 98 | A FR-4 and B FR-7 keep planned stops neutral; C's reset would claim recovery without a completed live cycle. |
| C-006 | C | 91 | C FR-2 keeps 1/2 outside the brief's named 3–7 set pending an explicit owner choice; it does not label them successful. |
| C-008 | Hybrid (B+C) | 98 | C A4 tests both false-alarm and false-recovery directions; B also excludes dry-run records. |
| C-010 | C | 98 | C FR-3 counts eligible outcomes toward decidability; A FR-1's three cycle-kind records can be three mostly neutral records. |
| C-013 | Hybrid (A+C) | 94 | A's nested extension reduces top-level churn; C's nullable decision and evidence diagnosis preserve information; defer optional SLO fields. |
| C-014 | Hybrid (A+B) | 99 | Design 10.2 defines age-only `healthy`; C FR-4 silently broadens it despite NFR-4.2's compatibility promise. |
| C-016 | Hybrid (C+A+B) | 95 | C E23 exposes observation failure via exit 1; retain A/B's separate age-only field rather than rewriting its meaning. |
| C-020 | Hybrid (A+B+C) | 93 | Default to A/B deferral while scope is open; retain C's partial-history labeling and reducer compatibility acceptance. |
| C-023 | C | 98 | FR-6/A11 require matching expectations and an inconclusive verdict for missing or incomplete sources; B promises only wording plus a reader test. |
| X-001 | C | 91 | Neutral 1/2 is a narrower proposed default than A/B's policy expansion, with the owner question kept explicitly open. |
| X-002 | Hybrid (A+B) | 98 | Successful completed live cycles clear; disabled/not-enabled outcomes do not update the health stamp and should not certify recovery. |
| X-003 | Hybrid (B+C) | 98 | C E17/A4 prevents shadow success clearing live failures; A explicitly includes shadow cycles. |
| X-004 | Hybrid (A+B+C) | 93 | A/B avoid unapproved W12 delivery; C usefully separates seven-day review from code and identifies coverage semantics for a later caller. |
| X-006 | Hybrid (C+A+B) | 95 | Unreadable evidence must be visible to the exit-only sink, but age compatibility and store-error precedence must remain intact. |
| X-007 | Hybrid (A+B) | 99 | Preserve the published age meaning and compose exit conditions outside `healthy`. |
| A-006 | Hybrid (C+A) | 99 | Reject “always fits”; C diagnoses limits and A AC-9 measures actual bytes rather than relying on approximate line sizes. |
| S-001 | Hybrid (A+C) | 96 | C's behavioral requirements support black-box acceptance; A's module/result boundary supplies the missing implementable seam. |
| S-004 | C | 99 | E1–E26 exposes boolean exits, wrong dry-run types, oversized lines and store precedence as explicit cases, subject to X-017 repairs. |
| S-005 | Hybrid (B+C) | 95 | Preserve C's regression inventory and matrix while using B's existing-test-file strategy where new files add no independent boundary. |
| S-006 | B | 96 | Smallest-diff implementation path supplies an explicit no-build list and four-step order, unlike C's mostly behavioral scope statement. |
| S-009 | Hybrid (B+C) | 95 | B catches the stale local-store-only description; C names shadow-review and planned-stop documentation, but its Q2 attribution must be removed. |
| S-010 | Hybrid (A+B+C) | 96 | A/B's AC identifiers and C's E-row matrix should have explicit cross-links; prefix choice itself changes no acceptance behavior. |
| C-004 | C | 98 | FR-2, E18 and E20 explicitly reject bool exits and non-bool dry-run values; NFR-2.2 bounds a single oversized line. |
| C-007 | C | 93 | FR-2/E19 explicitly diagnose an unknown integer without inventing success or classifying it as a known bad exit. |
| C-009 | Hybrid (A+C) | 97 | C's total typed classification needs A AC-13's automatic reason-table coverage pin to catch future writer changes. |
| C-011 | C | 98 | Missing/short evidence is distinct from limited/error evidence, after X-017 makes every result single-valued. |
| C-012 | C | 97 | FR-3 covers identity changes, bounded reopens and limited evidence, not merely duplicate cycle tokens or vanished-file skipping. |
| C-015 | Hybrid (C+A+B) | 96 | Keep C's separate evidence-failure condition and store precedence while preserving A/B's age-only output field. |
| C-018 | C | 98 | FR-5 explicitly leaves deduplication to the monitor and admits stopped-workspace silence. |
| C-022 | Hybrid (B+C) | 97 | Both separate immediate W8 instructions from the full W15 rewrite that depends on live captures. |
| C-025 | Hybrid (A+C) | 98 | Combine C's named regression inventory with A's truncation property tests and counted-byte fixture. |
| C-027 | C | 95 | FR-2 caps the decision counter at three and reconstructs it from input, avoiding an unnecessary lifetime failure count. |
| C-028 | Hybrid (A+C) | 99 | Keep closed reason tokens from A and C's explicit hostile-cron-text and oversized-line acceptance checks. |
| C-029 | Hybrid (A+B) | 98 | Both state the stdlib-only audit boundary; C omits it and should inherit the existing module-boundary gate. |
| X-010 | C | 99 | C frames cron as raw mixed text; verified normal console output and reduced stderr JSON cannot share the normal audit-schema assumption. |
| X-012 | C | 98 | FR-6's pass/inconclusive checker is a deliverable with an oracle, not merely a doc correction or successful parsing. |
| X-013 | C | 97 | File identity diagnoses the rename race without using a log-supplied cycle id as the sole duplicate-capture guard. |
| X-016 | Hybrid (A+B) | 99 | The verified Alerting text says planned stops raise the age alarm; C's promise to the contrary must be narrowed. |
| X-017 | Hybrid (C+A) | 99 | Keep C's evidence categories but A FR-6's decisive-good rule; replace E16's alternative answers with one exact expected result. |
| X-018 | Hybrid (A+B) | 99 | Maintaining a bool's name and type does not preserve compatibility when its established meaning changes. |
| X-019 | A | 100 | A R-6 correctly identifies Q2 as retry argv; the verified Owner questions contain no approved alert-sink answer. |
| X-020 | B | 100 | B catches the instance/module shadowing; verified `status_report` binds the name to the passed audit object. |
| X-022 | Hybrid (B+C) | 99 | Keep B's premise check and C's exact threshold tests; a healthy age of exactly 900 seconds does not already fail the age test. |
| X-024 | C | 98 | C R-6 names the exact-field-set regression that an additive schema change must update; this test detail is independently verified by the diff analysis, not rerun here. |


## Round 2: Rebuttals

### Variant A Rebuttal

# Round 2 rebuttal: Variant A (architect persona: maintainability and extension scaffolding, code domain)

- Order: first in the rebuttal order.
- Inputs: `debate/round1-A.md`, `debate/round1-B.md`, `debate/round1-C.md`, `diff-analysis.md`, `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`.
- Code re-read this turn (read-only): `src/superclaude/cli/issue_watch/audit.py` 110-189, 389-413; `cli.py` 80-159; `cycle.py` 715-739, 1415-1469, 1605-1634 (and grep hits 45, 639, 1375-1383); `tests/issue_watch/test_cli.py` 893-912; `docs/designs/issue-watcher-setup.md` 544-559; `docs/designs/issue-watcher.md` 121, 364-365 (grep).

## Responses to criticisms

| # | Criticism of A | Source advocate | Response | Concede Y/N |
|---|---|---|---|---|
| 1 | X-020: `audit.read_tail(audit.state_dir, ...)` inside `status_report` fails, because the `audit` parameter is the `AuditLog` instance (`cycle.py:1564`). | B (Strength 2, Weakness 1); C (Weakness 3) | Correct. The merge puts the reader on `AuditLog` as a method (`self.state_dir` and `self.path` exist at `audit.py:134-136`; the constructor creates nothing, so FR-021 holds). The seam does not change: the method is the only reader, and the reducers stay pure. | Y |
| 2 | X-014: A says W6 ships "same PR as the reader" (section 1) and "second PR" (OQ-7). | B (Weakness 2) | Correct. Keep section 1 and delete OQ-7: a second consumer in the same change is what proves the reader is shared. | Y |
| 3 | X-024: AC-11 says existing tests "pass untouched", but `test_status_json_has_exactly_the_design_fields` fails on any new key. | B (Weakness 3); C (Strength 6) | Correct, and wider than stated: line 901 asserts `set(report) == {8 keys}` and line 911 asserts `report == {...}` on the full values, so both assertions must be updated on purpose. A's one nested key keeps that edit to one key in each assertion; B's touches five keys, C's seven. | Y |
| 4 | A adds three public interfaces (`AuditTail`, `read_jsonl_tail`, `shadow_acceptance`); a refactorer would not accept the surface. | B (Weakness 4, 13) | Partly. The public cron reader `read_jsonl_tail` goes (row 5), and so does `min_cycle_lines` (row 6). What stays public: one `AuditLog` read method, one frozen result type, one `cycle_streak` reducer, one `STREAK_CLASS` table, and `shadow_acceptance` for W6. The result type is what lets W6 and W12 reuse the reader unchanged; B's list plus one flag would have to grow as soon as W6 needs coverage facts. | Partly (Y on `read_jsonl_tail`, N on the result type) |
| 5 | X-010: A reads the cron log "as JSON lines", but a cron capture is mixed text; only `stderr_fallback` lines are JSON, and they lack `cycle_id` and `dry_run` (`audit.py:410`). | B (Weakness 4); C (Weakness 5) | Correct. W6 frames cron text as bounded raw lines and reports counts and fixed codes only (C NFR-3.4, A15). The shared piece is a private byte-tail helper that returns complete lines; JSON parsing sits on top of it for `audit.jsonl` only. | Y |
| 6 | C-010: A's FR-1 fetches `.1` only when the current slice holds fewer than three `kind=cycle` lines, which counts neutral 75 lines. Counterexample: bad, 75, 75 in the current file plus bad, bad at the end of `.1`. | C (Weakness 1) | Correct. A gives `count 1`, `window_complete false` and no alert while the true streak is 3. A's failure is a missed alert, never a false one, but it is still wrong. New fix (New evidence N3): drop the conditional. Read the current tail first, then the tail of `.1` with whatever is left of the one 256 KiB budget, on every call. Budget is left over only when the current file is under 256 KiB, which happens right after a rotation, so the cost does not change and there is no count-based trigger to get wrong. | Y |
| 7 | C-008/X-003: A counts dry-run lines like live ones, so a dry-run success clears a live alert. | B (Weakness 5, Strength 7); C (Strength 3) | Already conceded in Round 1. Design row 14 (`issue-watcher.md:364`) says a dry run never writes the health stamp, so excluding dry runs in both directions matches the existing meaning of health. OQ-3 stays as an owner question. | Y |
| 8 | A widens the failure set with exits 1 and 2; the brief names 3 to 7. | C (Weakness 6) | Partly. New evidence: `setup.md:558` literally says "three bad cycles in a row, meaning exit 3, 4, 5, 6 or 7". Also, exit 1 never reaches `audit.jsonl` (`cli.py:134`, stderr only), so A's exit-1 row never fires for W8 (N5). The live question is exit 2 from `validate_setup` and from in-cycle stops, which do reach the log (`cycle.py:722-728`, 1456-1457). I move the default to C's literal 3 to 7 and keep A's OQ-2, which recommends counting exit 2 as bad. | Y (default), N (exit 2 still needs the owner question) |
| 9 | A's "any other int is bad" (fail loud) widens classification. | C (Weakness 6) | Partly. `once` and `status` run from the same installed package, so a writer newer than the reader exists only across a downgrade. With A's AC-13 pin test, an unclassified exit cannot ship. What remains is a log left behind by a newer version, and a false alert there is worse than an ignored line with a diagnosis. Adopt C: ignore and diagnose; keep the pin test. | Y |
| 10 | C-016/X-006: with a fresh stamp and an unreadable audit log, A exits 0, so an exit-only monitor sees success. | C (Weakness 2) | Not conceded as the default. The same writer creates `audit.jsonl` with mode 0600 in the same `state_dir` as the store (`audit.py:141`), so a `status` user who cannot read it usually cannot read the store either and already gets exit 6. At the 5-minute cadence, three bad cycles also mean a stale stamp, so the age rule fires anyway (N7). The hidden case needs both a faster cadence and a read failure on the audit log alone. A still exposes `read_error`. Whether that should change the exit is an owner decision, and A should list it as one. | N (default), Y (it must be an open question) |
| 11 | C-010 (B): A's conditional "read `.1` only if fewer than three cycle lines and budget remains" is an extra branch; B's fixed rule is simpler. | B (Strength 8) | The branch goes (row 6). B's fixed rule is simpler, but it opens `.1` before the current file, which is wrong under rotation (N2). The merge takes B's "no conditional" and A's open order and single budget. | Partly |
| 12 | C-013/X-009: A nests an object, but `status_report` returns flat typed scalars (`cycle.py:1580`). | B (Strength 11) | Not so: the report already nests. `counts` is a dict (`cycle.py:1590`), and `stale` and `retry` are `list[dict]` (`cycle.py:1595-1596`), returned at 1631-1634. Three of the eight keys are structured. One nested `cycle_streak` follows that convention and keeps later fields (W6 coverage, W12) out of the top level. | N |
| 13 | A's `cycle_id` de-duplication covers only cycle lines; decision lines have no id. | C (Strength 4); conceded by A in Round 1 | Still true, but N3 shows the race cannot reach A's read at all while the budget stays below `ROTATE_BYTES`. De-duplication by `cycle_id` is not needed for W8. Keep C's `(st_dev, st_ino)` check only for a consumer with a larger budget (W12). | Y (`cycle_id` is not the guarantee) |
| 14 | A's AC-13 pin covers only cycle-kind exits. | A (Round 1 Concession 8); C (C-009 hybrid) | Extend it to the entry-kind exits that resolve into the cycle line (exit 7, `audit.py:92-96`, through `_cycle_reason`, `cycle.py:1421-1425`). | Y |
| 15 | No edge-case matrix; a thinner AC list. | C (S-004, Strength 6) | Correct. Import C's E1 to E26 as test rows, relabelled for the merged rules (planned stops neutral, alert boolean, `healthy` unchanged). | Y |
| 16 | No untrusted-input rule; a bool `exit` passes as an int. | C (C-004, C-028) | Correct. Add C's NFR-2.2, NFR-3.3, NFR-3.4 and E18. | Y |
| 17 | A's `count` is uncapped (C-027). | C (C-027 row) | Conceded on determinism. An uncapped count depends on how much log the budget happened to cover, so the same streak can read 4 under one budget and 9 under another. Capping at 3 (or reporting "3 or more") makes the value independent of the budget. | Y |
| 18 | A does not challenge the premise (A-017). | B (Strength 3) | Correct, and N7 shows B was closer to right than the diff's X-022 allowed. | Y |

## Updated assessment

**Variant A after the concessions.** A stays the right base, but for a narrower reason than in Round 1. Its value is the layout: one reader beside the writer, pure reducers beside `status_report`, one classification table with a pin test, one total byte budget, `healthy` unchanged and planned stops neutral. Several of its state rules were wrong and are now replaced: the count-based `.1` trigger (row 6), dry-run counting (row 7), the 1/2 default (row 8), fail-loud on unknown exits (row 9), the uncapped count (row 17) and `cycle_id` as the race guard (row 13). The repaired A is smaller than the Round 1 A: no `min_cycle_lines`, no public cron reader, no de-duplication.

**Variant B after its Round 1 defence.** B's premise point is stronger than the diff allowed (N7), and its FR-10 is the only complete list of the cycles that never reach `audit.jsonl`; I verified every item on it (N5). Its shadowing catch is decisive. Its reader is the weakest part, for three reasons. It opens `.1` before the current file, and under rotation that gives a wrong answer for one poll, not just a lost line (N2). Its NFR-2 wording ("vanishes between `stat` and `open`") suggests taking the size from the path rather than from the open handle, which is the time-of-check gap N3 closes. And its silent skip hides the glued torn line of N1. Its claim that flat keys match the report's convention is false (row 12). B is the best source for scope discipline, order of work and doc catches. It is not the source for the reader.

**Variant C after its Round 1 defence.** C's advocate conceded the planned-stop reset, the `healthy` redefinition, the null and integer contradictions, the Q2 reference and the W12 timing. With those gone, what C uniquely adds is: the E1 to E26 matrix, the untrusted-input rules, the bool `exit` rejection, the rule that neutral exits do not count toward deciding, the literal 3 to 7 default (now supported by `setup.md:558`), ignore-and-diagnose for unknown exits, and the W6 verdict classes. Its file-identity and bounded-reopen machinery is only needed when per-file budgets let a reader open the same inode twice. A single total budget below `ROTATE_BYTES` removes that case for W8 (N3). Its five-state `audit_evidence` is useful as a diagnostic code. Its null `alert` is not, because the exit must stay a function of age plus a proven streak.

**Recommended merge.** A's structure (B's method placement), C's eligibility and input rules and test matrix, B's scope list, stderr blind-spot list and premise text.

## New evidence

- **N1. Torn lines are real, and a torn line also destroys the next line.** `AuditLog.append` raises `OSError` after a short write (`audit.py:143-147`), but the partial bytes stay in the file with no newline. `_conclude` catches the error and writes the cycle to stderr (`cycle.py:1458-1459`). Because the append loop stops at the first failure, that cycle's own cycle line (always last, `cycle.py:1450`, 1456-1457) is never written. The next append is glued onto the fragment, so its first line fails to parse too. That victim is the next cycle's first decision line, or its cycle line when the cycle made no decisions. One short write can therefore hide up to two consecutive cycles from W8. Rules that follow: (a) never try to recover a glued line by searching for `{` inside it (determinism, and C NFR-3.3's no-backtracking rule); (b) count mid-file unparseable lines, because that count is the operator's only sign of the damage (A and C count, B does not); (c) skip a final line without a newline but do not count it as damage, because it is usually an append still in flight that the next call will see complete (A FR-2 counts it, which makes the count jumpy).
- **N2. B's oldest-first order gives a wrong answer under rotation, not just missing lines.** Rotation runs at the start of a locked `_conclude` (`cycle.py:1454-1455`). It happens only when the current file is at least `ROTATE_BYTES` = 5 MiB (`audit.py:114`, 155), and it renames the current file to `.1` (`audit.py:163`). If it falls between B's two opens, B holds the old `.1` (now `.2`) and then opens the new current file, which holds at most the rotating cycle's own lines. The whole old current file, which held the newest history, is skipped. The window then joins history from 5 MiB ago with the newest batch: old `.1` ending bad, bad plus a newest bad cycle gives a false alert, and the reverse hides a real one. The next poll corrects it, and the chance is small (a window of microseconds once per 5 MiB of log). But the fix costs nothing: open the current file first.
- **N3. A's order is race-free for W8 as long as the total budget stays below `ROTATE_BYTES`; this replaces de-duplication.** Case (a): rotation finishes before the first open. The reader sees the new current file and `.1` = the old current file, a consistent view. Case (b): rotation happens after the first open. The handle holds the old current file, which is at least 5 MiB, so a 256 KiB total budget is spent on it and `.1` is never opened: no duplicate and no loss. Lines appended after the open are simply newer than the view. A second rotation cannot happen within one call, because it needs another 5 MiB. Two conditions make this hold: the file size must come from `os.fstat` on the open handle, never `os.stat(path)`; and a pin test must assert `STATUS_TAIL_BYTES < audit.ROTATE_BYTES`. Per-file budgets (B's 256 KiB each, C's 1 MiB each) can still open `.1` in case (b), which is why C needs identity checks. A single total budget does not need them.
- **N4. Unlocked appends exist, but they do not break the streak.** `_conclude(locked=False)` runs for pre-lock stops (`cycle.py:720-728`: `not_enabled` and `validate_setup` exit-2 reasons) and for lock failures (`cycle.py:733-737`: `lock_held` 75 and the exit-6 lock errors). These append without rotating, so one of them can race a lock holder's rotation and land at the end of `.1` after the holder has started the new file. Append order therefore equals time order except for unlocked lines that cross a rotation boundary (this qualifies A-007). Two of those kinds are neutral. Exit 2 or 6 moving by one place matters only if a good line from the holder lands in between, which needs two processes with the same config disagreeing on `validate_setup` within the same instant. Document it as a limit; add no machinery.
- **N5. Inventory of cycles that never reach `audit.jsonl` (verified).** These are: exit 1 `cycle_crashed`, always (`cli.py:130-136`); exit 2 from loading the config, before any `AuditLog` exists (`cli.py:84-98`); exit 6 `state_dir_unwritable`, forced to stderr (`cycle.py:1452-1453`, "stderr only (FR-020)"); and any `OSError` on rotate or append, including N1's short write (`cycle.py:1458-1459`). Consequences: (a) "three in a row" means three recorded bad cycles; (b) a crash loop or a full disk never moves the streak, and only the age rule catches it, so the exit must stay `not healthy or alert`, with `healthy` untouched (supports A/B on C-014); (c) the exit-1 row is unreachable for W8 whichever class it gets, so X-001 is really about exit 2 alone. The pin test still needs a class for `cycle_crashed`; mark it "unreachable in `audit.jsonl`". B FR-10 is the only variant that lists all of these.
- **N6. FR-021 and lock-free are properties of the read path, so pin them there.** Design `issue-watcher.md:121` says `status` changes no file's mtime (FR-021). Placing the reader on `AuditLog` puts it next to `append`, which opens with `O_CREAT` (`audit.py:141`). So the read method must use plain `open(path, "rb")` and treat `FileNotFoundError` as empty. It must never call `append` or `rotate_if_needed`, the latter documented as "call only with the lock held" (`audit.py:150`). One extra assertion in the existing no-change test (cited by all advocates at `test_cli.py:1140`; I did not re-read it this turn) is cheaper than a new invariant: no `audit.jsonl` is created when it is absent, even with the reader wired in.
- **N7. The premise timing (A-017, X-022), recalculated.** `healthy` is `age <= 900` (`cycle.py:1627`). The stamp is written near the end of the last good cycle (design row 14, `issue-watcher.md:364`). At the 5-minute cadence, the third bad cycle ends about 900 s plus its own run time after that good cycle's start. So the age is already just above 900 when the third bad cycle has finished, apart from cron start jitter. The two alarms fire within seconds of each other, not one tick apart. My Round 1 "about the fourth tick" and the diff's X-022 were both too pessimistic, and B's direction is confirmed. At the 5-minute cadence, what W8 adds is the reason. At any faster cadence it also adds an earlier alert (at 1 minute, about 3 minutes instead of 15).
- **N8. Bounded-read detail.** When a tail slice starts after byte 0, read one byte before it. Drop the first line only when that byte is not `\n`. Otherwise a slice that starts exactly on a line boundary drops a valid line, and the skipped count would depend on the budget. A single line longer than the budget is then fully covered by the "first partial line" rule and is never buffered beyond the budget, which meets C NFR-2.2 without a separate code path.

## Revised superiority table

Only points on which the Round 1 tables disagreed, plus the points where new evidence moves my view. Confidence is 100 only where an opponent explicitly conceded, or where I concede an opponent's point.

| Point | Superior | Confidence % | Evidence |
|---|---|---|---|
| C-001 Shared reader design | Hybrid: A's layout (reader beside writer, frozen result, pure reducers) + B's `AuditLog` method placement | 75 | Row 1 and row 4. The result type carries the coverage facts W6 and W12 need; the method avoids the shadowing at `cycle.py:1564`. |
| C-002 Reader location | B (method on `AuditLog`) | 85 | `audit.py:131-136` already owns the paths and names; N6 adds the read-only constraints the method must keep. |
| C-003 / X-008 Byte budget | A (one total budget, current first) | 75 | N3: a single total budget below `ROTATE_BYTES` makes the rotation race harmless. Per-file budgets (B, C) do not. |
| C-004 Line tolerance | Hybrid A + C | 80 | A's skip-and-count list + C's bool `exit`, bool `dry_run`, huge line; N1 (no resync of a glued line, count mid-file damage) and N8 (boundary byte). |
| C-005 / X-002 Planned-stop exit 0 | Hybrid A + B | 100 | C's advocate conceded (Round 1 Concession 1); `setup.md:556`. |
| C-006 / X-001 Exits 1 and 2 | Hybrid C + A: default literal 3 to 7, OQ-2 asks the owner about exit 2 | 60 | `setup.md:558` names exactly 3 to 7; exit 1 never reaches `audit.jsonl` (N5), so only exit 2 is a live question (`cycle.py:722-728`). |
| C-007 / X-011 Unknown int exit | Hybrid C + A: ignore and diagnose, plus the AC-13 pin | 65 | Row 9: the pin stops unclassified exits from shipping; what is left is a downgrade, where a false alert is worse. |
| C-008 / X-003 Dry-run cycles | Hybrid B + C | 100 | Conceded by A; design row 14 (`issue-watcher.md:364`). |
| C-009 Classification mechanism | Hybrid: A's table and pin test (extended to exit 7) + C's bool rejection + B's single editable constant | 80 | Rows 14 and 16. |
| C-010 Rotation window | Hybrid: A's open order and total budget + B's "no conditional" + C's "neutral exits do not count toward deciding" | 75 | Row 6 (A's trigger was wrong), N2 (B's order is wrong), N3 (unconditional `.1` with the remaining budget costs nothing extra). |
| C-011 Completeness | Hybrid: A's boolean `alert` and nested place + C's evidence code (`complete`, `short`, `limited`, `error`, `missing`) as a diagnostic only | 60 | C's distinction between exhausted history and spent budget is real (A's `exhausted` merges them); C's null `alert` is the source of X-017. |
| C-012 / X-013 Rotation race | A (open order + budget invariant), C's identity check kept only for wider consumers | 70 | N3. `cycle_id` de-duplication is dropped (row 13). |
| C-013 / X-009 JSON placement | A (one nested key) | 70 | Row 12: `counts`, `stale` and `retry` are already structured (`cycle.py:1590`, 1595-1596); row 3: one key per exact-set assertion. |
| C-014 / X-007 `healthy` meaning | Hybrid A + B | 100 | C's advocate conceded (Round 1 Concession 2); N5(b) adds that crash loops reach only the age rule. |
| C-016 / X-006 Unreadable audit log | A as the default, listed as an owner question | 55 | Row 10: same writer, mode 0600 (`audit.py:141`), and N7 means the age rule fires anyway at the 5-minute cadence. C's fail-closed answer is a fair alternative. |
| C-018 Alert sink caveats | C | 75 | Stopped-workspace caveat matches `setup.md:557`; deduplication left to the monitor. |
| C-020 / X-004 W12 timing | Hybrid A + B (defer) | 95 | C's advocate called A/B's deferral the lower-regression default (Round 1 Concession 5). |
| C-022 W15 split | B | 75 | FU-4 runbook part now, full rewrite after live tests. |
| C-023 / X-012 W6 check | Hybrid: A's pure reducer + C's pass/inconclusive verdict, no merging of two repos, counts only | 70 | Rows 4 and 5; B builds no check. |
| C-025 Test plan | Hybrid A + C | 80 | C's regression inventory and matrix + A's property test over cut points and byte-counting wrapper + N3 pin `STATUS_TAIL_BYTES < ROTATE_BYTES`. |
| C-027 Count cap | C | 60 | Row 17: an uncapped count depends on the budget. |
| C-028 Untrusted input | C | 85 | Row 16. |
| C-029 Import boundary | Hybrid A + B | 80 | Both cite `test_module_boundaries.py`; C omits it. |
| A-006 Budget always holds three cycles | Hybrid A + C | 75 | Nobody measured it. A's flag makes a short window safe, and C's "neutral does not count" makes the walk honest. |
| A-007 Append order is time order | A (qualified by N4) | 60 | Unlocked appends (`cycle.py:728`, 737) can cross a rotation boundary; harmless for neutral lines, negligible for 2 and 6. |
| A-017 / X-022 Premise | B | 85 | N7: the age alarm and W8 fire within seconds of each other at the 5-minute cadence; the "fourth tick" reading was too pessimistic. |
| S-004 Edge-case matrix | C | 85 | E1 to E26, relabelled for the merged rules. |
| S-006 Order of work | B | 75 | Do-NOT-build list and four green steps. |
| X-010 Cron-log format | C | 100 | Conceded by A (row 5); `audit.py:389-411`. |
| X-019 Q2 reference | A | 100 | C's advocate conceded (Round 1 Concession 4). |
| X-020 Shadowed module call | B | 100 | Conceded by A (row 1). |
| X-024 Exact-field-set test | C | 100 | Conceded by A and B; `test_cli.py:901` and 911. |

## Agreement list

- AGREE X-020 -> B (reader is a method on `AuditLog`).
- AGREE C-002 -> B.
- AGREE X-024 -> C (update `test_cli.py:901` and 911 on purpose).
- AGREE C-008 / X-003 -> hybrid B + C (dry runs excluded in both directions; OQ-3 stays open).
- AGREE X-010 -> C (cron capture is mixed text; counts and fixed codes only).
- AGREE C-006 / X-001 default -> C (literal 3 to 7), with A's OQ-2 kept for exit 2.
- AGREE C-007 / X-011 -> hybrid C + A (ignore and diagnose, plus the pin test).
- AGREE C-010 neutral-exit rule -> C ("a neutral exit does not count toward deciding"), inside A's read order and budget.
- AGREE C-027 -> C (cap the count at 3).
- AGREE C-028 and C-004 input rules -> C (no eval, no backtracking regex, bool `exit` invalid, huge line skipped unbuffered).
- AGREE S-004 -> C (E1 to E26 as test rows).
- AGREE C-018 -> C (stopped-workspace caveat, deduplication left to the monitor).
- AGREE A-017 / X-022 -> B (premise challenged; W8 adds the reason and cadence independence).
- AGREE S-006 and C-022 -> B (Do-NOT-build list, order of work, W15 split).
- AGREE C-005 / X-002 and C-014 / X-007 -> hybrid A + B (already conceded by C).
- AGREE C-020 / X-004 -> hybrid A + B (defer W12; C's advocate concurs).
- AGREE X-014 -> fix A (one change for reader, W8 and W6; delete OQ-7).
- AGREE C-012 -> drop A's `cycle_id` de-duplication; keep C's identity check only where a budget can reach `ROTATE_BYTES`.

### Variant B Rebuttal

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

### Variant C Rebuttal

# Round 2 rebuttal — Variant C — QA advocate

## Responses to criticisms

Sources identify the advocate, round and argument. Repeated criticisms are consolidated, not omitted. Concessions are changes to C, not owner approvals. Proposed acceptance fixtures below were not executed.

| Criticism | Source advocate | Response | Concede Y/N |
|---|---|---|---|
| C-006/X-001: ignoring exits 1/2 hides crash/config loops; in-cycle exit 2 is recorded. | A R1 strength 5/weakness C1; B R1 weakness 6; A/B R2 | Recorded exit 2 is real, but does not authorize widening W8: the verified runbook explicitly names 3–7. Both opponents now accept that default. Keep 1/2 neutral and the exit-2 owner question. Mark exit 1 normally unreachable in the audit stream, not safe. N1/N6 test the distinction. | N |
| C-005/X-002/X-016: resetting on all exit 0 lets a planned stop erase an alert and misrepresents the runbook. | A R1 strength 4/weakness C2; B R1 strength 6/weakness 7; A/B R2 | Correct, already conceded in C R1. Only live `cycle_complete` clears; `disabled`, `disabled_mid_cycle`, `not_enabled` are neutral. Preserve the separate age alarm and remove C's contrary documentation promise. | Y |
| C-014/X-007/X-018: redefining `healthy` breaks compatibility despite preserving its name/type. | A R1 strength 7/weakness C3; B R1 strength 4/weakness 9; A/B R2 | Correct, already conceded. Preserve age-only `healthy`; compose exit separately. Fresh age plus three observed failures must allow `healthy=true`, alert true, exit 1. | Y |
| X-017: null count on incomplete history conflicts with E3/E14 integer counts. | A R1 strength 6/weakness C4; B R1 weakness 8; A/B R2 | Correct. I now accept boolean alert meaning “three observed failures established,” capped observed count, and a separate decision-completeness flag. Limited undecidable history has count 0–2 as a lower bound, alert false, completeness false; that is not proven recovery. Keep evidence diagnoses, not nullable decision output. | Y |
| X-017: E2 calls decisive good short, E16 offers alternative answers, E11's order is ambiguous. | B R1 weakness 8; C R1 concession 3; A/B R2 | Correct. All sequences must be oldest to newest. Latest recognized live completion is decisive with count 0. Fully consumed dry-run-only history gives count 0/no observed alert, not an optional answer. Rewrite E11 as bad, bad, completed-good. N2 separates decision certainty from retention coverage. | Y |
| C-016/X-006: unreadable audit should not fail a healthy watcher; same-directory mode 0600 and age already cover it. | A R1 weakness C5/A R2 response 10; B R2 response 13 | Hold the preferred read-error exit policy. Observer failure is not proof of watcher failure, but exit-only delivery should not report successful observation. Same directory does not imply identical file access. N4 shows successful store stamping precedes failed audit append, so an audit-only outage need not stale age. Keep age-only `healthy`, a distinct evidence error and an explicit owner choice. | N |
| C-015: every limited window forces exit 1 despite normal bounded neutral traffic. | A/B R2 assessments/completeness rows | Narrow C: ordinary byte limits and short history do not automatically force exit 1. Keep diagnostics; age and observed alert decide the default exit. Actual I/O error remains my proposed extra exit-1 condition. This removes blanket limited/error coupling. | Y |
| C-020/X-004: build-now W12 adds unapproved scope and seven-day reads or mostly incomplete numbers. | A R1 strength 11/weakness C6; B R1 strength 9/weakness 12; A/B R2 | Correct as the lower-risk default, already conceded. Defer production caller/SLO fields; retain reader-to-reducer compatibility acceptance. Distinguishing implementation from seven-day review does not grant scope. | Y |
| S-001/S-002/C-001/C-002: C has no concrete reader location/interface, risking duplicate readers. | A R1 strength 1/weakness C7; B R1 strengths 1–2; A/B R2 | Correct. Adopt A's format-owner/pure-reducer seam with B's instance method to avoid shadowing. One small result carries dictionaries, coverage/byte facts, skips and closed errors. Raw framing can be private. Explicitly say new consumers add reducers, not independent parsers. | Y |
| C-009: C's fixed-list pin misses a future new exit and lacks A's extension guard. | A R1 strength 3; A/B R2 classification rows | Correct. Add a pin derived from every exit value in the reason table, including entry exit 7 resolved into cycle output. Retain C's type tests and B's editable policy constant. A fixed list alone is inadequate. | Y |
| C-010: generations through 4 widen W8; C supposedly loops through all rotations. | A R1 weakness C9; B R1 strength 8; A/B R2 | The latter reading is too broad: C FR-3/OQ-5 already limit W8 to current plus rotation 1; FR-1's vocabulary anticipates the shared reader/later W12. Still remove any obligation to implement older generations now. The two-file capture is a bound, not a guarantee of three eligible outcomes. | Y |
| C-003/X-008/X-023: 1 MiB per file, unspecified retry/open caps and unsupported line-size estimates do not bound a call. | A R1 strength 9/weakness C9; B R1 weakness 11; C R1 concession 6; A/B R2 | Correct. Use A's proposed 256 KiB total; specify at most two successful source handles and no automatic W8 retry. Charge every boundary read to the total. Delete the approximate line-size claim and inaccurate test-line citation; identify tests by name. | Y |
| C-012/X-013: identity/reopen machinery is unnecessary because current-first and budget below rotation size remove the race. | B R1 weakness 11; A R2 N3; B R2 responses 7/14 | Concede retries, not identity comparison. Their proof assumes the file cannot grow from below budget to rotation size while the reader is paused. There is no such scheduling/throughput bound. N3 gives a counterexample. Keep one identity comparison and unresolved-coverage diagnosis, not a reopen loop. | N |
| C-011: five-state evidence and nullable alert are more complex than boolean completeness. | A R1 strength 6; B R1 strengths 1/11; A/B R2 | Concede null alert and inconsistent oracle. Keep one decision flag and actionable fixed codes; missing, short, limited and I/O-failed are different facts. An enum is optional encoding, not another state machine. A's original `exhausted` conflates budget spent and available history consumed; N2 requires distinguishing them internally. | Y |
| C-013/X-009: seven flat fields expand the contract; existing nesting supports one object. | A R1 JSON comparison; B R1 strength 11; A/B R2 JSON rows | Correct about C's surface. Adopt A's nested extension and omit deferred SLO fields. Preserve existing meanings and deliberately update exact-key/full-value assertions. B now concedes existing structured fields. C's regression inventory survives regardless of placement. | Y |
| S-005/C-025: five new test files/public surfaces become debt before live measurements. | B R1 strength 1/weakness 13; B R2 test-plan row | Concede file count, not coverage. Reuse existing module/CLI tests unless a new independent boundary warrants a file. Drop production W12 test scope. Keep C's matrix/named regressions and A's byte-counter/cut-point tests. A case does not require a new public API or file. | Y |
| S-006/C-022: C lacks B's no-build list/order and clear W15 split. | B R1 strengths 9–10; A/B R2 scope rows | Correct. Import B's sequence/no-build list, immediate W8 documentation and later live-gated full rewrite. Reader/W8/actual W6 acceptance belong together; a reader test alone is not W6. | Y |
| C-029: C omits the stdlib-only reader/import boundary. | A R1 architecture; A/B R2 import rows; C R1 table | Correct. Inherit A/B's existing boundary gate. No new module, dependency, external call or subprocess is justified. | Y |
| X-019: C invents approved sink guidance under design Q2. | A R1 strength 13/weakness C8; B R1 weakness 10; A/B R2 | Correct, already conceded. Q2 is retry arguments. Exit-only is a proposed FU-4 default with monitor caveats, not an answer already given. | Y |
| Seven-day completeness lacks a gap-free coverage oracle. | C R1 concession 5; A/B R2 W12 critiques | Correct. Oldest timestamp cannot prove continuity or detect lost cycles. Defer the caller and do not claim `slo_complete=true` without a separate coverage contract. | Y |
| C E7 treats skipping corruption as proof of uninterrupted real failures. | C R1 concession 7; A R2 N1; B R2 E4 | Correct limitation. Rule counts valid observed outcomes, not every attempted cycle. A lost clearing line can create a false historical interpretation despite exact filtered calculation. Diagnose damage; never search inside glued records to manufacture JSON. This also limits A/B. | Y |
| C A14 promises identical whole reports from identical logs despite changing time/store. | C R1 concession 7; A/B pure-reducer arguments | Correct. Freeze `now`, store and report dependencies for whole-report comparisons. Reader/reducer stability follows a fixed captured stream; repeated polling must not persist/increment a counter. | Y |
| C-021/X-005: W14 should be later work triggered by host facts, not an ambiguous live-test delivery class. | Comparison; A/B scope advocacy | Accept A/B's narrower class: later, triggered by captured host facts. C's evidence requirement is compatible; no filesystem policy ships here. | Y |
| C-030: text output says all fields but has no stable form. | Comparison; A/B minimal-text proposals | Accept a minimal count/alert summary with evidence error/limit code. JSON remains structured. Test semantics and no raw log text, not printouts for deferred SLO fields. | Y |

## Updated assessment

**A:** Best structural base after concessions, not a correct untouched specification. Retain ownership, one total budget, reason-table pin and nested report. Original neutral-blind fetch trigger, dry-run counting, widened bad set, fail-loud unknown exit, uncapped count and shadowed call all needed repair. Its new rotation proof is common-case reasoning, not a concurrency guarantee: N3 covers growth after sizing. B's duration-qualified age timing is better than A's “within seconds.”

**B:** Best scope/change-order guidance and instance-method wiring; useful stderr-only inventory. Current-first/total-budget concessions fix the main capture defect. W6 underdelivery, loose types, reason echo and missing completeness are now conceded. Keep its existing-test-file preference. Reject the remaining claims that same-directory access makes isolated audit errors negligible, every invisible cycle eventually stales age, or a byte budget removes every identity race.

**C:** Best acceptance/input-boundary source, not the best unchanged implementation contract. Retain literal 3–7, strict types, dry-run exclusion, capped observed count, mixed cron evidence, W6 expectations and hostile-input cases. Concede stop resets, age redefinition, null decisions, blanket limited-window failure, W12 delivery, missing seam/caps and excessive test-file obligations. Remaining disagreements: actual audit read error should be attention-worthy for an exit-only monitor; one identity check is justified without retries.

**Merge proposal:** A's ownership/result/nested-report structure, B's method wiring/scoped delivery, C's eligibility/diagnostic/matrix/W6 acceptance. Advocate agreement is not owner authorization.

## New evidence

Evidence identifiers name absolute source paths. Source reads were at most 80 lines each; the schedules and fault injections below are acceptance proposals, not executed results.

- D1: `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py` — reason table, `AuditLog`, `_encode`, `cycle_line`, `stderr_fallback`.
- D2: `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/cycle.py` — `run`, `_locked_body`, `_commit_store`, `_cycle_reason`, `_conclude`, `_read_store_doc`, `status_report`.
- D3: `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/cli.py` — `_config_exit`, `once_command`, `status_command`.
- D4: `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher-setup.md` — Alerting, literal exits 3–7 and stopped-workspace warning.
- D5: `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher.md` — status/rotation/SLO contracts, follow-ups and Q2.

### N1. Transition invariants expose more regressions than isolated exit examples

D1 distinguishes completed-good and three zero-exit stops; D2 appends one resolved cycle outcome after decisions. Sequences below are oldest to newest, normal typed live cycle records, with fresh age/fixed time unless stated otherwise.

| Input/boundary | Exact proposed acceptance result |
|---|---|
| Each of 3,4,5,6,7 repeated three times; mixed 3,5,7 | Prefix counts 1,2,3; only third alerts; exit 1 despite healthy age. Multiple decisions in one cycle do not multiply failures. |
| 3,4, `0/cycle_complete`,5 | Count 1, alert false, threshold decision complete because clearing record is captured. |
| 3,4,5 followed by each planned-stop zero reason | Count stays 3, alert true; stop cannot certify recovery. |
| 3,75,4,75,5; or 3,1,4,2,5 | Count 3, alert true under literal-set default; 75/1/2 neither increment nor clear. |
| Three recorded exit-2 cycles only | Count 0/no observed alert; independent age rule. This is an explicit limitation and owner question. |
| Only stderr crash exit-1 fallbacks | No W8 input created; eventually stale age exits 1. Do not synthesize normal cycle records from cron text. |
| 3,4, dry-run good,5; dry-run bads between live bads | Same live result as deleting dry-run lines: test false-clear and false-raise directions. |
| Boolean/string exit; missing/string/null `dry_run`; non-cycle object | Ineligible; never treat true as integer exit 1 or string false as live. Diagnose malformed fields without echoing them. |
| Exit 99 between failures; typed exit 3 with unknown reason | 99 neutral/diagnosed; 3 still bad. Unknown zero reason cannot certify recovery. Reasons do not override nonzero exit classification or leak text. |
| Timestamps reversed/repeated or clock jump | Same result for same append sequence, no timestamp sorting. |
| Repeat identical capture; append fourth bad | Polling changes nothing; count capped at 3. No invented time-window expiry or stored counter. |

New algebraic acceptance rule: inserting neutral outcomes or excluded dry-run lines must leave live count/alert unchanged. This catches classes of bugs a finite exit list misses. Also derive classification coverage from every reason-table exit value so a new writer exit requires an explicit decision; include entry exit 7.

### N2. Decision completeness is not retention completeness

Use boolean observed-alert and a decision flag, without null alternatives. Capturing a clearing line or three observed bad lines decides the threshold. Fully consuming short retained history establishes its short *observed* count, not that no older rotated-away failure existed. Spending the byte budget does not prove recovery or full retained coverage.

Pair identical two-bad visible records with: all available history consumed; a sliced prefix; and a source read error. Counts can be equal lower bounds, but coverage/error diagnoses must differ. A neutral-only bounded tail with zero observed bads is not equivalent to captured `cycle_complete`. Missing/empty input is age-only, not store exit 6; freeze all other inputs for the intentionally equivalent missing/empty report.

Retain the neutral-flood fixture: current 3,75,75; rotation 1 ends 4,5. If both captures fit, count 3. If older records are hidden by the budget, diagnose undecidable coverage, never assert that three physical cycle records suffice. No claimed byte budget guarantees three eligible outcomes.

### N3. New counterexample to A N3/B's adopted budget-only race proof

D1 checks writer size at rotation; the reader takes no lock. A reader can be paused after sizing/capturing a small current file while the writer grows it past rotation size. “At least 5 MiB when it rotates” does not imply “at least 5 MiB when the reader sampled it.”

Deterministic schedule: capture a current file smaller than the total budget ending in two bad cycles; pause with budget remaining. Writer appends a clearing cycle, enough subsequent records to push that clear outside the eventual byte tail, and two new bad cycles. A subsequent locked conclusion rotates the grown file. Resume the reader's rotation-1 open: both handles identify the same inode despite budget < rotation size. Without checking identity, old captured pair and new tail pair can concatenate as four apparent failures although the real latest run is two.

This is a scheduler-controlled regression fixture, not a claim of common occurrence. Budget limits reader bytes, not writer progress during descheduling. Keep current-first, open-handle sizing and total budget plus one `(st_dev, st_ino)` comparison. Do not merge aliased captures as independent generations: retain one bounded capture and mark unresolved coverage. No automatic reopen/poll loop is needed. Lock-free does not promise a transactional snapshot.

### N4. New stamp-before-audit evidence weakens the age-fallback defence

D2 `_locked_body` calls `_commit` before `_conclude`. `_commit_store` stamps/saves a successful live completion. Only afterwards does `_conclude` rotate/append; an audit `OSError` is diverted to stderr without undoing the stamp or changing the resolved cycle result.

Repeated successful cycles with audit-only append/rotation failures can therefore keep age fresh indefinitely while audit evidence stops advancing. Same-directory mode 0600 does not couple per-file access. An old recorded three-bad streak may also remain uncleared although actual cycles recovered. “All invisible cycles eventually stale the stamp” and “fresh age implies audit coverage is fine” are false as blanket claims.

Acceptance: inject audit-only `PermissionError` after a successful store save, then separately inject audit read failure while store remains readable/fresh. Require intact store fields, closed evidence error, no traceback and explicit exit policy. My preferred actual-read-error exit is 1 with `healthy=true`, alert false unless visible records prove three failures: “cannot check” is not “three failed.” Store failure retains exit 6 before audit processing because D2 reads store first and D3 catches `StoreError`.

### N5. New total-budget boundary: charge the look-behind byte

A N8/B E6 correctly preserve a valid first record when the tail begins just after newline. But the suggested extra look-behind is a physical read: full budget plus one byte violates the total. Reserve it from that budget or include it in the same bounded slice; count actual returned bytes across both handles.

Test exact newline alignment, mid-record alignment, no remaining bytes for rotation 1, a multi-MiB line and final valid-looking JSON without newline. Count opens as well: at most two successful source handles, no retry loop. Never iterate a whole file to locate the last three outcomes.

For torn input, count newline-terminated malformed/glued records as damage; do not resynchronize by searching for a JSON opener. Skip an unterminated final fragment, but do not call it certainly permanent corruption or certainly an in-flight append. A fragment occupying both slice boundaries must not be counted twice as two physical lines. Never buffer beyond the cap. Contain B's deep-nesting failure; D2's existing store parser explicitly catches `RecursionError`, an in-tree precedent rather than a new dependency.

### N6. Stderr-only cases have different freshness consequences

D3 crash exit 1 and config-load exit 2 have no normal audit append. D2 forces unwritable-state-dir cycles to stderr and diverts rotation/append failures there. A killed process can leave decisions but no cycle line; decisions are not completion outcomes. D1 fallback lacks `dry_run`/`cycle_id`, so do not insert it into normal W8 eligibility.

Crashes, early config failures, failed stamping and interruptions eventually stale age; the successful-stamp/audit-only failure in N4 need not. W6 must inspect mixed cron separately against expectations; valid JSON and a recognized reason do not establish success. Recorded exit 6 counts bad, but synthetic unwritable-state-dir input does not prove the real forced-stderr branch recorded it. This distinction repairs C E26's test interpretation.

### N7. New FR-021 and precise age-boundary acceptance

D1 constructor only assigns paths. Test that the read path calls no append, rotation, store save, lock acquisition, subprocess or remote client. Missing audit stays absent; names/sizes/mtimes remain unchanged; status completes while a separate cycle holds the lock. Do not assert unchanged access time: reading can update that metadata. Never create a marker/counter or merge caller-provided repositories into one streak.

D2 converts elapsed age to integer before comparing with 900. Positive elapsed 900.9 seconds still reports 900 and stays healthy; 901 does not. This is further evidence against exact third-tick promises. Freeze time and test 899,900,900.9,901 seconds, null completion, and fresh age with observed alert. Preserve current rounding; changing it is unrelated scope. B's duration-qualified premise is preferable to A's “within seconds,” but neither substitutes for threshold tests.

## Revised superiority table

These judgments supersede my Round 1 table and resolve earlier disagreements. Confidence concerns comparative merit, not owner authorization; no score is 100.

| Point | Superior | Confidence % | Evidence |
|---|---|---|---|
| C-001/S-001/S-002 Reader/seam | Hybrid A+B+C | 95 | A ownership/result/reducers, B instance wiring, C evidence contract; C's missing seam conceded. |
| C-002/X-020 Placement | B | 98 | D2 parameter shadows module; A conceded sketch bug. |
| C-003/X-008 Budget | A | 94 | Single 256 KiB total; N5 charges boundary reads too. |
| C-004 Tolerance | Hybrid C+A+B | 96 | C typed/hostile cases, A skips/cut points, B nesting exception; N1/N5. |
| C-005/X-002/X-016 Planned stops | Hybrid A+B | 99 | C reset rule conceded; only completed-good clears. |
| C-006/X-001 Exits 1/2 | C default, hybrid owner question | 96 | D4 literal 3–7; opponents now agree; recorded exit 2 stays explicit choice. |
| C-007/X-011 Unknown exit | Hybrid C+A+B | 94 | Ignore/diagnose, never invent recovery; table-derived pin. |
| C-008/X-003 Dry-run | Hybrid B+C | 99 | Exclude both ways; A conceded; insertion invariant N1. |
| C-009 Classification gate | Hybrid A+C+B | 96 | A all-exits pin, C type oracle, B editable policy constant. |
| C-010 History acquisition | Hybrid A+B+C | 94 | Current-first/total budget, no physical-cycle-count trigger; N2. |
| C-011/X-017 Completeness | Hybrid A+C | 92 | Boolean observed-alert/decision flag; C diagnoses distinct coverage limits; null alternatives removed. |
| C-012/X-013 Rotation race | Hybrid C+A | 88 | A order/open-handle sizing/budget plus C identity check; N3 counterexample; no retries. |
| C-013/X-009 JSON | A | 94 | Existing report structured; one nested extension, no deferred SLO fields; B conceded. |
| C-014/X-007/X-018 `healthy` | Hybrid A+B | 99 | D2 age-only field; C redefinition conceded. |
| C-015 Exit/precedence | Hybrid A+B+C | 89 | Config 2/store 6 preserved; narrow C limited-window failure to proposed I/O-error condition. |
| C-016/X-006 Actual unreadable audit | C policy with A/B age compatibility | 80 | N4 breaks age-coupling defence; error means cannot check, not bad streak; owner question remains. |
| C-017 Missing/None | Hybrid A+C | 91 | No None read/no creation; age-only exit and false observed-alert with missing diagnosis. |
| C-018 Sink caveats | C | 98 | D4 stopped-workspace warning, external deduplication. |
| C-020/X-004 W12 timing | Hybrid A+B | 98 | Defer caller; only shape compatibility now; C expansion conceded. |
| C-021/X-005 W14 class | Hybrid A+B | 91 | Later host-facts trigger, no policy code here. |
| C-022 W15 split | B | 97 | Immediate W8 docs, later live-evidence rewrite. |
| C-023/X-012 W6 | Hybrid C+A | 97 | C expectation/coverage verdict, A pure reducer; B concedes wording alone underdelivers. |
| C-025/S-005 Test organization | Hybrid C+A+B | 96 | C matrix/regressions, A measured-byte/cut tests, B existing files where sufficient. |
| C-027 Count/state | C | 97 | Reconstructed cap 3; opponents now agree; no polling mutation. |
| C-028 Input/output hygiene | Hybrid C+A | 97 | Fixed codes/reasons; no raw echo; hostile/glued/deep cases. |
| C-029 Import boundary | Hybrid A+B | 97 | Existing stdlib-only gate; C omission conceded. |
| C-030 Text | Hybrid A+C | 88 | Minimal count/alert/evidence summary, not deferred SLO printouts. |
| S-004 Matrix | C, corrected | 98 | Keep E1–E26 coverage, remove conflicting oracles, label synthetic stderr-only cases. |
| S-006 Delivery discipline | B | 97 | Explicit no-build list/green-step order. |
| S-009 Documentation | Hybrid B+C+A | 94 | Read-set, age/streak, scope and owner-approval wording corrected together. |
| X-010 Cron format | C | 99 | Reduced fallback JSON amid console text; A conceded. |
| X-019 Q2 | A | 99 | D5 retry question; C attribution conceded. |
| X-024 Exact-field regression | C | 99 | A/B explicitly concede deliberate exact-key/full-value update; no claim of test execution here. |
| A-006 Three eligible cycles always fit | Hybrid C+A | 98 | Reject guarantee; measured bytes/coverage diagnostics, neutral floods N2. |
| A-007/A-009 Captured ordering/snapshot | Hybrid C+A | 91 | Append sequence, not timestamps or transactional snapshot; N3 identity limit. |
| A-014/FR-021 Read-only | Hybrid A+B+C | 98 | N7 forbidden calls, no creation, unchanged names/sizes/mtimes, lock-holder coexistence. |
| A-017/X-022 Premise/age | Hybrid B+C | 95 | B challenges premise; N7 actual integer-age boundary; no exact lead promised. |
| New stamp-before-audit limit | C rebuttal, hybrid acceptance | 93 | D2 successful save precedes D1 append; N4/N6 refute blanket stale-age fallback. |
| New look-behind accounting | Hybrid A+C | 96 | A alignment fix plus N5 physical-byte budget; no budget+1 implementation. |

## Agreement list

- AGREE C-001/S-001/S-002 -> hybrid A+B+C (one owner/result, pure reducers, evidence contract).
- AGREE C-002/X-020 -> B (instance method avoids shadowing).
- AGREE C-003/X-008 -> A (one total budget including look-behind).
- AGREE C-004 -> hybrid C+A+B (strict types, counted damage, nesting containment).
- AGREE C-005/X-002/X-016 -> hybrid A+B (planned stops neutral).
- AGREE C-006/X-001 -> hybrid C+A+B (3–7 default, exit-2 owner question, editable policy).
- AGREE C-007/X-011/C-009 -> hybrid C+A+B (ignore/diagnose unknown, table-derived pin).
- AGREE C-008/X-003 -> hybrid B+C (dry-run exclusion both ways; owner question retained).
- AGREE C-010 -> hybrid A+B+C (current-first/total budget, no physical-count trigger).
- AGREE C-011/X-017 -> hybrid A+C (boolean decision, diagnostic evidence, single-valued expectations).
- AGREE C-012 partial -> hybrid A+C (current-first/open-handle sizing; remove retries, retain identity check).
- AGREE C-013/X-009 -> A (nested extension).
- AGREE C-014/X-007/X-018 -> hybrid A+B (age-only `healthy`).
- AGREE C-015 partial -> hybrid A+B+C (store/config precedence, no ordinary-limit unhealthy exit).
- AGREE C-017 -> hybrid A+C (missing is not store failure, no creation, age-only default).
- AGREE C-018 -> C (delivery caveats, now accepted by opponents).
- AGREE C-020/X-004 -> hybrid A+B (W12 deferred).
- AGREE C-021/X-005 -> hybrid A+B (host-facts trigger).
- AGREE C-022/S-006 -> B (W15 split, no-build list, small ordered changes).
- AGREE C-023/X-012 -> hybrid C+A (expectation-driven checker/pure reducer).
- AGREE C-025/S-005 -> hybrid C+A+B (coverage retained, minimal file/API footprint).
- AGREE C-027 -> C (capped observed count; opponents now agree).
- AGREE C-028 -> hybrid C+A (closed diagnostics, hostile-input tests).
- AGREE C-029 -> hybrid A+B (import boundary).
- AGREE C-030 -> hybrid A+C (small stable text summary).
- AGREE S-004 -> C, corrected (matrix retained, contradictions fixed).
- AGREE S-009 -> hybrid B+C+A (read-set/scope/owner-decision documentation together).
- AGREE X-010 -> C (mixed cron framing).
- AGREE X-019 -> A (Q2 not sink approval).
- AGREE X-024 -> C (exact-field regression deliberately updated).
- AGREE A-006 -> hybrid C+A (no guaranteed three eligible records within budget).
- AGREE A-007/A-009 -> hybrid C+A (captured append sequence, qualified snapshot claim).
- AGREE A-014/FR-021 -> hybrid A+B+C (read-only, lock-free, no created state).
- AGREE A-017/X-022 -> hybrid B+C (existing age alarm; exact-tick certainty rejected).
- Remaining disagreements: actual read-error exit default and the claim that budget alone eliminates identity races. N3/N4 supply new counter-evidence; neither policy is treated as settled owner approval.

No tests were run and no production files were edited. Only this requested rebuttal file was written. Concurrency/fault-injection fixtures remain proposed acceptance checks, not claimed runtime results.

## Round 2.5: Invariant Probe

Full results: `invariant-probe.md` (27 rows; 21 ADDRESSED, 6 UNADDRESSED). UNADDRESSED rows: INV-001 (HIGH), INV-025 (HIGH), INV-019 (MEDIUM), INV-027 (MEDIUM), INV-008 (LOW), INV-022 (LOW). The gate outcome is in the Convergence Assessment below.

## Round 3: Final Arguments (if applicable)

Skipped: depth is standard, so the protocol stops after Round 2 and the Round 2.5 probe.

## Scoring Matrix

Scoring method (orchestrator, neutral):

- M1. Each advocate's stance is its Round 2 revised table or agreement list; if the point is absent there, its Round 2 response row; else its Round 1 final table, strengths, weaknesses or concessions.
- M2. Nested hybrids: a stance that is a subset or superset of the winner counts as agreement unless that advocate explicitly rejects the difference. The winner is the form named by the most advocates.
- M3. Where only one advocate cited a point, the other two are taken to hold their own variant's text on it; that counts as agreement only when the speaking advocate endorsed or conceded to that variant.
- M4. Confidence: unanimous = mean of the stated confidences clamped to 90-99, or 100 when all three name the identical winner and an opponent explicitly conceded or wrote AGREE (90 when none stated); majority = mean of the majority's stated confidences clamped to 60-89 (70 when none stated); split = 50.
- M5. Shared assumptions (A-NNN): the winner is the majority disposition of the three Round 1 ACCEPT/REJECT/QUALIFY lines; unanimous 90, majority 70.
- M6. Undebated = the ID is cited in none of the six debate files (grep), even where related content was argued under another ID; no winner is guessed.
- For defect rows (intra-variant contradictions and wrong references) the winner is the variant text without the defect, or the repaired form all advocates accepted.

| Diff Point | Level | Winner | Confidence % | Agreement | Evidence summary |
|---|---|---|---|---|---|
| S-001 | L2 | Hybrid(A,B) | 90 | unanimous | A (75) and B (65) take A's reader/reducer seam with B's `AuditLog` method; C (95) names A+B+C and conceded that a behavior-only spec lacks a seam (R2-C). |
| S-002 | L2 | Hybrid(A,B) | 90 | unanimous | A's interface sketch is kept but rewired to B's instance method because the `audit` parameter shadows the module (`cycle.py:1564`). C conceded it gave no interface (R1-C concession 6, R2-C). |
| S-003 | L2 | Hybrid(B,C) | 90 | unanimous | A conceded B's premise challenge (R2-A row 18, names B 85); B (70) and C (95) name B's premise check plus C's exact age-threshold caveat. |
| S-004 | L3 | C | 100 | unanimous | All three name C's E1-E26 matrix; A conceded (R1-A concession 10, R2-A row 15). Rows are relabelled for the merged rules and the X-017 repairs. |
| S-005 | L2 | Hybrid(A,B,C) | 90 | unanimous | B (70) and C (96) name C's regression inventory, A's cut-point and byte-counter tests and B's existing-file preference; A (80, via C-025) names A+C, a compatible subset. |
| S-006 | L2 | B | 100 | unanimous | All three name B's Do-NOT-build list and four-step order; C conceded ("Correct", R2-C). |
| S-007 | L2 | — | — | undebated | No advocate cited this point in any round. |
| S-008 | L1 | — | — | undebated | No advocate cited this point in any round. |
| S-009 | L1 | Hybrid(A,B,C) | 94 | unanimous | Only C cited the ID (R2-C, 94: read-set, scope and owner wording together); B claims its doc catches (R1-B strength 10) and A's steelman calls them real (M3). C's Q2 attribution is removed (X-019). |
| S-010 | L1 | Hybrid(A,B,C) | 96 | unanimous | Only C cited it (R1-C, 96): cross-link A/B AC IDs with C's E-rows, the prefix changes no behavior; A and B hold their own IDs, which C endorsed (M3). |
| S-011 | L1 | — | — | undebated | No advocate cited this point in any round. |
| S-012 | L1 | — | — | undebated | No advocate cited this point in any round. |
| C-001 | L2 | Hybrid(A,B) | 90 | unanimous | A (75) and B (65) name A's layout and small frozen result with B's `AuditLog` method; C (95) names A+B+C. The public cron reader and `min_cycle_lines` are dropped (R2-A row 4). |
| C-002 | L2 | B | 100 | unanimous | The reader is a method on `AuditLog` (`audit.py:131-136`); A conceded (R2-A row 1), C agrees (98). |
| C-003 | L3 | A | 100 | unanimous | One 256 KiB total budget, current file first; B (R2-B row 7) and C (R2-C) conceded. C adds that the look-behind byte is charged to the budget (R2-C N5). |
| C-004 | L3 | Hybrid(A,C) | 90 | unanimous | A (80) and B (75) name A's skip-and-count plus C's bool `exit`, bool `dry_run` and huge-line rules; C (96) adds B's `RecursionError` containment, a compatible superset. |
| C-005 | L3 | Hybrid(A,B) | 100 | unanimous | Planned-stop exit 0 is neutral and only `cycle_complete` clears; C conceded (R1-C concession 1) against `setup.md:556`. |
| C-006 | L3 | Hybrid(A,B,C) | 90 | unanimous | Default bad set is the literal 3-7 (`setup.md:558`), exit 2 stays an owner question (A's OQ-2) and B's constant makes the flip one token; A and B conceded the default. Exit 1 never reaches `audit.jsonl` (R2-A N5, R2-B E9). |
| C-007 | L3 | Hybrid(A,C) | 90 | unanimous | Unknown int exits are ignored and diagnosed (C) with A's pin test; A (R2-A row 9) and B (R2-B row 5) conceded. C (94) adds B's constant, compatible. |
| C-008 | L3 | Hybrid(B,C) | 100 | unanimous | Dry runs are excluded in both directions; A conceded (R1-A concession 3, R2-A row 7). OQ-3 stays an owner question. |
| C-009 | L2 | Hybrid(A,B,C) | 90 | unanimous | A's table and pin test over every `REASON_TABLE` exit including 7, C's type oracle and B's editable constant (A 80, C 96); B (80) names A+B, a compatible subset. |
| C-010 | L3 | Hybrid(A,B,C) | 90 | unanimous | A's current-first order and total budget, B's unconditional `.1`, C's rule that neutral exits do not count toward deciding; A conceded its count-based trigger (R2-A row 6). |
| C-011 | L3 | Hybrid(A,C) | 100 | unanimous | A boolean alert with a completeness flag (A) plus C's evidence codes as diagnostics only; C conceded the nullable alert (R2-C). |
| C-012 | L3 | A | 68 | majority | A (70) and B (65): current-first order with a budget below `ROTATE_BYTES` makes identity checks unneeded for W8 (R2-A N3). C dissents with a descheduling counterexample (R2-C N3) and keeps one `(st_dev, st_ino)` check. |
| C-013 | L2 | A | 100 | unanimous | One nested key; B (R2-B row 10) and C (R2-C) conceded, since the report already nests `counts`, `stale` and `retry` (`cycle.py:1590`, 1595-1596). |
| C-014 | L3 | Hybrid(A,B) | 100 | unanimous | `healthy` stays age-only (`cycle.py:1627`); C conceded (R1-C concession 2). |
| C-015 | L3 | Hybrid(A,B) | 70 | majority | A and B keep exit 1 = `not healthy or alert` with exits 2 and 6 unchanged (R2-A N5, R2-B E8/E9). C narrowed its limited-window rule but still adds an I/O-error exit 1 (R2-C), which A and B reject. |
| C-016 | L3 | Hybrid(A,B) | 60 | majority | A and B (55 each) keep the exit unchanged on an unreadable log and list it as an owner question; C (80) holds exit 1 on its stamp-before-audit evidence (R2-C N4). Listed as not agreed in R2-B and R2-C. |
| C-017 | L3 | Hybrid(A,C) | 91 | unanimous | Only C cited it (R2-C, 91): a missing log is age-only and no file is created; A (R2-A N6) and B (R2-B E7) state the same behavior. |
| C-018 | L2 | C | 100 | unanimous | Stopped-workspace caveat and dedup left to the monitor (`setup.md:557`); A and B wrote AGREE in their R2 agreement lists. |
| C-019 | L2 | — | — | undebated | Not cited by ID; W9-W13 triggers were argued only under A-011 and A-012. |
| C-020 | L2 | Hybrid(A,B) | 100 | unanimous | W12 is deferred; C conceded (R1-C concession 5, R2-C). |
| C-021 | L2 | Hybrid(A,B) | 91 | unanimous | Only C cited it and conceded to A/B's "later, host-facts trigger" class (R2-C, 91); A and B hold their variants' identical class (M3). |
| C-022 | L2 | B | 100 | unanimous | W15 split (FU-4 runbook part now, full rewrite after live tests); C conceded ("Correct", R2-C), A names B (75). |
| C-023 | L2 | Hybrid(A,C) | 100 | unanimous | A's pure reducer plus C's pass/inconclusive verdict, no repo merging, counts only; B conceded it built no check (R2-B row 3). |
| C-024 | L1 | — | — | undebated | Not cited by ID; doc-change content was argued only under S-009. |
| C-025 | L2 | Hybrid(A,B,C) | 90 | unanimous | Same stances as S-005: C's regression inventory, A's cut-point and byte-counter tests, B's existing files where no new boundary. |
| C-026 | L2 | — | — | undebated | Not cited by ID; packaging was argued only under X-014. |
| C-027 | L3 | C | 100 | unanimous | The count is capped at 3; A (R2-A row 17) and B (R2-B row 16) conceded. |
| C-028 | L3 | C | 90 | unanimous | A and B name C (85 each); C (97) names C+A (closed reason tokens), a compatible superset. B added that its `alert_reason` echoed raw log text (R2-B row 12). |
| C-029 | L2 | Hybrid(A,B) | 100 | unanimous | The stdlib-only import boundary (`test_module_boundaries.py`); C conceded its omission (R2-C). |
| C-030 | L1 | Hybrid(A,C) | 88 | majority | Only C cited it and accepted a minimal count/alert summary (A's one extra line) (R2-C, 88); B's two-line form was not addressed by its advocate. |
| C-031 | L1 | — | — | undebated | No advocate cited this point in any round. |
| X-001 | L3 | Hybrid(A,B,C) | 90 | unanimous | Same as C-006: literal 3-7 default, exit 2 owner question, one editable constant. |
| X-002 | L3 | Hybrid(A,B) | 100 | unanimous | Same as C-005; C conceded. |
| X-003 | L3 | Hybrid(B,C) | 100 | unanimous | Same as C-008; A conceded. |
| X-004 | L2 | Hybrid(A,B) | 100 | unanimous | Same as C-020; C conceded. |
| X-005 | L2 | Hybrid(A,B) | 91 | unanimous | Same as C-021; C conceded (R2-C). |
| X-006 | L3 | Hybrid(A,B) | 60 | majority | Same as C-016; C dissents on the read-error exit. |
| X-007 | L3 | Hybrid(A,B) | 100 | unanimous | Same as C-014; C conceded. |
| X-008 | L3 | A | 100 | unanimous | Same as C-003; B and C conceded. |
| X-009 | L2 | A | 100 | unanimous | Same as C-013; B and C conceded. |
| X-010 | L2 | C | 100 | unanimous | A cron capture is mixed text and only `stderr_fallback` lines are JSON (`audit.py:389-411`); A conceded (R2-A row 5). |
| X-011 | L3 | Hybrid(A,C) | 90 | unanimous | Same as C-007. |
| X-012 | L2 | Hybrid(A,C) | 100 | unanimous | Same as C-023; B conceded. |
| X-013 | L3 | A | 68 | majority | Same as C-012; A also dropped its own `cycle_id` de-duplication (R2-A row 13), C keeps one identity check. |
| X-014 | L2 | A | 100 | unanimous | A conceded the contradiction and keeps section 1 (one change for reader, W8 and W6; OQ-7 deleted); B wrote AGREE and C says reader, W8 and W6 acceptance belong together. |
| X-015 | L2 | B | 90 | unanimous | B conceded the wording (R2-B row 6): the `AuditLog` method does I/O and `consecutive_bad(lines)` is the pure part; A raised it and C's C-001 stance is compatible. |
| X-016 | L3 | Hybrid(A,B) | 100 | unanimous | C conceded that its planned-stop doc promise contradicts `setup.md:556` (R2-C, 99). |
| X-017 | L3 | Hybrid(A,C) | 100 | unanimous | C conceded the null/integer contradiction and adopts a boolean alert plus a decision flag with C's diagnostic codes (R2-C). |
| X-018 | L3 | Hybrid(A,B) | 100 | unanimous | Same as C-014; C conceded that keeping the name and type does not keep the meaning. |
| X-019 | L2 | A | 100 | unanimous | Design Q2 (`issue-watcher.md:873`) is the retry-argv question; C conceded (R1-C concession 4). |
| X-020 | L2 | B | 100 | unanimous | `status_report`'s `audit` parameter is the instance, so A's module call fails; A conceded (R2-A row 1). |
| X-021 | L1 | Hybrid(A,C) | 70 | majority | A raised B's wrong runbook line (548 for text at 554) and B conceded (R2-B row 8); C did not address it. |
| X-022 | L3 | Hybrid(B,C) | 90 | unanimous | Same stances as S-003; B conceded the overclaim in part (timing is `900 + d3 - dG`, R2-B row 8) and C adds the integer-age boundary tests (R2-C N7). |
| X-023 | L1 | Hybrid(A,B) | 100 | unanimous | A and B flagged C's unsourced line-size claim and off-by-one test line; C conceded and deletes both (R2-C). |
| X-024 | L3 | C | 100 | unanimous | `test_cli.py:901` and 911 assert the exact key set and full dict; A and B conceded. |
| X-025 | L2 | Hybrid(B,C) | 90 | unanimous | B's D-6 admits the log names are not in the files read (R1-B concession 9) and C's caller-supplied paths invent none; A's and C's A-013 lines endorse both. |
| A-001 | L2 | QUALIFY | 90 | unanimous | A, B, C all QUALIFY: exit-code sink is right but the poller must run outside the watched workspace (C FR-5, `setup.md:557`). |
| A-002 | L3 | QUALIFY | 90 | unanimous | A, B, C all QUALIFY: reuse exit 1 but document its wider "needs attention" meaning (C R-7). |
| A-003 | L3 | QUALIFY | 70 | majority | B and C QUALIFY, A ACCEPT: 75 stays neutral, but a stuck lock holder is caught only by the 900 s age rule. |
| A-004 | L3 | QUALIFY | 70 | majority | A and B QUALIFY, C ACCEPT: 3-7 bad is the default; exits 5 and 7 may repeat in normal running, so re-tune after FU-1. |
| A-006 | L3 | QUALIFY | 70 | majority | A and B QUALIFY, C REJECT; all three R2 tables then name Hybrid(A,C): no budget guarantees three eligible cycles, so completeness is reported. |
| A-007 | L3 | ACCEPT | 70 | majority | A and B ACCEPT, C QUALIFY; A's R2 N4 later qualifies it (unlocked appends can cross a rotation boundary). |
| A-008 | L2 | ACCEPT | 90 | unanimous | A, B, C all ACCEPT: one `status` call reads one stream and never merges repositories. |
| A-010 | L3 | QUALIFY | 70 | majority | A and B QUALIFY, C ACCEPT: no time window, and the spec must say the age rule is the only time guard. |
| A-011 | L2 | QUALIFY | 90 | unanimous | A, B, C all QUALIFY: each follow-up issue must name how its trigger is observed. |
| A-013 | L2 | QUALIFY | 90 | unanimous | A, B, C all QUALIFY: the #814 comment was not in the files read and must be quoted or linked. |
| A-015 | L3 | QUALIFY | 70 | majority | A and C QUALIFY, B ACCEPT: the reader must still reject a bool `exit`, and fallback lines lack `cycle_id` and `dry_run`. |
| A-017 | L3 | REJECT | 70 | majority | B and C REJECT, A QUALIFY: the age rule already fires near the third or fourth bad tick at the 5-minute cadence, so W8 adds the reason and cadence independence. |

## Convergence Assessment

- Total points: 80 (12 S + 31 C + 25 X + 12 promoted A)
- Undebated: 8 (S-007, S-008, S-011, S-012, C-019, C-024, C-026, C-031)
- Debated: 72
- Unanimous: 58; majority: 14 (C-012, X-013, C-015, C-016, X-006, C-030, X-021, A-003, A-004, A-006, A-007, A-010, A-015, A-017); split: 0
- Agreed points (unanimous + majority): 72
- (a) Convergence over debated points: 72 / 72 = 1.00
- (b) Coverage: 72 / 80 = 0.90
- (c) Strict convergence: 72 / 80 = 0.90
- Threshold: 75%

Per-level counts:

| Level | Total | Debated | Agreed | Unanimous | Majority | Split | Undebated |
|---|---|---|---|---|---|---|---|
| L1 | 10 | 5 | 5 | 3 | 2 | 0 | 5 |
| L2 | 33 | 30 | 30 | 30 | 0 | 0 | 3 |
| L3 | 37 | 37 | 37 | 25 | 12 | 0 | 0 |

Taxonomy coverage gate: PASS. Every level has at least one debated point (L1 5, L2 30, L3 37).

Invariant probe gate:

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-025

- INV-001: the alert is rebuilt from the log tail on every call and is not latched, so a monitor polling less often than the cycle period can miss a three-bad run that one good cycle clears.
- INV-025: zero-setup `run-all` uses one config and one `state_dir` per repository, while a bare `status` reads one default config; no variant says how the alert is obtained for N repositories.

Warnings (MEDIUM UNADDRESSED): INV-019, INV-027.
Informational (LOW UNADDRESSED, no gate effect): INV-008, INV-022.

Contested majorities (agreed under the 2-of-3 rule, but the third advocate holds an explicit dissent): C-012 and X-013 (C keeps one file-identity check), C-015, C-016 and X-006 (C wants exit 1 on an audit read error). These are owner-decision candidates, not splits.

- Points resolved: 72 of 80 (72 of 72 debated)
- Alignment: 100% of debated points; 90% strict
- Threshold: 75%
- Status: BLOCKED_BY_INVARIANTS (debated convergence 1.00 >= 0.75 and taxonomy covered, but 2 HIGH UNADDRESSED invariants remain)
- Unresolved points: none (0 split points)
- Undebated points: S-007, S-008, S-011, S-012, C-019, C-024, C-026, C-031
