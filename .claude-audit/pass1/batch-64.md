# Batch 64 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/skills/sc-bare-review/SKILL.md` — delegate-only skill that says `/sc:troubleshoot`, `/sc:reflect` and others invoke it, but grep `sc-bare-review` in `src/superclaude/{commands,agents,core}` and other skills finds no caller (only `skills/ccsession-tag/MODEL-TIERS.md:54`); tests still name it.
- [ ] `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md` — second copy of `src/superclaude/cli/swarm/lenses/templates/bare-review-output.md`; the lens reads its own copy (`cli/swarm/lenses/bare_review.py:35`), and its own SKILL.md names no `refs/` file (grep `refs/|templates/`: 0).

## Keep (verified legitimate)

- `src/superclaude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` — scoring algorithm for the adversarial skill (referenced by: src/superclaude/skills/sc-adversarial-protocol/SKILL.md:272; tests/adversarial/test_scoring_contract_376.py:293)
- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` — protocol behind `/sc:auggie-review` (referenced by: src/superclaude/commands/auggie-review.md:73)
- `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md` — prompt templates loaded in wave 2 (referenced by: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:154)
- `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md` — remediation offer text (referenced by: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:324; tests/cli/reflect/test_remediation_source_template.py:19)
- `src/superclaude/skills/sc-auggie-review-protocol/refs/severity-rubric.md` — severity grading rules (referenced by: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:223; src/superclaude/pr_submit/severity_router.py:4)
- `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` — protocol behind `/sc:brainstorm` (referenced by: src/superclaude/commands/brainstorm.md:144)
- `src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md` — enrichment and handoff rules (referenced by: src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:176; tests/skills/test_brainstorm_protocol.py:46)
- `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md` — question banks and domain taxonomy (referenced by: src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:119)
- `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` — protocol behind `/sc:cleanup-audit` (referenced by: src/superclaude/commands/cleanup-audit.md:85; tests/skills/test_codegraph_adoption.py:25)
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md` — the 5 dynamic-loading patterns (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md:90)
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md` — Pass 1 rules, loaded from `rules/` by folder (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:67; tests/unit/test_cli_install.py:194)
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md` — Pass 2 rules, loaded from `rules/` by folder, not named by file name (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:67; tests/unit/test_cli_install.py:195)
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md` — Pass 3 rules, loaded from `rules/` by folder, not named by file name (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:67; tests/unit/test_cli_install.py:196)
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/verification-protocol.md` — evidence rules per recommendation type, loaded from `rules/` by folder (referenced by: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:67; tests/unit/test_cli_install.py:197)
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/batch-report.md` — batch report template (referenced by: src/superclaude/agents/audit-analyzer.md:143; tests/unit/test_cli_install.py:199)
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md` — final report template (referenced by: src/superclaude/agents/audit-consolidator.md:129)
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md` — Pass 2 and 3 per-file profile format; no file names it, kept by skill-folder convention (referenced by: tests/unit/test_cli_install.py:201)
- `src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md` — pass summary template (referenced by: src/superclaude/agents/audit-consolidator.md:128)
- `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` — protocol behind `/sc:cli-eval` (referenced by: src/superclaude/commands/cli-eval.md:72)
- `src/superclaude/skills/sc-cli-eval-protocol/refs/create-pipeline.md` — create-branch step detail (referenced by: src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:70)
- `src/superclaude/skills/sc-cli-eval-protocol/refs/eval-contracts.md` — map of eval contract sources (referenced by: src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:72)
- `src/superclaude/skills/sc-cli-eval-protocol/refs/integration-map.md` — exact reuse-invocation syntax (referenced by: src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:71)
- `src/superclaude/skills/sc-cli-eval-protocol/refs/run-pipeline.md` — run-branch step detail (referenced by: src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:124; tests/skills/test_worker_contract.py:3230)
- `src/superclaude/skills/sc-cli-eval-protocol/templates/run-report.md` — operator run report template (referenced by: src/superclaude/skills/sc-cli-eval-protocol/refs/run-pipeline.md:70)
- `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` — licence and source record of the adopted files (referenced by: src/superclaude/skills/sc-closeout-protocol/SKILL.md:16; tests/identity/test_no_typed_names.py:28)
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md` — protocol behind `/sc:closeout` (referenced by: src/superclaude/commands/closeout.md:89)
- `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md` — how the verdict is judged (referenced by: src/superclaude/skills/sc-closeout-protocol/SKILL.md:34)
- `src/superclaude/skills/sc-closeout-protocol/refs/result.md` — result block fields (referenced by: src/superclaude/skills/sc-closeout-protocol/SKILL.md:35)
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` — status words and fixed sentences, read at run time (referenced by: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:65)
- `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` — names no output may contain, read at run time (referenced by: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:64; tests/skills/test_closeout_protocol.py:40)
- `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` — note posted for a done verdict (referenced by: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:803)
- `src/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md` — verdict stub the model fills (referenced by: src/superclaude/skills/sc-closeout-protocol/SKILL.md:37; tests/skills/test_closeout_protocol.py:3768)
- `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md` — note posted for a not-done verdict (referenced by: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:820)
- `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md` — precedent comment template (referenced by: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1189)
- `src/superclaude/skills/sc-closeout-protocol/templates/result.md` — fixed shape of the result block (referenced by: src/superclaude/skills/sc-closeout-protocol/SKILL.md:40)
- `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` — protocol behind `/sc:coordinator` (referenced by: src/superclaude/commands/coordinator.md:60; tests/commands/test_coordinator_command.py:74)
- `src/superclaude/skills/sc-coordinator-protocol/refs/chain.md` — wave 4 ref, declared placeholder awaiting issue 716 (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:28; tests/skills/test_coordinator_protocol.py:663)
- `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md` — wave 8 ref, declared placeholder awaiting issue 716 (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:32)
- `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` — wave 7 ref, declared placeholder awaiting issue 716 (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31)
- `src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md` — wave 0 guide-loading rules, built (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:23)
- `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md` — wave 3 ref, declared placeholder awaiting issue 716 (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:27)
- `src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md` — wave 6 ref, declared placeholder awaiting issue 716 (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:30)
- `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` — wave 9 result block, built (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:33)
- `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md` — wave 2 ref, declared placeholder awaiting issue 716 (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:26; tests/skills/test_coordinator_protocol.py:403)
- `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md` — wave 1 ref, declared placeholder awaiting issue 716 (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:25)
- `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` — wave 5 Decide step, built (referenced by: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:29; tests/skills/test_coordinator_decide_step.py:62)
- `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md` — work report entry stub (referenced by: src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:7; tests/skills/test_coordinator_protocol.py:23)
- `src/superclaude/skills/sc-coordinator-protocol/templates/escalation.md` — escalation stub (referenced by: src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:4; tests/skills/test_coordinator_protocol.py:21)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 25 lines of all 50 files were read. Greps covered `src/`, `tests/`, `docs/`, `scripts/` and `plugins/`; `.dev/` was not searched. The two copies of `bare-review-output.md` were not compared byte for byte.

## Summary

- DELETE: 0 | REVIEW: 2 | KEEP: 48 | .gitignore: 0
