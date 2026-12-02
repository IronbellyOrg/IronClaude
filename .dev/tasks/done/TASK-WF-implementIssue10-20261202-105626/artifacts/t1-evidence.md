# T1 evidence (issue 1011, RP-14)

Integration commit: 213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56
Captured at (UTC): 2026-12-02T13:11:13Z

Commands run (all read-only; none deletes or moves a branch or worktree): git branch -a, orca worktree list, git fetch origin, git rev-parse, git log, gh issue view, gh pr view, git ls-tree, ls, and git branch -a / orca worktree list again at the end.

## Start snapshot: git branch -a

Command: `git branch -a`

```text
  409-Phase2
+ Coordinator
  backup/issue-624-before-697
  backup/pre-rebase-phase2-1793367773
  docs/409-observer-sweep-user-docs
  docs/409-orca-dashboard-designs
  docs/409-question-link-gate
  docs/409-question-text-decision
  docs/445-model-tiers-start-tier1b
  docs/606-layout-review-images
  docs/727-record-longer-conversations-answer
  docs/blocker-classification-stage3-ledger
  feature/blocker-classification-stage3
  feature/blocker-classification-stage3c
  fix/claude-md-worktree-rule-test
  fix/review-severity-rule
  fix/review-tier5-aliases
  ironbelly/Issuecleanup
  ironbelly/OrcaCLICommandRefactor-P2
  ironbelly/OrcaCLICommandRefactor-Specs
  ironbelly/Realign
  ironbelly/RefactorIssueClaimPipeline
  ironbelly/apply-bctx-plan-findings
  ironbelly/brainstorm-reflect-panel
  ironbelly/cifail
  ironbelly/claim-handoff-b
  ironbelly/claim-handoff-planb
  ironbelly/codegraph-release-monitor
  ironbelly/design-doc-shim-title-check
  ironbelly/eval-severity-rule-test
  ironbelly/exp346-s1-armA-repA
  ironbelly/exp346-s1-armA-repB
  ironbelly/finish-leftover-implement-plans
  ironbelly/fix-flaky-parallel-thread-test
  ironbelly/hook-launch-level-394
+ ironbelly/issue-1000
+ ironbelly/issue-1001
+ ironbelly/issue-1002
+ ironbelly/issue-1003
+ ironbelly/issue-1004
+ ironbelly/issue-1006
+ ironbelly/issue-1007
+ ironbelly/issue-1009
+ ironbelly/issue-1010
* ironbelly/issue-1011
+ ironbelly/issue-1057
  ironbelly/issue-305-pr-submit-conflicts
  ironbelly/issue-330-ponytail-plugin
  ironbelly/issue-331-github-issue-watcher
  ironbelly/issue-339-orchestrator-mode
  ironbelly/issue-361-late-conflict-resync
  ironbelly/issue-409-mvp
  ironbelly/issue-438
  ironbelly/issue-442-runbook
  ironbelly/issue-597
  ironbelly/issue-624
  ironbelly/issue-679
  ironbelly/issue-691-launch-result
  ironbelly/issue-691-part-b
+ ironbelly/issue-718
+ ironbelly/issue-725
  ironbelly/issue-755
+ ironbelly/issue-755-procfix
  ironbelly/issue-755-result
  ironbelly/issue-755-runuse
  ironbelly/issue-766
  ironbelly/issue-766-impl
  ironbelly/issue-766-rel
  ironbelly/issue-771
+ ironbelly/issue-772
  ironbelly/issue-790
  ironbelly/issue-818
  ironbelly/issue-818-w10
+ ironbelly/issue-818-w10b
+ ironbelly/issue-819
  ironbelly/issue-842
  ironbelly/issue-890
  ironbelly/issue-890-followup
  ironbelly/issue-891
+ ironbelly/issue-950
  ironbelly/issue-watcher-zero-setup-plan
  ironbelly/no-person-opened-requirement
  ironbelly/no-sc-task-recommendation
  ironbelly/one-coordinator-per-project
  ironbelly/orca-worktree-agent-rule
  ironbelly/orch-ledger-20261122
  ironbelly/record-r38-merged-watcher-design
  ironbelly/release-gate-flip
  ironbelly/remove-approved-route
  ironbelly/revert-pr-682
  ironbelly/reviser-pin-fix
  ironbelly/ruleset-702
  ironbelly/sc-issue-claim-pipeline-flag
  ironbelly/scratch-361
  ironbelly/shadow-runs
  ironbelly/shim-check-title-signal
  ironbelly/triage-bctx-plan-m05-m17
  ironbelly/wonsol-default
+ master
  remotes/origin/346Claude-ab-experiment-artifacts
  remotes/origin/346Claude-ab1-k3-union-verify
  remotes/origin/346Claude-ab2-verify-gate
  remotes/origin/346Claude-ab3-final-gate
  remotes/origin/346Claude-integration
  remotes/origin/346Claude-jev-0-shared
  remotes/origin/346Claude-jev-e1e4-fix-closure
  remotes/origin/346Claude-jev-e2-priority-hints
  remotes/origin/346Claude-jev-e3-confirmation-screen
  remotes/origin/346Claude-jev-e5-assurance-headroom
  remotes/origin/346Claude-p2-severity-mapping
  remotes/origin/346Claude-p3-installer-kept-file-warning
  remotes/origin/346Claude-p6a-briefs-in-command
  remotes/origin/346Claude-p6b-briefs-in-howwework
  remotes/origin/346Claude-p6c-briefs-in-rules-prompts
  remotes/origin/346Claude-p7a-single-home-evidence
  remotes/origin/346Claude-p7b-mirrored-core-drift-test
  remotes/origin/346Claude-pn1-panel-merge-ledger
  remotes/origin/346Claude-pn2-mechanical-lint
  remotes/origin/346Claude-pn3-capture-recapture
  remotes/origin/346Claude-pn4-live-panel
  remotes/origin/346Claude-pn4-live-panel-7slot
  remotes/origin/346Claude-pn4-review-followup
  remotes/origin/346GPT-integration
  remotes/origin/HEAD -> origin/master
  remotes/origin/IB-Lea/e3-313-local
  remotes/origin/IB-Lea/e3-376-local
  remotes/origin/IB-Lea/e3-825-replay
  remotes/origin/IB-Lea/swarm-postmerge-reconciliation
  remotes/origin/IB-Lea/swarm-pr01-context
  remotes/origin/IB-Lea/swarm-pr02-raw
  remotes/origin/IB-Lea/swarm-pr03-next-command
  remotes/origin/IB-Lea/swarm-pr04-provider-inputs
  remotes/origin/IB-Lea/swarm-pr05-provenance
  remotes/origin/IB-Lea/swarm-pr06-safe-discovery
  remotes/origin/Implement_Loosen
  remotes/origin/ReflectInTaskList
  remotes/origin/brainstorm/t2-bare-reviewer-adjunct
  remotes/origin/chore/ci-followup-sync-guard-readme
  remotes/origin/chore/preserve-retired-worktree-artifacts
  remotes/origin/chore/remove-superseded-spec-plan
  remotes/origin/chore/serena-reflect-deviation-memory
  remotes/origin/chore/sprint-progress-report-template
  remotes/origin/chore/tasks-review-loops-done-t5-ruling
  remotes/origin/claude/task-builder-template-review-rqaq63
  remotes/origin/claude/wizardly-bardeen-7weamb
  remotes/origin/clayphi/433-ccsession-orca-resume
  remotes/origin/clayphi/archive-orchestrator-655-20261120
  remotes/origin/clayphi/ccsession-failover-392
  remotes/origin/clayphi/ccsession-repo-heading-retention
  remotes/origin/clayphi/ccsession-saved-sessions
  remotes/origin/clayphi/claim-blocked-by-848
  remotes/origin/clayphi/closeout-plugin-sync
  remotes/origin/clayphi/docs-v5-impact-validation
  remotes/origin/clayphi/help-472-473
  remotes/origin/clayphi/issue-289-rest
  remotes/origin/clayphi/issue-290
  remotes/origin/clayphi/issue-326
  remotes/origin/clayphi/issue-352
  remotes/origin/clayphi/issue-393
  remotes/origin/clayphi/issue-599
  remotes/origin/clayphi/issue-610
  remotes/origin/clayphi/issue-611
  remotes/origin/clayphi/issue-611-corpus
  remotes/origin/clayphi/issue-651-plan-fields
  remotes/origin/clayphi/issue-655-pr-a
  remotes/origin/clayphi/issue-655-pr-b-b1
  remotes/origin/clayphi/issue-655-pr-b-b2
  remotes/origin/clayphi/issue-655-pr-b-b3a
  remotes/origin/clayphi/issue-655-pr-b-b4a
  remotes/origin/clayphi/issue-655-pr-b-b5
  remotes/origin/clayphi/issue-655-pr-c
  remotes/origin/clayphi/issue-655-pr-d
  remotes/origin/clayphi/issue-655-pr-p
  remotes/origin/clayphi/issue-655-spec
  remotes/origin/clayphi/issue-655-spec-pr
  remotes/origin/clayphi/issue-668
  remotes/origin/clayphi/issue-668-build-p1
  remotes/origin/clayphi/issue-668-build-p2
  remotes/origin/clayphi/issue-668-build-p3
  remotes/origin/clayphi/issue-676
  remotes/origin/clayphi/issue-687
  remotes/origin/clayphi/issue-721
  remotes/origin/clayphi/issue-758
  remotes/origin/clayphi/issue-764
  remotes/origin/clayphi/issue-764-playwright-off
  remotes/origin/clayphi/issue-765
  remotes/origin/clayphi/issue-780
  remotes/origin/clayphi/issue-780-orca-project-id
  remotes/origin/clayphi/issue-826
  remotes/origin/clayphi/issue-826-release-page-checks-note
  remotes/origin/clayphi/issue-834
  remotes/origin/clayphi/issue-834-clean
  remotes/origin/clayphi/issue-834-rest
  remotes/origin/clayphi/issue-837
  remotes/origin/clayphi/issue-838
  remotes/origin/clayphi/issue-838-cmp
  remotes/origin/clayphi/issue-877
  remotes/origin/clayphi/issue-877-diffgate
  remotes/origin/clayphi/issue-877-promote
  remotes/origin/clayphi/issue-879
  remotes/origin/clayphi/issue-879-followups
  remotes/origin/clayphi/issue-898
  remotes/origin/clayphi/issue-899
  remotes/origin/clayphi/issue-901
  remotes/origin/clayphi/issue-901-followup
  remotes/origin/clayphi/issue-915
  remotes/origin/clayphi/issue-915-effort
  remotes/origin/clayphi/issue-915-part2
  remotes/origin/clayphi/issue-915-routes
  remotes/origin/clayphi/issue-916
  remotes/origin/clayphi/issue-916-docs
  remotes/origin/clayphi/issue-916-tiers
  remotes/origin/clayphi/issue-921
  remotes/origin/clayphi/issue-921-followup
  remotes/origin/clayphi/issue-922
  remotes/origin/clayphi/issue-923
  remotes/origin/clayphi/issue-923-followup
  remotes/origin/clayphi/issue-926
  remotes/origin/clayphi/issue-932-agent-tier-access
  remotes/origin/clayphi/issue-963
  remotes/origin/clayphi/issue-963-full-scan
  remotes/origin/clayphi/issue-970
  remotes/origin/clayphi/issue-970-plugin
  remotes/origin/clayphi/iteration-3-clay-addendum
  remotes/origin/clayphi/iteration-3-ryan-ironops-addendum
  remotes/origin/clayphi/iteration-3-william-addendum
  remotes/origin/clayphi/iteration-3-work-files
  remotes/origin/clayphi/iteration-3-worktree-cleanup
  remotes/origin/clayphi/iteration-planning-protocol
  remotes/origin/clayphi/orchestrator-655-hub
  remotes/origin/clayphi/release-6.0.0
  remotes/origin/clayphi/rollback-655-build
  remotes/origin/clayphi/sync-master-into-integration-20261125
  remotes/origin/clayphi/v6-post-release
  remotes/origin/clayphi/v61-docs-retention-90
  remotes/origin/clayphi/v61-merge-master
  remotes/origin/clayphi/v61-part-b-map
  remotes/origin/clayphi/v61-post-release
  remotes/origin/clayphi/v61-pr1-doc-skills
  remotes/origin/clayphi/v61-pr2-sc-task
  remotes/origin/clayphi/v61-pr3-mdtm-routes
  remotes/origin/clayphi/v61-pr4-mdtm
  remotes/origin/clayphi/v61-pr5-release
  remotes/origin/coordinators
  remotes/origin/docs/409-606-working-records
  remotes/origin/docs/409-observer-sweep-user-docs
  remotes/origin/docs/409-orca-dashboard-designs
  remotes/origin/docs/606-layout-review-images
  remotes/origin/docs/727-record-longer-conversations-answer
  remotes/origin/docs/ataraxy-labs-eval-plan-remediation
  remotes/origin/docs/auggie-review-workflow-implement-plan
  remotes/origin/docs/blocker-classification-cited-evidence
  remotes/origin/docs/blocker-classification-stage3-ledger
  remotes/origin/docs/ccsession-model-tiers
  remotes/origin/docs/d3-dashboard-answer-counts-as-confirmation
  remotes/origin/docs/dev-guide-unattended-fix
  remotes/origin/docs/gateway-claims-correction
  remotes/origin/docs/issuecleanup-findings-20261126
  remotes/origin/docs/issuecleanup-round2-findings
  remotes/origin/docs/onboarding-deck-default-planner
  remotes/origin/docs/orchestrator-tui-alignment-open-decisions
  remotes/origin/docs/pr-submit-command-ci-preflight
  remotes/origin/docs/recovered-command-evaluation
  remotes/origin/docs/routing-consolidation
  remotes/origin/docs/supervised-orchestration-technical-reference
  remotes/origin/docs/wonsol-evidence
  remotes/origin/feat/553-typesafe-skill-pin
  remotes/origin/feat/769-agent-frontmatter-trim
  remotes/origin/feat/auggie-claim-gate
  remotes/origin/feat/ccsession-role-access
  remotes/origin/feat/ccsession-unified-rename
  remotes/origin/feature/artifact-keeper
  remotes/origin/feature/auggie-review-revagent
  remotes/origin/feature/blocker-classification-stage3
  remotes/origin/feature/blocker-classification-stage3b
  remotes/origin/feature/blocker-classification-stage3c
  remotes/origin/feature/ccsession-native-install
  remotes/origin/feature/ccsession-orca-launch
  remotes/origin/feature/ccsession-repo-keys
  remotes/origin/feature/ccsession-user-access
  remotes/origin/feature/implement-retry-ladder
  remotes/origin/feature/pr-submit-ci-monitor
  remotes/origin/feature/prd-spec-flag
  remotes/origin/feature/remove-framework-sync-codecov
  remotes/origin/fix/346-dots-document-review-contract
  remotes/origin/fix/ccsession-auth-token
  remotes/origin/fix/ccsession-grok-4-7
  remotes/origin/fix/ccsession-orca-title
  remotes/origin/fix/ccsession-shim-to-shim-upstream
  remotes/origin/fix/ccsession-text-only-failover
  remotes/origin/fix/ccsession-window-from-tiers
  remotes/origin/fix/claude-md-worktree-rule-test
  remotes/origin/fix/claude-process-stdin-large-prompts
  remotes/origin/fix/default-branch-integration
  remotes/origin/fix/doc-qa-cosmetic-minor
  remotes/origin/fix/eval-doc-tests
  remotes/origin/fix/gitignore-tests-case
  remotes/origin/fix/implement-session-confirmation
  remotes/origin/fix/issue-501-refactor-handoff
  remotes/origin/fix/issue-540-completion-marker
  remotes/origin/fix/issue-568-swarm-help
  remotes/origin/fix/pr-submit-attended-ci-monitor
  remotes/origin/fix/pr-submit-augment-no-response
  remotes/origin/fix/restore-eval-docs
  remotes/origin/fix/review-severity-rule
  remotes/origin/fix/review-tier5-aliases
  remotes/origin/fix/root-plugin
  remotes/origin/fix/tests-drop-release-artifacts
  remotes/origin/integration
  remotes/origin/ironbelly/702-tag-update-rule
  remotes/origin/ironbelly/BrainstormBudget
  remotes/origin/ironbelly/OrcaCLISkillRefactor
  remotes/origin/ironbelly/brainstorm-reflect-panel
  remotes/origin/ironbelly/claim-handoff-b
  remotes/origin/ironbelly/closeout-mirror-fix
  remotes/origin/ironbelly/codegraph-release-monitor-plan
  remotes/origin/ironbelly/coordinator-glossary-wording
  remotes/origin/ironbelly/design-doc-shim-title-check
  remotes/origin/ironbelly/docs-findings-fix
  remotes/origin/ironbelly/docs-q30-obs
  remotes/origin/ironbelly/drop-person-opened
  remotes/origin/ironbelly/eval-severity-rule-test
  remotes/origin/ironbelly/eval-tasklist-review-panel
  remotes/origin/ironbelly/fix-comparison-pr-686-690-status
  remotes/origin/ironbelly/fix-flaky-parallel-thread-test
  remotes/origin/ironbelly/fix-perf-report-tracked-file
  remotes/origin/ironbelly/hook-launch-level-394
  remotes/origin/ironbelly/ic-issue-390
  remotes/origin/ironbelly/ic-issue-395
  remotes/origin/ironbelly/issue-1000
  remotes/origin/ironbelly/issue-1001
  remotes/origin/ironbelly/issue-1002
  remotes/origin/ironbelly/issue-1003
  remotes/origin/ironbelly/issue-1004
  remotes/origin/ironbelly/issue-1006
  remotes/origin/ironbelly/issue-1007
  remotes/origin/ironbelly/issue-1009
  remotes/origin/ironbelly/issue-1010
  remotes/origin/ironbelly/issue-1011
  remotes/origin/ironbelly/issue-1013
  remotes/origin/ironbelly/issue-1030
  remotes/origin/ironbelly/issue-1057
  remotes/origin/ironbelly/issue-330-ponytail-plugin
  remotes/origin/ironbelly/issue-331-records
  remotes/origin/ironbelly/issue-339-orchestrator-mode
  remotes/origin/ironbelly/issue-384-ccsession-model-aliases
  remotes/origin/ironbelly/issue-384-launcher-tier-aliases
  remotes/origin/ironbelly/issue-440
  remotes/origin/ironbelly/issue-441
  remotes/origin/ironbelly/issue-442-runbook
  remotes/origin/ironbelly/issue-446
  remotes/origin/ironbelly/issue-462
  remotes/origin/ironbelly/issue-463
  remotes/origin/ironbelly/issue-504
  remotes/origin/ironbelly/issue-517
  remotes/origin/ironbelly/issue-590
  remotes/origin/ironbelly/issue-597
  remotes/origin/ironbelly/issue-597-evidence
  remotes/origin/ironbelly/issue-624
  remotes/origin/ironbelly/issue-624-reviser-pin
  remotes/origin/ironbelly/issue-679
  remotes/origin/ironbelly/issue-691-launch-result
  remotes/origin/ironbelly/issue-691-ob-h2-evidence
  remotes/origin/ironbelly/issue-691-part-b
  remotes/origin/ironbelly/issue-698
  remotes/origin/ironbelly/issue-703
  remotes/origin/ironbelly/issue-725
  remotes/origin/ironbelly/issue-751
  remotes/origin/ironbelly/issue-755
  remotes/origin/ironbelly/issue-755-fix
  remotes/origin/ironbelly/issue-755-procfix
  remotes/origin/ironbelly/issue-755-result
  remotes/origin/ironbelly/issue-755-runuse
  remotes/origin/ironbelly/issue-766
  remotes/origin/ironbelly/issue-766-impl
  remotes/origin/ironbelly/issue-766-md
  remotes/origin/ironbelly/issue-766-rel
  remotes/origin/ironbelly/issue-771
  remotes/origin/ironbelly/issue-771-archive-fix
  remotes/origin/ironbelly/issue-772
  remotes/origin/ironbelly/issue-790
  remotes/origin/ironbelly/issue-790-brief
  remotes/origin/ironbelly/issue-816
  remotes/origin/ironbelly/issue-818
  remotes/origin/ironbelly/issue-818-w10
  remotes/origin/ironbelly/issue-818-w10b
  remotes/origin/ironbelly/issue-819
  remotes/origin/ironbelly/issue-842
  remotes/origin/ironbelly/issue-890
  remotes/origin/ironbelly/issue-890-followup
  remotes/origin/ironbelly/issue-890-impl
  remotes/origin/ironbelly/issue-891
  remotes/origin/ironbelly/issue-891-fup
  remotes/origin/ironbelly/issue-942
  remotes/origin/ironbelly/issue-949
  remotes/origin/ironbelly/issue-950
  remotes/origin/ironbelly/issue-997
  remotes/origin/ironbelly/issue-998
  remotes/origin/ironbelly/issue-watcher-zero-setup-plan
  remotes/origin/ironbelly/l2-refusal-observations
  remotes/origin/ironbelly/launch-gate-flip
  remotes/origin/ironbelly/launch-level-risk-note
  remotes/origin/ironbelly/no-person-opened-requirement
  remotes/origin/ironbelly/one-coordinator-per-project
  remotes/origin/ironbelly/open-decisions
  remotes/origin/ironbelly/open-decisions-update
  remotes/origin/ironbelly/orch-ledger-20261122
  remotes/origin/ironbelly/post-release-v5.0.0
  remotes/origin/ironbelly/pr369-followup-record
  remotes/origin/ironbelly/record-r38-merged-watcher-design
  remotes/origin/ironbelly/refactor-sc-auggie-review-remediation
  remotes/origin/ironbelly/release-v5.0.0
  remotes/origin/ironbelly/release-v5.0.0-include-347
  remotes/origin/ironbelly/restore-gaps-after-pr-700
  remotes/origin/ironbelly/revert-pr-682
  remotes/origin/ironbelly/ruleset-702
  remotes/origin/ironbelly/run-ledger
  remotes/origin/ironbelly/shadow-runs
  remotes/origin/ironbelly/stage-skip-recommend
  remotes/origin/ironbelly/superseded-prompts-symlink-guard
  remotes/origin/ironbelly/unattended-flag-docs
  remotes/origin/ironbelly/wonsol-default
  remotes/origin/ironbelly/x06-contract-wording
  remotes/origin/master
  remotes/origin/pr-686
  remotes/origin/reflectWrapper
  remotes/origin/revert-1032-clayphi/issue-921
  remotes/origin/revert-478-346Claude-p2-severity-mapping
  remotes/origin/revert/658-squash-release
  remotes/origin/scratch/361-base
  remotes/origin/scratch/361-go
  remotes/origin/scratch/361-head
  remotes/origin/sync/framework
  remotes/origin/zz-ruleset-selftest
```

## Start snapshot: orca worktree list

Command: `orca worktree list`

```text
de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/IronClaude  refs/heads/master  host=local  /home/coder/workspaces/IronClaude
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/IronClaude/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse
linkedIssue: null
comment: 

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1000  refs/heads/ironbelly/issue-1000  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1000
displayName: issue-1000
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1000

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1001  refs/heads/ironbelly/issue-1001  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1001
displayName: issue-1001
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1001

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1002  refs/heads/ironbelly/issue-1002  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1002
displayName: issue-1002
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1002

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1003  refs/heads/ironbelly/issue-1003  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1003
displayName: issue-1003
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1003

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1004  refs/heads/ironbelly/issue-1004  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1004
displayName: issue-1004
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1004

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1006  refs/heads/ironbelly/issue-1006  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1006
displayName: issue-1006
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1006

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1007  refs/heads/ironbelly/issue-1007  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1007
displayName: issue-1007
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1007

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1009  refs/heads/ironbelly/issue-1009  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1009
displayName: issue-1009
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1009

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1010  refs/heads/ironbelly/issue-1010  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1010
displayName: issue-1010
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1010

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1011  refs/heads/ironbelly/issue-1011  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1011
displayName: issue-1011
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1011

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1057  refs/heads/ironbelly/issue-1057  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1057
displayName: issue-1057
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1057

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-718  refs/heads/ironbelly/issue-718  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-718
displayName: issue-718
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#718

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-725  refs/heads/ironbelly/issue-725  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-725
displayName: issue-725
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#725

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse  refs/heads/ironbelly/issue-755-procfix  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse
displayName: issue-755-runuse
parentWorktreeId: de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/Coordinator
childWorktreeIds: []
linkedIssue: null
comment: 

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-772  refs/heads/ironbelly/issue-772  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-772
displayName: issue-772
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#772

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-818  refs/heads/ironbelly/issue-818-w10b  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-818
displayName: issue-818
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#818

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-819  refs/heads/ironbelly/issue-819  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-819
displayName: issue-819
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#819

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-950  refs/heads/ironbelly/issue-950  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-950
displayName: issue-950
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#950

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/Coder  refs/heads/feat/494-release-b  host=local  /home/coder/workspaces/Coder
displayName: feat/494-release-b
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/worktrees/Coder/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/Coder/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/worktrees/Coder/issue-516  refs/heads/ironbelly/issue-552  host=local  /home/coder/workspaces/worktrees/Coder/issue-516
displayName: issue-516
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/worktrees/Coder/issue-545  refs/heads/main  host=local  /home/coder/workspaces/worktrees/Coder/issue-545
displayName: issue-545
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/Coder#545

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/worktrees/Coder/main  refs/heads/Orchestration  host=local  /home/coder/workspaces/worktrees/Coder/main
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

2c12da7f-7b7e-4a5c-9d43-ce9369c5964a::/home/coder/workspaces/IronOrca  refs/heads/main  host=local  /home/coder/workspaces/IronOrca
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

2c12da7f-7b7e-4a5c-9d43-ce9369c5964a::/home/coder/workspaces/worktrees/IronOrca/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/IronOrca/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

4daf624c-6502-4191-ab5f-ad45c1e0ac18::/home/coder/workspaces/Ironeye  refs/heads/main  host=local  /home/coder/workspaces/Ironeye
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

4daf624c-6502-4191-ab5f-ad45c1e0ac18::/home/coder/workspaces/worktrees/Ironeye/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/Ironeye/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

4daf624c-6502-4191-ab5f-ad45c1e0ac18::/home/coder/workspaces/worktrees/Ironeye/feature-laminar-synthetic-pilot-2  refs/heads/research/laminar-ironbrain-overlap-20261108  host=local  /home/coder/workspaces/worktrees/Ironeye/feature-laminar-synthetic-pilot-2
displayName: feature/laminar-synthetic-pilot
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

4daf624c-6502-4191-ab5f-ad45c1e0ac18::/home/coder/workspaces/worktrees/Ironeye/main  refs/heads/ironbelly/main  host=local  /home/coder/workspaces/worktrees/Ironeye/main
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/Ironbrain  refs/heads/main  host=local  /home/coder/workspaces/Ironbrain
displayName: main
parentWorktreeId: null
childWorktreeIds: fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-a-platforms,fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-b-compose,fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-c-agent-native
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/Ironbrain/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-a-platforms  refs/heads/ironbelly/ironbrain-alt-a-platforms  host=local  /home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-a-platforms
displayName: ironbrain-alt-a-platforms
parentWorktreeId: fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/Ironbrain
childWorktreeIds: []
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-b-compose  refs/heads/ironbelly/ironbrain-alt-b-compose  host=local  /home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-b-compose
displayName: ironbrain-alt-b-compose
parentWorktreeId: fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/Ironbrain
childWorktreeIds: []
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-c-agent-native  refs/heads/ironbelly/ironbrain-alt-c-agent-native  host=local  /home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-c-agent-native
displayName: ironbrain-alt-c-agent-native
parentWorktreeId: fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/Ironbrain
childWorktreeIds: []
linkedIssue: null
comment: 

3322aec2-6817-418a-ae5a-7c0b58b8511f::/home/coder/workspaces/orchestrator-sandbox  refs/heads/main  host=local  /home/coder/workspaces/orchestrator-sandbox
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

3322aec2-6817-418a-ae5a-7c0b58b8511f::/home/coder/workspaces/worktrees/orchestrator-sandbox/Coordinator  refs/heads/ironbelly/Coordinator  host=local  /home/coder/workspaces/worktrees/orchestrator-sandbox/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

3322aec2-6817-418a-ae5a-7c0b58b8511f::/home/coder/workspaces/worktrees/orchestrator-sandbox/rehearsal-r1  refs/heads/ironbelly/rehearsal-r1  host=local  /home/coder/workspaces/worktrees/orchestrator-sandbox/rehearsal-r1
displayName: rehearsal-r1
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

scope: local
```

## git fetch origin

Command: `git fetch origin`

```text
[exit 0]
```

## Integration commit

Command: `git rev-parse origin/integration`

```text
213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56
[exit 0]
```

## Shadow-runs range

Command: `git log --oneline origin/integration..origin/ironbelly/shadow-runs`

```text
8994079e8 docs(blocker-classification): handover note for stage 3, planning session closed
58f8b9857 docs(blocker-classification): archive superseded stage 1 package, record stage 0 and 1 results, bar citing the regrade as evidence in stage 3
bccc449dc feat(review): add safety-scan command and print-only follow-up paragraph (issue 552 stage 1)
9a8149af3 docs(blocker-classification): stage 0 done (inventory, regrade, control test, spec errata) and stage 1 plan regenerated
7f87ad9f7 docs(blocker-classification): record owner approval of the open-question recommendations
80f8f73fa docs(blocker-classification): record owner approval of the plugin twin copy
6a148a1ec docs(blocker-classification): cuts debate, 54 tasks in 5 plans trimmed to 19 in 4, open questions rewritten
f33c467b8 docs(blocker-classification): per-stage plan packages, stage 0 to 4 reflect reviews, program evidence
ad8f57560 docs(review-panel): tech-research run 2 report, research, synthesis, debates and QA for the unified Review Panel
50d4d2b9d docs(review-panel): tech-research run 1 report, research, synthesis, debates and QA for the unified Review Panel
792cf8c52 docs(reflect): shadow-run evidence, troubleshoot report and the 5x3 model-combination experiment
c2e3347d3 fix(reflect): reviewer brief names the exact findings heading
9874d63fb fix(reflect): shadow steps pin the card model, write merged-verdict.yaml, require the schema in the reviewer brief
[exit 0]
hash count: 13
```

## Issue 549

Command: `gh issue view 549 --repo IronbellyOrg/IronClaude --json state,closedAt`

```text
{"closedAt":"2026-12-02T01:54:18Z","state":"CLOSED"}
[exit 0]
```

## Issue 1010

Command: `gh issue view 1010 --repo IronbellyOrg/IronClaude --json state`

```text
{"state":"OPEN"}
[exit 0]
```

## Pull request 1075

Command: `gh pr view 1075 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Pull request 1074

Command: `gh pr view 1074 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Pull request 1073

Command: `gh pr view 1073 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Pull request 1072

Command: `gh pr view 1072 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Pull request 1071

Command: `gh pr view 1071 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Pull request 1070

Command: `gh pr view 1070 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Pull request 1068

Command: `gh pr view 1068 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Pull request 1067

Command: `gh pr view 1067 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":"2026-12-02T13:08:12Z","state":"MERGED"}
[exit 0]
```

## Pull request 1064

Command: `gh pr view 1064 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":"2026-12-02T13:08:07Z","state":"MERGED"}
[exit 0]
```

## Pull request 953

Command: `gh pr view 953 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Pull request 951

Command: `gh pr view 951 --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName`

```text
{"baseRefName":"integration","mergedAt":null,"state":"OPEN"}
[exit 0]
```

## Research folder on integration

Command: `git ls-tree -r --name-only origin/integration -- .dev/research/review-panel-unify`

```text
.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md
.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md
.dev/research/review-panel-unify/rp-4-unification-plan.md
[exit 0]
```

## Archive folder listing

Command: `ls -la /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/archive/worktree-leftovers-20261202/`

```text
total 24
drwxr-xr-x 6 coder coder 4096 Dec  2 06:13 .
drwxr-xr-x 9 coder coder 4096 Dec  2 06:08 ..
drwxr-xr-x 3 coder coder 4096 Dec  2 06:08 issue-549-rpanel
drwxr-xr-x 3 coder coder 4096 Dec  2 06:08 issue-695
drwxr-xr-x 3 coder coder 4096 Dec  2 06:08 issue-997
drwxr-xr-x 3 coder coder 4096 Dec  2 06:13 issue-998
[exit 0]
```

## End snapshot: git branch -a

Command: `git branch -a`

```text
  409-Phase2
+ Coordinator
  backup/issue-624-before-697
  backup/pre-rebase-phase2-1793367773
  docs/409-observer-sweep-user-docs
  docs/409-orca-dashboard-designs
  docs/409-question-link-gate
  docs/409-question-text-decision
  docs/445-model-tiers-start-tier1b
  docs/606-layout-review-images
  docs/727-record-longer-conversations-answer
  docs/blocker-classification-stage3-ledger
  feature/blocker-classification-stage3
  feature/blocker-classification-stage3c
  fix/claude-md-worktree-rule-test
  fix/review-severity-rule
  fix/review-tier5-aliases
  ironbelly/Issuecleanup
  ironbelly/OrcaCLICommandRefactor-P2
  ironbelly/OrcaCLICommandRefactor-Specs
  ironbelly/Realign
  ironbelly/RefactorIssueClaimPipeline
  ironbelly/apply-bctx-plan-findings
  ironbelly/brainstorm-reflect-panel
  ironbelly/cifail
  ironbelly/claim-handoff-b
  ironbelly/claim-handoff-planb
  ironbelly/codegraph-release-monitor
  ironbelly/design-doc-shim-title-check
  ironbelly/eval-severity-rule-test
  ironbelly/exp346-s1-armA-repA
  ironbelly/exp346-s1-armA-repB
  ironbelly/finish-leftover-implement-plans
  ironbelly/fix-flaky-parallel-thread-test
  ironbelly/hook-launch-level-394
+ ironbelly/issue-1000
+ ironbelly/issue-1001
+ ironbelly/issue-1002
+ ironbelly/issue-1003
+ ironbelly/issue-1004
+ ironbelly/issue-1006
+ ironbelly/issue-1007
+ ironbelly/issue-1009
+ ironbelly/issue-1010
* ironbelly/issue-1011
+ ironbelly/issue-1057
  ironbelly/issue-305-pr-submit-conflicts
  ironbelly/issue-330-ponytail-plugin
  ironbelly/issue-331-github-issue-watcher
  ironbelly/issue-339-orchestrator-mode
  ironbelly/issue-361-late-conflict-resync
  ironbelly/issue-409-mvp
  ironbelly/issue-438
  ironbelly/issue-442-runbook
  ironbelly/issue-597
  ironbelly/issue-624
  ironbelly/issue-679
  ironbelly/issue-691-launch-result
  ironbelly/issue-691-part-b
+ ironbelly/issue-718
+ ironbelly/issue-725
  ironbelly/issue-755
+ ironbelly/issue-755-procfix
  ironbelly/issue-755-result
  ironbelly/issue-755-runuse
  ironbelly/issue-766
  ironbelly/issue-766-impl
  ironbelly/issue-766-rel
  ironbelly/issue-771
+ ironbelly/issue-772
  ironbelly/issue-790
  ironbelly/issue-818
  ironbelly/issue-818-w10
+ ironbelly/issue-818-w10b
+ ironbelly/issue-819
  ironbelly/issue-842
  ironbelly/issue-890
  ironbelly/issue-890-followup
  ironbelly/issue-891
+ ironbelly/issue-950
  ironbelly/issue-watcher-zero-setup-plan
  ironbelly/no-person-opened-requirement
  ironbelly/no-sc-task-recommendation
  ironbelly/one-coordinator-per-project
  ironbelly/orca-worktree-agent-rule
  ironbelly/orch-ledger-20261122
  ironbelly/record-r38-merged-watcher-design
  ironbelly/release-gate-flip
  ironbelly/remove-approved-route
  ironbelly/revert-pr-682
  ironbelly/reviser-pin-fix
  ironbelly/ruleset-702
  ironbelly/sc-issue-claim-pipeline-flag
  ironbelly/scratch-361
  ironbelly/shadow-runs
  ironbelly/shim-check-title-signal
  ironbelly/triage-bctx-plan-m05-m17
  ironbelly/wonsol-default
+ master
  remotes/origin/346Claude-ab-experiment-artifacts
  remotes/origin/346Claude-ab1-k3-union-verify
  remotes/origin/346Claude-ab2-verify-gate
  remotes/origin/346Claude-ab3-final-gate
  remotes/origin/346Claude-integration
  remotes/origin/346Claude-jev-0-shared
  remotes/origin/346Claude-jev-e1e4-fix-closure
  remotes/origin/346Claude-jev-e2-priority-hints
  remotes/origin/346Claude-jev-e3-confirmation-screen
  remotes/origin/346Claude-jev-e5-assurance-headroom
  remotes/origin/346Claude-p2-severity-mapping
  remotes/origin/346Claude-p3-installer-kept-file-warning
  remotes/origin/346Claude-p6a-briefs-in-command
  remotes/origin/346Claude-p6b-briefs-in-howwework
  remotes/origin/346Claude-p6c-briefs-in-rules-prompts
  remotes/origin/346Claude-p7a-single-home-evidence
  remotes/origin/346Claude-p7b-mirrored-core-drift-test
  remotes/origin/346Claude-pn1-panel-merge-ledger
  remotes/origin/346Claude-pn2-mechanical-lint
  remotes/origin/346Claude-pn3-capture-recapture
  remotes/origin/346Claude-pn4-live-panel
  remotes/origin/346Claude-pn4-live-panel-7slot
  remotes/origin/346Claude-pn4-review-followup
  remotes/origin/346GPT-integration
  remotes/origin/HEAD -> origin/master
  remotes/origin/IB-Lea/e3-313-local
  remotes/origin/IB-Lea/e3-376-local
  remotes/origin/IB-Lea/e3-825-replay
  remotes/origin/IB-Lea/swarm-postmerge-reconciliation
  remotes/origin/IB-Lea/swarm-pr01-context
  remotes/origin/IB-Lea/swarm-pr02-raw
  remotes/origin/IB-Lea/swarm-pr03-next-command
  remotes/origin/IB-Lea/swarm-pr04-provider-inputs
  remotes/origin/IB-Lea/swarm-pr05-provenance
  remotes/origin/IB-Lea/swarm-pr06-safe-discovery
  remotes/origin/Implement_Loosen
  remotes/origin/ReflectInTaskList
  remotes/origin/brainstorm/t2-bare-reviewer-adjunct
  remotes/origin/chore/ci-followup-sync-guard-readme
  remotes/origin/chore/preserve-retired-worktree-artifacts
  remotes/origin/chore/remove-superseded-spec-plan
  remotes/origin/chore/serena-reflect-deviation-memory
  remotes/origin/chore/sprint-progress-report-template
  remotes/origin/chore/tasks-review-loops-done-t5-ruling
  remotes/origin/claude/task-builder-template-review-rqaq63
  remotes/origin/claude/wizardly-bardeen-7weamb
  remotes/origin/clayphi/433-ccsession-orca-resume
  remotes/origin/clayphi/archive-orchestrator-655-20261120
  remotes/origin/clayphi/ccsession-failover-392
  remotes/origin/clayphi/ccsession-repo-heading-retention
  remotes/origin/clayphi/ccsession-saved-sessions
  remotes/origin/clayphi/claim-blocked-by-848
  remotes/origin/clayphi/closeout-plugin-sync
  remotes/origin/clayphi/docs-v5-impact-validation
  remotes/origin/clayphi/help-472-473
  remotes/origin/clayphi/issue-289-rest
  remotes/origin/clayphi/issue-290
  remotes/origin/clayphi/issue-326
  remotes/origin/clayphi/issue-352
  remotes/origin/clayphi/issue-393
  remotes/origin/clayphi/issue-599
  remotes/origin/clayphi/issue-610
  remotes/origin/clayphi/issue-611
  remotes/origin/clayphi/issue-611-corpus
  remotes/origin/clayphi/issue-651-plan-fields
  remotes/origin/clayphi/issue-655-pr-a
  remotes/origin/clayphi/issue-655-pr-b-b1
  remotes/origin/clayphi/issue-655-pr-b-b2
  remotes/origin/clayphi/issue-655-pr-b-b3a
  remotes/origin/clayphi/issue-655-pr-b-b4a
  remotes/origin/clayphi/issue-655-pr-b-b5
  remotes/origin/clayphi/issue-655-pr-c
  remotes/origin/clayphi/issue-655-pr-d
  remotes/origin/clayphi/issue-655-pr-p
  remotes/origin/clayphi/issue-655-spec
  remotes/origin/clayphi/issue-655-spec-pr
  remotes/origin/clayphi/issue-668
  remotes/origin/clayphi/issue-668-build-p1
  remotes/origin/clayphi/issue-668-build-p2
  remotes/origin/clayphi/issue-668-build-p3
  remotes/origin/clayphi/issue-676
  remotes/origin/clayphi/issue-687
  remotes/origin/clayphi/issue-721
  remotes/origin/clayphi/issue-758
  remotes/origin/clayphi/issue-764
  remotes/origin/clayphi/issue-764-playwright-off
  remotes/origin/clayphi/issue-765
  remotes/origin/clayphi/issue-780
  remotes/origin/clayphi/issue-780-orca-project-id
  remotes/origin/clayphi/issue-826
  remotes/origin/clayphi/issue-826-release-page-checks-note
  remotes/origin/clayphi/issue-834
  remotes/origin/clayphi/issue-834-clean
  remotes/origin/clayphi/issue-834-rest
  remotes/origin/clayphi/issue-837
  remotes/origin/clayphi/issue-838
  remotes/origin/clayphi/issue-838-cmp
  remotes/origin/clayphi/issue-877
  remotes/origin/clayphi/issue-877-diffgate
  remotes/origin/clayphi/issue-877-promote
  remotes/origin/clayphi/issue-879
  remotes/origin/clayphi/issue-879-followups
  remotes/origin/clayphi/issue-898
  remotes/origin/clayphi/issue-899
  remotes/origin/clayphi/issue-901
  remotes/origin/clayphi/issue-901-followup
  remotes/origin/clayphi/issue-915
  remotes/origin/clayphi/issue-915-effort
  remotes/origin/clayphi/issue-915-part2
  remotes/origin/clayphi/issue-915-routes
  remotes/origin/clayphi/issue-916
  remotes/origin/clayphi/issue-916-docs
  remotes/origin/clayphi/issue-916-tiers
  remotes/origin/clayphi/issue-921
  remotes/origin/clayphi/issue-921-followup
  remotes/origin/clayphi/issue-922
  remotes/origin/clayphi/issue-923
  remotes/origin/clayphi/issue-923-followup
  remotes/origin/clayphi/issue-926
  remotes/origin/clayphi/issue-932-agent-tier-access
  remotes/origin/clayphi/issue-963
  remotes/origin/clayphi/issue-963-full-scan
  remotes/origin/clayphi/issue-970
  remotes/origin/clayphi/issue-970-plugin
  remotes/origin/clayphi/iteration-3-clay-addendum
  remotes/origin/clayphi/iteration-3-ryan-ironops-addendum
  remotes/origin/clayphi/iteration-3-william-addendum
  remotes/origin/clayphi/iteration-3-work-files
  remotes/origin/clayphi/iteration-3-worktree-cleanup
  remotes/origin/clayphi/iteration-planning-protocol
  remotes/origin/clayphi/orchestrator-655-hub
  remotes/origin/clayphi/release-6.0.0
  remotes/origin/clayphi/rollback-655-build
  remotes/origin/clayphi/sync-master-into-integration-20261125
  remotes/origin/clayphi/v6-post-release
  remotes/origin/clayphi/v61-docs-retention-90
  remotes/origin/clayphi/v61-merge-master
  remotes/origin/clayphi/v61-part-b-map
  remotes/origin/clayphi/v61-post-release
  remotes/origin/clayphi/v61-pr1-doc-skills
  remotes/origin/clayphi/v61-pr2-sc-task
  remotes/origin/clayphi/v61-pr3-mdtm-routes
  remotes/origin/clayphi/v61-pr4-mdtm
  remotes/origin/clayphi/v61-pr5-release
  remotes/origin/coordinators
  remotes/origin/docs/409-606-working-records
  remotes/origin/docs/409-observer-sweep-user-docs
  remotes/origin/docs/409-orca-dashboard-designs
  remotes/origin/docs/606-layout-review-images
  remotes/origin/docs/727-record-longer-conversations-answer
  remotes/origin/docs/ataraxy-labs-eval-plan-remediation
  remotes/origin/docs/auggie-review-workflow-implement-plan
  remotes/origin/docs/blocker-classification-cited-evidence
  remotes/origin/docs/blocker-classification-stage3-ledger
  remotes/origin/docs/ccsession-model-tiers
  remotes/origin/docs/d3-dashboard-answer-counts-as-confirmation
  remotes/origin/docs/dev-guide-unattended-fix
  remotes/origin/docs/gateway-claims-correction
  remotes/origin/docs/issuecleanup-findings-20261126
  remotes/origin/docs/issuecleanup-round2-findings
  remotes/origin/docs/onboarding-deck-default-planner
  remotes/origin/docs/orchestrator-tui-alignment-open-decisions
  remotes/origin/docs/pr-submit-command-ci-preflight
  remotes/origin/docs/recovered-command-evaluation
  remotes/origin/docs/routing-consolidation
  remotes/origin/docs/supervised-orchestration-technical-reference
  remotes/origin/docs/wonsol-evidence
  remotes/origin/feat/553-typesafe-skill-pin
  remotes/origin/feat/769-agent-frontmatter-trim
  remotes/origin/feat/auggie-claim-gate
  remotes/origin/feat/ccsession-role-access
  remotes/origin/feat/ccsession-unified-rename
  remotes/origin/feature/artifact-keeper
  remotes/origin/feature/auggie-review-revagent
  remotes/origin/feature/blocker-classification-stage3
  remotes/origin/feature/blocker-classification-stage3b
  remotes/origin/feature/blocker-classification-stage3c
  remotes/origin/feature/ccsession-native-install
  remotes/origin/feature/ccsession-orca-launch
  remotes/origin/feature/ccsession-repo-keys
  remotes/origin/feature/ccsession-user-access
  remotes/origin/feature/implement-retry-ladder
  remotes/origin/feature/pr-submit-ci-monitor
  remotes/origin/feature/prd-spec-flag
  remotes/origin/feature/remove-framework-sync-codecov
  remotes/origin/fix/346-dots-document-review-contract
  remotes/origin/fix/ccsession-auth-token
  remotes/origin/fix/ccsession-grok-4-7
  remotes/origin/fix/ccsession-orca-title
  remotes/origin/fix/ccsession-shim-to-shim-upstream
  remotes/origin/fix/ccsession-text-only-failover
  remotes/origin/fix/ccsession-window-from-tiers
  remotes/origin/fix/claude-md-worktree-rule-test
  remotes/origin/fix/claude-process-stdin-large-prompts
  remotes/origin/fix/default-branch-integration
  remotes/origin/fix/doc-qa-cosmetic-minor
  remotes/origin/fix/eval-doc-tests
  remotes/origin/fix/gitignore-tests-case
  remotes/origin/fix/implement-session-confirmation
  remotes/origin/fix/issue-501-refactor-handoff
  remotes/origin/fix/issue-540-completion-marker
  remotes/origin/fix/issue-568-swarm-help
  remotes/origin/fix/pr-submit-attended-ci-monitor
  remotes/origin/fix/pr-submit-augment-no-response
  remotes/origin/fix/restore-eval-docs
  remotes/origin/fix/review-severity-rule
  remotes/origin/fix/review-tier5-aliases
  remotes/origin/fix/root-plugin
  remotes/origin/fix/tests-drop-release-artifacts
  remotes/origin/integration
  remotes/origin/ironbelly/702-tag-update-rule
  remotes/origin/ironbelly/BrainstormBudget
  remotes/origin/ironbelly/OrcaCLISkillRefactor
  remotes/origin/ironbelly/brainstorm-reflect-panel
  remotes/origin/ironbelly/claim-handoff-b
  remotes/origin/ironbelly/closeout-mirror-fix
  remotes/origin/ironbelly/codegraph-release-monitor-plan
  remotes/origin/ironbelly/coordinator-glossary-wording
  remotes/origin/ironbelly/design-doc-shim-title-check
  remotes/origin/ironbelly/docs-findings-fix
  remotes/origin/ironbelly/docs-q30-obs
  remotes/origin/ironbelly/drop-person-opened
  remotes/origin/ironbelly/eval-severity-rule-test
  remotes/origin/ironbelly/eval-tasklist-review-panel
  remotes/origin/ironbelly/fix-comparison-pr-686-690-status
  remotes/origin/ironbelly/fix-flaky-parallel-thread-test
  remotes/origin/ironbelly/fix-perf-report-tracked-file
  remotes/origin/ironbelly/hook-launch-level-394
  remotes/origin/ironbelly/ic-issue-390
  remotes/origin/ironbelly/ic-issue-395
  remotes/origin/ironbelly/issue-1000
  remotes/origin/ironbelly/issue-1001
  remotes/origin/ironbelly/issue-1002
  remotes/origin/ironbelly/issue-1003
  remotes/origin/ironbelly/issue-1004
  remotes/origin/ironbelly/issue-1006
  remotes/origin/ironbelly/issue-1007
  remotes/origin/ironbelly/issue-1009
  remotes/origin/ironbelly/issue-1010
  remotes/origin/ironbelly/issue-1011
  remotes/origin/ironbelly/issue-1013
  remotes/origin/ironbelly/issue-1030
  remotes/origin/ironbelly/issue-1057
  remotes/origin/ironbelly/issue-330-ponytail-plugin
  remotes/origin/ironbelly/issue-331-records
  remotes/origin/ironbelly/issue-339-orchestrator-mode
  remotes/origin/ironbelly/issue-384-ccsession-model-aliases
  remotes/origin/ironbelly/issue-384-launcher-tier-aliases
  remotes/origin/ironbelly/issue-440
  remotes/origin/ironbelly/issue-441
  remotes/origin/ironbelly/issue-442-runbook
  remotes/origin/ironbelly/issue-446
  remotes/origin/ironbelly/issue-462
  remotes/origin/ironbelly/issue-463
  remotes/origin/ironbelly/issue-504
  remotes/origin/ironbelly/issue-517
  remotes/origin/ironbelly/issue-590
  remotes/origin/ironbelly/issue-597
  remotes/origin/ironbelly/issue-597-evidence
  remotes/origin/ironbelly/issue-624
  remotes/origin/ironbelly/issue-624-reviser-pin
  remotes/origin/ironbelly/issue-679
  remotes/origin/ironbelly/issue-691-launch-result
  remotes/origin/ironbelly/issue-691-ob-h2-evidence
  remotes/origin/ironbelly/issue-691-part-b
  remotes/origin/ironbelly/issue-698
  remotes/origin/ironbelly/issue-703
  remotes/origin/ironbelly/issue-725
  remotes/origin/ironbelly/issue-751
  remotes/origin/ironbelly/issue-755
  remotes/origin/ironbelly/issue-755-fix
  remotes/origin/ironbelly/issue-755-procfix
  remotes/origin/ironbelly/issue-755-result
  remotes/origin/ironbelly/issue-755-runuse
  remotes/origin/ironbelly/issue-766
  remotes/origin/ironbelly/issue-766-impl
  remotes/origin/ironbelly/issue-766-md
  remotes/origin/ironbelly/issue-766-rel
  remotes/origin/ironbelly/issue-771
  remotes/origin/ironbelly/issue-771-archive-fix
  remotes/origin/ironbelly/issue-772
  remotes/origin/ironbelly/issue-790
  remotes/origin/ironbelly/issue-790-brief
  remotes/origin/ironbelly/issue-816
  remotes/origin/ironbelly/issue-818
  remotes/origin/ironbelly/issue-818-w10
  remotes/origin/ironbelly/issue-818-w10b
  remotes/origin/ironbelly/issue-819
  remotes/origin/ironbelly/issue-842
  remotes/origin/ironbelly/issue-890
  remotes/origin/ironbelly/issue-890-followup
  remotes/origin/ironbelly/issue-890-impl
  remotes/origin/ironbelly/issue-891
  remotes/origin/ironbelly/issue-891-fup
  remotes/origin/ironbelly/issue-942
  remotes/origin/ironbelly/issue-949
  remotes/origin/ironbelly/issue-950
  remotes/origin/ironbelly/issue-997
  remotes/origin/ironbelly/issue-998
  remotes/origin/ironbelly/issue-watcher-zero-setup-plan
  remotes/origin/ironbelly/l2-refusal-observations
  remotes/origin/ironbelly/launch-gate-flip
  remotes/origin/ironbelly/launch-level-risk-note
  remotes/origin/ironbelly/no-person-opened-requirement
  remotes/origin/ironbelly/one-coordinator-per-project
  remotes/origin/ironbelly/open-decisions
  remotes/origin/ironbelly/open-decisions-update
  remotes/origin/ironbelly/orch-ledger-20261122
  remotes/origin/ironbelly/post-release-v5.0.0
  remotes/origin/ironbelly/pr369-followup-record
  remotes/origin/ironbelly/record-r38-merged-watcher-design
  remotes/origin/ironbelly/refactor-sc-auggie-review-remediation
  remotes/origin/ironbelly/release-v5.0.0
  remotes/origin/ironbelly/release-v5.0.0-include-347
  remotes/origin/ironbelly/restore-gaps-after-pr-700
  remotes/origin/ironbelly/revert-pr-682
  remotes/origin/ironbelly/ruleset-702
  remotes/origin/ironbelly/run-ledger
  remotes/origin/ironbelly/shadow-runs
  remotes/origin/ironbelly/stage-skip-recommend
  remotes/origin/ironbelly/superseded-prompts-symlink-guard
  remotes/origin/ironbelly/unattended-flag-docs
  remotes/origin/ironbelly/wonsol-default
  remotes/origin/ironbelly/x06-contract-wording
  remotes/origin/master
  remotes/origin/pr-686
  remotes/origin/reflectWrapper
  remotes/origin/revert-1032-clayphi/issue-921
  remotes/origin/revert-478-346Claude-p2-severity-mapping
  remotes/origin/revert/658-squash-release
  remotes/origin/scratch/361-base
  remotes/origin/scratch/361-go
  remotes/origin/scratch/361-head
  remotes/origin/sync/framework
  remotes/origin/zz-ruleset-selftest
```

## End snapshot: orca worktree list

Command: `orca worktree list`

```text
de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/IronClaude  refs/heads/master  host=local  /home/coder/workspaces/IronClaude
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/IronClaude/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse
linkedIssue: null
comment: 

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1000  refs/heads/ironbelly/issue-1000  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1000
displayName: issue-1000
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1000

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1001  refs/heads/ironbelly/issue-1001  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1001
displayName: issue-1001
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1001

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1002  refs/heads/ironbelly/issue-1002  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1002
displayName: issue-1002
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1002

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1003  refs/heads/ironbelly/issue-1003  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1003
displayName: issue-1003
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1003

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1004  refs/heads/ironbelly/issue-1004  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1004
displayName: issue-1004
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1004

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1006  refs/heads/ironbelly/issue-1006  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1006
displayName: issue-1006
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1006

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1007  refs/heads/ironbelly/issue-1007  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1007
displayName: issue-1007
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1007

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1009  refs/heads/ironbelly/issue-1009  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1009
displayName: issue-1009
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1009

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1010  refs/heads/ironbelly/issue-1010  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1010
displayName: issue-1010
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1010

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1011  refs/heads/ironbelly/issue-1011  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1011
displayName: issue-1011
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1011

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-1057  refs/heads/ironbelly/issue-1057  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-1057
displayName: issue-1057
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#1057

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-718  refs/heads/ironbelly/issue-718  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-718
displayName: issue-718
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#718

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-725  refs/heads/ironbelly/issue-725  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-725
displayName: issue-725
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#725

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse  refs/heads/ironbelly/issue-755-procfix  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse
displayName: issue-755-runuse
parentWorktreeId: de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/Coordinator
childWorktreeIds: []
linkedIssue: null
comment: 

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-772  refs/heads/ironbelly/issue-772  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-772
displayName: issue-772
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#772

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-818  refs/heads/ironbelly/issue-818-w10b  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-818
displayName: issue-818
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#818

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-819  refs/heads/ironbelly/issue-819  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-819
displayName: issue-819
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#819

de550e99-fa3c-42e2-abfe-1d092771c759::/home/coder/workspaces/worktrees/IronClaude/issue-950  refs/heads/ironbelly/issue-950  host=local  /home/coder/workspaces/worktrees/IronClaude/issue-950
displayName: issue-950
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/IronClaude#950

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/Coder  refs/heads/feat/494-release-b  host=local  /home/coder/workspaces/Coder
displayName: feat/494-release-b
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/worktrees/Coder/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/Coder/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/worktrees/Coder/issue-516  refs/heads/ironbelly/issue-552  host=local  /home/coder/workspaces/worktrees/Coder/issue-516
displayName: issue-516
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/worktrees/Coder/issue-545  refs/heads/main  host=local  /home/coder/workspaces/worktrees/Coder/issue-545
displayName: issue-545
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: sc:issue IronbellyOrg/Coder#545

e1ca5238-cca0-4dce-80d7-2512a554fa93::/home/coder/workspaces/worktrees/Coder/main  refs/heads/Orchestration  host=local  /home/coder/workspaces/worktrees/Coder/main
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

2c12da7f-7b7e-4a5c-9d43-ce9369c5964a::/home/coder/workspaces/IronOrca  refs/heads/main  host=local  /home/coder/workspaces/IronOrca
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

2c12da7f-7b7e-4a5c-9d43-ce9369c5964a::/home/coder/workspaces/worktrees/IronOrca/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/IronOrca/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

4daf624c-6502-4191-ab5f-ad45c1e0ac18::/home/coder/workspaces/Ironeye  refs/heads/main  host=local  /home/coder/workspaces/Ironeye
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

4daf624c-6502-4191-ab5f-ad45c1e0ac18::/home/coder/workspaces/worktrees/Ironeye/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/Ironeye/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

4daf624c-6502-4191-ab5f-ad45c1e0ac18::/home/coder/workspaces/worktrees/Ironeye/feature-laminar-synthetic-pilot-2  refs/heads/research/laminar-ironbrain-overlap-20261108  host=local  /home/coder/workspaces/worktrees/Ironeye/feature-laminar-synthetic-pilot-2
displayName: feature/laminar-synthetic-pilot
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

4daf624c-6502-4191-ab5f-ad45c1e0ac18::/home/coder/workspaces/worktrees/Ironeye/main  refs/heads/ironbelly/main  host=local  /home/coder/workspaces/worktrees/Ironeye/main
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/Ironbrain  refs/heads/main  host=local  /home/coder/workspaces/Ironbrain
displayName: main
parentWorktreeId: null
childWorktreeIds: fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-a-platforms,fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-b-compose,fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-c-agent-native
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/Coordinator  refs/heads/Coordinator  host=local  /home/coder/workspaces/worktrees/Ironbrain/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-a-platforms  refs/heads/ironbelly/ironbrain-alt-a-platforms  host=local  /home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-a-platforms
displayName: ironbrain-alt-a-platforms
parentWorktreeId: fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/Ironbrain
childWorktreeIds: []
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-b-compose  refs/heads/ironbelly/ironbrain-alt-b-compose  host=local  /home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-b-compose
displayName: ironbrain-alt-b-compose
parentWorktreeId: fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/Ironbrain
childWorktreeIds: []
linkedIssue: null
comment: 

fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-c-agent-native  refs/heads/ironbelly/ironbrain-alt-c-agent-native  host=local  /home/coder/workspaces/worktrees/Ironbrain/ironbrain-alt-c-agent-native
displayName: ironbrain-alt-c-agent-native
parentWorktreeId: fc2498b3-908f-405c-bd9a-ba282d320996::/home/coder/workspaces/Ironbrain
childWorktreeIds: []
linkedIssue: null
comment: 

3322aec2-6817-418a-ae5a-7c0b58b8511f::/home/coder/workspaces/orchestrator-sandbox  refs/heads/main  host=local  /home/coder/workspaces/orchestrator-sandbox
displayName: main
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

3322aec2-6817-418a-ae5a-7c0b58b8511f::/home/coder/workspaces/worktrees/orchestrator-sandbox/Coordinator  refs/heads/ironbelly/Coordinator  host=local  /home/coder/workspaces/worktrees/orchestrator-sandbox/Coordinator
displayName: Coordinator
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

3322aec2-6817-418a-ae5a-7c0b58b8511f::/home/coder/workspaces/worktrees/orchestrator-sandbox/rehearsal-r1  refs/heads/ironbelly/rehearsal-r1  host=local  /home/coder/workspaces/worktrees/orchestrator-sandbox/rehearsal-r1
displayName: rehearsal-r1
parentWorktreeId: null
childWorktreeIds: []
linkedIssue: null
comment: 

scope: local
```

## Snapshot difference (start vs end)

Command: `diff of the two git branch -a lists and the two orca worktree list outputs`

```text
git branch -a: identical
orca worktree list: identical
```

## Issue 992: the owner answers for cards D9 and D11 (answer lines only)

Command: `gh issue view 992 --repo IronbellyOrg/IronClaude --json body,comments` (only the lines below were copied)

```text
| S10 | Card D9: #549 closes now; its leftover items (AC4 final check, AC5, AC6, AC8) are carried by RP-14 (#1011), which replaces #549's own close rule (option `D9-a`). | ✅ DECIDED | Owner answer | Yes: 2026-12-02, the owner's chat message "D9-A Close it now" | #549 closed as not planned on 2026-12-02 with a comment pointing to #992 and #1011. RP-14 still records evidence for AC4, AC5, AC6 and AC8 under card D11. |
| S13 | Cards D2, D3, D6, D7, D8, D10, D11, D12: `D2-b`, `D3-b`, `D6-b`, `D7-a`, `D8-a`, `D10-a`, `D11-a`, `D12-a`. | ✅ DECIDED | Owner answer | Yes: 2026-12-02, one chat message listing "D11-A, D3-B, D2-B, D6-b, D12-A, D8-A, D7-A, D10-A" | What each answer does is on its card in the first comment. D12-a's Fable-check part is moot under D6-b (INFERRED). RP-8 and RP-11 close as not planned when the order reaches them (owner's go for each close). |
**✅ Owner answer.** `D9-a`, given in chat on 2026-12-02 ("D9-A Close it now"). Class: Decided. Label: Owner answer. Scope: option a as written in the Options table below: #549 closes now, and RP-14 (#1011) replaces #549's own close rule (AC8) and still records AC4, AC5, AC6 and AC8 under card D11. Next: #549 is closed as not planned with a comment pointing to #992 and #1011. The options, labels and facts below are unchanged from the filed card.
**✅ Owner answer.** `D11-a`, given in chat on 2026-12-02 ("D11-A", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: branches follow the repo rule `<login>/issue-<N>`; no standing unification worktree; RP-14 records these words as replacing #549 AC5 and AC8. The options, labels and facts below are unchanged from the filed card.
```

## Post-fetch snapshots (added after review round 3 on PR 1076)

The first start snapshots above (lines 8 and 449) were taken before `git fetch origin` (line 730). Task 1 criterion T1.AC5 says both snapshots are taken after the fetch, so this section adds a pair that follows the criterion: `git fetch origin` is run first, then `git branch -a` and `orca worktree list` are taken once as the start snapshot and once again 2 seconds later as the end snapshot. Only read-only commands were run; nothing was deleted, moved or created. Captured at (UTC): 2026-12-02T13:31:15Z.

Command: `git fetch origin`

```text

[exit 0]
```

Line counts after the fetch: `git branch -a` 434 lines (start) and 434 lines (end); `orca worktree list` 274 lines (start) and 274 lines (end).

Command: `diff` of the two post-fetch snapshots (start vs end)

```text
git branch -a: identical
orca worktree list: identical
```

Command: `diff` of the earlier pre-fetch start snapshot (lines 8 and 449) against the post-fetch start snapshot, to show what the fetch changed

```text
git branch -a: identical to the pre-fetch start snapshot
orca worktree list: identical to the pre-fetch start snapshot
```

Any line in the last block is a remote ref or worktree that another session moved between the first capture (2026-12-02T13:11:13Z) and now; it is explained by that, not by this task, which ran no command that creates, moves or deletes a branch or worktree.
