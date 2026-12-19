f626935930ba8ab63e2188a0f8cea72fea594ee0
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T5.AC1, T5.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 5: Tell a slow CI from a red one in `promote.sh`, and stop asking a person to run it again

In `<skill>/scripts/promote.sh`, `wait_and_merge` refuses with a new token `checks_pending` (not `checks_not_green`) when the bound ran out with checks still running or with no run of the Tests workflow listed (line 346); a red check keeps `checks_not_green` (line 330). The `WAITING needs_approval pr=<n>` second line (line 374) no longer says that a person runs the command again: it says the session waits for the pull request to be approved or merged and then runs the same command again. Update the header comment tokens (lines 29 to 32) and the comment of `wait_and_merge` to match. Add one test in `tests/skills/test_release_testing_promote.py`: the poll that never finishes within a short bound gives `checks_pending`, and a red poll gives `checks_not_green`; fix the existing promote tests that expected `checks_not_green` for the timeout.

Acceptance criteria:
- A timeout prints `REFUSE checks_pending: ...` with exit 1 and a red check prints `REFUSE checks_not_green: ...`; the one test shows both.
- `grep -n "run the same command again" <skill>/scripts/promote.sh` finds no line that addresses a person on the `WAITING needs_approval` or `checks_pending` path; the stop lines that need a person to repair something first (`gh_failed`, `checks_not_green`, `pr_head_moved`) keep their rerun advice (F2).
- `uv run pytest tests/skills/test_release_testing_promote.py -q` passes.

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: f626935930ba8ab63e2188a0f8cea72fea594ee0
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
index 98e35fb48..435d5c968 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
@@ -28,7 +28,8 @@
 #   or a REFUSE line. Cleanup problems are warning lines on stderr only.
 # Tokens  : no_staging not_on_development already_on_staging version_not_ready
 #           staging_differs release_not_contained (the six lines of check, in that order);
-#           checks_not_green pr_head_moved tree_differs (run);
+#           checks_not_green (a red check) checks_pending (the checks did not finish within the
+#           bound: the same command is safe to run again) pr_head_moved tree_differs (run);
 #           git_old gh_failed no_origin upstream_origin (generic, shared by every subcommand).
 # Contract: no stdin read, no prompt. check changes no remote and no ref: it runs
 #           git fetch --no-tags origin (remote-tracking copies only), read-only git calls
@@ -43,7 +44,7 @@
 #           pull request (gh pr merge <n> --repo <R> --merge --match-head-commit <head>),
 #           then the removal of the bookmark and the checkout. It never approves a pull
 #           request and has no bypass. The checkout and the bookmark stay on NEXT open_pr,
-#           WAITING needs_approval, checks_not_green and pr_head_moved.
+#           WAITING needs_approval, checks_not_green, checks_pending and pr_head_moved.
 # Test-only settings (environment): RELEASE_TESTING_POLL_SCRIPT replaces the search for
 #           poll-ci-checks.sh; RELEASE_TESTING_POLL_BOUND (seconds, default 1800) and
 #           RELEASE_TESTING_POLL_INTERVAL (seconds, default 30) shorten the CI wait.
@@ -281,7 +282,8 @@ check_base_is_staging() {
 #     RELEASE_TESTING_POLL_INTERVAL seconds (default 30) and polls again. The bound is only
 #     tested after a poll, so the wait can pass it by up to one interval plus one poll; at
 #     least one poll always happens. Both settings exist so the tests can shorten them.
-#     A red check, or no run of the Tests workflow in time, refuses checks_not_green; a head
+#     A red check refuses checks_not_green; checks still running, or no run of the Tests workflow
+#     listed, when the bound is reached refuse checks_pending (run again later); a head
 #     that is not the expected one (or, with no expected head, not the head first read)
 #     refuses pr_head_moved;
 #   - repeats check first when PRE_MERGE_CHECK is 1 (run does, merge does not);
@@ -336,7 +338,7 @@ wait_and_merge() {
         awk -v e="$elapsed" -v b="$bound" 'BEGIN { exit !(e >= b) }' && break
         sleep "$interval"
     done
-    [ "$green" -eq 1 ] || refuse checks_not_green "$why after waiting $(awk -v e="$elapsed" 'BEGIN { printf "%.0f", e }') seconds (the bound is ${bound}): run again when the Tests workflow has finished."
+    [ "$green" -eq 1 ] || refuse checks_pending "$why after waiting $(awk -v e="$elapsed" 'BEGIN { printf "%.0f", e }') seconds (the bound is ${bound}): the checks have not finished, which is not a failure; the same command is safe to repeat."
     [ "$head" = "$expect" ] ||
         refuse pr_head_moved "the checks ran on ${head:0:7}, not on the head ${expect:0:7} of pull request $pr: a push changed it. Run again."
 
@@ -364,7 +366,7 @@ wait_and_merge() {
         refuse pr_head_moved "pull request $pr has the head ${PR_HEAD:0:7} instead of ${expect:0:7}: a push changed it. Run again."
     if [ "$PR_REVIEW" != "APPROVED" ]; then
         printf 'WAITING needs_approval pr=%s\n' "$pr"
-        printf 'a reviewer or the owner approves or merges %s by hand (this script never approves and has no bypass); then run the same command again.\n' "$PR_URL"
+        printf 'a reviewer or the owner approves or merges %s by hand (this script never approves and has no bypass); the session waits for that and then runs the same command again.\n' "$PR_URL"
         exit 1
     fi
     out=$(gh pr merge "$pr" --repo "$R" --merge --match-head-commit "$expect" </dev/null 2>&1) ||
diff --git a/tests/skills/test_release_testing_promote.py b/tests/skills/test_release_testing_promote.py
index c20f4c0dd..7628a0d8a 100644
--- a/tests/skills/test_release_testing_promote.py
+++ b/tests/skills/test_release_testing_promote.py
@@ -761,13 +761,26 @@ def test_run_refuses_when_no_tests_run_is_listed(repo: ScratchRepo) -> None:
     gh_pr(repo)
     poll = Poll(repo, [poll_json(repo.x, "clean", workflows=("Lint",))])
     res = run_cmd(repo, poll)
-    line = run_refused(res, "checks_not_green")
+    line = run_refused(res, "checks_pending")
     assert "Tests" in line
     assert poll.count > 1, "the loop should poll until its bound"
     assert bookmark_on_origin(repo) and checkout_exists(repo)
     assert merge_calls(repo) == []
 
 
+@pytest.mark.parametrize(
+    ("state", "token"),
+    [("polling", "checks_pending"), ("findings", "checks_not_green")],
+)
+def test_a_slow_ci_is_checks_pending_and_a_red_check_is_checks_not_green(
+    repo: ScratchRepo, state: str, token: str
+) -> None:
+    gh_pr(repo)
+    poll = Poll(repo, [poll_json(repo.x, state, bucket="fail")])
+    run_refused(run_cmd(repo, poll), token)
+    assert merge_calls(repo) == []
+
+
 def test_run_polls_the_pr_of_origin_until_the_checks_are_clean(
     repo: ScratchRepo,
 ) -> None:
@@ -792,7 +805,7 @@ def test_the_ci_wait_is_bounded_by_wall_time_not_by_attempts(
     began = time.monotonic()
     res = run_cmd(repo, env=env)
     took = time.monotonic() - began
-    line = run_refused(res, "checks_not_green")
+    line = run_refused(res, "checks_pending")
     assert poll.count == 2, "stops after the poll that passes the bound"
     assert took < 2 + 1 + 1.5, f"took {took:.1f}s: more than the bound plus one poll"
     waited = re.search(r"after waiting (\d+) seconds \(the bound is 2\)", line)
@@ -1202,7 +1215,7 @@ def test_merge_refuses_red_checks(repo: ScratchRepo) -> None:
 def test_merge_refuses_when_no_tests_run_is_listed(repo: ScratchRepo) -> None:
     head = gh_fix_pr(repo)
     poll = Poll(repo, [poll_json(head, "clean", workflows=("Lint",))])
-    line = run_refused(merge_cmd(repo, poll), "checks_not_green")
+    line = run_refused(merge_cmd(repo, poll), "checks_pending")
     assert "Tests" in line
     assert poll.count > 1
     assert merge_calls(repo) == []
```

Delta diff from the previous reviewed tree (empty on the first review): the fix added one parametrized test, test_a_slow_ci_is_checks_pending_and_a_red_check_is_checks_not_green; the full diff above holds it
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=tests/skills/test_release_testing_promote.py:750 anchor="the one test shows both" chk=y,n,n,y family=missing-new-test fix=add one test showing both tokens first=start origin=new: no test shows both tokens
Saved-probe re-check hit locations (may be empty): grep -n -F -e checks_pending now hits the new test and the three renamed expectations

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
