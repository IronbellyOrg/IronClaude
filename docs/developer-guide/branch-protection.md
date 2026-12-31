# Branch Protection

`master`, `integration` and the `v*` release tags of `IronbellyOrg/IronClaude` are protected by three GitHub repository rulesets. The rulesets are kept as JSON in `.github/rulesets/`; this page says what they do, how to apply and check them, and how to break glass.

The branch roles (development, staging and release) are named in one place, [`.github/branch-roles.conf`](../../.github/branch-roles.conf); to read one, run `git config -f .github/branch-roles.conf --get roles.<role>`. Renaming a branch starts there (see "Rename a branch role" below).

To put the same rulesets on another repo of an organization, see [Branch Protection for Other Repos](branch-protection-multi-repo.md).

## What is protected

| Ruleset | File | Target | Rules |
|---|---|---|---|
| `protect-master` | `.github/rulesets/protect-master.json` | `refs/heads/master` | `deletion`, `non_fast_forward`, `pull_request` (1 approving review; code-owner review required; a push dismisses earlier approvals) |
| `protect-integration` | `.github/rulesets/protect-integration.json` | `refs/heads/integration` | the same three rules, plus `required_status_checks` for the `Evidence guard` check (see "The required check on the development branch") |
| `protect-staging` | `.github/rulesets/protect-staging.json` | `refs/heads/<name>`, where `<name>` is the staging value of the roles file | the three rules of `protect-master`; the file is applied by an admin when the staging branch is created, so it is not one of the three live rulesets until then |
| `protect-release-tags` | `.github/rulesets/protect-release-tags.json` | `refs/tags/v*` | `deletion`, `non_fast_forward`, `update` |

- Nobody can push straight to `master` or `integration`, force push over them or delete them. Every change arrives through a pull request, which needs one approving review before a person or an automation may merge it (issue 900 raised this from zero approvals).
- The issue watcher reads each project's approvers list from `.github/issue-watch-approvers/<project>.txt` on `integration`. `.github/CODEOWNERS` names `@ironbelly` as the code owner of that folder and of `CODEOWNERS` itself, and the two branch rulesets set `require_code_owner_review` to true, so a pull request that changes a list or `CODEOWNERS` is meant to need the code owner's review. The scratch test of 2026-12-04 saw such a pull request blocked, but it could not tell the code-owner requirement from the count of 1, because a pull request that changed another path was blocked in the same way, and count 0 with the code-owner requirement blocked nothing. The same holds on the live rulesets (test of 2026-12-08, disposable pull request 1253, never merged): a pull request that changed one comment line of a list was `BLOCKED` with `REVIEW_REQUIRED`, and the code owner was not asked for a review because the code owner is the pull request's author, so that test did not separate the two rules either. A pull request that changes any other path needs one approving review from a person with write access. The author of a pull request cannot approve it, so a change by a single person needs a second reviewer or the admin bypass below. Both rulesets also set `dismiss_stale_reviews_on_push` to true: a push to a pull request voids the approvals it already has, so a list cannot be approved as one change and edited afterwards (a collaborator who adds their own account id after the review needs a new approval). `require_last_push_approval` stays false: it would make the last pusher unable to approve their own push, which the owner's open form decision has not taken up.
- Merging `master` into `integration` is a pull request too, and it needs one approving review or the admin bypass like any other.
- Release tags can be created (`git push origin vX.Y.Z` still works) but never deleted, rewritten (`non_fast_forward`) or moved to another commit, forward or backward (`update`). There is deliberately no creation rule. The admin cannot bypass these rules either: the tag ruleset has no bypass actor.
- `protect-master` names `refs/heads/master` explicitly. Do not use `~DEFAULT_BRANCH`: the default branch is `integration`, so the token would protect the wrong branch.
- The two branch rulesets have one bypass actor: the Repository admin role (`actor_id` 5) in `pull_request` mode. It lets an admin merge a pull request that is blocked by a rule, and a direct push stays refused. Anything that runs under the admin login can use it, so a person uses it and records it (see Break glass). The admin bypass also skips the code-owner review, so the protection of the approvers lists holds against every account except an admin; a test of 2026-12-04 on a public scratch repository (issue 900, plan Task 1) showed an admin merging a list change and a CODEOWNERS change with `gh pr merge --admin` and no review at all. The tag ruleset has no bypass.

## The required check on the development branch

A pull request into `integration` needs a successful `Evidence guard` check from GitHub Actions before a normal merge. `Evidence guard` is the job in `.github/workflows/test.yml` that refuses oversized evidence files. A missing, pending, failed or cancelled result blocks the merge. The check is not strict: the head does not need to be up to date with the base. An admin can still bypass the rules through a pull request, and the bypass covers this check too, so read `gh pr checks <n> --repo IronbellyOrg/IronClaude` before using it.

The staging and release branches do not require the check yet: their copies of `.github/workflows/test.yml` have no such job. They follow once a release has carried the job there.

**Why every pull request into `integration` gets a result.** `Tests` runs on `pull_request` with no path or type filter, and the job has no `if` and no `needs`, so nothing skips it (`tests/evidence/test_ci_evidence_guard.py` pins this). A merge-back from the release branch gets the job from the merge of its head into `integration`, and its check step exits 0 for a protected branch of this repository. A pull request from a fork runs the same job with read-only access and no secret, and its commits are checked. No merge-back or fork pull request had run the job when the rule was written, so look at the first one.

**When no result appears.**

| Cause | Way out |
|---|---|
| The pull request has a merge conflict, so GitHub starts no run | Resolve the conflict |
| The head commit message holds `[skip ci]` | Push a commit without it |
| The base was changed to `integration` from a branch that `Tests` does not list; that edit starts no run | Push a commit, or close and reopen |
| The run waits for approval (a fork contributor, or a pull request opened by a workflow with `GITHUB_TOKEN`) | A person with write access approves the run |
| The last run started before the job existed | Push a commit, or close and reopen; a re-run reuses the old merge commit |

**A cancelled or failed run.** The workflow has no `concurrency` group, so a newer run does not cancel an older one. Within 30 days, run it again with `gh run rerun <run-id> --failed --repo IronbellyOrg/IronClaude` (leave out `--failed` to run every job again, which also covers a cancelled one). After that, push a commit or close and reopen. The admin bypass is the last way.

**Limit.** The workflow and the check code come from the pull request's own merge commit, so a pull request can change its own check. Review is what stops that.

**Apply it (repository admin, after the change is on `integration`).** The coordinator does this. First:

- Apply only after one successful `Evidence guard` from GitHub Actions (app id 15368) has been seen on a pull request into `integration`: `gh api repos/IronbellyOrg/IronClaude/commits/<head-sha>/check-runs --jq '.check_runs[] | select(.name == "Evidence guard") | [.app.id, .conclusion]'`.
- List the open pull requests with no result, which the rule will hold until they get a new run: `gh pr list --repo IronbellyOrg/IronClaude --base integration --limit 200 --json number,statusCheckRollup --jq '.[] | select([.statusCheckRollup[] | select(.name == "Evidence guard")] | length == 0) | .number'`.

Then, from a checkout of `integration` that holds the change, send the file and read it back:

```bash
gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/28081844 --input .github/rulesets/protect-integration.json
gh api repos/IronbellyOrg/IronClaude/rules/branches/integration --jq '.[].type'
gh api repos/IronbellyOrg/IronClaude/rulesets/28081844 --jq '{enforcement, bypass_actors, checks: [.rules[] | select(.type == "required_status_checks") | .parameters]}'
```

The second command prints `deletion`, `non_fast_forward`, `pull_request` and `required_status_checks`. The third shows `active`, the admin bypass and one check, `Evidence guard` with `integration_id` 15368, not strict. To undo, send the file again without that rule:

```bash
jq 'del(.rules[] | select(.type == "required_status_checks"))' .github/rulesets/protect-integration.json | gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/28081844 --input -
```

## Apply (repository admin only)

Before applying, confirm that no webhook, deploy key or GitHub App pushes to `master` or `integration`:

```bash
gh api repos/IronbellyOrg/IronClaude/hooks --jq 'length'
gh api repos/IronbellyOrg/IronClaude/keys --jq 'length'
gh api --paginate orgs/IronbellyOrg/installations --jq '.installations[] | [.app_slug, .permissions.contents] | @tsv'
```

Both counts should be `0`. The third command lists the GitHub Apps installed on the organization with their `contents` permission: an app with `write` can push, and once the rulesets are on it must use pull requests, because only the admin role can bypass them; its pull request also needs one approving review. Review each `write` app before applying. (The list shows installed apps, not which repositories they can reach.)

Apply in this order (tags first, then `integration`, then `master`):

```bash
gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input .github/rulesets/protect-release-tags.json
gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input .github/rulesets/protect-integration.json
gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input .github/rulesets/protect-master.json
```

Each call prints the new ruleset with its `id`. Comment the three ids and the date on the tracking issue (702).

## Check

```bash
gh api repos/IronbellyOrg/IronClaude/rulesets --jq '.[] | [.id, .name, .enforcement] | @tsv'
gh api repos/IronbellyOrg/IronClaude/rules/branches/master --jq '.[].type'
gh api repos/IronbellyOrg/IronClaude/rules/branches/integration --jq '.[].type'
```

The two branch checks must each print `deletion`, `non_fast_forward` and `pull_request`, and the `integration` one also prints `required_status_checks`. Do not test a ruleset by pushing to, force pushing or deleting a real `master`, `integration` or release tag. To see a refusal, create a scratch ruleset on a throwaway branch name (for example `refs/heads/zz-ruleset-selftest`) with the same rules and push to that branch; delete the ruleset and the branch afterwards.

## Break glass

Use only when an emergency needs a direct push. The admin does all of it:

```bash
gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> -f enforcement=disabled
# push the fix
gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> -f enforcement=active
```

Then comment on the tracking issue (or an incident issue) with who, when and why. Do not rely on a ruleset audit log: whether the Free plan keeps one is not verified, so the comment is the record. The same comment is required each time the admin bypass is used to merge a pull request.

To roll a ruleset back completely: `gh api --method DELETE repos/IronbellyOrg/IronClaude/rulesets/<id>`. Re-apply it from the JSON file.

## Rename a branch role

The roles file `.github/branch-roles.conf` names the development, staging and release branches. Old and new names can coexist, because the workflow lists and the safety lists only have to cover every name, so the steps below have no two-phase wait.

1. Open a pull request into the development branch that edits the roles file; adds the new ruleset file `.github/rulesets/protect-<new name>.json` (the body `render_branch` in `scripts/apply_org_rulesets.py` produces for the new name; a new development branch file also needs the `required_status_checks` rule, which `render_branch` does not produce); adds the new name to every `branches:` list of `test.yml`, `boundary-guard.yml` and `contract3-generator-constraint-lint.yml`; appends the new name to every line tagged `identity-floor`; raises the version stamp of both launch-level hooks; and re-pins the pre-push hook's sha256 in `tests/cli/test_install_hooks.py`. The tests in `tests/identity/` fail and name the file and the value when a role value is missing from a ruleset file, a workflow list or a tagged line.
2. A person renames the remote branch by hand. Whether GitHub retargets open pull requests is not verified.
3. A person applies the new ruleset and removes the old one by hand, because `scripts/apply_org_rulesets.py` never edits or deletes a ruleset. The default branch is a GitHub setting and is not held in the repo. Then run the commands under "Check" above for the new name.
4. Run `superclaude install`, so `~/.claude/hooks` gets the new safety lists.
5. Each branch holds its own copy of the roles file, so the rename reaches the staging and release branches through the normal promotions, and each branch's tests pass on its own copy.
6. A later cleanup pull request drops the old names from the lists.

These steps do not reach typed branch names that still sit in installed text (command and skill files, the worker brief, reflect's default base, the project instructions). That work is the section "Slice 2: stop typing names in installed text and two code defaults" of the branch identity design (`.dev/designs/20261210-identity-file/design.md` on the branch `clayphi/release-identity-file`, which issue 1268 links). It is tracked in issue 1392 (use branch roles instead of typed branch names in installed text and reflect's default base), so a rename should wait for it or include it.

## Set up the staging branch

This is the owner's run sheet for creating the staging branch and proving it behaves like the development and release branches. Nothing in the repository runs it: a person with the right access does each step, and the agent only runs the read-only steps and the proof pull request. Role words are used throughout; read the real names with `git config -f .github/branch-roles.conf --get roles.<role>`.

Preconditions: the slices that add the roles file, the staging ruleset file `.github/rulesets/protect-<staging value>.json`, the workflow branch lists, the safety lists and `scripts/staging_parity.py` are merged into the development branch by a person, and `superclaude install` has run on the machine that runs the agents.

| Step | What | Who | Needs admin rights |
|---|---|---|---|
| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 12 (version 12 adds the refusals of issue 2069; version 11 applies the subcommand tables behind a listed wrapper option that takes a value, issue 1775; version 10 refuses a command it cannot check in time; version 9 limits the login commands to the status check; version 8 narrowed two text gaps of the guard, both issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and `~/.claude/hooks/launch-level-pre-push.sh` reads version 6 | agent, read-only | no |
| R1 | Create the staging branch from the development tip (commands below) and keep the printed sha | a person in their own shell (a launched agent session cannot do it); any account with push access | no |
| R2 | Apply the staging ruleset and read it back (commands below) | the owner | yes (creating a ruleset) |
| R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account), then close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request: a frozen run cannot ask a bot to review again, and the same pull request is never run twice. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open | the owner, only if needed | only the vendor settings, and those need the app owner |
| R4 | Sign the GitHub CLI in as the owner's admin account (not the `maintain` account, whose role no scope can raise) and add the read scopes (`read:project` is for the `project-automations` item, which reads the organization project): `gh auth login -h github.com`, then `gh auth refresh -h github.com -s admin:org -s admin:repo_hook -s read:project` | the owner | yes (an admin login) |
| R5 | As that admin account, on the machine that runs the agents, run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every item except `review-bots` and `ci-checks` must print `PASS`. Also run the two local checks below. This step cannot pass while only the development branch requires the `Evidence guard` check (see under the table) | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |
| R6 | Run the proof pull request (next section). Then, as the same admin account, on the machine that runs the agents, `uv run python scripts/staging_parity.py --cut-from <sha> --pr <N>` must print `PARITY_OK items=21`. This step cannot pass while only the development branch requires the `Evidence guard` check (see under the table) | the agent for the pull request, the owner for the parity run | the parity run: yes |
| R7 | Close the proof pull request, delete its branch, remove its project item, and paste the final parity output into the tracking issue | the agent (the owner if the guard refuses) | no |
| R8 | Take the scopes R4 added back off the CLI: `gh auth refresh -h github.com -r admin:org -r admin:repo_hook -r read:project` (leave `read:project` out if the login already had it before R4), and sign in as the `maintain` account again | the owner | yes (the admin login) |

The work is not finished until R6 prints `PARITY_OK items=21`, the evidence P1 to P8 below is recorded and R8 is done. The steps that need admin rights are R2, R4, R5, the parity run in R6, and R8.

While only the development branch requires the `Evidence guard` check, R5 and R6 cannot pass: `scripts/staging_parity.py` prints `FAIL` for its `ruleset-rules` item while the three branches' rules differ, and for its `required-checks` item whenever any of them requires a status check.

**R1 and R2, exact commands.** Run from a clean checkout of the development tip, in the repository root:

```bash
git fetch origin
dev=$(git config -f .github/branch-roles.conf --get roles.development)
stg=$(git config -f .github/branch-roles.conf --get roles.staging)
# R1: create the staging branch from the development tip, and keep the sha for R5 and R6
sha=$(git rev-parse "origin/$dev"); echo "cut from: $sha"
gh api --method POST repos/IronbellyOrg/IronClaude/git/refs -f ref="refs/heads/$stg" -f sha="$sha"
# R2: apply its ruleset, then read it back (expect: deletion, non_fast_forward, pull_request)
gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input ".github/rulesets/protect-$stg.json"
gh api "repos/IronbellyOrg/IronClaude/rules/branches/$stg" --jq '.[].type'
```

To roll back: `gh api --method DELETE repos/IronbellyOrg/IronClaude/rulesets/<id>`, and, if nothing was built on the branch, `gh api --method DELETE repos/IronbellyOrg/IronClaude/git/refs/heads/$stg`.

**The parity script.** `scripts/staging_parity.py` only reads GitHub; it refuses any call that carries a method, field or input flag. It prints one line per item (21 in all): `PASS`, `FAIL`, `NEEDS-ADMIN` (the endpoint answered 403, or showed `null` where an admin would see data) or `NEEDS-PR` (the item needs `--pr`). The last line is `PARITY_OK items=21` with exit 0 only when every item is `PASS`; otherwise it is `PARITY_FAIL fail=<a> needs_admin=<b> needs_pr=<c>` with exit 1. A `NEEDS-ADMIN` is never a pass. The `installed-hooks` item reads the hooks of the machine that runs the script (default folder `~/.claude/hooks`, another folder through `--hooks-dir`), so run the script on the machine that runs the agents. The `installed-apps` item lists every organization app with `contents: write` that is not one of the four expected ones, including an app installed only on other repositories (the read cannot tell which repositories an installation reaches), so a `FAIL` there is a list for the owner to review by hand, as under "Apply" above. `--cut-from <sha>` compares the staging branch with the fixed sha R1 printed, so a merge into the development branch during the run cannot make it fail; without it the staging tip and file-equality checks are reduced to "the files exist on the staging branch". `--pr <N>` is the proof pull request and enables `review-bots` and `ci-checks`.

**Two local checks for R5** (they read this machine, not GitHub):

```bash
orca repo list --json                       # the repository record holds no field that names a branch
grep -n -i branch .pre-commit-config.yaml   # no hit
```

### The proof: a throwaway pull request into the staging branch

First push the head branch (the cut described below): `gh pr create --head` pushes nothing, and the skill expects a published branch. Then open and watch the pull request with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`. `--frozen-head` is there because at level 3 the skill applies, commits and pushes a fix with no operator step; the flag caps the run at level 1 and the proof head never changes. `--timeout` (default 600 seconds, raised here to 1800 to match the frozen command of the release script, `src/superclaude/skills/sc-release-protocol/scripts/release.sh`) does not lengthen the 300 second silence window after which a quiet review bot counts as absent (`src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md`). A frozen proof does not exercise the level 3 draft path (at level 3 the skill opens the pull request as a draft and holds it, as the `--merge-guard` row of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` says), which is the path fix pull requests into the staging branch take; a second proof that tests it is the owner's choice. The body must hold the exact heading line `## Generator-Constraint Considered` followed by one sentence (for example "Proof pull request only: the comment line changes no behaviour"), because the proof commit touches a gate file and the Contract workflow fails a body without that heading; a red Contract check from a missing heading is a defect of the proof, not a result. Cut the head branch from the staging tip with one trivial commit: append the comment line `# staging-setup proof, do not merge` to `src/superclaude/cli/swarm/merge.py` (it matches the Boundary Guards path filter) and to `src/superclaude/cli/pipeline/gates.py` (it matches the Contract workflow's `**/gates.py` filter). The pull request cannot merge without a code-owner approval or the admin bypass; nobody gives or uses either, and the agent never merges.

The proof passes only when all of this is observed and recorded:

| # | Evidence | How it is read |
|---|---|---|
| P1 | The pull request's base is the staging branch | `gh pr view <N> --repo IronbellyOrg/IronClaude --json baseRefName` |
| P2 | CI runs: the workflow `Tests` ran on the pull request, and the script compares the job names of the `Tests` workflow for equality with those of the latest merged pull request into the development branch, an empty set on either head being a failure (today: Plan the shards, one job "Test shard N of K" for every shard (K is `shards` in `tests/ci_support/lanes.yaml`), Test Summary, SuperClaude Doctor Check, Swarm imm acceptance lane, Swarm inv acceptance lane, Test on Python 3.10 (the gate job), Evidence guard, and "Lint, Plugin, Sync and Dependency Checks"; a change of K between the two heads changes the shard names and fails the equality, so a new K is merged into the development branch before the next staging proof is cut) | `gh api "repos/IronbellyOrg/IronClaude/actions/runs?head_sha=<sha>" --jq '.workflow_runs[] \| select(.name=="Tests" and .event=="pull_request" and .head_branch=="<head branch>") \| {id, prs: [.pull_requests[].number]}'`, then `gh api repos/IronbellyOrg/IronClaude/actions/runs/<run id>/jobs --jq '[.jobs[].name] \| sort'` (the two reads the script makes for each head; only the run that the pull request started counts: its `prs` holds this pull request's number, and is empty only on the run of the merged reference pull request (GitHub lists none once a pull request is merged), because `Tests` also starts by hand and another branch or pull request can sit on the same commit, and a manual run or another pull request's run proves nothing about this pull request; a `check-runs` read lists every check of the commit and cannot tell which belong to `Tests`) |
| P3 | The two path-filtered workflows ran (Boundary Guards, Contract) | `gh api "repos/IronbellyOrg/IronClaude/actions/runs?head_sha=<sha>" --jq '[.workflow_runs[].name]'` (the first read of P2, which lists the workflow names that ran); once `.github/workflows/ci-trial.yml` is on the staging branch the owner also starts `gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <the proof head branch>` and "CI trial" must show in the run list of the proof head, because a manual-only workflow never runs on a pull request head by itself and the `ci-checks` item fails with "workflows with no run" without it |
| P4 | `augmentcode[bot]` reviewed or commented | the `/sc:pr-submit` return contract shows `reviewers.augment` as `present`, and `gh api repos/IronbellyOrg/IronClaude/pulls/<N>/reviews` |
| P5 | `chatgpt-codex-connector[bot]` reviewed or commented | the contract shows `reviewers.codex` as `present`, same read |
| P6 | The apps with check suites include `github-actions` and `augmentcode`; `claude` and `ironbelly-upstream-monitor` are compared with the same read on the latest two merged pull requests into the development branch, and one that is absent from those too is not required | `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-suites --jq '[.check_suites[].app.slug] \| sort'` |
| P7 | The pull request landed on organization project 2 | `gh project item-list 2 --owner IronbellyOrg --limit 500 --format json` lists it |
| P8 | A `Tests` run exists on the staging branch itself (the push trigger when the branch was created). If none exists, the owner starts one with `gh workflow run Tests --repo IronbellyOrg/IronClaude --ref <the staging value>` and it must finish green | `gh run list --repo IronbellyOrg/IronClaude --branch <the staging value> --workflow Tests --limit 1` |

When P1 to P8 hold, stop the monitor and clean up: close the pull request without merging and delete its branch (`gh pr close <N> --repo IronbellyOrg/IronClaude --delete-branch --comment "proof only"`; if the guard refuses that in a governed session, the owner runs the same line), remove the project item (`gh project item-delete 2 --owner IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.

## Other IronbellyOrg repos

Six more public IronbellyOrg repositories get the same kind of protection for their `main` branch. The files are kept in `.github/rulesets/other-repos/`; the release-tag ruleset is the existing `.github/rulesets/protect-release-tags.json`. Nothing here is applied from this page without the audit and the gates below: each repo gets its rulesets only after its own 90-day check of direct pushes. The dated audit results are not kept here; they live in the audit records and the pull request that added this section.

| File | Role | Rules |
|---|---|---|
| `.github/rulesets/other-repos/protect-main.json` | full | `deletion`, `non_fast_forward`, `pull_request` (1 approving review; code-owner review required; a push dismisses earlier approvals) on `refs/heads/main`. It is derived from `protect-master.json`, so it changed with it (issue 900); the code-owner part has an effect only in a repo that has a CODEOWNERS file |
| `.github/rulesets/other-repos/protect-main-mirror.json` | mirror | `deletion`, `non_fast_forward` on `refs/heads/main`; no pull request is required, so a fork can still fast-forward from its parent |
| `.github/rulesets/other-repos/protect-aidev02.json` | full, one branch | the full role on `refs/heads/aidev02`; this file exists only on Clay's written yes for `aidev02` |

Both `main` files keep the one bypass actor of the IronClaude rulesets (the Repository admin role in `pull_request` mode). Whether the API accepts that bypass actor on the mirror, which has no `pull_request` rule, is UNVERIFIED; the self-test below answers it before anything real is created.

### Targets

| Repo | Applier | Branch role | Tag ruleset | Excluded branches | Owner |
|---|---|---|---|---|---|
| CPA-Manager-Plus | Clay | a fork: `protect-main-mirror.json` when the fork test gives 0 and Clay's written acceptance is quoted, `protect-main.json` when it gives more | applied only if the producer search clears it | `dev`, `release/v*` | Clay; standing rule: switch to `protect-main.json` when `ahead_by` is above 0 |
| IronOrca | Clay | a fork: the same role rule as above; `aidev02` is protected only on Clay's written yes (`.github/rulesets/other-repos/protect-aidev02.json`) | applied only if the producer search clears it | `dev`, `release/v*` | Clay; standing rule: switch to `protect-main.json` when `ahead_by` is above 0 |
| coder_orca | Clay | `protect-main.json` | skipped | none | Clay |
| IronHands-CLI | Ryan | a fork: the same role rule as the other forks | in Ryan's handoff, conditional | none | Ryan; standing rule: switch to `protect-main.json` when `ahead_by` is above 0 |
| irondots | Ryan | `protect-main.json` | in Ryan's handoff, conditional | `dot/*` | Ryan |
| ironops-marketplace | Ryan | `protect-main.json` | in Ryan's handoff, conditional | none | Ryan |

The applier writes to a repo only when the repo's audit record is `CLEAR` and every gate in the gate ledger passes. Repos where Clay has only read access (IronHands-CLI, irondots, ironops-marketplace) are never written to by Clay: the applier there is Ryan.

### Variables

Every command below uses these variables and never a repo name:

```bash
REPO=<repo name, for example CPA-Manager-Plus>
BRANCH=main
PARENT_OWNER=<owner of the parent repo, forks only>
ID=<ruleset id printed by the create call>
END=$(date -u +%Y-%m-%dT%H:%M:%SZ)
START=$(date -u -d "$END - 90 days" +%Y-%m-%dT%H:%M:%SZ)
```

### Role of a fork's main

A fork's `main` receives fast-forwards from its parent, which a `pull_request` rule would block. Print how far the fork is ahead of the parent:

```bash
gh api repos/IronbellyOrg/$REPO --jq .parent.full_name
gh api "repos/IronbellyOrg/$REPO/compare/$PARENT_OWNER:main...main" --jq '[.ahead_by, .behind_by] | @tsv'
```

If `ahead_by` is 0 the fork carries no work of its own and the mirror role fits, but only with Clay's written acceptance of the mirror's direct-push exposure. If `ahead_by` is above 0 the fork holds its own commits and gets the full role. Whether the Sync fork button is refused under a `pull_request` rule is UNVERIFIED.

### Before applying

```bash
gh api user --jq .login
gh api repos/IronbellyOrg/$REPO --jq '[.permissions.admin, .default_branch, .archived, .private] | @tsv'
gh api repos/IronbellyOrg/$REPO/hooks --jq length
gh api repos/IronbellyOrg/$REPO/keys --jq length
gh api repos/IronbellyOrg/$REPO/branches/main/protection
gh api repos/IronbellyOrg/$REPO/rulesets --jq '.[] | [.id, .name, .enforcement] | @tsv'
gh api --paginate orgs/IronbellyOrg/installations --jq '.installations[] | [.app_slug, .permissions.contents] | @tsv'
```

Expect the admin value `true`, default branch `main`, not archived and public; both counts `0`; the `branches/main/protection` call answering 404; and an empty ruleset list (an existing ruleset stops the repo, nothing pre-existing is updated or deleted). The installations command needs the `admin:org` scope: without it the command fails, and that failure is written down as "could not run" and blocks the repo until an organisation owner runs it or Clay accepts the gap in writing.

The 90-day audit of direct pushes (`time_period=quarter` is not used because its length is UNVERIFIED):

```bash
gh api --paginate "repos/IronbellyOrg/$REPO/activity?ref=refs/heads/$BRANCH&time_period=year&per_page=100" --jq '.[] | select(.timestamp >= "'"$START"'") | [.timestamp, .ref, .activity_type, .actor.login] | @tsv'
```

Classify every kept row as direct push by human, direct push by automation, sync (a parent fast-forward on a fork), pr_merge or branch_creation. The activity endpoint shows no tag events, so tag writes are invisible to it.

Producer search for the tag ruleset: read every workflow of the repo (`gh api repos/IronbellyOrg/$REPO/contents/.github/workflows`, then each file and the scripts it calls) and search them for `git push`, `git tag -d`, `push --delete`, `git/refs`, `gh release delete` and `--force`; look for other IronbellyOrg repos that hold a release token for the repo; check how tags arrive from a parent. Resolve every hit by reading it: no grep output proves nothing, because names built at run time defeat grep. The tag ruleset is applied only when the search is `CLEAR`.

### Apply

Create only if the ruleset name is absent, in this order: the tag ruleset, then non-default branches (`aidev02`), then `main`. Run each create from a checkout at the pushed commit that holds the files:

```bash
gh api repos/IronbellyOrg/$REPO/rulesets --jq '.[].name'
gh api --method POST repos/IronbellyOrg/$REPO/rulesets --input .github/rulesets/protect-release-tags.json
gh api --method POST repos/IronbellyOrg/$REPO/rulesets --input .github/rulesets/other-repos/protect-main.json
```

For a fork in the mirror role use `.github/rulesets/other-repos/protect-main-mirror.json` in the last command. After a timeout list the rulesets again before any retry. On the first 403 stop that repo and record the partial state.

### Check

```bash
gh api repos/IronbellyOrg/$REPO/rules/branches/$BRANCH --jq '.[].type'
gh api repos/IronbellyOrg/$REPO/rulesets/$ID
```

The first command prints `deletion`, `non_fast_forward` and `pull_request` for the full role, and `deletion` and `non_fast_forward` for the mirror. Compare the second with the file on `name`, `target`, `enforcement`, `conditions.ref_name`, the bypass actors, the rule types and the `pull_request` parameters; for the tag ruleset compare the rule types. A ruleset that fails the read-back is deleted by id (only a ruleset this rollout created) and the repo is reported as skipped.

### Self-test

Before the first real create, test the role on a throwaway branch of the target repo, from a scratch clone (never from IronClaude): create the branch `zz-ruleset-selftest` with two commits, create a scratch ruleset from the role file, check that a push is refused, then delete the ruleset and the branch.

```bash
# the scratch clone is on a local branch with two commits; create the throwaway branch first
# RULESET_FILE is the role file in a separate checkout of IronClaude (it is only read), for example
# RULESET_FILE=/path/to/IronClaude/.github/rulesets/other-repos/protect-main.json
# ID below is the id of the scratch ruleset that the create call prints, not a real ruleset
git push https://github.com/IronbellyOrg/$REPO.git HEAD:refs/heads/zz-ruleset-selftest
jq '.name="zz-selftest-<role>" | .conditions.ref_name.include=["refs/heads/zz-ruleset-selftest"]' "$RULESET_FILE" | gh api --method POST repos/IronbellyOrg/$REPO/rulesets --input -
# full role: an empty commit on top must be refused (error GH013)
git commit --allow-empty -m "selftest: this push must be refused"
git push https://github.com/IronbellyOrg/$REPO.git HEAD:zz-ruleset-selftest
# mirror: rewinding the branch by one commit (a force push) must be refused
git push --force https://github.com/IronbellyOrg/$REPO.git HEAD~1:zz-ruleset-selftest
gh api --method DELETE repos/IronbellyOrg/$REPO/rulesets/$ID
git push https://github.com/IronbellyOrg/$REPO.git --delete zz-ruleset-selftest
gh api repos/IronbellyOrg/$REPO/rulesets --jq '.[].name'
```

Run the empty-commit push for the full role and the force push for the mirror (the mirror skips the empty commit, so the force push rewinds a branch that holds both commits). The full role must refuse the empty commit pushed to the branch (error GH013); the mirror must refuse the force push of the earlier commit. The last command must show no name that starts with `zz-selftest-`. The answer of the scratch create also settles whether the mirror's bypass actor is accepted. If the API refuses it, drop the bypass actor from `protect-main-mirror.json` and change the file, the test and this page together before anything is applied.

### Roll back and break glass

The commands are the same as for IronClaude, with `$REPO` and `$ID`. Break glass, for an emergency that needs a direct push (the ruleset stays in place):

```bash
gh api --method PUT repos/IronbellyOrg/$REPO/rulesets/$ID -f enforcement=disabled
# push the fix
gh api --method PUT repos/IronbellyOrg/$REPO/rulesets/$ID -f enforcement=active
```

Roll back, which removes the protection for good: run it on its own, never as part of a break-glass sequence, and only for a ruleset that this rollout created:

```bash
gh api --method DELETE repos/IronbellyOrg/$REPO/rulesets/$ID
```

Comment on the tracking issue with who, when and why each time.

## Apply the approvers-list change (issue 900, owner-run)

Status: applied by the owner on 2026-12-08. The coordinator read both live rulesets back: `protect-integration` (id 28081844) and `protect-master` (id 28081845) are `active` with `required_approving_review_count` 1, `require_code_owner_review` true, `dismiss_stale_reviews_on_push` true, and the `deletion`, `non_fast_forward` and `pull_request` rules. The rest of this section is the record of how it was done and the way to apply a later change. Before the update the two branch rulesets existed on GitHub with 0 approvals and no code-owner review, and changing the JSON files in this repository does not change them. `scripts/apply_org_rulesets.py` cannot update them: it refuses a repository that lists the IronClaude ruleset ids and a same-name ruleset that differs from the rendered one. The owner runs the commands that the issue 900 plan package keeps in `artifacts/t11-owner-commands.md` (in `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/`, or in `.dev/tasks/done/` once the package is archived): for each existing branch ruleset one `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input <file>`, then a read-back `gh api repos/IronbellyOrg/IronClaude/rulesets/<id>` whose `rules` and `enforcement` must match the file. The session that wrote the change runs none of them. They were run after the list files and `.github/CODEOWNERS` were on `integration`; from then on every pull request needs one approving review, so expect a second reviewer or the admin bypass for each change.

## Tests

`tests/docs/test_branch_protection_rulesets.py` pins the three JSON files and the files in `.github/rulesets/other-repos/` (targets, rule types, one approving review with code-owner review, bypass actor, and the required `Evidence guard` check of the development branch) and the commands on this page. Changing a ruleset means changing its JSON, this page and that test together, then applying the new JSON with `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input <file>`.
