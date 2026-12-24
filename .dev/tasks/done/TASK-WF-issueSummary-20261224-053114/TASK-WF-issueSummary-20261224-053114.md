---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-053114
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Require the Evidence guard check before a merge into integration

Source: ./source.md
Goal: A pull request into the integration branch cannot be merged normally unless the `Evidence guard` check succeeded, the tests pin that rule, and the guides say how it behaves and how the coordinator applies it.

## Constraints

- The owner's words (chat, 2026-12-24): "Oversized file check should stop merging".
- Scope set by the coordinator on 2026-12-24, narrower than the Source: only `.github/rulesets/protect-integration.json` changes. `.github/rulesets/protect-staging.json` and `.github/rulesets/protect-master.json` stay as they are, because the `Tests` workflow copies on those two branches have no `Evidence guard` job and requiring it there would hold every pull request into them. `docs/developer-guide/branch-protection.md` says those two follow once a release has carried the job there.
- One required check: context `Evidence guard`, from GitHub Actions (app id 15368), not strict (the head need not be up to date with the base).
- `docs/developer-guide/release-procedure.md` may change only where it lets a merge-back go on with no checks, including the two phrases that depend on that exception (named in Task 4).
- No change to `.github/workflows/`, `scripts/`, `src/` or `.github/rulesets/other-repos/`. No write to a live ruleset: the coordinator applies it after the merge.

## Phase 1: The rule file requires the check

## Task 1: Add the required check to the integration ruleset and pin it in the ruleset tests

Covers: REQ-1736001

In `.github/rulesets/protect-integration.json` append, as the last item of `rules`, a rule of type `required_status_checks` whose `parameters` are `strict_required_status_checks_policy: false`, `do_not_enforce_on_create: false` and `required_status_checks: [{"context": "Evidence guard", "integration_id": 15368}]`. Keep the three existing rules and the admin bypass actor unchanged.

Three tests read this file and must follow it (M1):

- `tests/identity/test_github_files_and_floors.py`: `test_every_role_value_has_its_ruleset_file` compares `render_branch(value)` with each role's file, so it leaves the `required_status_checks` rule out of the development role's file body for that comparison (M1).
- `tests/docs/test_branch_protection_rulesets.py`: `test_branch_rulesets` expects the fourth rule, with its exact parameters, only for the development role's file (`protect-` plus `roles(_REPO)["development"]`), and three rules for the other two. `test_owner_command_body_files_are_the_shipped_rulesets` compares historical copies that predate the rule, so it leaves the `required_status_checks` rule out of the shipped body before comparing and does not edit any historical copy.
- `tests/org_rulesets/test_render.py`: `test_branch_bodies_equal_the_files` compares `render_branch("integration")` (master's rules, used for other repositories) with the file, so it leaves the `required_status_checks` rule out of the file body for that one comparison.

Acceptance criteria:
- `protect-integration.json` holds exactly the four rule types `deletion`, `non_fast_forward`, `pull_request` and `required_status_checks`, the last with the parameters above, and its bypass actor is unchanged.
- `protect-staging.json`, `protect-master.json`, the files under `.github/rulesets/other-repos/` and `scripts/apply_org_rulesets.py` (`render_branch`, called by `plan_bodies`) are unchanged.
- The ruleset test fails if the development file loses the check, turns strict on, names another context or app, or if staging or master gains the rule.
- `uv run pytest tests/docs/test_branch_protection_rulesets.py tests/org_rulesets/ tests/identity/test_github_files_and_floors.py` passes (M1).

## Phase 2: The check reports

## Task 2: Pin in the workflow test that the job reports on every pull request into integration

Depends on: Task 1

Covers: REQ-1736002

Add one test to `tests/evidence/test_ci_evidence_guard.py`, which already loads `.github/workflows/test.yml` as `TEXT` and the job as `JOB`. It asserts: the workflow's `pull_request` trigger has the single key `branches` (no `paths`, `paths-ignore` or `types` filter) and that list holds the development role (`superclaude.cli.branch_roles.roles(ROOT)["development"]`); the job has no `needs` (a job skipped because another failed would count as passing); and the job `name` equals the context required by `.github/rulesets/protect-<development>.json`. YAML reads the key `on` as the boolean `True`. The existing test `test_the_job_checks_out_the_whole_history_and_uses_no_secret` already asserts the job has no `if`, and `test_only_a_protected_branch_of_this_repository_is_skipped` already shows that a merge-back head exits 0 and a fork head is scanned, so add nothing for those.

Acceptance criteria:
- The new test fails if the trigger gains a path or type filter, drops the development branch, the job gains `needs`, or the job name and the required context differ.
- `.github/workflows/test.yml` is unchanged.
- `uv run pytest tests/evidence/test_ci_evidence_guard.py` passes.

## Phase 3: The branch protection guide

## Task 3: Describe the required check, its way out and how to apply it

Depends on: Task 1

Covers: REQ-1736001, REQ-1736003

Edit `docs/developer-guide/branch-protection.md`:

- In the "What is protected" table, the `protect-integration` row names the fourth rule; the `protect-staging` row no longer reads as if it had the same rules as integration.
- Add a section `## The required check on the development branch` before `## Apply (repository admin only)` saying, in plain sentences:
  - The check is `Evidence guard` from GitHub Actions, not strict. A missing, pending, failed or cancelled result blocks a normal merge. Admins can still bypass the rules through a pull request, including this check, so read `gh pr checks <n> --repo IronbellyOrg/IronClaude` before using the bypass.
  - The staging and release branches do not require it yet: their copies of `.github/workflows/test.yml` have no such job. They follow once a release has carried the job there.
  - Why it reports on every pull request into the development branch: `Tests` runs on `pull_request` with no path or type filter, and the job has no `if` and no `needs`. A merge-back from the release branch gets the job from the merge of its head into the development branch, and its scan step exits 0. A fork's pull request runs the same job with read-only access and no secret, and is scanned.
  - When no result appears, and the way out: a merge conflict (no run; resolve it); a `[skip ci]` marker in the head commit message (push a commit without it); the base changed to the development branch from a branch `Tests` does not list (the default event types do not include that edit; push a commit, or close and reopen); a fork run or a pull request opened by a workflow waiting for approval (a person with write access approves the run); a last run that started before the job existed (push, or close and reopen; a re-run reuses the old merge commit).
  - A cancelled or failed run: the workflow has no `concurrency` group, so a newer run does not cancel it. Re-run it within 30 days with `gh run rerun <run-id> --failed --repo IronbellyOrg/IronClaude`; after that push a commit or close and reopen; the admin bypass is the last way.
  - Limit: the workflow and the check code come from the pull request's own merge commit, so review is what stops a pull request from weakening its own check.
  - Apply after the merge (the coordinator, repository admin), from a checkout of the merged development branch: `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/28081844 --input .github/rulesets/protect-integration.json`, then read back with `gh api repos/IronbellyOrg/IronClaude/rules/branches/integration --jq '.[].type'` (prints the four types) and `gh api repos/IronbellyOrg/IronClaude/rulesets/28081844 --jq '{enforcement, bypass_actors, checks: [.rules[] | select(.type == "required_status_checks") | .parameters]}'`. Before applying, look at the open pull requests into the development branch for one with no `Evidence guard` result, and apply only after one `Evidence guard` success from app 15368 has been observed there; record merge-back and fork reporting as not yet observed (M2). To undo, send the file again without that rule.
- In `## Check`, say that the integration branch check also prints `required_status_checks`.
- In "Set up the staging branch", say that `scripts/staging_parity.py` prints `FAIL` for its `ruleset-rules` item while the three branches' rules differ, and for its `required-checks` item whenever any of them requires a status check (M3). Also (F1), since R5 and R6 require both items to pass, say in those two rows that neither step can pass while this holds.
- In step 1 of "Rename a branch role", say that a new development branch ruleset file also needs the required check rule, which `render_branch` does not produce.
- In `## Tests`, name the required check among what the test pins.

In `tests/docs/test_branch_protection_rulesets.py`, extend `test_guide_has_apply_and_check_commands` to assert the guide holds `Evidence guard` and the `PUT` command above.

Acceptance criteria:
- The guide states each point above, and nothing in it still says the three branch rulesets have the same rules.
- The guide keeps the headings and rows that `tests/identity/test_ci_trial_workflow.py`, `tests/org_rulesets/test_page.py` and `tests/docs/test_branch_protection_rulesets.py` read.
- `uv run pytest tests/docs/test_branch_protection_rulesets.py tests/org_rulesets/test_page.py tests/identity/` passes.

## Phase 4: The release guide

## Task 4: Remove the merge-back exception for missing checks

Covers: REQ-1736002

In `docs/developer-guide/release-procedure.md`:

- Step 5: replace the sentence that lets the merge-back go on when `gh pr checks` prints "no checks reported". The new text says to stop at the first failure, and that "no checks reported" is not a pass: the development branch requires `Evidence guard`, so repeat the command until it lists that check.
- The sentence after it ends "and `<development>`'s ruleset does not require one", which becomes false. Correct only that clause (the merge command does not wait for checks).
- Step 4 ends a sentence with ", and do not apply the no-checks rule of Step 5 here", which would point at a removed rule. Delete only that trailing clause.

Acceptance criteria:
- No text in the guide lets a pull request be merged with no checks, and no text says the development branch's ruleset requires none.
- Nothing else in the file changes.
- `uv run pytest tests/docs/test_release_procedure.py` passes.
