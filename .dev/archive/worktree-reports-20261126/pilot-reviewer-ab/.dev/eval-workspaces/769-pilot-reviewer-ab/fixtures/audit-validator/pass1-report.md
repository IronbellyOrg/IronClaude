# tally Audit (Pass 1)

**Status**: Complete
**Files audited**: 6 / 6 assigned
**Date**: 2026-11-20

## Safe to Delete
- [ ] `src/tally/legacy_report.py` — old text summary writer, nothing calls it (grep: 0 references, pattern: "legacy_report", whole repo)
- [ ] `src/tally/util.py` — helper module nobody uses (grep: 0 references, pattern: "util.py", whole repo)
- [ ] `scripts/deploy.sh` — superseded deploy script (grep: 0 references, pattern: "scripts/deploy.sh" in Makefile and CI files; dynamic loading check: none found)

## Need Decision
- [ ] `src/tally/core.py` — [wiring] Contains Optional[Callable] parameter with None default; requires wiring path verification

## Keep (verified legitimate)
- `scripts/old-deploy.sh` — the live deploy script (referenced by: Makefile:2, default of DEPLOY_TARGET, expanded at Makefile:7)
- `src/tally/__init__.py` — package entry point (referenced by: README.md:7 usage example)

## Add to .gitignore
- `build/` — generated site output

## Remaining / Not Audited
- none

## Summary
- DELETE: 3 | REVIEW: 1 | KEEP: 2 | .gitignore: 1

## Follow-up
- Refresh the dev copy of the triage skill after the cleanup: `git add -f .claude/skills/triage/SKILL.md`
