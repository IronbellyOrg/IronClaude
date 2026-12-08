diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t1-ruleset-test.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t1-ruleset-test.md
new file mode 100644
index 000000000..680cc3103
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
+- Each Form A round used one ruleset on `main`: the `pull_request` rule with `require_code_owner_review` true and a bypass actor Repository admin role (`actor_id` 5, mode `pull_request`), as in `protect-master.json`. The Form B round sent a ruleset of target `push` with bypass mode `always` and one `file_path_restriction` rule (script lines 146-150), and GitHub refused it. CODEOWNERS held `/approvers/ @ironbelly` and `/.github/CODEOWNERS @ironbelly`.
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
+- Not tested: whether an organization-owned repository (the real one, `IronbellyOrg/IronClaude`) accepts it; this repository could not tell, because it is public and personal. Pull requests under Form B were not run. How a push ruleset would treat an admin or a merge through the web was not observed.
+
+## Admin bypass, both forms
+
+Form A: an admin merged both protected pull requests with `--admin` (above). Form B: not tested.
+
+## Recommendation
+
+Use Form A with `required_approving_review_count` 1 and `require_code_owner_review` true. It is the plan's default for the ruleset-form decision; the owner's answer "Required code-owner review with a count of 1 (Form A)" was relayed in chat by the coordinator on 2026-12-04 (not recorded on disk). It is also the only form this test showed to be accepted and to block a list change. Count 0 does not work. State the cost plainly: it asks one approving review for every pull request into `integration` and `master`, not only for list changes, a single person cannot approve their own pull request, and the admin bypass still lets an admin merge a list change with no review (so the list is protected against every account except an admin).
+
+Form B is unproven for the real organization repository; test it there only if the owner wants a path-only rule that does not need a review on other changes.


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
No source or test file is touched by this task. The only deliverable is ./artifacts/t1-ruleset-test.md, written from the owner-run output ./artifacts/t1-ruleset-test-output.txt (the script that produced it is ./artifacts/t1-ruleset-test.sh). Task 11 reads the recommendation.
