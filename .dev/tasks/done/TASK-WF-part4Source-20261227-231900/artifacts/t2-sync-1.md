argv: bash -c 'make sync-dev && make verify-sync'
exit code: 2
result: fail
complete: yes
summary: kind=command kept=65 of=258 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-231900/t2-sync-1-20261227T233030Z-568bf28a.log sha256=568bf28adf6f9de55087e35c714ae6d0b8773012259d5ddb6e95d113c6d3987d bytes=8502 lines=258 redactions=0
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
@@ raw 189-193 sha256=553762c9a8b926ba4d0f14ebafd643381e4a7f142ad64b5f1154d667603e5e7c
  ✅ pragmatic-subagent.js
  ✅ coordinator-project-guard.py
  ❌ MISSING in src/superclaude/hooks/scripts/: freshness-file-changed.sh (not distributable!)

=== Templates ===
@@ raw 219-258 sha256=c3c2ba2f8826554577b502f1240b1e38058ac44a0184608e09c98e3247f6a2f2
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

❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/. A file deleted or renamed in src/ must be removed from .claude/ by hand.
make: *** [Makefile:163: verify-sync] Error 1
