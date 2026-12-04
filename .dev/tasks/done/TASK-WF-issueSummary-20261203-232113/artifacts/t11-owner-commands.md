# Owner-run commands: the ruleset change for the approvers lists (issue 900, Task 11)

Status: written, not run. The session that wrote this file ran none of these commands and made no write to GitHub (MF-1). Every command below is for the repository owner to run.

Form chosen: Form A, the branch rulesets `protect-integration` and `protect-master` set `require_code_owner_review` to `true` and `required_approving_review_count` to `1`. The owner's answer ("Required code-owner review with a count of 1 (Form A)") was relayed in chat by the coordinator on 2026-12-04; it is not recorded on disk. Form B (a separate path-restriction ruleset) was not chosen, so there is no create (POST) command.

Evidence: `./artifacts/t1-ruleset-test.md` (the owner's run of 2026-12-04 on a public scratch repository on a personal account, not on the organization). It shows: count 0 does not enforce the code-owner review (list and CODEOWNERS pull requests merged with no review); count 1 blocks the list and CODEOWNERS pull requests; the admin bypass (Repository admin role, mode `pull_request`) merged both without any review; Form B was refused by GitHub on that repository (push rules need an organization-owned repository). It also shows that with count 1 a pull request that changes only another path is blocked too, so the rule is not limited to the list path, and that the test cannot tell the code-owner requirement from the count of 1 (the author was the owner himself, and no second reviewer took part).

## What each command does, and what to expect

After the two PUT commands, every pull request to `integration` or `master` needs one approving review. A pull request that changes `.github/issue-watch-approvers/` or `.github/CODEOWNERS` is meant to need the review of the code owner `@ironbelly` (the scratch test saw it blocked, but could not tell this requirement from the count of 1). The author of a pull request cannot approve it, so a change by one person needs a second reviewer or the admin bypass. Run them only after the pull request that adds the list files and `.github/CODEOWNERS` has been merged into `integration` (before that, CODEOWNERS does not exist on the branch).

## 1. Find the ruleset ids

```bash
gh api repos/IronbellyOrg/IronClaude/rulesets --jq '.[] | [.id, .name, .enforcement] | @tsv'
```

Note the id printed for `protect-integration` and for `protect-master`. Use them in place of `<id>` below. Both rulesets exist, so each change is a PUT (an update), not a POST (a create).

## 2. Update the two rulesets

`PKG` is the plan package folder. Use `.dev/tasks/done/TASK-WF-issueSummary-20261203-232113` instead when the package has been archived. Run the commands from the repository root of a checkout that holds the package.

```bash
PKG=.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113
gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id of protect-integration> --input "$PKG/artifacts/protect-integration.json"
gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id of protect-master> --input "$PKG/artifacts/protect-master.json"
```

The two body files in `artifacts/` are copies of `.github/rulesets/protect-integration.json` and `.github/rulesets/protect-master.json` as changed by this plan (the only differences from the old files are `required_approving_review_count` 0 to 1, `require_code_owner_review` false to true and `dismiss_stale_reviews_on_push` false to true; the last one was added after a review of pull request 1212, so that an approved list change cannot be edited by a later push). Do the integration ruleset first, then master, as `docs/developer-guide/branch-protection.md` does.

## 3. Read each ruleset back

```bash
gh api repos/IronbellyOrg/IronClaude/rulesets/<id of protect-integration> --jq '{enforcement, rules}'
gh api repos/IronbellyOrg/IronClaude/rulesets/<id of protect-master> --jq '{enforcement, rules}'
```

`enforcement` must be `active`. In `rules`, the `pull_request` rule must show `required_approving_review_count` 1 and `require_code_owner_review` true, `dismiss_stale_reviews_on_push` true, and `require_last_push_approval` and `required_review_thread_resolution` both false, and the `deletion` and `non_fast_forward` rules must be there. GitHub may add the default parameters listed in `GITHUB_RULE_DEFAULTS` (`scripts/apply_org_rulesets.py` lines 123-130: `allowed_merge_methods`, `dismissal_restriction`, `require_extra_approval_for_unattributed_changes`, `required_reviewers`), each with its default value; those are not a mismatch. Any other difference is. After the read-back, also run the check commands of `docs/developer-guide/branch-protection.md` (the `rules/branches/master` and `rules/branches/integration` lists must still print `deletion`, `non_fast_forward` and `pull_request`).

## 4. Why `scripts/apply_org_rulesets.py` is not used for this change

The script only creates and never updates (`docs/developer-guide/branch-protection-multi-repo.md`). Three places in `scripts/apply_org_rulesets.py` make it refuse this repository:

- Lines 640-642 define `PROTECTED_RULESET_IDS` (28081842, 28081844, 28081845), "the IronClaude rulesets. The script never names these ids in any call: a repo that lists one of them is refused", and lines 682-683 add the problem "repo lists a ruleset id this script never touches".
- Lines 699-701 (`_check_same_name`): a ruleset that already has the name of a rendered body is skipped only when it equals that body, and any other adds a problem.
- Lines 859-860: any problem stops `--apply`.

## 5. Other-repos templates that changed (MF-3)

`.github/rulesets/other-repos/protect-main.json` changed in the same three parameters, because `tests/docs/test_branch_protection_rulesets.py` derives it from `protect-master.json`. `.github/rulesets/other-repos/protect-main-mirror.json` did not change (it has no `pull_request` rule). `.github/rulesets/other-repos/protect-aidev02.json` does not exist. These files are templates in this repository only: nothing in this plan applies them to another owner's repository, and a repo that later receives `protect-main.json` (or any branch ruleset rendered by `scripts/apply_org_rulesets.py`, which renders from `protect-master.json`) will then need one approving review for every pull request; its code-owner part has an effect only if that repo has a CODEOWNERS file.

## 6. Roll back

Put the old values back with a PUT of the old file (`git show <commit before this change>:.github/rulesets/protect-master.json`, and the same for integration, saved to a temporary file and sent with `--input`), or, for an emergency, turn the ruleset off and on as the "Break glass" section of `docs/developer-guide/branch-protection.md` shows. Comment on the tracking issue with who, when and why.
