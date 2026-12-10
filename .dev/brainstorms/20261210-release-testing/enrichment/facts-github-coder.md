# Facts: GitHub sub-issues, branch gates, merge flow, Coder pin

Date: 2026-12-10. Read-only gathering. Sections are appended below.

How to read this file: every fact says where it came from (a command I ran on 2026-12-10, or file:line). UNVERIFIED means I could not check it. No write was made anywhere. All `gh` calls were reads against IronbellyOrg/IronClaude, plus read-only `git show` / `git grep` on a local Coder clone and two doc-site fetches.

## 1. Sub-issues: how to create and read them

### 1.1 What this machine and account support (all checked, read-only)

- `gh --version` prints `gh version 2.103.0 (2026-10-21)`. Token scopes: gist, project, read:org, repo, workflow (`gh auth status`).
- `gh issue create --help` lists `--parent number` ("Add the new issue as a sub-issue of the specified parent number or URL"), plus `--type name`, `--blocked-by`, `--blocking`, `--label`, `--body-file`, `--milestone`, `--project`, `--assignee`. Example in the help: `gh issue create --parent 100`.
- `gh issue edit --help` lists `--parent`, `--remove-parent`, `--add-sub-issue`, `--remove-sub-issue` (numbers or URLs, comma separated), `--add-blocked-by`, `--add-blocking` and the remove forms.
- `gh issue view` and `gh issue list` accept `--json parent,subIssues,subIssuesSummary`. Live read on IronClaude issue 1 returned `{"parent":null,"subIssues":{"nodes":[],"totalCount":0},"subIssuesSummary":{"completed":0,"percentCompleted":0,"total":0}}`, so the fields work on this repo.
- GraphQL introspection (reads): `Mutation` has `addSubIssue`, `removeSubIssue`, `reprioritizeSubIssue` (also `addBlockedBy`, `removeBlockedBy`). `Issue` has `parent`, `subIssues(after,before,first,last)`, `subIssuesSummary{completed,percentCompleted,total}`, `blockedBy`, `blocking` (and the older `trackedIssues`). `AddSubIssueInput` fields: `issueId` (ID, the parent), `subIssueId` (ID), `subIssueUrl` (String), `replaceParent` (Boolean), `clientMutationId`. `CreateIssueInput` has `parentIssueId`, `issueTypeId`, `labelIds`, `issueFields`, so a create can name its parent in one call.
- REST read: `gh api repos/IronbellyOrg/IronClaude/issues/1/sub_issues --jq length` printed `0` (the endpoint is served, no special header needed for a GET).
- Issue types in this repo (GraphQL read): Task, Bug, Feature, Test, Command. Labels: bug, documentation, duplicate, enhancement, good first issue, help wanted, invalid, question, wontfix, issue-watch:trigger. Repo settings: default branch `integration`, issues on.

### 1.2 Docs (fetched today)

- REST sub-issues page (docs.github.com/en/rest/issues/sub-issues): add is `POST /repos/{owner}/{repo}/issues/{issue_number}/sub_issues` with body `sub_issue_id` (integer, required; the issue's database id, NOT its number) and `replace_parent` (boolean, optional). The sub-issue "must belong to the same repository owner as the parent issue". Status codes 201, 403, 404, 410, 422 ("Validation failed, or the endpoint has been spammed"). Reprioritize takes `sub_issue_id` plus `after_id` or `before_id`. List takes `per_page` (max 100, default 30). The page recommends `accept: application/vnd.github+json`. Fine-grained tokens need "Issues" repository write.
- Limits (docs.github.com "Adding sub-issues"): "up to 100 sub-issues per parent issue and create up to eight levels of nested sub-issues".
- The same page documents `gh issue create ... --parent N` and `gh issue edit N --add-sub-issue M`.
- API version header: the docs show none as required. I sent none on the GET and it worked. Whether `X-GitHub-Api-Version` changes behavior for these endpoints: UNVERIFIED (not needed in my test).
- Feature flag: none seen. The GraphQL fields exist on this account's API today, so no opt-in header (the old `GraphQL-Features: sub_issues` header is not needed): confirmed by my plain `gh api graphql` introspection working without it.
- One parent per issue: implied by `replace_parent` (it exists to move a sub-issue from its current parent). Stated outright in the page I fetched: not found. Treat as UNVERIFIED but safe to assume.

### 1.3 Exact command forms a skill would use (NOT run)

Always add `--repo IronbellyOrg/IronClaude` (this is a fork; without it gh targets the upstream parent).

A. Create the parent, then each sub-issue in one call each (simplest, preferred):

    gh issue create --repo IronbellyOrg/IronClaude --title "<parent title>" --body-file <file> --type Task --label "<label>"
    # prints the URL; the number is the last path segment
    gh issue create --repo IronbellyOrg/IronClaude --title "<sub title>" --body-file <file> --type Task --parent <PARENT_NUMBER>

B. Attach an issue that already exists:

    gh issue edit <PARENT_NUMBER> --repo IronbellyOrg/IronClaude --add-sub-issue 123,124

C. REST form (needs the database id, not the number; use `-F` so it is sent as an integer):

    SUB_ID=$(gh api repos/IronbellyOrg/IronClaude/issues/<N> --jq .id)
    gh api -X POST repos/IronbellyOrg/IronClaude/issues/<PARENT>/sub_issues -F sub_issue_id="$SUB_ID"

D. GraphQL form (node ids; `subIssueUrl` can replace `subIssueId`):

    gh api graphql -f query='mutation($p:ID!,$s:ID!){ addSubIssue(input:{issueId:$p, subIssueId:$s}){ issue{number} subIssue{number} } }' -f p=<PARENT_NODE_ID> -f s=<SUB_NODE_ID>
    # node id: gh api repos/IronbellyOrg/IronClaude/issues/<N> --jq .node_id

E. Read back (verification a skill should do after creating):

    gh issue view <PARENT> --repo IronbellyOrg/IronClaude --json subIssues,subIssuesSummary
    gh issue view <SUB> --repo IronbellyOrg/IronClaude --json parent

Note on `gh issue create --parent`: whether gh does one GraphQL call (`parentIssueId` exists in `CreateIssueInput`) or create-then-add: UNVERIFIED. Either way a failed link could leave an orphan issue, so check with form E.

Same-repo rule: all sub-issues here live in IronClaude, so the "same owner" rule is met.

## 2. Does the existing issue pipeline touch parent or sub-issue fields?

- `grep -rniE 'subIssue|sub_issue|sub-issue|addSubIssue|parent_issue'` over `src/` finds one hit only: `src/superclaude/core/ISSUE-FULL.md:249`, a template line "file as a linked sub-issue only if the owner says ...". No script or protocol calls a sub-issue API. In `sc-issue-protocol/` every "parent" hit is a path `.parent`, "fork-parent default" (`scripts/origin_repo.py:14`, `SKILL.md:90`) or the template word "parent" as a way two issues overlap (`templates/issue-*.md`). So the pipeline neither reads nor writes parent or sub-issue links.
- It does read and write dependencies (a different feature):
  - Claim reads blockers: `refs/claim.md:46` runs `gh api --paginate repos/<R>/issues/<N>/dependencies/blocked_by --jq '.[] | select(.state == "open") | ...'`; an open blocker stops the claim with `E-BLOCKED`; a failed read lets the claim go on with a printed note.
  - Create writes blockers: `refs/create.md:116` (step 6a) POSTs `{"issue_id": <id>}` to `repos/<R>/issues/<N>/dependencies/blocked_by`; a failure never stops the run (`create.md:121`).
- `/sc:issue --create` makes its issue with `gh issue create --repo <R> --title "<prefix><title>" --body-file <D>/issue-body.md --label ... --type ...` (`create.md:112`). It has no `--parent` step. The skill limits `gh api` paths to `repos/<R>/...`, `user`, and one `orgs/<owner>/issue-fields` read (`create.md:9`), so a sub-issue POST under `repos/<R>/issues/<N>/sub_issues` would fit that rule, but `--parent` on `gh issue create` is simpler.
- What `/sc:issue --claim <N>` needs (`refs/claim.md:14-51`):
  1. `origin` remote is a GitHub URL for the fork; the argument must name that repo (foreign repo is `E-FOREIGN-REPO`); a `/pull/` URL is `E-NOT-AN-ISSUE`.
  2. `gh auth status` passes; Orca is running (`E-ORCA-REQUIRED`, even at `--pipeline none`).
  3. Issue is open (closed stops the claim).
  4. Not assigned to anyone other than the current login (re-claim by the same login is allowed).
  5. No open issue in its `dependencies/blocked_by` list.
  6. Then it assigns `@me` (`gh issue edit <N> --repo <R> --add-assignee @me`), calls the ClickUp script, posts a claim comment marked `<!-- sc:issue:claim -->`, and (unless `--pipeline none`) creates an Orca worktree and a handoff. Nothing about parent or sub-issue state is checked, so a parent issue and each sub-issue can be claimed on their own.
  - Consequence for a design: if the new skill also sets "blocked by" between sub-issues, claim will refuse a blocked one until the blocker closes. Plain sub-issue links do not block a claim.
  - Whether the issue watcher (label `issue-watch:trigger`, approver lists in `.github/issue-watch-approvers/IronClaude.txt` and `Coder.txt`) treats sub-issues in any special way: UNVERIFIED, I did not read the watcher.

## 3. Branch protection, rulesets and workflows: what must cover `staging`

### 3.1 What exists today (read live and from files)

- Live rulesets (`gh api repos/IronbellyOrg/IronClaude/rulesets`): 28081844 `protect-integration` (branch), 28081845 `protect-master` (branch), 28081842 `protect-release-tags` (tag), all `active`. `gh api .../rules/branches/integration` prints `deletion`, `non_fast_forward`, `pull_request`.
- `.github/rulesets/protect-integration.json`: includes only `refs/heads/integration`; one approving review, code-owner review required, `dismiss_stale_reviews_on_push` true, `require_last_push_approval` false; one bypass actor, Repository admin role (`actor_id` 5) in `pull_request` mode. `docs/developer-guide/branch-protection.md:9-13,20` says the same. No ruleset names `staging`, `release/*` or any daily branch, so a new `staging` branch is unprotected today: direct pushes, force pushes and deletion all work on it.
- No merge-queue rule in any ruleset. Org plan is `free` (`gh api orgs/IronbellyOrg --jq .plan.name`). Repo merge settings: merge commit true, squash true, rebase true, auto-merge false (`gh api repos/IronbellyOrg/IronClaude`). So `gh pr merge --auto` is not available and squash and rebase are not blocked by settings.
- Workflow triggers (read from the files today):
  - `.github/workflows/test.yml:3-8`: `push` and `pull_request` with `branches: [master, integration]`, plus `workflow_dispatch`. Jobs: test, swarm matrix, lint, doctor, `Test Summary`.
  - `.github/workflows/boundary-guard.yml:25-27`: `pull_request`, `branches: [master, integration]`, only for five swarm merge paths. Advisory, cannot block.
  - `.github/workflows/contract3-generator-constraint-lint.yml:22-30`: `pull_request` (opened, edited, synchronize, reopened), `branches: [master, integration]`, only for `gates.py`, `structural_checkers.py`, `*_validator.py`.
  - There is no release workflow. `release-procedure.md:3` says no workflow, script or Makefile target cuts a release, and CI "never" runs on tags.
  - `grep -rl staging .github` finds nothing, so no workflow, ruleset or CODEOWNERS entry mentions a staging branch.

### 3.2 What a staging branch would need so its PRs are checkable

A "branches:" list filters on the PR's BASE branch for `pull_request` and on the pushed branch for `push`.
1. `test.yml` lines 5 and 7: add `staging` to both lists. Without it, a PR daily->staging and a PR staging->release run no `Tests` check at all, and `gh pr checks` prints "no checks reported". `workflow_dispatch` (line 8) would still allow a manual run on a ref, but a dispatched run does not attach to the PR as a check.
2. `boundary-guard.yml:27` and `contract3...yml:25`: add `staging` only if those advisory and PR-body checks should apply to promotion PRs. They run when a path matches, so on a promotion PR with many files they would fire; today they already fire on integration->master PRs. Optional.
3. Ruleset: a new `.github/rulesets/protect-staging.json` copied from `protect-integration.json` with `include: ["refs/heads/staging"]`, applied by an admin with `gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input .github/rulesets/protect-staging.json` (branch-protection.md:37-39 pattern). It also needs `tests/docs/test_branch_protection_rulesets.py` updated (it pins the file names and targets, lines 20-21, 153-165) and the table in `branch-protection.md`. The doc says to change JSON, page and test together (`branch-protection.md:209`).
4. Required status checks: none of the three rulesets has a `required_status_checks` rule. A merge is gated only by the review count. A `Tests` check on a staging PR would be advisory unless a ruleset adds that rule (not in the docs; adding one is a design choice, UNVERIFIED whether the free plan accepts it for this repo; the repo is public so rulesets work).
5. The release PR staging->release (whatever "release" is called) needs the same: its base branch in the `branches:` lists and, if it should be protected, its own ruleset. `protect-master` covers `refs/heads/master` only.
6. `.github/CODEOWNERS`: code-owner review applies to `.github/issue-watch-approvers/` and `CODEOWNERS` only; no new entry is needed for staging.
7. Which branch is "daily" in the brief: UNVERIFIED. The only daily-looking automation I found is the Coder monitor (06:00 UTC cron). IronClaude's default branch is `integration`.

### 3.3 What the 8 Dec brainstorm said (quoted from `/home/coder/workspaces/worktrees/IronClaude/release-branch-model-brainstorm/.dev/brainstorms/20261208-release-branch-model/`)

- Merge style (`enrichment/ironclaude-mechanics-facts.md:42`, quoting the older doc): "Never use `--squash`, `--rebase`, `--delete-branch`, `--admin` or `--auto`. A blocked merge is a stop, not a bypass." Recheck: the current `docs/developer-guide/release-procedure.md:102` still bans squash, rebase, `--delete-branch` and `--auto`, but now allows `--admin` for the release owner only when every pre-merge gate has passed and the missing review is the only blocker. So that quote is out of date on `--admin`.
- Merge commit, not fast-forward (`release-procedure.md:24,121`): a release PR is "merged as a merge commit". After the merge, pass only if `<merge-sha>^2` exists, `^3` does not, `^1` equals the recorded master tip, `^2` equals the reviewed head, and the two trees are equal. "A squash or rebase merge has no `^2`; `master` moving after Step 2 breaks the `^1` and tree checks."
- Head pin (`merged-requirements.md:144`): "`--match-head-commit` pins the head and not the base (INV-007). If `master` moved in between, `<M>` differs from `<H>` and the tested tree is not the merged tree, so retest on `<M>`."
- Freeze (`merged-requirements.md:154`): "Light row: the freeze notice plus the head pin (`--match-head-commit`) is the whole freeze, for at most one working day. Tagged release, full-tier release, or after the first failed hold: cut the bookmark `release/X.Y.Z` at `<H>` and open the release PR from it. Fixes always go to `integration`, never to the bookmark." Command: `git push origin <H>:refs/heads/release/X.Y.Z`; delete later with `git push origin --delete release/X.Y.Z`, never `--delete-branch` (a docs test bans it, `tests/docs/test_release_procedure.py:141-151`).
- Freeze limits (`merged-requirements.md:156`): "nobody has shown that a notice fails or holds (X-001)"; all 10 merges in 3 hours after PR 1229 came from one author account.
- Skip rule (`merged-requirements.md:132`): "if the sha pinned on Coder `main` already equals `<H>`, or `master` equals `integration`, stop".
- Left unproven there (`merged-requirements.md:608-617`): that a notice can hold `integration` (b); that a workspace owner can test a candidate without a Coder change, because "there is no ref parameter (F12)" (c). Their rule for the bump PR: "the bump PR waits for G2" (`:169-171`).
- I rechecked today: the three workflow `branches:` lists, ruleset ids and live merge settings above agree with that brainstorm. `git ls-remote --heads origin 'staging*' 'release/*' 'daily*'` printed nothing, so none of those branches exists yet.

## 4. `--match-head-commit`, `gh pr create`, PR 1248 and the merge pause

### 4.1 Flags (checked in `--help`, gh 2.103.0)

- `gh pr merge` has `--match-head-commit SHA` ("Commit SHA that the pull request head must match to allow merge"), `-m/--merge`, `-s`, `-r`, `--admin`, `--auto`, `--disable-auto`, `-t/--subject`, `-b/--body`, `-F/--body-file`, `-d/--delete-branch`. Its help also says that for a branch with a merge queue no strategy is needed; here there is no merge queue.
- `gh pr create` has `-B/--base`, `-H/--head`, `-t/--title`, `-b/--body`, `-F/--body-file`, `-d/--draft`, `-l/--label`, `-a/--assignee`, `--dry-run` (note: "May still push git changes"), `-R/--repo`. For daily->staging a skill needs: the staging branch to exist on origin, a head branch ref that holds the commit to promote, and then
  `gh pr create --repo IronbellyOrg/IronClaude --base staging --head <daily-or-bookmark-branch> --title "..." --body-file <file>`
  then `gh pr view <n> --repo IronbellyOrg/IronClaude --json headRefOid,reviewDecision,mergeStateStatus` and
  `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <headRefOid>`.
- "Promote a commit" has a limit: a PR head is a branch, not a bare sha. To promote an older commit than the daily branch tip, push a branch at that sha first (`git push origin <sha>:refs/heads/<name>`), as the 8 Dec bookmark idea does. Pushing to an unprotected new branch works today (no ruleset covers it).
- Before creating, the repo's own pre-PR checks apply (CLAUDE.md): `git remote get-url origin` is the fork, and the PR URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`. Repo CLAUDE.md says to open PRs with `/sc:pr-submit --monitor 3`; `release-procedure.md:85` says NOT to use it for a PR whose head is a protected branch such as `integration` (its fix loop pushes to the PR head).

### 4.2 Live example: PR 1248 (second promotion, 8 Dec), read today

`gh pr view 1248 --repo IronbellyOrg/IronClaude --json ...`:
- Title "release: merge integration into master (10 pull requests since 1229)"; base `master`, head `integration`; reviewed head `5a2327c3340080f3696a295447e7d7cbfb311e15`; merge commit `51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998`; merged 2026-12-08T18:13:58Z by `ironbelly`; opened 17:58:18Z (from the 8 Dec brainstorm, `merged-requirements.md:486`); no labels.
- Checks: Test on Python 3.10, Swarm imm and inv lanes, Lint/Plugin/Sync/Dependency, Doctor, Test Summary, all SUCCESS.
- `reviewDecision` today reads `REVIEW_REQUIRED`; the only review is `augmentcode` COMMENTED. It merged with no approval. At 18:04Z the live rule still required 0 approvals and the one-approval rule was seen at 19:14Z (`merged-requirements.md:599`), so it fits the old rule; admin bypass is not shown either way.
- Merge-back: PR 1250 "chore(release): sync master back into integration (after promotion 1248)", base `integration`, head `master`, merged 2026-12-08T18:30:16Z, merge commit `c63b69d86fe01c109c8f3c9af775aad262358bae`.
- Effect on Coder: live `Dockerfile.coder:289` on Coder `main` is now `ARG IRONCLAUDE_GIT_SHA=51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998` (read via `gh api repos/IronbellyOrg/Coder/contents/...`), equal to PR 1248's merge commit. Coder PR 601 "chore(deps): bump IronClaude pin to 51f0c9a" is MERGED at 2026-12-08T20:31:42Z, about 2h18m after the IronClaude merge.
- The doc step list for a promotion is `release-procedure.md:75-102`: open PR, record `<reviewed-head-sha>` and `<master-tip>`, `gh pr checks <n> --watch`, run gates on a detached checkout, check `allow_merge_commit` true and `reviewDecision` APPROVED, then `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <reviewed-head-sha>`. PR 1248 had no tag and no version bump.

### 4.3 The "pause merges briefly" mechanism: what exists

- Existing mechanism, in docs: only a human "freeze notice" plus the head pin. `release-procedure.md:85`: "A freeze notice on `integration` helps, but the head pin of the merge command is the guard." The head pin works like this: `--match-head-commit` makes GitHub refuse the merge if the PR head moved. If the PR head is the moving daily branch, any merge into it makes the promotion merge fail and the skill must restart. If the PR head is a bookmark branch cut at a fixed sha, new merges to the daily branch do not move the head, so no pause is needed (that is the brainstorm's bookmark option).
- No merge queue (free plan, no rule). No auto-merge (`allow_auto_merge` false). No label or workflow that blocks merges: the repo labels are the 10 listed in 1.1 and none is a freeze label; no workflow reads one. `grep -rn -i freeze .github docs/developer-guide` finds the sentence at `release-procedure.md:85` and a generic Code Freeze table in `git-standards-protocols.md:344,349` (a Beta-branch policy, not a mechanism).
- Ruleset toggle: the only documented toggle is break glass, `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> -f enforcement=disabled` then `=active` (`branch-protection.md:59-61`). That REMOVES protection, so it is the opposite of a pause and must not be used as one. Using a temporary extra ruleset (for example one that blocks updates to the daily branch) as a pause: not documented, not tried, UNVERIFIED, and it would also stop the admin's own pushes unless the bypass actor is set.
- Conclusion: there is no mechanical merge pause today. The one guard the docs rely on is the head pin, plus a bookmark branch if wanted (the bookmark is a proposal in the 8 Dec brainstorm, not yet current practice).

## 5. Coder pin: what exists and what a staging-pinned template would touch

### 5.1 Where I read it

- The Coder repo is cloned at `/home/coder/workspaces/Coder` (origin `https://github.com/IronbellyOrg/Coder.git`). Its checked-out `HEAD` is stale (`2adaa6a0`, 28 Oct, "behind 300", with unrelated uncommitted files), so I did NOT read the working tree. I read only the remote-tracking ref with `git show origin/main:<path>` and `git grep ... origin/main` (read-only). `origin/main` was `dbc27f9a` (2026-12-09 17:37 -06:00, "Merge pull request #589"); `git fetch --dry-run` listed only one unrelated branch as changed, so that ref was current when read. Nothing was fetched, checked out or edited.
- Cross-check: the live GitHub API gave the same pin line (section 4.2).

### 5.2 The pin and the monitor (facts)

- Pin line: `templates/VSCode-AIDev02/image/Dockerfile.coder:289` is `ARG IRONCLAUDE_GIT_SHA=51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998`, followed by `ENV IRONCLAUDE_GIT_SHA=${IRONCLAUDE_GIT_SHA}` (:290). Line 285 says "ARG IRONCLAUDE_GIT_SHA is the sole pin authority: never write a concrete SHA elsewhere in this file". The install RUN (:299-322) checks the value is lowercase hex and 40 long, installs `git+https://github.com/IronbellyOrg/IronClaude.git@${IRONCLAUDE_GIT_SHA}` and fails if the provenance artifact `git_sha` differs from the ARG.
- No build argument overrides it: `templates/VSCode-AIDev02/main.tf:110-121` builds from `context = image/`, `dockerfile = "Dockerfile.coder"`. My grep of the `.tf` files for `build_args` and IRONCLAUDE found nothing. Not checked: a `build_arg` (singular) key. So the pin changes only by editing the ARG line.
- Daily monitor: `.github/workflows/ironclaude-upstream-monitor.yml`. Cron `0 6 * * *` plus `workflow_dispatch` (lines 9-13; the dispatch has no inputs). It reads `gh api repos/IronbellyOrg/IronClaude/commits/master --jq .sha` (line 41), compares with the pin (:80), makes branch `auto/ironclaude-bump-<sha7>`, runs `sed -i "s|^ARG IRONCLAUDE_GIT_SHA=.*|ARG IRONCLAUDE_GIT_SHA=${UPSTREAM_SHA}|" templates/VSCode-AIDev02/image/Dockerfile.coder` (:131), also rewrites the codegraph block in `workspace_defaults/CLAUDE.md`, runs an install-boundary proof, then opens a ready PR if the proof passes or a DRAFT with label `needs-build-proof` if it fails (comments at :104, from the 8 Dec facts file). It never merges. Bump PR 601 (merged 2026-12-08T20:31:42Z) is the latest example.
- The sed and read expressions are copied verbatim into `.github/contract-tests/fixtures/ironclaude-provenance-fixture.sh:15-18` and checked by `test-48-ironclaude-provenance.sh`, which allows exactly one concrete IronClaude sha in the Dockerfile (the ARG line) and fails on any other 16+ hex run near an IronClaude mention (:176-200). `test-74` and `test-75` also touch the block sync.
- Renovate also follows the pin: `.github/upstream-monitor/renovate-global.json5:100-110` has a regex manager for the exact path `^templates/VSCode-AIDev02/image/Dockerfile\.coder$` with `currentValueTemplate: 'master'`.
- Rollback text (`docs/operations/upstream-monitor.md:86-92`): fast = `coder templates versions promote --template=VSCode-AIDev02 --template-version=<previous>` then `coder update`; durable = revert the bump merge.
- How the template reaches users: `.github/workflows/coder-template-main.yml` (push to `main`, paths `templates/**`). VSCode-AIDev02 is released only by promoting a candidate that an in-session proof passed for the merged tree, and only from `refs/heads/main` (`coder-ci-push.yml:47-98`, ref check :68, promote :88). The plain push path skips it: `coder-ci-push.yml:123-124` "VSCode-AIDev02 is released by promotion; skipping push". Every other template name goes to `coder templates push "$TEMPLATE_NAME" --directory "$TEMPLATE_FULL_PATH" -y` (:150), that is pushed straight after merge with no proof. The PR path sends non-AIDev02 templates to a separate validation set (`coder-template-main.yml:142-158`).
- Templates on `origin/main`: `templates/VSCode-AIDev01` and `templates/VSCode-AIDev02` only. `templates/VSCode-AIDev02` has 99 tracked files (`git ls-tree -r --name-only origin/main templates/VSCode-AIDev02 | wc -l`).
- Hardcoded template name: `git grep -c VSCode-AIDev02 origin/main -- .github templates/VSCode-AIDev02/*.tf scripts install` shows hits in about 40 files. Biggest: `.github/upstream-monitor/releases.json` (34), `expected.txt` (32), `test-50` and `test-51` (23 each), `coder-template-main.yml` (20), `coder-ci-validate.yml` (19), `test-49` (18), `test-52` (17), `coder-ci-orca-proof.yml` (16), `coder-ci-push.yml` (15), `coder-ci-aidev02-contract.yml` (14). Docs were not counted.
- Earlier brainstorm facts agree (`enrichment/coder-repo-facts.md`): the monitor workflow has no `inputs:` (:20); the Coder repo returns 403 "Upgrade to GitHub Pro or make this repository public" for branch protection and rulesets (:421), so it cannot require a check; "the monitor reads `master` HEAD, not the tested sha" (`merged-requirements.md:179`); "there is no ref parameter (F12)" to test a candidate without a Coder change (`:612`).

### 5.3 How a second template pinned to a staging commit differs

The existing template follows IronClaude `master` through a bot PR after each promotion. A staging template follows a staging commit, so something must set the pin to the staging sha, and the template needs its own name so users can pick it. Everything else (image build, proof, promotion) is built around the one name `VSCode-AIDev02`.

### 5.4 Separate item: files a Coder-repo change would touch (planning list, nothing changed)

1. New template folder, for example `templates/VSCode-AIDev02-Staging/` (name is a design choice, UNVERIFIED), a copy of the 99 files of `templates/VSCode-AIDev02/`. Its `image/Dockerfile.coder:289` ARG is the staging sha. A copy is needed because the pin is a source line and no build argument exists. Whether Terraform in a pushed template can share one `image/` folder with another template: UNVERIFIED (a template push uploads one directory).
2. `.github/workflows/coder-template-main.yml` and `.github/workflows/coder-ci-push.yml`: non-AIDev02 templates get `coder templates push ... -y` on merge to `main` with no proof; the AIDev02 name is hardcoded for promotion, proof and tree checks (about 20 and 15 places). Decide whether the staging template is pushed that way or goes through the proof path.
3. `.github/workflows/ironclaude-upstream-monitor.yml:41,131` and its proof and seed-block steps read `master` and edit only the AIDev02 Dockerfile. For staging: a new workflow (or a `workflow_dispatch` input, none exists today) that sets the ARG to a given staging sha, or a manual edit PR per promotion.
4. `.github/contract-tests/test-48-ironclaude-provenance.sh` and `fixtures/ironclaude-provenance-fixture.sh`: the Dockerfile path is hardcoded, so a second Dockerfile with its own ARG is not covered; `test-74` and `test-75` (block sync) need the same decision.
5. `.github/upstream-monitor/renovate-global.json5:105`: the pattern is one exact path, so the new Dockerfile is not followed. That is probably right, since staging must not track master. `.github/upstream-monitor/releases.json` and `expected.txt` (34 and 32 name hits): their role was not read, UNVERIFIED.
6. `.github/coder-automation-routes.yaml` (7 name hits; lists each workflow with its trigger and image boundary, around lines 95 and 184-193) and its inventory test; `.github/CODEOWNERS` (4 hits, paths under the AIDev02 `aienv.d` and `bin`); `.github/workflows/ironclaude-pipx-probe.yml:95` reads the pin from the AIDev02 Dockerfile.
7. Docs: `docs/operations/aidev02-operator.md` (pin rule at 2195-2212 names the AIDev02 path), `docs/operations/upstream-monitor.md` (rollback names the template), `templates/VSCode-AIDev02/image/aienv.d/CHANGELOG.md` if the image changes.
8. UNVERIFIED: whether the Coder server lets non-admins create workspaces from a second template; how the image name `coder-aidev02-<owner>-<workspace>-img:sha-<hash>` (`main.tf:111`) behaves with two templates on one host (the tag carries an input hash, so a clash looks unlikely); whether a person can create a workspace from an inactive template version without a new template (left open in the 8 Dec brainstorm, `merged-requirements.md:612`).

## 6. Things I did not do or could not check

- No mutation of any kind: no `gh issue create`, no POST, no GraphQL mutation (introspection and `__type` queries only), no commit, push or edit outside this file. The one temp file I made under `/tmp` held a text fix to this file and was deleted.
- Not read: the issue watcher code, `releases.json` and `expected.txt` roles, `coder-ci-detect.yml`, Coder `main.tf` outside lines 108-125, `docs/developer-guide/branch-protection-multi-repo.md`.
- Not tested live: that `addSubIssue` or `gh issue create --parent` succeeds (read-only brief); only that the schema and CLI flags exist.
