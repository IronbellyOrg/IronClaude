# Merge Execution Log

## Metadata
- Base: Variant 3 (reviewer-3-card.yaml, reviewer 3, refactorer, opus class)
- Executor: merge-executor agent
- Changes applied: 9 of 9 planned
- Status: success
- Timestamp: 2026-12-20

## Changes Applied

### Change 1: Restructure the base into the verdict format
- **Status**: Applied
- **Source**: Variant 3, all sections
- **Target**: `merged-verdict.md` (restructure)
- **Before**: A YAML reviewer card (findings R3-1 to R3-3, `checked` list, self-report).
- **After**: A markdown verdict with provenance header, title and 3-line preamble, `## Final findings` (F-1 to F-7), `## Verdict`, `## Convergence`, merged-from table, corrections and accepted risks.
- **Provenance tag**: `<!-- Source: Base (original, modified) - restructured from the YAML card into a verdict document per Change #1 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 2: F-1 from R3-1 (base), merged with R1-F1 and qa-1
- **Status**: Applied
- **Source**: Variant 3 R3-1; Variant 1 R1-F1; Variant 2 qa-1
- **Target**: F-1, Blocking, Decision
- **Before**: R3-1 with two fix options and the claim "probe_before.txt shows all nine of those rows as frozen".
- **After**: One fixed sentence claim, affected action, grade note, evidence (plan:45, :62, :68, :69; qa.md:121, :245, :247, :350; probe_before.txt:1-6; classify.py:189-190, :533-539), fix text replacing the bullet and citing no `.dev/troubleshoot/` path. R3-1 options 1 and 2 dropped.
- **Provenance tag**: `<!-- Source: Variant 3 (reviewer-3-card.yaml), finding R3-1 (base) merged with R1-F1 and qa-1 - merged per Change #2 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 3: F-2 from qa-2 (Variant 2), with the invariant-probe fixes
- **Status**: Applied
- **Source**: Variant 2 qa-2; invariant probe INV-001, INV-002, INV-003, INV-004, INV-014
- **Target**: F-2, Blocking, Missing
- **Before**: Not in the base (the base card raised no type-check finding).
- **After**: New F-2 with the fixed claim, affected action, evidence (source.md:32; plan:96-98; Makefile:48-50; pyproject.toml:45, :55, :210-218; test.yml:100-106; coverage-matrix.md:15, :29) and the four-part fix text. The install command is marked as not verified.
- **Provenance tag**: `<!-- Source: Variant 2 (reviewer-2-card.yaml), finding qa-2, with invariant probe INV-001, INV-002, INV-003, INV-004, INV-014 - merged per Change #3 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 4: F-3 from R1-F2 (Variant 1), with INV-009
- **Status**: Applied
- **Source**: Variant 1 R1-F2; invariant probe INV-009
- **Target**: F-3, Medium
- **Before**: Not in the base.
- **After**: New F-3 with the fixed claim, evidence (WORKER-CONTRACT.md:362, :355; test_worker_contract.py:7525; source.md:31; plan:19) and a fix naming both files. The post-execution wording ("Necessary deviation or Authorized expansion") is removed.
- **Provenance tag**: `<!-- Source: Variant 1 (reviewer-1-card.yaml), finding R1-F2, with invariant probe INV-009 - merged per Change #4 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 5: F-4 from R3-2 (base), with INV-008
- **Status**: Applied
- **Source**: Variant 3 R3-2; invariant probe INV-008; contradiction X-002
- **Target**: F-4, Medium
- **Before**: R3-2 fix said only to state D2's contract path.
- **After**: Fixed claim; evidence plan:92, test_classify.py:154-159, classify.py:728-736 and :739; fix gives the full `contract(...)` call and requires both tests to assert D1's row carries the exempt contract.
- **Provenance tag**: `<!-- Source: Base (original), finding R3-2, with invariant probe INV-008 and contradiction X-002 - merged per Change #5 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 6: F-5 from R3-3 (base), with INV-006 and INV-007
- **Status**: Applied
- **Source**: Variant 3 R3-3; invariant probe INV-006, INV-007
- **Target**: F-5, Medium
- **Before**: R3-3 offered `E-NO-SOURCES` or `E-LEGACY-X` as the near-miss and gave no count update.
- **After**: Fixed claim; evidence plan:20, :35, :64, classify.py:109, :184-190; fix is one `failed` case with `E-NO-SOURCES` expecting `"frozen"` and counts updated to nine None and nine frozen.
- **Provenance tag**: `<!-- Source: Base (original), finding R3-3, with invariant probe INV-006 and INV-007 - merged per Change #6 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 7: F-6 from R1-F3 (Variant 1)
- **Status**: Applied
- **Source**: Variant 1 R1-F3; invariant probe INV-012 (dissent)
- **Target**: F-6, Note
- **Before**: Not in the base.
- **After**: New F-6 with the fixed claim, a `dissent` line (INV-012 argued Medium), evidence plan:64 and classify.py:533-539, optional fix.
- **Provenance tag**: `<!-- Source: Variant 1 (reviewer-1-card.yaml), finding R1-F3 - merged per Change #7 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 8: F-7 from qa-3 (Variant 2), re-graded Note
- **Status**: Applied
- **Source**: Variant 2 qa-3
- **Target**: F-7, Note (the card said Medium)
- **Before**: Not in the base.
- **After**: New F-7 with the fixed claim, evidence source.md:9, :17; coverage-matrix.md:5-15, :21-29; plan:92; report.py:652; fix is a matrix update only.
- **Provenance tag**: `<!-- Source: Variant 2 (reviewer-2-card.yaml), finding qa-3 - merged per Change #8, re-graded Note -->`
- **Validation**: Structural integrity OK | References OK | Contradictions none

### Change 9: Verdict block and provenance
- **Status**: Applied
- **Source**: debate-transcript.md, base-selection.md, invariant-probe.md
- **Target**: end of `merged-verdict.md`
- **Before**: Not in the base.
- **After**: Verdict line (FAIL, F-1 and F-2), convergence (1.00, 19 of 19, BLOCKED_BY_INVARIANTS), merged-from table, six corrections to reviewer claims, accepted risks INV-010 and INV-011. The convergence figures match debate-transcript.md lines 6 and 489.
- **Provenance tag**: `<!-- Source: Base (original, modified) - verdict block per Change #9 -->` (and the matching tags on the convergence, merged-from, corrections and accepted-risks sections)
- **Validation**: Structural integrity OK | References OK | Contradictions none

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: OK. One `#` title; `##` sections in the order Final findings, Verdict, Convergence, Which reviewers' findings were merged into each, Corrections to reviewer claims, Accepted risks and non-findings; `###` F-1 to F-7 in order.
- Section ordering: OK, as the task specified.
- Document flow: OK. No `{{PLACEHOLDER}}` text and no em or en dashes remain (grep). The 56 labelled lines expected for 7 findings (id, final grade, blocking_reason, claim, evidence, applies to, suggested_fix, merged from) are all present; F-1 and F-2 also carry `affected action`, F-1 a `grade note`, F-6 a `dissent` line.
- One-sentence claims: each F block has one claim sentence, copied exactly from the task's fixed text.
- Not added: a `## In plain words` section, because the task fixed the section order and the preamble; the orchestrator's own report to the person should carry it.

### Internal References
- Citations re-read from the real files in this run, all matched: plan:19, :20, :22, :35, :45, :62, :64, :67, :68, :69, :92, :96-98; source.md:9, :17, :31, :32; classify.py:104-105, :109, :184-190, :304-311, :528-540, :715-742; tests/sweep/test_classify.py:154-159; Makefile:48-50; pyproject.toml:45, :55, :210-218; .github/workflows/test.yml:100-106; WORKER-CONTRACT.md:348, :355, :362; tests/skills/test_worker_contract.py:7524-7525; qa.md:121, :245, :247, :350; probe_before.txt:1-6 and :12; coverage-matrix.md:5-15, :15, :21-29, :29; report.py:652.
- Every citation listed above resolved. Broken: 0.
- Citations fixed: 0. No line number was changed and no grade or text was altered.
- Small notes (no change made): the invariant probe and the refactor plan cite the ruff pin as pyproject.toml:49-54, but the pin is line 54 (lines 50-53 are its comment); merged-verdict.md does not cite that range. The test sentence in test_worker_contract.py starts on line 7524 and ends on 7525; the verdict cites :7525 as the plan does.

### Contradiction Re-Scan
- New contradictions introduced: 0.
- F-1 and F-2 are Blocking and the Verdict line names exactly F-1 and F-2. F-3 to F-5 are Medium and F-6 and F-7 are Note, none labelled Blocking, so the FAIL line holds.
- The F-5 fix counts (nine None, nine frozen) agree with plan:64 plus the one added case; the plan's own counts at plan:67 (nine and eight) are the pre-fix figures.

## Summary
- Total changes planned: 9
- Successfully applied: 9
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
