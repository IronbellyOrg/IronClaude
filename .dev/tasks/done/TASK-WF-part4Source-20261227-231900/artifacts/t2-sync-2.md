argv: uv run python /tmp/ic1764/cleansync.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=60 of=267 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-231900/t2-sync-2-20261227T233251Z-74ef7652.log sha256=74ef7652881733eb3a79df05b1436830665f2171e8c20cba3b4e989ef9e76852 bytes=9242 lines=267 redactions=0
@@ raw 1-20 sha256=c2ac79c9bdef30724c1b730e805ece9b9160e86117faec6a6bc1da355a4d611d
🔄 Syncing src/superclaude/ → .claude/ for local development...
warning: `VIRTUAL_ENV=/home/coder/workspaces/worktrees/IronClaude/issue-1764/.venv` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
Using CPython 3.12.13
Creating virtual environment at: .venv
   Building superclaude @ file:///tmp/ic1764-sync-2wgof1_o
      Built superclaude @ file:///tmp/ic1764-sync-2wgof1_o
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 25 packages in 193ms
✅ Sync complete.
   Skills:   38 directories
   Agents:    67 files
   Commands:  46 files
   Hooks:     21 files
   Templates: 51 files
   Output styles: 2 files
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
@@ raw 228-267 sha256=8f19cd3fbf8d70f1b7e93d943f0c8d3be2b749beed53cb580f610927cdc9fb5c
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
warning: `VIRTUAL_ENV=/home/coder/workspaces/worktrees/IronClaude/issue-1764/.venv` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
  ✅ pragmatic-helper.md
  ✅ pragmatic.md

=== Installer Registration ===
  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
copied 3517 files to /tmp/ic1764-sync-2wgof1_o
