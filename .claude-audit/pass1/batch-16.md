# Batch 16 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/troubleshoot/fixtures/assertions/C5/nonio/neg.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob); pyproject.toml:103
- `tests/troubleshoot/fixtures/assertions/C5/nonio/pos-late.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C5/nonio/pos.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C6/io/neg.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C6/io/pos.md` — tests/troubleshoot/test_calibrator_assertions.py:49
- `tests/troubleshoot/fixtures/assertions/C6/nonio/neg.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C6/nonio/pos.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C7/io/neg.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C7/io/pos.md` — tests/troubleshoot/test_calibrator_assertions.py:57
- `tests/troubleshoot/fixtures/assertions/C7/nonio/neg.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C7/nonio/pos.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C8/io/neg.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C8/io/pos-empty-status.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C8/io/pos.md` — tests/troubleshoot/test_calibrator_assertions.py:60
- `tests/troubleshoot/fixtures/assertions/C8/nonio/neg.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C8/nonio/pos-empty-status.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/assertions/C8/nonio/pos.md` — tests/troubleshoot/test_calibrator_assertions.py:17 (glob)
- `tests/troubleshoot/fixtures/counters/cosmetic-log.txt` — tests/troubleshoot/test_cosmetic_counter.py:9
- `tests/troubleshoot/fixtures/procedures/behaviour/fetched.md` — tests/troubleshoot/test_behaviour_definition_row.py:18 (read at :26)
- `tests/troubleshoot/fixtures/procedures/behaviour/missing.md` — tests/troubleshoot/test_behaviour_definition_row.py:20 (read at :26)
- `tests/troubleshoot/fixtures/procedures/behaviour/recalled.md` — tests/troubleshoot/test_behaviour_definition_row.py:19 (read at :26)
- `tests/troubleshoot/fixtures/procedures/differential/table.md` — tests/troubleshoot/test_primitive_differential.py:11
- `tests/troubleshoot/fixtures/procedures/discriminator/io.md` — tests/troubleshoot/test_discriminator_form.py:17 (read at :24)
- `tests/troubleshoot/fixtures/procedures/discriminator/nonio.md` — tests/troubleshoot/test_discriminator_form.py:17 (read at :24)
- `tests/troubleshoot/fixtures/procedures/locus/complete.md` — tests/troubleshoot/test_locus_card.py:21
- `tests/troubleshoot/fixtures/procedures/locus/missing-run-site.md` — tests/troubleshoot/test_locus_card.py:29
- `tests/troubleshoot/fixtures/procedures/locus/no-env.md` — tests/troubleshoot/test_locus_card.py:36
- `tests/troubleshoot/fixtures/procedures/locus/one-env.md` — tests/troubleshoot/test_locus_card.py:36
- `tests/troubleshoot/fixtures/procedures/locus/two-env.md` — tests/troubleshoot/test_locus_card.py:36
- `tests/troubleshoot/fixtures/procedures/rows/distinguishing.md` — tests/troubleshoot/test_discriminator_rows.py:27 (read at :43)
- `tests/troubleshoot/fixtures/procedures/rows/exact-only.md` — tests/troubleshoot/test_discriminator_rows.py:36
- `tests/troubleshoot/fixtures/procedures/rows/indistinguishable.md` — tests/troubleshoot/test_discriminator_rows.py:35
- `tests/troubleshoot/fixtures/procedures/rows/overflow.md` — tests/troubleshoot/test_discriminator_rows.py:37
- `tests/troubleshoot/fixtures/procedures/tasklist/authorized.md` — tests/troubleshoot/test_hardstop_verdicts.py:19 (read at :27)
- `tests/troubleshoot/fixtures/procedures/tasklist/no-emitter-no-file.md` — tests/troubleshoot/test_hardstop_verdicts.py:20
- `tests/troubleshoot/fixtures/procedures/tasklist/refused.md` — tests/troubleshoot/test_hardstop_verdicts.py:18
- `tests/troubleshoot/fixtures/procedures/tasklist/source-only-read.md` — tests/troubleshoot/test_hardstop_verdicts.py:21
- `tests/troubleshoot/fixtures/procedures/verdict-source/conclusion-only.log` — tests/troubleshoot/test_verdict_source.py:23; tracked despite .gitignore:86
- `tests/troubleshoot/fixtures/procedures/verdict-source/marker.log` — tests/troubleshoot/test_verdict_source.py:21; tracked despite .gitignore:86
- `tests/troubleshoot/fixtures/procedures/verdict-source/no-marker.log` — tests/troubleshoot/test_verdict_source.py:22; tracked despite .gitignore:86
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Astra-A3/REPORT.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:10
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Astra-A3/diagnosability-tasklist.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:8
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Astra-A3/tier1-observation.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:9
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Fable-D3/REPORT.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:6
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Fable-D3/candidate-fixes.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:7
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/GLM-RUN2/REPORT-RUN2.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:2
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/GLM-RUN2/candidate-fixes.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:5
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/GLM-RUN2/run2-tier2-root-cause-analyst-calibration.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:3
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/GLM-RUN2/run2-tier2-root-cause-analyst-hypothesis.md` — tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST:4
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST` — tests/troubleshoot/test_regression_sysbox.py:23; tracked despite .gitignore:31

## Add to .gitignore
- none (the three .log files and MANIFEST are needed; an un-ignore rule would protect them)

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
