# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #890
- url: https://github.com/IronbellyOrg/IronClaude/issues/890
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none (the issue has no comments; broader marker search found claim comments by this login on other issues, none on #890)
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-26T16:03:40Z

### Body summary

PR 886 (merged 2026-11-26) put the evidence behind the default review panel `wonsol` under `.dev/eval-workspaces/tasklist-review-panel/`. Two of four Codex findings were fixed before the merge; the two left open are rechecked here: (1) `20261116-severity-test/analyze_s.py` (lines ~59-70) counts non-blocking ground-truth defects in the blocking recall, inflating figures (arm S 0.117 vs 0.058, arm Z0 0.075 vs 0.025, per Codex, unverified); fixing it changes archived figures and needs the owner's decision. (2) `20261116-levers-report/run-joint.sh` rebuilds `REPORT.md`/`metrics.json` from score/run folders not on any branch (`scoring-stronger*`, `runs-stronger*` under `20261114-recipe-ledger/`), so the joint report cannot be rebuilt; two more cited files (`20261116-stronger-panel/EXPERIMENT-REPORT.md`, `lenses-wonsol.json`) may be lost. Done when: blocking recall counts only blocking defects, the severity-test summary says whether corrected figures change the conclusion, the owner agrees to restate archived figures, and the missing inputs are either found and committed or marked lost with `run-joint.sh` documenting its needs and `REPORT.md` marked not rebuildable. Pick-up note: low priority, owner already kept `wonsol`; search local disk and old session logs before declaring folders lost; do not rewrite archived figures without the owner's go; run `uv run pytest` for tests covering the analysis scripts.

### Labels

- bug
- issue-watch:trigger

### Merged pull requests since creation

- Result truncated at the 200 limit: no (80 PRs returned)

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #988 | fix(contract): require the exact closeout Task title in the Run rule (issue 755) | 2026-12-01T02:18:31Z | docs/designs/issue-closeout-coordinator-route.md, src/superclaude/skills/sc-issue-protocol/contracts/coordinator-contract.md (+2 more) |
| #987 | docs(design): apply the owner's answers on closeout, unfinished work and cleanup (issue 771) | 2026-12-01T03:15:46Z | docs/designs/issue-closeout-coordinator-route.md |
| #986 | docs(complexity): complexity framework, evaluator evaluation and facts script (issue 923) | 2026-12-01T02:58:15Z | 94 files under docs/complexity/ etc. |
| #983 | feat(ccsession): serve agent requests outside the role tier limit (issue 932) | 2026-12-01 | 53 files (ccsession, models docs) |
| #981 | feat(hooks): log-only worker-stop guard skeleton (issue 950, W1) | 2026-12-01 | 50 files (hooks, contract) |
| #979 | feat(agents): explicit model: inherit on the 32 agents with no model line (issue 916) | 2026-12-01 | 100 files (agents, docs) |
| #978 | docs(design): coordinator route for closeout, unfinished work and cleanup (issue 771) | 2026-12-01 | docs/designs/issue-closeout-coordinator-route.md |
| #977 | docs(troubleshoot): diagnose missing Orca Run rule and add remediation plan (issue 755) | 2026-12-01 | 25 files |
| #972 | docs(models): prove and document every route onto a gateway model for agent calls (#915) | 2026-11-30 | 40 files |
| #969 | fix(workflow): pass --depth quick to the Wave 4 reflect call (issue 898) | 2026-11-30 | 27 files |
| #968 | feat(issue-pipeline): one handoff record per worktree and full claim, coordinator-owned worker start (issue 949) | 2026-12-01 | 100 files |
| #967 | feat(issue): check existing issues before /sc:issue --create posts (#963) | 2026-11-30 | 100 files |
| #966 | feat(issue-protocol): turn prompt suggestions off in worker worktrees (issue 942) | 2026-11-30 | 64 files |
| #965 | feat(contract): S13 hook cap reached row and sweep sentence (issue 950, W9) | 2026-11-30 | 26 files |
| #964 | test(models): enforce gateway effort limits found by a live 30-call test (#915) | 2026-11-30 | 35 files |
| #962 | docs(iterations): add Iteration 3 addendum E4B for swill-ib | 2026-11-30 | 8 files |
| #960 | docs(models): verified agent-file route and a valid four-model pilot (#915 part 2) | 2026-11-30 | 100 files |
| #959 | test(coordinator): simulated API-error detection and recovery run (issue 901 follow-up) | 2026-11-29 | 45 files |
| #948 | fix(sweep): Markdown-bracket contract paths and a clear reason for removed worktrees (issue 766) | 2026-11-29 | 3 files |
| #947 | feat(models): replace active GLM and Qwen tier models | 2026-11-29 | 99 files |
| #946 | fix: follow-up for issue 891 | 2026-11-29 | small |
| #945 | fix(sweep): related fixes (issue 766-rel) | 2026-11-29 | small |
| #944 | feat: add Implement Status and stepwise Status movement to the issue pipeline (issue 891) | 2026-11-29 | small |
| #941 | docs/models refresh (issue 922) | 2026-11-28 | small |
| #940 | docs(spec-panel) findings (issue 877) | 2026-11-28 | docs |
| #938 | fix(issue-pipeline): release-worker needs a live approval row (#698) | 2026-11-28 | small |
| #937 | fix(sweep): issue 766 impl | 2026-11-28 | small |
| #936 | docs(iteration-3 #879 follow-ups) | 2026-11-28 | small |
| #935 | feat(models): allow maintained IDs through agent definitions (#915) | 2026-11-28 | small |
| #934 | fix(ccsession) test env allowlist (#879) | 2026-11-28 | small |
| #933 | feat(coordinator): bound API-error continuation (issue 901) | 2026-11-28 | small |
| #931 | docs(iteration-3): Clay addendum | 2026-11-28 | docs |
| #929 | fix(sweep) worktree classification (issue 766) | 2026-11-27 | small |
| #914 | docs(issue-780): Orca project id | 2026-11-27 | docs |
| #913 | docs(611): Jev comparison corpus | 2026-11-27 | small |
| #912 | fix(git): submodule safety (#326) | 2026-11-27 | several |
| #909 | fix(issue): issue 834 rest | 2026-11-27 | small |
| #910 | fix(issue): issue 838 cmp | 2026-11-27 | small |
| #908 | fix(issue): issue 352 | 2026-11-27 | small |
| #907 | feat(sweep): Run ledger (issue 895) | 2026-11-27 | small |
| #906 | fix(rulesets)/resume marker (issue 540) | 2026-11-27 | small |
| #904 | fix(rulesets): issue 838 | 2026-11-27 | small |
| #903 | fix(workflow): issue 703 rest | 2026-11-27 | small |
| #897 | docs(release): issue 826 note | 2026-11-26 | docs |
| #896 | fix(workflow): issue 289 rest | 2026-11-26 | small |
| #894 | feat(jev-611) | 2026-11-26 | small |
| #893 | docs(iterations): iteration planning protocol | 2026-11-26 | docs |
| #892 | docs: issue 837 | 2026-11-26 | small |
| #889 | fix(reflect): #599 | 2026-11-26 | small |
| #888 | docs(iteration-3): scanner | 2026-11-26 | docs |
| #887 | fix(workflow): issue 289 | 2026-11-26 | small |
| #886 | docs(eval): evidence behind the wonsol default review panel (the PR this issue reviews) | 2026-11-26 | .dev/eval-workspaces/tasklist-review-panel/** |

Note: this is an abbreviated rendering of 80 merged PRs; the full list is in the coordinator's `/tmp/prs890b.json` fetch. None of the merged PRs since creation touches `.dev/eval-workspaces/tasklist-review-panel/` except #886 itself (merged the day the issue was filed). One related PR exists post-creation: #888/#889-adjacent work, and PRs 886 and 863 (eval-tasklist-review-panel) predate the issue window's start by hours.

### Commits on the default branch since creation

243 commits on `origin/integration` since 2026-11-26. None of the file lists contain `.dev/eval-workspaces/tasklist-review-panel/` paths except the merge of PR 886 (`d347879e0`, `272521d15` docs(eval) evidence behind the wonsol default review panel, `61cb3e0d7` fix(eval) review findings, `f14e5f520` test(eval) unjudged moved-aside original in the joint report) which predates the issue by hours on the same day. Representative commits:

| Commit | Subject |
|---|---|
| 488b1dda8 | Merge PR #987 (issue 771) |
| 0e56ff0b2 | docs(design): ask once for archive and delete (issue 771) — docs/designs/issue-closeout-coordinator-route.md |
| 2ca358630 | Merge PR #986 (issue 923) |
| 8c0306617 | docs(design): key the merge-asked mark by PR number (issue 771) |
| a84c7af6f | Merge PR #988 (issue 755-fix) |
| 54c4440c3 | Merge PR #981 (issue 950) |
| 9d6119c8f | docs(design): apply owner's answers on closeout (issue 771) |
| 398f97689 | feat(contract): Run rule in the coordinator contract (issue 755) |
| c5857de52 | docs(complexity): complexity framework (issue 923) |
| 345cd3880 | feat(agents): model: inherit on 32 agents (issue 916) |
| 2f14dcfea | feat(models): replace active GLM and Qwen tier models |
| 6131cce2d | feat(issue): check existing issues before --create (#963) |
| 5377b139d | test(models): gateway effort limits (#915) |
| 7b46e8f88 | docs(models): refresh current alias and failover reference |
| 63ec0ec6e | feat(611): frozen corpus for the Jev comparison |
| f71fed3a8 | feat(sweep): Run ledger for /sc:sweep (issue 895) |
| d347879e0 | Merge PR #886: docs(eval) evidence behind the wonsol default review panel (the PR this issue reviews) |

No commit since creation touches `analyze_s.py`, `run-joint.sh` or any `20261116-*`/`20261114-*` folder under `.dev/eval-workspaces/tasklist-review-panel/`.

### First guesses

- Complexity: medium: a metric fix in one analysis script plus archival bookkeeping (marking lost inputs, documenting `run-joint.sh` dependencies) and an owner decision gate on restating archived figures — over 4 hours, under 16, single subsystem.
- Type: bug: the issue is labeled `bug` and reports an overstated blocking-recall calculation and a non-rebuildable report.
