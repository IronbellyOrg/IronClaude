f058d39cb9b2295616cf2bebf315f64e3cbc2914
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T6.AC1, T6.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 6: Remove the Medium follow-up question from `record.sh` and let `post` list several issues

In `<skill>/scripts/record.sh` delete the `QUESTION follow_up:` line of `PRINT_JQ` (line 584) and its header lines (64, 94 to 97). `--follow-up` of `post` takes one value that is a comma-separated list of issue URLs (no spaces); `check_follow_up` validates each URL as today (exactly `https://github.com/<R>/issues/<n>` of the origin repository, no control character) and the list goes into the `follow_up` field of the record unchanged (default `none`); `already_final` still compares nothing about it. The `MEDIUM <id> <step ref>: <text>` lines of `build` stay. `<skill>/refs/record.md` and `templates/record.md` keep `follow_up` (it now lists the filed issues). In `tests/skills/test_release_testing_record.py` delete the tests of the question line, and add one test: `post --decision GO --follow-up <url1>,<url2>` over a PASS verdict with Medium findings posts a record whose `follow_up` holds both URLs, and `build` prints no `QUESTION`; a Medium finding leaves the verdict PASS.

Acceptance criteria:
- `build` prints no line that starts with `QUESTION`; a PASS run with Medium findings still exits 0 and prints `VERDICT PASS`.
- The record of the new test shows `follow_up: <url1>,<url2>`; a URL of another repository is still a usage error (exit 2).
- `uv run pytest tests/skills/test_release_testing_record.py -q` passes.

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: f058d39cb9b2295616cf2bebf315f64e3cbc2914
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
index 0194a350c..40bd09fdd 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -60,8 +60,7 @@
 #   COVERAGE <G01..G18|X> selected=<n> passed=<n> failed=<n> waived=<n> missing=<n>
 #   FINDINGS blocking_open=<n> medium=<n> note=<n>
 #   BLOCKING <id> <current|stale> <basis> <step ref>: <text>
-#   MEDIUM <id> <step ref>: <text>
-#   QUESTION follow_up: ...                          only when a Medium finding exists
+#   MEDIUM <id> <step ref>: <text>                   a Medium finding never changes the verdict
 #   ESCALATE <the unit's own cap sentence: 2 fix cycles, 3 passes> only when escalating
 #   VERDICT <PASS|FAIL>, then one REASON <text> per cause
 #   RECORD, then the filled record of templates/record.md (the owner fields say pending)
@@ -78,8 +77,8 @@
 #   'gh api repos/<R>/issues/<n>/comments --paginate'; its git calls are 'git fetch --no-tags
 #   origin' and reads. It reads no stdin.
 #
-# POST (D9.1): the owner has read the printed record and said go or no-go in chat; only then
-#   post --decision GO|NO-GO. It runs compute_build (the function of build, no copy), then:
+# POST (D9.1): the session posts GO when the printed verdict is PASS (no question is asked), or
+#   NO-GO on the owner's word: post --decision GO|NO-GO. It runs compute_build (the function of build, no copy), then:
 #     not_pass   GO and the computed verdict is not PASS: refused, nothing is posted. NO-GO is
 #                always allowed.
 #     secret_found  the record text fails the secret scan of result (check_secrets).
@@ -91,10 +90,11 @@
 #   the same decision), nothing is posted and the existing record is printed. In every other
 #   case a new record is posted: an older record never makes a post final, so the last decision
 #   the owner gave is always the newest record, the one check reads.
-#   --follow-up <url> (optional) is the URL of the follow-up issue of the Medium findings (D6.8):
-#   exactly https://github.com/<R>/issues/<n> with <R> read from origin and <n> digits, nothing
-#   else (a bad one is a usage error, exit 2); it is the follow_up value of the record, default
-#   none. The already_final test compares nothing about follow_up.
+#   --follow-up <urls> (optional) is the issues the session filed for the Medium findings (D6.8):
+#   one or more URLs separated by commas, each exactly https://github.com/<R>/issues/<n> with <R>
+#   read from origin and <n> digits, nothing else (a bad one is a usage error, exit 2); the list
+#   is the follow_up value of the record, default none. The already_final test compares nothing
+#   about follow_up.
 # Output  : POSTED record #<P> <GO|NO-GO> <40-hex commit>               exit 0
 #           already_final record parent=#<P> commit=<sha> decision=<d>   exit 0, then the
 #                existing record text (control characters removed)
@@ -581,7 +581,6 @@ read -r -d '' PRINT_JQ <<'JQEOF' || true
 "FINDINGS blocking_open=\(.findings.blocking_open) medium=\(.findings.medium) note=\(.findings.note)",
 (.blocking[] | "BLOCKING \(.id) \(if .stale then "stale" else "current" end) \(.basis) \(.ref): \(.text)"),
 (.mediums[] | "MEDIUM \(.id) \(.ref): \(.text)"),
-(if (.mediums | length) > 0 then "QUESTION follow_up: ask the owner once whether to open one issue for the \(.mediums | length) Medium findings above (/sc:issue --create, standard depth, written by the session); yes: its URL goes in the record as follow_up (post --follow-up <url>), no: they stay in the record only" else empty end),
 (if .escalate then "ESCALATE \($cap)" else empty end),
 "VERDICT \(.verdict)",
 (.reasons[] | "REASON \(.)")
@@ -860,17 +859,22 @@ find_existing_record() {
         <<<"$NEWEST" 2>/dev/null) || refuse gh_failed "the comments of #$P are not JSON"
 }
 
-# check_follow_up: FOLLOW_ARG is '' or exactly https://github.com/<R>/issues/<n> (R from origin,
-# n digits, no control character, query, fragment or path part); else a usage error.
+# check_follow_up: FOLLOW_ARG is '' or a comma-separated list of URLs, each exactly
+# https://github.com/<R>/issues/<n> (R from origin, n digits, no control character, query,
+# fragment or path part); else a usage error.
 check_follow_up() {
-    local prefix rest
+    local prefix rest url
+    local -a urls
     [ -n "$FOLLOW_ARG" ] || return 0
     origin_repo
     prefix="https://github.com/$R/issues/"
     [[ "$FOLLOW_ARG" != *[[:cntrl:]]* ]] || usage_error "--follow-up holds a control character"
-    [[ "$FOLLOW_ARG" == "$prefix"* ]] || usage_error "--follow-up must be an issue of this repository: $prefix<number>"
-    rest=${FOLLOW_ARG#"$prefix"}
-    issue_number_ok "$rest" || usage_error "--follow-up must end in the issue number only: $prefix<number>"
+    IFS=, read -r -a urls <<<"$FOLLOW_ARG"
+    for url in "${urls[@]}"; do
+        [[ "$url" == "$prefix"* ]] || usage_error "--follow-up must be issues of this repository: $prefix<number>, separated by commas"
+        rest=${url#"$prefix"}
+        issue_number_ok "$rest" || usage_error "--follow-up must end in the issue number only: $prefix<number>"
+    done
 }
 
 cmd_post() {
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 8e0d80108..44ff57eb6 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -1253,7 +1253,7 @@ def test_every_row_passes_with_medium_and_note_findings(
     assert "VERDICT PASS" in res.lines and reasons(res) == []
     assert "FINDINGS blocking_open=0 medium=4 note=3" in res.lines
     assert len([ln for ln in res.lines if ln.startswith("MEDIUM ")]) == 4
-    assert len([ln for ln in res.lines if ln.startswith("QUESTION follow_up: ")]) == 1
+    assert not [ln for ln in res.lines if ln.startswith("QUESTION")]  # nothing is asked
     assert (
         f"BUILD parent=#{PARENT_N} head={head} version=6.1.0 passes=1 of 3 "
         "fix_cycles=0 of 2"
@@ -1263,12 +1263,6 @@ def test_every_row_passes_with_medium_and_note_findings(
     assert rec["verdict"] == "PASS" and rec["passes"] == "1"
 
 
-def test_no_medium_finding_means_no_question(repo: ScratchRepo, world: World) -> None:
-    arm_build(repo, world, repo.base, all_pass(repo.base))
-    res = run_build(repo, world)
-    assert not [ln for ln in res.lines if ln.startswith(("QUESTION", "MEDIUM"))]
-
-
 def test_one_failed_row_fails_the_verdict_with_its_reason(
     repo: ScratchRepo, world: World
 ) -> None:
@@ -3599,16 +3593,18 @@ def test_already_final_compares_nothing_about_the_follow_up(
     assert comment_calls(repo) == []
 
 
-def test_the_build_report_says_how_to_pass_the_follow_up(
+def test_several_follow_up_issues_go_in_the_record_over_a_pass_with_medium_findings(
     repo: ScratchRepo, world: World
 ) -> None:
     head = repo.base
     results = all_pass(head)
     results["G01"] = [rcomment("G01", head, "PASS", "FINDING Medium - Step 4: wrong")]
+    results["G02"] = [rcomment("G02", head, "PASS", "FINDING Medium - Step 5: slow")]
     arm_build(repo, world, head, results)
-    res = run_build(repo, world)
-    (question,) = [ln for ln in res.lines if ln.startswith("QUESTION follow_up: ")]
-    assert "post --follow-up <url>" in question
+    two = f"{FOLLOW},https://github.com/{REPO_SLUG}/issues/58"
+    res = run_post(repo, world, "GO", "--follow-up", two)
+    assert res.code == 0, (res.stdout, res.stderr)  # a Medium finding never blocks GO
+    assert body_pairs(posted_body(repo))["follow_up"] == two
 
 
 def test_forged_text_in_a_waiver_cannot_change_the_line_check_prints(
```

Delta diff from the previous reviewed tree (empty on the first review): the fix deleted the test test_no_medium_finding_means_no_question; the full diff above holds the result
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_release_testing_record.py:1266 anchor="delete the tests of the question line" chk=n,n,n,y family=question-test-left fix=delete test_no_medium_finding_means_no_question first=start origin=new: a test of the question line is left
Saved-probe re-check hit locations (may be empty): grep -n -F -e QUESTION -e no_medium_finding_means_no_question now hits only the assertion at tests/skills/test_release_testing_record.py:1256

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
