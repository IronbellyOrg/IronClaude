start=497b95eb14ddd0125ca97c3d69aaa8bd1f7280e7
Review one task for spec compliance.

Task brief: ## Task 1: Connect the stages and return one result

Create src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md and its templates/result.md per issue 1472, Proposed Solution and correction. Use the stage skills and scripts/release_prep.py, not a second implementation.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:1
- Personal session only, no arguments. Use Skill with PREP_STAGE, TEST_STAGE and RELEASE_STAGE defaulting to the existing prep, testing and release commands. Use installed then project skill paths. Leave stage waits and escalation after two failed fix rounds to the stages. Start release immediately for matching RECORD ok only.
- Choose the newest unfinished prep version from GitHub and git, including worktrees. Use release.sh state, the candidate parent, record.sh check and propose. First match: integrated tag with open parent, merge or tag awaiting merge-back, open release request, verified GO, open parent, merged prep, open prep, prep checkout, fresh prep. Resume outstanding pins before new prep. Stop on uncertain reads rather than duplicate work.
- Create a temporary release-prep-YYYYMMDD worktree from origin/integration, propose there without a version and pass the selected version to prep there. Preserve prep refusals. Only remove the pipeline's own clean checkout after merge. In the background use release.sh wait with RELEASE_WAIT_SECONDS=30; after each ended=approved, pause 30 seconds before calling it again, and proceed only on ended=merged. Name closed, missing and lasting failures and stop. Each wait ends with one line and makes no writes.
- After completed release, merge-back and parent closure, use IronbellyOrg/Coder's ironclaude-upstream-monitor.yml without inputs. Match auto/ironclaude-bump- plus seven characters of the released master head. Reconcile existing requests and pending runs before dispatch and on restart, including the gap before a request appears. Wait in the background by running gh pr view <n> --repo IronbellyOrg/Coder --json state every 30 seconds (release.sh and branch-landed.sh read IronClaude, never use them for the pin), for human approval of held checks and actual merge; never approve or merge. Stop as the other waits do on closed, missing and lasting read failure. On restart find the request by branch name, merged first, then open. Stop on a failed workflow, or when this session's dispatched run (not the daily scheduled run) has ended and no merged or open request matches (read merged first), with one line naming the run link. A Coder pin already equal to the released head is done. Complete only on merged pin.
- Check the result against stage outputs on paper: status, stage, version and reason, pull requests including pin, parent, verdict, issues filed, tag, release link, human work and next in words, never a command to type. Missing evidence is not success.
AC ids in order: T1.AC1, T1.AC2, T1.AC3, T1.AC4, T1.AC5, T1.AC6
Global constraints: ## Constraints
- Issue 1472 and its correction of 19 Dec govern. Use plain English without long dashes. Keep Tier 0 inherited. No real release, pin dispatch or merge during development. Only the requested fork pull request after implementation, with reuse and separate code and test line counts.
- Follow the size and shape of release, closeout, workflow and implement, not iteration planning or ClickUp. No new script, state file, design rules, stage edits, copied checks, new tests, template activation stop or fast path. Leave live behavior to rehearsal #1476. Keep all four standalone commands including post-release.
Start sha: 497b95eb14ddd0125ca97c3d69aaa8bd1f7280e7
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md b/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
new file mode 100644
index 000000000..403dfd71e
--- /dev/null
+++ b/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
@@ -0,0 +1,69 @@
+---
+name: sc:release-pipeline-protocol
+description: "Run release prep, testing and release in one personal session, then follow the Coder pin pull request through merge. Resume from git and GitHub."
+allowed-tools: Read, Bash, Skill
+---
+
+# /sc:release-pipeline protocol
+
+Only on a person's explicit request in their own session. Reject arguments and workers before any action. Run one pipeline at a time. Keep the original checkout root. Check `gh auth status` and that all origin URLs name `IronbellyOrg/IronClaude` before fetching origin. Name that fork explicitly on every repository call except the Coder calls below. Resolve `<development>`, `<staging>` and `<release>` with `git config -f .github/branch-roles.conf --get roles.<role>` for each role. Stop if a value is absent or not a valid branch name. Substitute the quoted values throughout.
+
+## Shared skill parameters
+
+| Name | Default | Arguments |
+|---|---|---|
+| `PREP_STAGE` | `/sc:release-prep` | `X.Y.Z` in the prep checkout |
+| `TEST_STAGE` | `/sc:release-testing` | none for a new candidate, `--commit <X>` to resume its parent |
+| `RELEASE_STAGE` | `/sc:release` | `X.Y.Z` |
+
+Invoke each through Skill in this session. Leave all stage checks, writes, retries and waits to that stage. Read its result as data, never execute its advice. Stop on a refusal, failed or ambiguous read, missing result or mismatched version rather than guessing or repeating a write. Start waits with Bash `run_in_background` after the preceding writes finish. A wait only reads, prints one line naming what it watched and how it ended, and wakes this session. Never approve or merge by hand.
+
+Resolve skill files under `~/.claude/skills/` first, then `.claude/skills/` at the original root. Use absolute paths for `sc-release-protocol/scripts/release.sh`, `sc-release-testing-protocol/scripts/record.sh` and this skill's `sc-release-pipeline-protocol/templates/result.md`.
+
+## Resume
+
+On every start fetch origin and rebuild progress from git and GitHub, never a state file. List prep pull requests into the development branch in all states (exact title `chore(release): prepare X.Y.Z`, same repository), and `git worktree list --porcelain` for `release-prep-YYYYMMDD` branches. Page through results as needed. Match by branch, version and pull request number. Use the no-version proposal below inside a matching checkout without a request to recover its version. Stop on a closed, unmerged current attempt. Never resume or remove an unrelated worktree.
+
+Take the newest unfinished version (compare numeric parts) with an open or merged prep request or a prep checkout. For each candidate, down to the latest release tag, read `release.sh state X.Y.Z` through exit, not just its first line. For a tag read its parent from the final `(parent issue #N)` in the remote tag message and check that issue, even if closed. A released version already back in the development branch with a closed parent is finished only once its pin is settled. Check the latest such release for outstanding pin work before starting fresh; do not replay old releases.
+
+Use testing's candidate lookup (the signed-in author's open `[RELEASE TEST] candidate ` issue with `<!-- sc:release-testing candidate X=<40 hex> -->` in the body). Match the version at that development commit X. For an open parent before release, check `record.sh check --staging <staging> --repo IronbellyOrg/IronClaude --head <full live staging head>`; no record is not proof of no parent. Stop on unreadable or conflicting evidence. First applicable row wins:
+
+| Evidence for this version | Continue at |
+|---|---|
+| `DONE`, parent open | Release to finish closeout |
+| `MERGED`, `TAGGED` or `untagged_merge=` | Release to finish publication or merge-back |
+| `PR_OPEN` for this candidate | Release to resume its request |
+| `RECORD ok` for this parent, version and staging head | Release now |
+| Open parent without valid GO | Testing with its X, respecting any NO-GO or escalation |
+| Merged prep without a parent or tag | Testing from the start |
+| Open prep | Prep merge wait only |
+| Prep checkout without a request | Prep in that checkout |
+| `DONE`, parent closed, pin outstanding | Coder pin only, even if the run has not opened its request yet |
+| No unfinished work | Fresh prep |
+
+The pin-only row needs no open candidate. Never fall back to testing or prep for a released version.
+
+## Prep and its merge
+
+For fresh prep run `folder=$(mktemp -d "${TMPDIR:-/tmp}/sc-release-prep.XXXXXXXX") && git worktree add -b "release-prep-$(date -u +%Y%m%d)" "$folder" "origin/<development>"` with the configured branch. Never reset an existing branch. Use the actual absolute folder for subsequent calls. Both on creation and on resume, change into that checkout and verify the root and branch before running `uv run --no-project python scripts/release_prep.py propose` without a version. On `PROPOSED` or `PREP_IN_PROGRESS` take `version=` and any printed reason, then invoke `PREP_STAGE` there. Preserve prep's own refusal words and stop. Return to the original root before waiting or leaving prep.
+
+From either reader or stage, `PREP_PR_OPEN` supplies `pr=`. Capture `RELEASE_WAIT_SECONDS=30 bash <release.sh> wait X.Y.Z --pr <n>` in the background. On `ended=approved` **sleep 30 seconds** and repeat that call in the same background job, silently. Only a successful `ended=merged` advances. Forward the final line once. Stop on any failure, including closed, missing or permanently unreadable requests. Never run a merge on approval.
+
+On merge (including `PREP_PR_MERGED` or a resumed merged request), confirm the same request merged into the development branch. Remove only its own matching temporary checkout from outside it, only when `git status --porcelain` there is empty, using `git worktree remove` without force. Leave any other or dirty checkout intact and name it. Continue to testing.
+
+## Testing and release
+
+Run `TEST_STAGE` only after confirmed prep merge. It owns promotion, the test template build, live tests, fix merges and escalation after two failed fix rounds. Report any workspace update it leaves to a person. Add no template activation check or stop. Preserve its escalation for the person. Only a matching `record_check: RECORD ok` starts `RELEASE_STAGE` immediately. On a release resume enter `RELEASE_STAGE` directly and let its state reader route it. Only `status: complete` with merge-back merged and parent closed advances to the pin.
+
+## Coder pin
+
+On entry and restart use the full release merge SHA from the tag, not a later release branch tip. Confirm `DONE`, the published release and closed parent. For Coder use only `--repo IronbellyOrg/Coder` or the explicit `repos/IronbellyOrg/Coder/` API path. The release wait reads IronClaude, so never pass it a Coder number.
+
+1. Find `auto/ironclaude-bump-<first seven characters of the SHA>` with `gh pr list --repo IronbellyOrg/Coder --head <branch> --base main --state all --json number,url,state,isCrossRepository,body,isDraft`. Require a same-repository head and the full SHA in the workflow's `New pin:` line. Prefer merged, then open. Read `ARG IRONCLAUDE_GIT_SHA=` from `templates/VSCode-AIDev02/Dockerfile.coder` on Coder main. An exact full SHA match is settled even if an old request closed. Otherwise stop on conflicting identity, a merged request with a different pin or a closed-only match. For an open request go to step 4.
+2. Check `gh run list --repo IronbellyOrg/Coder --workflow ironclaude-upstream-monitor.yml --json databaseId,event,createdAt,status,conclusion,url` back through parent closure. Recover a `workflow_dispatch` since closure, **including a finished run**, not the daily schedule. Its head is a Coder commit, not the release SHA. If a scheduled run is active let it finish and repeat discovery. Stop on ambiguity. Only without a prior attempt, verify `git ls-remote origin "refs/heads/<release>"` still names the full SHA, note the current run IDs and invoke `gh workflow run ironclaude-upstream-monitor.yml --repo IronbellyOrg/Coder` once without inputs. Follow its returned run URL or the unique new manual run. Never retry an uncertain dispatch.
+3. For both new and recovered runs, read the run and matching requests every 30 seconds in the background. Stop on failure or a moved target with the run link. When the run ends, repeat step 1. Even on success, if neither merged nor open nor already pinned, stop with the run link. Never return to dispatch from this step.
+4. Name the open request and tell the person to handle any draft or held checks and merge it. Wait in the background with `gh pr view <n> --repo IronbellyOrg/Coder --json state` every 30 seconds. `OPEN` waits, including approved requests. `CLOSED`, missing or lasting read failure stops with the request named. Only `MERGED` followed by the matching pin check finishes. Make no other Coder write.
+
+## Result
+
+Print one filled `templates/result.md` block, also on a stop. Use the stage results, parent record and confirmed links. Report any remaining human work the stages name, including workspace activation if testing still requires it. Translate `next:` into words, never a command for a person to type. Use `complete` and `next: none` only after the pin is settled, `partial` for unfinished permanent work, otherwise `stopped` with the reason. Keep testing's decision question last on escalation.
diff --git a/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md b/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md
new file mode 100644
index 000000000..dfd7496eb
--- /dev/null
+++ b/src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md
@@ -0,0 +1,22 @@
+<!-- Fill every key from the stage results and confirmed reads. Use null for unknowns and none for no remaining work. Print the block, never save it as state. -->
+
+```yaml
+release_pipeline:
+  status: <complete | partial | stopped>
+  stage: <prep | testing | release | pin>
+  version: <X.Y.Z>
+  version_reason: <why prep chose this version>
+  prep_pr: <url>
+  parent: <candidate issue>
+  promotion_pr: <url>
+  fix_prs: <list>
+  verdict: <testing verdict>
+  issues_filed: <list>
+  release_pr: <url>
+  tag: <tag name>
+  release_url: <url>
+  merge_back_pr: <url>
+  coder_pin_pr: <url>
+  human_work: <what a person still needs to do>
+  next: <one sentence or none>
+```
Codegraph context
codegraph: index_state=fresh access=mcp checked_at=2026-12-20T03:29:14Z
worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1472 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1472
call codegraph only when index_state: fresh, never to widen scope
Grep/Read floor for Markdown. Dependents: release catalogue, command and guide parity checks.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md b/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
index 515c5024f..403dfd71e 100644
--- a/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md
@@ -6,7 +6,7 @@ allowed-tools: Read, Bash, Skill
 
 # /sc:release-pipeline protocol
 
-Only on a person's explicit request in their own session. Reject arguments and workers before any action. Run one pipeline at a time. Keep the original checkout root. Check `gh auth status` and that all origin URLs name `IronbellyOrg/IronClaude` before fetching origin. Name that fork explicitly on every repository call except the Coder calls below. Read development, staging and release from `.github/branch-roles.conf` (integration, staging and master here).
+Only on a person's explicit request in their own session. Reject arguments and workers before any action. Run one pipeline at a time. Keep the original checkout root. Check `gh auth status` and that all origin URLs name `IronbellyOrg/IronClaude` before fetching origin. Name that fork explicitly on every repository call except the Coder calls below. Resolve `<development>`, `<staging>` and `<release>` with `git config -f .github/branch-roles.conf --get roles.<role>` for each role. Stop if a value is absent or not a valid branch name. Substitute the quoted values throughout.
 
 ## Shared skill parameters
 
@@ -22,9 +22,9 @@ Resolve skill files under `~/.claude/skills/` first, then `.claude/skills/` at t
 
 ## Resume
 
-On every start fetch origin and rebuild progress from git and GitHub, never a state file. List prep pull requests into integration in all states (exact title `chore(release): prepare X.Y.Z`, same repository), and `git worktree list --porcelain` for `release-prep-YYYYMMDD` branches. Page through results as needed. Match by branch, version and pull request number. Use the no-version proposal below inside a matching checkout without a request to recover its version. Stop on a closed, unmerged current attempt. Never resume or remove an unrelated worktree.
+On every start fetch origin and rebuild progress from git and GitHub, never a state file. List prep pull requests into the development branch in all states (exact title `chore(release): prepare X.Y.Z`, same repository), and `git worktree list --porcelain` for `release-prep-YYYYMMDD` branches. Page through results as needed. Match by branch, version and pull request number. Use the no-version proposal below inside a matching checkout without a request to recover its version. Stop on a closed, unmerged current attempt. Never resume or remove an unrelated worktree.
 
-Take the newest unfinished version (compare numeric parts) with an open or merged prep request or a prep checkout. For each candidate, down to the latest release tag, read `release.sh state X.Y.Z` through exit, not just its first line. For a tag read its parent from the final `(parent issue #N)` in the remote tag message and check that issue, even if closed. A released version already back in integration with a closed parent is finished only once its pin is settled. Check the latest such release for outstanding pin work before starting fresh; do not replay old releases.
+Take the newest unfinished version (compare numeric parts) with an open or merged prep request or a prep checkout. For each candidate, down to the latest release tag, read `release.sh state X.Y.Z` through exit, not just its first line. For a tag read its parent from the final `(parent issue #N)` in the remote tag message and check that issue, even if closed. A released version already back in the development branch with a closed parent is finished only once its pin is settled. Check the latest such release for outstanding pin work before starting fresh; do not replay old releases.
 
 Use testing's candidate lookup (the signed-in author's open `[RELEASE TEST] candidate ` issue with `<!-- sc:release-testing candidate X=<40 hex> -->` in the body). Match the version at that development commit X. For an open parent before release, check `record.sh check --staging <staging> --repo IronbellyOrg/IronClaude --head <full live staging head>`; no record is not proof of no parent. Stop on unreadable or conflicting evidence. First applicable row wins:
 
@@ -45,23 +45,23 @@ The pin-only row needs no open candidate. Never fall back to testing or prep for
 
 ## Prep and its merge
 
-For fresh prep make a private folder with `mktemp -d "${TMPDIR:-/tmp}/sc-release-prep.XXXXXXXX"`. Run `git worktree add -b "release-prep-$(date -u +%Y%m%d)" "$folder" origin/integration`. Never reset an existing branch. Use the actual absolute folder for subsequent calls. Both on creation and on resume, change into that checkout and verify the root and branch before running `uv run --no-project python scripts/release_prep.py propose` without a version. On `PROPOSED` or `PREP_IN_PROGRESS` take `version=` and any printed reason, then invoke `PREP_STAGE` there. Preserve prep's own refusal words and stop. Return to the original root before waiting or leaving prep.
+For fresh prep run `folder=$(mktemp -d "${TMPDIR:-/tmp}/sc-release-prep.XXXXXXXX") && git worktree add -b "release-prep-$(date -u +%Y%m%d)" "$folder" "origin/<development>"` with the configured branch. Never reset an existing branch. Use the actual absolute folder for subsequent calls. Both on creation and on resume, change into that checkout and verify the root and branch before running `uv run --no-project python scripts/release_prep.py propose` without a version. On `PROPOSED` or `PREP_IN_PROGRESS` take `version=` and any printed reason, then invoke `PREP_STAGE` there. Preserve prep's own refusal words and stop. Return to the original root before waiting or leaving prep.
 
 From either reader or stage, `PREP_PR_OPEN` supplies `pr=`. Capture `RELEASE_WAIT_SECONDS=30 bash <release.sh> wait X.Y.Z --pr <n>` in the background. On `ended=approved` **sleep 30 seconds** and repeat that call in the same background job, silently. Only a successful `ended=merged` advances. Forward the final line once. Stop on any failure, including closed, missing or permanently unreadable requests. Never run a merge on approval.
 
-On merge (including `PREP_PR_MERGED` or a resumed merged request), confirm the same request merged into integration. Remove only its own matching temporary checkout from outside it, only when `git status --porcelain` there is empty, using `git worktree remove` without force. Leave any other or dirty checkout intact and name it. Continue to testing.
+On merge (including `PREP_PR_MERGED` or a resumed merged request), confirm the same request merged into the development branch. Remove only its own matching temporary checkout from outside it, only when `git status --porcelain` there is empty, using `git worktree remove` without force. Leave any other or dirty checkout intact and name it. Continue to testing.
 
 ## Testing and release
 
-Run `TEST_STAGE` only after confirmed prep merge. It owns promotion, workspace updates, live tests, fix merges and escalation after two failed fix rounds. Add no template activation check or stop. Preserve its escalation for the person. Only a matching `record_check: RECORD ok` starts `RELEASE_STAGE` immediately. On a release resume enter `RELEASE_STAGE` directly and let its state reader route it. Only `status: complete` with merge-back merged and parent closed advances to the pin.
+Run `TEST_STAGE` only after confirmed prep merge. It owns promotion, the test template build, live tests, fix merges and escalation after two failed fix rounds. Report any workspace update it leaves to a person. Add no template activation check or stop. Preserve its escalation for the person. Only a matching `record_check: RECORD ok` starts `RELEASE_STAGE` immediately. On a release resume enter `RELEASE_STAGE` directly and let its state reader route it. Only `status: complete` with merge-back merged and parent closed advances to the pin.
 
 ## Coder pin
 
-On entry and restart use the full release merge SHA from the tag, not a later master tip. Confirm `DONE`, the published release and closed parent. For Coder use only `--repo IronbellyOrg/Coder` or the explicit `repos/IronbellyOrg/Coder/` API path. The release wait reads IronClaude, so never pass it a Coder number.
+On entry and restart use the full release merge SHA from the tag, not a later release branch tip. Confirm `DONE`, the published release and closed parent. For Coder use only `--repo IronbellyOrg/Coder` or the explicit `repos/IronbellyOrg/Coder/` API path. The release wait reads IronClaude, so never pass it a Coder number.
 
-1. Find `auto/ironclaude-bump-<first seven characters of the SHA>` with `gh pr list --repo IronbellyOrg/Coder --head <branch> --base main --state all --json number,url,state,isCrossRepository,body,isDraft`. Require a same-repository head and the full SHA in the workflow's `New pin:` line. Prefer merged, then open. Stop on a closed-only match or conflicting identity. Confirm a settled pin by reading the exact `ARG IRONCLAUDE_GIT_SHA=` value from `templates/VSCode-AIDev02/Dockerfile.coder` on Coder main. An already matching pin needs no dispatch. A merged request with a different current pin is not proof of delivery.
-2. If neither pinned nor requested, check `gh run list --repo IronbellyOrg/Coder --workflow ironclaude-upstream-monitor.yml --json databaseId,event,createdAt,status,conclusion,url` back through release completion. Rejoin an outstanding run before considering dispatch. Use the parent's closure time and `workflow_dispatch` to recover a manual run, not a daily schedule or a Coder commit as the IronClaude SHA. If uncertain, stop rather than dispatch twice.
-3. Only with no prior attempt, verify `git ls-remote origin refs/heads/master` still names the full SHA. Record the current run IDs in memory and invoke `gh workflow run ironclaude-upstream-monitor.yml --repo IronbellyOrg/Coder` once without inputs. Follow its returned run URL or the unique new manual run. Never retry an uncertain dispatch. In the background reread the run and matching requests every 30 seconds. Stop on failure, a moved target or no identifiable run. When the run ends, recheck requests and pin. Even on success, if neither merged nor open nor already pinned, stop with the run link.
+1. Find `auto/ironclaude-bump-<first seven characters of the SHA>` with `gh pr list --repo IronbellyOrg/Coder --head <branch> --base main --state all --json number,url,state,isCrossRepository,body,isDraft`. Require a same-repository head and the full SHA in the workflow's `New pin:` line. Prefer merged, then open. Read `ARG IRONCLAUDE_GIT_SHA=` from `templates/VSCode-AIDev02/Dockerfile.coder` on Coder main. An exact full SHA match is settled even if an old request closed. Otherwise stop on conflicting identity, a merged request with a different pin or a closed-only match. For an open request go to step 4.
+2. Check `gh run list --repo IronbellyOrg/Coder --workflow ironclaude-upstream-monitor.yml --json databaseId,event,createdAt,status,conclusion,url` back through parent closure. Recover a `workflow_dispatch` since closure, **including a finished run**, not the daily schedule. Its head is a Coder commit, not the release SHA. If a scheduled run is active let it finish and repeat discovery. Stop on ambiguity. Only without a prior attempt, verify `git ls-remote origin "refs/heads/<release>"` still names the full SHA, note the current run IDs and invoke `gh workflow run ironclaude-upstream-monitor.yml --repo IronbellyOrg/Coder` once without inputs. Follow its returned run URL or the unique new manual run. Never retry an uncertain dispatch.
+3. For both new and recovered runs, read the run and matching requests every 30 seconds in the background. Stop on failure or a moved target with the run link. When the run ends, repeat step 1. Even on success, if neither merged nor open nor already pinned, stop with the run link. Never return to dispatch from this step.
 4. Name the open request and tell the person to handle any draft or held checks and merge it. Wait in the background with `gh pr view <n> --repo IronbellyOrg/Coder --json state` every 30 seconds. `OPEN` waits, including approved requests. `CLOSED`, missing or lasting read failure stops with the request named. Only `MERGED` followed by the matching pin check finishes. Make no other Coder write.
 
 ## Result
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B2 ac=T1.AC2 at=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:56 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-testing-protocol/SKILL.md:104 chk=n,y,n,n family=stage-ownership fix=Say testing reports the template build and a person activates it and updates the workspace, without adding a stop first=A1 origin=new: The pipeline assigns workspace updates to testing, but testing explicitly does neither activation nor workspace updates.
F5.1 sev=blocking trigger=B1 ac=T1.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:63 anchor="Stop on a failed workflow, or when this session's dispatched run (not the daily scheduled run) has ended and no merged or open request matches (read merged first), with one line naming the run link." chk=y,n,n,n family=pin-run-recovery fix=Apply the same terminal checks to recovered and newly dispatched manual runs, naming the run link on failure or a missing request first=A1 origin=new: If the manual run ended while the session was closed and left no request, it is not outstanding and is not a new dispatch. Neither step gives that restart a terminal action. The failure stop also does not require the run link.
F5.2 sev=blocking trigger=B1 ac=T1.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1472/src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:62 anchor="A Coder pin already equal to the released head is done." chk=y,n,n,n family=pin-already-current fix=Check the current pin before stopping on a historical closed-only match first=A1 origin=new: A closed request stops the restart before it checks whether Coder already has the released commit.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:56
src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:69
src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:63
src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:64
src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:62
src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:65
src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:9
src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:48
src/superclaude/skills/sc-release-protocol/scripts/release.sh:339

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
