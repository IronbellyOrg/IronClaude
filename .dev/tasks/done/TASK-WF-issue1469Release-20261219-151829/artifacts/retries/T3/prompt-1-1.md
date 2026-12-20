07af2d800a6c26abb374ff61956f17f432ed244c
Review one task for spec compliance.

Task brief: ## Task 3: Add `release.sh publish`

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-protocol/scripts/release.sh`. Add the subcommand `publish <X.Y.Z>`, rerunnable. It reads `cmd_state` and works only in `TAGGED` or `DONE` (any other word: `fail publish why=wrong_state state=<word>`). The release title and the merge commit come from the tag, never from `record.sh`: extend `tag_message_parent` to also set `TG_TITLE` from the first line of the tag message (`Release vX.Y.Z - <title> (parent issue #<n>)`); an empty title is `fail publish why=tag_message_unreadable`. Write the notes to a private file with `mktemp` (removed by an `EXIT` trap) from the merge commit, not the working tree: `git show "$ST_MERGE:docs/releases/vX.Y.Z.md"` (failure: `fail publish why=notes_unreadable`). If `gh release view "vX.Y.Z" --repo "$REPO" --json url` succeeds, print `CHECK publish pass already=yes url=<url>` and stop with exit 0. Otherwise a new writer `do_release` runs `gh release create "vX.Y.Z" --repo "$REPO" --verify-tag --title "vX.Y.Z - <title>" --notes-file <file>` (failure: `fail publish why=release_failed`), then reads the url again and prints `CHECK publish pass url=<url>`. Update the header comment's list of writers and the subcommand list.

Test, in `tests/skills/test_release_protocol.py` (fake `gh` answers; a scratch repository with the merge, an annotated tag whose message is `Release v1.2.3 - Fixture release (parent issue #7)` and state `TAGGED`): the run creates the release with `--verify-tag`, the title `v1.2.3 - Fixture release` and the notes of the merge commit; a rerun after the fake `gh release view` answers with a url makes no `release create` call and prints `already=yes`; a rerun after a first run whose `release create` failed (fake exit 1) ends `fail publish why=release_failed`, and the next run with a working `create` publishes.

Acceptance criteria (ids added by the orchestrator):
- T3.AC1: `release.sh publish 1.2.3` in `TAGGED` and in `DONE` creates the GitHub release once and is a no-op on rerun; the three behaviours above are tested: `uv run pytest tests/skills/test_release_protocol.py -k publish -q`.
- T3.AC2: No `gh release` line is typed anywhere else; the only `gh release create` in the repository's release skill is `do_release`.
- T3.AC3: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-protocol/scripts/release.sh:899
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: 07af2d800a6c26abb374ff61956f17f432ed244c
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/scripts/release.sh b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
index c624bf15f..27d6a68aa 100755
--- a/src/superclaude/skills/sc-release-protocol/scripts/release.sh
+++ b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
@@ -1,7 +1,7 @@
 #!/bin/bash
-# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag, wait).
+# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag, wait, publish).
 #
-# Usage   : release.sh <state|open|before|merge|tag|wait> <X.Y.Z> [--kind release|back] [--pr <n>]
+# Usage   : release.sh <state|open|before|merge|tag|wait|publish> <X.Y.Z> [--kind release|back] [--pr <n>]
 # Output  : one line per check, "CHECK <name> pass|fail|stop code=<CODE> key=value ...".
 #           A stop or a fail exits 1; an act that is already done prints "CHECK already_final pass"
 #           and exits 0. The script writes no file in the checkout. A bad subcommand, version or
@@ -19,8 +19,11 @@
 # Record  : the record of the tested candidate is read through record.sh check (the
 #           sc-release-testing-protocol skill; installed copy first, project copy second).
 #
-# Writes: the script holds exactly two writer functions, do_merge (the one pinned merge command)
-# and do_tag (create, compare, push, prove); `open` also adds and removes its own temporary
+# Publish : `publish <X.Y.Z>` creates the GitHub release of the tag from the notes of the tag's
+#           commit and the title of the tag message; it is a no-op when the release exists.
+#
+# Writes: the script holds these writer functions: do_merge (the one pinned merge command),
+# do_tag (create, compare, push, prove) and do_release (create the GitHub release); `open` also adds and removes its own temporary
 # worktree, and so does each prep check (prep_check). Everything else is a read.
 
 set -u -o pipefail
@@ -56,9 +59,11 @@ ST_UNTAGGED=""  # the untagged release merge `state` found in NO_PR (its commit,
 ST_UNTAGGED_PR=""
 ST_UNTAGGED_HEAD=""
 TG_PARENT=""  # the parent issue number read from the end of the remote tag message
+TG_TITLE=""  # the release title read from the start of the remote tag message
+WORK_FILE=""  # the one private temporary file of a run, removed when the script ends
 
 usage() {
-    printf 'Usage: release.sh <state|open|before|merge|tag|wait> <X.Y.Z> [--kind release|back] [--pr <n>]\n'
+    printf 'Usage: release.sh <state|open|before|merge|tag|wait|publish> <X.Y.Z> [--kind release|back] [--pr <n>]\n'
     exit 2
 }
 
@@ -800,8 +805,9 @@ do_tag() {
 # FETCH_HEAD and no local tag ref is written. Returns 1 when the object cannot be read; a message
 # with no parent text is not an error (TG_PARENT stays empty).
 tag_message_parent() {
-    local msg re='\(parent issue #([0-9]+)\)[[:space:]]*$'
+    local msg re='\(parent issue #([0-9]+)\)[[:space:]]*$' tre="^Release v$VERSION - (.*) \\(parent issue #[0-9]+\\)\$"
     TG_PARENT=""
+    TG_TITLE=""
     git fetch --no-tags origin "refs/tags/v$VERSION" >/dev/null 2>&1 || return 1
     msg=$(git cat-file tag FETCH_HEAD 2>/dev/null) || return 1
     msg=$(awk 'body { print } /^$/ && !body { body = 1 }' <<<"$msg")
@@ -809,9 +815,45 @@ tag_message_parent() {
     if [[ "$msg" =~ $re ]]; then
         TG_PARENT=${BASH_REMATCH[1]}
     fi
+    # The first line of the message is `Release vX.Y.Z - <title> (parent issue #<n>)` (do_tag).
+    msg=$(head -n 1 <<<"$msg")
+    if [[ "$msg" =~ $tre ]]; then
+        TG_TITLE=${BASH_REMATCH[1]}
+    fi
     return 0
 }
 
+# release_url: the URL of the GitHub release of the tag, or failure when there is none.
+release_url() { gh release view "v$VERSION" --repo "$REPO" --json url 2>/dev/null | jq -er '.url' 2>/dev/null; }
+
+# do_release <notes-file>: THE release page writer: creates the GitHub release of the pushed tag
+# (--verify-tag refuses a release that would make a tag). A refused create is never retried here.
+do_release() {
+    gh release create "v$VERSION" --repo "$REPO" --verify-tag --title "v$VERSION - $TG_TITLE" \
+        --notes-file "$1" >/dev/null 2>&1 || fail publish why=release_failed
+}
+
+# publish <version>: creates the GitHub release of the tag, with the notes of the tag's commit and
+# the title of the tag message; an existing release ends the step. Safe to rerun.
+cmd_publish() {
+    local url
+    cmd_state
+    case "$ST_WORD" in
+        TAGGED | DONE) ;;
+        *) fail publish why=wrong_state "state=$ST_WORD" ;;
+    esac
+    tag_message_parent && [ -n "$TG_TITLE" ] || fail publish why=tag_message_unreadable
+    if url=$(release_url); then
+        pass publish already=yes "url=$url"
+        return 0
+    fi
+    WORK_FILE=$(mktemp "${TMPDIR:-/tmp}/sc-release-notes.XXXXXX") || fail publish why=notes_unreadable
+    git show "$ST_MERGE:docs/releases/v$VERSION.md" >"$WORK_FILE" 2>/dev/null || fail publish why=notes_unreadable
+    do_release "$WORK_FILE"
+    url=$(release_url) || fail publish why=release_failed
+    pass publish "url=$url"
+}
+
 # tagged_resume: the `tag` path in state TAGGED (the tag is on the remote, the merge-back is not).
 # The merge is the tag's own commit, so staging may have moved or been removed since: the pull
 # request is found by its merge commit, the record is read again only while staging still equals
@@ -911,7 +953,7 @@ parse_args() {
     VERSION=$2
     shift 2
     case "$SUB" in
-        state | open | before | merge | tag | wait) ;;
+        state | open | before | merge | tag | wait | publish) ;;
         *) usage ;;
     esac
     [[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || usage
@@ -934,6 +976,7 @@ parse_args() {
 }
 
 main() {
+    trap '[ -z "$WORK_FILE" ] || rm -f "$WORK_FILE"' EXIT
     parse_args "$@"
     ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || stop origin why=not_a_repo
     cd "$ROOT" || stop origin why=not_a_repo
@@ -946,6 +989,7 @@ main() {
         merge) cmd_merge ;;
         tag) cmd_tag ;;
         wait) cmd_wait ;;
+        publish) cmd_publish ;;
     esac
 }
 
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index c71a924df..b1fa721db 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -3222,6 +3222,66 @@ def test_wait_ends_on_a_merge_an_approval_or_a_closed_pull_request(
     assert not any(call[:2] == ["pr", "merge"] for call in scratch.gh_calls())
 
 
+# -- publish -------------------------------------------------------------------------
+
+
+def publish_ready(scratch: Scratch, create: str) -> tuple[str, Path]:
+    """A tagged release (made by `tag`); the fake gh has no release until its create runs `create`."""
+    c, m = tag_ready(scratch)
+    assert run_tag(scratch, c).code == 0
+    flag = scratch.root / "released"
+    scratch.state["answers"] += [
+        {
+            "match": "release view",
+            "exec": f"test -f {flag} && echo '{{\"url\": \"https://example.test/r\"}}'",
+            "capture": True,
+        },
+        {"match": "release create", "exec": create.format(flag=flag)},
+    ]
+    scratch.save_state()
+    return m, flag
+
+
+def run_publish(scratch: Scratch) -> Result:
+    return scratch.release("publish", VERSION, env=scratch.env())
+
+
+def release_creates(scratch: Scratch) -> list[list[str]]:
+    return [call for call in scratch.gh_calls() if call[:2] == ["release", "create"]]
+
+
+def test_tag_publish_creates_the_release_with_the_tag_title_and_the_merge_notes(
+    scratch: Scratch,
+) -> None:
+    copy = scratch.root / "notes-copy"
+    m, _ = publish_ready(
+        scratch, f"cp {scratch.tmp}/sc-release-notes.* {copy} && touch {{flag}}"
+    )
+    res = run_publish(scratch)
+    assert res.lines[-1] == "CHECK publish pass url=https://example.test/r", res.stdout
+    (create,) = release_creates(scratch)
+    assert "--verify-tag" in create and create[create.index("--title") + 1] == (
+        f"v{VERSION} - {TITLE}"
+    )
+    assert copy.read_text(encoding="utf-8") == scratch.git(
+        scratch.work, "show", f"{m}:docs/releases/v{VERSION}.md"
+    )
+    assert not list(scratch.tmp.glob("sc-release-notes.*"))  # the private file is removed
+
+
+def test_tag_publish_rerun_after_a_refused_create_finishes_and_never_creates_twice(
+    scratch: Scratch,
+) -> None:
+    _, flag = publish_ready(scratch, "false")
+    res = run_publish(scratch)
+    assert res.code == 1 and res.lines[-1] == "CHECK publish fail why=release_failed"
+    scratch.state["answers"][-1]["exec"] = f"touch {flag}"
+    scratch.save_state()
+    assert run_publish(scratch).code == 0
+    res = run_publish(scratch)
+    assert res.lines[-1] == "CHECK publish pass already=yes url=https://example.test/r"
+    assert len(release_creates(scratch)) == 2  # the refused one and the one that worked
+
 # -- the script pinned by text scans ---------------------------------------------------
 
 PAGE = REPO_ROOT / "docs/developer-guide/release-procedure.md"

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
