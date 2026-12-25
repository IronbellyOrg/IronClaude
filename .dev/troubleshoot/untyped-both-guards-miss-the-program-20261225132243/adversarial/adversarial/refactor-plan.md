# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (`variant-2-original.md`, copy of fix-2.md)
- Incorporating strengths from: the Variant 1 and Variant 3 advocates' statements and Variant 1's evidence
- Planned changes: 5
- Risk level: Low (overall). Every change edits the wording of the proposal; none changes the code edits the base proposes.
- Evidence added since the variants were written: Run 4 (`../../probe4.out`, summarised in `../../tier1-observation.md` under "Run 4").

## Planned Changes

### Change 1: Make the launch guard argument checkable without following the word loop (from the Variant 3 advocate)
- **Source**: debate-transcript.md, point N-3; Variant 3 advocate, weakness 4 ("its proof depends on a variable set as a side effect inside the word loop")
- **Target**: Base, section "Proposed change", paragraph "Why nothing refused becomes allowed", launch guard bullet (replace)
- **Rationale**: C-001 went to Variant 2 at 92%, with the review cost of its argument as the one stated weakness.
- **Integration point**: Replace the launch guard bullet with three short numbered cases: (1) a send or ask under `orca` was seen: `LL_PN` is `orca`, the pattern at line 645 is today's text, and the check adds `ESCAPE` in the same cases as today; (2) a send or ask only under `orca-ide` was seen: today's script does not run the check at all, so the new check can only add a refusal; (3) no send or ask was seen: line 643 is unchanged and the check does not run, as today. Keep the sentence that classes are only appended (one assignment at line 514).
- **Risk**: Low. Wording only.

### Change 2: Name the rows with an empty `()` that stay allowed (from the Variant 1 and Variant 2 advocates)
- **Source**: debate-transcript.md, points N-1 and N-2
- **Target**: Base, section "Risks" (append one bullet) and section "Test plan" (append one bullet)
- **Rationale**: Both advocates found forms the worktree guard clause leaves allowed. Run 4 measured them: `orca-ide worktree create() orca status`, `orca status() orca-ide worktree create --name x` (also with a space before `()`), and `orca-ide status() orca-ide worktree create --name x` give exit 0 before and after. They are allowed today, so the owner's limit holds. `bash -n` rejects each shape as a syntax error (bash 5.2.37), so bash cannot run them; other shells were not checked.
- **Integration point**: Risks bullet: state the four rows, that they are unchanged by the fix, that bash rejects them, and that closing them is left for a follow-up because the same hole exists today for two calls under `orca`. Test plan bullet: these rows are NOT pinned as allowed (a test that asserts a known gap would block closing it later); the neighbouring row `orca worktree create() orca-ide status` is pinned as refused.
- **Risk**: Low. Additive.

### Change 3: State the scope of names in writing (from all three advocates)
- **Source**: debate-transcript.md, A-001 (QUALIFY, 3 of 3)
- **Target**: Base, section "Risks" (append one bullet)
- **Rationale**: Shared assumption A-001 was unstated in every variant. Run 4 shows `ORCA-IDE worktree create --name x` allowed before and after, and `orca-idex worktree create --name x` allowed before and after.
- **Integration point**: Risks bullet: only the name `orca-ide` is added; other spellings (upper case, a file extension, a renamed copy, a name built from a variable or passed through `bash -c`, `eval` or `xargs`) stay unseen by both guards, as they are today for `orca`. Keep the lookalike row in the Test plan.
- **Risk**: Low. Additive.

### Change 4: Update the evidence and its stated limits with Run 4 (from the Variant 1 advocate's critique and the Variant 2 advocate's concession 2)
- **Source**: debate-transcript.md, Variant 1 advocate weakness 2; Variant 2 advocate concession 2
- **Target**: Base, section "Evidence" (append one bullet) and section "Risks" (replace the bullet "Run 3's corpus is finite and covered two of the four session levels.")
- **Rationale**: The stated limit is out of date. Run 4: launch guard at the level word `full`, 115 compared, 28 changed, 0 from refused to allowed; with no launch record, 115 compared, 0 changed. The tests know three level words (`worktree`, `full`, `full-submit`), all now covered, plus a session without a record.
- **Integration point**: Evidence bullet with the Run 4 figures. Risks bullet: the corpus is finite (the tests' own lists in four name forms plus hand-written rows); it is a measurement, not a proof.
- **Risk**: Low.

### Change 5: Warn that the name `LL_SI` is taken (from Variant 1)
- **Source**: Variant 1, section "Evidence", third bullet (U-005)
- **Target**: Base, section "Proposed change", launch guard list, first bullet (append a clause)
- **Rationale**: C-003 went to Variant 2 at 95%; the warning keeps an implementer from picking the taken name.
- **Integration point**: After "(`LL_PN` is unused in the script today)" add: "do not use `LL_SI`, which the script already uses as a word index (set at line 814, read at lines 329, 844 and 849)".
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-002, X-001 | Variant 1: plain `|| b == "orca-ide"` at worktree guard line 145 | Turns `orca worktree create() orca-ide status` from refused to allowed (Run 2). Breaks the owner's limit. Conceded by the Variant 1 advocate. |
| C-001, C-005, C-007 | Variant 3: run the send or ask block a second time | Same safety as the base, about nine times the diff, a possible second pass against the time limit, never run. Conceded by the Variant 3 advocate. |
| C-004, X-002 | Variant 3: refuse a send under `orca` whose quoted text names a send under `orca-ide` | Allowed today; when the `orca` pattern passes, the command is already proven to be one send of plain words and quoted strings. No safety gain, by Variant 3's own words. |
| C-003 | Variant 1: flag named `LL_SI` | The name is taken. |
| N-1, N-2 | Close the empty-`()` rows in this fix | They are allowed today, bash cannot run them, and the same hole exists for two calls under `orca`; closing it changes the scanner's handling of `()` for both names, which is outside this issue. Listed as a follow-up. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | The argument reads less clearly | Restore the base bullet |
| 2 | Low | A residual row is misstated | Remove the two bullets |
| 3 | Low | Scope statement missing | Remove the bullet |
| 4 | Low | A figure is copied wrongly from probe4.out | Restore the base bullet |
| 5 | Low | None | Remove the clause |

## Review Status
- Approved by: auto (default; `--interactive` not set)
- Approval timestamp: 2026-12-25T13:57:33Z
