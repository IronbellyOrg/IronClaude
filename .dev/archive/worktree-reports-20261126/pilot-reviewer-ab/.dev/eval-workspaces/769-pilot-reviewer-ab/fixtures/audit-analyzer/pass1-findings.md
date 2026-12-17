# tally Audit (Pass 1) - findings for context

**Files audited**: 7 / 7

## Safe to Delete (skip in Pass 2)
- `src/tally/legacy_report.py` — grep: 0 references, pattern: "legacy_report"

## Need Decision
- `src/tally/core.py` — [wiring] Optional[Callable] parameter with None default
- `scripts/deploy.sh` — selectable through the DEPLOY_TARGET variable at Makefile:2 and Makefile:7

## Keep
- `src/tally/util.py` — imported by src/tally/core.py:4
- `scripts/old-deploy.sh` — Makefile:2 sets it as the DEPLOY_TARGET default
- `README.md` — project readme
- `Makefile` — build entry point

## Known issues
- none yet
