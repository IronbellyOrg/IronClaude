argv: uv run python /tmp/ic1764/cleansync.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=60 of=267 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-231900/t2-sync-3-20261227T233730Z-43f18ec1.log sha256=43f18ec1fb4b2f89f8c75f24bbe269e75e61516289d803e0c30ad6f6836e9329 bytes=9242 lines=267 redactions=0
@@ raw 1-20 sha256=b9cfc15c0c527212b996e5b551614050d1cc68a265e5a93fdbd2a59bd77b1bf8
🔄 Syncing src/superclaude/ → .claude/ for local development...
warning: `VIRTUAL_ENV=/home/coder/workspaces/worktrees/IronClaude/issue-1764/.venv` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
Using CPython 3.12.13
Creating virtual environment at: .venv
   Building superclaude @ file:///tmp/ic1764-sync-ffi6o56b
      Built superclaude @ file:///tmp/ic1764-sync-ffi6o56b
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 25 packages in 231ms
✅ Sync complete.
   Skills:   38 directories
   Agents:    67 files
   Commands:  46 files
   Hooks:     21 files
   Templates: 51 files
   Output styles: 2 files
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
@@ raw 228-267 sha256=31b0e0ec21d61049eec3934e32ff4c46fac4d57aae4039edc024afbf00a853d0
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
copied 3517 files to /tmp/ic1764-sync-ffi6o56b
