172f6a6458495d1c49ae9c350530db6e9c0cdf35
Review one task for spec compliance.

Task brief: ## Task 2: Add `release.sh wait`

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-protocol/scripts/release.sh`. Add the subcommand `wait <X.Y.Z> --pr <n>` (add `wait` to the subcommand case of `parse_args` and `main`, and add the `--pr <n>` option, digits only, to `parse_args` and to the usage line; `wait` without `--pr` prints the usage). Generalize `poll_script` into a small `skill_script <skill> <script>` finder (installed copy first, project copy second, as `poll_script` and `record` do) and make `poll_script` call it, so `wait` finds `sc-closeout-protocol/scripts/branch-landed.sh` the same way.

`wait` loops: run `branch-landed.sh <n>` from `$ROOT` (it reads `origin`), and on its one line decide. `MERGED`: print `CHECK wait pass pr=<n> ended=merged` and return 0. `OPEN`: read `gh pr view <n> --repo "$REPO" --json reviewDecision`; on `APPROVED` print `CHECK wait pass pr=<n> ended=approved` and return 0 (the caller reruns `merge` or `back`, which make the pinned merge; `wait` merges nothing); on anything else, including a failed read, sleep and read again. `CLOSED` or `NONE`: `fail wait why=pr_closed pr=<n>`. `UNKNOWN` with a lasting reason (`usage`, `no_origin`, `foreign_repo`, `no_jq`): `fail wait why=wait_unreadable pr=<n> reason=<reason>`; any other `UNKNOWN` reason is read again. The sleep is `${RELEASE_WAIT_SECONDS:-60}` seconds (the one knob, so a test can run the loop at once; say so in the header comment). The wait writes no file and no remote state, so closing the session leaves nothing half written, and it prints exactly one `CHECK wait` line when it ends. Update the header comment: subcommand list and a one-line description.

Tests, in `tests/skills/test_release_protocol.py` (one parametrized test, three cases, using a fixture `branch-landed.sh` stub installed under the scratch `HOME` like the existing `poll-ci-checks.sh` stub, and the fake `gh` for `pr view`): the stub answers `OPEN` then `MERGED` and `wait` ends `ended=merged`; the stub answers `OPEN` and the fake `gh` answers `reviewDecision` `APPROVED`, so `wait` ends `ended=approved` with no `pr merge` call; the stub answers `CLOSED` and `wait` ends `CHECK wait fail why=pr_closed pr=<n>`. Set `RELEASE_WAIT_SECONDS=0` in those runs.

Acceptance criteria (ids added by the orchestrator):
- T2.AC1: `release.sh wait 1.2.3 --pr 5` prints one `CHECK wait pass` or `CHECK wait fail` line at its end and calls `branch-landed.sh` and, on `OPEN`, only `gh pr view ... --json reviewDecision`; the three test cases above pass: `uv run pytest tests/skills/test_release_protocol.py -k wait -q`.
- T2.AC2: `poll_script` still finds `poll-ci-checks.sh` (the `merge` and `tag` tests that use it still pass).
- T2.AC3: No new wait script is added; `branch-landed.sh` is not edited.
- T2.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-protocol/scripts/release.sh:899
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: 172f6a6458495d1c49ae9c350530db6e9c0cdf35
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/scripts/release.sh b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
index ec94c42cd..c624bf15f 100755
--- a/src/superclaude/skills/sc-release-protocol/scripts/release.sh
+++ b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
@@ -1,11 +1,14 @@
 #!/bin/bash
-# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag).
+# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag, wait).
 #
-# Usage   : release.sh <state|open|before|merge|tag> <X.Y.Z> [--kind release|back]
+# Usage   : release.sh <state|open|before|merge|tag|wait> <X.Y.Z> [--kind release|back] [--pr <n>]
 # Output  : one line per check, "CHECK <name> pass|fail|stop code=<CODE> key=value ...".
 #           A stop or a fail exits 1; an act that is already done prints "CHECK already_final pass"
 #           and exits 0. The script writes no file in the checkout. A bad subcommand, version or
 #           flag prints the usage line only and exits 2.
+# Wait    : `wait <X.Y.Z> --pr <n>` reads the pull request with branch-landed.sh until it is merged
+#           or approved, and merges nothing. RELEASE_WAIT_SECONDS (default 60) is the one knob: the
+#           pause between reads, so a test can run the loop at once.
 # Roles   : the three branch roles (development, staging, release) are read from
 #           .github/branch-roles.conf; no branch name is typed here. The remote is the typed
 #           word origin, and it must be the fork (stop ORIGIN, the first check of every run).
@@ -30,6 +33,7 @@ SUB=""
 VERSION=""
 TITLE=""
 KIND=""
+PR_ARG=""
 ROOT=""
 DEV=""
 STG=""
@@ -54,7 +58,7 @@ ST_UNTAGGED_HEAD=""
 TG_PARENT=""  # the parent issue number read from the end of the remote tag message
 
 usage() {
-    printf 'Usage: release.sh <state|open|before|merge|tag> <X.Y.Z> [--kind release|back]\n'
+    printf 'Usage: release.sh <state|open|before|merge|tag|wait> <X.Y.Z> [--kind release|back] [--pr <n>]\n'
     exit 2
 }
 
@@ -634,12 +638,13 @@ cmd_open() {
         "$head" "$base" "$title" "$body" "$folder"
     exit 1
 }
-# poll_script: the pr-submit CI poller, installed copy first and the project copy second.
-poll_script() {
+# skill_script <skill> <script>: a script of another skill, installed copy first and the project
+# copy second.
+skill_script() {
     local candidate
     for candidate in \
-        "${HOME:-/nonexistent}/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh" \
-        "$ROOT/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh"; do
+        "${HOME:-/nonexistent}/.claude/skills/$1/scripts/$2" \
+        "$ROOT/.claude/skills/$1/scripts/$2"; do
         if [ -f "$candidate" ]; then
             printf '%s' "$candidate"
             return 0
@@ -648,6 +653,48 @@ poll_script() {
     return 1
 }
 
+# poll_script: the pr-submit CI poller.
+poll_script() { skill_script sc-pr-submit-protocol poll-ci-checks.sh; }
+
+# wait <version> --pr <n>: reads the pull request with branch-landed.sh until it is merged, or is
+# open and approved (the caller then reruns `merge` or `back`, which make the pinned merge; this
+# merges nothing and writes nothing). It prints one CHECK line when it ends. A closed or missing
+# pull request, or a lasting branch-landed.sh reason, ends it with a fail line; any other reason is
+# read again. RELEASE_WAIT_SECONDS (default 60) is the pause between reads.
+cmd_wait() {
+    local script out review reason
+    [ -n "$PR_ARG" ] || usage
+    script=$(skill_script sc-closeout-protocol branch-landed.sh) ||
+        fail wait why=wait_unreadable "pr=$PR_ARG" reason=missing_script
+    while :; do
+        out=$(cd "$ROOT" && bash "$script" "$PR_ARG" 2>/dev/null)
+        case "$out" in
+            MERGED*)
+                pass wait "pr=$PR_ARG" ended=merged
+                return 0
+                ;;
+            OPEN*)
+                review=$(gh pr view "$PR_ARG" --repo "$REPO" --json reviewDecision 2>/dev/null |
+                    jq -r '.reviewDecision // ""' 2>/dev/null)
+                if [ "$review" = APPROVED ]; then
+                    pass wait "pr=$PR_ARG" ended=approved
+                    return 0
+                fi
+                ;;
+            CLOSED* | NONE*) fail wait why=pr_closed "pr=$PR_ARG" ;;
+            UNKNOWN*)
+                reason=${out#*reason=}
+                case "$reason" in
+                    usage | no_origin | foreign_repo | no_jq)
+                        fail wait why=wait_unreadable "pr=$PR_ARG" "reason=$reason"
+                        ;;
+                esac
+                ;;
+        esac
+        sleep "${RELEASE_WAIT_SECONDS:-60}"
+    done
+}
+
 # checks <pr> <expected-head>: CHECKS reads the one JSON line of poll-ci-checks.sh. It stops when
 # the script is missing, exits non-zero or prints no JSON, lists no check, reports `polling` or
 # `findings`, or reports a head other than the expected one. A skipped check counts as passed in
@@ -864,12 +911,18 @@ parse_args() {
     VERSION=$2
     shift 2
     case "$SUB" in
-        state | open | before | merge | tag) ;;
+        state | open | before | merge | tag | wait) ;;
         *) usage ;;
     esac
     [[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || usage
     while [ $# -gt 0 ]; do
         case "$1" in
+            --pr)
+                [ $# -ge 2 ] || usage
+                [[ "$2" =~ ^[0-9]+$ ]] || usage
+                PR_ARG=$2
+                shift 2
+                ;;
             --kind)
                 [ $# -ge 2 ] || usage
                 case "$2" in release | back) KIND=$2 ;; *) usage ;; esac
@@ -892,6 +945,7 @@ main() {
         before) cmd_before ;;
         merge) cmd_merge ;;
         tag) cmd_tag ;;
+        wait) cmd_wait ;;
     esac
 }
 
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index 19122649c..c71a924df 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -3187,6 +3187,41 @@ def test_tag_a_pushed_tag_that_is_not_annotated_is_a_failed_proof(
     assert remote_peel(scratch) == m
 
 
+# -- wait ----------------------------------------------------------------------------
+
+LANDED_STUB = """#!/bin/bash
+# Fixture stub of branch-landed.sh: prints the next line of $FAKE_LANDED per read; the last repeats.
+n=$(cat "$FAKE_LANDED.n" 2>/dev/null || echo 0)
+echo $((n + 1)) > "$FAKE_LANDED.n"
+sed -n "$((n + 1))p" "$FAKE_LANDED" | grep . || tail -n 1 "$FAKE_LANDED"
+"""
+
+
+@pytest.mark.parametrize(
+    "reads,review,want",
+    [
+        (["OPEN pr=5 url=u", "MERGED pr=5 by=x"], None, "CHECK wait pass pr=5 ended=merged"),
+        (["OPEN pr=5 url=u"], "APPROVED", "CHECK wait pass pr=5 ended=approved"),
+        (["CLOSED pr=5 url=u"], None, "CHECK wait fail why=pr_closed pr=5"),
+    ],
+)  # fmt: skip
+def test_wait_ends_on_a_merge_an_approval_or_a_closed_pull_request(
+    scratch: Scratch, reads: list[str], review: str | None, want: str
+) -> None:
+    stub = scratch.home / ".claude/skills/sc-closeout-protocol/scripts/branch-landed.sh"
+    scratch._exec(stub, LANDED_STUB)
+    landed = scratch.root / "landed.txt"
+    landed.write_text("\n".join(reads) + "\n", encoding="utf-8")
+    scratch.state["answers"] = [
+        {"match": "pr view", "out": json.dumps({"reviewDecision": review})}
+    ]
+    scratch.save_state()
+    env = scratch.env(FAKE_LANDED=str(landed), RELEASE_WAIT_SECONDS="0")
+    res = scratch.release("wait", VERSION, "--pr", "5", env=env)
+    assert res.lines[-1] == want, res.stdout
+    assert not any(call[:2] == ["pr", "merge"] for call in scratch.gh_calls())
+
+
 # -- the script pinned by text scans ---------------------------------------------------
 
 PAGE = REPO_ROOT / "docs/developer-guide/release-procedure.md"

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-protocol/scripts/release.sh:2 anchor="Update the header comment: subcommand list and a one-line description." chk=amiss=n,false=n,harm=n,constraint=y family=header-comment fix=update line 2 and describe wait and RELEASE_WAIT_SECONDS in the header
F1.2 sev=blocking trigger=B4 ac=scope at=tests/skills/test_release_protocol.py:3203 anchor="one parametrized test, three cases" chk=amiss=n,false=n,harm=n,constraint=y family=test-scope fix=remove the gh_failed and no_jq cases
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
