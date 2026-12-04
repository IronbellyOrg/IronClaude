diff --git a/.github/rulesets/protect-master.json b/.github/rulesets/protect-master.json
index 2a236e654..9591c0761 100644
--- a/.github/rulesets/protect-master.json
+++ b/.github/rulesets/protect-master.json
@@ -12,9 +12,9 @@
     {
       "type": "pull_request",
       "parameters": {
-        "required_approving_review_count": 0,
+        "required_approving_review_count": 1,
         "dismiss_stale_reviews_on_push": false,
-        "require_code_owner_review": false,
+        "require_code_owner_review": true,
         "require_last_push_approval": false,
         "required_review_thread_resolution": false
       }

diff --git a/.github/rulesets/protect-integration.json b/.github/rulesets/protect-integration.json
index c6d16bfab..4494fd253 100644
--- a/.github/rulesets/protect-integration.json
+++ b/.github/rulesets/protect-integration.json
@@ -12,9 +12,9 @@
     {
       "type": "pull_request",
       "parameters": {
-        "required_approving_review_count": 0,
+        "required_approving_review_count": 1,
         "dismiss_stale_reviews_on_push": false,
-        "require_code_owner_review": false,
+        "require_code_owner_review": true,
         "require_last_push_approval": false,
         "required_review_thread_resolution": false
       }

diff --git a/.github/rulesets/other-repos/protect-main.json b/.github/rulesets/other-repos/protect-main.json
index d7555a18a..2a5ab2455 100644
--- a/.github/rulesets/other-repos/protect-main.json
+++ b/.github/rulesets/other-repos/protect-main.json
@@ -12,9 +12,9 @@
     {
       "type": "pull_request",
       "parameters": {
-        "required_approving_review_count": 0,
+        "required_approving_review_count": 1,
         "dismiss_stale_reviews_on_push": false,
-        "require_code_owner_review": false,
+        "require_code_owner_review": true,
         "require_last_push_approval": false,
         "required_review_thread_resolution": false
       }

diff --git a/tests/docs/test_branch_protection_rulesets.py b/tests/docs/test_branch_protection_rulesets.py
index c3b6c1d1a..6e17f5109 100644
--- a/tests/docs/test_branch_protection_rulesets.py
+++ b/tests/docs/test_branch_protection_rulesets.py
@@ -95,7 +95,10 @@ def test_branch_rulesets(name, ref):
         "pull_request",
     ]
     pr = next(r for r in data["rules"] if r["type"] == "pull_request")
-    assert pr["parameters"]["required_approving_review_count"] == 0
+    # Issue 900: one approving review, and it must come from the code owner of a
+    # protected path (the issue-watch approvers lists and CODEOWNERS).
+    assert pr["parameters"]["required_approving_review_count"] == 1
+    assert pr["parameters"]["require_code_owner_review"] is True
 
 
 def test_tag_ruleset():
@@ -149,7 +152,8 @@ def test_other_repos_full_role_derived():
         ]
         assert data["bypass_actors"] == [_ADMIN_PR_BYPASS]
         pr = next(r for r in data["rules"] if r["type"] == "pull_request")
-        assert pr["parameters"]["required_approving_review_count"] == 0
+        assert pr["parameters"]["required_approving_review_count"] == 1
+        assert pr["parameters"]["require_code_owner_review"] is True
 
 
 def test_other_repos_mirror_derived():

diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index c460dacbd..77132c0f5 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -8,15 +8,16 @@ To put the same rulesets on another repo of an organization, see [Branch Protect
 
 | Ruleset | File | Target | Rules |
 |---|---|---|---|
-| `protect-master` | `.github/rulesets/protect-master.json` | `refs/heads/master` | `deletion`, `non_fast_forward`, `pull_request` (0 approvals) |
+| `protect-master` | `.github/rulesets/protect-master.json` | `refs/heads/master` | `deletion`, `non_fast_forward`, `pull_request` (1 approving review; code-owner review required) |
 | `protect-integration` | `.github/rulesets/protect-integration.json` | `refs/heads/integration` | the same three rules |
 | `protect-release-tags` | `.github/rulesets/protect-release-tags.json` | `refs/tags/v*` | `deletion`, `non_fast_forward`, `update` |
 
-- Nobody can push straight to `master` or `integration`, force push over them or delete them. Every change arrives through a pull request, which a person or an automation may merge (zero approvals are required).
+- Nobody can push straight to `master` or `integration`, force push over them or delete them. Every change arrives through a pull request, which needs one approving review before a person or an automation may merge it (issue 900 raised this from zero approvals).
+- The issue watcher reads each project's approvers list from `.github/issue-watch-approvers/<project>.txt` on `integration`. `.github/CODEOWNERS` names `@ironbelly` as the code owner of that folder and of `CODEOWNERS` itself, and the two branch rulesets set `require_code_owner_review` to true, so a pull request that changes a list or `CODEOWNERS` is meant to need the code owner's review. The scratch test of 2026-12-04 saw such a pull request blocked, but it could not tell the code-owner requirement from the count of 1, because a pull request that changed another path was blocked in the same way, and count 0 with the code-owner requirement blocked nothing. A pull request that changes any other path needs one approving review from a person with write access. The author of a pull request cannot approve it, so a change by a single person needs a second reviewer or the admin bypass below.
 - Merging `master` into `integration` is a pull request too.
 - Release tags can be created (`git push origin vX.Y.Z` still works) but never deleted, rewritten (`non_fast_forward`) or moved to another commit, forward or backward (`update`). There is deliberately no creation rule. The admin cannot bypass these rules either: the tag ruleset has no bypass actor.
 - `protect-master` names `refs/heads/master` explicitly. Do not use `~DEFAULT_BRANCH`: the default branch is `integration`, so the token would protect the wrong branch.
-- The two branch rulesets have one bypass actor: the Repository admin role (`actor_id` 5) in `pull_request` mode. It lets an admin merge a pull request that is blocked by a rule, and a direct push stays refused. Anything that runs under the admin login can use it, so a person uses it and records it (see Break glass). The tag ruleset has no bypass.
+- The two branch rulesets have one bypass actor: the Repository admin role (`actor_id` 5) in `pull_request` mode. It lets an admin merge a pull request that is blocked by a rule, and a direct push stays refused. Anything that runs under the admin login can use it, so a person uses it and records it (see Break glass). The admin bypass also skips the code-owner review, so the protection of the approvers lists holds against every account except an admin; a test of 2026-12-04 on a public scratch repository (issue 900, plan Task 1) showed an admin merging a list change and a CODEOWNERS change with `gh pr merge --admin` and no review at all. The tag ruleset has no bypass.
 
 ## Apply (repository admin only)
 
@@ -70,7 +71,7 @@ Six more public IronbellyOrg repositories get the same kind of protection for th
 
 | File | Role | Rules |
 |---|---|---|
-| `.github/rulesets/other-repos/protect-main.json` | full | `deletion`, `non_fast_forward`, `pull_request` (0 approvals) on `refs/heads/main` |
+| `.github/rulesets/other-repos/protect-main.json` | full | `deletion`, `non_fast_forward`, `pull_request` (1 approving review; code-owner review required) on `refs/heads/main`. It is derived from `protect-master.json`, so it changed with it (issue 900); the code-owner part has an effect only in a repo that has a CODEOWNERS file |
 | `.github/rulesets/other-repos/protect-main-mirror.json` | mirror | `deletion`, `non_fast_forward` on `refs/heads/main`; no pull request is required, so a fork can still fast-forward from its parent |
 | `.github/rulesets/other-repos/protect-aidev02.json` | full, one branch | the full role on `refs/heads/aidev02`; this file exists only on Clay's written yes for `aidev02` |
 
@@ -199,6 +200,10 @@ gh api --method DELETE repos/IronbellyOrg/$REPO/rulesets/$ID
 
 Comment on the tracking issue with who, when and why each time.
 
+## Apply the approvers-list change (issue 900, owner-run)
+
+The two branch rulesets already exist on GitHub with 0 approvals and no code-owner review, and changing the JSON files in this repository does not change them. `scripts/apply_org_rulesets.py` cannot update them: it refuses a repository that lists the IronClaude ruleset ids and a same-name ruleset that differs from the rendered one. The owner runs the commands that the issue 900 plan package keeps in `artifacts/t11-owner-commands.md` (in `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/`, or in `.dev/tasks/done/` once the package is archived): for each existing branch ruleset one `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input <file>`, then a read-back `gh api repos/IronbellyOrg/IronClaude/rulesets/<id>` whose `rules` and `enforcement` must match the file. The session that wrote the change runs none of them. Run them only after the list files and `.github/CODEOWNERS` are on `integration`; from then on every pull request needs one approving review, so expect a second reviewer or the admin bypass for each change.
+
 ## Tests
 
-`tests/docs/test_branch_protection_rulesets.py` pins the three JSON files and the files in `.github/rulesets/other-repos/` (targets, rule types, zero approvals, bypass actor) and the commands on this page. Changing a ruleset means changing its JSON, this page and that test together, then applying the new JSON with `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input <file>`.
+`tests/docs/test_branch_protection_rulesets.py` pins the three JSON files and the files in `.github/rulesets/other-repos/` (targets, rule types, one approving review with code-owner review, bypass actor) and the commands on this page. Changing a ruleset means changing its JSON, this page and that test together, then applying the new JSON with `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input <file>`.

diff --git a/docs/developer-guide/branch-protection-multi-repo.md b/docs/developer-guide/branch-protection-multi-repo.md
index 3bbf12d6a..d0a9d176c 100644
--- a/docs/developer-guide/branch-protection-multi-repo.md
+++ b/docs/developer-guide/branch-protection-multi-repo.md
@@ -6,6 +6,8 @@ How to put the rulesets of [Branch Protection](branch-protection.md) on another
 
 The script checks one repo and prints a dry run that writes nothing. With `--apply --confirm <digest>` and `--out` it saves `<repo>-before.json` and creates the listed rulesets that are not already present, reading each back. A ruleset of the same name is skipped only when it equals the listed one; otherwise the run refuses. It never posts the comment, never edits or deletes a ruleset, never changes classic branch protection, refuses the upstream organization and has no default `--org`.
 
+What it renders (issue 900): every branch ruleset is `.github/rulesets/protect-master.json` with the name and ref changed, and that file now asks for one approving review and for code-owner review. A repo that gets these rulesets then needs a second reviewer (or the admin bypass) for every pull request, and the code-owner part has an effect only in a repo that has a CODEOWNERS file. Changing the two existing IronClaude branch rulesets is not done with this script; it cannot update an existing ruleset, so the owner runs the update (PUT) commands described in [Branch Protection](branch-protection.md#apply-the-approvers-list-change-issue-900-owner-run). The change of issue 900 is not applied to any other repo.
+
 You choose the repo, read the dry run, check the release workflows, hooks, keys and installed apps, run the apply, comment on issue 838 and roll back if needed. A dry run changes nothing; an `--apply` run that does not refuse is a live write to the repo you name.
 
 ## Variables

diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t11-owner-commands.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t11-owner-commands.md
new file mode 100644
index 000000000..48718c309
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t11-owner-commands.md
@@ -0,0 +1,56 @@
+# Owner-run commands: the ruleset change for the approvers lists (issue 900, Task 11)
+
+Status: written, not run. The session that wrote this file ran none of these commands and made no write to GitHub (MF-1). Every command below is for the repository owner to run.
+
+Form chosen: Form A, the branch rulesets `protect-integration` and `protect-master` set `require_code_owner_review` to `true` and `required_approving_review_count` to `1`. The owner's answer ("Required code-owner review with a count of 1 (Form A)") was relayed in chat by the coordinator on 2026-12-04; it is not recorded on disk. Form B (a separate path-restriction ruleset) was not chosen, so there is no create (POST) command.
+
+Evidence: `./artifacts/t1-ruleset-test.md` (the owner's run of 2026-12-04 on a public scratch repository on a personal account, not on the organization). It shows: count 0 does not enforce the code-owner review (list and CODEOWNERS pull requests merged with no review); count 1 blocks the list and CODEOWNERS pull requests; the admin bypass (Repository admin role, mode `pull_request`) merged both without any review; Form B was refused by GitHub on that repository (push rules need an organization-owned repository). It also shows that with count 1 a pull request that changes only another path is blocked too, so the rule is not limited to the list path, and that the test cannot tell the code-owner requirement from the count of 1 (the author was the owner himself, and no second reviewer took part).
+
+## What each command does, and what to expect
+
+After the two PUT commands, every pull request to `integration` or `master` needs one approving review. A pull request that changes `.github/issue-watch-approvers/` or `.github/CODEOWNERS` is meant to need the review of the code owner `@ironbelly` (the scratch test saw it blocked, but could not tell this requirement from the count of 1). The author of a pull request cannot approve it, so a change by one person needs a second reviewer or the admin bypass. Run them only after the pull request that adds the list files and `.github/CODEOWNERS` has been merged into `integration` (before that, CODEOWNERS does not exist on the branch).
+
+## 1. Find the ruleset ids
+
+```bash
+gh api repos/IronbellyOrg/IronClaude/rulesets --jq '.[] | [.id, .name, .enforcement] | @tsv'
+```
+
+Note the id printed for `protect-integration` and for `protect-master`. Use them in place of `<id>` below. Both rulesets exist, so each change is a PUT (an update), not a POST (a create).
+
+## 2. Update the two rulesets
+
+`PKG` is the plan package folder. Use `.dev/tasks/done/TASK-WF-issueSummary-20261203-232113` instead when the package has been archived. Run the commands from the repository root of a checkout that holds the package.
+
+```bash
+PKG=.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113
+gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id of protect-integration> --input "$PKG/artifacts/protect-integration.json"
+gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id of protect-master> --input "$PKG/artifacts/protect-master.json"
+```
+
+The two body files in `artifacts/` are copies of `.github/rulesets/protect-integration.json` and `.github/rulesets/protect-master.json` as changed by this plan (the only differences from the old files are `required_approving_review_count` 0 to 1 and `require_code_owner_review` false to true). Do the integration ruleset first, then master, as `docs/developer-guide/branch-protection.md` does.
+
+## 3. Read each ruleset back
+
+```bash
+gh api repos/IronbellyOrg/IronClaude/rulesets/<id of protect-integration> --jq '{enforcement, rules}'
+gh api repos/IronbellyOrg/IronClaude/rulesets/<id of protect-master> --jq '{enforcement, rules}'
+```
+
+`enforcement` must be `active`. In `rules`, the `pull_request` rule must show `required_approving_review_count` 1 and `require_code_owner_review` true, with `dismiss_stale_reviews_on_push`, `require_last_push_approval` and `required_review_thread_resolution` all false, and the `deletion` and `non_fast_forward` rules must be there. GitHub may add the default parameters listed in `GITHUB_RULE_DEFAULTS` (`scripts/apply_org_rulesets.py` lines 123-130: `allowed_merge_methods`, `dismissal_restriction`, `require_extra_approval_for_unattributed_changes`, `required_reviewers`), each with its default value; those are not a mismatch. Any other difference is. After the read-back, also run the check commands of `docs/developer-guide/branch-protection.md` (the `rules/branches/master` and `rules/branches/integration` lists must still print `deletion`, `non_fast_forward` and `pull_request`).
+
+## 4. Why `scripts/apply_org_rulesets.py` is not used for this change
+
+The script only creates and never updates (`docs/developer-guide/branch-protection-multi-repo.md`). Three places in `scripts/apply_org_rulesets.py` make it refuse this repository:
+
+- Lines 640-642 define `PROTECTED_RULESET_IDS` (28081842, 28081844, 28081845), "the IronClaude rulesets. The script never names these ids in any call: a repo that lists one of them is refused", and lines 682-683 add the problem "repo lists a ruleset id this script never touches".
+- Lines 699-701 (`_check_same_name`): a ruleset that already has the name of a rendered body is skipped only when it equals that body, and any other adds a problem.
+- Lines 859-860: any problem stops `--apply`.
+
+## 5. Other-repos templates that changed (MF-3)
+
+`.github/rulesets/other-repos/protect-main.json` changed in the same two parameters, because `tests/docs/test_branch_protection_rulesets.py` derives it from `protect-master.json`. `.github/rulesets/other-repos/protect-main-mirror.json` did not change (it has no `pull_request` rule). `.github/rulesets/other-repos/protect-aidev02.json` does not exist. These files are templates in this repository only: nothing in this plan applies them to another owner's repository, and a repo that later receives `protect-main.json` (or any branch ruleset rendered by `scripts/apply_org_rulesets.py`, which renders from `protect-master.json`) will then need one approving review for every pull request; its code-owner part has an effect only if that repo has a CODEOWNERS file.
+
+## 6. Roll back
+
+Put the old values back with a PUT of the old file (`git show <commit before this change>:.github/rulesets/protect-master.json`, and the same for integration, saved to a temporary file and sent with `--input`), or, for an emergency, turn the ruleset off and on as the "Break glass" section of `docs/developer-guide/branch-protection.md` shows. Comment on the tracking issue with who, when and why.

diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t1-ruleset-test.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t1-ruleset-test.md
new file mode 100644
index 000000000..e31fa31d6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t1-ruleset-test.md
@@ -0,0 +1,41 @@
+# Task 1: live test of the two ruleset forms (issue 900)
+
+Source: `./t1-ruleset-test-output.txt` (run by the owner on 2026-12-04 with `./t1-ruleset-test.sh`; this session ran nothing against GitHub). Line numbers below are lines of that output file.
+
+## Test conditions (read these first)
+
+- Scratch repository `ironbelly/t1-ruleset-scratch`: public, default branch `main`, on a **personal account**, not on the organization `IronbellyOrg` (output line 3-4: the organization lookup answered 404). The plan asked for a repository "on the same plan as IronbellyOrg/IronClaude"; this one is not, so everything below is evidence about a personal public repository only.
+- The pull request author was the owner `ironbelly`, who is also the CODEOWNERS owner and the repository admin. GitHub does not let an author approve their own pull request, and no second reviewer took part. So no run in this test shows a pull request that the code owner reviewed and then merged.
+- Each round used one ruleset on `main`: the `pull_request` rule with `require_code_owner_review` true and a bypass actor Repository admin role (`actor_id` 5, mode `pull_request`), as in `protect-master.json`. CODEOWNERS held `/approvers/ @ironbelly` and `/.github/CODEOWNERS @ironbelly`.
+
+## Form A, `required_approving_review_count` 0
+
+- GitHub accepted the ruleset (line 18-19, id 28767505).
+- A pull request that changes only the list folder: **merged without any review** (line 30).
+- A pull request that changes only another path: merged (line 41).
+- A pull request that changes only `.github/CODEOWNERS`: **merged without any review** (line 52).
+- Result: with count 0, `require_code_owner_review` true did **not** block anything. Count 0 does not enforce it. (Line 28, 39, 50: merge state CLEAN, no review decision.)
+
+## Form A, `required_approving_review_count` 1
+
+- GitHub accepted the ruleset (line 57-58, id 28767564).
+- Pull request changing only the list folder: **blocked** (state BLOCKED, review required; plain merge refused, line 67-72).
+- Pull request changing only `.github/CODEOWNERS`: **blocked** (line 97-102).
+- Pull request changing only another path (`other/file.txt`): **also blocked**, same state and same refusal (line 83-88). So with count 1 the rule is **not limited to the list path**: every pull request on the branch needs one approving review. The 0-review merge of another path that the plan hoped for did not happen.
+- Not shown by this test: whether it is the code-owner requirement or only the count of 1 that blocks the list and CODEOWNERS pull requests. The other-path pull request was blocked the same way, so the evidence cannot separate the two. (Reading GitHub's documented behaviour, a code-owner review would be needed for the list change as well, but this test did not observe it.)
+- Admin bypass: `gh pr merge --admin` **merged** the list pull request (line 74) and the CODEOWNERS pull request (line 104) without any review. The admin role bypass skips both the count and the code-owner requirement.
+
+## Form B (a push ruleset with `file_path_restriction`)
+
+- GitHub **refused** to create it: HTTP 422 `Validation Failed`, errors `Source public repos cannot have push rules` and `Source only org-owned repos can have push rules` (line 109-110).
+- Not tested: whether an organization-owned repository (the real one, `IronbellyOrg/IronClaude`) accepts it; this repository could not tell, because it is public and personal. Pull requests under Form B were not run. A push ruleset also acts on pushes, not on pull request merges, so how it would treat an admin or a merge through the web is unknown.
+
+## Admin bypass, both forms
+
+Form A: an admin merged both protected pull requests with `--admin` (above). Form B: not tested.
+
+## Recommendation
+
+Use Form A with `required_approving_review_count` 1 and `require_code_owner_review` true, which is the owner's choice already, and the only form shown to be accepted and to block a list change. Count 0 does not work. State the cost plainly: it asks one approving review for every pull request into `integration` and `master`, not only for list changes, a single person cannot approve their own pull request, and the admin bypass still lets an admin merge a list change with no review (so the list is protected against every account except an admin).
+
+Form B is unproven for the real organization repository; test it there only if the owner wants a path-only rule that does not need a review on other changes.

diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/protect-master.json b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/protect-master.json
new file mode 100644
index 000000000..9591c0761
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/protect-master.json
@@ -0,0 +1,23 @@
+{
+  "name": "protect-master",
+  "target": "branch",
+  "enforcement": "active",
+  "conditions": {
+    "ref_name": { "include": ["refs/heads/master"], "exclude": [] }
+  },
+  "bypass_actors": [{ "actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request" }],
+  "rules": [
+    { "type": "deletion" },
+    { "type": "non_fast_forward" },
+    {
+      "type": "pull_request",
+      "parameters": {
+        "required_approving_review_count": 1,
+        "dismiss_stale_reviews_on_push": false,
+        "require_code_owner_review": true,
+        "require_last_push_approval": false,
+        "required_review_thread_resolution": false
+      }
+    }
+  ]
+}

diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/protect-integration.json b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/protect-integration.json
new file mode 100644
index 000000000..4494fd253
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/protect-integration.json
@@ -0,0 +1,23 @@
+{
+  "name": "protect-integration",
+  "target": "branch",
+  "enforcement": "active",
+  "conditions": {
+    "ref_name": { "include": ["refs/heads/integration"], "exclude": [] }
+  },
+  "bypass_actors": [{ "actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request" }],
+  "rules": [
+    { "type": "deletion" },
+    { "type": "non_fast_forward" },
+    {
+      "type": "pull_request",
+      "parameters": {
+        "required_approving_review_count": 1,
+        "dismiss_stale_reviews_on_push": false,
+        "require_code_owner_review": true,
+        "require_last_push_approval": false,
+        "required_review_thread_resolution": false
+      }
+    }
+  ]
+}


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Dependents of the changed ruleset files that are not edited in this task:
- scripts/apply_org_rulesets.py render_branch (line 69) builds every branch ruleset from protect-master.json; tests/org_rulesets/test_render.py (lines 18-20) pins protect-master.json and protect-integration.json to render_branch("master") and render_branch("integration"), and it passes with the two files equal apart from name and ref. The script itself is unchanged and is not used for this change (see ./artifacts/t11-owner-commands.md, section 4).
- .github/rulesets/other-repos/protect-main.json (changed here) is derived from protect-master.json by tests/docs/test_branch_protection_rulesets.py test_other_repos_full_role_derived; protect-main-mirror.json is derived from protect-main.json minus its pull_request rule, so it is unchanged and its test passes; protect-aidev02.json does not exist.
- tests/org_rulesets/test_apply.py and test_checks.py use the rendered bodies through the same functions and pass unchanged.
- docs/developer-guide/branch-protection.md and branch-protection-multi-repo.md carry the wording (changed here); tests/org_rulesets/test_page.py pins the multi-repo page's gh api lines to the variables or a placeholder and passes.
- The live rulesets on GitHub are not changed by this task; only the owner-run commands in ./artifacts/t11-owner-commands.md change them.
- Task 12 (docs) and Task 13 (draft issue) cite the owner commands file.
Round 2 additions: artifacts/t1-ruleset-test.md (new, from the owner's run), artifacts/t1-ruleset-test.sh and artifacts/t1-ruleset-test-output.txt (the script and its output), the reworded lines of t11-owner-commands.md (5 and 9) and of docs/developer-guide/branch-protection.md (16 and 20).
