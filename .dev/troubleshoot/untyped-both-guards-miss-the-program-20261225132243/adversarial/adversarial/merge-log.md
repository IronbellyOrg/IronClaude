# Merge Execution Log

## Metadata
- Base: Variant 2 (`variant-2-original.md`, copy of fix-2.md)
- Executor: merge-executor agent
- Changes applied: 5 of 5
- Status: success
- Timestamp: 2026-12-25T13:58:00Z
- Merged document: `../merged-output.md` (one folder above this log)
- Plan followed: `refactor-plan.md` (approved automatically, 2026-12-25T13:57:33Z)

## Changes Applied

### Change 1: Make the launch guard argument checkable without following the word loop
- **Status**: Applied
- **Source**: debate-transcript.md, point N-3; Variant 3 advocate, weakness 4
- **Target**: Base, section "Proposed change", paragraph "Why nothing refused becomes allowed", launch guard bullet (replaced)
- **Before**: One bullet of running text: classes are only appended, today's raw check runs exactly when a word `orca` reaches line 628, and in every other case today's script adds nothing.
- **After**: The sentence that classes are only appended (one assignment at line 514) is kept. It is followed by three numbered cases: (1) a send or ask under `orca` was seen, so the pattern at line 645 is today's text and `ESCAPE` is added in the same cases as today; (2) a send or ask was seen only under `orca-ide`, where today's script does not run the check, so the new check can only add a refusal; (3) no send or ask was seen, so line 643 is unchanged and the check does not run.
- **Provenance tag**: `<!-- Source: Base (original, modified), launch guard argument rewritten as three cases per Change #1 (Variant 3 advocate, debate point N-3) -->`
- **Validation**: Structural integrity: pass | References: pass | Contradictions: pass

### Change 2: Name the rows with an empty `()` that stay allowed
- **Status**: Applied
- **Source**: debate-transcript.md, points N-1 and N-2; figures from probe4.out lines 3 to 7 and the shell syntax check in tier1-observation.md, section "Run 4"
- **Target**: Base, section "Risks" (one bullet appended) and section "Test plan" (one bullet appended)
- **Before**: Neither section named these rows.
- **After**: Risks bullet: the four rows (`orca-ide worktree create() orca status`, `orca status() orca-ide worktree create --name x`, the same with a space before `()`, and `orca-ide status() orca-ide worktree create --name x`) give exit code 0 before and after, bash 5.2.37 rejects each shape as a syntax error, other shells were not checked, and closing them is left for a follow-up because the same hole exists today for two calls under `orca`. Test plan bullet: these rows are not pinned as allowed; the neighbouring row `orca worktree create() orca-ide status` is pinned as refused.
- **Provenance tag**: `<!-- Source: Variant 1 and Variant 2 advocates (debate points N-1 and N-2) with Run 4 figures, added per Change #2 -->` (Risks) and `<!-- Source: Variant 1 and Variant 2 advocates (debate points N-1 and N-2), added per Change #2 -->` (Test plan)
- **Validation**: Structural integrity: pass | References: pass | Contradictions: pass

### Change 3: State the scope of names in writing
- **Status**: Applied
- **Source**: debate-transcript.md, A-001 (QUALIFY, 3 of 3); figures from probe4.out lines 9 and 10
- **Target**: Base, section "Risks" (one bullet appended)
- **Before**: The scope of names was not stated.
- **After**: A bullet says that only the name `orca-ide` is added and that other spellings (upper case, a file extension, a renamed copy, a name built from a variable or passed through `bash -c`, `eval` or `xargs`) stay unseen by both guards, as they are today for `orca`. It cites the two Run 4 rows (`ORCA-IDE worktree create --name x` and `orca-idex worktree create --name x`, allowed before and after). The lookalike row in the Test plan is kept unchanged.
- **Provenance tag**: `<!-- Source: All three advocates (shared assumption A-001) with Run 4 figures, added per Change #3 -->`
- **Validation**: Structural integrity: pass | References: pass | Contradictions: pass

### Change 4: Update the evidence and its stated limits with Run 4
- **Status**: Applied
- **Source**: debate-transcript.md, Variant 1 advocate weakness 2; Variant 2 advocate concession 2; figures from probe4.out lines 1, 2 and 11
- **Target**: Base, section "Evidence" (one bullet appended after the Run 3 bullet) and section "Risks" (the bullet "Run 3's corpus is finite and covered two of the four session levels." replaced)
- **Before**: Evidence stopped at Run 3. The Risks bullet said the corpus covered two of the four session levels.
- **After**: Evidence bullet: launch guard at the level word `full`, 115 compared, 28 changed, 0 from refused to allowed; no launch record, 115 compared, 0 changed; total 238 compared, 29 changed, 0 from refused to allowed; the three level words the tests know and a session without a record are now covered. Risks bullet: the corpus is finite (the tests' own lists in four name forms plus hand-written rows) and is a measurement, not a proof.
- **Provenance tag**: `<!-- Source: Run 4 (probe4.out; tier1-observation.md, section "Run 4"), added per Change #4 (Variant 1 advocate weakness 2; Variant 2 advocate concession 2) -->` (Evidence) and `<!-- Source: Base (original, modified), bullet replaced per Change #4 -->` (Risks)
- **Validation**: Structural integrity: pass | References: pass | Contradictions: pass

### Change 5: Warn that the name `LL_SI` is taken
- **Status**: Applied
- **Source**: Variant 1, section "Evidence", third bullet (U-005)
- **Target**: Base, section "Proposed change", launch guard list, first bullet (clause appended)
- **Before**: "(`LL_PN` is unused in the script today)."
- **After**: "(`LL_PN` is unused in the script today; do not use `LL_SI`, which the script already uses as a word index (set at line 814, read at lines 329, 844 and 849))."
- **Provenance tag**: `<!-- Source: Base (original, modified), clause on the taken name added from Variant 1, section "Evidence", third bullet, merged per Change #5 -->`
- **Validation**: Structural integrity: pass | References: pass | Contradictions: pass

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: pass. One level-1 title, five level-2 sections, two level-3 subsections under "Documented constraints to honor", as in the base.
- Section ordering: pass. Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints to honor (Restrictions / decisions that constrain the fix, Re-frame signals), the base's order.
- Document flow: pass. The base's code edits, line numbers and the "Documented constraints to honor" section are word for word. The title is the one the orchestrator gave.

### Internal References
- Total references: 3 (the Test plan bullet points to the rows "listed under Risks"; the Evidence bullet for Run 4 refers to Run 3 in the bullet above it; the Risks corpus bullet refers to Runs 3 and 4 in Evidence)
- Resolved: 3
- Broken: 0
- Not checked: references to files and line numbers outside the document (the scripts, tests and the tier 2 files) were copied from the base and Variant 1 and were not re-opened.

### Contradiction Re-Scan
- New contradictions introduced: 0
- Details:
  - No sentence in the merged text says the measurement covered "two of the four session levels". The only bullet that said so was replaced per Change 4.
  - Nothing says the empty-`()` rows are refused. The four rows are stated as allowed before and after in Risks and as not pinned in the Test plan. The one row stated as refused is `orca worktree create() orca-ide status`, which probe4.out line 7 shows refused before and after (exit code 2 both times).
  - The base's Risks bullet "a second `orca-ide` after an empty `()`" (where `orca-ide` stays stricter than `orca`) is about that refused row and does not conflict with the four allowed rows.
  - The lookalike `orca-idex` is allowed in both the Test plan (base) and the new Risks bullet.

### Notes
- The provenance tags use commas where the template's examples use a long dash, because the merged document may not contain long dashes. The long dashes inside "Documented constraints to honor" were kept, because that section had to stay word for word.

## Summary
- Total changes planned: 5
- Successfully applied: 5
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
