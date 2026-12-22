# Merge Execution Log

## Metadata

- Base: Variant A (the architect requirements specification, `blind/variant-A.md`)
- Plan: `refactor-plan.md` (25 planned changes, 11 rejected changes, auto-approved 2026-12-21T19:33:28Z)
- Executor: merge-executor agent
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/adversarial/adversarial/merged-output.md`
- Changes applied: 25 of 25 planned (20 as written, 5 with a stated adjustment)
- Status: success
- Timestamp: 2026-12-21T19:40:16Z (merge start, also in the output's provenance header)

Global adjustment, applies to every change: the plan says kept rows keep their REQ-A numbers and new rows start at REQ-A30. The launching agent's instruction asks for one scheme `MR-01` to `MR-23` with a trace column. The output uses `MR-nn`; the Trace column keeps every plan id (REQ-A01 to A09, A20 to A23, A30 to A38) and the source ids, so the plan's numbering is recoverable. Mapping: A01 to MR-01, A02 to MR-02, A03 to MR-03, A04 to MR-04, A05 to MR-05, A06 to MR-06, A07 to MR-07, A08 to MR-08 (LC4, LC8) and MR-09 (LC9), A09 to MR-10, A20 to MR-11, A21 to MR-12, A22 to MR-13 (pull requests) and MR-19 (inbox), A23 to MR-14, A30 to MR-15, A31 to MR-16, A32 to MR-17, A33 to MR-18, A34 to MR-19, A35 to MR-20, A36 to MR-21, A37 to MR-22, A38 to MR-23.

The validation marks of the template are written as PASS or FAIL in words.

## Changes Applied

### Change 1: Record the owner answers and drop the conditional branch
- **Status**: Applied, adjusted
- **Source**: owner-answers.md:3-21
- **Target**: Base section 1 scope bullets, section 2 headings, section 8 questions 1, 2, 3, 5, CONDITIONAL mentions in sections 5 to 7
- **Before**: Three scope bullets (CORE, CONDITIONAL-ON-DECISION-A, out of scope); two requirement tables; three owner decisions open.
- **After**: Two scope bullets (CORE includes the coordinator's 2026-12-21 items; 2026-12-03 additions point to section 9); one CORE table; new subsection 1.1 with the three quoted owner lines, the follow-up line, and the coordinator's 2026-12-21 report marked UNVERIFIED; no "CONDITIONAL" left.
- **Adjustment**: the base opening paragraph of section 1 ("It has never woken anyone ... today the watcher does not run at all") was dated "As of the accuracy check (before 2026-12-21)" and given one closing sentence pointing to 1.1. Without it the paragraph contradicted the reported first wake. The coordinator's seed-fix sentence (owner-answers.md:19) is attributed to the coordinator, not to the owner, because it is not among the quoted owner words.
- **Provenance tag**: `<!-- Source: Owner answers (owner-answers.md:3-21) - new subsection per Change 1 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 2: Coder issue 725 is an external dependency
- **Status**: Applied
- **Source**: owner-answers.md:20; INV-027
- **Target**: Base section 4 step 1; section 7 hand-installed line bullet
- **Before**: Step 1 planned the Coder template pull request #634 with `--module sweep`; boundary said "until Coder#634 lands".
- **After**: New subsection 1.2; step 1 is a dependency row with no action; boundary says "until Coder issue 725 ships"; the #634 versus 725 relation is open question 2.
- **Provenance tag**: `<!-- Source: Owner answers (owner-answers.md:20), invariant probe INV-027 - new subsection per Change 2 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 3: Fix the seeding block with a test
- **Status**: Applied, adjusted
- **Source**: final-resolutions.txt:8 (INV-026); Variant B REQ-B01 and section 5 negative cases; owner-answers.md:19, :27
- **Target**: Base REQ-A01, REQ-A02, design decision 1, invariant I2
- **Before**: REQ-A02 changed the seed rule only after D-1 and an owner ruling, using "unread on two observations at least HYSTERESIS_S apart".
- **After**: MR-02 with the INV-026 named predicate (settled and proved ended by a complete worker list; result stored unknown, never `cleaned`), the blockers kept, the fixture note (INV-014), and four proofs (host-shape engine test, negative-case test, dry seed, cron-origin `success` record). Design decision 1 rewritten; I2 rewritten.
- **Adjustment**: the plan names no file for the two new tests. `test_host_shape_seeds_through_run_tick` is placed in `tests/engine/test_quiet_tick.py` as Variant B's REQ-B01 says; `test_retired_exemption_preserves_blockers` is left without a file, as in the plan. The base sentence "the change stays in one place" was kept.
- **Provenance tag**: `<!-- Source: Variant B, Section 2, REQ-B01 and Section 5 negative cases; final resolution INV-026 - MR-02 replaces base REQ-A02 per Change 3 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 4: One scan scope; D-1 becomes an acceptance record
- **Status**: Applied
- **Source**: final-resolutions.txt:1 (INV-001); INV-005
- **Target**: Base REQ-A01, live step 2; new row
- **Before**: REQ-A01 was a gate run before any seed change, reading the newest `latest.json`.
- **After**: MR-01 is the D-1 record (cron-origin check, state folder named per INV-002 from Change 23, baseline ids absent from `latest.json`, reported to the owner, never resets state, not a gate). New MR-15: `--root` ticks drop the Orca identity. Step 2 says "not a gate".
- **Provenance tag**: `<!-- Source: Base (original, modified) - MR-01 (REQ-A01 rewritten as acceptance record D-1 per Change 4) -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 5: NR-1 grace period for "could not determine" rows
- **Status**: Applied, adjusted
- **Source**: coordinator-notes.md:7-15; final-resolutions.txt:10
- **Target**: Section 2 new row; section 7 invariants and boundaries
- **Before**: No requirement; every new row woke at once.
- **After**: MR-16 with scope, wake-worthy set, held set, 600 s observation-time grace, stuck row, persistence and five named tests; I6; grace-period boundary; stated risk for short workers.
- **Adjustment**: the plan puts the whole text in one row. The row holds the summary and proof; the detail list sits directly under the table as "Detail for MR-16" (a bold paragraph, not a new heading), so the table stays readable. No content was dropped.
- **Provenance tag**: `<!-- Source: Coordinator note (coordinator-notes.md:7-15) and final resolution NR-1 - merged per Change 5 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 6: Bound every wire argument, urgent changes first
- **Status**: Applied
- **Source**: final-resolutions.txt:2 (INV-016)
- **Target**: Section 2 new row; section 7 boundaries
- **Before**: [Requirement did not exist]
- **After**: MR-17 (save full event first, 32 KiB per argument, urgent first, at most 50 changes, omission counts, same limits on retries; argv shape unchanged); boundary line 32 KiB, 50 changes, 20 body lines.
- **Provenance tag**: `<!-- Source: Final resolutions ... - new rows MR-15 to MR-22 per Changes 4 to 12 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 7: Pull-request or inbox read failure never blocks the first seed
- **Status**: Applied
- **Source**: final-resolutions.txt:3 (INV-020)
- **Target**: Section 2 new row; section 7 risks
- **Before**: [Requirement did not exist]
- **After**: MR-18 with per-source initialized marker and two named tests; stated risk for an item that appears while its source is down.
- **Provenance tag**: as Change 6
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 8: Inbox source add-only, non-consuming, own wakes excluded, else blocked
- **Status**: Applied, adjusted
- **Source**: final-resolutions.txt:4 (INV-021); Variant B design decision 4 and REQ-C02; Variant C REQ-C11
- **Target**: Base REQ-A22 inbox half; new row; open questions
- **Before**: REQ-A22 inbox read with `--peek` as a conditional source.
- **After**: MR-19 (add-only, `coord-watch` and `ask-relay` excluded with B's self-wake reason, non-consuming read in a checked boundary, recorded blocked if no such read, `check --wait` as fallback); open question 1; section 7 bullet now says "only a non-consuming read".
- **Adjustment**: the base per-source proof "a test that a peek never marks a message read" is kept as "a test that the read never marks a message read", since the plan drops `--peek` as the named form.
- **Provenance tag**: `<!-- Source: Base REQ-A20 to REQ-A23 (formerly conditional) - moved to CORE ... 8 (MR-19) -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 9: Self-fault notice after three `not_seeded` ticks
- **Status**: Applied
- **Source**: final-resolutions.txt:5 (INV-022)
- **Target**: Section 2 new row; invariant I1
- **Before**: [Requirement did not exist]; I1 had one clause.
- **After**: MR-20 (one notice per episode, saved outside `watch.json`, retried across restarts, same send template); I1 gains the `not_seeded` clause. Design decision 4's rejected list gains "or fault notices", taken from the plan's rejected row C-010.
- **Provenance tag**: as Change 6
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 10: The live line runs the watcher only
- **Status**: Applied
- **Source**: final-resolutions.txt:6 (INV-023); Variant C section 4 step 4
- **Target**: Base live step 4; new row; section 6 runbook row
- **Before**: Step 4 lifted `--module sweep` entirely after `go wake`.
- **After**: MR-21; step 4 reads the installed line and requires `--module coord_watch`; runbook row says the stage-two form carries `--module coord_watch`, pinned by `tests/engine/test_runbook.py`.
- **Provenance tag**: as Change 6 and the section 4 tag
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 11: Reboot gap accepted; LC9 includes the module selection
- **Status**: Applied
- **Source**: final-resolutions.txt:7 (INV-024); Variant C section 4 step 7
- **Target**: Base REQ-A08, live step 8, section 7
- **Before**: REQ-A08 put LC4, LC8 and LC9 in one pull request; LC9 passed if the line was present.
- **After**: MR-08 (LC4, LC8) and MR-09 (LC9 at the next restart, `--module coord_watch` required, sweep-only fails); step 8 updated; "Accepted risks" list with INV-024.
- **Provenance tag**: `<!-- Source: Final resolution INV-024 (ACCEPT-RISK) - accepted-risk list added per Change 11 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 12: Start-up health read by the coordinator
- **Status**: Applied
- **Source**: final-resolutions.txt:9 (INV-028)
- **Target**: Section 2 new row; section 6 WC-16 row
- **Before**: [Requirement did not exist]
- **After**: MR-22 with two named tests and a contract-text check; WC-16 row and test row name the reader; residual risk of a cron stop between reads in section 7.
- **Provenance tag**: as Change 6
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 13: Open pull requests through a separately checked runner
- **Status**: Applied
- **Source**: Variant C REQ-C10, REQ-C11, design decision 4; X-009
- **Target**: Base REQ-A22 pull-request half; design decision 3
- **Before**: REQ-A22 put pull requests and inbox in one conditional row sharing the allowlist shape.
- **After**: MR-13 (own source file and command tuple, separately checked runner, bounded paging with deadline, failures mean unknown coverage, no write rights, three proofs); design decision 3 gains the X-009 sentence.
- **Provenance tag**: `<!-- Source: Variant C, Section 2, REQ-C10 and REQ-C11 - merged into MR-13 per Change 13 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 14: B's cause chain RC1 to RC7
- **Status**: Applied, adjusted
- **Source**: Variant B section 1.1 and 1.2 (RC1 to RC7, consequence paragraph, other contradictions)
- **Target**: Base section 1 bold paragraphs
- **Before**: Two bold paragraphs (why `not_seeded`; does a quiet tick refresh the stamp).
- **After**: Subsections 1.3 (RC1 to RC6) and 1.4 (RC7, the "Since 2026-12-21" line, consequence for liveness reporting, other contradictions); paths in `src/superclaude/...` form; A's bridge sentences on `finished_at`, the killed attempt and the status gap kept and pointed at MR-11 and MR-23.
- **Adjustment**: (1) the plan does not name headings for the inserted text; B's own two subsection titles were used as 1.3 and 1.4 (H3, no level gap). (2) Code lines were re-read before carrying them: `sweep/module.py:336-343` is cited as `:337-343` (the reason block starts at 337); `engine/cli.py:174-179` as `:173-179`. (3) RC4's "Today's boot-written line" became "At the accuracy check the boot-written line", and RC5 took A's sentence that PR 1563 is necessary but does not touch the seed rule. (4) B's sentence on the seed brief's lead was left out, because the seed brief is not an input of this merge. (5) The A sentence "the gap is that `engine status` reports only completeness" was corrected to "the text view prints health, `status` and `reason_code` but not when the last attempt finished", after reading `engine/cli.py:187-199`.
- **Provenance tag**: `<!-- Source: Variant B, Section 1.1, RC1 to RC6 - merged per Change 14 ... -->` and the 1.4 tags
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 15: Regression pins for built delivery; never reset durable state
- **Status**: Applied
- **Source**: Variant C REQ-C03 to C06 and section 7
- **Target**: Section 5; section 7 invariants
- **Before**: [No pins listed]
- **After**: Section 5 "Regression pins" bullet; I7.
- **Provenance tag**: in the section 5 and invariant tags
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 16: Correct stale runbook and guide sentences
- **Status**: Applied
- **Source**: Variant B section 6 and REQ-B06
- **Target**: Base section 6 runbook row, REQ-A07, bootstrap boundary bullet
- **Before**: Runbook row did not touch `:96` or `:100`; REQ-A07 had only an `rg` check; boundary said which bootstrap behaviour holds is UNVERIFIED.
- **After**: Runbook row removes the `:96` bootstrap sentence and replaces `:100` text (UNVERIFIED for the host); MR-07 adds the `tests/engine/test_runbook.py` assertion; boundary says a first seed sends nothing and step 0 checks issue 989.
- **Provenance tag**: in the section 6 and section 7 tags
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 17: REQ-1347003 met by a real WC-16 correction
- **Status**: Applied
- **Source**: Variants A, B, C section 6
- **Target**: Base section 6 paragraph "The REQ-1347003 same-pull-request tension"
- **Before**: Three options; recommended the contract correction in the LC4 and LC8 pull request.
- **After**: The LC4 and LC8 pull request carries MR-06, MR-12 and MR-22; no cosmetic re-landing; issue restatement needs the owner's go; open question 3 kept.
- **Provenance tag**: `<!-- Source: Base (original, modified) - paragraph rewritten per Change 17 ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 18: Liveness as a derived view; one row per project
- **Status**: Applied
- **Source**: Variant A REQ-A20 and design decision 2; Variant B REQ-C04; final resolution INV-028
- **Target**: Base REQ-A20, design decision 2; new row
- **Before**: REQ-A20 conditional; design decision 2 rejected a liveness file.
- **After**: MR-11 (CORE, text view adds attempt times, no new writer, no heartbeat); MR-23 (`engine status --workspace` rows, zero projects is a fault, marker deferred); design decision 2 rewritten; open question 5 on saving the view as a file.
- **Provenance tag**: `<!-- Source: Base (original, modified) - design decision 2 rewritten per Change 18 ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 19: No-change printing rule with escalations kept visible
- **Status**: Applied
- **Source**: Variant A REQ-A21; Variant C REQ-C12
- **Target**: Base REQ-A21; section 6 WC-16 row
- **Before**: "prints nothing in chat and ends its turn" (conditional).
- **After**: MR-12 with receipt and acknowledgement kept, fault notices and start-up health problems visible, newly unanswered questions visible, unchanged ones not repeated; live no-change chat check.
- **Provenance tag**: in the section 2 and section 6 tags
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 20: "Watch open questions" keeps the one change-only decision display
- **Status**: Applied
- **Source**: Variant A REQ-A23; Variant C REQ-C10
- **Target**: Base REQ-A23; base open question 5
- **Before**: Undoing the mute "needs its own owner ruling"; open question 5.
- **After**: MR-14 names the three ways open questions are watched; no unmuting, no second relay; base question 5 removed.
- **Provenance tag**: in the section 2 tag
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 21: Live-step table updated for the owner answers
- **Status**: Applied
- **Source**: Variant A section 4; owner-answers.md:15-21, :28; INV-009; INV-023
- **Target**: Base section 4 table and intro
- **Before**: Steps 0 to 8 as future steps with gates (b) and (c) open.
- **After**: Intro states REPORTED DONE steps need only a verification record; step 0 also checks 989, 1443, 1563 and the module set; steps 4, 6, 7 marked REPORTED DONE with records; step 7 checks I5 against recorded times; X-006 sentence kept. Five columns kept. Design decision 6 gained one sentence naming the 2026-12-21 `--root` line as the interim form, so it does not contradict step 4.
- **Provenance tag**: `<!-- Source: Base (original, modified) - section 4 table restructured per Change 21 ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 22: Test and verification plan
- **Status**: Applied
- **Source**: Variant A section 5; Variant B section 5; Variant C section 5
- **Target**: Base section 5
- **Before**: Three suites in order, conditional fourth; new tests for A02, A03, A05, A20, A22.
- **After**: Four suites in order (sweep now CORE); new tests listed by MR id; fail-before rule; live records list; no-real-send rule kept.
- **Provenance tag**: `<!-- Source: Base (original, modified) - bullets replaced per Change 22 ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 23: Twelve MEDIUM probe findings recorded
- **Status**: Applied
- **Source**: invariant-probe.md:8-33
- **Target**: Section 7
- **Before**: [Table did not exist]
- **After**: Table of 12 findings (INV-002, 004, 005, 007, 008, 009, 011, 013, 017, 018, 019, 027) with handling.
- **Provenance tag**: `<!-- Source: Invariant probe (invariant-probe.md:8-33) - table appended per Change 23 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 24: Open questions rewritten
- **Status**: Applied
- **Source**: Variant A section 8; debate
- **Target**: Base section 8
- **Before**: Seven questions, four of them owner decisions now answered.
- **After**: Seven new questions (inbox read, #634 versus 725, PR 1358 credit, other projects on a workspace line, liveness file, host build, follow-up mapping); a line that decisions (a) to (c) are not reopened.
- **Provenance tag**: `<!-- Source: Base (original, modified) - list replaced per Change 24 ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 25: Scope to confirm (2026-12-03 additions)
- **Status**: Applied
- **Source**: owner-answers.md:10; Variants A, B, C
- **Target**: New section 9; base scope bullet
- **Before**: [Section did not exist]; scope bullet said "out of scope in both branches".
- **After**: Section 9 quotes the relayed follow-up words, says the mapping of items 5, 6, 7 is not known, lists the four additions as the optional last phase, writes no rows or tests for them. The mapping was not guessed.
- **Provenance tag**: `<!-- Source: Owner answers (owner-answers.md:10); Variants A, B, C ... - new section per Change 25 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Rejected changes (not applied, as the plan says)
All 11 rows of the plan's "Changes NOT Being Made" table, and B's REQ-B02 cause list, were left out. Spot check: no separate liveness file (design decision 2), no two-observation seed rule (design decision 1), no second send template (design decision 4), no decision unmuting (MR-14), REQ-1347004 kept (MR-10), every row has an acceptance proof, inbox in scope (MR-19), no count-only cap (MR-17), no live re-seed proof (MR-02).

## Post-Merge Validation

All checks below were run with `grep` on the merged file (`$F` = the merged-output.md path above); outputs are quoted as printed.

### Structural Integrity
- Heading hierarchy: PASS. `grep -oE '^#+' "$F" | awk '{print length($0)}'` printed `1 2 3 3 3 3 2 3 2 2 2 2 2 2 2`: one H1 first, every H3 sits under an H2, no level skipped. `grep -n '^#' "$F"` lists sections 1 to 9 in order, with 1.1 to 1.4 under section 1 and "CORE" under section 2.
- Section ordering: PASS. Sections 1 to 8 keep the base order; section 9 is the one section the plan adds (Change 25).
- Document flow: PASS. Header provenance comment on line 1 (`<!-- Provenance: produced by the adversarial pipeline; Base: Variant A; merge date: 2026-12-21T19:40:16Z -->`); 35 `<!-- Source: ... -->` tags (`grep -c '<!-- Source:'` printed `35`); no TODO left (`grep -nE 'TODO|CONDITIONAL|...'` printed nothing).

### Internal References
- Requirement ids: `grep -oE '^\| MR-[0-9]+ \|' "$F" | sort | uniq -c` printed a count of 1 for each of MR-01 to MR-23. `grep -oE 'MR-[0-9]+' "$F" | sort -u` printed exactly MR-01 to MR-23. 23 defined, 23 referenced, 0 undefined, 0 defined twice.
- Section references: `grep -oiE 'section [0-9]+(\.[0-9]+)?'` printed only sections 1, 1.1, 1.2, 2, 4, 5, 6, 7, 8, 9 (all exist); the capitalized "Section 1.1, 1.2, 2, 5, 6, 7" hits are inside provenance comments and name variant sections.
- Open questions referenced: 1, 2, 3, 5 (all exist in section 8). Steps referenced: 0, 1, 2, 4, 7, 8 (all exist in section 4). Invariants referenced: I1 to I7 (all defined).
- Base REQ-A ids outside the Trace column and provenance comments: `grep -nE 'REQ-A[0-9]+' "$F" | grep -vE '^\S*\| MR-|<!--'` printed nothing.
- Total references checked: 23 requirement ids, 10 section numbers, 4 open questions, 6 steps, 7 invariants. Resolved: all. Broken: 0.

### Contradiction Re-Scan
- New contradictions introduced: 0.
- Seed fix timing: `grep -nE 'ruling|wait(s|ing) for'` printed two lines: MR-23 ("waits for a stored field", about a display marker, not the seed fix) and design decision 1, where waiting for a ruling is a rejected option. No text says the seed fix waits for a ruling.
- Watcher on versus a step that switches it on: `grep -niE 'switch(ed|es)? ... on|turn ... on|lift'` printed only the 1.1 table line ("The watcher is switched on"). Step 4 is a REPORTED DONE verification record, and `go wake` no longer appears. The base opening paragraph of section 1 was dated (Change 1 adjustment) and design decision 6 names the `--root` line as interim (Change 21 note); without those two edits the merged text contradicted section 1.1.
- REQ-1347004: `grep -n 'REQ-1347004'` printed one line, MR-10 "stays met". No other text gives it a different status.
- I5 against the reported order: step 7 checks I5 against recorded times and says so plainly if retirement came first; consistent with the accepted risk INV-024.
- Model names: `grep -niE 'opus|sonnet|haiku|gpt|gemini|\bclaude\b' "$F" || echo none` printed `none`.

## Summary
- Total changes planned: 25
- Successfully applied: 25 (20 as written; 5 with a stated adjustment: Changes 1, 3, 5, 8, 14)
- Failed: 0
- Skipped: 0
- Rejected changes left out as planned: 11 (plus B's REQ-B02 note)
- Global adjustment: `MR-nn` ids with a Trace column instead of the plan's kept REQ-A numbers, on the launching agent's instruction
- Post-merge validation: PASS
