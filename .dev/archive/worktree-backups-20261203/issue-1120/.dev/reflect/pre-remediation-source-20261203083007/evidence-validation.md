# Evidence Validation Report (returned by evidence-validator, persisted by the orchestrator)

**Report under validation**: REPORT.md.draft (mtime 2026-12-03T09:04:49Z) | **Timestamp**: 2026-12-03T09:04:54Z
**Total citations re-read**: 36 (15 Evidence + 21 inferred-requirement rows) | **Verified**: 36 | **Dropped**: 0 | **Passed through (command)**: 0
**Suggested report status**: success for citations (citation-only run, no assertions_path, so no A-rule table; the review verdict FAIL is a plan verdict, separate from the report status)

## Verified

- Evidence section: 15 of 15 verified by full re-read (plan:50, :54, :86, :89, :48, :30, :126; source.md:29, :30, :34; test:621, :636; Makefile:50; pyproject.toml:210; branch-landed.sh:191).
- Inferred requirements: 21 of 21; every quote is a verbatim substring of its cited source.md line (lines 7, 11, 12, 13, 17, 19, 21, 26, 27, 28, 29, 30, 31, 32, 33); `\|\|` in INF-004 is an escaped `||`.
- Findings-table citations: B1 (plan:50, :54, :86, :89, source.md:30, test:621, :636), B2 (plan:48, plan:42, source.md:29), M1 (plan:30, test:636, squash signature at test:626-630 has no date or message parameter), M2 (source.md:34, Makefile:48-50, pyproject.toml:55 and :210, `.github/workflows/test.yml:104-106` runs `ruff format --check src/ tests/`, no mypy invocation in Makefile or workflows), M3 (docs/designs/sc-closeout.md:332 holds both "later than that comment" and "A reopened time after the comment"; plan:123 names the first phrase only).

## Dropped citations

None. Method: every cited line read in full, each quote compared with the line text, and each line checked for supporting the claim made for it.

## Dropped Pass 2 rows

None. Recomputed values unchanged: coverage_pct_union 15/21 = 0.7143; unmapped_requirements_union = INF-008, 010, 012, 017, 019, 020.

## Findings for the parent

1. citations_total 35 did not match the validator's count of 36 (15 + 21): header, revalidated count and the inferred fraction (3/36 = 0.08) corrected by the orchestrator before finalizing.
2. Verdict FAIL is supported by adversarial/merged-output.md (B1 Blocking (Decision), B2 Blocking (Missing)); counts Blocking 2, Medium 3, Note 11 match the card.
3. The card's Adherence summary says 3 spans outside the matrix but its N7 lists 2; the report follows N7 (not a citation defect).
4. M3's "later than" grep paraphrase and M2's plan:125 (the "Acceptance criteria:" header; the checks sit at plan:127-128) are loose wording, kept.
5. The header `status: success` is the run status; downstream consumers must read the verdict and `finding_counts.blocking`, not the status, as the pass signal.

Not evaluated: A1 to A10 (no assertions_path). No repo-rule violation visible.
