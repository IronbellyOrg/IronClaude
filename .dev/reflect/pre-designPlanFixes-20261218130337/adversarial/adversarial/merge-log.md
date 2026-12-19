# Merge Log

## Metadata
- Base variant: Variant 2 (reviewer-2 card, haiku:qa), `variant-2-original.md`
- Incorporated from: Variant 1 (reviewer-1 card, sonnet:analyzer), `variant-1-original.md`
- Plan executed: `refactor-plan.md` (Changes 1-8)
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build/.dev/reflect/pre-designPlanFixes-20261218130337/adversarial/merged-review.md`
- Merge date: 2026-12-18

## Changes Applied

All targets are in `merged-review.md`. "Before" is "absent" for every change because the merged review is a new document; no input file was edited.

### Change 1: Header, verdict and counts
- **Status**: Applied
- **Source**: Variant 2 summary and outcome line (plan Change 1)
- **Target**: top of `merged-review.md` (provenance comments, H1, header block)
- **Before**: absent (stub with a placeholder)
- **After**: header block with verdict FAIL, counts 3/3/1 = 7 plus 2 dropped, convergence 0.80 CONVERGED, base variant-2, MR-4 grade split, citation-correction sentence, "no test run" sentence, and the plan:/spec: prefix definition
- **Provenance tag**: `<!-- Source: Variant 2 (summary and outcome line), Refactor plan Change 1 -->`
- **Validation**: counts match the Counts table and the finding list; the correction sentence copies the plan text word for word (170 to 141, 215 to 186, 93 to 64, 199 to 170, 114 to 85, 81 to 52). The six mappings were each checked against the plan on disk: 141 is Task 8's line 44 edit, 186 is the Task 11 gate, 64 is the Task 3 creation paragraph, 170 is the Task 10 body, 85 is the Task 4 test paragraph, 52 is the Task 2 test paragraph. All hold. Added beyond the plan text: one line defining the `plan:` and `spec:` citation prefixes (needed so the Evidence lines stay short).

### Change 2: MR-1
- **Status**: Applied
- **Source**: Variant 1 F1
- **Target**: `### MR-1`, Blocking (Decision), missing-requirement
- **Before**: absent
- **After**: full entry with Merges, Grade, Category, Claim, Condition and fix, Evidence, Debate evidence
- **Provenance tag**: `<!-- Source: Variant 1 F1 (unique to Variant 1), Refactor plan Change 2 -->`
- **Validation**: all citations Read; see Evidence check below. One range adjusted for precision: the plan lists `:3233-3246` for audit roots and regex; the real span is `:3234-3245`, so the entry cites `:3234-3245`. `:3299-3305`, `:4827-4831`, `:5221`, `:5225-5229` hold as cited (`:5221-5222` for the first test body).

### Change 3: MR-2
- **Status**: Applied
- **Source**: Variant 2 F1
- **Target**: `### MR-2`, Blocking (Decision), contradiction
- **Before**: absent
- **After**: full entry (grade regraded from the card's Missing to Decision)
- **Provenance tag**: `<!-- Source: Variant 2 F1 (base finding, regraded and re-cited), Refactor plan Change 3 -->`
- **Validation**: plan lines 83, 85, 97, 99, 102, 105 and spec lines 213, 218 Read; each holds what the claim says.

### Change 4: MR-3
- **Status**: Applied
- **Source**: Variant 2 F3
- **Target**: `### MR-3`, Blocking (Decision), contradiction
- **Before**: absent
- **After**: full entry with the narrowed claim and the INV-010 caveat
- **Provenance tag**: `<!-- Source: Variant 2 F3 (base finding, narrowed), Refactor plan Change 4 -->`
- **Validation**: plan line 186 reads "all pass, or every full-suite failure is also present on a clean checkout of `origin/integration`"; spec lines 198 and 217 limit the base comparison to full-suite failures. Holds.

### Change 5: MR-4
- **Status**: Applied
- **Source**: Variant 1 F4 and Variant 2 F2
- **Target**: `### MR-4`, Medium, unpassable-check
- **Before**: absent
- **After**: full entry; grade flagged as UNRESOLVED in the debate and set by the orchestrator
- **Provenance tag**: `<!-- Source: Variant 1 F4 (Minor) merged with Variant 2 F2 (Blocking (Decision)); both variants, Refactor plan Change 5 -->`
- **Validation**: all citations Read and hold. Grade is exactly as the plan states (Medium); no grade was changed by the merge.

### Change 6: MR-5
- **Status**: Applied
- **Source**: Variant 1 F3
- **Target**: `### MR-5`, Medium, other
- **Before**: absent
- **After**: full entry
- **Provenance tag**: `<!-- Source: Variant 1 F3 (unique to Variant 1), Refactor plan Change 6 -->`
- **Validation**: all citations Read and hold (install test asserts exactly four scripts at `:827-832`; skip only without git, bash or jq at `:30-33`; `shutil.copytree` at `install_skill.py:52`).

### Change 7: MR-6 and MR-7
- **Status**: Applied (two entries)
- **Source**: Variant 1 F5
- **Target**: `### MR-6` Medium, `### MR-7` Note, both other
- **Before**: absent
- **After**: two entries, split by grade as the plan says
- **Provenance tag**: `<!-- Source: Variant 1 F5 (prose "Note (form only)"), split by grade; Refactor plan Change 7 -->` on each
- **Validation**: all citations Read and hold, with one wording nuance recorded under Evidence check (common.sh:9).

### Change 8: Dropped findings, observations, counts table
- **Status**: Applied
- **Source**: Variant 1 F2 (D-1), Variant 2 F4 (D-2), invariant probe (observations), Variant 2 (counts)
- **Target**: H2 sections "Dropped findings", "Observations (not findings)", "Counts"
- **Before**: absent
- **After**: D-1 and D-2 with finding and reason; two observation bullets (INV-011; INV-004, INV-005, INV-008); counts table
- **Provenance tag**: one `<!-- Source: ... -->` tag per block
- **Validation**: `.dev/issues/1385/progress.md:49` Read and holds (throwaway worktree under `mktemp -d`). plan:24, plan:64, plan:76, plan:111 Read and hold for D-2. The statement about the owner's brief in D-1 is the invocation's, not on disk; it is carried as the plan words it ("as relayed in the invocation"). Not verified by this merge.

## Evidence check (read-only)

Every file:line cited in the merged findings was Read. Result: no claim is unsupported.

### Corrected line numbers
- None needed for plan or spec lines: the refactor plan already uses real lines.
- Precision adjustments only (not corrections of a wrong number): MR-1 cites `tests/skills/test_worker_contract.py:3234-3245` where the plan wrote `:3233-3246` (the real span of `AUDIT_ROOTS` and `WRITE_VERB_RE`; lines 3233 and 3246 are blank/spacing), and `:5221-5222` for the first test body.

### Evidence mismatches
- None. One wording nuance, no claim change: the plan says the comment at `common.sh:9` "has the same phrase" as SKILL.md line 40. Line 40 reads "the helpers the three scripts share"; `common.sh:9` reads "the union of the flags of the three scripts". The count ("three scripts") is the same and still false once a fourth script loads the file, so the claim stands; the merged entry quotes the real words ("the flags of the three scripts") and says "has the same count".

### Checks that hold (selected)
- `SKILL.md:44` text equals the key at `test_worker_contract.py:4827-4831` (the `<R>` / `gh api` rule); `_RT_SKILL` is `_RT_DIR + "SKILL.md"` (`:3355`).
- `WRITE_VERB_RE` (`:3242-3245`) matches `gh api` and `gh pr`, not `gh workflow run`.
- `_scan_write_verbs` (`:3275-3296`) keys each hit on `(path, verbs, line.strip())`; `_check_all_classified` (`:3299-3305`) is a set difference; the stale-entry test is `:5225-5229`.
- `common.sh:190` is `clip` using `tr -d ... | cut -c1-200`; `promote.sh:54` is the SELF_DIR line using `dirname`; `test_release_testing_protocol.py:532` pins that form.
- `release_testing_fakes.py:430-437`: `env()` builds PATH as `bin_dir` then `/usr/bin` and `/bin`; `bin_dir / "gh"` is created at `:201`.
- `NOT_OUTPUT` runs from `test_release_testing_protocol.py:81` to the closing brace at `:102`.
- Not run: no test or lint was run by this merge (read-only check). The claims that the base passes the audit tests and that the install test is red from Task 3 rest on the debate and the file reads, not on a run.

## Post-Merge Validation

### Structural Integrity
- PASS. Order is: three provenance comments, H1, header block, H2 "Merged findings" (H3 MR-1 to MR-7 in plan order), H2 "Dropped findings" (H3 D-1, D-2), H2 "Observations (not findings)", H2 "Counts". No heading level skipped (H1 then H2 then H3). Every block carries a `<!-- Source: ... -->` tag; the six that source Variant 1 or both match the assignment (V1: MR-1, MR-5, MR-6, MR-7, D-1; V2: MR-2, MR-3, D-2, header; both: MR-4). No stub placeholder comment is left (grep found none). No em dash, en dash or emoji (grep found none).
- Each finding has the labelled lines Merges, Grade, Category, Claim, Evidence and Debate evidence (MR-1 and MR-3 also carry Condition and fix or Detail; MR-4 carries Why Medium).

### Internal References
- PASS. MR-4 is named in the header and exists. D-1 and D-2 exist and are named in the counts table. The `plan:` and `spec:` prefixes are defined once in the header and used in every Evidence line. `invariant-probe.md` named in the observations exists in the artifacts folder. Probe ids INV-001, INV-002, INV-007, INV-010 cited in MR-1, MR-4 and MR-3 exist in the probe table.

### Contradiction Re-Scan
- PASS. Grades agree everywhere: MR-1, MR-2, MR-3 are Blocking (Decision); MR-4, MR-5, MR-6 are Medium; MR-7 is Note. Header counts, the finding list and the Counts table all give Blocking 3 (Decision 3, Missing 0, Safety 0), Medium 3, Note 1, total 7, dropped 2. MR-1 and MR-2 say the card or advocate first said Missing and ended at Decision; no entry says Missing. The one open split (MR-4) is stated as unresolved in the header and in the entry, and the grade given is the orchestrator's. MR-3 does not claim a focused-test failure escapes; MR-3 and the plan text agree.

## Open item for the orchestrator
- None blocking. The owner's brief behind D-1 is not on disk and was not verified by this merge (the plan says so too).

## Summary
- Changes planned: 8
- Changes applied: 8 (Change 7 produced two entries, MR-6 and MR-7; Change 8 produced D-1, D-2, observations and the counts table)
- Changes failed: 0
- Changes skipped: 0
- Evidence mismatches: 0 (one wording nuance, common.sh:9, recorded above)
- Corrected line numbers: 0 wrong numbers; 2 precision adjustments in MR-1 (test_worker_contract.py ranges)
- Result: PASS
