# RP-14 record: closeout of issue 549's transition items (issue 1011)

Evidence taken from `origin/integration` at commit `213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56` (committed 2026-12-02T13:08:11Z, "Merge pull request #1067"), captured 2026-12-02T13:11:13Z. This is an evidence record: it changes no code and no test, deletes no worktree or branch, and posts nothing on any issue. The raw command output is in the implementing package's `artifacts/t1-evidence.md`.

| Item | What the item asked | Status today | Card answer or evidence it relies on |
|---|---|---|---|
| AC4 | final check of the research commits on `origin/ironbelly/shadow-runs` | recorded: 13 commits, each with a written reason | RP-1 record section 4, Gate C below |
| AC5 | a standing unification worktree | replaced, not met | card D11, owner answer `D11-A` (issue 992 settled row S13) |
| AC6 | cleanup of old worktrees | recorded as completed cleanup; no branch deleted | coordinator cleanup of 2026-12-02, `orca worktree list` below |
| AC8 | issue 549's own close rule | replaced, not met; issue 549 is CLOSED | card D9, owner answer `D9-A Close it now` (issue 992 settled row S10), and card D11 |

## AC4 and Gate C

Gate C is RP-14's closeout checklist (not RP-4's Gate P). The issue words it as: "`git log origin/integration..origin/ironbelly/shadow-runs` is empty, or each listed commit has a written reason." The range is not empty: at capture time it lists 13 commits, `9874d63fb` through `8994079e8`, the same 13 that RP-1 accounted for, so no hash is new or gone. Each has a written reason, read from section 4 of `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` (RP-1, issue 997; cited here, not rewritten). Every reason is "landed under another hash": #581 is `fc4b22402` and #582 is `64e8eacf2`; RP-1 gives the per-file counts.

| # | Hash | Reason (RP-1 section 4) |
|---|---|---|
| 1 | `9874d63fb` | landed under another hash: #581 (`fc4b22402`) |
| 2 | `c2e3347d3` | landed under another hash: both files are older revisions equal to integration's blobs at #581; integration edited them later in `f2904292e` |
| 3 | `792cf8c52` | landed under another hash: #581, all 1289 files identical |
| 4 | `50d4d2b9d` | landed under another hash: #581, all 186 files identical |
| 5 | `ad8f57560` | landed under another hash: #581, all 534 files identical |
| 6 | `f33c467b8` | landed under another hash: #581, 375 identical; the 22 missing paths have counterparts under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` |
| 7 | `6a148a1ec` | landed under another hash: #581, 282 identical; the 10 missing paths have counterparts under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` |
| 8 | `80f8f73fa` | landed under another hash: its one added line is in integration's OPEN-QUESTIONS.md, last changed by #582 (`64e8eacf2`) |
| 9 | `7f87ad9f7` | landed under another hash: blob equals integration's at #581; edited later in #582 |
| 10 | `9a8149af3` | landed under another hash: #581, 37 files identical |
| 11 | `bccc449dc` | landed under another hash: #581, 18 files identical |
| 12 | `58f8b9857` | landed under another hash: #582, 4 identical; the 2 missing paths have counterparts under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` |
| 13 | `8994079e8` | landed under another hash: #582, 1 file identical |

No hash is left uncovered by RP-1, so there is no open discrepancy. Deleting the shadow-runs branch is a separate owner decision and is not done here.

## AC5 and AC8

Both items are replaced by the owner's answers on issue 992; they are not met in the way issue 549 wrote them.

- **D11 (AC5 and AC8).** On 2026-12-02 the owner answered "D11-A" in one chat message with the other seven answers "D11-A, D3-B, D2-B, D6-b, D12-A, D8-A, D7-A, D10-A" (issue 992 settled row S13). Meaning of `D11-a`: branches follow the repo rule `<login>/issue-<N>`, there is no standing unification worktree, and RP-14 records these words as replacing #549 AC5 and AC8. No standing unification worktree was created.
- **D9 (AC8, the close rule).** On 2026-12-02 the owner answered "D9-A Close it now" (issue 992 settled row S10). Issue 549 is CLOSED (`closedAt` 2026-12-02T01:54:18Z in `artifacts/t1-evidence.md`); the closing comment is https://github.com/IronbellyOrg/IronClaude/issues/549#issuecomment-7332238768. It needs no second close.
- Issue 549's older comments that describe it as open, or that state the old close rule, are history, not the current rule.

## AC6

Completed cleanup, not a new action: on 2026-12-02 the coordinator archived and removed the worktrees issue-549-rpanel, issue-997, issue-695 and issue-998, on the owner's typed instruction. The archive folder is `.dev/archive/worktree-leftovers-20261202/` in the Coordinator worktree; it holds one subfolder for each of the four (`issue-549-rpanel`, `issue-695`, `issue-997`, `issue-998`, listed in `artifacts/t1-evidence.md`). None of the four names is in the `orca worktree list` block below.

Inventories as captured at 2026-12-02T13:11:13Z (the start and end snapshots of the capture were identical):

`orca worktree list`:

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

`git branch -a`:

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

No deletion: this record deletes no branch and no worktree. The branch refs that still exist in the block above are the local `ironbelly/shadow-runs`, and the remote `origin/ironbelly/shadow-runs`, `origin/ironbelly/issue-997` and `origin/ironbelly/issue-998`. Their existence is not permission to delete them; any deletion needs the owner's typed go. The removals do not prove that unfinished programme work is complete. The shared repository shows worktree changes made by other sessions, so both lists are a snapshot at the time stated.

## Waiting for pull requests

States were first read at capture (`artifacts/t1-evidence.md`, 2026-12-02T13:11:13Z) and re-read on 2026-12-02 at 14:21 UTC, when `origin/integration` was `35c4a19f313c6668b3a50007a68b3c20e8d21b16`; the table shows the re-read state, and the owner approved this update in the coordinator chat on 2026-12-02 ("updating 1011 records approved"). All nine target `integration`.

| Pull request | Issue and what it carries | State (re-read 2026-12-02T14:21Z) | What it changes in this record |
|---|---|---|---|
| 1075 | 1010, RP-13 none-proven retest record | MERGED 2026-12-02T13:45:45Z, merge commit `e3018d46c`, now in integration | none: the RP-13 retest record (`rp-13-proven-designs-retest.md`) is in integration |
| 1074 | 1009, RP-12 cross-caller plan package | OPEN: waiting for pull request 1074 | the plan package becomes part of integration; it is still a plan, not an implementation |
| 1073 | 1007, RP-10 opt-in panel-engine plan package | OPEN: waiting for pull request 1073 | same as above for RP-10 |
| 1072 | 1006, RP-9 telemetry plan package | MERGED 2026-12-02T14:38:17Z, merge commit `c775a95cd`, now in integration (re-read 2026-12-02T14:38Z) | none: the RP-9 plan package is in integration, but a plan is not an implementation |
| 1071 | 1004, RP-7 stoprule-verification plan package | MERGED 2026-12-02T13:46:52Z, merge commit `2a662dd64`, now in integration | none: the RP-7 plan package is in integration, but a plan is not an implementation |
| 1070 | 1003, RP-6 prose-fold and loop-test plan package | MERGED 2026-12-02T14:02:36Z, merge commit `698910b6b`, now in integration | none: the RP-6 plan package is in integration, but a plan is not an implementation |
| 1068 | 1002, RP-5 shared-finding-model plan package | MERGED 2026-12-02T14:08:06Z, merge commit `35c4a19f3`, now in integration | none: the RP-5 plan package and its review are in integration, but a plan is not an implementation |
| 1067 | 1001, RP-4 decision and plan record | MERGED 2026-12-02T13:08:12Z, merge commit `213dea054`, now in integration | none: RP-4's plan is in integration, but a plan is not an implementation |
| 1064 | 1000, RP-3 tasklist-experiment inventory | MERGED 2026-12-02T13:08:07Z, merge commit `21a097990`, now in integration | none: the RP-3 inventory is in integration |

Pull requests 951 and 953 move gate inputs and were OPEN at capture time and at the re-read; the coordinator reruns the G-A gate after those merges.

This record does not claim:

- that RP-4 or RP-13 evidence goes beyond what the table says (RP-4 is merged as a plan record; RP-13 is merged as a retest record, 1075);
- that plan-only children (RP-5, RP-6, RP-7, RP-9, RP-10, RP-12) are implemented, even after their pull requests merge: RP-5, RP-6, RP-7 and RP-9 are merged as plan packages (1068, 1070, 1071, 1072) and are still plans;
- that the final baseline covers the changes in open pull requests.

## G-A baseline gate

G-A is the baseline gate defined in section 1 of the RP-1 record (`rp-1-baseline-and-evidence-accounting.md`). It was run from the implementing worktree on integration commit `213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56`; the branch already holds that commit, so no rebase was needed. The log is `artifacts/t6-ga.log` (started 2026-12-02T13:18:42Z).

| # | Command | Result |
|---|---|---|
| 1 | `make sync-dev` | exit 0 |
| 2 | `make verify-sync` | exit 0, "All components in sync." |
| 3 | `make lint` | exit 0, "All checks passed!" |
| 4 | `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q` | exit 0, 1326 passed, 1 skipped, 5 warnings; no failure, no error |
| 5 | `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` | exit 0, prints 38 (the required minimum) |

This is a fresh run, not a copy of RP-1's historical result (1325 passed, 1 skipped on `0a1a8f8de`); it has one more passing test because integration has moved since. The result does not cover the changes in the open pull requests.

Re-run on current integration (owner-approved update, 2026-12-02T14:40Z): after pull requests 1068, 1070, 1071, 1072 and 1075 merged, the same five commands were run again from this branch, which holds integration commit `c775a95cdcb757b749961c85e91d5390e768c680` (no rebase needed; commits of `origin/integration` that HEAD lacks: 0). Pull requests 951 and 953 were still OPEN. An earlier re-run at 14:21Z on `35c4a19f3` (before 1072 merged) gave 1366 passed, 1 skipped with the same exit codes; this later run replaces it as the current result.

| # | Command | Result on `c775a95cd` |
|---|---|---|
| 1 | `make sync-dev` | exit 0 |
| 2 | `make verify-sync` | exit 0, "All components in sync." |
| 3 | `make lint` | exit 0, "All checks passed!" |
| 4 | the same `uv run pytest ...` command | exit 0, 1386 passed, 1 skipped, 5 warnings; no failure, no error |
| 5 | `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` | exit 0, prints 38 |

The re-run passes with 60 more passing tests than the first run, because integration gained tests in those merges. Its raw output is not kept in a package file (this update changes only this record); the first run's log is `artifacts/t6-ga.log`.

Length: the record is far over 150 lines only because the plan requires the two full inventory blocks of section AC6 (`orca worktree list` and `git branch -a`); the rest is under 150 lines.

## Status

- AC4: recorded (13 commits, each with a written reason; Gate C met).
- AC5: recorded as replaced by `D11-A`; no standing unification worktree.
- AC6: recorded as completed cleanup with the inventories at capture time; no deletion.
- AC8: recorded as replaced by `D9-A Close it now` and `D11-A`; issue 549 is CLOSED.
- Merged since capture and now in integration: 1075 (RP-13 retest record), 1072 (RP-9 plan package), 1071 (RP-7 plan package), 1070 (RP-6 plan package) and 1068 (RP-5 plan package); with 1067 and 1064 that is seven of the nine chain pull requests. The plan packages are plans, not implementations.
- Still waiting, and not recorded as integrated: waiting for pull request 1074, waiting for pull request 1073 (programme work outside AC4, AC5, AC6 and AC8), and waiting for pull request 951 and pull request 953 (open; they move gate inputs, so the G-A result is rerun after they merge).
