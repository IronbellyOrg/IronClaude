<!-- trimmed 2026-12-22 from 348 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-issue1469Release-20261219-151829/artifacts/retries/T5/prompt-1-2.md -->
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
[trimmed: 36 lines copied from .dev/tasks/done/TASK-WF-issue1469Release-20261219-151829/artifacts/retries/T5/prompt-1-1.md lines 35-70]
@@ -801,6 +805,116 @@ do_tag() {
[trimmed: 77 lines copied from .dev/tasks/done/TASK-WF-issue1469Release-20261219-151829/artifacts/retries/T5/prompt-1-1.md lines 72-148]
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
[trimmed: 127 lines copied from .dev/tasks/done/TASK-WF-issue1469Release-20261219-151829/artifacts/retries/T5/prompt-1-1.md lines 189-315]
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
