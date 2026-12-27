6090c986f81c068582cc39a35cd78bf988d493a3
Review one task for spec compliance.

Task brief: ## Task 2: Stop the release-testing candidate lookup failing at 500 open issues

Change `find_candidates` in `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` (C-0733). Callers that must keep working: `file-tests.sh` (two calls) and `record.sh` (two calls).

Let GitHub filter by the running login (`gh issue list --author "$ME"`) with a limit of 10000, keep the loud refusal when the list is full, and keep standard error out of the JSON (use `$WORK/gh.err` as `read_subs` does, or a temporary file when `WORK` is not yet set). Do not use `--search`: the search index lags, and a missed candidate would be filed twice. Update the sentence about the 500 limit in `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`.

Covers: REQ-1782002

Acceptance criteria:
- T2.AC1: A test fails on the old code and passes on the new: the fake `gh` holds 500 or more open issues by other authors plus one candidate of the running login, and the lookup finds the candidate.
- T2.AC2: A warning on standard error of a successful `gh issue list` no longer refuses the run, and a test shows it.
- T2.AC3: `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_protocol.py` and `tests/skills/test_release_testing_baselines.py` pass.
- T2.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:284
- T2.AC5: `./artifacts/outcomes-part1.md` has a line for C-0733.
Global constraints: - Delivery is in four parts, one per phase below, each with its own pull request. One `/sc:implement` run delivers exactly one part: it runs only that phase's tasks, stops at the end of the phase and leaves this package open for the next part. The first run delivers Part 1. The request that starts `/sc:implement` names that phase's task numbers as its scope (R2:M9). Each part's pull request is opened after its implement run ends, with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` (R2:M3).
- Each task records one line per statement it handles in `./artifacts/outcomes-part<phase number>.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). The owner ordered on 2026-12-27 that no follow-up issues are filed, so `known note` replaces the issue's "moved to a named follow-up issue". These lines go into the pull request body of the part, where each `fixed` line also names its commit id (R2:M4).
- A security statement left open as a known note is marked `SECURITY OPEN` on its line.
- Most statements were not re-read by the audit report: read the real code first, and record `not a defect` with the line when the statement does not hold. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 6090c986f81c068582cc39a35cd78bf988d493a3
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
index 038a3fe7b5..fdfdf31be7 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
@@ -5,3 +5,4 @@
 - C-0714: fixed. Same script, batch loop reads a here-document; test `test_batches_are_numbered_once_across_domains`.
 - C-0786: fixed. Same script, header states the EXCLUDE form and blank patterns are dropped; test `test_blank_exclude_line_does_not_empty_the_list`.
 - C-0787: fixed. Same script classifies the list once; test `test_test_files_and_top_level_folders_are_classified` covers the single-pass output.
+- C-0733: fixed. `sc-release-testing-protocol/scripts/common.sh` filters by author with a 10000 limit and keeps standard error out of the JSON; tests `test_open_finds_the_parent_among_more_than_500_open_issues` and `test_open_ignores_a_warning_gh_prints_on_standard_error` in `tests/skills/test_release_testing_file_tests.py`.
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index b2a0a0e6fb..f55dc67923 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -26,9 +26,9 @@ src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
 src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:693
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:51
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:289
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:293
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:299
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:290
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:294
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:300
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:133
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:214
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:300
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
index 26b69b08e1..9d2374c387 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
@@ -59,7 +59,7 @@ Grading does not change: only a Blocking finding fails a test, and a Medium find
 ## Limits the scripts keep
 
 - A parent holds at most 100 sub-issues, the limit GitHub sets. `file-tests.sh` refuses `too_many_rows` above it and creates nothing.
-- Looking for the candidate parent reads at most 500 open issues. A full list of 500 is refused as `gh_failed`, because the parent may lie past the limit: tell the owner.
+- Looking for the candidate parent reads at most 10000 open issues of the running login. A full list of 10000 is refused as `gh_failed`, because the parent may lie past the limit: tell the owner.
 - `file-tests.sh` reads at most 1000 labels of the repository when it checks that the parent label exists.
 
 ## The record and the check
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 0a47f596fd..a0977343cb 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -285,12 +285,13 @@ find_candidates() {
     local list
     ME=$(gh api user -q .login </dev/null 2>/dev/null) || refuse gh_failed "gh api user failed"
     [[ "$ME" =~ ^[A-Za-z0-9][A-Za-z0-9-]*$ ]] || refuse gh_failed "gh api user printed no login"
-    list=$(gh issue list --repo "$R" --state open --limit 500 --json number,title,body,author </dev/null 2>&1) ||
-        refuse gh_failed "gh issue list failed: ${list:-no message}"
-    # The author and title filter below runs after the 500 cap: a full list may have cut off a
-    # candidate parent, so stop loudly instead of reporting "no candidate" (open would file a second).
-    if jq -e 'type == "array" and length >= 500' <<<"$list" >/dev/null 2>&1; then
-        refuse gh_failed "gh issue list returned 500 open issues (the limit): a candidate parent may be missing"
+    # GitHub filters by author. Not --search: its index lags, and a missed parent is filed twice.
+    list=$(gh issue list --repo "$R" --state open --author "$ME" --limit 10000 --json number,title,body,author </dev/null 2>"$WORK/gh.err") ||
+        refuse gh_failed "gh issue list failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
+    # A full list may have cut off a candidate parent, so stop loudly instead of reporting
+    # "no candidate" (open would file a second).
+    if jq -e 'type == "array" and length >= 10000' <<<"$list" >/dev/null 2>&1; then
+        refuse gh_failed "gh issue list returned 10000 open issues (the limit): a candidate parent may be missing"
     fi
     CAND=$(jq -c --arg me "$ME" '
         [ .[] | select((.author.login // "") == $me
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index bb92d6f643..e1a5f045c7 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -454,6 +454,31 @@ def test_open_ignores_a_parent_of_another_author(
     assert_open_writes_at_most_the_parent(repo, 1)
 
 
+def test_open_finds_the_parent_among_more_than_500_open_issues(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    others = [parent_issue(1000 + i, author="mallory") for i in range(600)]
+    list_issues(repo, *others, existing(repo, 41, repo.x))
+    repo.gh.on(r"^issue view 41 ", stdout=view_json(created_body(repo, repo.x)))
+    res = run_open(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == f"PARENT 41 X={repo.x} state=open\n"
+    (lookup,) = [c for c in repo.gh.calls() if c[:2] == ["issue", "list"]]
+    assert lookup[lookup.index("--author") + 1] == ME
+    assert "--search" not in lookup
+
+
+def test_open_ignores_a_warning_gh_prints_on_standard_error(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    repo.gh.on(r"^issue list ", stdout=[], stderr="warning: a new release of gh\n")
+    res = run_open(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == f"PARENT {NEW_P} X={repo.x} state=new\n"
+
+
 @pytest.mark.parametrize(
     "lookalike", [{"title": "candidate 1234567"}, {"marker": False}]
 )

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index 8d6fcc4128..f55dc67923 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -26,9 +26,9 @@ src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
 src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:693
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:51
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:290
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:294
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:300
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:306
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:133
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:214
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:300
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 6be43f836a..a0977343cb 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -282,18 +282,12 @@ human_rows() {
 # starts with '[RELEASE TEST] candidate ', the body holds the candidate marker and the author
 # is the login that gh api user prints. A stranger's lookalike issue is never in CAND.
 find_candidates() {
-    local list errfile err
+    local list
     ME=$(gh api user -q .login </dev/null 2>/dev/null) || refuse gh_failed "gh api user failed"
     [[ "$ME" =~ ^[A-Za-z0-9][A-Za-z0-9-]*$ ]] || refuse gh_failed "gh api user printed no login"
     # GitHub filters by author. Not --search: its index lags, and a missed parent is filed twice.
-    errfile=$(mktemp "${TMPDIR:-/tmp}/release-testing-gh.XXXXXXXX" 2>/dev/null) ||
-        refuse gh_failed "cannot make a temporary file"
-    if ! list=$(gh issue list --repo "$R" --state open --author "$ME" --limit 10000 --json number,title,body,author </dev/null 2>"$errfile"); then
-        err=$(head -n 1 "$errfile")
-        rm -f -- "$errfile"
-        refuse gh_failed "gh issue list failed: $(clip "${err:-no message}")"
-    fi
-    rm -f -- "$errfile"
+    list=$(gh issue list --repo "$R" --state open --author "$ME" --limit 10000 --json number,title,body,author </dev/null 2>"$WORK/gh.err") ||
+        refuse gh_failed "gh issue list failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
     # A full list may have cut off a candidate parent, so stop loudly instead of reporting
     # "no candidate" (open would file a second).
     if jq -e 'type == "array" and length >= 10000' <<<"$list" >/dev/null 2>&1; then

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:289 anchor="use `$WORK/gh.err` as `read_subs` does" chk=n,n,n,y family=stderr-capture-file fix=redirect to the work folder first=A1 origin=new: a separate temporary file was made although every caller has a work folder.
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
