argv: make verify-sync
exit code: 2
result: fail
complete: yes
summary: kind=command kept=60 of=277 truncated=no
raw: .dev/evidence/TASK-WF-part04Request-20261227-104709/t5-verify-sync-20261227T111453Z-3addd05a.log sha256=3addd05a35767601d3ad33fd4d6f8767cce222aed79e4bbab699e5bba5bb0a6b bytes=11941 lines=277 redactions=0
@@ raw 1-20 sha256=f93b0271622cede91408fe819bc089d954bdb6deea27746f8395b8dd86346085
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
  ⚠️  DIFFERS: ccsession-tag
      Files src/superclaude/skills/ccsession-tag/README.md and .claude/skills/ccsession-tag/README.md differ
  ✅ confidence-check
  ✅ sc-adversarial-protocol
  ✅ sc-auggie-review-protocol
  ✅ sc-bare-review
  ✅ sc-brainstorm-protocol
  ✅ sc-cleanup-audit-protocol
  ✅ sc-cli-eval-protocol
  ✅ sc-closeout-protocol
  ⚠️  DIFFERS: sc-coordinator-protocol
      Files src/superclaude/skills/sc-coordinator-protocol/SKILL.md and .claude/skills/sc-coordinator-protocol/SKILL.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/chain.md and .claude/skills/sc-coordinator-protocol/refs/chain.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md and .claude/skills/sc-coordinator-protocol/refs/closeout.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md and .claude/skills/sc-coordinator-protocol/refs/merge-gate.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md and .claude/skills/sc-coordinator-protocol/refs/orca-guide.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md and .claude/skills/sc-coordinator-protocol/refs/plan-approval.md differ
@@ raw 238-277 sha256=13fe251878718069325dc49446caef81a03bcc7777d900e0b5c5d5a919422987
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

❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/.
make: *** [Makefile:193: verify-sync] Error 1
