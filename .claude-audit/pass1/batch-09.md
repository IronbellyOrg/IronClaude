# Batch 09 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

Method note: I read the first 10 to 30 lines of all 50 files, not a sample. Reference searches covered `src/`, `tests/`, `scripts/`, `docs/` and `.github/`. I did not search `.dev/`, and I did not search `plugins/` for the two Need Decision files. I had no shell, so I ran no tests and no byte-level comparison of files.

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md` — Skill behind `/sc:validate-tests` (activated at src/superclaude/commands/validate-tests.md:112). Its default target `tests/sc-task/` (SKILL.md:24,47,311) does not exist (glob `tests/sc-task/**`: 0 files), so it describes inputs that are gone.
- [ ] `src/superclaude/templates/documents/release-spec-template.md` — Installed release spec template. Near-duplicate of `src/superclaude/examples/release-spec-template.md`, the copy the commands name (src/superclaude/commands/spec-panel.md:220); the two already differ at line 8. Only reference: tests/unit/test_cli_install.py:303.

## Keep (verified legitimate)

- `src/superclaude/skills/sc-release-testing-protocol/refs/fix.md` — wave 3 fix-authoring rules (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:26)
- `src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md` — wave 2 helper-agent briefing (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:25)
- `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md` — wave 1 promotion refusals and waits (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:23)
- `src/superclaude/skills/sc-release-testing-protocol/refs/record.md` — wave 4 record and verdict rules (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:28)
- `src/superclaude/skills/sc-release-testing-protocol/refs/result.md` — meaning of each result-block key (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:27)
- `src/superclaude/skills/sc-release-testing-protocol/refs/run.md` — waves 2 to 4 row running and grading (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:24)
- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` — table of release test rows (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:29; docs/testing/release/README.md:5)
- `src/superclaude/skills/sc-release-testing-protocol/templates/evidence.md` — stub of one row's evidence file (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:34; refs/run.md:16)
- `src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md` — body template of the candidate parent issue (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:30)
- `src/superclaude/skills/sc-release-testing-protocol/templates/record.md` — Release Candidate Record template (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:32)
- `src/superclaude/skills/sc-release-testing-protocol/templates/result.md` — fixed shape of the result block (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:33; refs/result.md:3)
- `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md` — body template of one test issue (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:31)
- `src/superclaude/skills/sc-release-testing-protocol/templates/waiver.md` — stub of the owner waiver comment (referenced by: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:35)
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` — skill behind `/sc:spec-panel-stoprule` (referenced by: src/superclaude/commands/spec-panel-stoprule.md:14)
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` — known-answer test claims for the grader (referenced by: src/superclaude/cli/review/grader_eval/batches.py:24; freeze.py:54)
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` — frozen rule for what counts as blocking (referenced by: src/superclaude/cli/review/grader_eval/batches.py:23; freeze.py:53)
- `tests/audit/fixtures/execution_context/evidence_bound_bare_path.md` — fixture that must fail the evidence check (referenced by: tests/audit/test_evidence_bound_tb_add_8.py:27)
- `tests/audit/fixtures/execution_context/evidence_bound_file_line.md` — fixture that must pass with a file:line citation (referenced by: tests/audit/test_evidence_bound_tb_add_8.py:28)
- `tests/audit/fixtures/execution_context/evidence_bound_justified_absence.md` — fixture that must pass with a justified absence (referenced by: tests/audit/test_evidence_bound_tb_add_8.py:29)
- `tests/audit/fixtures/execution_context/fully_populated.md` — fixture with all three header bullets (referenced by: tests/audit/test_execution_context_full.py:16)
- `tests/audit/fixtures/execution_context/hidden_input_leak.md` — negative fixture, header leaks file paths (referenced by: tests/audit/test_hidden_input_guard.py:57)
- `tests/audit/fixtures/execution_context/minimal_buildrequest.md` — fixture of the reduced header form (referenced by: tests/audit/test_execution_context_minimal_buildrequest.py:18)
- `tests/audit/fixtures/fix-cycles-rule.txt` — pinned text of the fix-cycles rule (referenced by: tests/audit/test_dnsp_all_agents_fail_bypass.py:71)
- `tests/audit/fixtures/hidden_input_guard/header_empty_done.md` — baseline fixture for the byte-identical check (referenced by: tests/audit/test_hidden_input_guard.py:52)
- `tests/audit/fixtures/hidden_input_guard/header_populated_done.md` — twin fixture for the byte-identical check (referenced by: tests/audit/test_hidden_input_guard.py:53)
- `tests/audit/fixtures/hidden_input_guard/populated_done_inventory.md` — synthetic inventory the twin represents (referenced by: tests/audit/test_hidden_input_guard.py:54)
- `tests/audit/fixtures/nfr_conv_6/full_fields.md` — fixture with every per-item field filled (referenced by: tests/audit/test_nfr_conv_6_self_contained.py:30)
- `tests/audit/fixtures/nfr_conv_6/stripped.md` — negative fixture with one field removed (referenced by: tests/audit/test_nfr_conv_6_self_contained.py:31)
- `tests/audit/fixtures/nfr_conv_9/inherited_verdict_no_semantic.md` — review report fixture that must be flagged (referenced by: tests/audit/test_nfr_conv_9_zero_trust.py:67)
- `tests/audit/fixtures/nfr_conv_9/inherited_verdict_with_semantic.md` — review report fixture that must not be flagged (referenced by: tests/audit/test_nfr_conv_9_zero_trust.py:68)
- `tests/audit/fixtures/nfr_conv_9/one_important_finding.md` — report fixture whose verdict must be FAIL (referenced by: tests/audit/test_nfr_conv_9_zero_trust.py:65)
- `tests/audit/fixtures/nfr_conv_9/one_low_finding.md` — report fixture whose verdict must be PASS with notes (referenced by: tests/audit/test_nfr_conv_9_zero_trust.py:64)
- `tests/audit/fixtures/nfr_conv_9/zero_findings_baseline.md` — clean PASS report fixture (referenced by: tests/audit/test_nfr_conv_9_zero_trust.py:66)
- `tests/ci_support/timings.json` — per-file test timings used to split CI into shards (referenced by: scripts/ci_selection.py:332; tests/ci_support/record.py:235)
- `tests/ci_support/trials/S-01.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; .github/workflows/ci-trial.yml:72 pattern `S-[0-9][0-9].txt`)
- `tests/ci_support/trials/S-02.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; .github/workflows/ci-trial.yml:72)
- `tests/ci_support/trials/S-03.txt` — smallest CI trial batch, the workflow default (referenced by: .github/workflows/ci-trial.yml:28)
- `tests/ci_support/trials/S-04.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; .github/workflows/ci-trial.yml:72)
- `tests/ci_support/trials/S-05.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; .github/workflows/ci-trial.yml:72)
- `tests/ci_support/trials/S-06.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; .github/workflows/ci-trial.yml:72)
- `tests/ci_support/trials/S-07.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; .github/workflows/ci-trial.yml:72)
- `tests/ci_support/trials/S-08.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; .github/workflows/ci-trial.yml:72)
- `tests/ci_support/trials/S-09.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; .github/workflows/ci-trial.yml:72)
- `tests/ci_support/trials/S-10.txt` — saved CI trial batch list (referenced by: scripts/ci_selection.py:1526 folder loader; tests/ci_support/test_trial_manifests.py:1)
- `tests/cli/eval/fixtures/coverage_gate/settings_complete.json` — settings fixture with three covered hook matchers (referenced by: tests/cli/eval/test_coverage_gate_integration.py:50)
- `tests/cli/eval/fixtures/coverage_gate/settings_missing.json` — settings fixture with one uncovered matcher (referenced by: tests/cli/eval/test_coverage_gate_integration.py:51)
- `tests/cli/eval/fixtures/summary_schema/invalid_bad_status.json` — run summary fixture with a bad status value (referenced by: tests/cli/eval/test_summary_schema.py:167)
- `tests/cli/eval/fixtures/summary_schema/invalid_missing_counts_subfield.json` — run summary fixture missing a counts field (referenced by: tests/cli/eval/test_summary_schema.py:178)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

## Summary

- DELETE: 0 | REVIEW: 2 | KEEP: 48 | .gitignore: 0

Not checked: whether the `plugins/superclaude/` mirror holds copies of the two Need Decision files, and how far the two `release-spec-template.md` copies differ beyond the first 25 lines. Neither gap puts a Keep line at risk.
