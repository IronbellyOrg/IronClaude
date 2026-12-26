argv: bash /tmp/p05-tools/gate.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=65 of=456 truncated=no
raw: .dev/evidence/TASK-WF-plan05GatewayHel-20261226-051104/t7-gate-make-20261226T060010Z-a0d51820.log sha256=a0d51820583b46eca708e0269ad24376992a0c3d796429320cf95fa6778c7f1c bytes=18792 lines=456 redactions=0
@@ raw 1-20 sha256=0cf938bac794e933bcd862a5cf4d19c9c19646f7c6d0274a88b628408d2395da
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
  ✅ [Check 1]: closeout → sc-closeout-protocol
  ✅ [Check 1]: coordinator → sc-coordinator-protocol
  ✅ [Check 1]: decide → sc-decide-protocol
  ✅ [Check 1]: git → sc-git-protocol
  ✅ [Check 1]: graph → sc-graph-protocol
  ✅ [Check 1]: handoff → sc-handoff-protocol
  ✅ [Check 1]: impact → sc-impact-protocol
  ✅ [Check 1]: implement → sc-implement-protocol
  ✅ [Check 1]: init-lite → sc-init-lite-protocol
  ✅ [Check 1]: issue → sc-issue-protocol
  ✅ [Check 1]: iteration-clickup → sc-iteration-clickup-protocol
  ✅ [Check 1]: iteration-plan → sc-iteration-plan-protocol
@@ raw 193-197 sha256=02beae3c50ac5bd0a05d0cbcfa0992717b3dbd28946d80a9ca1f05b86507f3f7

=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
@@ raw 417-456 sha256=3ae1d0789da558531591661ece945e54a8d8aa26d0cb2fe3e4d3fcd8cd965e97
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
