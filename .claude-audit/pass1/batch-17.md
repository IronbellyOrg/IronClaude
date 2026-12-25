# Batch 17 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete
- [ ] `docs/Templates/__init__.py` — 0-byte file, only file in its folder; no `docs/__init__.py` parent. grep `docs/Templates|docs\.Templates|import plugins` in src/, tests/, scripts/, plugins/, docs/, root files, .github/: 0 matches. Not in wheel/sdist globs (pyproject.toml:73-92). Real templates: `src/superclaude/templates/`.

## Need Decision
- [ ] `plugins/superclaude/__init__.py` — 0-byte package marker in the plugin mirror. No importer (grep `from plugins|import plugins|plugins\.superclaude`: 0 matches in live tree), but shipped in the wheel by `plugins/**` (pyproject.toml:77,82). Purpose unclear.
- [ ] `plugins/superclaude/agents/__init__.py` — 0-byte marker mirroring `src/superclaude/agents/__init__.py`. Nothing imports it; the installer skips `__init__.py` (src/superclaude/cli/install_agents.py:14). Shipped by pyproject.toml:77. Keep or drop is a mirror-policy call.
- [ ] `plugins/superclaude/commands/__init__.py` — 0-byte marker mirroring `src/superclaude/commands/__init__.py`. The folder is a fallback command source (src/superclaude/cli/install_commands.py:154), but no loader of the marker itself was found.
- [ ] `plugins/superclaude/core/__init__.py` — 0-byte marker mirroring `src/superclaude/core/__init__.py`. No importer found; shipped only through the `plugins/**` wheel glob (pyproject.toml:77).
- [ ] `plugins/superclaude/examples/__init__.py` — 0-byte marker mirroring `src/superclaude/examples/__init__.py`. No importer found; the folder holds one markdown file. Shipped by pyproject.toml:77.
- [ ] `plugins/superclaude/hooks/__init__.py` — 0-byte marker mirroring `src/superclaude/hooks/__init__.py`. No importer found; sits beside `hooks.json`. Shipped by pyproject.toml:77.

## Keep (verified legitimate)
- `tests/troubleshoot/fixtures/assertions/C8/nonio/pos-empty-status.md` — calibrator case, empty status cell (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, glob `assertions/C*/*/*.md`)
- `tests/troubleshoot/fixtures/assertions/C8/nonio/pos.md` — calibrator positive case (referenced by: tests/troubleshoot/test_calibrator_assertions.py:17, glob `assertions/C*/*/*.md`)
- `tests/troubleshoot/fixtures/counters/cosmetic-log.txt` — tool-call log for the cosmetic counter (referenced by: tests/troubleshoot/test_cosmetic_counter.py:9)
- `tests/troubleshoot/fixtures/procedures/behaviour/fetched.md` — behaviour table, fetched row (referenced by: tests/troubleshoot/test_behaviour_definition_row.py:18, folder at :12)
- `tests/troubleshoot/fixtures/procedures/behaviour/missing.md` — behaviour table with no rows (referenced by: tests/troubleshoot/test_behaviour_definition_row.py:22, folder at :12)
- `tests/troubleshoot/fixtures/procedures/behaviour/recalled.md` — behaviour table, recalled row (referenced by: tests/troubleshoot/test_behaviour_definition_row.py:19, folder at :12)
- `tests/troubleshoot/fixtures/procedures/differential/table.md` — three differential tables (referenced by: tests/troubleshoot/test_primitive_differential.py:11)
- `tests/troubleshoot/fixtures/procedures/discriminator/io.md` — discriminator form, file-read case (referenced by: tests/troubleshoot/test_discriminator_form.py:17, folder at :12)
- `tests/troubleshoot/fixtures/procedures/discriminator/nonio.md` — discriminator form, message-queue case (referenced by: tests/troubleshoot/test_discriminator_form.py:17, folder at :12)
- `tests/troubleshoot/fixtures/procedures/locus/complete.md` — complete locus card (referenced by: tests/troubleshoot/test_locus_card.py:21)
- `tests/troubleshoot/fixtures/procedures/locus/missing-run-site.md` — locus card without RUN-SITE (referenced by: tests/troubleshoot/test_locus_card.py:29)
- `tests/troubleshoot/fixtures/procedures/locus/no-env.md` — issue text naming no environment (referenced by: tests/troubleshoot/test_locus_card.py:36, opened at :41)
- `tests/troubleshoot/fixtures/procedures/locus/one-env.md` — issue text naming one environment (referenced by: tests/troubleshoot/test_locus_card.py:36, opened at :41)
- `tests/troubleshoot/fixtures/procedures/locus/two-env.md` — runner matrix naming two environments (referenced by: tests/troubleshoot/test_locus_card.py:36, opened at :41)
- `tests/troubleshoot/fixtures/procedures/rows/distinguishing.md` — discriminator rows that differ (referenced by: tests/troubleshoot/test_discriminator_rows.py:27, folder at :15)
- `tests/troubleshoot/fixtures/procedures/rows/exact-only.md` — rows missing the reference pair (referenced by: tests/troubleshoot/test_discriminator_rows.py:36, folder at :15)
- `tests/troubleshoot/fixtures/procedures/rows/indistinguishable.md` — rows flagged indistinguishable (referenced by: tests/troubleshoot/test_discriminator_rows.py:35, folder at :15)
- `tests/troubleshoot/fixtures/procedures/rows/overflow.md` — rows over the cap, truncation case (referenced by: tests/troubleshoot/test_discriminator_rows.py:37, folder at :15)
- `tests/troubleshoot/fixtures/procedures/tasklist/authorized.md` — hard-stop tasklist, authorized case (referenced by: tests/troubleshoot/test_hardstop_verdicts.py:19, folder at :12)
- `tests/troubleshoot/fixtures/procedures/tasklist/no-emitter-no-file.md` — hard-stop tasklist, no emitter (referenced by: tests/troubleshoot/test_hardstop_verdicts.py:20, folder at :12)
- `tests/troubleshoot/fixtures/procedures/tasklist/refused.md` — hard-stop tasklist, rerun refused (referenced by: tests/troubleshoot/test_hardstop_verdicts.py:18, folder at :12)
- `tests/troubleshoot/fixtures/procedures/tasklist/source-only-read.md` — hard-stop tasklist, source-only read (referenced by: tests/troubleshoot/test_hardstop_verdicts.py:21, folder at :12)
- `tests/troubleshoot/fixtures/procedures/verdict-source/conclusion-only.log` — log with only a conclusion line (referenced by: tests/troubleshoot/test_verdict_source.py:23)
- `tests/troubleshoot/fixtures/procedures/verdict-source/marker.log` — log with RESULT markers (referenced by: tests/troubleshoot/test_verdict_source.py:21)
- `tests/troubleshoot/fixtures/procedures/verdict-source/no-marker.log` — log without a RESULT marker (referenced by: tests/troubleshoot/test_verdict_source.py:22)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Astra-A3/REPORT.md` — byte copy of a real troubleshoot report (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:78; listed in MANIFEST line 10)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Astra-A3/diagnosability-tasklist.md` — byte copy of a real tasklist (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:79)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Astra-A3/tier1-observation.md` — byte copy of a real observation file (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:80)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Fable-D3/REPORT.md` — byte copy of a real troubleshoot report (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:71)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/Fable-D3/candidate-fixes.md` — byte copy of a real candidate-fix list (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:72)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/GLM-RUN2/REPORT-RUN2.md` — byte copy of a real run-2 report (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:61)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/GLM-RUN2/candidate-fixes.md` — byte copy of a real candidate-fix list (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:63)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/GLM-RUN2/run2-tier2-root-cause-analyst-calibration.md` — real calibration report (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:58)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/GLM-RUN2/run2-tier2-root-cause-analyst-hypothesis.md` — real hypothesis card (referenced by: tests/troubleshoot/test_inline_fallback_parity.py:59)
- `tests/troubleshoot/fixtures/regression/sysbox-20260918/MANIFEST` — path, sha256, size and source of the 9 regression copies (referenced by: tests/troubleshoot/test_regression_sysbox.py:23)
- `tests/worktree_cleanup/fixtures/README.md` — explains the 7 hand-written replies (referenced by: tests/worktree_cleanup/test_git_facts.py:5; also scanned by `iterdir` at tests/worktree_cleanup/test_facts.py:244)
- `tests/worktree_cleanup/fixtures/gh_issue_view.json` — made-up `gh issue view` reply (referenced by: tests/worktree_cleanup/test_git_facts.py:57)
- `tests/worktree_cleanup/fixtures/gh_pr_list.json` — made-up `gh pr list` reply (referenced by: tests/worktree_cleanup/test_git_facts.py:51)
- `tests/worktree_cleanup/fixtures/gh_pr_view.json` — made-up `gh pr view` reply (referenced by: tests/worktree_cleanup/test_git_facts.py:55)
- `tests/worktree_cleanup/fixtures/orca_reference_list.json` — made-up `orca reference list` reply (referenced by: tests/worktree_cleanup/test_facts.py:54)
- `tests/worktree_cleanup/fixtures/orca_repo_list.json` — made-up `orca repo list` reply (referenced by: tests/worktree_cleanup/test_facts.py:26)
- `tests/worktree_cleanup/fixtures/orca_terminal_list.json` — made-up `orca terminal list` reply (referenced by: tests/worktree_cleanup/test_facts.py:56)
- `tests/worktree_cleanup/fixtures/orca_worktree_ps.json` — made-up `orca worktree ps` reply (referenced by: tests/worktree_cleanup/test_facts.py:36)

## Add to .gitignore
- (none)

## Remaining / Not Audited
- (none) Method note: the first lines of all 50 files were read; the 7 `__init__.py` files are 0 bytes. `.dev/` was not searched. No test was run, so "referenced" means the loader line exists, not that the test passes. Wiring check on the 7 Python files: no trigger (empty files, none in a provider folder).

## Summary
- DELETE: 1 | REVIEW: 6 | KEEP: 43 | .gitignore: 0
