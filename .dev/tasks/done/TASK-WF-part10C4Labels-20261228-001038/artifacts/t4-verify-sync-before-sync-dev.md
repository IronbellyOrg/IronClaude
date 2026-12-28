argv: make verify-sync
exit code: 2
result: fail
complete: yes
summary: kind=command kept=65 of=280 truncated=no
raw: .dev/evidence/TASK-WF-part10C4Labels-20261228-001038/t4-verify-sync-20261228T002449Z-e51bf789.log sha256=e51bf789eda96592904b9fc99cb2714a904778b9d6386e202f4b8d193a3371e9 bytes=12601 lines=280 redactions=0
@@ raw 1-20 sha256=ad7963fb44c653160309ff431afb103c6087a230e03e1c8baf575eaabd5085dc
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
  ✅ ccsession-tag
  ✅ confidence-check
  ✅ sc-adversarial-protocol
  ✅ sc-auggie-review-protocol
  ✅ sc-bare-review
  ✅ sc-brainstorm-protocol
  ⚠️  DIFFERS: sc-cleanup-audit-protocol
      Only in .claude/skills/sc-cleanup-audit-protocol/templates: finding-profile.md
  ✅ sc-cli-eval-protocol
  ✅ sc-closeout-protocol
  ⚠️  DIFFERS: sc-coordinator-protocol
      Only in .claude/skills/sc-coordinator-protocol/templates: entry.md
  ✅ sc-crash-recovery
  ✅ sc-decide-protocol
  ⚠️  DIFFERS: sc-git-protocol
      Files src/superclaude/skills/sc-git-protocol/scripts/vcs.py and .claude/skills/sc-git-protocol/scripts/vcs.py differ
      Files src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py and .claude/skills/sc-git-protocol/scripts/vcs_plan.py differ
@@ raw 211-215 sha256=553762c9a8b926ba4d0f14ebafd643381e4a7f142ad64b5f1154d667603e5e7c
  ✅ pragmatic-subagent.js
  ✅ coordinator-project-guard.py
  ❌ MISSING in src/superclaude/hooks/scripts/: freshness-file-changed.sh (not distributable!)

=== Templates ===
@@ raw 241-280 sha256=c3c2ba2f8826554577b502f1240b1e38058ac44a0184608e09c98e3247f6a2f2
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
