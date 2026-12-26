# Merge Log

## Metadata

- Base: Variant 1 (reviewer-1, analyzer), `variant-1-original.md`
- Executor: merge-executor
- Changes applied: 4 of 4
- Status: success, with one carried-over sentence flagged under Contradiction Re-Scan
- Timestamp: 2026-12-25T23:34:00Z
- Output: `../merged-card.md`

## Changes Applied

Base preparation: the header lines, the leading status table, the blocked-message sentence, the Calibration section and the `reviewer_model_self_report` line were dropped (the last so that nothing follows the findings block). A one-line verdict was added under a new H1, per the plan's S-001 decision.

### Change 1: coverage-record note
- Status: applied
- Added: Variant 2's Findings text as `#### F2` under a new `### Notes (not blocking)` section placed after Finding F1; Variant 2's finding line appended to the findings block with only its id changed to F2
- Provenance tag: `Variant 2 (reviewer-2, qa), Section Findings — merged per Change #1`
- Validation: pass. The F2 line matches Variant 2's line apart from the id. The F1 line is byte-identical to the base.

### Change 2: complete the fix for F1
- Status: applied
- Added: three statements (wrapped form must be allowed at plan lines 61 and 64; format check must be on Task 3; two ruff 0.17.7 runs during the debate) after the base's Fix text
- Provenance tag: `Debate/probe — merged per Change #2`
- Validation: pass. The base's replacement code block is unchanged.

### Change 3: shared assumption A-001
- Status: applied
- Added: `#### A-001` under Notes
- Provenance tag: `Debate/probe — merged per Change #3`
- Validation: pass

### Change 4: probe notes INV-005 and INV-009
- Status: applied
- Added: `#### INV-005 and INV-009` under Notes, including the probe's statement that INV-005 does not affect the 0-failed or format claims
- Provenance tag: `Debate/probe — merged per Change #4`
- Validation: pass

Changes NOT Being Made were honoured: base section order kept, no PASS verdict or "no blocking correction" sentence, no 22-row claim, F1 line unchanged.

## Post-Merge Validation

### Structural Integrity
Pass. Heading levels run H1, H2, H3, H4, H3, H2 with no gaps. Every section has a Source tag. The base's citations and code block are unchanged; the only base body line missing is the self-report line. The card ends with the `## Findings block` heading and one `findings-v2` block of two lines. The em dashes are only inside Source tags, whose format the task specified.

### Internal References
Pass.
- F1 and F2 each have a section and a findings-block line.
- A-001 is named with `debate-transcript.md`; INV-003, INV-005 and INV-009 with `invariant-probe.md`.
- INF-004 and INF-021 (in the unchanged F1 line) are rows of `inferred-rows.json`, which the F2 section names; the debate transcript records that it holds INF-001 to INF-021.
- Plan, source and code line numbers were carried over from the inputs and not re-checked against those files.

### Contradiction Re-Scan
Pass for new contradictions: none introduced by the four changes.

One carried-over sentence is weaker than it reads. Finding F1 keeps the base's "A check that runs at commit time would also rewrite the file". In the debate, the base's own advocate conceded that the check is configured but no installed pre-commit hook was found, so it cannot be relied on; Variant 2's advocate agreed. The plan has no change for this, so the sentence was left as is. F1's verdict does not depend on it. Returned to the orchestrator to decide.

INV-009 repeats the base's "Running note" (594 seconds, run in the background). The plan asked for it; the two agree.

## Summary

- Planned: 4
- Applied: 4
- Failed: 0
- Skipped: 0
