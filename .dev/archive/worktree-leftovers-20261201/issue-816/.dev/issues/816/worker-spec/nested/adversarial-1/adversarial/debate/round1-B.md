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
