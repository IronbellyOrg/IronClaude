# Merge Execution Log

## Metadata
- Base: Variant A (blind label; the plan's selected base)
- Other sources: Variant B, Variant C (blind labels)
- Executor: merge-executor agent
- Changes applied: 35 of 35 planned
- Status: success
- Timestamp: 2026-12-01
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-spec/nested/adversarial-1/merged-output.md` (715 lines, started with `cp` from `adversarial/blind/variant-A.md`, then edited change by change)
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-spec/nested/adversarial-1/adversarial/refactor-plan.md`

Verification done before writing (read-only, 2026-12-01): `cycle.py` 45, 50-52, 493, 1395-1400, 1454-1459, 1562-1564, 1578-1580, 1585, 1639, 1659; `cli.py` 33, 36, 130-136, 152, 182, 190-197, 414-423, 439-445; `audit.py` 26, 112, 114, 149, 300, 389; `generate.py` 41, 43, 199-211, 249, 258; `dispatch.py` 400-401, 447-463, 470-471, 486-493; `test_cli.py` 893, 901, 911, 1006, 1031, 1079, 1104, 1111, 1120, 1140; `issue-watcher-setup.md` 434, 468, 546, 551, 554, 556-558, 672; `issue-watcher.md` 121, 127, 364, 406, 733, 750, 861-863; `issue-watcher-zero-setup-coder-handoff.md` 23. All matched the plan, with two exceptions noted under Open items.

## Changes Applied

### Change 1: Reader becomes a method on `AuditLog`
- **Status**: Applied
- **Source**: Variant B, Section 4
- **Target**: Base FR-1, section 4 sketch and the `status_report` paragraph
- **Before**: free function `audit.read_tail(state_dir, *, budget_bytes, min_cycle_lines)`; `status_report` "calls `audit.read_tail(audit.state_dir, ...)`"
- **After**: `AuditLog.read_tail(self, *, budget_bytes=STATUS_TAIL_BYTES) -> AuditTail`; called as `audit.read_tail()` when `audit is not None`; read-only constraints (plain `open(path, "rb")`, no `append`, no `rotate_if_needed` at `audit.py:149`, constructor creates nothing); `min_cycle_lines` gone
- **Provenance tag**: `<!-- Source: Variant B, Section 4 ... merged per Changes #1 and #9 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 2: Exact-field-set test must change on purpose
- **Status**: Applied
- **Source**: Variant C, section 7 and R-6
- **Target**: Base AC-11; section 7 test row
- **Before**: AC-11 said existing tests at `test_cli.py:1006` and `:1031` pass untouched
- **After**: AC-11 names `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`), the set at line 901 and the dict at line 911; the section 7 `test_cli.py` row and regression list carry it
- **Provenance tag**: `<!-- Source: Variant C, Section 7 regression table and R-6 - merged per Change #2 (X-024) -->`
- **Validation**: OK | OK | OK

### Change 3: Remove the W6 packaging contradiction
- **Status**: Applied
- **Source**: Base section 1; debate R2-A row 2
- **Target**: Base OQ-7
- **Before**: "one PR for reader plus W8, a second for W6 that reuses it"
- **After**: OQ-7 "Issue split": reader, W8 and W6 ship as one change; W9 to W15 each get an issue with trigger and how it is observed
- **Provenance tag**: `<!-- Source: Base (original, modified) - OQ-7 per Changes #3 (X-014) and #29 (A-011) ... -->`
- **Validation**: OK | OK | OK

### Change 4: Cron log is mixed text; drop the public JSON cron reader
- **Status**: Applied
- **Source**: Variant C, FR-1, FR-6
- **Target**: Base FR-10, section 4 sketch, extension-point sentence
- **Before**: public `read_jsonl_tail(path, budget_bytes)` used for the cron log
- **After**: no public JSON cron reader; one private raw-line helper in `audit.py`; `AuditLog.read_tail` parses JSON on top; W6 reducer takes raw cron lines, recognises only `stderr_fallback` lines (`audit.py:389`), counts other text, never echoes it
- **Provenance tag**: `<!-- Source: Base (original, modified) - public JSON cron reader dropped per Change #4 ... -->` (FR-10) and the sketch tag
- **Validation**: OK | OK | OK

### Change 5: Define `ShadowVerdict` and the W6 verdict classes
- **Status**: Applied
- **Source**: Variant C, FR-6 and A11/A12; Variant B, D-6
- **Target**: Base FR-10, section 4 sketch, AC-15
- **Before**: "a verdict with the failing items"
- **After**: `ShadowVerdict` dataclass in the sketch; caller-supplied inputs; `inconclusive` for missing source, empty selection, unknown reason, truncated coverage; no merging of repositories; counts and closed codes only; no 24-hour minimum; #814 comment must be quoted or linked (marked UNVERIFIED: not read); AC-15 extended
- **Provenance tag**: FR-10 and AC-15 tags cite Change #5
- **Validation**: OK | OK | OK

### Change 6: Byte-budget claims and race preconditions
- **Status**: Applied
- **Source**: debate R2-A N3, N8; R2-B row 2; R2-C N5
- **Target**: Base NFR-3, R-2
- **Before**: "bounds three cycles of decision lines plus their cycle lines with wide margin"
- **After**: budget unmeasured (A-006), `window_complete` false and evidence code says why; `os.fstat` on the open handle; `STATUS_TAIL_BYTES < ROTATE_BYTES` pin (`audit.py:114` verified); look-behind byte charged; bytes counted across both handles; at most two opens, no retry loop. Same rules in R-2
- **Provenance tag**: NFR-3 tag cites Change #6
- **Validation**: OK | OK | OK

### Change 7: Minor reference corrections in the base
- **Status**: Applied
- **Source**: spot-check in `base-selection.md`
- **Target**: Base section 5, OQ-9, sketch sentence
- **Before**: `setup.md:548-558`; "like the SLO one (setup.md:463)"; `status_command (cli.py:179-197)`
- **After**: "section 12 (heading at line 546; FU-4 text at 558)"; "SLO snippet of runbook section 10 (its `print(cycle.slo_numbers(...))` line is 468)"; "`def` at `cli.py:182`, exit line at `cli.py:197`" (all verified)
- **Provenance tag**: section 5, OQ-9 and sketch tags cite Change #7
- **Validation**: OK | OK | OK

### Change 8: Close the base's coverage gaps
- **Status**: Applied
- **Source**: Variant B, line 4 and section 1.2 W11 row
- **Target**: Base status line, W11 row, new Terms block
- **Before**: status "draft for adversarial comparison"; W11 row without the no-second-session rule; no definitions
- **After**: "draft requirements; no code is written by this document"; W11 gains "a retry must never create a second session (FR-21)"; Terms block (W6/W8 to W15, FU-n, SLO, FR-021, S17). S17 is marked UNVERIFIED (no match under `docs/designs/`)
- **Provenance tag**: status line and `## Terms` tags cite Change #8
- **Validation**: OK | OK | OK

### Change 9: Always read `.1` with the remaining budget; neutral exits do not decide
- **Status**: Applied
- **Source**: Variant B FR-5; Variant C FR-3
- **Target**: Base FR-1, FR-6; new AC
- **Before**: `.1` read only when the current slice held fewer than `min_cycle_lines` cycle lines; `window_complete` true on good line or threshold
- **After**: FR-1 reads `audit.jsonl` then `.1` with the rest of the one budget on every call; FR-6 "decided when the walk, after skipping neutral lines, reaches a good line or counts three bad lines"; AC-19 (current 3, 75, 75 plus `.1` ending 4, 5 gives count 3 and the alert); matrix row E28
- **Provenance tag**: FR-1 and FR-6 tags cite Change #9
- **Validation**: OK | OK | OK (a "`.1` when needed" phrase in the design-doc bullet of section 5 contradicted this and was fixed, see Contradiction Re-Scan)

### Change 10: Drop `cycle_id` de-duplication; keep open order as the race guard
- **Status**: Applied
- **Source**: debate R2-A row 13, N3; R2-B row 14; dissent R2-C N3
- **Target**: Base FR-3, AC-7, R-3
- **Before**: drop a `cycle` line whose `cycle_id` was already returned
- **After**: open order, size from open handle, one budget below `ROTATE_BYTES`; interim default no identity comparison; recommended `(st_dev, st_ino)` comparison pending OQ-D1; AC-7 replaced; R-3 rewritten
- **Provenance tag**: FR-3 tag cites Change #10
- **Validation**: OK | OK | OK

### Change 11: Default bad set is the literal 3 to 7; exits 1 and 2 neutral; one editable constant
- **Status**: Applied
- **Source**: Variant C FR-2 table; Variant B FR-7
- **Target**: Base FR-4 table rows 1 and 2, AC-5, R-4, OQ-2
- **Before**: exits 1 and 2 bad (+1)
- **After**: `ALERT_EXITS = frozenset({3, 4, 5, 6, 7})`; exit 1 neutral and unreachable in `audit.jsonl` (`cli.py:130-136` verified); exit 2 neutral by default, bad when 2 is added; AC-5 and OQ-2 rewritten, OQ-2 recommendation kept as "count recorded exit 2 as bad"
- **Provenance tag**: FR-4 tag cites Change #11
- **Validation**: OK | OK | OK

### Change 12: Unknown integer exits are ignored and diagnosed; pin every exit
- **Status**: Applied
- **Source**: Variant C FR-2; debate R2-B E1
- **Target**: Base FR-4 last row, AC-5, AC-13
- **Before**: "any other int" bad, fail loud
- **After**: neutral and counted in `unknown_exits`; AC-13 pins `{0, 1, 2, 3, 4, 5, 6, 7, 75}` including entry-kind exit 7 through `_cycle_reason` (`cycle.py:1421`, a method)
- **Provenance tag**: FR-4 and AC-13 tags cite Change #12
- **Validation**: OK | OK | OK

### Change 13: Dry-run cycles excluded in both directions
- **Status**: Applied
- **Source**: Variant B FR-6; Variant C FR-2
- **Target**: Base FR-4 last sentence, OQ-3; new AC
- **Before**: dry-run lines classified like live ones
- **After**: only `dry_run is False` lines classified; OQ-3 recommends exclusion matching the health stamp (design row 14, `issue-watcher.md:364` verified); AC-20
- **Provenance tag**: FR-4 sentence and AC-20 tags cite Change #13
- **Validation**: OK | OK | OK

### Change 14: Line eligibility and torn-line rules
- **Status**: Applied
- **Source**: Variant C FR-2, NFR-2.2, E18, E20; debate R2-A N1, N8; R2-B rows 4, 11
- **Target**: Base FR-2, AC-8
- **Before**: list of skipped line kinds, all counted
- **After**: eligibility (`kind == "cycle"`, `type(exit) is int`, `dry_run is False`); mid-file unparseable lines counted; unterminated final line skipped uncounted; look-behind rule; no inner-`{` search; over-budget line skipped unbuffered; AC-8 rewritten
- **Provenance tag**: FR-2 and AC-8 tags cite Change #14
- **Validation**: OK | OK | OK

### Change 15: Count capped at 3
- **Status**: Applied
- **Source**: Variant C FR-2
- **Target**: Base FR-5, FR-7 field list
- **Before**: `count` uncapped
- **After**: `count = min(run, 3)`, "3 means 3 or more"; FR-7 `count (int, 0..3)`
- **Provenance tag**: FR-5 and FR-7 tags cite Change #15
- **Validation**: OK | OK | OK

### Change 16: Closed tokens only in output; hostile-input rules
- **Status**: Applied
- **Source**: Variant C NFR-3.3, NFR-3.4, A15
- **Target**: Base NFR-7; new AC
- **Before**: NFR-7 only said typed scalars
- **After**: `last_bad_reason` only when a key of `audit.REASONS` (`audit.py:112`), else `unknown_reason`; no `eval`, shell or unbounded regex; AC-17
- **Provenance tag**: NFR-7 tag cites Change #16
- **Validation**: OK | OK | OK

### Change 17: Evidence code as a diagnostic; `alert` stays boolean
- **Status**: Applied
- **Source**: Variant C FR-4; debate R2-C on X-017
- **Target**: Base FR-7 field list, section 4 `CycleStreak`
- **Before**: only `window_complete`
- **After**: `evidence` with `complete`, `short`, `limited`, `missing`, `error`; `window_complete == (evidence == "complete")`; `alert` never null
- **Provenance tag**: FR-7 and sketch tags cite Change #17
- **Validation**: OK | OK | OK

### Change 18: Text output line
- **Status**: Applied
- **Source**: Base FR-7; Variant C C-030 stance
- **Target**: Base FR-7 text-form sentence
- **Before**: `bad cycles in a row: <count>` plus `(alert)`
- **After**: always printed, plus ` (alert)` and ` [evidence: <code>]` when not complete; mandatory because `_print_status` (`cli.py:152`) prints `healthy: yes` while exit can be 1
- **Provenance tag**: FR-7 tag cites Change #18
- **Validation**: OK | OK | OK

### Change 19: Exit precedence by call order; nothing escapes into exit 1
- **Status**: Applied
- **Source**: debate R2-B E5, E8; INV-005, INV-020
- **Target**: Base FR-7, NFR-4; new AC
- **Before**: no containment rule beyond `OSError`
- **After**: audit read after `_read_store_doc` (`cycle.py:1585` verified), so exit 6 wins; reader and reducers contain `RecursionError`, `UnicodeError`, `ValueError`, `OSError`; AC-18
- **Provenance tag**: FR-7 and NFR-4 tags cite Change #19
- **Validation**: OK | OK | OK

### Change 20: Unreadable audit log, interim default and exposure
- **Status**: Applied
- **Source**: Base FR-8 (majority); Variant C E23 (dissent)
- **Target**: Base FR-8, AC-12
- **Before**: `read_error` only; exit unchanged
- **After**: majority default kept, plus `evidence = "error"`, `FileNotFoundError` is `missing`; recommended exit 1 on a read error stated, pending OQ-D4; AC-12 extended
- **Provenance tag**: FR-8 and AC-12 tags cite Change #20
- **Validation**: OK | OK | OK

### Change 21: Premise section "What W8 adds"
- **Status**: Applied
- **Source**: Variant B section 1.1; debate R2-B row 8, R2-C N7
- **Target**: new section 1.1
- **Before**: section did not exist
- **After**: `HEALTH_AGE_S` (`cycle.py:45`) text; "`status` exits non-zero", never "the owner is alerted"
- **Provenance tag**: `<!-- Source: Variant B, Section 1.1 - merged per Change #21 (softened) -->`
- **Validation**: OK | OK | OK

### Change 22: Do-NOT-build list and order of work
- **Status**: Applied
- **Source**: Variant B section 4
- **Target**: new section 1.2
- **Before**: section did not exist
- **After**: seven do-not-build items; five-step order of work, each step leaving `uv run pytest tests/issue_watch/ -v` green
- **Provenance tag**: `<!-- Source: Variant B, Section 4 ("Do NOT build", "Order of work") - merged per Change #22 -->`
- **Validation**: OK | OK | OK

### Change 23: Split W15
- **Status**: Applied
- **Source**: Variant B section 1.2 rows W15
- **Target**: Base section 1 table
- **Before**: one W15 row
- **After**: two rows, "W15 part" (build now, same change) and "W15 full runbook rewrite" (needs live test, after S17). The Reason cell of the first row reads "the documentation changes of section 5" (the plan gave no reason text)
- **Provenance tag**: table tag cites Change #23 (one comment above the table; a comment inside a table breaks it)
- **Validation**: OK | OK | OK

### Change 24: Sink caveats and the wider meaning of exit 1
- **Status**: Applied
- **Source**: Variant C FR-5, R-7
- **Target**: Base FR-9, R-5
- **Before**: no caveats
- **After**: stopped-workspace caveat (`setup.md:557` verified), non-zero on every check while unhealthy, de-duplication belongs to the monitor; R-5 "exit 1 now means needs attention"
- **Provenance tag**: FR-9 tag cites Change #24
- **Validation**: OK | OK | OK

### Change 25: Full inventory of cycles the rule cannot see
- **Status**: Applied
- **Source**: Variant B FR-10; debate; INV-003, INV-023
- **Target**: Base R-1, section 5 runbook bullet
- **Before**: short stderr-only list
- **After**: five-item list plus the stamp-before-append ordering (`cycle.py:1395-1400` before `1454-1459`, verified) in R-1 and the section 5 sub-list
- **Provenance tag**: section 5 and risk-table tags cite Change #25
- **Validation**: OK | OK | OK

### Change 26: Extra stale-doc catches
- **Status**: Applied
- **Source**: Variant B D-1, D-2, D-5
- **Target**: Base section 5 (append)
- **Before**: seven bullets
- **After**: five more: `issue-watcher.md:127` (sentence verified), 10.3 (heading line 750), `setup.md:554` ("reads only the local store" verified), `status_report` docstring (`cycle.py:1578-1580` verified), runbook exit list (`setup.md:434`, verified in section 10)
- **Provenance tag**: `<!-- Source: Variant B, D-1, D-2, D-5 ... merged per Change #26 (X-021 corrected: line 554, not 548) -->`
- **Validation**: OK | OK | OK

### Change 27: Edge-case matrix
- **Status**: Applied
- **Source**: Variant C section 4, E1 to E26
- **Target**: new section 4a
- **Before**: section did not exist
- **After**: 28 rows (26 relabelled to the merged rules, plus E27 "3, 4, 5 then `not_enabled`" and E28 the neutral-flood row). E4 and E11 describe the same sequence (the plan rewrote E11 to "bad, bad, completed-good"); not a contradiction
- **Provenance tag**: `<!-- Source: Variant C, Section 4 (E1 to E26) - merged per Change #27, relabelled to the merged rules -->`
- **Validation**: OK | OK | OK (every row checked against FR-1 to FR-8)

### Change 28: Test plan and regression surface
- **Status**: Applied
- **Source**: Variant C section 7; base section 7; Variant B
- **Target**: Base section 7
- **Before**: two new reader/reducer test files plus `test_cycle_streak.py`
- **After**: new files only `test_audit_reader.py` and `test_shadow_acceptance.py`; reducer tests in `test_cycle.py`; E-rows as parametrized cases; FR-021 test (`test_cli.py:1140`) extended; lock-held test; age boundaries 899/900/900.9/901; pin test; regression list (893, 1079 not 1078, three exit-6 tests at 1104/1111/1120, 65-name pin); gates
- **Provenance tag**: section 7 tag cites Change #28
- **Validation**: OK | OK | OK

### Change 29: Owner-question and wording updates from the shared-assumption rows
- **Status**: Applied
- **Source**: Scoring Matrix rows A-004, A-010, A-011, A-013
- **Target**: Base FR-5, R-4, OQ-7, FR-10
- **Before**: none of the four sentences
- **After**: no-time-window sentence in FR-5; exits 4 and 5 repeat note in R-4; OQ-7 names how each trigger is observed; FR-10 quotes-or-links #814
- **Provenance tag**: FR-5, R-4, OQ-7, FR-10 tags cite Change #29
- **Validation**: OK | OK | OK

### Change 30: INV-001 (HIGH) level-triggered alert
- **Status**: Applied
- **Source**: invariant-probe.md INV-001; plan text
- **Target**: new FR-11, FR-12; AC-21; OQ-I1; section 5 runbook text
- **Before**: nothing on latching
- **After**: FR-11 (INV-001-R1), FR-12 (INV-001-R2), OQ-I1 with options (a) to (d) and recommended (b), AC-21 under the recommended answer; interim default (a)
- **Provenance tag**: `<!-- Source: Base (original, modified) - INV-001 (HIGH) requirement text per Change #30 -->`
- **Validation**: OK | OK | OK

### Change 31: INV-025 (HIGH) per-repository state under `run-all`
- **Status**: Applied
- **Source**: invariant-probe.md INV-025; plan text
- **Target**: new FR-13, FR-14; AC-22; OQ-I2; section 1 sentence; section 5 text
- **Before**: nothing on multiple `state_dir`s
- **After**: FR-13 (INV-025-R1) with the re-verified finding; FR-14 (INV-025-R2) with the confirmed file pattern `<config dir>/issue-watch.d/<name>.json` (`generate.py:199-211`), the sibling `<name>-approvers.txt` to exclude, default dir `~/.config/superclaude`; OQ-I2 with (a) to (c), recommended (a) now and (b) as its own issue
- **Provenance tag**: `<!-- Source: Base (original, modified) - INV-025 (HIGH) requirement text per Change #31 -->`
- **Validation**: OK | OK | OK

### Change 32: INV-019 (MEDIUM) exit 2 can mask a 3 or 4 failure
- **Status**: Applied
- **Source**: invariant-probe.md INV-019
- **Target**: new FR-15, FR-16; OQ-2; AC-23
- **Before**: nothing on masking
- **After**: FR-15 (INV-019-R1), FR-16 (INV-019-R2, step 1 of the order of work), OQ-2 folds the owner decision, recommended "count recorded exit 2 as bad"
- **Provenance tag**: `<!-- Source: Base (original, modified) - INV-019 (MEDIUM) requirement text per Change #32 -->`
- **Validation**: OK | OK | OK

### Change 33: INV-027 (MEDIUM) dispatcher-level non-runs
- **Status**: Applied
- **Source**: invariant-probe.md INV-027
- **Target**: new FR-17; R-1; AC-23; OQ-I3
- **Before**: nothing on dispatcher non-runs
- **After**: FR-17 lists them with `dispatch.py` lines (all verified) and `cli.py:414-423`; OQ-I3 recommended (a)
- **Provenance tag**: `<!-- Source: Base (original, modified) - INV-027 (MEDIUM) requirement text per Change #33 -->`
- **Validation**: OK | OK | OK

### Change 34: INV-008 and INV-022 (LOW)
- **Status**: Applied
- **Source**: invariant-probe.md INV-008, INV-022
- **Target**: new FR-18, FR-19; FR-2 sentence; OQ-I4
- **Before**: none
- **After**: FR-18 (`skipped_lines` never changes the exit), FR-19 (second one-liner form; `setup.md:551` verified), OQ-I4 recommended (a)
- **Provenance tag**: `<!-- Source: Base (original, modified) - INV-008 and INV-022 (LOW) requirement text per Change #34 -->`
- **Validation**: OK | OK | OK

### Change 35: Dissent points as OQ-D1 to OQ-D5
- **Status**: Applied
- **Source**: `convergence.yaml` dissent_points (C-012, X-013, C-015, C-016, X-006)
- **Target**: Base section 9
- **Before**: OQ-1 to OQ-9 only
- **After**: section 9 split into 9.1 (base questions), 9.2 (OQ-I1 to OQ-I4), 9.3 (OQ-D1 to OQ-D5); each with competing options, interim default and recommended answer; the recommendation differing from the interim default is stated for OQ-D1, OQ-D2 and OQ-D4, with the one-line edit
- **Provenance tag**: `<!-- Source: Base (original, modified) - dissent points added per Change #35 ... -->`
- **Validation**: OK | OK | OK

## Items added by the executor to keep the document consistent (not plan changes)
1. "Status of this document" block (task brief) and a short Section-9 preface saying nothing is answered.
2. Numbering of the invariant gap fills as FR-11 to FR-19 and the new acceptance criteria as AC-17 to AC-23 (the plan names AC-17 and AC-18; the rest follow in order).
3. Default `cycle_streak` when `audit` is None now lists `unknown_exits: 0` and `evidence: "missing"`; both follow from Changes 12 and 17 (`window_complete` false implies `evidence != "complete"`).
4. The `AuditTail.exhausted` comment now says true means budget spent (evidence `limited`), false means all retained history read (`short`), so the two evidence codes can be told apart.
5. FR-2 keeps the base rule that a dropped first line of a slice is counted.
6. OQ-D1 (a) says "no budget is left for `.1`" instead of the plan's "`.1` is never opened", because FR-1 reads `.1` on every call.
7. Design 10.2 bullet in section 5: "`.1` when needed" changed to "`.1` with the remaining budget" (Change 9 made the old wording false).
8. NFR-7 notes that the evidence code is one of five closed values.
9. Headings "Status of this document" and "Terms" are level 2 to keep the heading hierarchy without a gap under the level-1 title.

## Open items (UNVERIFIED, written without a line number or marked)
- `S17` is not found under `docs/designs/`; marked UNVERIFIED in Terms.
- The #814 comment that defines the W6 wording was not read; FR-10 says it must be quoted or linked and marks it UNVERIFIED.
- `record.py:741` and `launch.py:76` (base citations) were not re-read by this pass.
- Plan Change 25 and the plan's header cite `cycle.py:1454-1459` and `1395-1400` as debate evidence; both ranges were re-read and match.

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One level-1 title; `## Status of this document`, `## Terms`, `## 1` to `## 9` and `## 4a` at level 2; `### 1.1`, `### 1.2`, `### 2.1`, `### 9.1`, `### 9.2`, `### 9.3` at level 3, each under a level-2 parent; no skipped level, no orphan subsection. The `#` lines inside the python block are code comments (2 code fences, balanced).
- Section ordering: PASS. Scope, requirements, NFRs, sketch, edge matrix, docs, ACs, tests, risks, open questions; open questions are the final section.
- Document flow: PASS. No HTML comment sits inside a table (three that did were moved above their tables). 54 provenance tags; header carries the three required comments.
- No model name (opus, sonnet, haiku) appears in the merged file (grep count 0).

### Internal References
- Total reference targets checked: 80 distinct (FR-1 to FR-19: 19; AC-1 to AC-23: 23; NFR-1 to NFR-7: 7; OQ-1 to OQ-9, OQ-I1 to OQ-I4, OQ-D1 to OQ-D5: 18; R-1 to R-7: 7; section references 1, 1.2, 4, 5, 7, 9: 6)
- Resolved: 80
- Broken: 0
- Not counted: design-document identifiers (FR-021, FR-21, FR-013, NFR-013) and runbook section numbers (section 10, 10.3, 12, 5.3), which point at other files and are defined in Terms or cited with the file.

### Contradiction Re-Scan
- New contradictions introduced: 2, both fixed during the merge
  1. Section 5 design-doc bullet "`.1` when needed" contradicted FR-1 (Change 9, `.1` read every call). Fixed to "`.1` with the remaining budget".
  2. OQ-D1 (a) "`.1` is never opened" (plan wording) contradicted FR-1 and NFR-3 ("at most two successful opens"). Reworded to "no budget is left for `.1`".
- Also checked and consistent: FR-4 table versus `ALERT_EXITS` and AC-5; `window_complete` versus `evidence`; FR-7 exit rule versus FR-8 interim default versus OQ-D3 and OQ-D4; W6 row versus section 1.2 order of work; E1 to E28 versus FR-1 to FR-8; OQ-2 recommendation versus the neutral default (stated as interim).

## Summary
- Total changes planned: 35
- Successfully applied: 35
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
