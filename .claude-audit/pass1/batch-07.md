# Batch 07 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `docs/testing/v5.0.0/user/D04-session-memory.md` — tests `/sc:save` and `/sc:load`, whose command files are gone; historical record, listed at v5.0.0/README.md:38
- [ ] `docs/testing/v5.0.0/user/D10-sprint.md` — tests the removed `superclaude sprint` commands; historical record, listed at v5.0.0/README.md:44
- [ ] `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md` — tests removed roadmap and tasklist commands; historical record, listed at v5.0.0/README.md:45
- [ ] `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md` — tests removed command-line pipelines; still cited by v6.4.0/user/D13-cleanup-audit-swarm-wizard.md:7
- [ ] `docs/testing/v6.4.0/README.md` — folder index for the 6.4.0 record; no file links to it; recommend keeping

## Keep (verified legitimate)
- `docs/testing/v5.0.0/user/D03-codegraph-graph-impact.md` — docs/testing/release/G12-graph-context.md:47
- `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md` — docs/testing/release/G01-routing-help.md:19
- `docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md` — docs/testing/release/G02-plan-implement.md:87
- `docs/testing/v5.0.0/user/D07-pr-submit.md` — docs/testing/release/G06-pr-git-closeout.md:64
- `docs/testing/v5.0.0/user/D08-ccsession.md` — docs/testing/release/G17-session-ccsession.md:19
- `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md` — docs/testing/release/G15-freshness-hooks.md:17
- `docs/testing/v5.0.0/user/D12-reflect.md` — tests/skills/test_model_alias_policy.py:339 (a test reads it)
- `docs/testing/v5.0.0/user/D14-swarm.md` — docs/testing/release/G09-swarm.md:99
- `docs/testing/v5.0.0/user/D15-eval-harness.md` — docs/testing/v6.4.0/user/D11-eval-harness.md:5
- `docs/testing/v5.0.0/user/D16-init-lite-recommend-ic.md` — docs/testing/release/G01-routing-help.md:115
- `docs/testing/v6.0.0/README.md` — docs/designs/sc-release-testing.md:235
- `docs/testing/v6.0.0/audit.log` — v6.0.0/README.md:11; tracked although .gitignore:86 ignores `*.log`
- `docs/testing/v6.0.0/c-e2e-transcript.txt` — docs/getting-started/upgrading.md:390
- `docs/testing/v6.0.0/post-release-manifest.json` — docs/testing/master-51f0c9a1/post-release-manifest.json:13
- `docs/testing/v6.0.0/post-release-report.md` — docs/getting-started/upgrading.md:40
- `docs/testing/v6.4.0/audit.log` — v6.4.0/README.md:11; tracked although .gitignore:86 ignores `*.log`
- `docs/testing/v6.4.0/c-e2e-transcript.txt` — docs/getting-started/installation.md:362
- `docs/testing/v6.4.0/post-release-manifest.json` — docs/testing/v6.4.1/post-release-manifest.json:12
- `docs/testing/v6.4.0/post-release-report.md` — docs/testing/v6.4.0/README.md:9
- `docs/testing/v6.4.0/sysop/E01-ccsession-tier-policy.md` — docs/testing/v6.4.0/post-release-manifest.json:2987
- `docs/testing/v6.4.0/sysop/E02-ccsession-model-data-publishing.md` — docs/testing/v6.4.0/post-release-manifest.json:2988
- `docs/testing/v6.4.0/sysop/E03-issue-watch.md` — docs/testing/v6.4.0/sysop/E04-issue-pipeline.md:646
- `docs/testing/v6.4.0/sysop/E04-issue-pipeline.md` — docs/testing/v6.4.0/post-release-manifest.json:2990
- `docs/testing/v6.4.0/sysop/E05-sc-issue-claim-create-criteria.md` — docs/testing/v6.4.0/post-release-manifest.json:2991
- `docs/testing/v6.4.0/sysop/E06-launch-level-guard.md` — docs/testing/v6.4.0/post-release-manifest.json:2992
- `docs/testing/v6.4.0/sysop/E07-orca-worker-hooks.md` — docs/testing/v6.4.0/post-release-manifest.json:2993
- `docs/testing/v6.4.0/sysop/E08-observe.md` — docs/testing/v6.4.0/post-release-manifest.json:2994
- `docs/testing/v6.4.0/sysop/E09-sweep-asks-contract.md` — docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md:229
- `docs/testing/v6.4.0/sysop/E10-coordinator-worker-contract-closeout.md` — docs/testing/v6.4.0/post-release-manifest.json:2996
- `docs/testing/v6.4.0/sysop/E11-worktree-cleanup.md` — docs/testing/v6.4.0/post-release-manifest.json:2997
- `docs/testing/v6.4.0/sysop/E12-org-rulesets-script.md` — docs/testing/v6.4.0/post-release-manifest.json:2998
- `docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md` — docs/testing/v6.4.0/post-release-manifest.json:2999
- `docs/testing/v6.4.0/sysop/E14-estimate.md` — docs/testing/v6.4.0/post-release-manifest.json:3000
- `docs/testing/v6.4.0/sysop/E15-release-prep.md` — docs/testing/v6.4.0/post-release-manifest.json:3001
- `docs/testing/v6.4.0/sysop/E16-release-testing.md` — docs/testing/v6.4.0/post-release-manifest.json:3002
- `docs/testing/v6.4.0/sysop/E17-release.md` — docs/testing/v6.4.0/post-release-manifest.json:3003
- `docs/testing/v6.4.0/sysop/E18-staging-parity.md` — docs/testing/v6.4.0/post-release-manifest.json:3004
- `docs/testing/v6.4.0/sysop/E19-implement-unattended.md` — docs/testing/v6.4.0/post-release-manifest.json:3005
- `docs/testing/v6.4.0/sysop/E20-post-release-resolve.md` — docs/testing/v6.4.0/post-release-manifest.json:3006
- `docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md` — docs/testing/v6.4.0/post-release-manifest.json:2958
- `docs/testing/v6.4.0/user/D02-mcp-servers.md` — docs/testing/v6.4.0/post-release-manifest.json:2959
- `docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md` — docs/testing/v6.4.0/post-release-manifest.json:2960
- `docs/testing/v6.4.0/user/D04-routing-help-recommend.md` — docs/testing/v6.4.0/post-release-manifest.json:2961
- `docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md` — docs/testing/v6.4.0/post-release-manifest.json:2962
- `docs/testing/v6.4.0/user/D06-pr-submit.md` — docs/testing/v6.4.0/post-release-manifest.json:2963

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
