argv: make verify-sync
exit code: 2
result: fail
complete: yes
summary: kind=command kept=70 of=322 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Request-20261227-195541/t4-verify-sync-20261227T202829Z-d65005fe.log sha256=d65005feff5c93f1119eda10ee60fd0bfe8c79f4cbe1f17be2156f50c3a18511 bytes=19158 lines=322 redactions=0
@@ raw 1-20 sha256=564a02c1ce0f0a5f19cf4b250ec00903fe1c221ca59b51f48faada1e27de6d41
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
  ⚠️  DIFFERS: ccsession-tag
      Files src/superclaude/skills/ccsession-tag/README.md and .claude/skills/ccsession-tag/README.md differ
  ✅ confidence-check
  ✅ sc-adversarial-protocol
  ⚠️  DIFFERS: sc-auggie-review-protocol
      Files src/superclaude/skills/sc-auggie-review-protocol/SKILL.md and .claude/skills/sc-auggie-review-protocol/SKILL.md differ
      Files src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md and .claude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md differ
  ✅ sc-bare-review
  ✅ sc-brainstorm-protocol
  ⚠️  DIFFERS: sc-cleanup-audit-protocol
      Files src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md and .claude/skills/sc-cleanup-audit-protocol/SKILL.md differ
      Files src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md and .claude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md differ
      Files src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md and .claude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md differ
      Files src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md and .claude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md differ
      Files src/superclaude/skills/sc-cleanup-audit-protocol/rules/verification-protocol.md and .claude/skills/sc-cleanup-audit-protocol/rules/verification-protocol.md differ
      Files src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh and .claude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh differ
      Only in .claude/skills/sc-cleanup-audit-protocol/templates: finding-profile.md
@@ raw 67-71 sha256=4e2377c47ce5d28f27892187676c766cae2fce70c6d860cda7c86377f3c284c6
  ⚠️  DIFFERS: sc-iteration-plan-protocol
      Files src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md and .claude/skills/sc-iteration-plan-protocol/SKILL.md differ
      Files src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json and .claude/skills/sc-iteration-plan-protocol/data/error-codes.json differ
      Files src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json and .claude/skills/sc-iteration-plan-protocol/data/vocabulary.json differ
      Files src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py and .claude/skills/sc-iteration-plan-protocol/scripts/iterplan.py differ
@@ raw 253-257 sha256=980040fe86afebb939a5bf171c218cc4a9ef5f786fa310e6a5a589fc4928026a
  ⚠️  DIFFERS: worker-stop-guard.sh
  ✅ pragmatic-subagent.js
  ❌ MISSING in .claude/hooks/: coordinator-project-guard.py (run 'make sync-dev')

=== Templates ===
@@ raw 283-322 sha256=828a982c886a4db8dbf4b298473006f8e38771dac5de545730cf874d1dec83dc
  ✅ modularization-template-review/qa-task-research-alignment_report_template.md
  ✅ modularization-template-review/analyst-synthesis-review_report_template.md
  ✅ modularization-template-review/research-notes_template.md
  ✅ modularization-template-review/synthetic-dnsp-finding.contract
  ✅ modularization-template-review/INDEX.md
  ✅ modularization-template-review/qa-task-validation-structure_report_template.md
  ✅ modularization-template-review/qa-cross-source-contradictions_template.md
  ✅ modularization-template-review/track-scope-map_template.md
  ✅ modularization-template-review/claim-evidence-matrix_template.md
  ✅ modularization-template-review/qa-inventory_report_template.md
  ✅ modularization-template-review/analyst-coverage-matrix_template.md
  ✅ modularization-template-review/codebase-research_template.md
  ✅ modularization-template-review/analyst-completeness_report_template.md
  ✅ modularization-template-review/analyst-gap-analysis_template.md
  ✅ modularization-template-review/qa-lens_report_template.md
  ✅ modularization-template-review/qa-consolidated-findings_template.md
  ✅ modularization-template-review/qa-task-validation-b2_report_template.md
  ✅ modularization-template-review/qa-research-gap_report_template.md
  ✅ modularization-template-review/qa-research-evidence_report_template.md
  ✅ modularization-template-review/qa-qualitative-operational_report_template.md
  ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
  ✅ modularization-template-review/analyst-cross-validation_report_template.md
  ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
  ✅ modularization-template-review/pipeline-complete_report_template.md
  ✅ modularization-template-review/qa-source-fidelity_template.md
  ✅ modularization-template-review/qa-research-depth_report_template.md
  ✅ modularization-template-review/web-research_template.md

=== Output styles ===
  ✅ pragmatic-helper.md
  ⚠️  DIFFERS: pragmatic.md

=== Installer Registration ===
  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/. A file deleted or renamed in src/ must be removed from .claude/ by hand.
make: *** [Makefile:163: verify-sync] Error 1
