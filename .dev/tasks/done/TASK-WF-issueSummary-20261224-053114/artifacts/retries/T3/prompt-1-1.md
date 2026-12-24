e2de124be1a5117081abf69324db0d343541b338
Review one task for spec compliance.

Task brief: ## Task 3: Describe the required check, its way out and how to apply it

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
T3.AC1: The guide states each point above, and nothing in it still says the three branch rulesets have the same rules.
T3.AC2: The guide keeps the headings and rows that `tests/identity/test_ci_trial_workflow.py`, `tests/org_rulesets/test_page.py` and `tests/docs/test_branch_protection_rulesets.py` read.
T3.AC3: `uv run pytest tests/docs/test_branch_protection_rulesets.py tests/org_rulesets/test_page.py tests/identity/` passes.
Global constraints: - The owner's words (chat, 2026-12-24): "Oversized file check should stop merging".
- Scope set by the coordinator on 2026-12-24, narrower than the Source: only `.github/rulesets/protect-integration.json` changes. `.github/rulesets/protect-staging.json` and `.github/rulesets/protect-master.json` stay as they are, because the `Tests` workflow copies on those two branches have no `Evidence guard` job and requiring it there would hold every pull request into them. `docs/developer-guide/branch-protection.md` says those two follow once a release has carried the job there.
- One required check: context `Evidence guard`, from GitHub Actions (app id 15368), not strict (the head need not be up to date with the base).
- `docs/developer-guide/release-procedure.md` may change only where it lets a merge-back go on with no checks, including the two phrases that depend on that exception (named in Task 4).
- No change to `.github/workflows/`, `scripts/`, `src/` or `.github/rulesets/other-repos/`. No write to a live ruleset: the coordinator applies it after the merge.
Start sha: e2de124be1a5117081abf69324db0d343541b338
Diff against the start snapshot: 
diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index 3b32862c2..3d6ee12ae 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -11,8 +11,8 @@ To put the same rulesets on another repo of an organization, see [Branch Protect
 | Ruleset | File | Target | Rules |
 |---|---|---|---|
 | `protect-master` | `.github/rulesets/protect-master.json` | `refs/heads/master` | `deletion`, `non_fast_forward`, `pull_request` (1 approving review; code-owner review required; a push dismisses earlier approvals) |
-| `protect-integration` | `.github/rulesets/protect-integration.json` | `refs/heads/integration` | the same three rules |
-| `protect-staging` | `.github/rulesets/protect-staging.json` | `refs/heads/<name>`, where `<name>` is the staging value of the roles file | the same three rules; the file is applied by an admin when the staging branch is created, so it is not one of the three live rulesets until then |
+| `protect-integration` | `.github/rulesets/protect-integration.json` | `refs/heads/integration` | the same three rules, plus `required_status_checks` for the `Evidence guard` check (see "The required check on the development branch") |
+| `protect-staging` | `.github/rulesets/protect-staging.json` | `refs/heads/<name>`, where `<name>` is the staging value of the roles file | the three rules of `protect-master`; the file is applied by an admin when the staging branch is created, so it is not one of the three live rulesets until then |
 | `protect-release-tags` | `.github/rulesets/protect-release-tags.json` | `refs/tags/v*` | `deletion`, `non_fast_forward`, `update` |
 
 - Nobody can push straight to `master` or `integration`, force push over them or delete them. Every change arrives through a pull request, which needs one approving review before a person or an automation may merge it (issue 900 raised this from zero approvals).
@@ -22,6 +22,47 @@ To put the same rulesets on another repo of an organization, see [Branch Protect
 - `protect-master` names `refs/heads/master` explicitly. Do not use `~DEFAULT_BRANCH`: the default branch is `integration`, so the token would protect the wrong branch.
 - The two branch rulesets have one bypass actor: the Repository admin role (`actor_id` 5) in `pull_request` mode. It lets an admin merge a pull request that is blocked by a rule, and a direct push stays refused. Anything that runs under the admin login can use it, so a person uses it and records it (see Break glass). The admin bypass also skips the code-owner review, so the protection of the approvers lists holds against every account except an admin; a test of 2026-12-04 on a public scratch repository (issue 900, plan Task 1) showed an admin merging a list change and a CODEOWNERS change with `gh pr merge --admin` and no review at all. The tag ruleset has no bypass.
 
+## The required check on the development branch
+
+A pull request into `integration` needs a successful `Evidence guard` check from GitHub Actions before a normal merge. `Evidence guard` is the job in `.github/workflows/test.yml` that refuses oversized evidence files. A missing, pending, failed or cancelled result blocks the merge. The check is not strict: the head does not need to be up to date with the base. An admin can still bypass the rules through a pull request, and the bypass covers this check too, so read `gh pr checks <n> --repo IronbellyOrg/IronClaude` before using it.
+
+The staging and release branches do not require the check yet: their copies of `.github/workflows/test.yml` have no such job. They follow once a release has carried the job there.
+
+**Why every pull request into `integration` gets a result.** `Tests` runs on `pull_request` with no path or type filter, and the job has no `if` and no `needs`, so nothing skips it (`tests/evidence/test_ci_evidence_guard.py` pins this). A merge-back from the release branch gets the job from the merge of its head into `integration`, and its check step exits 0 for a protected branch of this repository. A pull request from a fork runs the same job with read-only access and no secret, and its commits are checked. No merge-back or fork pull request had run the job when the rule was written, so look at the first one.
+
+**When no result appears.**
+
+| Cause | Way out |
+|---|---|
+| The pull request has a merge conflict, so GitHub starts no run | Resolve the conflict |
+| The head commit message holds `[skip ci]` | Push a commit without it |
+| The base was changed to `integration` from a branch that `Tests` does not list; that edit starts no run | Push a commit, or close and reopen |
+| The run waits for approval (a fork contributor, or a pull request opened by a workflow with `GITHUB_TOKEN`) | A person with write access approves the run |
+| The last run started before the job existed | Push a commit, or close and reopen; a re-run reuses the old merge commit |
+
+**A cancelled or failed run.** The workflow has no `concurrency` group, so a newer run does not cancel an older one. Within 30 days, run it again with `gh run rerun <run-id> --failed --repo IronbellyOrg/IronClaude` (leave out `--failed` to run every job again, which also covers a cancelled one). After that, push a commit or close and reopen. The admin bypass is the last way.
+
+**Limit.** The workflow and the check code come from the pull request's own merge commit, so a pull request can change its own check. Review is what stops that.
+
+**Apply it (repository admin, after the change is on `integration`).** The coordinator does this. First:
+
+- Apply only after one successful `Evidence guard` from GitHub Actions (app id 15368) has been seen on a pull request into `integration`: `gh api repos/IronbellyOrg/IronClaude/commits/<head-sha>/check-runs --jq '.check_runs[] | select(.name == "Evidence guard") | [.app.id, .conclusion]'`.
+- List the open pull requests with no result, which the rule will hold until they get a new run: `gh pr list --repo IronbellyOrg/IronClaude --base integration --limit 200 --json number,statusCheckRollup --jq '.[] | select([.statusCheckRollup[] | select(.name == "Evidence guard")] | length == 0) | .number'`.
+
+Then, from a checkout of `integration` that holds the change, send the file and read it back:
+
+```bash
+gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/28081844 --input .github/rulesets/protect-integration.json
+gh api repos/IronbellyOrg/IronClaude/rules/branches/integration --jq '.[].type'
+gh api repos/IronbellyOrg/IronClaude/rulesets/28081844 --jq '{enforcement, bypass_actors, checks: [.rules[] | select(.type == "required_status_checks") | .parameters]}'
+```
+
+The second command prints `deletion`, `non_fast_forward`, `pull_request` and `required_status_checks`. The third shows `active`, the admin bypass and one check, `Evidence guard` with `integration_id` 15368, not strict. To undo, send the file again without that rule:
+
+```bash
+jq 'del(.rules[] | select(.type == "required_status_checks"))' .github/rulesets/protect-integration.json | gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/28081844 --input -
+```
+
 ## Apply (repository admin only)
 
 Before applying, confirm that no webhook, deploy key or GitHub App pushes to `master` or `integration`:
@@ -52,7 +93,7 @@ gh api repos/IronbellyOrg/IronClaude/rules/branches/master --jq '.[].type'
 gh api repos/IronbellyOrg/IronClaude/rules/branches/integration --jq '.[].type'
 ```
 
-The two branch checks must each print `deletion`, `non_fast_forward` and `pull_request`. Do not test a ruleset by pushing to, force pushing or deleting a real `master`, `integration` or release tag. To see a refusal, create a scratch ruleset on a throwaway branch name (for example `refs/heads/zz-ruleset-selftest`) with the same rules and push to that branch; delete the ruleset and the branch afterwards.
+The two branch checks must each print `deletion`, `non_fast_forward` and `pull_request`, and the `integration` one also prints `required_status_checks`. Do not test a ruleset by pushing to, force pushing or deleting a real `master`, `integration` or release tag. To see a refusal, create a scratch ruleset on a throwaway branch name (for example `refs/heads/zz-ruleset-selftest`) with the same rules and push to that branch; delete the ruleset and the branch afterwards.
 
 ## Break glass
 
@@ -72,7 +113,7 @@ To roll a ruleset back completely: `gh api --method DELETE repos/IronbellyOrg/Ir
 
 The roles file `.github/branch-roles.conf` names the development, staging and release branches. Old and new names can coexist, because the workflow lists and the safety lists only have to cover every name, so the steps below have no two-phase wait.
 
-1. Open a pull request into the development branch that edits the roles file; adds the new ruleset file `.github/rulesets/protect-<new name>.json` (the body `render_branch` in `scripts/apply_org_rulesets.py` produces for the new name); adds the new name to every `branches:` list of `test.yml`, `boundary-guard.yml` and `contract3-generator-constraint-lint.yml`; appends the new name to every line tagged `identity-floor`; raises the version stamp of both launch-level hooks; and re-pins the pre-push hook's sha256 in `tests/cli/test_install_hooks.py`. The tests in `tests/identity/` fail and name the file and the value when a role value is missing from a ruleset file, a workflow list or a tagged line.
+1. Open a pull request into the development branch that edits the roles file; adds the new ruleset file `.github/rulesets/protect-<new name>.json` (the body `render_branch` in `scripts/apply_org_rulesets.py` produces for the new name; a new development branch file also needs the `required_status_checks` rule, which `render_branch` does not produce); adds the new name to every `branches:` list of `test.yml`, `boundary-guard.yml` and `contract3-generator-constraint-lint.yml`; appends the new name to every line tagged `identity-floor`; raises the version stamp of both launch-level hooks; and re-pins the pre-push hook's sha256 in `tests/cli/test_install_hooks.py`. The tests in `tests/identity/` fail and name the file and the value when a role value is missing from a ruleset file, a workflow list or a tagged line.
 2. A person renames the remote branch by hand. Whether GitHub retargets open pull requests is not verified.
 3. A person applies the new ruleset and removes the old one by hand, because `scripts/apply_org_rulesets.py` never edits or deletes a ruleset. The default branch is a GitHub setting and is not held in the repo. Then run the commands under "Check" above for the new name.
 4. Run `superclaude install`, so `~/.claude/hooks` gets the new safety lists.
@@ -94,13 +135,15 @@ Preconditions: the slices that add the roles file, the staging ruleset file `.gi
 | R2 | Apply the staging ruleset and read it back (commands below) | the owner | yes (creating a ruleset) |
 | R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account), then close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request: a frozen run cannot ask a bot to review again, and the same pull request is never run twice. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open | the owner, only if needed | only the vendor settings, and those need the app owner |
 | R4 | Sign the GitHub CLI in as the owner's admin account (not the `maintain` account, whose role no scope can raise) and add the read scopes (`read:project` is for the `project-automations` item, which reads the organization project): `gh auth login -h github.com`, then `gh auth refresh -h github.com -s admin:org -s admin:repo_hook -s read:project` | the owner | yes (an admin login) |
-| R5 | As that admin account, on the machine that runs the agents, run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every item except `review-bots` and `ci-checks` must print `PASS`. Also run the two local checks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |
-| R6 | Run the proof pull request (next section). Then, as the same admin account, on the machine that runs the agents, `uv run python scripts/staging_parity.py --cut-from <sha> --pr <N>` must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |
+| R5 | As that admin account, on the machine that runs the agents, run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every item except `review-bots` and `ci-checks` must print `PASS`. Also run the two local checks below. This step cannot pass while only the development branch requires the `Evidence guard` check (see under the table) | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |
+| R6 | Run the proof pull request (next section). Then, as the same admin account, on the machine that runs the agents, `uv run python scripts/staging_parity.py --cut-from <sha> --pr <N>` must print `PARITY_OK items=21`. This step cannot pass while only the development branch requires the `Evidence guard` check (see under the table) | the agent for the pull request, the owner for the parity run | the parity run: yes |
 | R7 | Close the proof pull request, delete its branch, remove its project item, and paste the final parity output into the tracking issue | the agent (the owner if the guard refuses) | no |
 | R8 | Take the scopes R4 added back off the CLI: `gh auth refresh -h github.com -r admin:org -r admin:repo_hook -r read:project` (leave `read:project` out if the login already had it before R4), and sign in as the `maintain` account again | the owner | yes (the admin login) |
 
 The work is not finished until R6 prints `PARITY_OK items=21`, the evidence P1 to P8 below is recorded and R8 is done. The steps that need admin rights are R2, R4, R5, the parity run in R6, and R8.
 
+While only the development branch requires the `Evidence guard` check, R5 and R6 cannot pass: `scripts/staging_parity.py` prints `FAIL` for its `ruleset-rules` item while the three branches' rules differ, and for its `required-checks` item whenever any of them requires a status check.
+
 **R1 and R2, exact commands.** Run from a clean checkout of the development tip, in the repository root:
 
 ```bash
@@ -286,4 +329,4 @@ Status: applied by the owner on 2026-12-08. The coordinator read both live rules
 
 ## Tests
 
-`tests/docs/test_branch_protection_rulesets.py` pins the three JSON files and the files in `.github/rulesets/other-repos/` (targets, rule types, one approving review with code-owner review, bypass actor) and the commands on this page. Changing a ruleset means changing its JSON, this page and that test together, then applying the new JSON with `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input <file>`.
+`tests/docs/test_branch_protection_rulesets.py` pins the three JSON files and the files in `.github/rulesets/other-repos/` (targets, rule types, one approving review with code-owner review, bypass actor, and the required `Evidence guard` check of the development branch) and the commands on this page. Changing a ruleset means changing its JSON, this page and that test together, then applying the new JSON with `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input <file>`.
diff --git a/tests/docs/test_branch_protection_rulesets.py b/tests/docs/test_branch_protection_rulesets.py
index 0b2b7335a..cb6fc5255 100644
--- a/tests/docs/test_branch_protection_rulesets.py
+++ b/tests/docs/test_branch_protection_rulesets.py
@@ -171,6 +171,11 @@ def test_guide_has_apply_and_check_commands():
     assert "gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input" in text
     assert "rules/branches/master" in text
     assert "enforcement=disabled" in text
+    assert "Evidence guard" in text
+    assert (
+        "gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/28081844 "
+        "--input .github/rulesets/protect-integration.json"
+    ) in text
     for name in (*_BRANCH_FILES, "protect-release-tags"):
         assert f".github/rulesets/{name}.json" in text
 

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
