argv: make verify-sync
exit code: 2
result: fail
complete: yes
summary: kind=command kept=60 of=269 truncated=no
raw: .dev/evidence/TASK-WF-part08PlanSource-20261227-092649/t2-sync-20261227T094306Z-1b8eaf8d.log sha256=1b8eaf8dd238d1fd6f25648f94a2b5f16a975e200c93700435e691f601353148 bytes=10897 lines=269 redactions=0
@@ raw 1-20 sha256=b126a2285e82b53bea26d604d7ce718bd92fb10f33335860e6368476c001cdbd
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
  ⚠️  DIFFERS: sc-coordinator-protocol
      Files src/superclaude/skills/sc-coordinator-protocol/SKILL.md and .claude/skills/sc-coordinator-protocol/SKILL.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/chain.md and .claude/skills/sc-coordinator-protocol/refs/chain.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md and .claude/skills/sc-coordinator-protocol/refs/closeout.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md and .claude/skills/sc-coordinator-protocol/refs/merge-gate.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md and .claude/skills/sc-coordinator-protocol/refs/orca-guide.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md and .claude/skills/sc-coordinator-protocol/refs/plan-approval.md differ
      Files src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md and .claude/skills/sc-coordinator-protocol/refs/pull-request.md differ
@@ raw 230-269 sha256=a72038cd55675d3a5afc24bb8061a2b81f7613a47c35b708c7a9bc5255b3457b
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

❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/.
make: *** [Makefile:193: verify-sync] Error 1
