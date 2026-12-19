<!-- /sc:issue feature template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Protect the default branch `master` of IronbellyOrg/IronClaude (and, with their own rulesets, `integration` and the `v*` release tags) so nobody can push to it directly, nobody can force push to it and nobody can delete it. Changes reach it only through a pull request that a person or an automation may merge. The ruleset is written in this issue and committed as three JSON files; an org admin applies it on GitHub.

## Problem Statement

Today nothing protects `master`. `gh api repos/IronbellyOrg/IronClaude/branches/master/protection` returns 404, `gh api repos/IronbellyOrg/IronClaude/rulesets` returns `[]` and `gh api repos/IronbellyOrg/IronClaude/rules/branches/master` returns `[]` (checked 2026-11-20). Anyone with write access can push straight to `master`, force push over it or delete it. In the last 90 days 11 of 243 first-parent commits on `master` came in with no pull request (9 of them from the web editor and ad hoc pushes by two people; the last was 2026-10-27). Everything in `master` reaches every user who installs or upgrades, so an unreviewed or rewritten history there is the most expensive mistake the repo can make. The maintainers (`clayphi`, `ironbelly`, one other maintainer and Ryan wiancko) and the agents that work in the repo have this exposure.

## User Story

As a maintainer of IronClaude, I want the server to refuse any direct push, force push or deletion on `master`, so that every change to the branch users install from arrives through a pull request, whoever or whatever makes it.

## Proposed Solution

Three repository rulesets (owner decision 2026-11-25: the two branch rulesets carry an admin bypass limited to pull requests; the tag ruleset has none) written as JSON in the repo (full JSON and reasons in `## Design`):

1. `protect-master` on `refs/heads/master` (named explicitly: since 2026-11-24 `~DEFAULT_BRANCH` resolves to `integration`): rules `deletion`, `non_fast_forward` and `pull_request` with zero required approvals (so a person or an automation can merge, as Clay ruled).
2. `protect-integration` on `refs/heads/integration`: the same three rules, its own ruleset so it can be switched off alone.
3. `protect-release-tags` on `refs/tags/v*`: rules `deletion` and `non_fast_forward` only; creating a tag stays open so `git push origin vX.Y.Z` in the release flow still works.

The repo work is the three JSON files, one developer doc with the apply, check and break-glass commands, updates to the release procedure and CONTRIBUTING.md, and a test that pins the JSON. Applying the rulesets on GitHub is a human step for the admin `ironbelly`; no agent applies it. No new client side `pre-push` hook is built (reasons in `## Design`).

## Acceptance Criteria

- [ ] Three ruleset JSON files exist in the repo (`protect-master`, `protect-integration`, `protect-release-tags`), each with `"enforcement": "active"`; the master and integration files carry the one bypass actor { "actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request" } and the tag file has `"bypass_actors": []`.
- [ ] The master and integration files contain exactly the rule types `deletion`, `non_fast_forward` and `pull_request` (zero approvals); the tag file contains exactly `deletion` and `non_fast_forward`. A test enforces this.
- [ ] A developer doc holds the apply command, the check commands and the break-glass steps, and is linked from the developer guide index.
- [ ] `docs/developer-guide/release-procedure.md` and `CONTRIBUTING.md` say that `master` and `integration` take pull requests only and that merging `master` into `integration` is a pull request.
- [ ] After the admin applies the rulesets, `gh api repos/IronbellyOrg/IronClaude/rules/branches/master --jq '.[].type'` prints `deletion`, `non_fast_forward` and `pull_request`, and a direct `git push origin HEAD:master` from a scratch clone is refused.
- [ ] The admin has commented on this issue with the three ruleset ids and the date.
- [ ] Follow-up issues exist for the other repos listed in `### Follow-up list` under `## Design`.

## Out of Scope

- Required reviews, required status checks, linear history and an `update` rule (Clay did not ask; the `update` rule would also block merges).
- A new general client side `pre-push` hook (recommended against; see `## Design`). The existing launch-level hook stays as it is.
- Applying any ruleset, changing any GitHub setting, or giving `clayphi` admin. The author of this issue changes nothing on GitHub.
- Protecting the other repos. They get follow-up issues (the list is in `## Design`).
- Making any private repo public, and upgrading the IronbellyOrg plan (reported only, Clay decides separately).
- Protecting feature or work branches such as `346Claude-integration` and `GPT-integration`.

## Components Affected (from `/sc:analyze`)

All paths below were read on `origin/master`.

- `.github/rulesets/protect-master.json`, `.github/rulesets/protect-integration.json`, `.github/rulesets/protect-release-tags.json`: new files (the directory `.github/rulesets/` does not exist yet; `.github/` holds `FUNDING.yml`, `ISSUE_TEMPLATE`, `PULL_REQUEST_TEMPLATE.md` and `workflows`).
- `docs/developer-guide/branch-protection.md`: new doc, next to `docs/developer-guide/release-procedure.md`.
- `docs/developer-guide/release-procedure.md`: add the pull-request-only rule and the master-into-integration sync as a pull request; Step 4 (tag and publish) stays as it is.
- `CONTRIBUTING.md`: add a short branch rule for contributors.
- `docs/developer-guide/README.md` and `docs/developer-guide/documentation-index.md`: both list the release procedure and need a line for the new doc.
- `tests/docs/test_branch_protection_rulesets.py`: new test (next to the other doc tests in `tests/docs/`).
- Read only, not changed: `.github/workflows/test.yml`, `.github/workflows/boundary-guard.yml`, `.github/workflows/contract3-generator-constraint-lint.yml` (none writes to `master`), `update.sh` (no git writes), `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and `src/superclaude/hooks/scripts/launch-level-guard.sh` (existing guards).

## Related Issues/PRs

- #689: the plan-everything-at-creation rule this issue follows (`## Design` before the plan sections).
- #441 (closed) and #469 (merged): the existing launch-level `pre-push` hook (`src/superclaude/hooks/scripts/launch-level-pre-push.sh`).
- #394 (closed): hook that enforces the launch level of claim-launched agents; nearest earlier work on agent push guards.
- #664 (merged): release 6.1.0, the `integration` into `master` pull request. #639 (merged): an earlier master-into-integration sync done as a pull request. #291 (merged): removed the framework sync workflow, which is why the bot pushes to `master` stopped.
- Duplicate search (`branch protection ruleset`, `force push master`) found no issue about protecting the branch; the other hits (#655, #687, #354, #571, #339 and others) are not related.
- Origin of the idea, Jay Wedgeworth (github.com/Simple-With-Us, Apache-2.0), two layers:
  - Server side, one baseline ruleset for every repo: https://github.com/Simple-With-Us/AI-Fleet-Coordinator/blob/main/scripts/apply-github-ruleset.py and the written minimums https://github.com/Simple-With-Us/AI-Fleet-Coordinator/blob/main/docs/ORG-BASELINE.md
  - Client side, a git `pre-push` hook that refuses any push to `main` (`git push origin main`, `HEAD:main`, `branch:main`), described in https://github.com/Simple-With-Us/Socratic-Trade/blob/main/docs/reviews/2026-06-21-multi-agent-coordination-review.md (his own honest limit: it stops a confused agent, not a determined one).

## Success Metrics

- `gh api repos/IronbellyOrg/IronClaude/rules/branches/master` and `.../rules/branches/integration` each list `deletion`, `non_fast_forward` and `pull_request`.
- A direct push to `master` from a scratch clone is refused; the same for `integration`.
- Zero first-parent commits on `master` without a pull request in the 90 days after the rulesets go live (check with `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/pulls`, as the audit did).
- The next release (tag push and GitHub release) works unchanged.

## Architecture Impact

No code, command, skill or agent changes. The only change is a GitHub setting (three repository rulesets) plus files and docs in the repo that describe and pin it. Data flow into `master` becomes: feature branch, pull request, merge (by a person or an automation), with no other path. Tags `v*` can be created but never moved or deleted.

## Dependencies

- An admin of the repo must apply the rulesets: `ironbelly` is the only admin collaborator and the only IronbellyOrg org owner. `clayphi` has `maintain` and cannot create rulesets.
- Before applying, the admin confirms no webhook, GitHub App or deploy key pushes to `master` or `integration` (the author of this issue could not read those lists: 403 and 404).
- The ruleset parameter names are UNVERIFIED against the live API (see `### Ruleset (written, not run)`); the implementer tries them on a scratch repo first.
- Decisions for Clay in `### Decisions for Clay` (each has a recommendation; the Fix approach follows the recommendations).

## Documentation Needs

- New: `docs/developer-guide/branch-protection.md` (the rule, the apply and check commands, break glass, how to record a bypass).
- Update: `docs/developer-guide/release-procedure.md`, `CONTRIBUTING.md`, `docs/developer-guide/README.md`, `docs/developer-guide/documentation-index.md`.
- Tell contributors (Ryan wiancko and the other maintainers) that web-editor edits and direct pushes now need a pull request.

## Alternatives Considered

- Classic branch protection instead of rulesets: also works on a public repo on the Free plan. Rulesets were chosen because the same mechanism covers `integration` and tags, there is no hidden "include administrators" switch (an empty bypass list means everyone is blocked), and each is one JSON file.
- No bypass at all: rejected by the owner on 2026-11-25 (the owner wants a bypass).
- `CODEOWNERS` path review (`require_code_owner_review`) at zero approvals: tested on 2026-11-25 in a scratch repository and dropped; it did not block a pull request by the code owner, with or without a bypass (details in the comment of that date). Not proven either way for a non-owner author (needs a second account).
- A new general client side `pre-push` hook installed by `superclaude install`: not recommended (it can be skipped with `--no-verify`, needs a global `core.hooksPath` or a per-repo copy, and the server rule already covers every clone).
- Required reviews or checks: not now (Clay did not ask).
- Dry-run (`evaluate`) enforcement first: needs GitHub Enterprise, so the rulesets are created `active`.

## Impact Analysis (Blast Radius, Integration Impact)

- Blast Radius: everyone with write access to the repo. Direct pushes, force pushes and branch deletion on `master` and `integration` stop working for people, the admin included. Web-editor commits to `master` stop (the 2026-10-27 pattern). No workflow, release step or local tool found in the audit pushes to `master`.
- Integration Impact: the release flow is unchanged (a pull request merge, then `git tag -a`, `git push origin vX.Y.Z`, `gh release create`). `/sc:pr-submit` and the claim pipeline only push feature branches and open pull requests. The CI workflows run on `push` and `pull_request` to `master` and `integration` and do not write. The master-into-integration sync must become a pull request.

## Risks & Mitigation

- Lock-out or wrong rule: the rule blocks an emergency fix. Mitigation: the break-glass steps (the admin sets the ruleset to `disabled`, pushes, sets it back to `active`, and comments who, when and why).
- Parameter names wrong: the JSON was not run against the API. Mitigation: the implementer tries it on a scratch repo first and runs the check commands after applying.
- Unknown pusher: webhooks, apps and deploy keys were not readable. Mitigation: the admin confirms them before applying (step 1 of the human apply step).
- Habit change: the sync of `master` into `integration` and web-editor edits now need a pull request. Mitigation: docs and a note to contributors.
- No audit log guarantee: whether the Free plan keeps a log of ruleset changes is UNVERIFIED. Mitigation: record every break-glass use as an issue comment.
- Other repos stay open: 45 live private repos in IronbellyOrg cannot be covered on the Free plan. Mitigation: reported in the follow-up list; Clay decides on the plan separately.

## Effort Estimate (hours) and Complexity

- Effort Estimate (hours): 5 (about 4 for the repo work: three JSON files, the doc, two doc edits, the test and the PR; about 1 for the admin's apply, check and comment).
- Complexity: Complex. The repo change is small, but it sets a shared GitHub control that is hard to test without admin rights, it needs an admin who is not the implementer, and it spans three rulesets and a list of follow-up repos.

## Design

### Audit

Written 2026-11-20 by the one-time planning session. Target repo: IronbellyOrg/IronClaude (public, default branch `master`, org on the GitHub Free plan). Everything here was read with `gh api`, `git log` and `git grep origin/master`. Nothing was changed on GitHub. The ruleset below is written, not run.

**Current state (checked 2026-11-20).**
- `gh api repos/IronbellyOrg/IronClaude/branches/master/protection` returns 404. `gh api repos/IronbellyOrg/IronClaude/rulesets` returns `[]`. `gh api repos/IronbellyOrg/IronClaude/rules/branches/master` returns `[]`. Nothing protects `master` or `integration`.
- The repo is public and is itself a fork (`fork: true`). The org IronbellyOrg is on the `free` plan. The repo allows merge commits, squash and rebase merges.
- The `clayphi` account has `maintain`, `admin: false`. Collaborators with `admin`: `ironbelly` (also the only org owner). Also `maintain`: `clayphi` and one other account. Everyone else is `read`. Creating a ruleset needs admin, so only `ironbelly` can apply it.

**Last 90 days on `master` (2026-09-11 to 2026-11-20): 243 first-parent commits.** 232 came in through a pull request (squash commits ending in `(#N)` and `Merge pull request #N` merges). 11 have no pull request, confirmed one by one with `gh api repos/.../commits/<sha>/pulls` returning `[]`:

| Commit | Date | Who | What |
|---|---|---|---|
| 66d54204c | 2026-09-15 | github-actions[bot] | automated framework sync |
| f14f0ccaf | 2026-09-27 | github-actions[bot] | automated framework sync |
| dfd2599ad | 2026-09-24 | Ryan wiancko | commit .serena state |
| 16e8086ae | 2026-10-01 | Ryan wiancko | move and clean up files |
| 2165ae259 | 2026-10-22 | Ryan wiancko (committer ironbelly, unsigned) | default monitor 2 to 3 |
| 51938e355, 3aa2bbee1, bc0248e00, f0037b111, 72d2d61d3, 956fc0808 | 2026-10-27 | Ironbelly (committer web-flow, GitHub web editor) | issue templates |

**The last direct push to `master` was 2026-10-27. There has been none in the 24 days since.** The bot pushes stopped when the framework sync workflow was removed in PR #291 (merged 2026-10-23). The Oct 27 pushes were edits made in the GitHub web editor by the admin account.

**Workflows (`git ls-tree origin/master .github/workflows/`).** Three: `boundary-guard.yml` and `contract3-generator-constraint-lint.yml` run on `pull_request` only; `test.yml` runs on `push` and `pull_request` to `master` and `integration`, has `permissions: contents: read` and runs no `git push`, `git tag`, `gh release` or `gh pr`. `git grep` for `GITHUB_TOKEN`, `secrets.`, `git push`, `git tag` and `gh release` across the workflows finds nothing. No workflow writes to `master`.

**Release flow (`docs/developer-guide/release-procedure.md`, `update.sh`).** A human opens a release PR, runs the go/no-go gate, then runs `git tag -a vX.Y.Z <merge-sha>`, `git push origin vX.Y.Z` and `gh release create`. The release itself pushes only a tag, never a branch. `update.sh` runs `pipx install --force ./` and local installs, with no git writes. Releases v5.0.0, v6.0.0 and v6.1.0 were all PR merges (`#351`, `#640`, `#664`) followed by a tag. So the rule does not break the release flow.

**Other automation.** The webhook, deploy key and Actions permission reads came back 404 or 403 for `clayphi` (`admin:repo_hook` scope missing; "You must have repository read permissions or have the repository Actions policies fine-grained permission"), so the list of webhooks, deploy keys and installed GitHub Apps is NOT verified. Nothing in the repo shows an automation that pushes to `master` after 2026-09-27. An admin must confirm no webhook, app or deploy key pushes before applying (listed as step 1 of the human apply step).

**Local tooling that pushes.** `/sc:pr-submit` and the claim pipeline push feature branches and open PRs; none pushes `master`. The existing launch-level guard (`src/superclaude/hooks/scripts/launch-level-guard.sh`) already refuses governed pushes and merges at the Claude hook layer.

**Audit result.** Rule is safe for `master`. What it will stop: web-editor edits and ad hoc direct pushes by the admin account and by Ryan wiancko (9 of the 11 above; none in the last 24 days). Everything else already goes through a PR.

**`integration` (same read):** 229 first-parent commits in 90 days; direct pushes include `f7dcf031d` "Merge master (6.1.0 release merge) into integration" (2026-11-19, no PR) plus the same web-editor and bot commits as above. The master-into-integration sync normally goes through a PR (`#639` is one). So protecting `integration` costs one habit change: the sync merge must be a PR from `master` to `integration`.

### Ruleset (written, not run)

**Plan check.** GitHub docs ("Available rules for rulesets", "About protected branches") say rulesets and protected branches are available in public repositories with GitHub Free for organizations, and in private repositories only with Pro, Team or Enterprise. IronClaude is public, so a repository ruleset works. Classic branch protection also works; a ruleset is chosen because it can target `integration` and tags with the same mechanism, has no hidden "include administrators" switch (no bypass list means everyone is blocked), and is one JSON file. `evaluate` (dry run) enforcement needs GitHub Enterprise, so the ruleset is created `active`.

**Rules:** `pull_request` (a PR is required, zero approvals, so an automation or one person can merge), `non_fast_forward` (blocks force push), `deletion` (blocks deleting the branch). No required reviews, no required checks, no linear history, no `update` rule (it would block merges too).

File `ruleset-protect-master.json` (committed as `.github/rulesets/protect-master.json`):

```json
{
  "name": "protect-master",
  "target": "branch",
  "enforcement": "active",
  "conditions": {
    "ref_name": { "include": ["refs/heads/master"], "exclude": [] }
  },
  "bypass_actors": [{ "actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request" }],
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    {
      "type": "pull_request",
      "parameters": {
        "required_approving_review_count": 0,
        "dismiss_stale_reviews_on_push": false,
        "require_code_owner_review": false,
        "require_last_push_approval": false,
        "required_review_thread_resolution": false
      }
    }
  ]
}
```

Command an admin runs (NOT run by the author of this issue):

```bash
gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input ruleset-protect-master.json
```

Check after: `gh api repos/IronbellyOrg/IronClaude/rules/branches/master --jq '.[].type'` prints `deletion`, `non_fast_forward`, `pull_request`. Then `git push origin HEAD:master` from a scratch clone must be refused with a message that changes must be made through a pull request. (The scratch clone needs one new local commit first, for example `git commit --allow-empty -m scratch`; a push of an unchanged `HEAD` is "Everything up-to-date" and proves nothing.)

UNVERIFIED: the exact parameter names above come from the GitHub REST rules page ("pull_request" requires the five parameters shown; `deletion` and `non_fast_forward` take none). They were not exercised against the API because the author has no admin right and must not change settings. The implementer runs the check above on a scratch repo first.

### Bypass

**Decision (owner, 2026-11-25): a bypass, limited to pull requests.** `protect-master` and `protect-integration` carry `{ "actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request" }` (Repository admin role, bypass only through a pull request); a direct push stays refused even for the admin (tested 2026-11-25: `GH013 ... Changes must be made through a pull request`). `protect-release-tags` has none. Known cost: anything that runs under the `ironbelly` login can use the bypass until a separate agent account exists (issue #722), so the bypass must be used by a person and recorded as a comment naming who, when and why.

Break glass if an emergency needs a direct push: the admin (`ironbelly`) sets the ruleset to `disabled` (`gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> -f enforcement=disabled`), pushes, and sets it back to `active`. The record is a comment on the issue (or the incident issue) naming who, when and why, plus the ruleset change shown in the repository's rule history. UNVERIFIED: whether the Free plan keeps an audit log of ruleset changes; do not rely on it, rely on the comment.

Tested behaviour (scratch repository, 2026-11-25): with one required approval a pull request shows BLOCKED and `gh pr merge --admin` merges it through the bypass; at zero approvals the owner can merge their own pull request with no bypass.

### Integration, release branches and tags

- **`integration`:** recommended, same rules in a second ruleset `protect-integration` (`"include": ["refs/heads/integration"]`) so it can be switched off alone. The cost is one habit change: the "merge master into integration" sync becomes a PR (one of the six sync merges in the last 90 days, `f7dcf031d`, was pushed directly).
- **Release branches:** none exist. Releases are tags on a `master` merge commit (`docs/developer-guide/release-procedure.md` step 4). Nothing to protect.
- **Tags:** recommended, a third ruleset `protect-release-tags` with `"target": "tag"`, `"include": ["refs/tags/v*"]` and rules `deletion` and `non_fast_forward` (no creation rule, so `git push origin vX.Y.Z` still works; a published tag can never be moved or deleted). The `archive/*` tags are left out.
- **Other branches** (`346Claude-integration`, `GPT-integration`, feature branches): not protected; they are work branches.

The two other files, derived from the master file and the bullets above (same UNVERIFIED note applies). `protect-integration.json`:

```json
{
  "name": "protect-integration",
  "target": "branch",
  "enforcement": "active",
  "conditions": {
    "ref_name": { "include": ["refs/heads/integration"], "exclude": [] }
  },
  "bypass_actors": [{ "actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request" }],
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    {
      "type": "pull_request",
      "parameters": {
        "required_approving_review_count": 0,
        "dismiss_stale_reviews_on_push": false,
        "require_code_owner_review": false,
        "require_last_push_approval": false,
        "required_review_thread_resolution": false
      }
    }
  ]
}
```

`protect-release-tags.json`:

```json
{
  "name": "protect-release-tags",
  "target": "tag",
  "enforcement": "active",
  "conditions": {
    "ref_name": { "include": ["refs/tags/v*"], "exclude": [] }
  },
  "bypass_actors": [],
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" }
  ]
}
```

### Client side pre-push hook

What already exists: `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (issue #441, merged in #469). It is installed per clone by the `/sc:issue --claim` pipeline into `.git/hooks/pre-push`, not by `superclaude install` (install only copies the template to `~/.claude/hooks/`). It refuses pushes to `refs/heads/main` and `refs/heads/master` only for a governed agent session or an unclassified actor, and lets a human push through unchanged. Its refusal for a missing install is a warning only (`IR7_REFUSE = False`).

Recommendation: **do not build a new general hook in this issue.** Reasons: (a) the server ruleset already refuses the push for every person and tool, including a clone where no hook is installed; (b) a hook is skipped by `git push --no-verify`, by `-c core.hooksPath=...`, and it exists only in clones where it was installed; Jay Wedgeworth's own review says the same, it stops a confused agent, not a determined one; (c) a general hook installed by `superclaude install` would need a global `core.hooksPath`, which replaces each repo's own hooks, or a per-repo copy, which the existing #441 design deliberately avoids (it refuses to shadow foreign hooks). Revisit only if, after the ruleset is on, agents keep wasting a push round trip on the server refusal; then extend the existing hook's "ordinary" branch to also refuse `master` when the repo has the ruleset, in its own issue.

### Follow-up list

Facts (read 2026-11-20): IronbellyOrg is on `free`: 54 repos, 8 public, 46 private (1 private archived). IronbellyGroup is on `team`: 18 repos, all private, 1 archived. `clayphi` has `admin` on all 18 IronbellyGroup repos and on 11 of the 46 private IronbellyOrg repos.

| Set | Repos | Can have the rule? | What it takes |
|---|---|---|---|
| IronbellyOrg public, `clayphi` has admin | coder_orca, CPA-Manager-Plus (fork), IronOrca (fork) | Yes (ruleset, public repo on Free) | `clayphi` can apply the same JSON; first run the audit per repo |
| IronbellyOrg public, no admin for `clayphi` | IronClaude (this issue), IronHands-CLI (fork), ironops-marketplace, irondots | Yes | an admin (`ironbelly`) applies it |
| IronbellyOrg public, archived | IronHands | Not needed (read only) | nothing |
| IronbellyOrg private (46, 45 not archived; names left out because this issue is public) | 11 where `clayphi` has admin and 34 other live ones | **No.** Free-plan private repos have no branch protection and no rulesets. An internal CI spec reached the same finding | upgrade IronbellyOrg to Team, or move a repo to IronbellyGroup (Team), or make it public (not advised for private work) |
| IronbellyGroup (18 private, 1 archived; names left out because this issue is public) | 17 live repos | Yes (Team plan, private repos supported) | `clayphi` has admin on all of them: one audit plus one `gh api` per repo; the default branch is `master` in four of them, so the `~DEFAULT_BRANCH` token matters |

Repos NOT coverable today: the 46 private IronbellyOrg repos (45 live ones). Also: one private IronbellyOrg repo has a non-standard default branch, and its audit must check that first. The private repo names are kept in the author's local planning notes and go to the admin on request.

Order: IronClaude first, then the three admin-held public repos, then IronbellyGroup repos in order of recent push, each preceded by its own 90 day audit. One shared JSON file and a small loop script are enough; no new tool is needed.

### Human apply step

Who: `ironbelly` (the only admin collaborator and the only org owner of IronbellyOrg). `clayphi` has `maintain` and cannot do it. Giving `clayphi` admin is not recommended. No agent applies it.

Steps, in order:
1. Confirm no webhook, GitHub App or deploy key pushes to `master` or `integration` (Settings, Webhooks; Settings, Deploy keys; Settings, GitHub Apps). The author could not read these (403/404).
2. Save the three JSON files (`protect-master`, `protect-integration`, `protect-release-tags`) and run the three `gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input <file>` commands.
3. Run the check commands in `### Ruleset (written, not run)`; confirm a direct push from a scratch clone is refused.
4. Comment on the issue with the ruleset ids and the date.
5. Tell contributors (Ryan wiancko and the other maintainers) that web-editor and direct pushes now need a PR.

### Decisions for Clay

One recommendation each. The Fix approach follows these recommendations; a different answer changes the files listed in it.

1. **Bypass for the admin?** DECIDED 2026-11-25: yes, admin role, `pull_request` mode, on `master` and `integration` only.
2. **Also protect `integration`?** DECIDED 2026-11-25: yes, the full rule (deletion, `non_fast_forward`, `pull_request` at zero approvals) from the start, as its own ruleset. Cost: the master-into-integration sync becomes a PR.
3. **Protect release tags (`v*`)?** Recommendation: yes, block deletion and moving; creation stays open.
4. **Build a general `pre-push` hook?** Recommendation: no. The existing #441 hook stays as is; the server rule is the real control.
5. **Who applies it?** Recommendation: `ironbelly`, using the steps in `### Human apply step`. Do not widen `clayphi` to admin for this.
6. **Required checks or reviews?** Recommendation: not now (Clay did not ask). Re-decide after a few weeks with the ruleset on.
7. **Private repos in IronbellyOrg:** recommendation: report them as not coverable and decide separately whether to upgrade the plan; do not make any repo public for this.

## Priority

Medium: a planned feature (the "Degraded behaviour with a workaround, or a planned feature" trigger of the Priority rule set); nothing is broken today, and the release flow and every automation found keep working with or without the rule.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: master.

Commands, in order: /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3.

Applying the rulesets on GitHub is a human step done by the admin `ironbelly`, not by an agent. No agent applies it, and no agent changes any GitHub setting for this issue. Step 5 below is that human step.

Steps, in order:

- Step 1: `/sc:workflow` turns this issue into a tasklist. The tasklist keeps the human step (step 5) as its own item that no agent runs.
- Step 2: `/sc:implement` adds the three ruleset JSON files from `## Design`: `.github/rulesets/protect-master.json`, `.github/rulesets/protect-integration.json` and `.github/rulesets/protect-release-tags.json` (new directory). It adds `docs/developer-guide/branch-protection.md` (next to `docs/developer-guide/release-procedure.md`) holding the apply commands, the check commands, the break-glass steps and how a break-glass use is recorded, and adds a line for it in `docs/developer-guide/README.md` and `docs/developer-guide/documentation-index.md`.
- Step 3: update `docs/developer-guide/release-procedure.md` and `CONTRIBUTING.md` so contributors know `master` and `integration` take pull requests only, that the master-into-integration sync is a pull request, and that tags are still created with `git push origin vX.Y.Z` (Step 4 of the release procedure is unchanged).
- Step 4: add `tests/docs/test_branch_protection_rulesets.py`: the three JSON files parse, the master and integration files contain exactly the rule types `deletion`, `non_fast_forward` and `pull_request` (with `required_approving_review_count` 0), the tag file contains exactly `deletion` and `non_fast_forward`, the master and integration files have exactly the one admin `pull_request` bypass actor and the tag file an empty `bypass_actors`; the master file targets `refs/heads/master` and never `~DEFAULT_BRANCH`.
- Step 5 (HUMAN, done by the admin `ironbelly`, not by an agent): first try the JSON on a scratch repo to confirm the parameter names; confirm no webhook, GitHub App or deploy key pushes to `master` or `integration`; apply the three rulesets with `gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input <file>`; run the check commands (`gh api repos/IronbellyOrg/IronClaude/rules/branches/master --jq '.[].type'` and the refused direct push from a scratch clone); comment on this issue with the three ruleset ids and the date; tell contributors.
- Step 6: open follow-up issues for the other repos in `### Follow-up list`: one for the three admin-held public repos (coder_orca, CPA-Manager-Plus, IronOrca) and the three other public ones (IronHands-CLI, ironops-marketplace, irondots), one for the IronbellyGroup repos (audit first, default branch is `master` in four of them), and one decision issue for the 45 live private IronbellyOrg repos that the Free plan cannot cover.

Assumptions in this plan: the JSON files live in a new `.github/rulesets/` directory (the description names no location); the plan follows the recommendation in each of the seven decisions for Clay; the two extra JSON files are derived from the master file and the text of `### Integration, release branches and tags`.

## Test plan

- Tests to add or change: add `tests/docs/test_branch_protection_rulesets.py` (parse each file under `.github/rulesets/`; check the rule types, zero approvals, the bypass list as decided, `enforcement` `active`, and the targets `refs/heads/master`, `refs/heads/integration` and `refs/tags/v*`; check that `docs/developer-guide/branch-protection.md` names the apply command and the check command). No existing test changes. Manual check, because no automated test can reach GitHub settings: the scratch-repo try of the JSON and the two checks below.
- Regression gate: `uv run pytest`, `make lint` and `make verify-sync` all pass. Nothing under `src/superclaude/` changes, so `make verify-sync` is expected to stay green.
- How a reviewer verifies: before the human step, review the three JSON files against `## Design` and run `uv run pytest tests/docs/test_branch_protection_rulesets.py`. After the admin applies the rulesets, run `gh api repos/IronbellyOrg/IronClaude/rules/branches/master --jq '.[].type'` (expect `deletion`, `non_fast_forward`, `pull_request`) and the same for `integration`, then in a scratch clone run `git commit --allow-empty -m scratch` and `git push origin HEAD:master`: the push must be refused with a message that changes must be made through a pull request. Read the tag ruleset with `gh api repos/IronbellyOrg/IronClaude/rulesets` rather than deleting a real tag. Confirm the admin's comment on this issue lists the three ruleset ids.

<!-- sc:issue:create template=issue-feature-complex -->



## Owner decisions and test result (2026-11-25)

- Bypass: yes (admin role, pull-request mode, master and integration). `integration`: full rule from the start. `CODEOWNERS` path review: dropped after the scratch test. Merged into this issue: #723 (closed as a duplicate). Release path to `master`: #826.
- Still open: a second GitHub account to prove how a non-owner author is treated; deleting the archived scratch repository `IronbellyOrg/ruleset-scratch-test` (needs `gh auth refresh -h github.com -s delete_repo`).
