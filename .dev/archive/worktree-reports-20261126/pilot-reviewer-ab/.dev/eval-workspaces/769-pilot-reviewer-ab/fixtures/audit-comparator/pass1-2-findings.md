# tally Audit - findings from Pass 1 and Pass 2 (context)

## Classifications
- `scripts/deploy.sh` — REVIEW (selectable through DEPLOY_TARGET, Makefile:2 and Makefile:7)
- `scripts/old-deploy.sh` — KEEP (Makefile:2, default DEPLOY_TARGET)
- `scripts/release.sh` — KEEP (Makefile:10)
- `scripts/release-docs.sh` — KEEP (Makefile:13)
- `src/tally/legacy_report.py` — DELETE (0 references)

## Known issues list
- Issue #12: `scripts/old-deploy.sh` has a misleading name although it is the live default; rename is planned.
- Issue #15: `src/tally/legacy_report.py` is unreferenced; removal is planned.
