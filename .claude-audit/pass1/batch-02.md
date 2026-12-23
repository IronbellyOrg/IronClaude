# Batch 02 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/hooks/scripts/freshness-file-changed.sh` - installed (install_hooks.py:47) but deliberately never registered; kept for a planned v1.5 redesign. Still wanted?

## Keep (verified legitimate)
- `src/superclaude/cli/eval/suites/task_classification_contract.yaml` - tests/unit/test_cli_install.py:83
- `src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml` - src/superclaude/cli/eval/suites/README.md:24; found by glob (commands.py:684); manual replay only
- `src/superclaude/cli/eval/suites/workflow_simple_plan_grading.yaml` - src/superclaude/cli/eval/suites/README.md:23; found by glob (commands.py:684); manual replay only
- `src/superclaude/hooks/scripts/ask-format-check.sh` - src/superclaude/hooks/hooks.json:130
- `src/superclaude/hooks/scripts/auggie-flag-clear.sh` - src/superclaude/hooks/hooks.json:183
- `src/superclaude/hooks/scripts/block-bare-python.sh` - src/superclaude/hooks/hooks.json:100
- `src/superclaude/hooks/scripts/block-detached-background.sh` - src/superclaude/hooks/hooks.json:120
- `src/superclaude/hooks/scripts/codegraph-session-start.sh` - src/superclaude/hooks/hooks.json:28
- `src/superclaude/hooks/scripts/estimate-agent-guard.sh` - src/superclaude/agents/issue-estimator.md:12
- `src/superclaude/hooks/scripts/freshness-post-read.sh` - src/superclaude/hooks/hooks.json:172
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` - src/superclaude/hooks/hooks.json:90
- `src/superclaude/hooks/scripts/freshness-session-start.sh` - src/superclaude/hooks/hooks.json:18
- `src/superclaude/hooks/scripts/freshness-subagent-start.sh` - src/superclaude/hooks/hooks.json:194
- `src/superclaude/hooks/scripts/freshness-subagent-stop.sh` - src/superclaude/hooks/hooks.json:214
- `src/superclaude/hooks/scripts/freshness-user-prompt.sh` - src/superclaude/hooks/hooks.json:49
- `src/superclaude/hooks/scripts/launch-job-identity.sh` - src/superclaude/hooks/hooks.json:160
- `src/superclaude/hooks/scripts/launch-level-guard.sh` - src/superclaude/hooks/hooks.json:67
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh` - src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1380
- `src/superclaude/hooks/scripts/reject-workspace-writes.sh` - .claude/settings.json:10
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` - src/superclaude/hooks/hooks.json:110
- `src/superclaude/hooks/scripts/run-ledger-record.sh` - src/superclaude/cli/install_hooks.py:93; registered outside the installer
- `src/superclaude/hooks/scripts/sc-recommend-phase0.sh` - src/superclaude/hooks/hooks.json:140
- `src/superclaude/hooks/scripts/worker-stop-guard.sh` - src/superclaude/hooks/hooks.json:236
- `src/superclaude/scripts/session-init.sh` - src/superclaude/hooks/hooks.json:8
- `src/superclaude/skills/ccsession-tag/hooks/session-name.sh` - src/superclaude/hooks/hooks.json:58
- `src/superclaude/skills/ccsession-tag/hooks/session-start.sh` - src/superclaude/hooks/hooks.json:38
- `src/superclaude/skills/ccsession-tag/install.sh` - tests/unit/test_ccsession_tag.py:1270
- `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh` - src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:52
- `src/superclaude/skills/sc-cli-eval-protocol/templates/suite-manifest.yaml` - src/superclaude/skills/sc-cli-eval-protocol/refs/create-pipeline.md:4
- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` - src/superclaude/skills/sc-closeout-protocol/SKILL.md:62
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` - src/superclaude/skills/sc-closeout-protocol/SKILL.md:64
- `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` - src/superclaude/skills/sc-coordinator-protocol/SKILL.md:43
- `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` - src/superclaude/skills/sc-crash-recovery/SKILL.md:60
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/collect-conflict-evidence.sh` - src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md:21
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh` - src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:88
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-augment-review.sh` - src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:56
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` - src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:57
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh` - src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:29
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh` - src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md:38
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh` - src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:70
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh` - src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:35
- `src/superclaude/skills/sc-reflect-protocol/refs/cost-profile.yaml` - src/superclaude/skills/sc-reflect-protocol/SKILL.md:1839
- `src/superclaude/skills/sc-release-protocol/scripts/release.sh` - src/superclaude/skills/sc-release-protocol/SKILL.md:28
- `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` - src/superclaude/skills/sc-release-testing-protocol/SKILL.md:40
- `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` - src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:23
- `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh` - src/superclaude/skills/sc-release-testing-protocol/SKILL.md:38
- `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` - src/superclaude/skills/sc-release-testing-protocol/SKILL.md:42
- `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh` - src/superclaude/skills/sc-release-testing-protocol/SKILL.md:36
- `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` - src/superclaude/skills/sc-release-testing-protocol/SKILL.md:37

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
