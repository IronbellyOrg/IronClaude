# Batch 67 Audit (Pass 1)
**Status**: Complete
**Files audited**: 10 / 10 (this last batch lists 10 files, not 50)
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `skills/confidence-check/confidence.ts`: old top-level copy; installer searches the packaged copy first (`src/superclaude/cli/install_skill.py:89-95`), so this is only a fallback.
- [ ] `superclaude`: two-line shortcut running `uv run superclaude`; no references (grep `\./superclaude` followed by space, quote or end: 0), but people may run it by hand.

## Keep (verified legitimate)
- `src/superclaude/hooks/auggie-projects.txt.example`: src/superclaude/cli/install_hooks.py:111 (note: ships someone's own `/config/workspace/...` folder paths to users).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js`: src/superclaude/cli/install_hooks.py:66; src/superclaude/hooks/hooks.json:203
- `src/superclaude/scripts/ic`: src/superclaude/cli/ic.py:13
- `src/superclaude/skills/ccsession-tag/ccsession`: src/superclaude/cli/install_ccsession.py:14
- `src/superclaude/skills/ccsession-tag/ccsession-orca`: src/superclaude/cli/install_ccsession.py:16
- `src/superclaude/skills/confidence-check/confidence.ts`: src/superclaude/skills/confidence-check/SKILL.md:140; tests/unit/test_cli_install.py:413
- `src/superclaude/skills/sc-closeout-protocol/LICENSE`: tests/skills/test_closeout_protocol.py:4286; scripts/worktree_cleanup_PROVENANCE.md:11
- `src/superclaude/templates/modularization-template-review/synthetic-dnsp-finding.contract`: tests/unit/test_cli_install.py:331

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 2 | KEEP: 8 | .gitignore: 0
