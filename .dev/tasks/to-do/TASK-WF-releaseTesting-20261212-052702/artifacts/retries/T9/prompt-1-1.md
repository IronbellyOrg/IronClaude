8e76b4d4d73f69cc87e229d7f88a9260d6b10a92
Review one task for spec compliance.

Task brief: ## Task 9: Add promote.sh merge for fix pull requests

Depends on: Task 8

Covers D3.4 and D7. Add `merge --pr <n>` (with the three role arguments) to `scripts/promote.sh`: steps 3 and 4 of `run` as one command for a fix pull request into staging (wait for the newest `Tests` attempt on its head, refuse `checks_not_green`, stop `WAITING needs_approval` or merge pinned to that head, print `already_final` and the merge commit for a pull request a person already merged). It shares the functions of `run`, so it adds no new rule. Tests extend `tests/skills/test_release_testing_promote.py`.

Acceptance criteria:
- Tests cover merge pinned to the head, `WAITING needs_approval`, `already_final` with the merge commit printed, and `checks_not_green`.
- `merge` and `run` call one shared function for the wait-and-merge steps (asserted by a test that stubs the shared function name).

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 8e76b4d4d73f69cc87e229d7f88a9260d6b10a92
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
index e199b5ecb..c51eaa1c2 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
@@ -9,6 +9,14 @@
 #           typed word origin; <R> (owner/repo) is read from the URL of origin.
 #           promote.sh run --parent <P> --commit <X> --development <role value>
 #                          --staging <role value> --release <role value>
+#           promote.sh merge --pr <n> --development <role value> --staging <role value>
+#                            --release <role value>
+#           merge is steps 3 and 4 of run (the same wait_and_merge function) for a fix pull
+#           request into the staging branch: it waits for the checks, then prints
+#           WAITING needs_approval pr=<n> (exit 1) or merges pinned to the head and prints
+#           MERGED pr=<n> commit=<M> head=<sha>, or already_final merge pr=<n> commit=<M>
+#           for a pull request a person merged. It refuses gh_failed when the pull request
+#           does not go into the staging branch. It makes no bookmark and no checkout.
 # Output  : check prints one stdout line.
 #   CHECK_OK commit=<40 hex> version=<V> tree=<40 hex>        exit 0
 #   REFUSE <token>: <what to do>                              exit 1
@@ -62,6 +70,7 @@ PR_HEAD=""
 PR_REVIEW=""
 PR_MERGE_SHA=""
 PR_URL=""
+PR_BASE=""
 
 # ---------------------------------------------------------------------------
 # Shared helpers
@@ -72,7 +81,8 @@ usage_error() {
     printf 'promote.sh: %s\n' "$1" >&2
     printf '%s\n' \
         'usage: promote.sh check --commit <X> --development <role value> --staging <role value> --release <role value>' \
-        '       promote.sh run --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>' >&2
+        '       promote.sh run --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>' \
+        '       promote.sh merge --pr <n> --development <role value> --staging <role value> --release <role value>' >&2
     exit 2
 }
 
@@ -314,10 +324,10 @@ cmd_check() {
 # Pull request helpers (shared by run and, later, merge)
 # ---------------------------------------------------------------------------
 
-# read_pr <n>: one gh pr view. Sets PR_STATE, PR_HEAD, PR_REVIEW, PR_MERGE_SHA, PR_URL.
+# read_pr <n>: one gh pr view. Sets PR_STATE, PR_HEAD, PR_REVIEW, PR_MERGE_SHA, PR_URL, PR_BASE.
 read_pr() {
     local json
-    json=$(gh pr view "$1" --repo "$R" --json state,headRefOid,reviewDecision,mergeCommit,url </dev/null 2>&1) ||
+    json=$(gh pr view "$1" --repo "$R" --json state,headRefOid,reviewDecision,mergeCommit,url,baseRefName </dev/null 2>&1) ||
         refuse gh_failed "gh pr view $1 failed: ${json:-no message}"
     jq -e . <<<"$json" >/dev/null 2>&1 || refuse gh_failed "gh pr view $1 printed no JSON"
     PR_STATE=$(jq -r '.state // ""' <<<"$json")
@@ -325,6 +335,7 @@ read_pr() {
     PR_REVIEW=$(jq -r '.reviewDecision // ""' <<<"$json")
     PR_MERGE_SHA=$(jq -r '.mergeCommit.oid // ""' <<<"$json")
     PR_URL=$(jq -r '.url // ""' <<<"$json")
+    PR_BASE=$(jq -r '.baseRefName // ""' <<<"$json")
 }
 
 # find_pr: the pull request from the bookmark into the staging branch that is MERGED or OPEN
@@ -374,13 +385,15 @@ now_s() {
 
 # wait_and_merge <pr> <expected head or empty>: steps 3 and 4 of D3.3, shared by run and merge.
 #   - merged already: prints already_final and sets MERGE_SHA (no wait, no write);
-#   - waits for the checks of the head (stops once the wall time since the first poll reaches
-#     RELEASE_TESTING_POLL_BOUND seconds, default 1800, so the run time of a poll counts and
-#     the wait ends at most one poll after the bound; at least one poll always happens; a
-#     sleep of RELEASE_TESTING_POLL_INTERVAL seconds, default 30, follows each poll; both settings
-#     exist so the tests can shorten them): a red check, or no run of the Tests workflow in
-#     time, refuses checks_not_green; a head that is not the expected one (or, with no
-#     expected head, not the head first read) refuses pr_head_moved;
+#   - waits for the checks of the head. After each poll that is not green it measures the wall
+#     time since the first poll (so the run time of a poll counts) and stops when that time has
+#     reached RELEASE_TESTING_POLL_BOUND seconds (default 1800); otherwise it sleeps
+#     RELEASE_TESTING_POLL_INTERVAL seconds (default 30) and polls again. The bound is only
+#     tested after a poll, so the wait can pass it by up to one interval plus one poll; at
+#     least one poll always happens. Both settings exist so the tests can shorten them.
+#     A red check, or no run of the Tests workflow in time, refuses checks_not_green; a head
+#     that is not the expected one (or, with no expected head, not the head first read)
+#     refuses pr_head_moved;
 #   - repeats check first when PRE_MERGE_CHECK is 1 (run does, merge does not);
 #   - a pull request without an approving review prints WAITING needs_approval and exits 1;
 #   - otherwise merges pinned to the head and sets MERGE_SHA. It never approves anything.
@@ -606,19 +619,38 @@ cmd_run() {
     printf 'PROMOTED commit=%s source=%s pr=%s\n' "$MERGE_SHA" "$X" "$PR"
 }
 
+# ---------------------------------------------------------------------------
+# merge
+# ---------------------------------------------------------------------------
+
+# cmd_merge: steps 3 and 4 of run as one command, for a fix pull request into the staging
+# branch. It calls the same wait_and_merge as run (with no expected head and no repeated
+# check) and adds one safety read: the number comes from the caller, so the pull request
+# must go into the staging branch (run finds its pull request by that base).
+cmd_merge() {
+    parse_flags "pr development staging release" "$@"
+    need_set pr development staging release
+    origin_repo
+    read_pr "$PR"
+    [ "$PR_BASE" = "$STG" ] ||
+        refuse gh_failed "pull request $PR goes into ${PR_BASE:-an unknown branch}, not into the staging branch ($STG): this command merges only fix pull requests into staging. Check the number."
+    wait_and_merge "$PR" ""
+}
+
 # ---------------------------------------------------------------------------
 # Dispatcher: one function per subcommand.
 # ---------------------------------------------------------------------------
 
 dispatch() {
     if [ $# -eq 0 ]; then
-        usage_error "a subcommand is needed (check or run)"
+        usage_error "a subcommand is needed (check, run or merge)"
     fi
     SUBCMD=$1
     shift
     case "$SUBCMD" in
         check) cmd_check "$@" ;;
         run) cmd_run "$@" ;;
+        merge) cmd_merge "$@" ;;
         *) usage_error "unknown subcommand: $SUBCMD" ;;
     esac
 }
diff --git a/tests/skills/test_release_testing_promote.py b/tests/skills/test_release_testing_promote.py
index eeb3fe2cb..896469994 100644
--- a/tests/skills/test_release_testing_promote.py
+++ b/tests/skills/test_release_testing_promote.py
@@ -556,13 +556,17 @@ class Poll:
         return path.read_text(encoding="utf-8").splitlines() if path.exists() else []
 
 
-def view_json(state: str, head: str, review: str, merge: str | None) -> dict:
+def view_json(
+    state: str, head: str, review: str, merge: str | None, base: str = ""
+) -> dict:
+    """One ``gh pr view`` answer; ``base`` (the pull request's base branch) is optional."""
     return {
         "state": state,
         "headRefOid": head,
         "reviewDecision": review,
         "mergeCommit": {"oid": merge} if merge else None,
         "url": PR_URL,
+        **({"baseRefName": base} if base else {}),
     }
 
 
@@ -1034,3 +1038,241 @@ def test_the_wait_and_merge_steps_live_in_one_function() -> None:
     assert text.count("wait_and_merge() {") == 1
     assert text.count("gh pr merge") >= 1
     assert len(re.findall(r"^\s*out=\$\(gh pr merge ", text, flags=re.M)) == 1
+
+
+# ---------------------------------------------------------------------------
+# merge (Task 9)
+# ---------------------------------------------------------------------------
+
+
+def merge_cmd(
+    repo: ScratchRepo,
+    poll: Poll | None = None,
+    *,
+    drop: str | None = None,
+    env: dict[str, str] | None = None,
+    script: Path = PROMOTE,
+) -> Result:
+    args = ["merge", "--pr", str(PR_NUMBER), *repo.roles.args()]
+    if drop is not None:
+        i = args.index(drop)
+        del args[i : i + 2]
+    return repo.run(script, *args, env={**(poll.env() if poll else {}), **(env or {})})
+
+
+def gh_fix_pr(
+    repo: ScratchRepo,
+    *,
+    state: str = "OPEN",
+    head: str | None = None,
+    review: str = "APPROVED",
+    merge: str | None = None,
+    base: str | None = None,
+    merges: bool = False,
+) -> str:
+    """Teach the fake gh a fix pull request (base: the staging branch unless given).
+
+    With ``merges`` the fake ``gh pr merge`` succeeds and later reads answer MERGED.
+    Returns the head sha of the pull request.
+    """
+    head = head or repo.base
+    base = base or repo.roles.staging
+    repo.gh.on(
+        rf"^pr view {PR_NUMBER} ",
+        stdout=view_json(state, head, review, merge, base),
+    )
+    if merges:
+        fix_merge = merge or "f" * 40
+        repo.gh.on(MERGE_CALL)
+        repo.gh.on(
+            rf"^pr view {PR_NUMBER} ",
+            stdout=view_json("MERGED", head, review, fix_merge, base),
+            after=MERGE_CALL,
+        )
+    return head
+
+
+def test_merge_waits_for_the_checks_and_merges_pinned_to_the_head(
+    repo: ScratchRepo,
+) -> None:
+    head = gh_fix_pr(repo, merges=True, merge="a" * 40)
+    poll = Poll(repo, [poll_json(head, "polling"), poll_json(head)])
+    # A long bound: the second poll is clean, so the bound is never reached (no flake on a slow host).
+    res = merge_cmd(repo, poll, env={"RELEASE_TESTING_POLL_BOUND": "60"})
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stderr == ""
+    assert res.lines[-1] == f"MERGED pr={PR_NUMBER} commit={'a' * 40} head={head}"
+    assert merge_calls(repo) == [
+        [
+            "pr",
+            "merge",
+            str(PR_NUMBER),
+            "--repo",
+            REPO_SLUG,
+            "--merge",
+            "--match-head-commit",
+            head,
+        ]
+    ]
+    used = {arg for call in repo.gh.calls() for arg in call}
+    assert not used & set(BANNED_FLAGS)
+    assert poll.count == 2
+    assert poll.args == [f"--pr {PR_NUMBER} --repo {REPO_SLUG}"] * 2
+    # merge reads the pull request by its number: no search, no bookmark, no checkout.
+    assert [c for c in repo.gh.calls() if c[:2] == ["pr", "list"]] == []
+    assert [c for c in repo.git_calls() if c[0] in ("push", "worktree")] == []
+    assert not [r for r in repo.local_refs() if "promote-" in r]
+
+
+def test_merge_waits_for_an_approval_and_never_merges(repo: ScratchRepo) -> None:
+    head = gh_fix_pr(repo, review="REVIEW_REQUIRED")
+    poll = Poll(repo, [poll_json(head)])
+    res = merge_cmd(repo, poll)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.lines[0] == f"WAITING needs_approval pr={PR_NUMBER}"
+    assert not any(line.startswith(("REFUSE", "MERGED")) for line in res.lines)
+    assert merge_calls(repo) == []
+    for call in repo.gh.calls():
+        assert call[:2] == ["pr", "view"], call
+
+
+def test_merge_prints_already_final_for_a_pull_request_merged_by_hand(
+    repo: ScratchRepo,
+) -> None:
+    m = "b" * 40
+    gh_fix_pr(repo, state="MERGED", merge=m)
+    poll = Poll(repo, [poll_json(repo.base)])
+    res = merge_cmd(repo, poll)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.lines == [f"already_final merge pr={PR_NUMBER} commit={m}"]
+    assert poll.count == 0
+    assert merge_calls(repo) == []
+
+
+def test_merge_refuses_red_checks(repo: ScratchRepo) -> None:
+    head = gh_fix_pr(repo)
+    poll = Poll(repo, [poll_json(head, "findings", bucket="fail")])
+    line = run_refused(merge_cmd(repo, poll), "checks_not_green")
+    assert "red" in line and "(unit)" in line
+    assert merge_calls(repo) == []
+
+
+def test_merge_refuses_when_no_tests_run_is_listed(repo: ScratchRepo) -> None:
+    head = gh_fix_pr(repo)
+    poll = Poll(repo, [poll_json(head, "clean", workflows=("Lint",))])
+    line = run_refused(merge_cmd(repo, poll), "checks_not_green")
+    assert "Tests" in line
+    assert poll.count > 1
+    assert merge_calls(repo) == []
+
+
+def test_merge_refuses_when_the_checks_ran_on_another_head(repo: ScratchRepo) -> None:
+    gh_fix_pr(repo)
+    poll = Poll(repo, [poll_json(repo.x)])
+    line = run_refused(merge_cmd(repo, poll), "pr_head_moved")
+    assert repo.x[:7] in line
+    assert merge_calls(repo) == []
+
+
+@pytest.mark.parametrize("state", ["OPEN", "MERGED"])
+def test_merge_refuses_a_pull_request_that_does_not_go_into_staging(
+    repo: ScratchRepo, state: str
+) -> None:
+    """A wrong number must not be waited on, merged, or reported as already final."""
+    gh_fix_pr(repo, state=state, merge="c" * 40, base=repo.roles.development)
+    poll = Poll(repo, [poll_json(repo.base)])
+    line = run_refused(merge_cmd(repo, poll), "gh_failed")
+    assert f"goes into {repo.roles.development}, not into the staging branch" in line
+    assert poll.count == 0
+    assert merge_calls(repo) == []
+    assert "already_final" not in line
+
+
+def test_merge_refuses_when_gh_prints_no_base(repo: ScratchRepo) -> None:
+    repo.gh.on(
+        rf"^pr view {PR_NUMBER} ",
+        stdout=view_json("OPEN", repo.base, "APPROVED", None),
+    )
+    line = run_refused(merge_cmd(repo, Poll(repo, [poll_json(repo.base)])), "gh_failed")
+    assert "unknown branch" in line
+
+
+def test_merge_without_a_required_argument_is_a_usage_error(repo: ScratchRepo) -> None:
+    for drop in ["--pr", "--development", "--staging", "--release"]:
+        res = merge_cmd(repo, drop=drop)
+        assert res.code == 2, drop
+        assert f"missing {drop}" in res.stderr
+    assert repo.git_calls() == []
+    assert repo.gh.calls() == []
+
+
+def test_merge_takes_no_commit_or_parent_argument(repo: ScratchRepo) -> None:
+    for extra in (["--commit", repo.x], ["--parent", PARENT]):
+        res = repo.run(
+            PROMOTE, "merge", "--pr", str(PR_NUMBER), *extra, *repo.roles.args()
+        )
+        assert res.code == 2
+        assert "not an option of merge" in res.stderr
+
+
+def stubbed_copy(repo: ScratchRepo, merge_sha: str) -> Path:
+    """A copy of promote.sh whose ``wait_and_merge`` is replaced by a recording stub.
+
+    The stub is defined just before the final ``dispatch`` line, so it wins over the real
+    function (bash resolves a function name at call time). It prints its arguments and the
+    PRE_MERGE_CHECK flag, sets MERGE_SHA as the real function would, and returns.
+    """
+    text = PROMOTE.read_text(encoding="utf-8")
+    tail = 'dispatch "$@"\n'
+    assert text.endswith(tail)
+    stub = (
+        "wait_and_merge() {\n"
+        '    printf "STUB wait_and_merge pr=%s expect=%s precheck=%s\\n"'
+        ' "$1" "$2" "$PRE_MERGE_CHECK"\n'
+        f"    MERGE_SHA={merge_sha}\n"
+        "}\n"
+    )
+    copy = repo.root / "promote-stubbed.sh"
+    copy.write_text(text[: -len(tail)] + stub + tail, encoding="utf-8")
+    copy.chmod(0o755)
+    return copy
+
+
+def test_merge_and_run_call_the_one_shared_wait_and_merge_function(
+    repo: ScratchRepo,
+) -> None:
+    """Both commands reach the steps 3 and 4 only through ``wait_and_merge``."""
+    m = repo.make_merge()
+    repo.land(m)  # the stub merges nothing, but run's step 5 reads the merge commit
+    copy = stubbed_copy(repo, m)
+    # merge: no expected head, no repeated check, and no merge call of its own.
+    gh_fix_pr(repo)
+    res = merge_cmd(repo, script=copy)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.lines == [f"STUB wait_and_merge pr={PR_NUMBER} expect= precheck=0"]
+    assert merge_calls(repo) == []
+    # run: the expected head is the candidate and the repeated check is on.
+    gh_pr(repo)
+    res = repo.run(
+        copy, "run", "--parent", PARENT, "--commit", repo.x, *repo.roles.args()
+    )
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert f"STUB wait_and_merge pr={PR_NUMBER} expect={repo.x} precheck=1" in res.lines
+    assert res.lines[-1] == f"PROMOTED commit={m} source={repo.x} pr={PR_NUMBER}"
+    assert merge_calls(repo) == []
+
+
+def test_the_merge_line_exists_once_and_both_commands_call_the_shared_function() -> (
+    None
+):
+    text = PROMOTE.read_text(encoding="utf-8")
+
+    def body(name: str) -> str:
+        m = re.search(rf"^{name}\(\) \{{\n(.*?)^\}}\n", text, flags=re.M | re.S)
+        assert m, name
+        return m.group(1)
+
+    assert len(re.findall(r"^\s*out=\$\(gh pr merge ", text, flags=re.M)) == 1
+    assert "gh pr merge" not in body("cmd_run") + body("cmd_merge")
+    assert 'wait_and_merge "$PR"' in body("cmd_run")
+    assert 'wait_and_merge "$PR"' in body("cmd_merge")

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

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
