review: 2 of 4

## Step 1: Evidence block

Roles:
- CANDIDATE: `/home/coder/workspaces/worktrees/IronClaude/issue-1472/.dev/tasks/to-do/TASK-WF-issue1472TheScRe-20261220-032216/TASK-WF-issue1472TheScRe-20261220-032216.md`
- BASELINE: `/home/coder/workspaces/worktrees/IronClaude/issue-1472/.dev/tasks/archive/TASK-WF-issue1472TheScRe-20261220-013359/TASK-WF-issue1472TheScRe-20261220-013359.md`
- PRIOR: `/home/coder/workspaces/worktrees/IronClaude/issue-1472/.dev/reflect/pre-issue-1472-20261220014358/REPORT.md`

I could not run `diff -w` or `grep -nF`, because this agent has no shell. Instead I read both files in full and compared them line by line. The only differences are line 6 (the slug) and lines 31 and 32. The diff in the brief at `/tmp/issue1472-qa.22HQcwVV/review-TASK-WF-issue1472TheScRe-20261220-032216.md` shows the same three changes. The lines below are copied verbatim from that diff. I did not compute the sha256 values in the brief.

BEFORE (baseline):
```
< slug: TASK-WF-issue1472TheScRe-20261220-013359
< - Create a temporary release-prep-YYYYMMDD worktree from origin/integration, propose there without a version and pass the selected version to prep there. Preserve prep refusals. Only remove the pipeline's own clean checkout after merge. In the background use release.sh wait with a 30-second interval, wait again after approval and proceed only on actual merge. Name closed, missing and lasting failures and stop. Each wait ends with one line and makes no writes.
< - After completed release, merge-back and parent closure, use IronbellyOrg/Coder's ironclaude-upstream-monitor.yml without inputs. Match auto/ironclaude-bump- plus seven characters of the released master head. Reconcile existing requests and pending runs before dispatch and on restart, including the gap before a request appears. Wait in the background every 30 seconds for human approval of held checks and actual merge; never approve or merge. Stop on closure or failed workflow. Complete only on merged pin.
```
AFTER (candidate):
```
> slug: TASK-WF-issue1472TheScRe-20261220-032216
> - Create a temporary release-prep-YYYYMMDD worktree from origin/integration, propose there without a version and pass the selected version to prep there. Preserve prep refusals. Only remove the pipeline's own clean checkout after merge. In the background use release.sh wait with RELEASE_WAIT_SECONDS=30; after each ended=approved, pause 30 seconds before calling it again, and proceed only on ended=merged. Name closed, missing and lasting failures and stop. Each wait ends with one line and makes no writes.
> - After completed release, merge-back and parent closure, use IronbellyOrg/Coder's ironclaude-upstream-monitor.yml without inputs. Match auto/ironclaude-bump- plus seven characters of the released master head. Reconcile existing requests and pending runs before dispatch and on restart, including the gap before a request appears. Wait in the background by running gh pr view <n> --repo IronbellyOrg/Coder --json state every 30 seconds (release.sh and branch-landed.sh read IronClaude, never use them for the pin), for human approval of held checks and actual merge; never approve or merge. Stop as the other waits do on closed, missing and lasting read failure. On restart find the request by branch name, merged first, then open. Stop on a failed workflow, or when this session's dispatched run (not the daily scheduled run) has ended and no merged or open request matches (read merged first), with one line naming the run link. A Coder pin already equal to the released head is done. Complete only on merged pin.
```

## Prior blocking findings, checked against the AFTER text only

- **F1 (prep wait rerun without an interval): resolved.**
  - In `release.sh`, `cmd_wait` returns `ended=approved` at lines 689-691, before the `sleep "${RELEASE_WAIT_SECONDS:-60}"` at line 704. The AFTER text now sets `RELEASE_WAIT_SECONDS=30` and pauses 30 seconds after each `ended=approved`.
  - It proceeds only on `ended=merged`, which `release.sh:683` returns only for a merged pull request. A correct follower now keeps a 30-second interval until the merge.
- **F2 (no reader named for the Coder pin): resolved.**
  - The AFTER text names `gh pr view <n> --repo IronbellyOrg/Coder --json state` and says never to use `release.sh` or `branch-landed.sh` for the pin.
  - That matches the code. `release.sh` has `REPO="IronbellyOrg/IronClaude"`, and `branch-landed.sh` reads origin.
  - It adds the same stops as the other waits (closed, missing, lasting read failure) and a restart rule that finds the request by branch name.
- **F3 (pin wait never ends after a run with no matching request): resolved.**
  - The new stop covers the case where this session's dispatched run has ended and no merged or open request matches. It names the run link. Both exit-0 paths in the Coder workflow end this way: the existing-request or existing-branch skip (`ironclaude-upstream-monitor.yml:116-125`) and the no-advance step (`:374-377`). The neutral fetch exit (`:41-70`) ends the same way.
  - "A Coder pin already equal to the released head is done" covers the case where no request is needed.

## Review surface findings

No blocking finding is open. I found two minor notes in the changed hunk, both `origin=changed`. They go under follow-up candidates and do not affect the verdict.

Follow-up candidates:
1. (MINOR, origin=changed) "A Coder pin already equal to the released head is done" names no reader for the pin. The workflow reads it from the `ARG IRONCLAUDE_GIT_SHA=` line in `templates/VSCode-AIDev02/Dockerfile.coder` in Coder (`ironclaude-upstream-monitor.yml:80-82`). It is a 40-character value.
2. (MINOR, origin=changed) A draft request opened after a failed install proof (`ironclaude-upstream-monitor.yml:366-371`) still counts as an open request. The pin wait would then keep waiting on human work with no stop. I confirmed this only by reading the workflow, not from the plan text.

Dependencies checked:
- The `RELEASE_WAIT_SECONDS` knob, `ended=approved` and `ended=merged` all match `release.sh:674-705`.
- The branch pattern `auto/ironclaude-bump-` plus seven characters matches `ironclaude-upstream-monitor.yml:114`.
- The new text has no long dashes and adds no script or state file, so it stays within Constraints (candidate lines 18-19).

verdict: PASS
coverage: scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

Covered: the changed hunks (line 6 slug, lines 31 and 32) and the prior blockers F1, F2 and F3. I checked them against `release.sh:670-706` and the Coder workflow at `/home/coder/workspaces/Coder/.github/workflows/ironclaude-upstream-monitor.yml`. I did not review the rest of the candidate. I ran nothing and took no live actions. Live GitHub and Coder state were not checked.

## Findings block

```findings-v1
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","anchor":"A Coder pin already equal to the released head is done.","refs":["Task 1"],"claim":"The new done condition names no reader for the Coder pin, which lives in templates/VSCode-AIDev02/Dockerfile.coder in Coder (origin=changed)."}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","anchor":"has ended and no merged or open request matches","anchor2":"Complete only on merged pin.","refs":["Task 1"],"claim":"A draft request left open after a failed install proof matches open, so the pin wait continues with no stop until a person acts (origin=changed)."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```
