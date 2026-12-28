# make verify-sync

```text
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
make: *** [Makefile:159: verify-sync] Error 1
exit 2
```

This part changes nothing under `src/` or `plugins/`, so every difference is between the ignored local copies of
this checkout and its `src/`; the copies were not refreshed. The differing names printed above the tail were the
skills cleanup-audit, coordinator, issue, pr-submit, reflect and release-testing, the pr-submit command and one
hook script, plus one local-only hook script with no source file.
