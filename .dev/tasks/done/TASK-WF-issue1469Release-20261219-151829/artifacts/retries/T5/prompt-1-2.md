29249b11915642112d414d7690cc267a4da37f76
Review one task for spec compliance.

Task brief: ## Task 5: Add `release.sh close` and update the result template

Depends on: Task 3, Task 4

Edit `src/superclaude/skills/sc-release-protocol/scripts/release.sh` and `src/superclaude/skills/sc-release-protocol/templates/result.md`. Add the subcommand `close <X.Y.Z>`, rerunnable, for state `DONE` only (`fail close why=wrong_state state=<word>` otherwise). The parent issue number comes from the tag message (`tag_message_parent`). Steps, each safe to repeat:
- Read the parent: `gh issue view <parent> --repo "$REPO" --json author,state,comments` and the open row issues: `gh api "repos/$REPO/issues/<parent>/sub_issues" --paginate` filtered to state `open` (a failed or unreadable read: `fail close why=gh_failed` or `why=gh_unreadable`).
- Evidence: unless the parent is already closed or a comment by the parent's author already holds the marker `<!-- sc:release evidence vX.Y.Z -->`, fill `templates/result.md` and post it once. Fill by a small `awk` over the template's fenced yaml block, from values the script reads at `DONE` (version; `record.parent` from the tag message; `record.commit`, `last_good_pin`, `merge_commit.*` from the tag's merge commit and its parents; `release_pr.*` from `find_merged_pr` with `MP_BY_MERGE` set; `tag.*` from the tag object and its peel; `release_url` from `gh release view`; `merge_back` from the merged pull request `--head "$REL" --base "$DEV"`; `shape: pass` because `DONE` runs `shape`; `staging_tip: null`, which cannot be read after the merge; `status: complete`, `stop: null`, `next: none`; the `coder` sentence of the template with the merge sha and tag filled in). Write the body (the filled block, a blank line, the marker line) to a private `mktemp` file removed by an `EXIT` trap, and post it with the new writer `do_comment` (`gh issue comment <parent> --repo "$REPO" --body-file <file>`; failure `fail close why=post_failed`). Read the issue again and confirm the marker is there before any close, else `fail close why=evidence_not_read_back` and close nothing.
- Close each open row issue with the new writer `do_close` (`gh issue close <n> --repo "$REPO" --reason "not planned" --comment "left open when vX.Y.Z was released (tag vX.Y.Z)"`), then the parent last with `--comment "Released as vX.Y.Z: https://github.com/$REPO/releases/tag/vX.Y.Z"` (built from the script's `REPO` variable, not a typed URL); a refused close is `fail close why=close_failed issue=<n>`.
- Print `CHECK close pass parent=<n> rows_closed=<k>` and then the filled block, so the session can show it as the result block.

`templates/result.md`: edit the stub comment so it says the block is filled by `release.sh close` for a finished run and by the session for a stop; keep every key (the key set stays exactly as the test pins it). `test_result_template_stub_comment_names_the_sources_the_null_rule_and_stub_first` pins the old comment wording: delete it if it only pins prose, or reduce it to the null rule and the key set; the key-set tests stay.

Tests, in `tests/skills/test_release_protocol.py` (fake `gh` answers, state `DONE`, a tag with the parent in its message): a first run posts one comment whose body ends with the marker and holds `version: 1.2.3`, `status: complete` and the parent number, reads the issue back, closes the open row issue as `not planned` and then the parent with the tag link, in that order; a rerun after a stop half way (the first run's close of the parent fails, `close_failed`; the fake `gh` now returns the comment with the marker and no open rows) posts nothing again and closes only the parent; a parent that is already closed with no open row posts and closes nothing.

Acceptance criteria (ids added by the orchestrator):
- T5.AC1: `release.sh close 1.2.3` posts the evidence once, reads it back, closes the open row issues and then the parent, and a rerun finishes what is left without a second post; tested by `uv run pytest tests/skills/test_release_protocol.py -k close -q`.
- T5.AC2: `uv run pytest tests/skills/test_release_protocol.py -k "result_template" -q` still passes: `templates/result.md` has the same key set with `next` last.
- T5.AC3: The only `gh issue comment` and `gh issue close` lines of the release skill are in `do_comment` and `do_close`.
- T5.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-protocol/scripts/release.sh:899
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: 29249b11915642112d414d7690cc267a4da37f76
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/scripts/release.sh b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
index feb7faeb9..fb0a25fe4 100755
--- a/src/superclaude/skills/sc-release-protocol/scripts/release.sh
+++ b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
@@ -1,7 +1,7 @@
 #!/bin/bash
-# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag, wait, publish, back).
+# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag, wait, publish, back, close).
 #
-# Usage   : release.sh <state|open|before|merge|tag|wait|publish|back> <X.Y.Z> [--kind release|back] [--pr <n>]
+# Usage   : release.sh <state|open|before|merge|tag|wait|publish|back|close> <X.Y.Z> [--kind release|back] [--pr <n>]
 # Output  : one line per check, "CHECK <name> pass|fail|stop code=<CODE> key=value ...".
 #           A stop or a fail exits 1; an act that is already done prints "CHECK already_final pass"
 #           and exits 0. The script writes no file in the checkout. A bad subcommand, version or
@@ -23,9 +23,13 @@
 #           commit and the title of the tag message; it is a no-op when the release exists.
 # Back    : `back <X.Y.Z>` makes the one pinned merge of the open merge-back pull request when it is
 #           approved and its CI checks are clean (the same do_merge); an unapproved one stops REVIEW.
+# Close   : `close <X.Y.Z>` fills templates/result.md, posts it once on the parent issue (a marker
+#           comment says it was), reads it back, closes the open row issues as "not planned" and
+#           then the parent with the tag link; each step reads what is left first, so it reruns.
 #
 # Writes: the script holds these writer functions: do_merge (the one pinned merge command),
-# do_tag (create, compare, push, prove) and do_release (create the GitHub release); `open` also adds and removes its own temporary
+# do_tag (create, compare, push, prove), do_release (create the GitHub release) and do_comment and
+# do_close (the evidence comment and the issue closes); `open` also adds and removes its own temporary
 # worktree, and so does each prep check (prep_check). Everything else is a read.
 
 set -u -o pipefail
@@ -65,7 +69,7 @@ TG_TITLE=""  # the release title read from the start of the remote tag message
 WORK_FILE=""  # the one private temporary file of a run, removed when the script ends
 
 usage() {
-    printf 'Usage: release.sh <state|open|before|merge|tag|wait|publish|back> <X.Y.Z> [--kind release|back] [--pr <n>]\n'
+    printf 'Usage: release.sh <state|open|before|merge|tag|wait|publish|back|close> <X.Y.Z> [--kind release|back] [--pr <n>]\n'
     exit 2
 }
 
@@ -801,6 +805,116 @@ do_tag() {
     pass tag "name=v$VERSION" kind=annotated "merge=${m:0:8}" "peel=${remote_peel:0:8}" "parent=$parent"
 }
 
+# fill_result <merge> <tag kind>: the fenced yaml block of templates/result.md with the values of the
+# `path=value` lines on stdin; every key that has no line is null, and the `coder` sentence of the
+# template keeps its own text with the merge sha and the tag filled in.
+fill_result() {
+    awk -v m="${1:0:8}" -v ver="$VERSION" '
+        NR == FNR { i = index($0, "="); v[substr($0, 1, i - 1)] = substr($0, i + 1); next }
+        /^```yaml/ { on = 1; print; next }
+        /^```$/ { if (on) print; on = 0; next }
+        !on { next }
+        {
+            match($0, /^ */); ind = substr($0, 1, RLENGTH); d = RLENGTH / 2
+            k = substr($0, RLENGTH + 1); sub(/:.*/, "", k); path[d] = k
+            p = path[0]; for (j = 1; j <= d; j++) p = p "." path[j]
+            if ($0 ~ /:$/) { print; next }
+            if (p in v) print ind k ": " v[p]
+            else if (k == "coder") { gsub(/<merge-sha>/, m); gsub(/vX\.Y\.Z/, "v" ver); print }
+            else print ind k ": null"
+        }' - "$(dirname "${BASH_SOURCE[0]}")/../templates/result.md"
+}
+
+# do_comment <issue> <body-file> and do_close <issue> <comment> [reason]: the issue writers.
+do_comment() {
+    gh issue comment "$1" --repo "$REPO" --body-file "$2" >/dev/null 2>&1 || fail close why=post_failed "issue=$1"
+}
+do_close() {
+    if [ -n "${3:-}" ]; then
+        gh issue close "$1" --repo "$REPO" --reason "$3" --comment "$2" >/dev/null 2>&1
+    else
+        gh issue close "$1" --repo "$REPO" --comment "$2" >/dev/null 2>&1
+    fi || fail close why=close_failed "issue=$1"
+}
+
+# close <version>: in state DONE, posts the evidence block on the parent issue once (the marker
+# says it was posted), reads it back, closes the open row issues as "not planned" and then the
+# parent with the tag link. Safe to rerun: each step reads what is left first.
+cmd_close() {
+    local parent view marker rows n k=0 m c p1 kind url mpr block
+    cmd_state
+    [ "$ST_WORD" = DONE ] || fail close why=wrong_state "state=$ST_WORD"
+    tag_message_parent && [ -n "$TG_PARENT" ] || fail close why=tag_message_unreadable
+    parent=$TG_PARENT
+    kind=null
+    [ "$(git cat-file -t FETCH_HEAD 2>/dev/null)" != tag ] || kind=annotated
+    m=$ST_MERGE
+    c=$(git rev-parse "$m^2") && p1=$(git rev-parse "$m^1") || fail close why=merge_commit_unreadable
+    MP_BY_MERGE=$m
+    find_merged_pr close || MP_NUM=null MP_HEAD=""
+    MP_BY_MERGE=""
+    url=$(release_url) || fail close why=release_failed
+    mpr=$(gh pr list --repo "$REPO" --state merged --base "$DEV" --head "$REL" --limit 1 --json number 2>/dev/null |
+        jq -r '.[0].number // "null"') || fail close why=gh_failed
+    marker="<!-- sc:release evidence v$VERSION -->"
+    block=$(fill_result "$m" <<EOF
+release.status=complete
+release.stop=null
+release.version=$VERSION
+release.record.parent=$parent
+release.record.commit=${c:0:8}
+release.release_pr.number=$MP_NUM
+release.release_pr.head=${MP_HEAD:0:8}
+release.last_good_pin=${p1:0:8}
+release.merge_commit.sha=$m
+release.merge_commit.first_parent=${p1:0:8}
+release.merge_commit.second_parent=${c:0:8}
+release.shape=pass
+release.tag.name=v$VERSION
+release.tag.kind=$kind
+release.tag.peel=${m:0:8}
+release.release_url=$url
+release.merge_back.pr=$mpr
+release.merge_back.state=merged
+release.next=none
+EOF
+    )
+    read_issue "$parent"
+    view=$VIEW
+    rows=$(gh api "repos/$REPO/issues/$parent/sub_issues" --paginate 2>/dev/null |
+        jq -r '.[] | select(.state == "open") | .number') || fail close why=gh_unreadable "issue=$parent"
+    if [ "$(jq -r '.state' <<<"$view")" = OPEN ] && ! has_marker "$view" "$marker"; then
+        WORK_FILE=$(mktemp "${TMPDIR:-/tmp}/sc-release-evidence.XXXXXX") || fail close why=post_failed "issue=$parent"
+        printf '%s\n\n%s\n' "$block" "$marker" >"$WORK_FILE"
+        do_comment "$parent" "$WORK_FILE"
+        read_issue "$parent"
+        view=$VIEW
+        has_marker "$view" "$marker" || fail close why=evidence_not_read_back "issue=$parent"
+    fi
+    for n in $rows; do
+        do_close "$n" "left open when v$VERSION was released (tag v$VERSION)" "not planned"
+        k=$((k + 1))
+    done
+    if [ "$(jq -r '.state' <<<"$view")" = OPEN ]; then
+        do_close "$parent" "Released as v$VERSION: https://github.com/$REPO/releases/tag/v$VERSION"
+    fi
+    pass close "parent=$parent" "rows_closed=$k"
+    printf '%s\n' "$block"
+}
+
+# read_issue <issue>: sets VIEW to the author, state and comments of an issue as JSON; a failed or
+# unreadable read is a fail line.
+read_issue() {
+    VIEW=$(gh issue view "$1" --repo "$REPO" --json author,state,comments 2>/dev/null) || fail close why=gh_failed "issue=$1"
+    jq -e '.state' <<<"$VIEW" >/dev/null 2>&1 || fail close why=gh_unreadable "issue=$1"
+}
+
+# has_marker <issue json> <marker>: a comment by the issue's author holds the marker.
+has_marker() {
+    jq -e --arg m "$2" '.author.login as $a | any(.comments[]; .author.login == $a and (.body | contains($m)))' \
+        <<<"$1" >/dev/null 2>&1
+}
+
 # back <version>: settles the merge-back pull request that `open --kind back` found or made (head
 # the release branch, base the development branch): with the review approved and the CI checks
 # clean it makes the one pinned merge, otherwise it stops REVIEW (the pull request waits). Safe to
@@ -993,7 +1107,7 @@ parse_args() {
     VERSION=$2
     shift 2
     case "$SUB" in
-        state | open | before | merge | tag | wait | publish | back) ;;
+        state | open | before | merge | tag | wait | publish | back | close) ;;
         *) usage ;;
     esac
     [[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || usage
@@ -1031,6 +1145,7 @@ main() {
         wait) cmd_wait ;;
         publish) cmd_publish ;;
         back) cmd_back ;;
+        close) cmd_close ;;
     esac
 }
 
diff --git a/src/superclaude/skills/sc-release-protocol/templates/result.md b/src/superclaude/skills/sc-release-protocol/templates/result.md
index e72435770..a5376344f 100644
--- a/src/superclaude/skills/sc-release-protocol/templates/result.md
+++ b/src/superclaude/skills/sc-release-protocol/templates/result.md
@@ -1,4 +1,4 @@
-<!-- stub: copy the block below, replace every placeholder (the text in angle brackets) with its value, write the filled block to the evidence file first (stub first), then print it last and post it; every key stays, none is added. A key whose read did not run in this run is null, never guessed. staging_tip is the first 8 characters of `git ls-remote origin refs/heads/<staging>` read before the merge; last_good_pin and merge_commit.first_parent are the first 8 characters of `git rev-parse <merge>^1`; merge_commit.sha is the full 40-character `git rev-parse <merge>`; every other sha is 8 characters. next is the literal none only for status complete; for every other status it says what is left or why the run ended -->
+<!-- stub: filled by `release.sh close` at the end of a finished run, and by the session after a stop: replace every placeholder (the text in angle brackets) with its value; every key stays, none is added. A key whose read did not run in this run is null, never guessed. staging_tip is the first 8 characters of `git ls-remote origin refs/heads/<staging>` read before the merge; last_good_pin and merge_commit.first_parent are the first 8 characters of `git rev-parse <merge>^1`; merge_commit.sha is the full 40-character `git rev-parse <merge>`; every other sha is 8 characters. next is the literal none only for status complete; for every other status it says what is left or why the run ended -->
 
 ```yaml
 release:
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index 8a2e9a09a..23cb09ea0 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -3337,6 +3337,80 @@ def test_tag_back_rerun_after_the_merge_landed_makes_no_second_merge(
     assert res.code == 0 and res.lines[-1] == "CHECK already_final pass"
     assert len([c for c in scratch.gh_calls() if c[:2] == ["pr", "merge"]]) == 1
 
+# -- close ---------------------------------------------------------------------------
+
+EVIDENCE_MARKER = f"<!-- sc:release evidence v{VERSION} -->"
+
+
+def issue_json(state: str, posted: bool) -> str:
+    comments = [{"author": {"login": "tester"}, "body": f"x\n{EVIDENCE_MARKER}\n"}] if posted else []
+    return json.dumps({"author": {"login": "tester"}, "state": state, "comments": comments})
+
+
+def close_ready(scratch: Scratch, state: str = "OPEN", rows: list | None = None) -> Path:
+    """A finished release (state DONE) whose parent issue is 7; the fake gh posts one comment."""
+    c, _ = tag_ready(scratch)
+    assert run_tag(scratch, c).code == 0
+    scratch.seed_merge("trunk", "prod")
+    flag = scratch.root / "commented"
+    view = f"if [ -f {flag} ]; then printf '%s\\n' '{issue_json(state, True)}'; else printf '%s\\n' '{issue_json(state, False)}'; fi"
+    scratch.state["answers"] = [
+        {"match": "--base trunk", "out": [{"number": 9}]},
+        *scratch.state["answers"],
+        {"match": "release view", "out": {"url": "https://example.test/r"}},
+        {"match": "issue view", "exec": view, "capture": True},
+        {"match": "sub_issues", "out": rows if rows is not None else [{"number": 21, "state": "open"}, {"number": 22, "state": "closed"}]},
+        {"match": "issue comment", "exec": f"cp {scratch.tmp}/sc-release-evidence.* {scratch.root}/body && touch {flag}"},
+        {"match": "issue close", "out": ""},
+    ]  # fmt: skip
+    scratch.save_state()
+    return flag
+
+
+def issue_calls(scratch: Scratch, verb: str) -> list[list[str]]:
+    return [c for c in scratch.gh_calls() if c[:2] == ["issue", verb]]
+
+
+def test_tag_close_posts_the_evidence_once_reads_it_back_and_closes_rows_then_the_parent(
+    scratch: Scratch,
+) -> None:
+    close_ready(scratch)
+    res = scratch.release("close", VERSION, env=scratch.env())
+    assert "CHECK close pass parent=7 rows_closed=1" in res.lines, res.stdout
+    body = (scratch.root / "body").read_text(encoding="utf-8")
+    assert body.rstrip().endswith(EVIDENCE_MARKER)
+    assert "status: complete" in body and "version: 1.2.3" in body and "parent: 7" in body
+    assert "staging_tip: null" in body
+    verbs = [c[1] + (" " + c[2] if c[1] == "close" else "") for c in scratch.gh_calls() if c[0] == "issue"]
+    assert verbs == ["view", "comment", "view", "close 21", "close 7"]
+    row, parent = issue_calls(scratch, "close")
+    assert row[row.index("--reason") + 1] == "not planned"
+    assert parent[parent.index("--comment") + 1].endswith("/releases/tag/v1.2.3")
+
+
+def test_tag_close_rerun_after_a_refused_parent_close_posts_nothing_again(scratch: Scratch) -> None:
+    close_ready(scratch)
+    scratch.state["answers"].insert(0, {"match": "issue close 7", "out": "", "code": 1})
+    scratch.save_state()
+    res = scratch.release("close", VERSION, env=scratch.env())
+    assert res.code == 1 and res.lines[-1] == "CHECK close fail why=close_failed issue=7"
+    scratch.state["answers"].pop(0)
+    for answer in scratch.state["answers"]:
+        if answer["match"] == "sub_issues":
+            answer["out"] = []  # the row issue was closed by the first run
+    scratch.save_state()
+    res = scratch.release("close", VERSION, env=scratch.env())
+    assert "CHECK close pass parent=7 rows_closed=0" in res.lines, res.stdout
+    assert len(issue_calls(scratch, "comment")) == 1
+    assert [c[2] for c in issue_calls(scratch, "close")] == ["21", "7", "7"]
+
+
+def test_tag_close_does_nothing_for_a_closed_parent_with_no_open_row(scratch: Scratch) -> None:
+    close_ready(scratch, state="CLOSED", rows=[])
+    res = scratch.release("close", VERSION, env=scratch.env())
+    assert "CHECK close pass parent=7 rows_closed=0" in res.lines, res.stdout
+    assert not issue_calls(scratch, "comment") and not issue_calls(scratch, "close")
+
 # -- the script pinned by text scans ---------------------------------------------------
 
 PAGE = REPO_ROOT / "docs/developer-guide/release-procedure.md"
@@ -3608,23 +3682,6 @@ def test_result_template_sha_placeholders_say_40_for_the_merge_sha_and_8_for_the
         assert "first 8 characters" in str(values[key]), key
 
 
-def test_result_template_stub_comment_names_the_sources_the_null_rule_and_stub_first() -> (
-    None
-):
-    first = TEMPLATE.read_text(encoding="utf-8").splitlines()[0]
-    assert first.startswith("<!-- stub:") and first.endswith("-->")
-    for needle in (
-        "write the filled block to the evidence file first (stub first)",
-        "null, never guessed",
-        "`git ls-remote origin refs/heads/<staging>`",
-        "last_good_pin and merge_commit.first_parent",
-        "`git rev-parse <merge>^1`",
-        "merge_commit.sha is the full 40-character `git rev-parse <merge>`",
-        "next is the literal none only for status complete",
-    ):
-        assert needle in first, needle
-
-
 def test_skill_names_one_source_for_every_result_key() -> None:
     section = skill_section("Result keys")
     lines = section.splitlines()

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-protocol/scripts/release.sh:885 anchor="a failed or unreadable read: `fail close why=gh_failed` or `why=gh_unreadable`" chk=amiss=n,false=n,harm=n,constraint=y family=unreadable-read fix=check that the issue read is readable JSON after each read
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
