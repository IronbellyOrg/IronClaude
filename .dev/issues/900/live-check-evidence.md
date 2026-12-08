# Issue 900 live checks after the owner applied the rulesets (2026-12-08)

Run by the issue 900 worker session. Nothing here merged, used `--admin`, or changed a live ruleset.

## 1. Refused test pull request (disposable)

- Pull request: https://github.com/IronbellyOrg/IronClaude/pull/1253, base `integration`, head `ironbelly/issue-900-test` (commit fc7f50ce6, one parent: integration tip 6051162e4).
- Change: one comment line added to `.github/issue-watch-approvers/Coder.txt` (no account id changed).
- Read from GitHub with `gh pr view 1253 --repo IronbellyOrg/IronClaude --json ...`, a few seconds after opening, with CI still running:

```
state: OPEN   isDraft: false   mergeable: MERGEABLE
mergeStateStatus: BLOCKED
reviewDecision: REVIEW_REQUIRED
reviewRequests: []        (see note below)
files: [.github/issue-watch-approvers/Coder.txt]
```

- The live rules for `integration` (`gh api repos/IronbellyOrg/IronClaude/rules/branches/integration`, ruleset 28081844): `deletion`, `non_fast_forward` and `pull_request` with `required_approving_review_count` 1, `require_code_owner_review` true, `dismiss_stale_reviews_on_push` true, `require_last_push_approval` false, `required_review_thread_resolution` false.
- `gh api repos/IronbellyOrg/IronClaude/codeowners/errors` returns `{"errors":[]}`: the CODEOWNERS file on the default branch has no errors.

What this shows: with the live rulesets, a pull request that changes an approvers list is `BLOCKED` with `REVIEW_REQUIRED` even though it is mergeable and not a draft.

What it does not show (limits, stated plainly):

- The merge refusal text was not captured. This session's launch guard forbids every merge attempt, including one that is expected to fail, so `gh pr merge` was not run. `mergeStateStatus: BLOCKED` plus `reviewDecision: REVIEW_REQUIRED` is the read-only evidence.
- `reviewRequests` is empty because the code owner named in `.github/CODEOWNERS` (`@ironbelly`) is also the author of the pull request; GitHub does not request a review from the author. So this test cannot show that the code owner is asked, and, as in the scratch-repository test of 2026-12-04, it cannot separate the code-owner requirement from the count of 1: any pull request to `integration` is `REVIEW_REQUIRED` now. A test that separates them needs a second account to approve a non-list pull request and then a list pull request; that is outside this session.
- The `--admin` bypass was not used or tried.

Closing: this session's launch guard does not recognise `gh pr close`, so the session could not close it. The user ran `gh pr close 1253 --repo IronbellyOrg/IronClaude --delete-branch` in this session on 2026-12-08; GitHub answered "Closed pull request IronbellyOrg/IronClaude#1253" and "Deleted branch ironbelly/issue-900-test". The pull request was never merged. A local branch of the same name still exists in this worktree (it holds the one-line test commit fc7f50ce6 and is not pushed anywhere).

## 2. Live read check of the lists from the repo

The installed build is `/usr/local/bin/superclaude` (SuperClaude 6.1.0, `/opt/uv/tools/superclaude`); its `issue_watch` package contains `approvers_source`, so nothing was reinstalled.

The two live configs (`IronClaude.json`, `Coder.json` in the watcher config folder) still use `approvers_file` (local files), so the read check ran on copies that differ in one key: `approvers_source` instead of `approvers_file`, and a state directory under `/tmp` so nothing is saved. Copies: `/tmp/i900-src-check/IronClaude.json` and `/tmp/i900-src-check/Coder.json` (kept in `.dev/issues/900/check-config-source-copies/`).

`/usr/local/bin/superclaude issue-watch check-config --config /tmp/i900-src-check/IronClaude.json`:

```
configuration is valid
approvers_source: IronbellyOrg/IronClaude@integration:.github/issue-watch-approvers/IronClaude.txt
approvers_commit: 6051162e4488721da33219820034e28a8abb2aea
approvers_origin: fresh
approvers_source static_ids: 3
approver_roles: on
warning: approver_is_launch_account (static_list_ignored)
approver_roles_read: readable (4 holders)
approvers_file_ids_without_role: 0
approver_gains_authority_count: 1
approver_gains_authority: 363222915
approver_loses_authority_count: 0
exit=0
```

`... check-config --config /tmp/i900-src-check/Coder.json`:

```
configuration is valid
approvers_source: IronbellyOrg/IronClaude@integration:.github/issue-watch-approvers/Coder.txt
approvers_commit: 6051162e4488721da33219820034e28a8abb2aea
approvers_origin: fresh
approvers_source static_ids: 2
approver_roles: on
warning: approver_is_launch_account (static_list_ignored)
approver_roles_read: readable (2 holders)
approvers_file_ids_without_role: 0
approver_gains_authority_count: 0
approver_loses_authority_count: 0
exit=0
```

Findings:

- The watcher reads both lists from the repo and records the branch tip commit it read (6051162e4, the `integration` tip at the time).
- The warning `static_list_ignored` is expected: the host account 7361222 is on both lists, and in source mode the watcher drops it from the list (owner accepted that on 2026-12-04).
- IronClaude: `approver_gains_authority_count: 1` (account 363222915): a holder of the maintain or admin role on IronbellyOrg/IronClaude who is not on the list. The local files (`IronClaude-approvers.txt`: 193966884, 254764696, 7361222; `Coder-approvers.txt`: 193966884, 7361222) hold exactly the ids of the repo lists, and the live configs already have `approver_roles` on, so this account approves through the role read today; the switch does not change that. The owner may want to know the account exists.
- Not done: `check-config` on the two live files in the watcher config folder. The launch guard of this session blocked the command line that names that folder, so the live files were only read (as text) and not run through `check-config`.
