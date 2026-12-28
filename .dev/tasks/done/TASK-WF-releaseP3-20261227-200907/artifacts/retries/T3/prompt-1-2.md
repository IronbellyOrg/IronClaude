5b261bd66e1cec92682d7d25760b9692ba388b4f
Review one task for spec compliance.

Task brief: ## Task 3: Fix the closeout scripts

In `src/superclaude/skills/sc-closeout-protocol/scripts/`. C-0854: in the origin parse of `branch-landed.sh` and of `resolve_repo` in `settle.sh`, also accept an https URL with a user part and a trailing slash (remove the slash before `.git`), never printing the URL. An ssh host alias stays refused. The parse stays written twice, a known note. C-0788: in `text_refused` of `settle.sh`, apply the title-quoting rule only to titles of at least 12 characters or 3 words. C-0789: in `write_done` and `write_not_done`, check the merger's profile name with `text_refused` before it enters the note and fall back to the login when refused; do the check in the calling function, not inside a command substitution, because `text_refused` can end the run. C-0850: add `precedent` to the usage message at the end of `settle.sh` and delete the two lines of the evidence step that set and discard `cut`. Update section 6 of `refs/settle.md` for the title rule and the name check.

Acceptance criteria:
- T3.AC1: New tests in `tests/skills/test_closeout_protocol.py` fail on the old scripts for: an origin URL with a user part and a trailing slash (also `repo.git/`) in both scripts, a pull request titled `Fix`, a profile name holding a closeout marker in both the closing note and the not-done note, and a usage message without `precedent`.
- T3.AC2: No output of either script holds the user part of the origin URL. The removal of the two `cut` lines has no behaviour to test.
- T3.AC3: A long title quoted in the text is still refused, and the existing tests of that file pass.
- T3.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1791
- T3.AC5: `./artifacts/outcomes-part3.md` has a line for C-0854, C-0788, C-0789 and C-0850.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Each task records one line per statement it handles in `./artifacts/outcomes-part3.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 5b261bd66e1cec92682d7d25760b9692ba388b4f
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
index 81d5ca9630..c942aa1172 100644
--- a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
+++ b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
@@ -6,3 +6,7 @@
 - C-0836 known note: forks are removed after the list is cut to 20 (50 in the state step), so very many fork pull requests with the same branch name would hide the real one, and the step would stop.
 - C-0864: fixed for the headers. `release.sh` and the four release-testing scripts say they work only in this repository; `release.sh` says the same on standard error when it refuses the origin. Known note: the four release-testing scripts say it in their headers only, not in their first refusal message.
 - C-0865: the two origin reductions and the two private-checkout checks are pinned by `tests/skills/test_release_shared_helpers.py`. Known notes: the two origin reductions differ for a trailing slash and a user part (listed in the test); the lookup of another skill's script in four release scripts stays unpinned; the copies in the pr-submit scripts are outside this issue's folders.
+- C-0854: fixed. `branch-landed.sh` and `settle.sh` accept an https origin with a user part and a trailing slash without printing the user part; test in `tests/skills/test_closeout_protocol.py`. Known notes: an ssh host alias stays refused; the origin parse stays written twice.
+- C-0788: fixed. The title rule in `settle.sh` applies only to titles of 12 characters or 3 words; section 6 of `refs/settle.md` says so; test in `tests/skills/test_closeout_protocol.py`.
+- C-0789: fixed. A merger's profile name that fails the text checks is replaced by the login in the closing note and the not-done note; tests in `tests/skills/test_closeout_protocol.py`.
+- C-0850: fixed. The usage message of `settle.sh` names `precedent`, and the two unused `cut` lines are gone; the usage message has a test in `tests/skills/test_closeout_protocol.py`.
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index e45147ee83..ae288d8b6f 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -22,8 +22,8 @@ src/superclaude/hooks/scripts/launch-level-guard.sh:722
 src/superclaude/hooks/scripts/launch-level-guard.sh:766
 src/superclaude/hooks/scripts/launch-level-pre-push.sh:516
 src/superclaude/rules/core/changelog_maintenance.md:140
-src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
-src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:693
+src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:124
+src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:700
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:51
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:291
diff --git a/src/superclaude/skills/sc-closeout-protocol/SKILL.md b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
index a32a013c20..8ed6513404 100644
--- a/src/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -50,7 +50,7 @@ Every output file starts as a copy of its template (stub first) and is filled in
 - Nothing is ever pushed to, fetched from or opened against any repo other than `origin`. The only fetch is the one inside `scripts/branch-landed.sh`.
 - This skill's session writes one file itself, `done-verdict.md` in the private temporary directory that `settle.sh evidence` makes, and runs one command that saves the private working-time record of step (f) with its lock file; all are outside the checkout, so `git status` stays unchanged. Every write to GitHub or Orca is made by `scripts/settle.sh` (a note, a close, a task update) after a read.
 - Completed means merged. Deployed means verified in the place it runs. This version never writes the word "deployed": no output of this skill or its scripts contains it, and a later change needs a recorded check (`refs/settle.md`).
-- People are credited by name (their profile name, else their login). The agent and the model are never named, and the pull request title is never quoted.
+- People are credited by name (their profile name, else their login). The agent and the model are never named, and the pull request title is never quoted (a title under 12 characters and 3 words is an ordinary word and may appear).
 - The tools of this skill are `Read, Write, Edit, Bash`. The model's reading is bounded by a script: `settle.sh evidence` writes one file of fixed size (at most 30 comments, 10 pull requests, 100 file names each, 40 check results of the target pull request, 100 timeline events), and "read that file and `refs/done-check.md` and nothing else" is an instruction to this session, not a lock.
 - Plain English, no em or en dashes, no secret printed or written.
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
index 00b09509c6..3146052d21 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
@@ -159,9 +159,9 @@ The closing note carries one sentence, `--what`, written by the model: one plain
 
 ## 6. The name rule and the matching rule
 
-No output names the agent or the model, and the pull request title is never quoted. People are credited by name: the name on the merger's public profile, else the login; a merger that GitHub does not report is written "someone GitHub does not name".
+No output names the agent or the model, and the pull request title is never quoted when it is long enough to be a quotation: 12 characters or 3 words. A shorter title, such as one word, is an ordinary word and may appear in a sentence. People are credited by name: the name on the merger's public profile, else the login; a merger that GitHub does not report is written "someone GitHub does not name". A profile name that fails the name, dash, marker or token checks below is not written, and the login is used in its place.
 
-`scripts/deny-names.txt` holds the names (it is the one accepted place that lists them). The script refuses a verdict file, and replaces a `--what` sentence, whose text holds a listed name, the target pull request's title (any letter case), an em dash or an en dash, or the text of a closeout marker (`sc:closeout pr=`) or a precedent marker (`sc:precedent`), which only this script writes, so a criterion copied from an issue can never plant one in a posted note. The precedent step applies the same rule to its `--what` sentence, which is cut to 25 words and falls back to "`<k>` files changed." when refused. Matching rule for a name: case-insensitive, as a whole word; a name inside a path or file-name token (a run of letters, digits, underscore, dot, slash and hyphen that holds a slash, or a dot followed by a letter or digit, such as `skills/x.md` or `.config/settings.json`) is not a match, so a criterion that cites a repository path passes.
+`scripts/deny-names.txt` holds the names (it is the one accepted place that lists them). The script refuses a verdict file, and replaces a `--what` sentence, whose text holds a listed name, the target pull request's title (any letter case; only a title of 12 characters or 3 words or more), an em dash or an en dash, or the text of a closeout marker (`sc:closeout pr=`) or a precedent marker (`sc:precedent`), which only this script writes, so a criterion copied from an issue can never plant one in a posted note. The precedent step applies the same rule to its `--what` sentence, which is cut to 25 words and falls back to "`<k>` files changed." when refused. Matching rule for a name: case-insensitive, as a whole word; a name inside a path or file-name token (a run of letters, digits, underscore, dot, slash and hyphen that holds a slash, or a dot followed by a letter or digit, such as `skills/x.md` or `.config/settings.json`) is not a match, so a criterion that cites a repository path passes.
 
 The same refusal covers a token-shaped string: a key, token or password written the way the credential scanner of the audit command looks for them (an access key, a GitHub or Slack or Stripe token, a private key header, or a password, token or API key written as a name, a colon or equals sign and a long value). The script reads the text with `grep`, prints only the fixed line "the text holds a token-shaped string", and never prints or copies the match. If the check itself cannot run (`grep` fails), the text is refused with the fixed line "the text could not be checked for token-shaped strings"; nothing is sent. The scanner's placeholder exclusion is not applied, so a token-shaped string is refused even when its line holds a placeholder word.
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh
index a4f4cb5760..cbb2136d9b 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh
@@ -88,7 +88,10 @@ command -v jq >/dev/null 2>&1 || unknown no_jq "jq is required"
 
 # Parse origin into owner/repo (Jay's parse, kept).
 url=$(git remote get-url origin 2>/dev/null </dev/null || true)
+url=${url%/}
 url=${url%.git}
+# An https URL may carry a user part (a token); it is dropped, never printed.
+[[ ! "$url" =~ ^https://[^/@]+@github\.com/(.*)$ ]] || url="https://github.com/${BASH_REMATCH[1]}"
 url=${url#git@github.com:}
 url=${url#https://github.com/}
 url=${url#ssh://git@github.com/}
diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index ea0cc9049a..62544599fd 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -131,7 +131,10 @@ resolve_repo() {
     command -v jq >/dev/null 2>&1 || setfail no_jq "jq is required"
     local url re='^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$'
     url=$(git remote get-url origin 2>/dev/null </dev/null || true)
+    url=${url%/}
     url=${url%.git}
+    # An https URL may carry a user part (a token); it is dropped, never printed.
+    [[ ! "$url" =~ ^https://[^/@]+@github\.com/(.*)$ ]] || url="https://github.com/${BASH_REMATCH[1]}"
     url=${url#git@github.com:}
     url=${url#https://github.com/}
     url=${url#ssh://git@github.com/}
@@ -233,7 +236,11 @@ TOKEN_PATTERNS
         printf 'settle: the text holds a precedent marker\n' >&2
         return 0
     fi
-    if [ -n "$title" ] && grep -qiF -- "$title" "$file"; then
+    # A short title ("Fix") is an ordinary word, not a quotation: the rule needs 12
+    # characters or 3 words.
+    local words
+    read -ra words <<<"$title"
+    if { [ "${#title}" -ge 12 ] || [ "${#words[@]}" -ge 3 ]; } && grep -qiF -- "$title" "$file"; then
         printf 'settle: the text quotes the pull request title\n' >&2
         return 0
     fi
@@ -784,6 +791,16 @@ link_sentence() {
     esac
 }
 
+# set_merger_name: MERGER is the name the note credits; a profile name that the text checks
+# refuse becomes the login. Call it directly, never inside $(): text_refused can end the run.
+set_merger_name() {
+    MERGER=$(merger_name)
+    printf '%s\n' "$MERGER" >"$WORK/merger.txt"
+    if text_refused "$WORK/merger.txt" ""; then
+        MERGER=$(jq -r '.mergedBy.login // "someone GitHub does not name"' <<<"$PRJ" 2>/dev/null)
+    fi
+}
+
 write_done() {
     # The two guarded writes of a done verdict.
     local what name date commit sentence_file
@@ -796,7 +813,8 @@ write_done() {
     if [ -z "$what" ] || text_refused "$sentence_file" "$PR_TITLE"; then
         what="$PR_FILES files changed."
     fi
-    name=$(merger_name)
+    set_merger_name
+    name=$MERGER
     date=$(jq -r '(.mergedAt // "") | split("T")[0]' <<<"$PRJ" 2>/dev/null)
     commit=$(jq -r '(.mergeCommit.oid // "unknown") | .[0:7]' <<<"$PRJ" 2>/dev/null)
     [ -n "$date" ] || date=unknown
@@ -813,7 +831,8 @@ write_not_done() {
     if [ "$MARK_FOUND" -eq 1 ]; then
         note=already_there
     else
-        name=$(merger_name)
+        set_merger_name
+        name=$MERGER
         date=$(jq -r '(.mergedAt // "") | split("T")[0]' <<<"$PRJ" 2>/dev/null)
         commit=$(jq -r '(.mergeCommit.oid // "unknown") | .[0:7]' <<<"$PRJ" 2>/dev/null)
         [ -n "$date" ] || date=unknown
@@ -1334,7 +1353,7 @@ cmd_evidence() {
     done
 
     # Pull requests read: at most 10 (the target first), one header each.
-    local k=0 num pj files_total listed ptrunc state cut body_limit nchecks nshown
+    local k=0 num pj files_total listed ptrunc state body_limit nchecks nshown
     for num in $numbers; do
         pj=$(gh pr view "$num" --repo "$GH_REPO" --json state,mergedAt,baseRefName,body,files,changedFiles </dev/null 2>/dev/null) ||
             ev_fail "pull request $num could not be read"
@@ -1386,8 +1405,6 @@ cmd_evidence() {
     local events
     events=$(jq 'length' <<<"$tl")
     [ "$events" -lt 100 ] || truncated=yes
-    cut=$(grep -c '^## ' "$ev" || true)
-    : "$cut"
     printf 'EVIDENCE ok prs=%s comments=%s events=%s truncated=%s dir=%s\n' "$k" "$shown" "$events" "$truncated" "$EV_DIR"
     exit 0
 }
@@ -1787,7 +1804,7 @@ cmd_terminal() {
 # main
 # ---------------------------------------------------------------------------
 
-[ $# -ge 1 ] || setfail usage "usage: settle.sh issue|audit|evidence|task|terminal|check (see the header of this file)"
+[ $# -ge 1 ] || setfail usage "usage: settle.sh issue|audit|evidence|precedent|task|terminal|check (see the header of this file)"
 sub=$1
 shift
 case "$sub" in
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index dd0a801700..7a91cb233c 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -1327,6 +1327,25 @@ def test_truth_no_origin_or_not_github_is_no_origin(scratch: Scratch) -> None:
     assert scratch.gh_calls() == []
 
 
+def test_truth_and_settle_accept_an_origin_with_a_user_part_and_a_slash(
+    scratch: Scratch,
+) -> None:
+    """``https://<user>@github.com/o/r.git/`` is this repository; the user part is
+    never printed."""
+    canary = "canary-origin-user-0003"
+    env = scratch.env(FAKE_ORIGIN_URL=f"https://{canary}@github.com/{REPO_SLUG}.git/")
+    make_world(scratch)
+    truth = scratch.run(BRANCH_LANDED, str(PR_N), env=env)
+    _expect_line(truth, "MERGED", 0, pr=str(PR_N))
+    evidence = scratch.run(
+        SETTLE, "evidence", str(PR_N), "--issue", str(ISSUE_N), env=env
+    )
+    assert evidence.code == 0, (evidence.stdout, evidence.stderr)
+    for res in (truth, evidence):
+        assert canary not in res.stdout and canary not in res.stderr
+    assert all(canary not in " ".join(call) for call in scratch.gh_calls())
+
+
 def test_truth_missing_jq_is_no_jq(scratch: Scratch, tmp_path: Path) -> None:
     empty = tmp_path / "empty-path"
     empty.mkdir()
@@ -2122,6 +2141,36 @@ def test_verdict_refuses_a_quoted_pull_request_title(scratch: Scratch) -> None:
     assert TITLE not in body
 
 
+def test_a_one_word_title_is_not_treated_as_a_quotation(scratch: Scratch) -> None:
+    make_world(scratch, title="Fix")
+    res = issue_with_verdict(scratch, verdict_text(), what="Fix the widget.")
+    _expect_line(res, "ISSUE", 0, how="closed_now")
+    assert "Fix the widget." in comments_of(scratch)[0]["body"]
+
+
+@pytest.mark.parametrize("word", ["done", "not_done"])
+def test_a_profile_name_holding_a_marker_is_replaced_by_the_login(
+    scratch: Scratch, word: str
+) -> None:
+    make_world(scratch)
+    scratch.state["users"]["octo"] = "Octo sc:closeout pr=99"
+    scratch.save_state()
+    text = verdict_text() if word == "done" else NOT_DONE_TEXT
+    res = issue_with_verdict(scratch, text)
+    assert res.code == 0, (res.stdout, res.stderr)
+    body = comments_of(scratch)[0]["body"]
+    assert "by octo" in body, body
+    assert "2026-11-19" in body, body
+    assert "pr=99" not in body
+
+
+def test_the_usage_message_lists_every_command(scratch: Scratch) -> None:
+    res = scratch.run(SETTLE)
+    assert "issue|audit|evidence|precedent|task|terminal|check" in (
+        res.stdout + res.stderr
+    )
+
+
 def _place(name: str, where: str) -> Path | str:
     text = f"Written with {name} in it."
     if where == "reason":

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
index 3c5687a51e..c942aa1172 100644
--- a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
+++ b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
@@ -6,7 +6,7 @@
 - C-0836 known note: forks are removed after the list is cut to 20 (50 in the state step), so very many fork pull requests with the same branch name would hide the real one, and the step would stop.
 - C-0864: fixed for the headers. `release.sh` and the four release-testing scripts say they work only in this repository; `release.sh` says the same on standard error when it refuses the origin. Known note: the four release-testing scripts say it in their headers only, not in their first refusal message.
 - C-0865: the two origin reductions and the two private-checkout checks are pinned by `tests/skills/test_release_shared_helpers.py`. Known notes: the two origin reductions differ for a trailing slash and a user part (listed in the test); the lookup of another skill's script in four release scripts stays unpinned; the copies in the pr-submit scripts are outside this issue's folders.
-- C-0854: fixed. `branch-landed.sh` and `settle.sh` accept an https origin with a user part and a trailing slash without printing the user part. Known notes: an ssh host alias stays refused; the origin parse stays written twice.
-- C-0788: fixed. The title rule in `settle.sh` applies only to titles of 12 characters or 3 words; section 6 of `refs/settle.md` says so.
+- C-0854: fixed. `branch-landed.sh` and `settle.sh` accept an https origin with a user part and a trailing slash without printing the user part; test in `tests/skills/test_closeout_protocol.py`. Known notes: an ssh host alias stays refused; the origin parse stays written twice.
+- C-0788: fixed. The title rule in `settle.sh` applies only to titles of 12 characters or 3 words; section 6 of `refs/settle.md` says so; test in `tests/skills/test_closeout_protocol.py`.
 - C-0789: fixed. A merger's profile name that fails the text checks is replaced by the login in the closing note and the not-done note; tests in `tests/skills/test_closeout_protocol.py`.
-- C-0850: fixed. The usage message of `settle.sh` names `precedent`, and the two unused `cut` lines are gone.
+- C-0850: fixed. The usage message of `settle.sh` names `precedent`, and the two unused `cut` lines are gone; the usage message has a test in `tests/skills/test_closeout_protocol.py`.
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index e45147ee83..ae288d8b6f 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -22,8 +22,8 @@ src/superclaude/hooks/scripts/launch-level-guard.sh:722
 src/superclaude/hooks/scripts/launch-level-guard.sh:766
 src/superclaude/hooks/scripts/launch-level-pre-push.sh:516
 src/superclaude/rules/core/changelog_maintenance.md:140
-src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
-src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:693
+src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:124
+src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:700
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:51
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:291
diff --git a/src/superclaude/skills/sc-closeout-protocol/SKILL.md b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
index a32a013c20..8ed6513404 100644
--- a/src/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -50,7 +50,7 @@ Every output file starts as a copy of its template (stub first) and is filled in
 - Nothing is ever pushed to, fetched from or opened against any repo other than `origin`. The only fetch is the one inside `scripts/branch-landed.sh`.
 - This skill's session writes one file itself, `done-verdict.md` in the private temporary directory that `settle.sh evidence` makes, and runs one command that saves the private working-time record of step (f) with its lock file; all are outside the checkout, so `git status` stays unchanged. Every write to GitHub or Orca is made by `scripts/settle.sh` (a note, a close, a task update) after a read.
 - Completed means merged. Deployed means verified in the place it runs. This version never writes the word "deployed": no output of this skill or its scripts contains it, and a later change needs a recorded check (`refs/settle.md`).
-- People are credited by name (their profile name, else their login). The agent and the model are never named, and the pull request title is never quoted.
+- People are credited by name (their profile name, else their login). The agent and the model are never named, and the pull request title is never quoted (a title under 12 characters and 3 words is an ordinary word and may appear).
 - The tools of this skill are `Read, Write, Edit, Bash`. The model's reading is bounded by a script: `settle.sh evidence` writes one file of fixed size (at most 30 comments, 10 pull requests, 100 file names each, 40 check results of the target pull request, 100 timeline events), and "read that file and `refs/done-check.md` and nothing else" is an instruction to this session, not a lock.
 - Plain English, no em or en dashes, no secret printed or written.
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
index 66f5095239..3146052d21 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
@@ -161,7 +161,7 @@ The closing note carries one sentence, `--what`, written by the model: one plain
 
 No output names the agent or the model, and the pull request title is never quoted when it is long enough to be a quotation: 12 characters or 3 words. A shorter title, such as one word, is an ordinary word and may appear in a sentence. People are credited by name: the name on the merger's public profile, else the login; a merger that GitHub does not report is written "someone GitHub does not name". A profile name that fails the name, dash, marker or token checks below is not written, and the login is used in its place.
 
-`scripts/deny-names.txt` holds the names (it is the one accepted place that lists them). The script refuses a verdict file, and replaces a `--what` sentence, whose text holds a listed name, the target pull request's title (any letter case), an em dash or an en dash, or the text of a closeout marker (`sc:closeout pr=`) or a precedent marker (`sc:precedent`), which only this script writes, so a criterion copied from an issue can never plant one in a posted note. The precedent step applies the same rule to its `--what` sentence, which is cut to 25 words and falls back to "`<k>` files changed." when refused. Matching rule for a name: case-insensitive, as a whole word; a name inside a path or file-name token (a run of letters, digits, underscore, dot, slash and hyphen that holds a slash, or a dot followed by a letter or digit, such as `skills/x.md` or `.config/settings.json`) is not a match, so a criterion that cites a repository path passes.
+`scripts/deny-names.txt` holds the names (it is the one accepted place that lists them). The script refuses a verdict file, and replaces a `--what` sentence, whose text holds a listed name, the target pull request's title (any letter case; only a title of 12 characters or 3 words or more), an em dash or an en dash, or the text of a closeout marker (`sc:closeout pr=`) or a precedent marker (`sc:precedent`), which only this script writes, so a criterion copied from an issue can never plant one in a posted note. The precedent step applies the same rule to its `--what` sentence, which is cut to 25 words and falls back to "`<k>` files changed." when refused. Matching rule for a name: case-insensitive, as a whole word; a name inside a path or file-name token (a run of letters, digits, underscore, dot, slash and hyphen that holds a slash, or a dot followed by a letter or digit, such as `skills/x.md` or `.config/settings.json`) is not a match, so a criterion that cites a repository path passes.
 
 The same refusal covers a token-shaped string: a key, token or password written the way the credential scanner of the audit command looks for them (an access key, a GitHub or Slack or Stripe token, a private key header, or a password, token or API key written as a name, a colon or equals sign and a long value). The script reads the text with `grep`, prints only the fixed line "the text holds a token-shaped string", and never prints or copies the match. If the check itself cannot run (`grep` fails), the text is refused with the fixed line "the text could not be checked for token-shaped strings"; nothing is sent. The scanner's placeholder exclusion is not applied, so a token-shaped string is refused even when its line holds a placeholder word.
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index 786c27e80c..62544599fd 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -833,7 +833,7 @@ write_not_done() {
     else
         set_merger_name
         name=$MERGER
-        date=$(jq -r'(.mergedAt // "") | split("T")[0]' <<<"$PRJ" 2>/dev/null)
+        date=$(jq -r '(.mergedAt // "") | split("T")[0]' <<<"$PRJ" 2>/dev/null)
         commit=$(jq -r '(.mergeCommit.oid // "unknown") | .[0:7]' <<<"$PRJ" 2>/dev/null)
         [ -n "$date" ] || date=unknown
         post_note "$TEMPLATES_DIR/not-done-note.md" "$ND_MARK" \
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index d36f568dd7..7a91cb233c 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -2160,6 +2160,7 @@ def test_a_profile_name_holding_a_marker_is_replaced_by_the_login(
     assert res.code == 0, (res.stdout, res.stderr)
     body = comments_of(scratch)[0]["body"]
     assert "by octo" in body, body
+    assert "2026-11-19" in body, body
     assert "pr=99" not in body
 
 

Earlier blocking findings of this start (empty on the first review): 
F1.1 ac=scope sev=blocking at=src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:836 anchor=src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:858 chk=n,y,n,n family=not-done-date-typo fix=restore the space in `jq -r '...'` and assert the merge date in a not-done note test: every not-done note posted "on unknown".
F1.2 ac=scope sev=blocking at=docs/testing/release/a6-baseline.md:25 chk=n,n,n,y family=a6-baseline-rows fix=change `branch-landed.sh:121` to `:124` and `settle.sh:693` to `:700`.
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
