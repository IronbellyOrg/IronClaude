# Refactoring Plan: Merge into Base (Variant A)

## Overview

- Base: Variant A (blind), selected in `base-selection.md` by tiebreaker step 1 (combined A 0.896, B 0.914, C 0.867; margin 0.018 < 0.05; debate diff points A 44/60, B 36/60, C 29/60)
- Incorporating strengths from: Variant B, Variant C
- Planned changes: 35
  - Changes 1-8: fixes for base defects, wrong or unverifiable references and coverage gaps
  - Changes 9-20: state rules settled in the debate
  - Changes 21-29: scope, documentation and test structure
  - Changes 30-34: invariant gap fills (section "Invariant gap fills")
  - Change 35: open questions for the owner from the five dissent points (section "Open questions for the owner")
- Risk level: Medium overall (Changes 1, 9, 11, 20 and 27 touch the core rule or interface; the rest are additive or wording)
- Rule for contested points: where the debate reached a 2-of-3 majority with a written dissent (C-012, X-013, C-015, C-016, X-006), the merged text keeps the majority form as the interim default and the owner question states the recommended answer. Where the recommendation differs from the majority, the plan says so and gives the one-line edit the answer would cause. No product choice is settled silently.

Base section map used below (Variant A): 1 Scope and split; 2 Functional requirements (FR-1 to FR-10); 3 Non-functional requirements (NFR-1 to NFR-7); 4 Module and interface sketch; 5 Documentation changes; 6 Acceptance criteria (AC-1 to AC-16); 7 Test plan; 8 Risks (R-1 to R-7); 9 Open questions (OQ-1 to OQ-9).

References re-read for this plan (2026-12-01): `cycle.py:45`, `50-52`, `493`, `1562-1583`, `1659`; `cli.py:33`, `36`, `152`, `182`, `197`, `401-453`; `audit.py:26`, `112`, `114`, `131`, `149`, `300`, `389`; `generate.py:249`, `258`; `test_cli.py:893-914`, `1006`, `1031`, `1079`, `1140`; `issue-watcher.md:861-873`; `issue-watcher-setup.md:544-559`, `672`. References marked "(debate evidence)" were cited by an advocate or the invariant probe and not re-read here; the merge executor re-reads them before quoting.

## Planned Changes

### Part 1: Fixes for base defects, wrong references and coverage gaps

#### Change 1: Reader becomes a method on `AuditLog` (from Variant B; fixes X-020)
- **Source**: Variant B, section 4 ("add one method `read_lines(rotations, max_bytes)` using `self.path`")
- **Target**: Base FR-1, section 4 sketch and the `status_report` paragraph after it (replace)
- **Wrong reference fixed**: base says `status_report` "calls `audit.read_tail(audit.state_dir, ...)`". Verified `cycle.py:1562-1564`: the parameter `audit: audit.AuditLog | None` shadows the module, so `audit.read_tail` resolves on the instance and `audit.state_dir` is not what the sketch means. Correct form: `AuditLog.read_tail(self, *, budget_bytes: int = STATUS_TAIL_BYTES) -> AuditTail`, called in `status_report` as `audit.read_tail()` when `audit is not None`. The default argument avoids reaching the module constant through the shadowed name. `min_cycle_lines` is removed (Change 9).
- **Read-only constraints carried with it** (debate evidence: R2-A N6, R2-B E7): plain `open(path, "rb")`; `FileNotFoundError` reads as empty; never call `append` (opens with `O_CREAT`) or `rotate_if_needed` (documented "call only with the lock held"; `def` verified at `audit.py:149`); the constructor creates nothing.
- **Rationale**: X-020 winner B, unanimous 100 (A conceded, R2-A row 1); C-002 winner B, unanimous 100.
- **Integration point**: FR-1 first sentence, the `# audit.py` block of the sketch, and the sentence beginning "`status_report` calls".
- **Risk**: Medium. Every later change names this interface; a wrong signature propagates.

#### Change 2: Exact-field-set test must change on purpose (from Variant C; fixes X-024)
- **Source**: Variant C, section 7 regression table and R-6
- **Target**: Base AC-11 and the section 7 row for `test_cli.py` (replace)
- **Wrong reference fixed**: base AC-11 says "existing tests at test_cli.py:1006 and :1031 pass untouched". Lines 1006 and 1031 are `status_report(..., None, NOW)` calls and do stay valid, but verified `test_cli.py:893` `test_status_json_has_exactly_the_design_fields` asserts `set(report) == {8 keys}` at line 901 and the full dict at line 911, so adding `cycle_streak` fails both. New AC-11: "`status_report(store, None, now)` returns the default `cycle_streak`; `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`) is updated in the same change to add the one key `cycle_streak` to the set at line 901 and its default value to the dict at line 911; no other existing key or value changes."
- **Rationale**: X-024 winner C, unanimous 100 (A and B conceded, R2-A row 3).
- **Integration point**: AC-11 text; section 7 row `tests/issue_watch/test_cli.py`.
- **Risk**: Low.

#### Change 3: Remove the W6 packaging contradiction (internal; fixes X-014)
- **Source**: Base section 1 ("Build now, same PR as the reader"); debate R2-A row 2
- **Target**: Base OQ-7 (replace)
- **Change**: OQ-7 keeps only the issue-split question: "W9 to W15 each get their own issue, carrying the trigger from section 1 and how that trigger is observed (A-011)". The sentence "a second for W6 that reuses it" is deleted; reader, W8 and W6 ship as one change.
- **Rationale**: X-014 winner A (repaired), unanimous 100; B wrote AGREE; C: "reader, W8 and W6 acceptance belong together".
- **Integration point**: OQ-7.
- **Risk**: Low.

#### Change 4: Cron log is mixed text; drop the public JSON cron reader (from Variant C; fixes X-010)
- **Source**: Variant C, FR-1 ("It also frames bounded raw cron text for W6; cron is not JSON") and FR-6
- **Target**: Base FR-10, section 4 sketch (`read_jsonl_tail`), section 4 extension-point sentence (replace)
- **Change**: delete the public `read_jsonl_tail`. One private byte-tail helper in `audit.py` returns complete raw lines for a path and budget; `AuditLog.read_tail` parses JSON on top of it for `audit.jsonl`; the W6 reducer receives raw cron lines, recognises only `stderr_fallback` JSON lines (`audit.py:389`, debate evidence 389-411), counts all other text, and never echoes it.
- **Rationale**: X-010 winner C, unanimous 100 (A conceded, R2-A row 5).
- **Integration point**: FR-10 sentence "the cron log plus its `.1` file through `audit.read_jsonl_tail(path, budget_bytes)`"; sketch line `def read_jsonl_tail`; "a cron-log blind-spot check reuses `read_jsonl_tail`".
- **Risk**: Low.

#### Change 5: Define `ShadowVerdict` and the W6 verdict classes (from Variant C, with Variant B's source caveat)
- **Source**: Variant C, FR-6 and A11/A12; Variant B, D-6
- **Target**: Base FR-10, section 4 sketch, AC-15 (insert and replace)
- **Change**: add `@dataclass(frozen=True) class ShadowVerdict: result: Literal["pass", "fail", "inconclusive"]; coverage: dict[str, int]; mismatches: dict[str, int]; codes: tuple[str, ...]`. Inputs are supplied by the caller: the `state_dir` of each audit source, one cron log path, and each source's `.1`; no file names are invented. A missing source, empty selection, unknown reason or truncated coverage gives `inconclusive`, never `pass`. Two repositories are never merged into one W8 streak. Output is counts and closed codes only. No 24-hour minimum and no switch-on action. Add: "the #814 comment that defines this wording is quoted or linked in the spec; none of the three drafts read it" (A-013, X-025).
- **Rationale**: C-023 and X-012 winner Hybrid(A,C), unanimous 100 (B conceded, R2-B row 3); X-025 Hybrid(B,C) 90; A-013 QUALIFY unanimous 90. Also resolves the base's one unresolved internal reference (DC metric).
- **Integration point**: FR-10 after "returning a verdict with the failing items"; sketch after `shadow_acceptance`; AC-15 extended with the inconclusive classes.
- **Risk**: Medium. The #814 wording is an external source not yet read.

#### Change 6: Byte-budget claims and race preconditions (fixes an unsourced claim, A-006)
- **Source**: debate R2-A N3 and N8, R2-B row 2, R2-C N5
- **Target**: Base NFR-3 and R-2 (replace the claim; append the rules)
- **Change**: replace "it bounds three cycles of decision lines plus their cycle lines with wide margin" with "the 256 KiB budget is unmeasured (A-006); when it does not reach a decision, `window_complete` is false and the evidence code says why (Change 17)". Append: file size comes from `os.fstat` on the open handle, never `os.stat(path)`; a pin test asserts `STATUS_TAIL_BYTES < audit.ROTATE_BYTES` (`ROTATE_BYTES = 5 * 1024 * 1024`, verified `audit.py:114`); the one look-behind byte that decides whether the first line is partial is charged to the same budget; bytes are counted across both handles; at most two successful opens and no retry loop.
- **Rationale**: A-006 Hybrid(A,C) majority 70 (no budget guarantees three eligible cycles); C-003 A unanimous 100 with C's N5 addition.
- **Integration point**: NFR-3 second sentence; R-2 mitigation cell.
- **Risk**: Low.

#### Change 7: Minor reference corrections in the base
- **Source**: spot-check in `base-selection.md`
- **Target**: Base section 5 and section 4 (replace)
- **Change**: (a) "`docs/designs/issue-watcher-setup.md:548-558` (section 12)" becomes "section 12 (heading at line 546; FU-4 text at 558)" (verified 546, 558); (b) OQ-9 "like the SLO one (setup.md:463)" becomes "like the SLO snippet of runbook section 10 (its `print(cycle.slo_numbers(...))` line is 468)" (verified 468); (c) "`status_command` (cli.py:179-197)" stays, with "the `def` is at line 182 and the exit line at 197" (verified).
- **Rationale**: keep line citations exact after PR #946 drift (base R-7).
- **Integration point**: section 5 bullet 5; OQ-9; the sentence after the sketch.
- **Risk**: Low.

#### Change 8: Close the base's coverage gaps (from Variant B)
- **Source**: Variant B, line 4 ("draft requirements; no code is written by this document") and section 1.2 W11 row ("a retry must never create a second session (FR-21)")
- **Target**: Base header status line and section 1 W11 row (append); new "Terms" block under the header (insert)
- **Change**: (a) the W11 row gains "a retry must never create a second session (FR-21)"; (b) the status line gains "no code is written by this document"; (c) a Terms block defines on first use: W6 and W8 to W15 (items of issue 816), FU-n (follow-up rows of the design FU table, `issue-watcher.md:861-871` read, FU-4 at 863), SLO (the four NFR-013 numbers of `slo_numbers`), FR-021 (design rule: `status` changes no file's mtime), S17 (the live-test stage named in the runbook; debate evidence).
- **Rationale**: seed constraints R9 and R11 were the base's two RC misses; Clarity criterion 4 was NOT MET in all three drafts.
- **Integration point**: line 3; section 1 table W11 row; new block after line 4.
- **Risk**: Low.

### Part 2: State rules settled in the debate

#### Change 9: Always read `.1` with the remaining budget; neutral exits do not decide (from Variants B and C)
- **Source**: Variant B, FR-5 (both files every call); Variant C, FR-3 ("A neutral exit does not count toward the three-outcome target")
- **Target**: Base FR-1 and FR-6 (replace)
- **Change**: FR-1: "Read the tail of `audit.jsonl` first, then the tail of `audit.jsonl.1` with whatever is left of the one budget, on every call; never `.2` to `.4` for W8." FR-6: "The window is decided when the walk, after skipping neutral lines, reaches a good line or counts three bad lines; otherwise `window_complete` is false."
- **Rationale**: C-010 Hybrid(A,B,C), unanimous 90. A conceded its count-based trigger (R2-A row 6) on C's counterexample: current file bad, 75, 75 and `.1` ending bad, bad gives A count 1 with no alert while the true run is 3. After a rotation the current file can hold one cycle only, so `.1` is mandatory (INV-015).
- **Integration point**: FR-1 second sentence; FR-6 first sentence; AC-6 unchanged; add AC "current 3, 75, 75 plus `.1` ending 4, 5 gives count 3 and the alert".
- **Risk**: Medium. Core read rule.

#### Change 10: Drop `cycle_id` de-duplication; keep open order as the race guard (majority; dissent to owner)
- **Source**: debate R2-A row 13 and N3; R2-B row 14; dissent R2-C N3
- **Target**: Base FR-3 and AC-7 (replace)
- **Change**: FR-3 becomes "The reader opens `audit.jsonl` before `audit.jsonl.1`, sizes each from its open handle, and stays within one budget below `ROTATE_BYTES` (Change 6). A missing file is an empty file." AC-7 is replaced by: "a rotation between the two opens never yields a window older than the current file's tail" (test with a scheduler-controlled fixture). Interim default (majority): no identity comparison. Recommended answer to OQ-D1 differs: add one `(st_dev, st_ino)` comparison of the two handles; on a match, do not use `.1` and set `window_complete` false; no reopen. If the owner accepts the recommendation, the edit is one sentence in FR-3 and one AC.
- **Rationale**: C-012 and X-013 winner A, majority 68; C dissents with a descheduling counterexample (R2-C N3). `cycle_id` cannot be the guard: decision lines and `stderr_fallback` lines carry none (INV-006).
- **Integration point**: FR-3; AC-7; R-3 mitigation cell.
- **Risk**: Medium until OQ-D1 is answered.

#### Change 11: Default bad set is the literal 3 to 7; exits 1 and 2 neutral; one editable constant (from Variants C and B)
- **Source**: Variant C, FR-2 table; Variant B, FR-7 `ALERT_EXITS` constant
- **Target**: Base FR-4 table rows for exits 1 and 2, AC-5, R-4, OQ-2 (replace)
- **Change**: `ALERT_EXITS = frozenset({3, 4, 5, 6, 7})` beside the reducer. Exit 1 row: neutral, "unreachable in `audit.jsonl`: `cycle_crashed` is written to stderr only (debate evidence `cli.py:130-136`)". Exit 2 row: neutral by default; counts bad when the owner adds 2 to `ALERT_EXITS`. AC-5 becomes "exit 1 and exit 2 lines leave the count unchanged under the default; with 2 in `ALERT_EXITS` an exit-2 line counts bad". OQ-2 keeps the question; the recommended answer stays "count recorded exit 2 as bad", now also because exit 2 can mask a 3 or 4 failure (INV-019, Change 32).
- **Rationale**: C-006 and X-001 Hybrid(A,B,C), unanimous 90; the runbook says "meaning exit 3, 4, 5, 6 or 7" (verified `issue-watcher-setup.md:558`).
- **Integration point**: FR-4 table; AC-5; R-4; OQ-2.
- **Risk**: Medium. Changes what alerts by default.

#### Change 12: Unknown integer exits are ignored and diagnosed; pin every exit in the reason table (from Variants C and A)
- **Source**: Variant C, FR-2 ("An unknown integer exit is ignored and diagnosed, never success"); debate R2-B E1
- **Target**: Base FR-4 last table row, AC-5 exit-99 clause, AC-13 (replace)
- **Change**: "any other int" becomes neutral, counted in a `unknown_exits` diagnostic inside `cycle_streak`, never good and never bad. AC-13 pins every exit value in `REASON_TABLE` (`{0, 1, 2, 3, 4, 5, 6, 7, 75}` per R2-B E1), including entry-kind exit 7 that reaches the cycle line through `_cycle_reason`; adding a reason with a new exit fails the pin until classified.
- **Rationale**: C-007 and X-011 Hybrid(A,C), unanimous 90; C-009 Hybrid(A,B,C), unanimous 90. A conceded fail-loud (R2-A row 9): a false alert after a downgrade is worse than a diagnosed ignore.
- **Integration point**: FR-4 table; AC-5; AC-13.
- **Risk**: Low.

#### Change 13: Dry-run cycles excluded in both directions (from Variants B and C)
- **Source**: Variant B, FR-6; Variant C, FR-2 ("A dry-run success cannot clear a live alert, and a dry-run failure cannot raise one")
- **Target**: Base FR-4 last sentence, OQ-3 recommendation; new AC (replace and insert)
- **Change**: "Dry-run cycle lines are classified like live ones (see OQ-3)" becomes "Only lines with `dry_run is False` are classified; a dry-run line neither raises nor clears the streak". OQ-3 keeps the owner question with recommended answer "exclude in both directions, matching the health stamp, which a dry run never writes (design row 14, debate evidence `issue-watcher.md:364`)". New AC: three dry-run bad lines give no alert; a dry-run good line after two live bad lines leaves count 2.
- **Rationale**: C-008 and X-003 Hybrid(B,C), unanimous 100 (A conceded, R1-A concession 3, R2-A row 7).
- **Integration point**: FR-4 paragraph after the table; OQ-3; after AC-5.
- **Risk**: Low.

#### Change 14: Line eligibility and torn-line rules (from Variants C and A, with debate refinements)
- **Source**: Variant C, FR-2, NFR-2.2, E18, E20; debate R2-A N1 and N8, R2-B rows 4 and 11
- **Target**: Base FR-2 and AC-8 (replace)
- **Change**: a line is eligible only when it is a JSON object with `kind == "cycle"`, `type(exit) is int` (a bool is rejected) and `dry_run is False`. Mid-file lines that do not parse are skipped and counted in `skipped_lines`; a final line without a newline is skipped and not counted (it may be an append in flight); the first line of a slice is dropped only when the look-behind byte is not `\n`; a glued line is never searched for an inner `{`; a single line longer than the budget is skipped without buffering it. AC-8 is rewritten to match (torn final line skipped but not counted; bool `exit`, string `dry_run` skipped and counted).
- **Rationale**: C-004 Hybrid(A,C), unanimous 90.
- **Integration point**: FR-2; AC-8.
- **Risk**: Low.

#### Change 15: Count capped at 3 (from Variant C)
- **Source**: Variant C, FR-2 ("The reported streak is capped at 3")
- **Target**: Base FR-5, FR-7 field list, AC-1, AC-3 (replace)
- **Change**: `count` is `min(run, 3)`; the spec says "3 means 3 or more". An uncapped count depends on how much log the budget covered.
- **Rationale**: C-027 winner C, unanimous 100 (R2-A row 17, R2-B row 16).
- **Integration point**: FR-5 second sentence; FR-7 `count (int)` becomes `count (int, 0..3)`.
- **Risk**: Low.

#### Change 16: Closed tokens only in output; hostile-input rules (from Variant C)
- **Source**: Variant C, NFR-3.3, NFR-3.4, A15
- **Target**: Base NFR-7 (append); new AC after AC-15 (insert)
- **Change**: `last_bad_reason` is emitted only when it is a key of `audit.REASONS` (verified `audit.py:112`), else the fixed token `unknown_reason`. No `eval`, no shell, no regex with unbounded backtracking on log content. New AC: titles, bodies and stderr strings planted in audit and cron files never appear in `status` text or JSON, nor in the W6 verdict.
- **Rationale**: C-028 winner C, unanimous 90.
- **Integration point**: NFR-7; new AC-17.
- **Risk**: Low.

#### Change 17: Evidence code as a diagnostic; `alert` stays boolean (from Variant C, repaired)
- **Source**: Variant C, FR-4 `audit_evidence` values; debate R2-C on X-017
- **Target**: Base FR-7 field list and section 4 `CycleStreak` (append)
- **Change**: add `evidence` to `cycle_streak` with one of `complete` (decided: a good line or three bad lines seen), `short` (all retained history read, undecided), `limited` (budget spent, undecided), `missing` (no audit file), `error` (read failed). `window_complete` stays and equals `evidence == "complete"`. `alert` is always a boolean; no null.
- **Rationale**: C-011 Hybrid(A,C), unanimous 100 (C conceded the nullable alert); X-017 Hybrid(A,C), unanimous 100.
- **Integration point**: FR-7 field list; FR-8; sketch.
- **Risk**: Low.

#### Change 18: Text output line (from Variants A and C)
- **Source**: Base FR-7; Variant C, C-030 stance (R2-C)
- **Target**: Base FR-7 text-form sentence (replace)
- **Change**: the text form always prints `bad cycles in a row: <count>`, plus ` (alert)` when set and ` [evidence: <code>]` when the evidence is not `complete`. This line is mandatory because `_print_status` prints `healthy: yes` while the exit can be 1 (INV-021; `_print_status` verified at `cli.py:152`).
- **Rationale**: C-030 Hybrid(A,C), majority 88.
- **Integration point**: FR-7 last sentence.
- **Risk**: Low.

#### Change 19: Exit precedence by call order; nothing escapes into exit 1 (from Variant B)
- **Source**: debate R2-B E5 and E8; invariant probe INV-005, INV-020
- **Target**: Base FR-7 and NFR-4 (append); new AC (insert)
- **Change**: `status_report` reads the audit tail after `_read_store_doc` (debate evidence `cycle.py:1585`), so a `StoreError` (exit 6) wins with no extra branch. The reader and reducers contain `RecursionError`, `UnicodeError`, `ValueError` and `OSError`; no exception other than `StoreError` leaves `status_report`, because `status_command` catches only `StoreError` and any other traceback would exit 1, the alert code. New AC: a deeply nested JSON line and an injected `PermissionError` produce no traceback.
- **Rationale**: C-015 Hybrid(A,B) majority 70 for the agreed part (exit 2 and 6 unchanged); INV-005 ADDRESSED by B NFR-4 extension.
- **Integration point**: FR-7 after the exit rule; NFR-4; new AC-18.
- **Risk**: Low.

#### Change 20: Unreadable audit log, interim default and exposure (majority; dissent to owner)
- **Source**: Base FR-8 (majority); Variant C, E23 (dissent)
- **Target**: Base FR-8, AC-12 (append)
- **Change**: interim default stays the majority form: an `OSError` other than `FileNotFoundError` sets `read_error = "audit_unreadable"` and `evidence = "error"`, and the exit is decided by `healthy` and `alert` alone. `FileNotFoundError` is `missing`, never `error`. FR-8 gains: "This default is pending OQ-D4. The recommended answer is exit 1 on an actual read error (with `healthy` unchanged and `alert` false); if accepted, the exit rule becomes `not healthy or alert or evidence == "error"` and AC-12 changes to expect exit 1." The rationale for the recommendation is in OQ-D4.
- **Rationale**: C-016 and X-006 Hybrid(A,B), majority 60 (A and B at 55 each); C holds exit 1 (R2-C N4). INV-007 says the default must not ship without the owner's answer.
- **Integration point**: FR-8; AC-12.
- **Risk**: Medium until OQ-D4 is answered.

### Part 3: Scope, documentation and tests

#### Change 21: Premise section "What W8 adds" (from Variant B, softened)
- **Source**: Variant B, section 1.1; debate R2-B row 8, R2-C N7
- **Target**: Base, new section 1.1 after the section 1 table (insert)
- **Change**: "`status` already exits 1 when the last completed cycle is older than 900 s (`HEALTH_AGE_S`, verified `cycle.py:45`). At the 5-minute cadence that fires about when the third or fourth bad cycle ends (`900 + d3 - dG` seconds after the last good stamp, depending on run times). W8 adds the failure reason and an alert that does not depend on the cron cadence. The spec says `status` exits non-zero; it never says the owner is alerted, because nothing in the repository runs `status` on a schedule (INV-024)."
- **Rationale**: S-003 Hybrid(B,C) 90; X-022 Hybrid(B,C) 90; A-017 REJECT majority 70.
- **Integration point**: after the "Out of scope" line of section 1.
- **Risk**: Low.

#### Change 22: Do-NOT-build list and order of work (from Variant B)
- **Source**: Variant B, section 4 "Do NOT build" and "Order of work"
- **Target**: Base, new section 1.2 (insert)
- **Change**: list: no daemon, scheduler, marker file, GitHub comment or chat sink; no new exit code and no new verb; no second reader and no copy of `slo_numbers` logic; no reading of `.2` to `.4` for W8; no change to `resolve_exit`, `REASON_TABLE` or `cycle_line`; no per-reason weighting or time window; no W12 caller. Order: (1) reader and its tests; (2) rule and table tests; (3) `status_report` field and `cli.py` exit; (4) W6 reducer; (5) docs. Each step leaves `uv run pytest tests/issue_watch/ -v` green.
- **Rationale**: S-006 winner B, unanimous 100.
- **Integration point**: new 1.2.
- **Risk**: Low.

#### Change 23: Split W15 (from Variant B)
- **Source**: Variant B, section 1.2 rows W15
- **Target**: Base section 1 table, W15 row (replace with two rows)
- **Change**: "W15 part: runbook section 12 and the FU-4 rows | Build now, same change | none" and "W15 full runbook rewrite | Needs live test | after the S17 live tests".
- **Rationale**: C-022 winner B, unanimous 100.
- **Integration point**: section 1 table.
- **Risk**: Low.

#### Change 24: Sink caveats and the wider meaning of exit 1 (from Variant C)
- **Source**: Variant C, FR-5 and R-7
- **Target**: Base FR-9 and R-5 (append)
- **Change**: FR-9 gains: "A check that runs inside the watched workspace is silent when that workspace is stopped; run the poller elsewhere (verified `issue-watcher-setup.md:557`). Every check while unhealthy or alerting returns non-zero; de-duplication belongs to the monitor." R-5 gains: "exit 1 now means 'needs attention' (stale age or three bad cycles); the runbook says so, and the one-line check keeps working."
- **Rationale**: C-018 winner C, unanimous 100; A-001 and A-002 QUALIFY, unanimous 90.
- **Integration point**: FR-9; R-5.
- **Risk**: Low.

#### Change 25: Full inventory of cycles the rule cannot see (from Variant B and the debate)
- **Source**: Variant B, FR-10; debate R2-A N5, R2-B E9, R2-C N4; invariant probe INV-003, INV-023
- **Target**: Base R-1 and section 5 runbook bullet (replace the list)
- **Change**: not in `audit.jsonl`: exit 1 `cycle_crashed`; exit 2 from loading the config; exit 6 `state_dir_unwritable`; any `OSError` on rotate or append; a cycle killed mid-run (decision lines but no cycle line). The age rule is the only guard for these. Add: the store stamp is saved before the audit lines are appended (debate evidence `cycle.py:1395-1400` before `1454-1459`), so audit-only append failures can leave the age fresh while audit evidence stops; Change 20 and OQ-D4 carry the consequence.
- **Rationale**: A-005 STATED; INV-023 ADDRESSED; INV-003 ADDRESSED with the open exit question.
- **Integration point**: R-1; section 5 bullet for `issue-watcher-setup.md` section 12.
- **Risk**: Low.

#### Change 26: Extra stale-doc catches (from Variant B, with X-021 corrected)
- **Source**: Variant B, D-1, D-2, D-5 and section 4 "Change"
- **Target**: Base section 5 (append bullets)
- **Change**: add (a) `issue-watcher.md:127`, the sentence that says exit 1 lets the FU-4 alert run `status` directly (debate evidence; re-read); (b) design section 10.3 (line 750, debate evidence): one sentence that the SLO helper's input comes from the shared reader; (c) runbook line 554 (verified; B cited 548 by mistake, X-021): "`status` reads only the local store" becomes "reads only local files"; (d) the `status_report` docstring at `cycle.py:1578-1580` (verified: "Reads `dispatch.json` and the `DISABLED` mtime and nothing else ... `audit` is accepted for the fixed signature and not read") is rewritten; (e) the runbook exit-code list in section 10 that names `status` exits (INV-020 cites line 434; re-read).
- **Rationale**: S-009 Hybrid(A,B,C) 94; X-021 Hybrid(A,C) 70; U-014.
- **Integration point**: section 5 list.
- **Risk**: Low.

#### Change 27: Edge-case matrix (from Variant C, relabelled)
- **Source**: Variant C, section 4, E1 to E26
- **Target**: Base, new section 4a after the sketch (insert)
- **Change**: import all 26 rows with sequences written oldest to newest and results under the merged rules: E1 and E22 (missing or empty log): `alert` false, `evidence` missing, exit by age, byte-identical reports with frozen inputs; E2 (one exit-0 `cycle_complete`): count 0, `evidence` complete; E3 (one exit 5): count 1, `short`; E10: under the default exits 1 and 2 are neutral, count 3, alert; E11 rewritten "bad, bad, completed-good": count 0; E16: count 0, alert false, one answer only; E17: count 2; E19: exit 99 neutral and in `unknown_exits`; E23: per Change 20 interim default; E26: a synthetic recorded exit 6 counts bad, while the real `state_dir_unwritable` path is stderr only. Add rows: "3, 4, 5 then `not_enabled`: count 3, alert" (planned stop cannot clear) and the neutral-flood row of Change 9.
- **Rationale**: S-004 winner C, unanimous 100; X-017 repairs agreed by C (R2-C).
- **Integration point**: new 4a; section 7 references it.
- **Risk**: Medium. 28 rows must each match the merged rules.

#### Change 28: Test plan and regression surface (from Variants C, A and B)
- **Source**: Variant C, section 7 regression table and gates; base section 7; Variant B's preference for existing files
- **Target**: Base section 7 (replace the table, append the regression table and gates)
- **Change**: new files only at a new boundary: `test_audit_reader.py` (reader) and `test_shadow_acceptance.py` (W6); reducer tests go in `test_cycle.py`, CLI tests in `test_cli.py`. Keep the property test over random cut points and the counting file wrapper. Add: E1 to E26 as parametrized rows; the FR-021 test at `test_cli.py:1140` extended so no `audit.jsonl` is created when absent and the read path calls no `append`, `rotate_if_needed` or lock; status while `once` holds the lock; frozen-time age boundaries 899, 900, 900.9, 901 s (debate R2-C N7); the `STATUS_TAIL_BYTES < ROTATE_BYTES` pin. Regression table names `test_status_json_has_exactly_the_design_fields` (893), `test_status_exit_code_follows_the_age_of_the_last_completed_cycle` (1079, not 1078 as C wrote, X-023), the exit-6 tests and the 65-name reason pin in `test_audit.py`. Gates: `uv run pytest tests/issue_watch/ -v`, `make test`, `make lint`, `uv run ruff format --check src/ tests/`.
- **Rationale**: S-005 and C-025 Hybrid(A,B,C), unanimous 90; X-024 C 100; X-023 Hybrid(A,B) 100; A-014 STATED.
- **Integration point**: section 7.
- **Risk**: Low.

#### Change 29: Owner-question and wording updates from the shared-assumption rows
- **Source**: Scoring Matrix rows A-004, A-010, A-011, A-013
- **Target**: Base FR-5, R-4, OQ-7, FR-10 (append)
- **Change**: FR-5 gains "There is no time window: three bad lines separated only by neutral lines alert even if days apart; 'in a row' means 'with no completed cycle in between'; the age rule is the only time guard" (A-010, INV-011). R-4 gains "exits 4 and 5 can repeat in normal running (`truncated`, `rate_limit_clamped`); re-tune the bad set after FU-1" (A-004). OQ-7 names, for each follow-up issue, how its trigger is observed, since `status` exposes neither call counts nor store size (A-011). FR-10 quotes or links the #814 comment (A-013; also in Change 5).
- **Rationale**: A-004 QUALIFY 70; A-010 QUALIFY 70; A-011 QUALIFY 90; A-013 QUALIFY 90.
- **Integration point**: as listed.
- **Risk**: Low.

## Invariant gap fills

Source: `invariant-probe.md`. Two HIGH rows block convergence (INV-001, INV-025); two MEDIUM rows are warnings (INV-019, INV-027); two LOW rows are informational (INV-008, INV-022). Each gets planned requirement text; each product choice is an owner question with a recommended answer. Owner-question IDs OQ-I1 to OQ-I4 are added to base section 9.

#### Change 30: INV-001 (HIGH): the alert is level-triggered, so an intermittent fault can be missed
- **Finding**: the streak is rebuilt from the log on every call and keeps no state. With exits 3, 3, 3 then one `cycle_complete` (for example a flaky `gh_timeout`), `alert` is true for about one cycle period and then false; a monitor polling less often never sees it, and the age rule does not fire because the good cycle re-stamps.
- **Target**: Base FR-5, FR-9, section 6, section 9; runbook bullet in section 5 (insert)
- **Requirement INV-001-R1** (FR-5, append): "`alert` is level-triggered. It is true only while the newest decided run has three or more bad cycles. One `cycle_complete` clears it, as the issue requires ('exits clean after a later good cycle'). `status` stores no alert state."
- **Requirement INV-001-R2** (FR-9 and runbook section 12, append): "To see every alert, the poller must run `status` at least once per cycle period (the cron cadence, 5 minutes in the runbook). A slower poller can miss a run of three bad cycles that one good cycle cleared."
- **Owner question OQ-I1**: how should a run that has already cleared stay visible to a slow poller?
  - (a) Document only (R1 and R2).
  - (b) Add one stateless field `cycle_streak.recent_run_cycles_ago`: the number of classified cycles since the newest run of three or more bad cycles ended, within the visible window; null when none is visible. Computed from the same lines; no write, so FR-021 holds; exit unchanged.
  - (c) Hold exit 1 for N classified cycles after a run ends (for example N = 12, about one hour at 5 minutes). This departs from the seed success criterion "exits clean after a later good cycle".
  - (d) A writer-side latch: `once` records the run in the store and an operator command clears it. New state and a new verb; outside the no-new-infrastructure default.
  - **Recommended: (b)**, with R1 and R2. It keeps the issue's clear-on-good rule and the read-only `status`, and lets a JSON-reading monitor at any cadence see a recent run. Choose (c) only if the owner's monitor reads the exit code alone and polls less often than every 5 minutes.
- **Acceptance** (new AC, under the recommended answer): exits 3, 3, 3 then `cycle_complete` give `alert` false, exit 0, `recent_run_cycles_ago` 1; one more `cycle_complete` gives 2; a log with no visible run gives null.
- **Risk**: Medium. A product choice about alert semantics; nothing ships beyond R1 and R2 until answered.

#### Change 31: INV-025 (HIGH): zero-setup `run-all` has one config and one `state_dir` per repository; `status` reads one default config
- **Finding (re-verified)**: `cli.py:33` `_DEFAULT_CONFIG = "~/.config/superclaude/issue-watch.json"`; `generate.py:249` `state_dir = base.state_dir.expanduser() / "issue-watch" / name` and `generate.py:258` writes it into each repository's config; `run-all --config-dir` (`cli.py:439-445`, default `generate.DEFAULT_CONFIG_DIR`) "Holds issue-watch-defaults.json and issue-watch.d/". A bare `status` therefore reads one stream or none, and exits 2 when the default config does not exist.
- **Target**: Base section 1 scope text, FR-9, section 5 runbook bullet, section 9 (insert)
- **Requirement INV-025-R1** (section 1, append): "W8 is per configuration. One `status` call reads one config and that config's one `state_dir`; it never merges repositories (A-008)."
- **Requirement INV-025-R2** (runbook section 12 via section 5, append): "Under zero-setup `run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every per-repository config that `run-all` generated under its `--config-dir`, and raise the alert when any call exits non-zero. A bare `status` checks only `~/.config/superclaude/issue-watch.json` and exits 2 when that file does not exist." The merge executor confirms the generated file pattern under `issue-watch.d/` before writing the loop.
- **Owner question OQ-I2**: how is the W8 alert obtained for N repositories?
  - (a) Runbook loop over the per-repository configs (R2), no code.
  - (b) A new `status --config-dir <dir>` mode that checks every generated config and exits 1 when any is unhealthy or alerting, mirroring `run-all --config-dir`.
  - (c) Declare multi-repository alerting out of scope for issue 816 and file it separately.
  - **Recommended: (a) now, and file (b) as its own follow-up issue.** (a) makes zero-setup deployments observable inside the issue's scope with no new verb (Change 22); (b) is a new CLI surface that deserves its own review.
- **Acceptance** (new AC): the runbook section 12 text contains the per-config check and the sentence about the bare `status`; a CLI test shows two configs with separate `state_dir`s give independent `cycle_streak` results.
- **Risk**: Medium. The current cron entry runs only `run-all` (INV-024), so without the loop no zero-setup deployment sees W8.

#### Change 32: INV-019 (MEDIUM): exit 2 can mask a 3 or 4 failure in the same cycle
- **Finding**: `resolve_exit` (verified `def` at `cycle.py:493`) applies precedence 2, 6, 7, 5, 3, 4 and the cycle line carries only the winner. A cycle that raised a 3 or 4 condition and then an in-cycle exit-2 stop (for example `origin_mismatch` or `orca_not_found`) logs exit 2, which the default makes neutral, so that failure is invisible to the streak. Whether this ordering occurs on a real path was not enumerated.
- **Target**: Base FR-4 note under the table, R-4, OQ-2 (append)
- **Requirement INV-019-R1**: "The rule keys on the one resolved exit (A-005). Under the default, exit 2 is neutral; because exit 2 outranks 3 and 4, a cycle with an auth or discovery failure that also hit an exit-2 stop does not count. The rule never reads decision or entry lines to recover masked conditions."
- **Requirement INV-019-R2** (implementation step 1 of Change 22's order): list the code paths that raise exit 2 after a 3 or 4 condition in the same cycle; record the result in the spec.
- **Owner decision**: folded into OQ-2. **Recommended: count recorded exit 2 as bad** (add 2 to `ALERT_EXITS`): a repeated config or setup stop deserves the alert, and it closes the masking gap. Default until answered: neutral (debate consensus, Change 11).
- **Acceptance**: an exit-2 cycle line is neutral under the default and bad with 2 in `ALERT_EXITS` (already in Change 11's AC-5).
- **Risk**: Low.

#### Change 33: INV-027 (MEDIUM): dispatcher-level non-runs never write a cycle line
- **Finding**: under `run-all`, these write no cycle line (probe citations, debate evidence): `account_rate_wait` (`dispatch.py:400-401`), `not_enabled`, `config_unreadable`, `config_invalid` and precheck failures (`dispatch.py:447-463`), `loop_cap` (`dispatch.py:470-471`), a killed child (`dispatch.py:486-493`), and a tick dropped by `flock -n`. W8 stays at its last value and only the 900 s age rule can fire, at a cadence the dispatcher does not guarantee.
- **Target**: Base R-1 (append), section 5 runbook bullet (append), section 9 (insert)
- **Requirement INV-027-R1**: R-1 and runbook section 12 list these dispatcher-level non-runs beside the `once`-level list of Change 25, and say the age rule is the only guard for them. `run-all` itself already exits 1 when a child fails (verified `cli.py:414-423`), so cron mail on `run-all` covers the killed-child case.
- **Owner question OQ-I3**: should W8 also count dispatcher-level failures?
  - (a) No; document them; the age rule and `run-all`'s own exit are the guards.
  - (b) A later reducer over the dispatcher's evidence, through the same private tail helper (Change 4).
  - **Recommended: (a)** for issue 816; file (b) only if the age rule proves too slow in live use.
- **Acceptance**: runbook section 12 names each non-run kind and the guard that covers it.
- **Risk**: Low.

#### Change 34: INV-008 and INV-022 (LOW, informational)
- **INV-008**: damaged lines are counted but never change the exit, and the runbook one-liner discards stdout. Requirement: FR-2 says "`skipped_lines` is a diagnostic; it never changes the exit". Owner question OQ-I4: should damage inside the decided window change the exit? Options: (a) no; (b) exit 1 when `skipped_lines > 0` inside the window. **Recommended: (a)**; (b) would turn a single torn append into an alert.
- **INV-022**: the one-liner `superclaude issue-watch status > /dev/null || echo "issue watcher needs attention"` (verified `issue-watcher-setup.md:551`) cannot tell a stale stamp from a bad streak, or exit 2 and 6 from either. Requirement: runbook section 12 keeps that line and adds a second form that passes the `status` text into the alert, for example `out=$(superclaude issue-watch status) || echo "issue watcher needs attention: $out"`. No product choice.
- **Target**: Base FR-2 (append), section 5 runbook bullet (append), section 9 (insert OQ-I4)
- **Risk**: Low.

## Open questions for the owner

#### Change 35: Add the five dissent points to base section 9 as OQ-D1 to OQ-D5

Source: `convergence.yaml` `dissent_points` (C-012, X-013, C-015, C-016, X-006). Each was agreed 2 of 3 with a written objection from the third advocate. The merged text carries the majority form as the interim default; each question states the competing options and the recommended answer. Target: base section 9, after OQ-9 (insert). Risk: Low (text only); the risk of each answer is stated in the question.

**OQ-D1 (C-012): Does the reader need a file-identity check against a rotation between its two opens?**
- (a) No (majority, A and B, confidence 68): open the current file first, size from the open handle, keep one budget below `ROTATE_BYTES`; a rotation after the first open leaves the old current file (at least 5 MiB) to absorb the whole budget, so `.1` is never opened (R2-A N3).
- (b) Yes, one comparison (C): compare `(st_dev, st_ino)` of the two handles; on a match, skip `.1` and set `window_complete` false; no reopen loop. C's counterexample (R2-C N3): a reader paused after sizing a small current file while the writer grows it past 5 MiB and rotates then opens the same inode as `.1` and joins old and new lines into four apparent failures.
- **Recommended: (b).** The cost is one `fstat` comparison and no retry; it makes the window correct without assuming how long a reader can be paused. This differs from the interim default (a); accepting it adds one sentence to FR-3 and one AC (Change 10).

**OQ-D2 (X-013): What identifies a duplicate line across the two files?**
- (a) Nothing (majority): with (a) of OQ-D1 a duplicate cannot be read.
- (b) `cycle_id` de-duplication (base A's original FR-3): drops a repeated `cycle_id`; decision lines and `stderr_fallback` lines carry no `cycle_id`, so it guards only cycle lines.
- (c) File identity (C), as in OQ-D1 (b).
- **Recommended: (c)**, through OQ-D1 (b); never (b), because it cannot cover decision lines and A's own advocate dropped it (R2-A row 13).

**OQ-D3 (C-015): Which conditions make `status` exit 1?**
- (a) `not healthy or alert`, with exit 2 (config) and exit 6 (store) unchanged and 6 taking precedence (majority, A and B, confidence 70).
- (b) C's original: also exit 1 for `limited` or `error` evidence.
- (c) C's narrowed form (R2-C): ordinary byte limits and short history never change the exit; only an actual audit read error adds exit 1 (decided in OQ-D4).
- **Recommended: (a) for `short`, `limited` and `missing` evidence** (all three advocates now agree a bounded or short window must not fail a healthy watcher), with the read-error case decided by OQ-D4.

**OQ-D4 (C-016): Does an unreadable `audit.jsonl` change the exit when the store is fine and the stamp is fresh?**
- (a) No (majority, A and B, confidence 55 each): expose `read_error` and `evidence: error`; exit by `healthy` and `alert`. Their reason: the log is created with mode 0600 in the same `state_dir` as the store, so a user who cannot read it usually gets exit 6 first; at the 5-minute cadence the age rule also fires.
- (b) Yes (C, confidence 80): exit 1 with `healthy` unchanged and `alert` false, because "cannot check" is not "healthy" for a consumer that reads only the exit code.
- **Recommended: (b), exit 1 on an actual read error (never on `FileNotFoundError`).** Evidence after the majority's argument: the store stamp is saved before the audit append (INV-003, R2-C N4), so a fresh age does not prove audit coverage; and when `status` runs as a different user than `once`, the store may be readable while the 0600 log is not, which turns the alert off silently for exactly that deployment (INV-007). The seed's purpose is an exit-code alert; a silent off is the worse failure. This differs from the interim default (a); accepting it changes the exit rule and AC-12 as stated in Change 20.

**OQ-D5 (X-006): How is the unreadable-log state exposed?**
- (a) `cycle_streak.read_error = "audit_unreadable"` (base A).
- (b) A flat `audit_readable: false` key (B).
- (c) `evidence: "error"` plus a `health_reasons` code list (C).
- **Recommended: (a) plus `evidence: "error"` inside the one nested `cycle_streak` key** (Change 17). It keeps the single nested key agreed unanimously (C-013), and the closed token follows NFR-7. The exit consequence is OQ-D4's.

Also updated in base section 9 by earlier changes: OQ-2 (Change 11, Change 32), OQ-3 (Change 13), OQ-7 (Changes 3 and 29); new OQ-I1 to OQ-I4 (Changes 30, 31, 33, 34).

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base (or the agreed form) |
|------------|-------------------|---------------------------|
| C-013, X-009 | Flat report keys: five in B, seven in C | One nested `cycle_streak` key; unanimous 100. The report already nests `counts`, `stale`, `retry` (R2-A row 12, B conceded R2-B row 10); one key is one edit in each exact-field assertion (`test_cli.py:901`, 911). |
| C-014, X-007, X-018 | C redefines `healthy` as age plus no alert plus no read failure | `healthy` stays age-only; unanimous 100 (C conceded, R1-C concession 2). Crash loops reach only the age rule, so `healthy` must keep that meaning (R2-A N5). |
| C-005, X-002, X-016 | C resets the streak on every exit 0, including `disabled` and `not_enabled` | Planned stops are neutral; only `cycle_complete` clears; unanimous 100. The runbook says "A planned stop raises the alert too" (verified `setup.md:556`). |
| C-020, X-004 | C builds W12 now (`slo`, `slo_complete` in `status`) | W12 deferred to "7 days live"; unanimous 100 (C conceded). `slo_complete` has no coverage oracle (R2-C). Only reader-to-`slo_numbers` shape compatibility (base AC-14) stays. |
| C-003, X-008 | Per-file budgets: 256 KiB each (B, up to 512 KiB), 1 MiB each (C) | One total 256 KiB budget, current file first; unanimous 100 (B and C conceded). |
| C-011, X-017 | C's nullable `alert` and nullable count | Boolean `alert`, capped integer count, evidence code as a diagnostic only; unanimous 100 (C conceded). |
| C-021, X-005 | C classes W14 as "needs live test" | Base "build later, trigger per-host facts gathered"; unanimous 91 (C conceded). |
| C-010 (part) | B opens `.1` before the current file | Current file first; B conceded (R2-B row 1): the old order can join 5-MiB-old history with the newest batch under rotation (R2-A N2). B's "read `.1` every call" is taken (Change 9). |
| C-010 (part), C FR-1 | C's reader covers generations `.1` to `.4` and a bounded re-open loop | W8 reads the current file and `.1` only, with no re-open loop; C withdrew both (R2-C on C-010 and C-012). |
| C-023, X-012 | B ships W6 as a wording change plus a reader test, no checker | Base reducer plus C's verdict classes (Change 5); unanimous 100 (B conceded). |
| C-013 (part) | B's `last_cycle_exit` field and `alert_reason` raw string | Not added: the nested key carries `last_bad_reason` as a closed token (Change 16); B conceded its reason echo (R2-B row 12). |
| C-025 (part) | C's five new test files | Two new files only at new boundaries (Change 28); C conceded the file count (R2-C on S-005). |
| S-007, S-008, S-011, S-012, C-019, C-031 | Scope-table columns, open-question format, risk-register format, NFR numbering, W9-W13 classes, the spot-check list | Undebated (Scoring Matrix M6). The base form stays; no debate evidence supports a change. |
| C-024, C-026 | Doc-change lists and packaging | Undebated by ID; their content is covered by S-009 (Change 26) and X-014 (Change 3). |

## Not accepted as risk

No residual risk from the invariant probe is accepted silently. INV-001 and INV-025 (HIGH) have requirement text plus OQ-I1 and OQ-I2; INV-019 and INV-027 (MEDIUM) have requirement text plus OQ-2 and OQ-I3; INV-008 and INV-022 (LOW) have requirement text plus OQ-I4. The five dissent points are OQ-D1 to OQ-D5. Convergence stays `BLOCKED_BY_INVARIANTS` until the merged spec carries Changes 30 and 31; the owner's answers then settle the product choices.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | Every reader reference in FR, sketch, AC and tests points at a wrong signature | Revert to base FR-1 and section 4, then re-apply only the method move |
| 2, 3, 4, 6, 7, 8 | Low | A wrong line or a stale sentence | Revert the single sentence or row |
| 5 | Medium | W6 wording may not match the unread #814 comment | Keep the reducer and verdict classes; restore the base FR-10 wording until #814 is quoted |
| 9 | Medium | A missed or false alert at a rotation boundary | Revert FR-1 and FR-6 to the base text; AC from Change 9 then fails and shows it |
| 10, 20 | Medium | Interim default differs from the owner's later answer | One-sentence edits listed in OQ-D1 and OQ-D4 |
| 11 | Medium | Default alert set narrower than the base's (1 and 2 no longer count) | Add 1 or 2 back to `ALERT_EXITS` |
| 12-19 | Low | Diagnostic fields or text wording off | Revert the field or sentence; reducer logic unaffected |
| 21-26, 28, 29 | Low | Additive text or test-plan rows | Remove the inserted text |
| 27 | Medium | A matrix row contradicts a merged rule | Fix the row against FR-4 to FR-8; the rules win over the matrix |
| 30, 31 | Medium | Product choice made against the owner's intent | Only R1 and R2 text ships before OQ-I1 and OQ-I2 are answered; remove the optional field or loop text |
| 32-34 | Low | Documentation of known blind spots incomplete | Extend the list |
| 35 | Low | Question text only | Edit the question |

## Review Status

- [x] Auto-approved (unattended)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-01T09:13:56Z
- Note: auto-approval covers the merge plan only. It is not an owner answer to any of OQ-2, OQ-3, OQ-D1 to OQ-D5 or OQ-I1 to OQ-I4.
