# Merge Execution Log

## Metadata
- Base: Variant 1 (sonnet:analyzer)
- Executor: merge-executor agent
- Changes applied: 10 of 10 planned
- Status: success
- Timestamp: 2026-12-18

Output of this merge: `.dev/reflect/pre-design-20261218120109/adversarial/merged-review.md`

## Spot-check of citations before writing

Checked by reading the live files (MR-5, MR-6, MR-7, MR-8, MR-12). The plan and spec line numbers (plan:n, source.md:n) were taken from the brief and refactor-plan.md and were not re-read by this executor.

| Finding | Cited lines | Result |
|---|---|---|
| MR-5 | `tests/skills/test_release_testing_protocol.py:143-145` | Confirmed: `text_files()` returns a list that includes `RUN_MD` |
| MR-5 | `test_release_testing_protocol.py:1218-1229` | Confirmed: the `gh workflow run ` exemption is at `:1225` |
| MR-5 | `refs/run.md:31` | Confirmed: the line holds both `gh workflow run <workflow> --repo <coder-repo> -f sha=<M2>` and `coder update <workspace>` |
| MR-6 | `test_release_testing_protocol.py:81-93` | Confirmed: `NOT_OUTPUT` holds `DOCS_DRIFT` and others; none of `CODER_REPO`, `CODER_WORKFLOW`, `CODER_REF` |
| MR-6 | `test_release_testing_protocol.py:991-1019` | Confirmed: `line_words` takes any backticked all-capital word not in `NOT_OUTPUT`, and the test asserts `printed_in_code` for it |
| MR-7 | `test_release_testing_protocol.py:56-60` | Confirmed: `SCRIPTS`, `LIBRARIES`, `CODE_FILES` |
| MR-7 | `test_release_testing_protocol.py:197-209` | Confirmed: `refusal_tokens()` counts only `refuse <token>` and `printf 'REFUSE <token>` |
| MR-7 | `test_release_testing_protocol.py:936-937` | Confirmed: `for name, own in refusal_tokens().items(): assert own, name` |
| MR-8 | `SKILL.md:100` | Confirmed: `\| `PROMOTED` \| Go to Wave 2 \|` |
| MR-8 | `SKILL.md:59` | Confirmed: "A wave is over only when its Ends when cell is true" |
| MR-12 | `SKILL.md:71` | Confirmed: "every script command below takes the three values as `ROLES`" |
| MR-12 | `SKILL.md:158` | Confirmed: "pass the three role values to every script" |
| MR-12 | `commands/release-testing.md:60` | Confirmed: same bullet under the Will Do list |

### Citation mismatches (wording only, no grade changed)
1. `SKILL.md:17` does not itself say every script takes the three role values. It defines `ROLES` as `--development ... --staging ... --release ...` ("the three values of Wave 0") and tells the reader to run each script from the repo root. The claim in MR-12 is carried by `SKILL.md:71` and `:158`; line 17 is kept in the evidence list as the brief gave it because it is the definition those two lines rely on.
2. The brief writes "Ends-when cell"; the file at `SKILL.md:59` writes "Ends when cell". MR-8 uses the file's wording.

## Changes Applied

### Change 1: Merge the regression-gate finding (from Variant 2, F1)
- **Status**: Applied
- **Source**: Variant 2, F1 (`variant-2-original.md:36`); base F4 (`variant-1-original.md:29`)
- **Target**: Base F4, which becomes MR-1 in `merged-review.md`, "Merged findings"
- **Before**: Base F4 alone, Blocking (Missing), with the spec quote at `source.md:198`
- **After**: MR-1 lists `V1.F4 + V2.F1 (same defect)`, Blocking (Missing), evidence `source.md:198`, plan:165-169, plan:155-157
- **Provenance tag**: `<!-- Source: Base (original, modified) - Variant 1 F4 merged with Variant 2 F1 per Change 1 (C-001) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: Replace the Task 5/Task 6 ordering finding by two findings (from Variant 2, F2)
- **Status**: Applied
- **Source**: Variant 2, F2 (`variant-2-original.md:37`, deviation n:2 at :21)
- **Target**: new MR-4 (Task 5 half) and MR-5 (Task 6 half), both Blocking (Decision)
- **Before**: Section did not exist in the base (one Variant 2 finding)
- **After**: MR-4 (design test 3 written in Task 6, required by Task 5) and MR-5 (`refs/run.md:31` still holds `gh workflow run` and `coder update` until Task 7), each with its own fix; the swap of Tasks 6 and 7 is recorded as impossible (plan:126)
- **Provenance tag**: `<!-- Source: Variant 2 F2 (Task 5 half), incorporated per Change 2 (C-005, X-002) -->` and `<!-- Source: Variant 2 F2 (Task 6 half), incorporated per Change 2 (C-005) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: Regrade base F5 to Blocking (Decision)
- **Status**: Applied
- **Source**: debate, C-007 and X-003
- **Target**: Base F5, which becomes MR-6
- **Before**: F5 graded Medium on the Variant 1 card
- **After**: MR-6 graded Blocking (Decision), with the debate evidence that its own category (unpassable-check) matches MR-2
- **Provenance tag**: `<!-- Source: Base (original, modified) - Variant 1 F5 with the grade raised from Medium per Change 3 (C-007, X-003) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: Add the refusal-token loop finding from the invariant probe
- **Status**: Applied
- **Source**: Round 2.5, INV-001 (`invariant-probe.md`)
- **Target**: new MR-7, after MR-6
- **Before**: Section did not exist
- **After**: MR-7 Blocking (Decision), merges no card finding, marked "no advocate debated this finding" and "orchestrator re-read the cited lines and confirmed them"
- **Provenance tag**: `<!-- Source: Incorporated from the debate, Round 2.5 invariant probe INV-001, per Change 4 (no card finding) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 5: Narrow and keep base F1 and F2 (MR-2, MR-3)
- **Status**: Applied
- **Source**: debate, C-002 and C-003
- **Target**: Base F1 becomes MR-2 (unchanged); base F2 becomes MR-3 (claim narrowed)
- **Before**: F2 said "the script never dispatches"
- **After**: MR-2 keeps its claim and fix. MR-3 claims a contradictory test list and an undefined fall-through after a non-proving log; the "never dispatches" clause is listed as D-3
- **Provenance tag**: `<!-- Source: Base (original) - Variant 1 F1 kept per Change 5 (C-002, X-004) -->` and `<!-- Source: Base (original, modified) - Variant 1 F2 with the claim narrowed per Change 5 (C-003); the clause "the script never dispatches" dropped (D-3) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 6: Regrade base F3 to Medium (MR-8)
- **Status**: Applied
- **Source**: debate, C-004
- **Target**: Base F3, which becomes MR-8
- **Before**: F3 graded Blocking (Decision) on the Variant 1 card
- **After**: MR-8 graded Medium, with the reasons (`SKILL.md:59` Ends when rule, no test pins the row text, one-row reword)
- **Provenance tag**: `<!-- Source: Base (original, modified) - Variant 1 F3 with the grade lowered from Blocking (Decision) per Change 6 (C-004) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: Add the installer finding as Medium (from Variant 2, F3)
- **Status**: Applied
- **Source**: Variant 2, F3 (`variant-2-original.md:38`, deviation n:3 at :26)
- **Target**: new MR-9
- **Before**: Section did not exist in the base (Variant 2 graded it Blocking (Safety))
- **After**: MR-9 graded Medium, with the one dissent (Variant 2 advocate, Blocking (Decision)) recorded in the debate evidence and the one-clause fix "stop and report"
- **Provenance tag**: `<!-- Source: Variant 2 F3 with the grade lowered from Blocking (Safety) per Change 7 (C-006, INV-002) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: Keep base F6 and F7 and add the role-argument finding (MR-10, MR-11, MR-12)
- **Status**: Applied
- **Source**: debate, C-008, C-009, and the Round 2 addition with INV-003
- **Target**: base F6 becomes MR-10 (narrowed); base F7 becomes MR-11; new MR-12
- **Before**: F6 also claimed that spec test 3 is in no task
- **After**: MR-10 covers only the default-strings check (Task 2 acceptance bullet) and spec test 10 (Task 5 catch-all); the test-3 limb is listed as D-4. MR-11 is kept as a spec-level follow-up. MR-12 records the role-argument text in `SKILL.md` and the command file, and the parity-test constraint
- **Provenance tag**: `<!-- Source: Base (original, modified) - Variant 1 F6 narrowed per Change 8 (C-008); the test-3 limb dropped (D-4) -->`, `<!-- Source: Base (original) - Variant 1 F7 kept per Change 8 (C-009, X-001) -->`, `<!-- Source: Incorporated from the debate, Round 2 addition by the Variant 2 advocate, confirmed by the fault-finder (INV-003), per Change 8 (no card finding) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 9: Remove base F8 and Variant 2's F4
- **Status**: Applied
- **Source**: debate, C-010 and C-011
- **Target**: new section "Dropped as not real" in `merged-review.md`
- **Before**: F8 was a Note in the base; Variant 2 F4 was a Medium finding on the Variant 2 card
- **After**: D-1 (V1.F8) and D-2 (V2.F4) are listed with reasons; D-3 and D-4 (the two narrowed-away clauses) are listed beside them as the brief requires
- **Provenance tag**: `<!-- Source: Incorporated from the debate per Change 9 (C-010, C-011) and Change 5 (D-3, D-4) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 10: Add the closing sections
- **Status**: Applied
- **Source**: orchestrator (refactor-plan.md Change 10; `invariant-probe.md` for the warning text)
- **Target**: end of `merged-review.md`: "Warnings not promoted to findings" and "Counts"
- **Before**: Section did not exist
- **After**: four warning lines (INV-005, INV-007, INV-009, INV-011) and the counts line: Blocking 7 (Missing 1, Decision 6, Safety 0), Medium 5, Note 0, total 12
- **Provenance tag**: `<!-- Source: Incorporated from the debate, Round 2.5 invariant probe, per Change 10 -->` and `<!-- Source: Incorporated from the debate per Change 10 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ✅ one `#` title, four `##` sections (Merged findings, Dropped as not real, Warnings not promoted to findings, Counts), twelve `###` headings MR-1 to MR-12 in order
- Section ordering: ✅ as the brief asks: header, findings, dropped, warnings, counts
- Document flow: ✅ Blocking findings (MR-1 to MR-7) come before Medium findings (MR-8 to MR-12)
- Other checks: ✅ no leftover `RF_PLACEHOLDER` markers; no em dash or en dash characters in `merged-review.md`; provenance comments present at the top and above every finding and every closing section

### Internal References
- Total references: 8 (found by grep of `MR-n` and `D-n` outside their own headings and list entries: the MR-3 provenance tag to D-3, MR-5 to MR-4, MR-6 to MR-2, MR-7 to MR-6, the MR-10 provenance tag to D-4, MR-11 to MR-9, D-3 to MR-3, D-4 to MR-4)
- Resolved: 8
- Broken: 0
- Every `MR-n` mentioned exists as a `###` heading (MR-1 to MR-12); D-1 to D-4 all exist in the dropped list. The provenance comment above the dropped list also names D-3 and D-4, which resolve.

### Contradiction Re-Scan
- New contradictions introduced: 0
- Details: grades were compared against the brief and against `refactor-plan.md`: MR-1 Blocking (Missing); MR-2 to MR-7 Blocking (Decision); MR-8 to MR-12 Medium. MR-6 matches Change 3, MR-8 matches Change 6, MR-9 matches Change 7. MR-3 narrowing matches Change 5. The counts line (7 Blocking, 5 Medium, 0 Note, 12 total) matches the grade cells. The brief and `refactor-plan.md` agree with each other on every grade.
- Not verified by this executor: plan line numbers (plan:n) and `source.md` line numbers, which were taken from the brief; the debate ids (C-001 to C-011, X-001 to X-004, A-006), which were taken from the brief and `refactor-plan.md` and not re-read in `debate-transcript.md`.

## Summary
- Total changes planned: 10
- Successfully applied: 10
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
