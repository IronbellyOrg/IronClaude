# Merge Execution Log

## Metadata
- Base: Variant 1 (opus:architect)
- Executor: merge-executor agent
- Changes applied: 24 of 24 planned
- Status: success
- Timestamp: 2026-12-01
- Merged file: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/adversarial/merged-output.md
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/adversarial/refactor-plan.md
- Method: base copied with `cp`, then one Edit per change in plan order; "Changes NOT Being Made" were not applied. Header (three comments, neutral title and intro, final Evidence section 11) is scaffolding, not a planned change.

## Changes Applied

### Change 1: Fixes/Refs sentence (forced-round wording, as a `submit` step)
- **Status**: Applied
- **Source**: Forced round L1 advocate 1 "Proposed final wording" (Fixes/Refs)
- **Target**: Base, Section 5.2a
- **Before**: Two blocks `issueline` and `issuelinerefs` plus a `--scope partial` flag
- **After**: One fenced sentence (byte for byte from the plan), no new blocks, no flag; notes on the nine words, default branch `integration`, advisory nature
- **Provenance tag**: `<!-- Source: incorporated from the forced-round wording of advocate 1 (Fixes/Refs), replacing base section 5.2a, per Change #1 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none (section 4 block list and risk rows that named the two blocks were updated in Changes 22 and 23)

### Change 2: Secrets sentence, two copies
- **Status**: Applied
- **Source**: Forced round L1 advocate 1 (Secrets) minus "or command"; round 2 advocates 1 and 3
- **Target**: Base, Section 5.1
- **Before**: One line, three copies (prompt, brief head, contract), prefix list of six
- **After**: Plan's final text, two copies (prompt `common`, contract section 5), no `test_brief.py` edit
- **Provenance tag**: `<!-- Source: incorporated from the forced-round wording of advocate 1 (Secrets) minus "or command", replacing base section 5.1, per Change #2 -->`
- **Validation**: OK | OK | none

### Change 3: Gate step with `blocked`
- **Status**: Applied
- **Source**: Forced round L1 advocate 1 (Gate); round 2 N5
- **Target**: Base, Section 5.2 step 2
- **Before**: Gate step with only outcome `failed`
- **After**: Plan's text: saved output on the `artifacts:` line, outcome `failed` and outcome `blocked`
- **Provenance tag**: `<!-- Source: base modified, per Change #4 ... step 2 text per Change #3 -->`
- **Validation**: OK | OK | none

### Change 4: Submit step list rewritten as six steps
- **Status**: Applied
- **Source**: Variant 2 round 2 N1 (ordered list, gate before the commit)
- **Target**: Base, Section 5.2
- **Before**: Five steps, gate at step 2, commit at 3, push at 4, PR at 5
- **After**: Six steps: check, gate, Fixes/Refs, commit, push with force clause, `/sc:pr-submit`; step 1 byte-identical
- **Provenance tag**: `<!-- Source: base modified, per Change #4 (six steps ...) -->`
- **Validation**: OK | OK | none

### Change 5: INV-007 classification edits
- **Status**: Applied
- **Source**: invariant-probe.md INV-007; fact F-D
- **Target**: Base, new Section 8.1 "Existing tests that change"
- **Before**: Section 8 never listed `test_worker_contract.py`
- **After**: Five numbered edits to `WRITE_VERB_CLASSIFICATION` plus the verification command
- **Provenance tag**: `<!-- Source: new content, from the invariant probe INV-007, per Change #5 -->`
- **Validation**: OK (### under ##) | OK | none

### Change 6: INV-002 round override sentence
- **Status**: Applied
- **Source**: invariant-probe.md INV-002
- **Target**: Base, Section 6
- **Before**: Round block did not address the step 1 guard
- **After**: Override sentence added to the block text, and a paragraph "Round 2 and the step 1 guard (INV-002)" with the UNVERIFIED branch-reuse mark kept
- **Provenance tag**: `<!-- Source: new content, from the invariant probe INV-002, per Change #6 -->`
- **Validation**: OK | OK | none

### Change 7: Round block redesigned (two flags, no cap, `<ROUND>` and `<PRS>`)
- **Status**: Applied
- **Source**: Base section 6 restructured; round 2 advocates 1 to 3; M1 not adopted (recorded in the text)
- **Target**: Base, Section 6
- **Before**: `<K>` of at most 4, sorted priors, `ROUND_MAX = 4`
- **After**: Block text from the plan, given order kept, no ceiling, hostile-input list, conditionality on R2
- **Provenance tag**: `<!-- Source: base modified, per Change #7 ... -->`
- **Validation**: OK | OK | none

### Change 8: INV-001 distinct round file
- **Status**: Applied
- **Source**: invariant-probe.md INV-001; facts F-A, F-B
- **Target**: Base, Section 6 (new paragraph)
- **Before**: No mechanism for rendering past `kept`
- **After**: Paragraph "Where a round-2 prompt is written (INV-001)" with `--out .dev/issues/<N>/launch-prompt-round-<ROUND>.md`, rejected alternatives, UNVERIFIED items left to #799
- **Provenance tag**: `<!-- Source: new content, from the invariant probe INV-001, per Change #8 -->`
- **Validation**: OK | OK | none
- **Note**: the edit used the base "Cap" paragraph as its anchor, so that paragraph was consumed here; Change 9 then added its replacement text.

### Change 9: INV-008 round index defined, cap left to #799
- **Status**: Applied
- **Source**: invariant-probe.md INV-008; round 2 advocate 1 N4
- **Target**: Base, Section 6 "Cap" paragraph (replaced)
- **Before**: "at most 4" and `ROUND_MAX = 4`, pinned by T14
- **After**: Paragraph "Round index and cap (INV-008)": K is the round index, no printed cap, #799's loop refuses a round above `HANDBACK_MAX + 1`
- **Provenance tag**: `<!-- Source: new content, from the invariant probe INV-008 (replaces the base Cap paragraph), per Change #9 -->`
- **Validation**: OK | OK | none

### Change 10: INV-012 and INV-013 token-holder guards
- **Status**: Applied
- **Source**: invariant-probe.md INV-012, INV-013; facts F-E, F-F
- **Target**: Base, Section 8 closing paragraph (replaced)
- **Before**: Claim that T6 and `test_pr4` together check the round block (wrong)
- **After**: Three numbered guards (`LAUNCH_BLOCKS` gains `round`, `test_st8` token holders, `test_r23`), with `test_pr4` limits stated; T13 named as the round check
- **Provenance tag**: `<!-- Source: new content, from the invariant probe INV-012 and INV-013, per Change #10 ... -->`
- **Validation**: OK | OK | none

### Change 11: INV-016 routes and ruling R8
- **Status**: Applied
- **Source**: invariant-probe.md INV-016; fact F-H
- **Target**: Base, Section 4 (append), Section 9 (first risk row), Section 10 (R8)
- **Before**: No statement of which route the sentences reach
- **After**: Paragraph "Which routes the sentences reach (INV-016)" with routes (a) to (d), UNVERIFIED mark kept, default stated; first risk row; R8 in the rulings table
- **Provenance tag**: `<!-- Source: new content, from the invariant probe INV-016, per Change #11 -->`
- **Validation**: OK | OK | none

### Change 12: INV-004 docs-only gate friction
- **Status**: Applied
- **Source**: invariant-probe.md INV-004
- **Target**: Base, Section 9 (risk row) and Section 10 (ruling)
- **Before**: Not covered
- **After**: Risk row with no-exemption decision; ruling number is R11 (the plan's Change 12 text says R9, the plan's Change 21 table gives R11 and R9 to the round-file mechanism; the final table was followed)
- **Provenance tag**: covered by the risk-table comment listing Changes #11, #12, #13, #16, #22
- **Validation**: OK | OK | none

### Change 13: INV-015 and INV-010 later closing paths
- **Status**: Applied
- **Source**: invariant-probe.md INV-015, INV-010; diff-analysis A-004, A-005
- **Target**: Base, Section 9 (risk row)
- **Before**: Not covered
- **After**: One risk row naming fix commits, `--title`, post-creation body edits, a second `Fixes` line, squash merge; UNVERIFIED mark kept
- **Provenance tag**: covered by the risk-table comment
- **Validation**: OK | OK | none

### Change 14: Wrong citations corrected
- **Status**: Applied
- **Source**: diff-analysis X-011, X-012, X-013
- **Target**: Base, Sections 3, 5 intro, 8 closing paragraph, 10 R7
- **Before**: `findings.md:56`; claim that `test_pr4` checks the round block; "closed slots only"; UNVERIFIED SKILL.md location
- **After**: `.dev/issuecleanup/b/3/790/findings.md:58` (in R7); wrong claim replaced (Change 10 text); slots sentence rewritten; SKILL.md location set to line 92 (Wave 8); `<K>` rename done in Change 7; item 6 (kept citations) needs no edit
- **Provenance tag**: `<!-- Source: base modified, per Change #14 item 3 ... -->` and inline edits
- **Validation**: OK | OK | none
- **Note**: base section 1 had no "Round block" text with `findings.md:56`, and section 3 rows S04-F22 held no such cite; the only base occurrence was in R7, which was edited.

### Change 15: Brief-head copy and brief tests removed
- **Status**: Applied
- **Source**: round 2 advocates 1 and 3; diff-analysis A-009, X-005, X-006
- **Target**: Base, Sections 1, 3, 4, 5 (new 5.5), 9, and the old T16 to T18
- **Before**: Three `Secrets:` copies, brief tests T16 to T18
- **After**: New section 5.5 "Brief head (no change in C9)"; Sections 1, 3, 4 and the drift risk row say two copies; new T18 keeps the brief unchanged
- **Provenance tag**: `<!-- Source: new content, per Change #15 ... -->`
- **Validation**: OK | OK | none

### Change 16: Not run is never a pass, evidence limits, release note
- **Status**: Applied
- **Source**: Variant 3 sections 2, 4, 5, 8; diff-analysis U-011, U-014, C-024
- **Target**: Base, Section 9 (rows) and Section 8 intro
- **Before**: Not covered
- **After**: Four risk rows (exit-zero reading note, evidence limit, kept-prompt release note, secrets in saved gate output) and one added sentence in the section 8 intro
- **Provenance tag**: covered by the risk-table comment
- **Validation**: OK | OK | none

### Change 17: `brief.build` reachability as integration gap
- **Status**: Applied
- **Source**: Variant 3 section 5; diff-analysis S-004, C-021
- **Target**: Base, Section 3 Reachability row
- **Before**: One short row
- **After**: Row names the Python API route, no production caller, and labels an observed dispatch an integration gap; `WORKER-CONTRACT.md:315-317` marked UNVERIFIED
- **Provenance tag**: `<!-- Source: scope table ... Reachability row is incorporated from variant 3 section 5 ..., per Change #17 -->` (placed after the table so the table stays valid)
- **Validation**: OK | OK | none
- **Note**: the plan's "section 10 R3 (append)" has no separate text; R3 in the final table points to the Reachability row.

### Change 18: Audit design additions
- **Status**: Applied
- **Source**: Variant 2 section 7 (U-008); Variant 3 section 7 (U-013)
- **Target**: Base, Section 7
- **Before**: Closeout wave 2 (a) design only
- **After**: Pre-merge option at `/sc:pr-submit` and four acceptance cases added after the design
- **Provenance tag**: `<!-- Source: incorporated from variant 2 section 7 ... and variant 3 section 7 ..., per Change #18 -->`
- **Validation**: OK | OK | none

### Change 19: Skill sentence gets a test
- **Status**: Applied
- **Source**: Variant 3 test `test_skill_states_no_script_checks_scope`
- **Target**: Base, Section 5.3
- **Before**: Sentence pointed at the `issueline` block, location UNVERIFIED
- **After**: Plan's sentence ("... by step 3 of the `submit` block in `templates/launch-prompt.md`."), Wave 8 paragraph line 92, test T17
- **Provenance tag**: `<!-- Source: incorporated from variant 3 (test of the skill sentence), base modified, per Change #19 -->`
- **Validation**: OK | OK | none

### Change 20: Test list rewritten and renumbered
- **Status**: Applied
- **Source**: Base T1 to T18; Variant 2 hygiene grep; Variant 3 real entry point
- **Target**: Base, Section 8
- **Before**: T1 to T18 including `--scope`, cap and brief tests
- **After**: Plan's table T1 to T18 (anchor order, byte-exact Fixes/Refs, gate, force-push, secrets equality, round tests, T13 token test, T14 kept-prompt, T17 skill, T18 brief unchanged); independent expected strings; hygiene grep
- **Provenance tag**: `<!-- Source: test table: base modified and renumbered per Change #20 ... -->`
- **Validation**: OK | OK | none

### Change 21: Owner rulings table replaced
- **Status**: Applied
- **Source**: Base section 10; Variants 2 and 3 on blocking rulings
- **Target**: Base, Section 10
- **Before**: R1 to R7 with defaults that built on assumptions
- **After**: Plan's R1 to R11 table, R2 and R7 blocking, R5 withdrawn, answered in chat only
- **Provenance tag**: `<!-- Source: rulings table replaced per Change #21 ... -->`
- **Validation**: OK | OK | none

### Change 22: Risk table replaced
- **Status**: Applied
- **Source**: Base section 9; Changes 11, 12, 13, 16
- **Target**: Base, Section 9
- **Before**: V1 rows incl. cap row and `--scope` row
- **After**: Kept rows (edited to drop `--scope` and the one-block wording), cap row and `--scope` row deleted, rows added for route gap, docs-only, later paths, `already_launched`, classification file, `<K>` collision, evidence limit, release note, saved output
- **Provenance tag**: `<!-- Source: risk table: base rows kept and modified, rows added per Changes #11, #12, #13, #16 and #22 ... -->`
- **Validation**: OK | OK | none

### Change 23: Decision and scope tables updated
- **Status**: Applied
- **Source**: Base sections 1, 3; Changes 1 to 17
- **Target**: Base, Section 1 row, Section 3 rows (S04-F28, S04-F26, S02-F27, S04-F24, Reachability), Section 4 block order and row (7)
- **Before**: Rows described issue-line blocks, brief copy, a cap-bearing renderer
- **After**: Rows say step 3 of `submit`, `common` plus contract, `blocked` outcome, renderer only if R2, no cap, no `--scope`; section 4 order list drops the issue-line block (now six items) and row (7) points at step 5
- **Provenance tag**: `<!-- Source: scope table ... per Changes #14, #15, #17 and #23 -->`, section 4 comment
- **Validation**: OK | OK | none

### Change 24: Ground truth extended with F-A to F-H
- **Status**: Applied
- **Source**: Plan's re-read facts
- **Target**: Base, Section 2 (append)
- **Before**: 12 bullets
- **After**: Eight labelled facts F-A to F-H with file and line, plus the hand-offs to #799
- **Provenance tag**: `<!-- Source: new content, facts F-A to F-H re-read on 2026-12-01 for the refactoring plan, per Change #24 -->`
- **Validation**: OK | OK | none

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: OK. One `#`, sections `##` 1 to 11, one `###` (8.1) under `##` 8; no gaps.
- Section ordering: OK. Sections 1 to 10 keep the base order; the new section 11 "Evidence" is last.
- Document flow: OK. Sub-paragraphs 5.1 to 5.5 are bold paragraphs in section 5; HTML comments sit outside table bodies.
- Banned content scan: no em dash, no en dash; no "Variant 1/2/3" label in the body. The word "variant" appears only in the header comment and in provenance comments (allowed by the merge instructions).

### Internal References (counted by grep over the merged file)
- Total references: 145 (section refs 56, T-n 38, R-n 37, F-x 14)
- Resolved: 145
- Broken: 0
- Defined targets: sections 2, 3, 4, 5, 5.1, 5.2, 5.2a, 5.3, 5.4, 5.5, 6, 7, 8, 8.1, 9, 10, 11; T1 to T18; R1 to R11; F-A to F-H.
- Counts are occurrence counts; sentence-end fragments such as "section 5." are counted and resolve to the section named before the full stop.

### Contradiction Re-Scan
- New contradictions introduced: 0
- Checked and consistent:
  - Gate position: step 2 of `submit` everywhere (sections 1, 3, 5.2, 5.4, 8, T1, T4).
  - Fixes/Refs position: step 3 everywhere (sections 5.2, 5.2a, 5.3, T1, T2).
  - Round cap: no cap printed or coded anywhere; the only "round at most 4" statement is ruling R10 and section 6 "Round index and cap", both saying it is #799's loop.
  - Secrets copies: two (prompt `common`, contract section 5) in sections 1, 3, 4, 5.1, 5.5, 9 and T6.
  - Ruling numbers: R8 (routes), R9 (round-2 file), R10 (K), R11 (docs-only), as in the plan's Change 21 table. The plan's Change 12 text called the docs-only ruling R9; the Change 21 table was followed.
- Resolved during the merge (not left in the document): base text that named the `issueline` blocks, `--scope partial`, `ROUND_MAX`, `<K>` and three `Secrets:` copies was updated or removed in Changes 1, 7, 9, 15, 22 and 23.

### Four HIGH invariants
- INV-001: resolved in section 6 "Where a round-2 prompt is written" (distinct file per round; `launch` side left to #799, UNVERIFIED items kept); owner ruling R9.
- INV-002: resolved in section 6 (override sentence in the `round` block, step 1 unchanged, UNVERIFIED branch-reuse mark kept); test T9 and T15.
- INV-007: resolved in section 8.1 (line-by-line classification edits and the verification command).
- INV-016: stated in section 4 "Which routes the sentences reach" and the first risk row; named owner ruling R8 with default "state the limit, do not claim the hazard closed".

## Summary
- Total changes planned: 24
- Successfully applied: 24
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
- Judgment notes (not skips): Change 8 consumed the base Cap paragraph as its anchor, so Change 9 was applied as the replacement text after it; the docs-only ruling takes the number R11 from the final table; Change 14 item 1 found `findings.md:56` only in R7; section 4 block list and several base risk and scope rows were edited as direct consequences of Changes 1, 7, 15 and 23.
- Files: /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/adversarial/merged-output.md and /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/adversarial/merge-log.md
