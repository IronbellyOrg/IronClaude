# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #718
- url: https://github.com/IronbellyOrg/IronClaude/issues/718
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-21T15:00:55Z

Notes on the three existing comments (all authored by `ironbelly`, so the current login owns them):
- `#issuecomment-7078226256` (2026-11-22): owner status note parking the work-report tool; D1/D2 on hold, D3/D4 not pursued.
- `#issuecomment-7134285687` (2026-11-24): backlog review; still-relevant, Medium/M, P3.
- `#issuecomment-7183231967` (2026-11-26, edited): pointer to the full findings file inside PR 861.

None of the three contains `<!-- sc:issue:claim -->` or `<!-- sc:issue:accuracy-check -->`, so both earlier-marker fields are "none".

### Merged pull requests since creation

- Result truncated at the 200 limit: no (120 returned)
- Search used: `--state merged --search "merged:>=2026-11-21"` (date part of `createdAt`), so it also picks up PRs merged earlier on 2026-11-21 before 15:00:55Z; the earliest row here is #711 at 2026-11-22T10:08:02Z.
- Changed-files column is a count plus the first paths; `gh pr list` caps each PR's `files` array at 100 entries, so rows reading "100 files" may be cut and are marked "+98 more" style rather than exact.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #988 | fix(contract): require the exact closeout Task title in the Run rule (issue 755) | 2026-12-01T07:18:47Z | 2 files: src/superclaude/core/WORKER-CONTRACT.md (+1 more) |
| #987 | docs(design): apply the owner's answers on closeout, unfinished work and cleanup (issue 771) | 2026-12-01T08:15:47Z | 1 file: docs/designs/issue-closeout-coordinator-route.md |
| #986 | docs(complexity): complexity framework, evaluator evaluation and facts script (issue 923) | 2026-12-01T07:58:16Z | 94 files: .dev/issues/923/plan-source-r2.md (+93 more) |
| #983 | feat(ccsession): serve agent requests outside the role tier limit (issue 932) | 2026-12-01T06:47:00Z | 53 files: .dev/issues/932/live-proof.md (+52 more) |
| #981 | feat(hooks): log-only worker-stop guard skeleton (issue 950, W1) | 2026-12-01T07:18:32Z | 50 files: .dev/tasks/archive/TASK-WF-planWorkPackageW-20261201-045225/... (+49 more) |
| #979 | feat(agents): explicit model: inherit on the 32 agents with no model line (issue 916) | 2026-12-01T06:45:12Z | 100 files (capped): .dev/issues/916/blocker.md (+98 more) |
| #978 | docs(design): coordinator route for closeout, unfinished work and cleanup (issue 771) | 2026-12-01T06:44:47Z | 1 file: docs/designs/issue-closeout-coordinator-route.md |
| #977 | docs(troubleshoot): diagnose missing Orca Run rule and add remediation plan (issue 755) | 2026-12-01T06:47:31Z | 25 files: .dev/tasks/done/TASK-WF-remediationSourc-20261201-052014/... (+24 more) |
| #972 | docs(models): prove and document every route onto a gateway model for agent calls (#915) | 2026-12-01T06:44:22Z | 40 files: .dev/research/915-agent-routes-20261201/README.md (+39 more) |
| #969 | fix(workflow): pass --depth quick to the Wave 4 reflect call (issue 898) | 2026-12-01T06:44:04Z | 27 files: .dev/issues/898/evidence.md (+26 more) |
| #968 | feat(issue-pipeline): one handoff record per worktree and full claim, coordinator-owned worker start (issue 949) | 2026-12-01T07:18:11Z | 100 files (capped): .dev/tasks/archive/TASK-WF-designReport-20261130-195848/... (+98 more) |
| #967 | feat(issue): check existing issues before /sc:issue --create posts (#963) | 2026-12-01T06:42:41Z | 100 files (capped): .dev/tasks/archive/TASK-WF-issueSummary-20261201-001129/... (+98 more) |
| #966 | feat(issue-protocol): turn prompt suggestions off in worker worktrees (issue 942) | 2026-12-01T04:01:56Z | 64 files: .dev/tasks/archive/TASK-WF-ownerDecisionC-20261130-204000/... (+63 more) |
| #965 | feat(contract): S13 hook cap reached row and sweep sentence (issue 950, W9) | 2026-12-01T04:01:14Z | 26 files: .dev/tasks/done/TASK-WF-planWorkPackageW-20261201-004017/... (+25 more) |
| #964 | test(models): enforce gateway effort limits found by a live 30-call test (#915) | 2026-12-01T04:01:00Z | 35 files: .dev/research/915-effort-limits-20261201/agent-call-results.txt (+34 more) |
| #962 | docs(iterations): add Iteration 3 addendum E4B for swill-ib | 2026-11-30T23:23:05Z | 8 files: .dev/iterations/iteration-3/README.md (+7 more) |
| #960 | docs(models): verified agent-file route and a valid four-model pilot (#915 part 2) | 2026-12-01T00:47:25Z | 100 files (capped): .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/... (+98 more) |
| #959 | test(coordinator): simulated API-error detection and recovery run (issue 901 follow-up) | 2026-11-30T23:07:02Z | 45 files: .dev/tasks/archive/TASK-WF-followupSummary-20261130-211104/... (+44 more) |
| #948 | fix(sweep): Markdown-bracket contract paths and a clear reason for removed worktrees (issue 766) | 2026-11-30T19:12:40Z | 3 files: src/superclaude/cli/sweep/models.py (+2 more) |
| #947 | feat(models): replace active GLM and Qwen tier models | 2026-11-30T17:31:18Z | 99 files: .dev/iterations/iteration-3/stories/926.md (+98 more) |
| #946 | fix: require an approver's Status move to re-arm an Implement claim, and count a same-second claim marker (PR 944 follow-up) | 2026-11-30T12:11:50Z | 45 files: .dev/tasks/archive/TASK-WF-followUpToMerged-20261130-025728/... (+44 more) |
| #945 | fix(sweep): resolve a relative return-contract.yaml path against the worker's worktree (issue 766) | 2026-11-30T02:50:35Z | 5 files: src/superclaude/cli/sweep/classify.py (+4 more) |
| #944 | feat: add Implement Status and stepwise Status movement to the issue pipeline (issue 891) | 2026-11-30T02:49:42Z | 100 files (capped): .dev/tasks/archive/TASK-WF-issueSummary-20261126-175652/... (+98 more) |
| #941 | docs(models): refresh current alias and failover reference | 2026-11-30T02:52:06Z | 74 files: .dev/iterations/iteration-3/stories/922.md (+73 more) |
| #940 | docs(spec-panel): findings on the five installed-only variants (refs #877) | 2026-11-30T02:51:18Z | 100 files (capped): .dev/brainstorms/20261128-212100-spec-panel-variants-877/... (+98 more) |
| #938 | fix(issue-pipeline): release-worker needs a live approval row; approvers file only (#698) | 2026-11-29T14:05:22Z | 50 files: .dev/tasks/done/TASK-WF-design-20261129-040523/... (+49 more) |
| #937 | fix(sweep): classify finished workers and read large Runs in full (issue 766) | 2026-11-29T12:44:57Z | 42 files: .dev/tasks/done/TASK-WF-issueSummary-20261128-133222/... (+41 more) |
| #936 | fix(ccsession): report a failed profile lookup as a failure, and build every test launch environment from an allowed list (#879) | 2026-11-29T18:47:06Z | 43 files: .dev/tasks/archive/TASK-WF-followupsSource-20261129-030824/... (+42 more) |
| #935 | feat(models): allow maintained ccsession IDs through agent definitions | 2026-11-29T17:06:15Z | 100 files (capped): .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/... (+98 more) |
| #934 | fix(ccsession): stop on a failed shim upstream check; build _real_launch's environment from an allowed list (#879) | 2026-11-29T03:04:54Z | 51 files: .dev/tasks/archive/TASK-WF-remediationSourc-20261128-222728/... (+50 more) |
| #933 | feat(coordinator): bound API-error continuation to verified idle halts | 2026-11-29T00:03:56Z | 51 files: .dev/tasks/archive/TASK-WF-issueSummary-20261128-212940/... (+50 more) |
| #931 | docs(iteration-3): add Clay's addendum epic E2B and nine story files | 2026-11-28T21:10:33Z | 11 files: .dev/iterations/iteration-3/README.md (+10 more) |
| #929 | docs(sweep): plan package for issue 766 (sweep classification and collection) | 2026-11-29T04:07:49Z | 18 files: .dev/reflect/pre-issueSummary-20261128132939/REPORT.md (+17 more) |
| #914 | docs(claude-md): record that the Orca project id override held for new worktrees (refs #780) | 2026-11-27T16:06:27Z | 2 files: .dev/issues/780/post-restart-check-20261127.md (+1 more) |
| #913 | feat(611): frozen corpus, table answers and gateway route for the Jev comparison | 2026-11-27T16:15:09Z | 28 files: .dev/issues/611/accuracy-check.md (+27 more) |
| #912 | feat(git,implement): modular /sc:git and opt-in --commit-tasks (#326) | 2026-11-27T15:47:43Z | 100 files (capped): .dev/brainstorms/20261126-115614-git-pm-workflows-skills/... (+98 more) |
| #911 | release: merge integration into master (Run ledger, rulesets, install backup, 25 pull requests) | 2026-11-27T00:49:14Z | 100 files (capped): .dev/README.md (+98 more) |
| #910 | fix(rulesets): accept the default parameters GitHub adds to a rule (issue 838) | 2026-11-26T20:31:27Z | 4 files: docs/developer-guide/branch-protection-multi-repo.md (+3 more) |
| #909 | test(issue): cover the create-question rule with regression tests and controlled-run evidence (refs #834) | 2026-11-26T21:10:16Z | 100 files (capped): .dev/reflect/pre-createQuestionEv-20261126142850/REPORT.md (+98 more) |
| #908 | fix(tests): keep ccsession shim test ports below the ephemeral range | 2026-11-26T21:14:13Z | 47 files: .dev/tasks/archive/TASK-WF-remediationSourc-20261126-041454/... (+46 more) |
| #907 | feat(sweep): Run ledger for /sc:sweep (issue 895) | 2026-11-26T21:36:36Z | 100 files (capped): .dev/brainstorms/20261126-run-ledger-script/... (+98 more) |
| #906 | fix(swarm): retire stale completion markers on accepted resume | 2026-11-26T19:24:51Z | 47 files: .dev/tasks/done/TASK-WF-createACheckedRe-20261126-161407/... (+46 more) |
| #904 | feat(rulesets): apply the branch rulesets to one repo per run, with a dry run (issue 838) | 2026-11-26T19:58:11Z | 100 files (capped): .dev/tasks/archive/TASK-WF-design-20261126-132702/... (+98 more) |
| #903 | fix(workflow): finish the five surgical-remediation follow-ups (issue 703) | 2026-11-26T18:54:29Z | 41 files: .dev/README.md (+40 more) |
| #897 | docs(release): warn that gh pr checks may report no checks right after the release PR opens | 2026-11-26T18:27:57Z | 4 files: .dev/tasks/done/TASK-WF-designR1-20261126-070747/artifacts/issue-comment.md (+3 more) |
| #896 | docs: write the six owner answers of issue 289 into the worktree guide | 2026-11-26T18:27:52Z | 54 files: .dev/tasks/archive/TASK-WF-followUpForIssue-20261126-165706/... (+53 more) |
| #894 | feat(jev-611): offline harness for the Jev versus keyword table comparison | 2026-11-26T18:27:47Z | 100 files (capped): .dev/brainstorms/20261126-jev-vs-keyword-table-611/... (+98 more) |
| #893 | docs(iterations): add the iteration planning protocol and its run record | 2026-11-26T18:04:12Z | 2 files: .dev/iterations/planning-protocol/PROCESS.md (+1 more) |
| #892 | feat(rulesets): ruleset files, guide and pinning test for the other IronbellyOrg repos | 2026-11-26T17:59:50Z | 100 files (capped): .dev/tasks/archive/TASK-WF-designRev1-20261126-141220/... (+98 more) |
| #889 | fix(reflect): drop the dead task-pointer attribute and pin review-only deep depth (#599) | 2026-11-26T16:29:15Z | 62 files: .dev/tasks/archive/TASK-WF-design-20261126-131233/... (+61 more) |
| #888 | fix(recovery): keep bootstrap inventory safe under strict shell errors | 2026-11-26T15:55:00Z | 2 files: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh (+1 more) |
| #887 | docs(how-we-work): decide the worktree and branch protocol for parallel sessions | 2026-11-26T15:54:26Z | 47 files: .dev/tasks/archive/TASK-WF-design-20261126-134817/... (+46 more) |
| #886 | docs(eval): evidence behind the wonsol default review panel | 2026-11-26T15:53:45Z | 100 files (capped): .dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/bin/common.sh (+98 more) |
| #885 | fix(post-release): fetch the default branch with an explicit mapping and prune the tag inventory fetch | 2026-11-26T14:43:14Z | 3 files: src/superclaude/skills/sc-post-release-protocol/SKILL.md (+2 more) |
| #884 | docs(dev): update the open decisions list with the 2026-11-26 checks and owner answers | 2026-11-26T15:53:24Z | 1 file: .dev/research/open-decisions-20261115/OPEN-DECISIONS.md |
| #883 | docs(launch-level): live observation of the L2 pre-push refusal (scratch run) | 2026-11-26T14:40:23Z | 6 files: .dev/launch-level-observations/evidence/ob-l2-cases-T1-T3.txt (+5 more) |
| #882 | feat(install): ship the TypeSafe skill plugin pinned at v0.6.2 | 2026-11-26T14:40:06Z | 3 files: docs/getting-started/installation.md (+2 more) |
| #880 | docs(dev-guide): fix four stale statements about unattended-mode registration | 2026-11-26T14:39:09Z | 2 files: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (+1 more) |
| #876 | release: merge integration into master (iteration 3 worktree cleanup step, E2 fixes) | 2026-11-26T13:36:37Z | 100 files (capped): .dev/brainstorms/20261113-163248-panel-collaboration/... (+98 more) |
| #875 | docs(iteration-3): remove each story's worktree after closeout; the launch gate is open | 2026-11-26T13:23:44Z | 9 files: .dev/iterations/iteration-3/README.md (+8 more) |
| #874 | docs(how-we-work): decide how team members propose and change skills, commands and agents | 2026-11-26T13:50:59Z | 59 files: .dev/tasks/archive/TASK-WF-design-20261126-041053/... (+58 more) |
| #873 | docs(eval): tasklist review panel evaluation, Recipe Ledger hold-out result and the owner's answers of 2026-11-16 | 2026-11-26T13:14:20Z | 100 files (capped): .dev/brainstorms/20261113-163248-panel-collaboration/... (+98 more) |
| #872 | docs(claude-md): state the verified cause of the Orca project id and the one-time override result (refs #780) | 2026-11-26T14:24:38Z | 45 files: .dev/tasks/archive/TASK-WF-remediationSourc-20261126-034522/... (+44 more) |
| #871 | fix(troubleshoot): recognize everyday performance phrases | 2026-11-26T13:44:58Z | 69 files: .dev/tasks/archive/TASK-WF-issueSummary-20261126-031841/... (+68 more) |
| #870 | fix(install): save a copy of core files, agents and templates before --force and update overwrite them | 2026-11-26T14:21:03Z | 100 files (capped): .dev/tasks/archive/TASK-WF-design-20261126-042509/... (+98 more) |
| #866 | docs(release): define the integration-to-master release path and update release tooling | 2026-11-26T11:19:44Z | 89 files: .dev/tasks/archive/TASK-WF-design-20261126-041123/... (+88 more) |
| #865 | fix(ccsession): move to the next model when one rejects the thinking effort | 2026-11-26T11:18:14Z | 2 files: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py (+1 more) |
| #864 | feat(output-style): give context before questions and decisions | 2026-11-26T11:19:08Z | 26 files: .dev/tasks/done/TASK-WF-issueSummary-20261126-044758/... (+25 more) |
| #863 | fix(implement): launch retry-ladder advisers on an alias, never a model id | 2026-11-26T11:17:20Z | 49 files: .dev/tasks/archive/TASK-WF-remediationSourc-20261126-040738/... (+48 more) |
| #862 | perf(agents): trim agent start-up tokens (Refs #769) | 2026-11-26T11:16:04Z | 48 files: plugins/superclaude/agents/backend-architect.md (+47 more) |
| #860 | docs(issuecleanup): round 2 alignment review findings for issues 782 to 823 | 2026-11-26T11:11:42Z | 100 files (capped): .dev/issuecleanup/b/1/782/findings.md (+98 more) |
| #859 | docs(dev): central list of open owner decisions across worktrees, with the 2026-11-16 owner answers | 2026-11-26T05:08:36Z | 1 file: .dev/research/open-decisions-20261115/OPEN-DECISIONS.md |
| #858 | docs(launch-level): record the Monitor and setsid indirect-helper risk as accepted | 2026-11-26T11:11:01Z | 1 file: docs/designs/sc-issue-launch-level-hook.md |
| #856 | release: merge integration into master (ship gate open, launch-level observations) | 2026-11-26T04:28:32Z | 48 files: .dev/launch-level-observations/evidence/ob-ctx-existing-coverage.tsv (+47 more) |
| #855 | docs(rules): a dashboard response counts as a person's confirmation, chat or dashboard and nothing else | 2026-11-26T03:40:57Z | 60 files: .dev/reflect/pre-TASK-WF-d3ContractEditBr-20261126023351/REPORT.md (+59 more) |
| #854 | release: merge integration into master (claim blocked-by check, iteration 3 work files) | 2026-11-26T03:05:22Z | 100 files (capped): .dev/issues/597/closeout-replay/D1-docs-after-r1/attempt.json (+98 more) |
| #853 | docs(iteration-3): add the iteration 3 work files for each owner and each story | 2026-11-26T02:27:59Z | 67 files: .dev/iterations/iteration-3/ORDER-BY-OWNER.md (+66 more) |
| #852 | fix(issue): ask only on a supported contradiction in /sc:issue --create (issue 834) | 2026-11-26T11:28:07Z | 12 files: docs/designs/sc-issue-command.md (+11 more) |
| #851 | feat(issue): open the issue watcher's ship gate after the launch-level observations (#394, #441) | 2026-11-26T04:06:32Z | 48 files: .dev/launch-level-observations/evidence/ob-ctx-existing-coverage.tsv (+47 more) |
| #850 | feat(issue): the claim stops while a blocked-by issue is open | 2026-11-25T22:37:05Z | 67 files: .dev/reflect/pre-addTheGitHubBloc-20261125201724/REPORT.md (+66 more) |
| #846 | chore(sync): merge master into integration (pull requests 762, 835 and 840) | 2026-11-25T17:42:10Z | 100 files (capped): .dev/analysis/20261117-issue-review/CLOSE-LIST.md (+98 more) |
| #844 | feat: add the update rule to the release tag ruleset (#702) | 2026-11-26T02:32:34Z | 5 files: .github/rulesets/protect-release-tags.json (+4 more) |
| #840 | docs(dev): record that longer conversations stay in the coordinator (issue 727) | 2026-11-25T16:55:38Z | 4 files: .dev/brainstorms/20261122-release-pipeline-bmad-ironclaude/PIPELINE-RECORD.md (+3 more) |
| #836 | docs(issue-597): live closeout replay evidence | 2026-11-25T21:08:06Z | 15 files: .dev/issues/597/closeout-replay/D1-docs-after-r1/attempt.json (+14 more) |
| #835 | docs(dev): correct the dashboard goal sentence in the issue 727 release plan | 2026-11-25T16:31:29Z | 100 files (capped): .dev/analysis/20261117-issue-review/CLOSE-LIST.md (+98 more) |
| #833 | fix(issue): skip /sc:recommend when a claim carries --stage | 2026-11-25T14:48:05Z | 6 files: src/superclaude/commands/issue.md (+5 more) |
| #831 | feat: branch protection rulesets for master, integration and release tags (#702) | 2026-11-25T14:48:00Z | 9 files: .github/rulesets/protect-integration.json (+8 more) |
| #830 | ruleset-702 selftest | 2026-11-25T14:08:26Z | 0 files: (none) |
| #828 | fix(core): add research-routing rule 11 so Context7 and Tavily are used first | 2026-11-25T14:47:43Z | 10 files: .dev/issues/597/delegation-replay/REPORT.md (+9 more) |
| #824 | fix: make integration the base branch everywhere master was assumed | 2026-11-24T23:25:39Z | 38 files: .dev/tasks/done/TASK-WF-makeTheRepoAgree-20261124-221427/... (+37 more) |
| #778 | fix(install): turn the Playwright plugin off by default (#764) | 2026-11-24T19:02:20Z | 4 files: docs/getting-started/installation.md (+3 more) |
| #768 | fix(install): point the Playwright plugin at Playwright's Chromium on Linux (#764) | 2026-11-24T18:26:03Z | 3 files: src/superclaude/cli/install_user_setup.py (+2 more) |
| #763 | fix(swarm): correct custom prompt directory help | 2026-11-24T18:25:28Z | 100 files (capped): .dev/tasks/archive/TASK-WF-createACheckedIm-20261123-195709/... (+98 more) |
| #762 | fix(swarm): publish completion markers after terminal results | 2026-11-25T04:23:32Z | 100 files (capped): .dev/research/issue540-current-file-locations.json (+98 more) |
| #760 | fix(swarm): repair refactor-find comparison handoff (issue 501) | 2026-11-24T15:54:02Z | 100 files (capped): .dev/tasks/archive/TASK-WF-planTheFixForIss-20261123-180531/... (+98 more) |
| #759 | fix(issue-watch): retry first-run setup for a config left disabled by a failed first run (#751) | 2026-11-24T14:14:21Z | 38 files: .dev/tasks/done/TASK-WF-remediationSourc-20261123-233545/... (+37 more) |
| #756 | fix(swarm): consolidate resume and artifact reconciliation | 2026-11-24T14:13:36Z | 11 files: docs/testing/v5.0.0/user/D14-swarm.md (+10 more) |
| #754 | docs: drop person-opened from the remaining coordinator descriptions | 2026-11-23T22:41:49Z | 3 files: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (+2 more) |
| #752 | docs(architecture): Coordinator glossary entry no longer says the person opened it | 2026-11-23T22:14:48Z | 1 file: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md |
| #750 | docs(swarm): clarify retained artifacts and resume checks (slice 12/12) | 2026-11-23T21:36:14Z | 3 files: docs/testing/v5.0.0/user/D14-swarm.md (+2 more) |
| #749 | test(swarm): cover accepted empty-prompt resume parity (slice 10/12) | 2026-11-23T21:35:32Z | 1 file: tests/swarm/test_battle_resume_20261120.py |
| #748 | fix(swarm): clear unavailable successful output paths (slice 9/12) | 2026-11-23T21:34:55Z | 2 files: src/superclaude/cli/swarm/normalize.py (+1 more) |
| #747 | fix(swarm): reject contradictory completed final evidence (slice 8/12) | 2026-11-23T21:34:02Z | 2 files: src/superclaude/cli/swarm/commands.py (+1 more) |
| #746 | fix(swarm): discover saved custom output layouts (slice 7/12) | 2026-11-23T21:33:02Z | 3 files: src/superclaude/cli/swarm/commands.py (+2 more) |
| #745 | fix(swarm): reject unsafe and duplicate resume artifacts (slice 6/12) | 2026-11-23T21:31:38Z | 3 files: src/superclaude/cli/swarm/commands.py (+2 more) |
| #744 | fix(swarm): preserve resumed normalization provenance (slice 5/12) | 2026-11-23T21:31:33Z | 5 files: src/superclaude/cli/swarm/commands.py (+4 more) |
| #743 | fix(swarm): restore provider inputs and worker policy (slice 4/12) | 2026-11-23T21:31:27Z | 5 files: src/superclaude/cli/swarm/commands.py (+4 more) |
| #742 | fix(swarm): refresh legacy resume next-command inputs (slice 3/12) | 2026-11-23T21:31:21Z | 2 files: src/superclaude/cli/swarm/commands.py (+1 more) |
| #741 | fix(swarm): retain raw artifacts and saved output policy | 2026-11-23T21:31:09Z | 5 files: src/superclaude/cli/swarm/commands.py (+4 more) |
| #740 | fix(swarm): retain dashboard workers across incremental polls | 2026-11-23T21:31:55Z | 2 files: src/superclaude/cli/swarm/tui.py (+1 more) |
| #739 | fix(swarm): preserve accepted context across resume | 2026-11-23T21:30:58Z | 7 files: src/superclaude/cli/swarm/commands.py (+6 more) |
| #738 | fix(ccsession): fail over to the next model when a text-only model rejects an image | 2026-11-23T19:08:50Z | 2 files: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py (+1 more) |
| #736 | docs(worker-contract): a coordinator need not be person-opened | 2026-11-23T19:06:27Z | 12 files: CLAUDE.md (+11 more) |
| #735 | docs(worker-contract): one coordinator per project, not per host | 2026-11-23T18:06:37Z | 3 files: docs/designs/issue-pipeline-fu1.md (+2 more) |
| #732 | docs(issue-watcher): comparison file says PRs 686 and 690 were closed, not drafts | 2026-11-23T02:13:23Z | 1 file: .dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md |
| #730 | docs(observe): keep the research package, redesign spec and review records for #409 and #606 | 2026-11-23T02:12:52Z | 100 files (capped): .dev/brainstorms/20261108-132433-orca-observer-mvp/... (+98 more) |
| #729 | docs(issue-watcher): record R38, the merged watcher is the design; comparison with issue 655 | 2026-11-23T01:51:59Z | 2 files: .dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md (+1 more) |
| #728 | docs(dev): keep the raw logs of the issue 691 live OB-H2 rerun | 2026-11-23T01:51:43Z | 100 files (capped): .dev/issues/691/ob-h2-rerun-logs/baseline-pending.txt (+98 more) |
| #724 | docs(worker-contract): owner records given in chat; bound the Full Submit push go (X06) | 2026-11-23T01:38:31Z | 2 files: src/superclaude/core/WORKER-CONTRACT.md (+1 more) |
| #711 | feat(worktrees): remove finished git worktrees with /sc:worktrees and scripts/worktree_cleanup.py (issue 687) | 2026-11-22T10:08:02Z | 100 files (capped): .dev/reflect/pre-TASK-WF-specWorktreeClea-20261120174527/REPORT.md (+98 more) |

Nothing in these 120 merged PRs restores the report skill or touches report-entry rendering, so no merged work appears to complete any D1-D4 item.

### Commits on the default branch since creation

Read with `git log --since=2026-11-21T15:00:55Z --first-parent --name-only origin/integration` after `git fetch origin`; 101 first-parent commits (241 including non-first-parent). File lists are the first path plus a count because some merges touch thousands of files.

| Commit | Changed files |
|---|---|
| 488b1dda8 | 1 file: docs/designs/issue-closeout-coordinator-route.md |
| 2ca358630 | 94 files: .dev/issues/923/plan-source-r2.md (+93 more) |
| a84c7af6f | 2 files: src/superclaude/core/WORKER-CONTRACT.md (+1 more) |
| 1df36c3c1 | 50 files: .dev/tasks/archive/TASK-WF-planWorkPackageW-20261201-045225/... (+49 more) |
| 54c4440c3 | 113 files: .dev/tasks/archive/TASK-WF-designReport-20261130-195848/... (+112 more) |
| ded6fe01f | 25 files: .dev/tasks/done/TASK-WF-remediationSourc-20261201-052014/... (+24 more) |
| 2a73fb8f4 | 53 files: .dev/issues/932/live-proof.md (+52 more) |
| 5cc7a263a | 133 files: .dev/issues/916/blocker.md (+132 more) |
| 4de943f25 | 1 file: docs/designs/issue-closeout-coordinator-route.md |
| 3e9d48633 | 40 files: .dev/research/915-agent-routes-20261201/README.md (+39 more) |
| 2f94f7e8c | 27 files: .dev/issues/898/evidence.md (+26 more) |
| 758198437 | 116 files: .dev/tasks/archive/TASK-WF-issueSummary-20261201-001129/... (+115 more) |
| 2eba2d81f | 64 files: .dev/tasks/archive/TASK-WF-ownerDecisionC-20261130-204000/... (+63 more) |
| 358341a7a | 26 files: .dev/tasks/done/TASK-WF-planWorkPackageW-20261201-004017/... (+25 more) |
| d6ce621bd | 35 files: .dev/research/915-effort-limits-20261201/agent-call-results.txt (+34 more) |
| b3e78e55b | 148 files: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/... (+147 more) |
| 29fee6151 | 8 files: .dev/iterations/iteration-3/README.md (+7 more) |
| a1b03269e | 45 files: .dev/tasks/archive/TASK-WF-followupSummary-20261130-211104/... (+44 more) |
| 02076ed80 | 3 files: src/superclaude/cli/sweep/models.py (+2 more) |
| 8920e4c9b | 99 files: .dev/iterations/iteration-3/stories/926.md (+98 more) |
| aa48fb18e | 45 files: .dev/tasks/archive/TASK-WF-followUpToMerged-20261130-025728/... (+44 more) |
| d42e1b241 | 74 files: .dev/iterations/iteration-3/stories/922.md (+73 more) |
| 84897220d | 202 files: .dev/brainstorms/20261128-212100-spec-panel-variants-877/... (+201 more) |
| fdea3f932 | 5 files: src/superclaude/cli/sweep/classify.py (+4 more) |
| ab94754f3 | 148 files: .dev/tasks/archive/TASK-WF-issueSummary-20261126-175652/... (+147 more) |
| 042fb5645 | 43 files: .dev/tasks/archive/TASK-WF-followupsSource-20261129-030824/... (+42 more) |
| ad578b948 | 140 files: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/... (+139 more) |
| ec31480ab | 50 files: .dev/tasks/done/TASK-WF-design-20261129-040523/... (+49 more) |
| 6bb9f1275 | 42 files: .dev/tasks/done/TASK-WF-issueSummary-20261128-133222/... (+41 more) |
| f41efd293 | 18 files: .dev/reflect/pre-issueSummary-20261128132939/REPORT.md (+17 more) |
| 895a1b99d | 51 files: .dev/tasks/archive/TASK-WF-remediationSourc-20261128-222728/... (+50 more) |
| 42d9639bb | 51 files: .dev/tasks/archive/TASK-WF-issueSummary-20261128-212940/... (+50 more) |
| 44e877319 | 11 files: .dev/iterations/iteration-3/README.md (+10 more) |
| 14a72a60c | 28 files: .dev/issues/611/accuracy-check.md (+27 more) |
| 66a3d6d64 | 2 files: .dev/issues/780/post-restart-check-20261127.md (+1 more) |
| d3bd5410c | 319 files: .dev/brainstorms/20261126-115614-git-pm-workflows-skills/... (+318 more) |
| 8d0d73a12 | 132 files: .dev/brainstorms/20261126-run-ledger-script/... (+131 more) |
| e7910f28c | 47 files: .dev/tasks/archive/TASK-WF-remediationSourc-20261126-041454/... (+46 more) |
| 0b33c8d38 | 509 files: .dev/reflect/pre-createQuestionEv-20261126142850/REPORT.md (+508 more) |
| d1174d324 | 4 files: docs/developer-guide/branch-protection-multi-repo.md (+3 more) |
| ad47a9f0b | 111 files: .dev/tasks/archive/TASK-WF-design-20261126-132702/... (+110 more) |
| 72d1f2d57 | 47 files: .dev/tasks/done/TASK-WF-createACheckedRe-20261126-161407/... (+46 more) |
| ad306da5c | 41 files: .dev/README.md (+40 more) |
| 3079b08f6 | 4 files: .dev/tasks/done/TASK-WF-designR1-20261126-070747/artifacts/issue-comment.md (+3 more) |
| 0f7cfc2e1 | 54 files: .dev/tasks/archive/TASK-WF-followUpForIssue-20261126-165706/... (+53 more) |
| d9bae9965 | 173 files: .dev/brainstorms/20261126-jev-vs-keyword-table-611/... (+172 more) |
| 3bb3f13b6 | 2 files: .dev/iterations/planning-protocol/PROCESS.md (+1 more) |
| 5baa876ee | 102 files: .dev/tasks/archive/TASK-WF-designRev1-20261126-141220/... (+101 more) |
| 4ce9f14bc | 62 files: .dev/tasks/archive/TASK-WF-design-20261126-131233/... (+61 more) |
| f6c2a870d | 2 files: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh (+1 more) |
| 4f3832d07 | 47 files: .dev/tasks/archive/TASK-WF-design-20261126-134817/... (+46 more) |
| d347879e0 | 535 files: .dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/bin/common.sh (+534 more) |
| e35855089 | 1 file: .dev/research/open-decisions-20261115/OPEN-DECISIONS.md |
| a98d7b428 | 3 files: src/superclaude/skills/sc-post-release-protocol/SKILL.md (+2 more) |
| 4077a5c72 | 6 files: .dev/launch-level-observations/evidence/ob-l2-cases-T1-T3.txt (+5 more) |
| 6aa8eb6c4 | 3 files: docs/getting-started/installation.md (+2 more) |
| 94fbcb2e7 | 2 files: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (+1 more) |
| 70ae1b34f | 45 files: .dev/tasks/archive/TASK-WF-remediationSourc-20261126-034522/... (+44 more) |
| edc4b0854 | 125 files: .dev/tasks/archive/TASK-WF-design-20261126-042509/... (+124 more) |
| 37765a800 | 59 files: .dev/tasks/archive/TASK-WF-design-20261126-041053/... (+58 more) |
| d7081955c | 69 files: .dev/tasks/archive/TASK-WF-issueSummary-20261126-031841/... (+68 more) |
| 8c7088ca7 | 9 files: .dev/iterations/iteration-3/README.md (+8 more) |
| 96c46735d | 12861 files: .dev/brainstorms/20261113-163248-panel-collaboration/... (+12860 more) |
| 862384852 | 12 files: docs/designs/sc-issue-command.md (+11 more) |
| d3768d595 | 89 files: .dev/tasks/archive/TASK-WF-design-20261126-041123/... (+88 more) |
| 74d4bc033 | 26 files: .dev/tasks/done/TASK-WF-issueSummary-20261126-044758/... (+25 more) |
| 3d990f307 | 2 files: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py (+1 more) |
| 815d1774e | 49 files: .dev/tasks/archive/TASK-WF-remediationSourc-20261126-040738/... (+48 more) |
| ad9e5f4c4 | 48 files: plugins/superclaude/agents/backend-architect.md (+47 more) |
| 90ce097f7 | 537 files: .dev/issuecleanup/b/1/782/findings.md (+536 more) |
| 1c872a25f | 1 file: docs/designs/sc-issue-launch-level-hook.md |
| 198d5a49e | 1 file: .dev/research/open-decisions-20261115/OPEN-DECISIONS.md |
| 6011aaa18 | 48 files: .dev/launch-level-observations/evidence/ob-ctx-existing-coverage.tsv (+47 more) |
| 3cf7e2259 | 5 files: .github/rulesets/protect-release-tags.json (+4 more) |
| 2e755131a | 67 files: .dev/iterations/iteration-3/ORDER-BY-OWNER.md (+66 more) |
| fe6f932c5 | 67 files: .dev/reflect/pre-addTheGitHubBloc-20261125201724/REPORT.md (+66 more) |
| e5886e399 | 15 files: .dev/issues/597/closeout-replay/D1-docs-after-r1/attempt.json (+14 more) |
| a6fec2448 | 2448 files: .dev/analysis/20261117-issue-review/CLOSE-LIST.md (+2447 more) |
| d3a1059f0 | 6 files: src/superclaude/commands/issue.md (+5 more) |
| c3dbb6a82 | 9 files: .github/rulesets/protect-integration.json (+8 more) |
| 574ffbd06 | 10 files: .dev/issues/597/delegation-replay/REPORT.md (+9 more) |
| 4e35750e7 | 38 files: .dev/tasks/done/TASK-WF-makeTheRepoAgree-20261124-221427/... (+37 more) |
| f2894fc44 | 4 files: docs/getting-started/installation.md (+3 more) |
| f03ca87e2 | 3 files: src/superclaude/cli/install_user_setup.py (+2 more) |
| ca5d0cc0a | 121 files: .dev/tasks/archive/TASK-WF-createACheckedIm-20261123-195709/... (+120 more) |
| afb3ccf29 | 148 files: .dev/tasks/archive/TASK-WF-planTheFixForIss-20261123-180531/... (+147 more) |
| f75cf81e3 | 38 files: .dev/tasks/done/TASK-WF-remediationSourc-20261123-233545/... (+37 more) |
| 3819a6554 | 11 files: docs/testing/v5.0.0/user/D14-swarm.md (+10 more) |
| a7ae3dd30 | 3 files: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (+2 more) |
| 5bae2f9c3 | 1 file: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md |
| 0dd726d18 | 2 files: src/superclaude/cli/swarm/tui.py (+1 more) |
| 3ecf3fee8 | 7 files: src/superclaude/cli/swarm/commands.py (+6 more) |
| 720cbaf96 | 2 files: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py (+1 more) |
| 784254002 | 12 files: CLAUDE.md (+11 more) |
| 6fce3651b | 3 files: docs/designs/issue-pipeline-fu1.md (+2 more) |
| db57e2318 | 1 file: .dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md |
| 98879e631 | 292 files: .dev/brainstorms/20261108-132433-orca-observer-mvp/... (+291 more) |
| 565748248 | 2 files: .dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md (+1 more) |
| fd3562941 | 453 files: .dev/issues/691/ob-h2-rerun-logs/baseline-pending.txt (+452 more) |
| f7b6314e4 | 2 files: src/superclaude/core/WORKER-CONTRACT.md (+1 more) |
| 6b17a7449 | 266 files: .dev/reflect/pre-TASK-WF-specWorktreeClea-20261120174527/REPORT.md (+265 more) |

No first-parent commit in this range restores the archived work-report skill or changes a report-entry writer, which is what D1, D2 and D3 all wait on.

### First guesses

- Complexity: complex: four items (D1-D4) spanning a parked skill restore, report-entry rendering, state-path/security config and a cross-repo (IronFlow) copy, each gated on owner decisions and on other issues (#719, #720, #716 C14/C8).
- Type: feature: the issue is labelled `enhancement` and asks for new report/dashboard behaviour to be built, not for a defect in shipping code to be fixed.
