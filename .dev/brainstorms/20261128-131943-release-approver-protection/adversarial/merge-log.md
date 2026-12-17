# Merge Log

## Metadata
- Base: `variant-1-opus-architect.md`
- Plan: `refactor-plan.md` (R-1 to R-14, "Changes NOT Being Made" respected)
- Output: `merged-output.md` (about 2600 words including header and provenance comments)
- adversarial_status: partial (two HIGH invariants resolved by plan, not by debate)
- Result: 14 applied, 0 skipped, 0 failed

## Changes

| # | Status | Where in merged-output.md |
|---|--------|---------------------------|
| R-1 | applied | FR-1, FR-6 (no `release_with_approval`, check inside `release()`); base section 7 "Extension seams" dropped |
| R-2 | applied | FR-3 (row check before `.ok` handling, revoked refuses, file kept) |
| R-3 | applied | FR-2 (empty-evidence refusal removed) |
| R-4 | applied | FR-4 (four closed words) |
| R-5 | applied | FR-7 (no lock, sampling contract, `approval_guard` alias noted); Section 5 item 8 |
| R-6 | applied | FR-4 (every `ApprovalError` mapped), FR-6 (click checks, exit 2 vs 1); Section 4 group 1 |
| R-7 | applied | FR-5 (symlink / not-a-directory refusal, `approval_record.py:101-105`) |
| R-8 | applied | Section 4 (four groups, fixture audit as implementation step) |
| R-9 | applied | Decision 2a, FR-10, Section 4 group 2 parity case, risk R4 |
| R-10 | applied | Section 6 (migration), risk R2 |
| R-11 | applied | Section 5 does-not-stop items 2, 6, 7 |
| R-12 | applied | FR-12 claim wording and marker lines; Decision 1 |
| R-13 | applied | Decision 2b, FR-15 |
| R-14 | applied | FR-13, FR-14 |

Rejected items (C-003, C-004, C-005, C-009, C-010 extras, option c as code) were not merged; (c) appears only as limits text in Section 5.

## Judgment calls (flag for review)
- Closed word for a bad approvals directory (FR-5) and for "any other ApprovalError" (FR-4) is `approval-invalid`. The plan names four words but does not map these two cases; this is the closest fit.
- Owner decisions 2a and 2b were split out of Decision 2 to give each its own yes/no lines, as the task asked.

## Post-merge validation
- Heading hierarchy: one H1, then H2 sections (Owner decisions, 1 to 8), H3 only under Owner decisions and Section 2. No skipped levels.
- Internal references: FR-1 to FR-15 are all defined; references to FR-2, FR-7, FR-8 to FR-10, FR-12, Decision 2a, Decision 2b, Sections 5 and 6 resolve. One stale reference found and fixed during merge ("FR-5 to FR-7 and FR-11" became "FR-8 to FR-10").
- Provenance: every section carries an HTML-comment source tag; a provenance header follows the front matter.
- Code claims: every path:line comes from the base, V2, V3, the invariant probe or the debate files. No source was re-read and nothing was run by the merge.
- New contradictions introduced: none found. Note that FR-11 (no guard edit) agrees with the rejected C-005.
