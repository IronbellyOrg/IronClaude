argv: bash -c 'make sync-dev && make verify-sync'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=60 of=256 truncated=no
raw: .dev/evidence/TASK-WF-part11PlanSource-20261227-053922/t3-sync-20261227T054845Z-34e70803.log sha256=34e7080378fd4b2f0b532df8b26a6919781a27d8329dc728f1bb62668ea78b10 bytes=8230 lines=256 redactions=0
@@ raw 1-20 sha256=5ff8513040ed904dac09178a921c11a7072fee897d35afa23eedb86cd7f54dde
🔄 Syncing src/superclaude/ → .claude/ for local development...
✅ Sync complete.
   Skills:   38 directories
   Agents:    67 files
   Commands:  46 files
   Hooks:     22 files
   Templates: 51 files
   Output styles: 2 files
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
  ✅ ccsession-tag
  ✅ confidence-check
  ✅ sc-adversarial-protocol
  ✅ sc-auggie-review-protocol
  ✅ sc-bare-review
  ✅ sc-brainstorm-protocol
  ✅ sc-cleanup-audit-protocol
  ✅ sc-cli-eval-protocol
  ✅ sc-closeout-protocol
@@ raw 217-256 sha256=3ae1d0789da558531591661ece945e54a8d8aa26d0cb2fe3e4d3fcd8cd965e97
  ✅ modularization-template-review/qa-fix-summary_template.md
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
  ✅ pragmatic.md

=== Installer Registration ===
  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
