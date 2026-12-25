# Batch 02 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml` — eval case list for issue 1454; its own header (lines 20-25) says `superclaude eval run` cannot replay it (manual replay only). Listed in `src/superclaude/cli/eval/suites/README.md:24`; grep of `src/` and `tests/` `*.py` for the stem: 0.
- [ ] `src/superclaude/cli/eval/suites/workflow_simple_plan_grading.yaml` — eval case list for issue 1454; its own header (lines 19-24) says the shipped runner cannot replay it (manual replay only). Listed in `src/superclaude/cli/eval/suites/README.md:23`; grep of `src/` and `tests/` `*.py` for the stem: 0.
- [ ] `src/superclaude/hooks/scripts/freshness-file-changed.sh` — hook script that is installed but registered nowhere: its header (lines 6-14) and `src/superclaude/cli/install_hooks.py:35-47` say "NOT registered in v1, kept for v1.5". Absent from `src/superclaude/hooks/hooks.json`. Dormant by design or dead.
- [ ] `src/superclaude/skills/sc-reflect-protocol/refs/cost-profile.yaml` — static cost table "for callers"; no reader found (grep `cost-profile|cost_profile` in `src/`, `tests/`, `scripts/` code: only 2 file-list mentions in tests). `Makefile:574-578` regenerate target only prints "Hand-edit"; source spec is under `.dev/`.

## Keep (verified legitimate)

- `src/superclaude/cli/eval/suites/task_classification_contract.yaml` — eval suite for the `/sc:task` first-output marker, which still exists at `src/superclaude/commands/task.md:52` (referenced by: `docs/guides/suites-guide.md:205`, `CHANGELOG.md:447` "kept on purpose"; discovered by stem)
- `src/superclaude/hooks/scripts/ask-format-check.sh` — ask-block format check hook (referenced by: `src/superclaude/hooks/hooks.json:130`, `src/superclaude/cli/install_hooks.py:102`)
- `src/superclaude/hooks/scripts/auggie-flag-clear.sh` — clears the "search first" flag after an Augment tool call (referenced by: `src/superclaude/hooks/hooks.json:183`, `src/superclaude/cli/install_hooks.py:53`)
- `src/superclaude/hooks/scripts/block-bare-python.sh` — blocks bare python/pip in Bash calls (referenced by: `src/superclaude/hooks/hooks.json:100`, `src/superclaude/cli/install_hooks.py:77`)
- `src/superclaude/hooks/scripts/block-detached-background.sh` — blocks background Bash calls that detach with `&` (referenced by: `src/superclaude/hooks/hooks.json:120`, `src/superclaude/cli/install_hooks.py:83`)
- `src/superclaude/hooks/scripts/codegraph-session-start.sh` — starts a code index build on first session (referenced by: `src/superclaude/hooks/hooks.json:28`, `src/superclaude/cli/install_hooks.py:73`)
- `src/superclaude/hooks/scripts/estimate-agent-guard.sh` — read/write guard for the issue-estimator agent (referenced by: `src/superclaude/agents/issue-estimator.md:12`, `src/superclaude/cli/install_hooks.py:97`)
- `src/superclaude/hooks/scripts/freshness-post-read.sh` — records each file Read (referenced by: `src/superclaude/hooks/hooks.json:172`, `src/superclaude/cli/install_hooks.py:46`)
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` — blocks edits of files not read recently (referenced by: `src/superclaude/hooks/hooks.json:90`, `src/superclaude/cli/install_hooks.py:45`)
- `src/superclaude/hooks/scripts/freshness-session-start.sh` — session-start context block (referenced by: `src/superclaude/hooks/hooks.json:18`, `src/superclaude/cli/install_hooks.py:43`)
- `src/superclaude/hooks/scripts/freshness-subagent-start.sh` — subagent counter and Bash policy injection (referenced by: `src/superclaude/hooks/hooks.json:194`, `src/superclaude/cli/install_hooks.py:48`)
- `src/superclaude/hooks/scripts/freshness-subagent-stop.sh` — subagent counter decrement (referenced by: `src/superclaude/hooks/hooks.json:214`, `src/superclaude/cli/install_hooks.py:49`)
- `src/superclaude/hooks/scripts/freshness-user-prompt.sh` — per-prompt context block (referenced by: `src/superclaude/hooks/hooks.json:49`, `src/superclaude/cli/install_hooks.py:44`)
- `src/superclaude/hooks/scripts/launch-job-identity.sh` — identity adapter for governed Bash calls (referenced by: `src/superclaude/hooks/hooks.json:160`, `src/superclaude/cli/install_hooks.py:85`)
- `src/superclaude/hooks/scripts/launch-level-guard.sh` — restricts sessions launched by an issue claim (referenced by: `src/superclaude/hooks/hooks.json:67`, `src/superclaude/hooks/hooks.json:150`, `src/superclaude/cli/install_hooks.py:88`)
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh` — git pre-push hook source copied into worktrees (referenced by: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1380`, `src/superclaude/cli/install_hooks.py:91`)
- `src/superclaude/hooks/scripts/reject-workspace-writes.sh` — blocks writes to skill workspace folders (referenced by: `.claude/settings.json:10`, `src/superclaude/cli/install_hooks.py:63`)
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` — blocks `orca worktree create` without an agent (referenced by: `src/superclaude/hooks/hooks.json:110`, `src/superclaude/cli/install_hooks.py:80`)
- `src/superclaude/hooks/scripts/run-ledger-record.sh` — records new Orca runs; installed, but its header (lines 19-20) says registration is done outside this repo (referenced by: `src/superclaude/cli/install_hooks.py:93`; tested in `tests/run_ledger/test_hook.py`)
- `src/superclaude/hooks/scripts/sc-recommend-phase0.sh` — reminder injected when the recommend skill runs (referenced by: `src/superclaude/hooks/hooks.json:140`, `src/superclaude/cli/install_hooks.py:70`)
- `src/superclaude/hooks/scripts/worker-stop-guard.sh` — logs stops of Orca workers (referenced by: `src/superclaude/hooks/hooks.json:236`, `src/superclaude/cli/install_hooks.py:99`)
- `src/superclaude/scripts/session-init.sh` — session-start banner, labelled "legacy" in `docs/developer-guide/technical-architecture.md:70` but still registered (referenced by: `src/superclaude/hooks/hooks.json:8`, `Makefile:160`, `src/superclaude/cli/install_hooks.py:104`)
- `src/superclaude/skills/ccsession-tag/hooks/session-name.sh` — keeps session names in step (referenced by: `src/superclaude/hooks/hooks.json:58`, `src/superclaude/cli/install_ccsession.py:46`)
- `src/superclaude/skills/ccsession-tag/hooks/session-start.sh` — records the session id (referenced by: `src/superclaude/hooks/hooks.json:38`, `src/superclaude/cli/install_ccsession.py:17`)
- `src/superclaude/skills/ccsession-tag/install.sh` — standalone installer of the ccsession skill (referenced by: `src/superclaude/skills/ccsession-tag/README.md:27`, `tests/unit/test_ccsession_tag.py:1270`)
- `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh` — file inventory for the cleanup audit (referenced by: `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:52`, `tests/skills/test_repo_inventory_nongit.py:23`)
- `src/superclaude/skills/sc-cli-eval-protocol/templates/suite-manifest.yaml` — skeleton for new eval suites (referenced by: `src/superclaude/skills/sc-cli-eval-protocol/refs/create-pipeline.md:4`)
- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` — checks whether a pull request merged (referenced by: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:41`, `tests/skills/test_closeout_protocol.py:38`)
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` — settles issue and task after a merge (referenced by: `src/superclaude/skills/sc-closeout-protocol/SKILL.md:42`, `tests/skills/test_closeout_protocol.py:39`)
- `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` — prints Orca's orchestration guide at coordinator start (referenced by: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:43`, `tests/skills/test_coordinator_guide_load.py:24`)
- `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` — fast project scan for crash recovery (referenced by: `src/superclaude/skills/sc-crash-recovery/SKILL.md:60`; skill loaded by name, no command file, no test found)
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/collect-conflict-evidence.sh` — gathers evidence for one conflicted file (referenced by: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md:21`)
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh` — safety gate that concludes a merge (referenced by: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:404`, `refs/conflict-mechanical.md:88`)
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-augment-review.sh` — one poll of the review comments (referenced by: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:56`, `src/superclaude/pr_submit/detection.py:9`)
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` — one poll of CI checks (referenced by: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:57`, `src/superclaude/skills/sc-release-protocol/scripts/release.sh:668`)
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh` — read-only merge conflict probe (referenced by: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:29`)
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh` — replies to and resolves a review thread (referenced by: `src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md:38`)
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh` — posts the re-review comment (referenced by: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:70`, `refs/review-retrigger.md:51`)
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh` — reads or sets a pull request's draft state (referenced by: `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:35`, `src/superclaude/pr_submit/merge_guard.py:11`)
- `src/superclaude/skills/sc-release-protocol/scripts/release.sh` — reads and writes of the release command (referenced by: `src/superclaude/skills/sc-release-protocol/SKILL.md:28`, `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:21`)
- `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` — starts the Coder test template build (referenced by: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:40`)
- `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` — shared helpers sourced by the sibling scripts (referenced by: `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh:45`, `SKILL.md:43`)
- `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh` — files the release test issues (referenced by: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:38`)
- `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` — drives live test sessions on the Coder workspace (referenced by: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:42`, `refs/helpers.md:34`)
- `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh` — start-up checks of release testing (referenced by: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:36`)
- `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` — moves a tested commit to the staging branch (referenced by: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:37`, `refs/promote.md:20`)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

## Summary

- DELETE: 0 | REVIEW: 4 | KEEP: 46 | .gitignore: 0
- Not checked: the `plugins/superclaude/` mirror copies of these files (drift is a Pass 3 matter), and whether the banner text of `src/superclaude/scripts/session-init.sh` is still accurate. No Python files in this batch, so the wiring check did not apply.
