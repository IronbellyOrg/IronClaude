argv: make verify-sync
exit code: 2
result: fail
complete: yes
summary: kind=command kept=60 of=261 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/t6-verify-sync-20261227T084206Z-4de61c73.log sha256=4de61c7343562373f226415f8eec2f9ce4ae253790223cffce6576f500c9b0e9 bytes=9761 lines=261 redactions=0
@@ raw 1-20 sha256=b6c4fff6be4d6e558df0a9208478bd3be0008592965a55d654a978602f1f4ada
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
  ✅ sc-coordinator-protocol
  ⚠️  DIFFERS: sc-crash-recovery
      Files src/superclaude/skills/sc-crash-recovery/SKILL.md and .claude/skills/sc-crash-recovery/SKILL.md differ
      Only in src/superclaude/skills/sc-crash-recovery/refs: git-guard.md
      Files src/superclaude/skills/sc-crash-recovery/refs/investigators.md and .claude/skills/sc-crash-recovery/refs/investigators.md differ
      Files src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh and .claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh differ
      Only in src/superclaude/skills/sc-crash-recovery/scripts: guarded_git.sh
@@ raw 222-261 sha256=13fe251878718069325dc49446caef81a03bcc7777d900e0b5c5d5a919422987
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
