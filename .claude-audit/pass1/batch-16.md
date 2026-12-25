# Batch 16 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/troubleshoot/fixtures/assertions/A7/nonio/neg.md` — validator fixture A7, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob `assertions/A*/*/*.md`)
- `tests/troubleshoot/fixtures/assertions/A7/nonio/pos.md` — validator fixture A7, expects `run_site_unresolved` (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob)
- `tests/troubleshoot/fixtures/assertions/A8/io/neg.md` — validator fixture A8, IO domain, expects no flag (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob)
- `tests/troubleshoot/fixtures/assertions/A8/io/pos.md` — validator fixture A8, expects `ci_verdict_unobserved` (referenced by: tests/troubleshoot/test_validator_assertions.py:44 by name, and :19 by glob)
- `tests/troubleshoot/fixtures/assertions/A8/nonio/neg.md` — validator fixture A8, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob)
- `tests/troubleshoot/fixtures/assertions/A8/nonio/pos.md` — validator fixture A8, expects `ci_verdict_unobserved` (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob)
- `tests/troubleshoot/fixtures/assertions/A9/io/neg.md` — validator fixture A9, IO domain, expects no flag (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob)
- `tests/troubleshoot/fixtures/assertions/A9/io/pos.md` — validator fixture A9, expects `probe_suspect` (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob)
- `tests/troubleshoot/fixtures/assertions/A9/nonio/neg.md` — validator fixture A9, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob)
- `tests/troubleshoot/fixtures/assertions/A9/nonio/pos.md` — validator fixture A9, expects `probe_suspect` (referenced by: tests/troubleshoot/test_validator_assertions.py:19, folder glob)
- `tests/troubleshoot/fixtures/assertions/C1/io/neg-boundary.md` — calibrator fixture C1 at the 0.50 boundary, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob `assertions/C*/*/*.md`)
- `tests/troubleshoot/fixtures/assertions/C1/io/neg.md` — calibrator fixture C1, IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C1/io/pos.md` — calibrator fixture C1, expects `headline_definite_low_confidence` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:35 by name, and :17 by glob)
- `tests/troubleshoot/fixtures/assertions/C1/nonio/neg-boundary.md` — calibrator fixture C1 at the 0.50 boundary, non-IO domain (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C1/nonio/neg.md` — calibrator fixture C1, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C1/nonio/pos.md` — calibrator fixture C1, expects `headline_definite_low_confidence` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C2/io/neg.md` — calibrator fixture C2, IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C2/io/pos.md` — calibrator fixture C2, expects `unproven_exclusion:auth-denied` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:42 by name, and :17 by glob)
- `tests/troubleshoot/fixtures/assertions/C2/nonio/neg.md` — calibrator fixture C2, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C2/nonio/pos.md` — calibrator fixture C2, expects `unproven_exclusion:retry-exhausted` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C3/io/neg.md` — calibrator fixture C3, IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C3/io/pos.md` — calibrator fixture C3, expects `control_unproven` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C3/nonio/neg.md` — calibrator fixture C3, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C3/nonio/pos.md` — calibrator fixture C3, expects `control_unproven` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C3b/io/neg.md` — calibrator fixture C3b, IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C3b/io/pos.md` — calibrator fixture C3b, expects `locus_unknown` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C3b/nonio/neg.md` — calibrator fixture C3b, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C3b/nonio/pos.md` — calibrator fixture C3b, expects `locus_unknown` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C4/io/neg.md` — calibrator fixture C4, IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C4/io/pos.md` — calibrator fixture C4, expects `no_prereg_falsifier` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C4/nonio/neg.md` — calibrator fixture C4, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C4/nonio/pos.md` — calibrator fixture C4, expects `no_prereg_falsifier` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C5/io/neg.md` — calibrator fixture C5, timestamp inside tolerance, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C5/io/pos-late.md` — calibrator fixture C5, timestamp 1 second past tolerance, expects `timestamp_invalid` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C5/io/pos.md` — calibrator fixture C5, timestamp far too late, expects `timestamp_invalid` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C5/nonio/neg.md` — calibrator fixture C5, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C5/nonio/pos-late.md` — calibrator fixture C5, non-IO, 1 second past tolerance, expects `timestamp_invalid` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C5/nonio/pos.md` — calibrator fixture C5, non-IO, expects `timestamp_invalid` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C6/io/neg.md` — calibrator fixture C6, IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C6/io/pos.md` — calibrator fixture C6, expects `bracket_unproven` and `uncited` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:49 by name, and :17 by glob)
- `tests/troubleshoot/fixtures/assertions/C6/nonio/neg.md` — calibrator fixture C6, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C6/nonio/pos.md` — calibrator fixture C6, non-IO, expects `bracket_unproven` and `uncited` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C7/io/neg.md` — calibrator fixture C7, IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C7/io/pos.md` — calibrator fixture C7, expects `uncited` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:57 by name, and :17 by glob)
- `tests/troubleshoot/fixtures/assertions/C7/nonio/neg.md` — calibrator fixture C7, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C7/nonio/pos.md` — calibrator fixture C7, non-IO, expects `uncited` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C8/io/neg.md` — calibrator fixture C8, IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C8/io/pos-empty-status.md` — calibrator fixture C8, cites a row with empty status, expects `behaviour-cite: missing` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)
- `tests/troubleshoot/fixtures/assertions/C8/io/pos.md` — calibrator fixture C8, no citation, expects `behaviour-cite: missing` (referenced by: tests/troubleshoot/test_calibrator_assertions.py:60 by name, and :17 by glob)
- `tests/troubleshoot/fixtures/assertions/C8/nonio/neg.md` — calibrator fixture C8, non-IO domain, expects no flag (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, folder glob)

## Add to .gitignore

(none)

## Remaining / Not Audited

- None. Method note: the first 12 to 14 lines of all 50 files were read. All 50 share one loader, so the reference check was done once per loader, not once per file: the two test files were read in full, and the fixture parser they call (`load_fixture`, tests/troubleshoot/_assertions.py:665) was located by search, not read through. The tests were not run. Literal search for `fixtures/assertions|pos-late|neg-boundary|pos-empty-status` in `src/`, `docs/`, `scripts/`, `plugins/`, `.github/`, `Makefile`, `pyproject.toml`: 0 matches, so the only users are the two test files. No Python files in this batch, so no wiring check applied.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
