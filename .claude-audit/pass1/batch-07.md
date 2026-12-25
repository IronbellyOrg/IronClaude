# Batch 07 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `docs/testing/v5.0.0/README.md` — index of the 5.0.0 hand-test guides; cited only inside its own folder (`docs/testing/v5.0.0/post-release-manifest.json:1267`); stale version-pinned record (package is 6.5.0), but 13 guides it indexes are still reused.
- [ ] `docs/testing/v5.0.0/c-e2e-transcript.txt` — captured 5.0.0 install run output; cited only by 5.0.0 files (`docs/testing/v5.0.0/user/D01-install-upgrade-doctor.md:5`); stale version-pinned record, later transcripts exist for v6.0.0 and v6.4.0.
- [ ] `docs/testing/v5.0.0/impact-validation/leandro.md` — one-time instructions to a person for issue 354 (5.0.0 impact check); grep `impact-validation/leandro` in src, tests, scripts, plugins, docs: 0 hits outside itself; no loader found.
- [ ] `docs/testing/v5.0.0/impact-validation/william.md` — one-time instructions to a person for issue 354; its path appears only as data in `tests/pr_submit/fixtures/cosmos-pr377-late-comment.json:31` (the file is not opened); no loader found.
- [ ] `docs/testing/v5.0.0/post-release-report.md` — 5.0.0 post-release report (status partial); cited only inside `docs/testing/v5.0.0/`; stale version-pinned record, superseded as a baseline by the v6.0.0, master-51f0c9a1, v6.4.0 and v6.4.1 runs.
- [ ] `docs/testing/v5.0.0/user/D04-session-memory.md` — 5.0.0 hand-test guide for `.superclaude/memory/`; no `reuse:` from `docs/testing/release/` (pattern `D04-session-memory`, 0 hits outside v5.0.0); stale version-pinned record, not checked whether the feature is unchanged.
- [ ] `docs/testing/v5.0.0/user/D10-sprint.md` — 5.0.0 guide for `superclaude sprint`; describes a removed thing: no `src/superclaude/cli/sprint/` folder exists; `docs/testing/v6.0.0/audit.log:20` says D10 describes removed commands; no reuse found.
- [ ] `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md` — 5.0.0 guide for `superclaude roadmap` and `tasklist`; no such CLI folders exist in `src/superclaude/cli/`; `docs/testing/v6.0.0/audit.log:20` says it describes removed commands; no reuse found.
- [ ] `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md` — 5.0.0 guide for `superclaude prd`, `cli-portify`, `cleanup-audit`; no prd or cli_portify CLI folder exists; `docs/testing/v6.0.0/audit.log:20` says it describes removed commands; no reuse found.
- [ ] `docs/testing/v5.0.0/user/D15-eval-harness.md` — 5.0.0 guide for `superclaude eval`; no `reuse:` from `docs/testing/release/`; cited only by `docs/testing/master-51f0c9a1/post-release-manifest.json:1756`; newer copy is `docs/testing/v6.4.0/user/D11-eval-harness.md`.
- [ ] `docs/testing/v6.4.0/sysop/E11-worktree-cleanup.md` — pointer stub: says "carried forward unchanged" and sends the reader to `docs/testing/master-51f0c9a1/sysop/E11-worktree-cleanup.md`; holds no steps of its own; listed at `docs/testing/v6.4.0/post-release-manifest.json:2997`.

## Keep (verified legitimate)

- `docs/testing/release/XC-cross-cutting.md` — step file of the 13 cross-cutting release test rows (referenced by: `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:23`)
- `docs/testing/release/a6-baseline.md` — baseline list of unscoped `gh` lines, read by a test (referenced by: `tests/skills/test_release_testing_baselines.py:35`)
- `docs/testing/release/plugin-drift.md` — baseline of plugin copy drift, read by a test (referenced by: `tests/skills/test_release_testing_baselines.py:34`)
- `docs/testing/release/rehearsal.md` — runbook for a person to rehearse release testing; content pinned by a test (referenced by: `tests/skills/test_release_testing_step_files.py:563`)
- `docs/testing/v5.0.0/post-release-manifest.json` — 5.0.0 machine record; found by folder scan (loading convention: `rglob` in `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:529`)
- `docs/testing/v5.0.0/sysop/E01-ccsession-tier-policy.md` — 5.0.0 operator guide, steps reused by the release test (referenced by: `docs/testing/release/G17-session-ccsession.md:162`)
- `docs/testing/v5.0.0/sysop/E02-ccsession-model-data-publishing.md` — 5.0.0 operator guide, steps reused by the release test (referenced by: `docs/testing/release/G17-session-ccsession.md:181`)
- `docs/testing/v5.0.0/user/D01-install-upgrade-doctor.md` — 5.0.0 install guide, reused by the release test (referenced by: `docs/testing/release/G18-installer-doctor.md:5`)
- `docs/testing/v5.0.0/user/D02-mcp-servers.md` — 5.0.0 MCP guide, reused by the release test (referenced by: `docs/testing/release/G18-installer-doctor.md:5`)
- `docs/testing/v5.0.0/user/D03-codegraph-graph-impact.md` — 5.0.0 code graph guide, reused by the release test (referenced by: `docs/testing/release/G12-graph-context.md:47`)
- `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md` — 5.0.0 routing guide, reused by the release test (referenced by: `docs/testing/release/G01-routing-help.md:19`)
- `docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md` — 5.0.0 planning guide, reused by the release test (referenced by: `docs/testing/release/G02-plan-implement.md:87`)
- `docs/testing/v5.0.0/user/D07-pr-submit.md` — 5.0.0 pr-submit guide, reused by the release test (referenced by: `docs/testing/release/G06-pr-git-closeout.md:64`)
- `docs/testing/v5.0.0/user/D08-ccsession.md` — 5.0.0 ccsession guide, reused by the release test (referenced by: `docs/testing/release/G17-session-ccsession.md:19`)
- `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md` — 5.0.0 hooks guide, reused by the release test (referenced by: `docs/testing/release/G15-freshness-hooks.md:17`)
- `docs/testing/v5.0.0/user/D12-reflect.md` — 5.0.0 reflect guide, opened by a test (referenced by: `tests/skills/test_model_alias_policy.py:378`)
- `docs/testing/v5.0.0/user/D14-swarm.md` — 5.0.0 swarm guide, reused by the release test (referenced by: `docs/testing/release/G09-swarm.md:99`)
- `docs/testing/v5.0.0/user/D16-init-lite-recommend-ic.md` — 5.0.0 init-lite guide, reused by the release test (referenced by: `docs/testing/release/G01-routing-help.md:115`)
- `docs/testing/v6.0.0/README.md` — index of the 6.0.0 post-release record (referenced by: `docs/designs/sc-release-testing.md:235`)
- `docs/testing/v6.0.0/audit.log` — run and result headers of the 6.0.0 post-release run; a named record file of the skill (convention: `_RECORD_FILES` at `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:856`)
- `docs/testing/v6.0.0/c-e2e-transcript.txt` — captured 6.0.0 install run, cited as evidence in user docs (referenced by: `docs/getting-started/upgrading.md:390`)
- `docs/testing/v6.0.0/post-release-manifest.json` — 6.0.0 machine record, found by folder scan (convention: `rglob` at `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:529`)
- `docs/testing/v6.0.0/post-release-report.md` — 6.0.0 post-release report, cited in user docs (referenced by: `docs/getting-started/upgrading.md:40`)
- `docs/testing/v6.4.0/README.md` — index of the 6.4.0 post-release record and its 36 guides; a people-read doc of the latest guide set (no outside link found; pattern `v6\.4\.0/README`, 0 hits)
- `docs/testing/v6.4.0/audit.log` — run and result headers of the 6.4.0 run; a named record file of the skill (convention: `_RECORD_FILES` at `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:856`)
- `docs/testing/v6.4.0/c-e2e-transcript.txt` — captured 6.4.0 install run, cited as evidence (referenced by: `docs/getting-started/installation.md:657`)
- `docs/testing/v6.4.0/post-release-manifest.json` — 6.4.0 machine record, baseline of the 6.4.1 run (referenced by: `docs/testing/v6.4.1/post-release-manifest.json:12`; convention: `resolve.py:529`)
- `docs/testing/v6.4.0/post-release-report.md` — 6.4.0 post-release report; a named record file of the skill (convention: `_RECORD_FILES` at `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:856`)
- `docs/testing/v6.4.0/sysop/E01-ccsession-tier-policy.md` — latest operator guide for the ccsession tier policy (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2987`)
- `docs/testing/v6.4.0/sysop/E02-ccsession-model-data-publishing.md` — latest operator guide for model data publishing (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2988`)
- `docs/testing/v6.4.0/sysop/E03-issue-watch.md` — latest operator guide for the issue watcher (referenced by: `docs/testing/v6.4.0/sysop/E04-issue-pipeline.md:646`)
- `docs/testing/v6.4.0/sysop/E04-issue-pipeline.md` — latest operator guide for the issue pipeline (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2990`)
- `docs/testing/v6.4.0/sysop/E05-sc-issue-claim-create-criteria.md` — latest operator guide for `/sc:issue` (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2991`)
- `docs/testing/v6.4.0/sysop/E06-launch-level-guard.md` — latest operator guide for the launch-level guard (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2992`)
- `docs/testing/v6.4.0/sysop/E07-orca-worker-hooks.md` — latest operator guide for the Orca worker hooks (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2993`)
- `docs/testing/v6.4.0/sysop/E08-observe.md` — latest operator guide for `superclaude observe` (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2994`)
- `docs/testing/v6.4.0/sysop/E09-sweep-asks-contract.md` — latest operator guide for sweep, asks and contract (referenced by: `docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md:229`)
- `docs/testing/v6.4.0/sysop/E10-coordinator-worker-contract-closeout.md` — latest operator guide for coordinator and closeout (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2996`)
- `docs/testing/v6.4.0/sysop/E12-org-rulesets-script.md` — latest operator guide for `scripts/apply_org_rulesets.py` (referenced by: `docs/testing/v6.4.0/post-release-manifest.json:2998`)

## Add to .gitignore

(none) — the two `audit.log` files are deliberate records of the post-release skill (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:314`), not stray runtime logs.

## Remaining / Not Audited

(none)

## Summary

- DELETE: 0 | REVIEW: 11 | KEEP: 39 | .gitignore: 0

Not checked: I read only the opening lines of each file, did not grep `.dev/`, and did not confirm whether the session memory feature behind D04 still works as that guide says. The 11 v6.4.0 operator guides and the v6.4.0 README are kept on references from inside `docs/testing/v6.4.0/` only, so Pass 2 may want a second look at them.
