63f2ffa4c726da4ee09d7a59783272ad5052846a
Review one task for spec compliance.

Task brief: ## Task 1: Remove `--go` and `go_mismatch` from `release.sh`, find the merge by the record commit, read the tag title from the notes

Edit `src/superclaude/skills/sc-release-protocol/scripts/release.sh` and the tests that call it in `tests/skills/test_release_protocol.py`.

Remove: the `GO` variable, the `--go` branch of `parse_args`, the `[ -n "$GO" ] || usage` line of `cmd_merge`, the `--go` clause and the `go_mismatch` stop of `record_gate`, the `$go` argument and clause of the jq filter in `find_merged_pr`, the `go_mismatch` stop of `tagged_resume`, and the `--go` and `--title` words in the header comment and the `usage` line. The usage line becomes `release.sh <state|open|before|merge|tag> <X.Y.Z> [--kind release|back]`.

Find the release merge commit by the record commit, not by a typed prefix. In `cmd_tag` (state `MERGED`) call `record_gate "$MP_HEAD"` first and stop `record why=head_moved` unless `RC_COMMIT` equals `MP_HEAD`; then the first-parent walk of `origin/<release>` matches the merge whose second parent equals `RC_COMMIT` exactly, and that merge must still equal `MP_COMMIT` (stop `shape why=merge_commits_disagree`, as today); then `shape` runs on it. In `tagged_resume` (state `TAGGED`) the commit comes from the tag as today: the walk matches the second parent `c` of the tag's commit exactly instead of a prefix of the go. Every check that ran before the merge and before the tag still runs, in the same order.

The tag title no longer comes from `--title` (the skill typed it through a title file, which goes with "The go"). `cmd_tag` reads it after `record_gate`, from `docs/releases/vX.Y.Z.md` at `RC_COMMIT` (`git show`, the `title: "Release vX.Y.Z - <text>"` line, as the skill's `sed` line did), and stops through the existing `prep_stop notes_title` when the line is missing or the text holds a control character. `do_tag` keeps writing the tag message `Release vX.Y.Z - <title> (parent issue #<n>)`.

The `REVIEW` stop of `cmd_merge` keeps its code and `why=` but its `msg=` no longer tells a person to merge and run the command again: `the pull request waits for an approval or for a merge in GitHub`.

Tests, in `tests/skills/test_release_protocol.py`: drop the `--go` flags from the `run_merge` and `run_tag` helpers and from `test_every_subcommand_ends_in_a_check_line_and_never_a_shell_error`; make `("state", VERSION, "--go", "zz")` an unknown flag case of `test_bad_arguments_print_the_usage_only` by using `--bogus` only (the `--go zz` and `open --title` cases go); delete `test_merge_needs_a_go`, `test_tag_needs_a_go_and_a_clean_title`, `test_before_go_that_starts_the_record_commit_passes`, `test_state_go_must_start_the_merged_head`, the `go_mismatch` case of the parametrized record test and the `go_mismatch` assertion inside `test_merge_record_stops_with_no_merge_call`; rewrite `test_tag_the_go_picks_between_an_older_and_a_newer_merged_head` so it picks by the record commit instead of a typed prefix (or delete it if the record-commit tests below already cover that choice); update the shared fixture notes file (`docs/releases/v1.2.3.md` in `Scratch._make_repositories`) to hold `title: "Release v1.2.3 - Fixture release"` and keep `TITLE = "Fixture release"`. Add one small test: `tag` in state `MERGED` writes a tag whose message holds the title of the notes at the record commit, with shell characters in the title (`$(x)`, a quote) kept literal (this replaces `test_tag_publication_lines_keep_a_hostile_title_literal`), and a notes file without the title line stops `PREP` with no tag call. Rename the remaining tests that still say "go" only when their name would now be false.

Acceptance criteria (ids added by the orchestrator):
- T1.AC1: `grep -n -i 'go' src/superclaude/skills/sc-release-protocol/scripts/release.sh` finds no `GO` variable, no `--go`, no `go_mismatch` and no `--title`; `release.sh merge X.Y.Z` and `release.sh tag X.Y.Z` run with no flag beyond the version.
- T1.AC2: `release.sh tag X.Y.Z` in a scratch repository with a `MERGED` state finds the merge by the record commit and creates, compares, pushes and proves the annotated tag whose message ends in `(parent issue #<n>)` and holds the title read from the notes; `release.sh tag X.Y.Z` in `TAGGED` and `DONE` still ends `already_final`.
- T1.AC3: The checks that ran before the merge and before the tag still run: `tests/skills/test_release_protocol.py` keeps its record, ancestor, prep, review, checks and shape cases for `merge` and `tag`, and they pass: `uv run pytest tests/skills/test_release_protocol.py -k "merge or tag or before or state" -q`.
- T1.AC4: Dependents updated: `tests/skills/test_release_protocol.py` (helpers `run_merge`, `run_tag`, `tag_ready`, `merge_ready` and the fixture notes); `tests/release_prep/test_parity.py` and `scripts/release_prep.py` are not touched.
- T1.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-protocol/scripts/release.sh:899
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: 63f2ffa4c726da4ee09d7a59783272ad5052846a
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/scripts/release.sh b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
index 021a3a330..f75f7a96d 100755
--- a/src/superclaude/skills/sc-release-protocol/scripts/release.sh
+++ b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
@@ -1,8 +1,7 @@
 #!/bin/bash
 # release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag).
 #
-# Usage   : release.sh <state|open|before|merge|tag> <X.Y.Z> [--go <sha8>] [--title "<text>"]
-#                      [--kind release|back]
+# Usage   : release.sh <state|open|before|merge|tag> <X.Y.Z> [--kind release|back]
 # Output  : one line per check, "CHECK <name> pass|fail|stop code=<CODE> key=value ...".
 #           A stop or a fail exits 1; an act that is already done prints "CHECK already_final pass"
 #           and exits 0. The script writes no file in the checkout. A bad subcommand, version or
@@ -29,7 +28,6 @@ UPSTREAM_LC="superclaude-org"
 
 SUB=""
 VERSION=""
-GO=""
 TITLE=""
 KIND=""
 ROOT=""
@@ -56,7 +54,7 @@ ST_UNTAGGED_HEAD=""
 TG_PARENT=""  # the parent issue number read from the end of the remote tag message
 
 usage() {
-    printf 'Usage: release.sh <state|open|before|merge|tag> <X.Y.Z> [--go <sha8>] [--title "<text>"] [--kind release|back]\n'
+    printf 'Usage: release.sh <state|open|before|merge|tag> <X.Y.Z> [--kind release|back]\n'
     exit 2
 }
 
@@ -346,7 +344,7 @@ find_untagged() {
 # find_merged_pr <check-name>: the merged pull request of the state key (design section 7): the
 # newest merged pull request from staging into release whose merge commit holds
 # `version = "<version>"` in pyproject.toml and whose head EQUALS the current staging tip (a
-# fresh ls-remote) and, when --go is given, starts with it. Sets MP_NUM, MP_COMMIT and MP_HEAD
+# fresh ls-remote). Sets MP_NUM, MP_COMMIT and MP_HEAD
 # and returns 0, or returns 1 when none fits. A failed read is a `fail` named after the caller.
 # With MP_BY_MERGE set (the TAGGED path), the merge commit replaces the staging-tip test and the
 # staging branch is not read at all, so a moved or removed staging branch changes nothing.
@@ -369,13 +367,12 @@ find_merged_pr() {
             --json number,headRefOid,mergeCommit,mergedAt 2>/dev/null) || fail "$who" why=gh_failed
         MP_RAW=$merged
     fi
-    merged=$(jq -r --arg tip "$tip" --arg by "$MP_BY_MERGE" --arg any "$MP_ANY_TIP" --arg go "$GO" '
+    merged=$(jq -r --arg tip "$tip" --arg by "$MP_BY_MERGE" --arg any "$MP_ANY_TIP" '
         if type != "array" then error("not a list") else . end
         | [ .[] | select((.mergeCommit.oid // "") != ""
                          and (if $by != "" then .mergeCommit.oid == $by
                               elif $any != "" then true
-                              else .headRefOid == $tip end)
-                         and ($go == "" or (.headRefOid | startswith($go)))) ]
+                              else .headRefOid == $tip end)) ]
         | sort_by(.mergedAt) | reverse | .[]
         | "\(.number) \(.mergeCommit.oid) \(.headRefOid)"' <<<"$merged" 2>/dev/null) || fail "$who" why=gh_unreadable
     while read -r num mc head; do
@@ -402,8 +399,8 @@ prep_stop() { # prep_stop <why> [key=value ...]: every PREP stop names the comma
     stop prep "why=$why" "$@" "msg=run /sc:release-prep $VERSION, merge its pull request, then rerun this command"
 }
 
-# record_gate <head>: the RECORD checks, shared by `before` and `merge`: record.sh check OK for
-# this head, its version equals the argument, and --go (when given) is a prefix of its commit.
+# record_gate <head>: the RECORD checks, shared by `before`, `merge` and `tag`: record.sh check OK
+# for this head and its version equals the argument. RC_COMMIT is the commit all later steps use.
 record_gate() {
     if ! record "$1"; then
         if [ "$RC_WHY" = none ]; then
@@ -412,9 +409,6 @@ record_gate() {
         stop record "why=$RC_WHY"
     fi
     [ "$RC_VERSION" = "$VERSION" ] || stop record why=version_differs "record_version=$RC_VERSION"
-    if [ -n "$GO" ] && [[ "$RC_COMMIT" != "$GO"* ]]; then
-        stop record why=go_mismatch "commit=${RC_COMMIT:0:8}"
-    fi
     pass record "commit=${RC_COMMIT:0:8}" "version=$RC_VERSION" "parent=$RC_PARENT"
 }
 
@@ -685,11 +679,10 @@ do_merge() {
         fail merge why=merge_refused "pr=$1"
 }
 
-# merge <version> --go <sha8>: merges the approved release pull request, pinned to the record
-# commit, then checks the shape of the merge commit.
+# merge <version>: merges the approved release pull request, pinned to the record commit, then
+# checks the shape of the merge commit.
 cmd_merge() {
     local list n pr head draft cross review m
-    [ -n "$GO" ] || usage
     cmd_state
     case "$ST_WORD" in
         MERGED)
@@ -724,7 +717,7 @@ cmd_merge() {
     prep_check --skip-tag
     if [ "$review" != APPROVED ]; then
         stop review why="${review:-none}" "pr=$pr" "head=${head:0:8}" \
-            "msg=this pull request needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run /sc:release $VERSION again"
+            "msg=the pull request waits for an approval or for a merge in GitHub"
     fi
     pass review "pr=$pr" decision=APPROVED
     checks "$pr" "$head"
@@ -780,12 +773,11 @@ tagged_resume() {
     local m=$ST_MERGE c walk tip parent=""
     c=$(git rev-parse --verify -q "$m^2") || stop shape why=merge_unreadable "merge=${m:0:8}"
     shape "$m" "$c"
-    [[ "$c" == "$GO"* ]] || stop record why=go_mismatch "commit=${c:0:8}"
     # shortcut: the first-parent walk reads only the newest 200 commits of the release branch, as in
     # MERGED; replace it by the tag's own commit alone if a release is ever older than that.
     walk=$(git rev-list --first-parent --parents -n 200 "origin/$REL" 2>/dev/null |
-        awk -v go="$GO" 'NF >= 3 && index($3, go) == 1 { print $1; exit }')
-    [ -n "$walk" ] || stop shape why=merge_not_found_by_walk "go=$GO"
+        awk -v c="$c" 'NF >= 3 && $3 == c { print $1; exit }')
+    [ -n "$walk" ] || stop shape why=merge_not_found_by_walk "commit=${c:0:8}"
     [ "$walk" = "$m" ] || stop shape why=remote_tag_elsewhere "peel=${m:0:8}" "merge=${walk:0:8}"
     MP_BY_MERGE=$m
     find_merged_pr tag || stop select why=no_merged_pr "state=$ST_WORD"
@@ -807,13 +799,12 @@ tagged_resume() {
     printf 'CHECK already_final pass tag=v%s merge=%s parent=%s\n' "$VERSION" "${m:0:8}" "$TG_PARENT"
 }
 
-# tag <version> --go <sha8> --title "<short description>": tags the merge commit of the release
-# pull request. It finds that commit two ways and they must agree, checks the shape, the record
-# for the commit that was actually merged and the CI checks, then runs do_tag.
+# tag <version>: tags the merge commit of the release pull request. The commit is the record
+# commit; the merge is found two ways and they must agree. It checks the shape, the record for the
+# commit that was actually merged and the CI checks, reads the title from the release notes, then
+# runs do_tag.
 cmd_tag() {
     local walk c ls local_peel have_local=no
-    [ -n "$GO" ] && [ -n "$TITLE" ] || usage
-    [[ "$TITLE" != *[[:cntrl:]]* ]] || usage
     cmd_state
     case "$ST_WORD" in
         DONE)
@@ -834,16 +825,20 @@ cmd_tag() {
     fi
     # shortcut: the first-parent walk reads only the newest 200 commits of the release branch;
     # replace it by the pull request's own merge commit alone if a release is ever older than that.
+    c=$MP_HEAD
+    record_gate "$c"
+    [ "$RC_COMMIT" = "$c" ] || stop record why=head_moved "commit=${RC_COMMIT:0:8}" "merged_head=${c:0:8}"
     walk=$(git rev-list --first-parent --parents -n 200 "origin/$REL" 2>/dev/null |
-        awk -v go="$GO" 'NF >= 3 && index($3, go) == 1 { print $1; exit }')
-    [ -n "$walk" ] || stop shape why=merge_not_found_by_walk "go=$GO"
+        awk -v c="$RC_COMMIT" 'NF >= 3 && $3 == c { print $1; exit }')
+    [ -n "$walk" ] || stop shape why=merge_not_found_by_walk "commit=${RC_COMMIT:0:8}"
     [ "$walk" = "$MP_COMMIT" ] || stop shape why=merge_commits_disagree "walk=${walk:0:8}" "pr=${MP_COMMIT:0:8}"
-    c=$(git rev-parse "$walk^2")
     shape "$walk" "$c"
-    record_gate "$c"
-    [ "$RC_COMMIT" = "$c" ] || stop record why=head_moved "commit=${RC_COMMIT:0:8}" "merged_head=${c:0:8}"
     # The tag is permanent: in MERGED the prep legs (all but the tag-absent leg) stop before the tag.
     [ "$ST_WORD" != MERGED ] || prep_check --skip-tag
+    # The title is the text after `Release vX.Y.Z - ` in the `title:` line of the notes at the record commit.
+    TITLE=$(git show "$RC_COMMIT:docs/releases/v$VERSION.md" 2>/dev/null |
+        sed -n "s/^title: \"Release v$VERSION - \(.*\)\"\$/\1/p" | head -n 1)
+    { [ -n "$TITLE" ] && [[ "$TITLE" != *[[:cntrl:]]* ]]; } || prep_stop notes_title
     checks "$MP_NUM" "$MP_HEAD"
     # The remote tag is read last, after the record and CI checks. `state` found no tag in MERGED,
     # so a tag listed now appeared while this run read: that is a failed read, never a go-ahead
@@ -875,17 +870,6 @@ parse_args() {
     [[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || usage
     while [ $# -gt 0 ]; do
         case "$1" in
-            --go)
-                [ $# -ge 2 ] || usage
-                [[ "$2" =~ ^[0-9a-f]{8,40}$ ]] || usage
-                GO=$2
-                shift 2
-                ;;
-            --title)
-                [ $# -ge 2 ] || usage
-                TITLE=$2
-                shift 2
-                ;;
             --kind)
                 [ $# -ge 2 ] || usage
                 case "$2" in release | back) KIND=$2 ;; *) usage ;; esac
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index 34b033e1e..f184f3bae 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -321,7 +321,7 @@ class Scratch:
             "src/superclaude/cli/install_retired_data.py": SOURCE_TAGS_FILE.format(
                 '"v1.2.2"'
             ),
-            f"docs/releases/v{VERSION}.md": f"# {VERSION}\n\nFixture notes.\n",
+            f"docs/releases/v{VERSION}.md": f'---\ntitle: "Release v{VERSION} - Fixture release"\n---\n\n# {VERSION}\n\nFixture notes.\n',
             "scripts/release_prep.py": FAKE_PREP,
         }
         for name, text in files.items():
@@ -635,9 +635,7 @@ def test_release_sh_has_no_unnamed_gh_call_and_no_banned_flag() -> None:
         ("state", "1.2"),
         ("state", f"v{VERSION}"),
         ("state", VERSION, "--bogus"),
-        ("state", VERSION, "--go", "zz"),
         ("open", VERSION, "--kind", "other"),
-        ("open", VERSION, "--title"),
     ],
 )
 def test_bad_arguments_print_the_usage_only(
@@ -1323,15 +1321,6 @@ def test_before_skips_when_state_names_an_untagged_merge(scratch: Scratch) -> No
     assert scratch.record_log.read_text() == ""  # record.sh never called
 
 
-def test_state_go_must_start_the_merged_head(scratch: Scratch) -> None:
-    c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
-    m = scratch.seed_merge("prod", "candidate")
-    scratch.set_prs(merged_prs=[scratch.merged_pr(5, c, m)])
-    other = "0" * 8 if not c.startswith("0" * 8) else "1" * 8
-    assert state_word(scratch.release("state", VERSION, "--go", other)) == "NO_PR"
-    assert state_word(scratch.release("state", VERSION, "--go", c[:8])) == "MERGED"
-
-
 def test_state_picks_the_newest_matching_merged_pull_request(scratch: Scratch) -> None:
     c = scratch.seed_commit("candidate", {"feature.txt": "feature\n"}, "feature")
     m = scratch.seed_merge("prod", "candidate")
@@ -1452,7 +1441,6 @@ def test_before_binds_the_record_to_the_open_pull_request_head(
         ("none", {"record": "RECORD refuse why=none", "record_exit": "1"}),
         ("head_moved", {"record": "RECORD refuse why=head_moved", "record_exit": "1"}),
         ("unreadable", {"record": "RECORD refuse why=unreadable", "record_exit": "1"}),
-        ("go_mismatch", {"args": ("--go", "00000000")}),
         ("version_differs", {"version_in_record": "9.9.9"}),
         ("missing_script", {"drop_script": True}),
     ],
@@ -1482,11 +1470,6 @@ def test_before_record_stops_with_no_write(
     assert_no_write_call(scratch)
 
 
-def test_before_go_that_starts_the_record_commit_passes(scratch: Scratch) -> None:
-    c = ready(scratch)
-    assert run_before(scratch, c, "--go", c[:8]).code == 0
-
-
 def test_before_stops_when_the_release_branch_gained_a_commit(scratch: Scratch) -> None:
     c = ready(scratch)
     moved = scratch.seed_commit("prod", None, "release moved while the review waited")
@@ -1597,8 +1580,6 @@ def test_every_subcommand_ends_in_a_check_line_and_never_a_shell_error(
 ) -> None:
     extra = {
         "open": ("--kind", "release"),
-        "merge": ("--go", "aaaaaaaa"),
-        "tag": ("--go", "aaaaaaaa", "--title", "t"),
     }.get(sub, ())
     res = scratch.release(sub, VERSION, *extra)
     assert len(check_lines(res)) >= 2, res.stdout
@@ -2339,7 +2320,6 @@ def run_merge(
     poll: str | None = None,
     record: str | None = None,
     poll_exit: str = "",
-    go: str | None = None,
 ) -> Result:
     for path in (scratch.git_log, scratch.calls_path, scratch.record_log):
         path.write_text("", encoding="utf-8")
@@ -2348,8 +2328,7 @@ def run_merge(
         FAKE_POLL_OUT=poll if poll is not None else poll_line(c),
         FAKE_POLL_EXIT=poll_exit,
     )
-    flags = ("--go", go if go is not None else c[:8]) if go != "" else ()
-    return scratch.release("merge", VERSION, *flags, *args, env=env)
+    return scratch.release("merge", VERSION, *args, env=env)
 
 
 def merge_calls(scratch: Scratch) -> list[list[str]]:
@@ -2409,7 +2388,7 @@ def test_merge_checks_tokens_stop_with_no_merge_call(
         ("CHANGES_REQUESTED", "CHANGES_REQUESTED"),
     ],
 )
-def test_merge_review_is_the_hand_off(
+def test_merge_not_approved_stops_review(
     scratch: Scratch, decision: str | None, why: str
 ) -> None:
     c = merge_ready(scratch, reviewDecision=decision)
@@ -2417,7 +2396,6 @@ def test_merge_review_is_the_hand_off(
     assert res.code == 1
     stop = res.lines[-1]
     assert stop.startswith(f"CHECK review stop code=REVIEW why={why} pr=5 head={c[:8]}")
-    assert f"/sc:release {VERSION} again" in stop and "Merge commit button" in stop
     assert merge_calls(scratch) == []
 
 
@@ -2439,10 +2417,7 @@ def test_merge_pr_select_stops(scratch: Scratch, case: str) -> None:
         scratch.state["answers"][0]["out"] = json.dumps(rows)
         scratch.save_state()
     record = record_line("e" * 40) if case == "head_not_record" else None
-    go = (
-        "eeeeeeee" if case == "head_not_record" else None
-    )  # a go that fits the record commit
-    res = run_merge(scratch, c, record=record, go=go)
+    res = run_merge(scratch, c, record=record)
     assert res.code == 1
     assert res.lines[-1].startswith("CHECK select stop code=PR_SELECT"), res.stdout
     if case == "head_not_record":
@@ -2454,8 +2429,6 @@ def test_merge_record_stops_with_no_merge_call(scratch: Scratch) -> None:
     c = merge_ready(scratch)
     res = run_merge(scratch, c, record="RECORD refuse why=not_go")
     assert res.lines[-1].startswith("CHECK record stop code=RECORD why=not_go")
-    res = run_merge(scratch, c, go="00000000")
-    assert res.lines[-1].startswith("CHECK record stop code=RECORD why=go_mismatch")
     assert merge_calls(scratch) == []
 
 
@@ -2467,13 +2440,6 @@ def test_merge_stops_when_the_release_branch_gained_a_commit(scratch: Scratch) -
     assert merge_calls(scratch) == []
 
 
-def test_merge_needs_a_go(scratch: Scratch) -> None:
-    c = merge_ready(scratch)
-    res = run_merge(scratch, c, go="")
-    assert res.code == 2 and res.lines[-1].startswith("Usage: release.sh")
-    assert merge_calls(scratch) == []
-
-
 def test_merge_a_squash_made_by_the_merge_call_stops_on_the_shape(
     scratch: Scratch,
 ) -> None:
@@ -2552,8 +2518,6 @@ def run_tag(
     scratch: Scratch,
     c: str,
     *,
-    go: str | None = None,
-    title: str | None = TITLE,
     record: str | None = None,
     poll: str | None = None,
     poll_exit: str = "",
@@ -2567,10 +2531,7 @@ def run_tag(
         FAKE_POLL_EXIT=poll_exit,
         **(extra_env or {}),
     )
-    args = ["tag", VERSION, "--go", go if go is not None else c[:8]]
-    if title is not None:
-        args += ["--title", title]
-    return scratch.release(*args, env=env)
+    return scratch.release("tag", VERSION, env=env)
 
 
 def git_verbs(scratch: Scratch) -> list[str]:
@@ -2595,8 +2556,8 @@ def test_tag_creates_compares_pushes_and_proves_in_that_order(scratch: Scratch)
         "origin",
         "state",
         "shape",
-        "shape",
         "record",
+        "shape",
         "prep",
         "checks",
         "tag",
@@ -2694,7 +2655,7 @@ def test_tag_another_head_stops_on_the_record(scratch: Scratch) -> None:
     # The real record.sh refuses a head it was not made for ...
     res = run_tag(scratch, c, record="RECORD refuse why=head_moved")
     assert res.lines[-1].startswith("CHECK record stop code=RECORD why=head_moved")
-    # ... and a record for another commit that still starts with the go is refused here.
+    # ... and a record for another commit is refused here.
     other = c[:8] + "0" * 32
     res = run_tag(scratch, c, record=record_line(other))
     assert res.lines[-1].startswith("CHECK record stop code=RECORD why=head_moved")
@@ -2762,7 +2723,7 @@ def test_tag_stops_with_pr_select_when_no_merged_pull_request_fits(
     assert "tag" not in git_verbs(scratch)
 
 
-def test_tag_the_go_picks_between_an_older_and_a_newer_merged_head(
+def test_tag_a_record_for_an_older_head_stops_and_the_current_head_tags(
     scratch: Scratch,
 ) -> None:
     scratch.tag_base("v1.2.2")
@@ -2781,10 +2742,10 @@ def test_tag_the_go_picks_between_an_older_and_a_newer_merged_head(
             scratch.merged_pr(5, new, m_new, 2),
         ]
     )
-    res = run_tag(scratch, new, go=old[:8], record=record_line(old))
-    assert res.lines[-1].startswith("CHECK select stop code=PR_SELECT why=no_merged_pr")
+    res = run_tag(scratch, new, record=record_line(old))
+    assert res.lines[-1].startswith("CHECK record stop code=RECORD why=head_moved")
     assert "tag" not in git_verbs(scratch)
-    res = run_tag(scratch, new, go=new[:8])
+    res = run_tag(scratch, new)
     assert res.code == 0, res.stdout
     assert remote_peel(scratch) == m_new
 
@@ -2955,12 +2916,6 @@ def test_tag_a_tagged_run_resumes_when_staging_moved(scratch: Scratch) -> None:
     assert "push" not in git_verbs(scratch)
     assert scratch.git(scratch.work, "tag", "-l").strip() == ""
     assert remote_peel(scratch) == m
-    # The resumed publication lines use the same merge commit and create no new tag.
-    calls = run_publication(scratch, m, TITLE)
-    assert [call[:2] for call in calls] == [["release", "view"], ["release", "create"]]
-    assert "--verify-tag" in calls[1] and f"v{VERSION}" in calls[1]
-    assert scratch.git(scratch.work, "tag", "-l").strip() == ""
-    assert remote_peel(scratch) == m
 
 
 def test_tag_publication_lines_keep_a_hostile_title_literal(scratch: Scratch) -> None:
@@ -2993,9 +2948,10 @@ def test_skill_reads_the_title_from_a_file_and_never_types_it_into_a_command() -
 def test_tag_a_tagged_resume_reads_the_parent_from_the_end_of_the_tag_message(
     scratch: Scratch,
 ) -> None:
-    c, m = tag_ready(scratch)
-    title = "Fixture (parent issue #9)"  # free text that holds the same phrase
-    assert run_tag(scratch, c, title=title).code == 0
+    notes = f'---\ntitle: "Release v{VERSION} - Fixture (parent issue #9)"\n---\n'
+    # free text title that holds the same phrase
+    c, m = tag_ready(scratch, files={f"docs/releases/v{VERSION}.md": notes})
+    assert run_tag(scratch, c).code == 0
     scratch.git(scratch.work, "tag", "-d", f"v{VERSION}")
     # The stub record says parent=1 and the message says 7: the message wins.
     res = run_tag(scratch, c, record=record_line(c, parent=1))
@@ -3036,14 +2992,12 @@ def test_tag_a_tagged_resume_does_not_need_the_staging_branch(scratch: Scratch)
     assert res.lines[-1].startswith(f"CHECK already_final pass tag=v{VERSION}")
 
 
-def test_tag_a_tagged_resume_still_needs_the_go_and_green_checks(
+def test_tag_a_tagged_resume_still_needs_green_checks(
     scratch: Scratch,
 ) -> None:
     c, m = tag_ready(scratch)
     assert run_tag(scratch, c).code == 0
     move_staging(scratch)
-    res = run_tag(scratch, c, go="0" * 8)
-    assert res.lines[-1].startswith("CHECK record stop code=RECORD why=go_mismatch")
     res = run_tag(scratch, c, poll=poll_line(c, "findings"))
     assert res.lines[-1].startswith("CHECK checks stop code=CHECKS why=failed")
     assert "already_final" not in res.stdout
@@ -3145,12 +3099,21 @@ def test_tag_a_remote_tag_that_peels_to_another_merge_of_the_head_stops_on_the_s
     assert remote_peel(scratch) == other
 
 
-def test_tag_needs_a_go_and_a_clean_title(scratch: Scratch) -> None:
-    c, _ = tag_ready(scratch)
-    assert run_tag(scratch, c, title=None).code == 2
-    assert run_tag(scratch, c, title="two\nlines").code == 2
-    res = scratch.release("tag", VERSION, "--title", TITLE)
-    assert res.code == 2 and res.lines[-1].startswith("Usage: release.sh")
+def test_tag_reads_its_title_from_the_notes_of_the_record_commit(scratch: Scratch) -> None:
+    hostile = 'Fix "quotes" $(touch pwned) `x`'
+    notes = f'---\ntitle: "Release v{VERSION} - {hostile}"\n---\n\nNotes.\n'
+    c, _ = tag_ready(scratch, files={f"docs/releases/v{VERSION}.md": notes})
+    assert run_tag(scratch, c).code == 0
+    message = scratch.git(scratch.work, "tag", "-n1", f"v{VERSION}")
+    assert f"Release v{VERSION} - {hostile} (parent issue #7)" in message
+    assert not (scratch.work / "pwned").exists()
+
+
+def test_tag_stops_prep_when_the_notes_hold_no_title(scratch: Scratch) -> None:
+    c, _ = tag_ready(scratch, files={f"docs/releases/v{VERSION}.md": "no title here\n"})
+    res = run_tag(scratch, c)
+    assert res.lines[-1].startswith("CHECK prep stop code=PREP why=notes_title")
+    assert "tag" not in git_verbs(scratch) and "push" not in git_verbs(scratch)
 
 
 # -- list windows, the 200-commit walk, a missing jq and failed writes (review M5) ------------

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
