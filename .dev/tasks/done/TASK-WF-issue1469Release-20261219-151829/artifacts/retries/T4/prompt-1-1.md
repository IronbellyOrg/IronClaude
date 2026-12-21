4c681c2a062b9650917fbcae0c800b47dca3d491
Review one task for spec compliance.

Task brief: ## Task 4: Add `release.sh back`

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-protocol/scripts/release.sh`. Add the subcommand `back <X.Y.Z>`, rerunnable, which settles the merge-back pull request that `open --kind back` (unchanged) already opened. It reads `cmd_state`: `DONE`, or `origin/<release>` already an ancestor of `origin/<development>`, prints `CHECK already_final pass` and returns 0; the words `TAGGED` and `MERGED`, and `NO_PR` or `PR_OPEN` carrying `untagged_merge=` (the merge-back is still outstanding), go on; any other word is `fail back why=wrong_state state=<word>`. Read the open pull requests from `<release>` into `<development>` (`gh pr list --repo "$REPO" --state open --base "$DEV" --head "$REL" --json number,headRefOid,isDraft,reviewDecision`, a window of 20 with the usual `shortcut:` comment): not exactly one is `stop select why=not_exactly_one`, a draft is `stop select why=draft`. Then, in the order `cmd_merge` uses: a review decision other than `APPROVED` is `stop review why=<decision> pr=<n> head=<sha8> msg=the pull request waits for an approval or for a merge in GitHub` (this is the signal that the skill waits on the pull request); then `checks "$pr" "$head"` (the existing function: it stops `CHECKS` unless `poll-ci-checks.sh` prints `clean`, at least one check and the same head); then the existing `do_merge "$pr" "$head"` (the one pinned merge); then `git fetch --no-tags origin` (failure `fail back why=fetch_failed`) and `CHECK back pass pr=<n> head=<sha8>`. Add `back` to the subcommand case, usage line and header comment.

Tests, in `tests/skills/test_release_protocol.py` (fake `gh` and the stub `poll-ci-checks.sh`, state `TAGGED` with an open merge-back row): approved and clean makes exactly one pinned `pr merge` call with `--match-head-commit <head>`; a `REVIEW_REQUIRED` row stops `REVIEW` with no merge call; a rerun after the merge landed (the release tip now inside the development branch) prints `already_final` and makes no merge call.

Acceptance criteria (ids added by the orchestrator):
- T4.AC1: `release.sh back 1.2.3` merges an approved, clean merge-back pull request once, pinned to its head, reports a not-yet-approved one as `CHECK review stop code=REVIEW`, and is a no-op after the merge; tested by `uv run pytest tests/skills/test_release_protocol.py -k back -q`.
- T4.AC2: The only `gh pr merge` line in the script is still the one in `do_merge` (`test_merge_pinned_command_is_the_only_merge_form_in_the_script` passes); the CI read goes through `checks`, which calls `poll-ci-checks.sh`.
- T4.AC3: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-protocol/scripts/release.sh:899
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: 4c681c2a062b9650917fbcae0c800b47dca3d491
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/scripts/release.sh b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
index ddcc57704..feb7faeb9 100755
--- a/src/superclaude/skills/sc-release-protocol/scripts/release.sh
+++ b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
@@ -1,7 +1,7 @@
 #!/bin/bash
-# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag, wait, publish).
+# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag, wait, publish, back).
 #
-# Usage   : release.sh <state|open|before|merge|tag|wait|publish> <X.Y.Z> [--kind release|back] [--pr <n>]
+# Usage   : release.sh <state|open|before|merge|tag|wait|publish|back> <X.Y.Z> [--kind release|back] [--pr <n>]
 # Output  : one line per check, "CHECK <name> pass|fail|stop code=<CODE> key=value ...".
 #           A stop or a fail exits 1; an act that is already done prints "CHECK already_final pass"
 #           and exits 0. The script writes no file in the checkout. A bad subcommand, version or
@@ -21,6 +21,8 @@
 #
 # Publish : `publish <X.Y.Z>` creates the GitHub release of the tag from the notes of the tag's
 #           commit and the title of the tag message; it is a no-op when the release exists.
+# Back    : `back <X.Y.Z>` makes the one pinned merge of the open merge-back pull request when it is
+#           approved and its CI checks are clean (the same do_merge); an unapproved one stops REVIEW.
 #
 # Writes: the script holds these writer functions: do_merge (the one pinned merge command),
 # do_tag (create, compare, push, prove) and do_release (create the GitHub release); `open` also adds and removes its own temporary
@@ -63,7 +65,7 @@ TG_TITLE=""  # the release title read from the start of the remote tag message
 WORK_FILE=""  # the one private temporary file of a run, removed when the script ends
 
 usage() {
-    printf 'Usage: release.sh <state|open|before|merge|tag|wait|publish> <X.Y.Z> [--kind release|back] [--pr <n>]\n'
+    printf 'Usage: release.sh <state|open|before|merge|tag|wait|publish|back> <X.Y.Z> [--kind release|back] [--pr <n>]\n'
     exit 2
 }
 
@@ -799,6 +801,43 @@ do_tag() {
     pass tag "name=v$VERSION" kind=annotated "merge=${m:0:8}" "peel=${remote_peel:0:8}" "parent=$parent"
 }
 
+# back <version>: settles the merge-back pull request that `open --kind back` found or made (head
+# the release branch, base the development branch): with the review approved and the CI checks
+# clean it makes the one pinned merge, otherwise it stops REVIEW (the pull request waits). Safe to
+# rerun: a merge-back already in the development branch ends `already_final`.
+cmd_back() {
+    local list n pr head draft review
+    cmd_state
+    case "$ST_WORD" in
+        DONE) already_final ;;
+        TAGGED | MERGED) ;;
+        *) [ -n "$ST_UNTAGGED" ] || fail back why=wrong_state "state=$ST_WORD" ;;
+    esac
+    if git merge-base --is-ancestor "origin/$REL" "origin/$DEV" 2>/dev/null; then
+        already_final
+    fi
+    # shortcut: the newest 20 open pull requests of one head and base are read; a pair holds one.
+    list=$(gh pr list --repo "$REPO" --state open --base "$DEV" --head "$REL" --limit 20 \
+        --json number,headRefOid,isDraft,reviewDecision 2>/dev/null) || fail back why=gh_failed
+    n=$(jq -r 'if type == "array" then length else -1 end' <<<"$list" 2>/dev/null) || fail back why=gh_unreadable
+    [ "$n" -ge 0 ] || fail back why=gh_unreadable
+    [ "$n" -eq 1 ] || stop select why=not_exactly_one "open_prs=$n"
+    pr=$(jq -r '.[0].number' <<<"$list")
+    head=$(jq -r '.[0].headRefOid // ""' <<<"$list")
+    draft=$(jq -r '.[0].isDraft' <<<"$list")
+    review=$(jq -r '.[0].reviewDecision // ""' <<<"$list")
+    [ "$draft" = false ] || stop select why=draft "pr=$pr"
+    if [ "$review" != APPROVED ]; then
+        stop review why="${review:-none}" "pr=$pr" "head=${head:0:8}" \
+            "msg=the pull request waits for an approval or for a merge in GitHub"
+    fi
+    pass review "pr=$pr" decision=APPROVED
+    checks "$pr" "$head"
+    do_merge "$pr" "$head"
+    git fetch --no-tags origin >/dev/null 2>&1 || fail back why=fetch_failed "pr=$pr"
+    pass back "pr=$pr" "head=${head:0:8}"
+}
+
 # tag_message_parent: sets TG_TITLE from the start of the message of the remote tag object and
 # TG_PARENT from its end (the
 # text `(parent issue #<n>)` as the last text; the title is free text and may hold the same phrase,
@@ -954,7 +993,7 @@ parse_args() {
     VERSION=$2
     shift 2
     case "$SUB" in
-        state | open | before | merge | tag | wait | publish) ;;
+        state | open | before | merge | tag | wait | publish | back) ;;
         *) usage ;;
     esac
     [[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || usage
@@ -991,6 +1030,7 @@ main() {
         tag) cmd_tag ;;
         wait) cmd_wait ;;
         publish) cmd_publish ;;
+        back) cmd_back ;;
     esac
 }
 
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index b1fa721db..8a2e9a09a 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -3282,6 +3282,61 @@ def test_tag_publish_rerun_after_a_refused_create_finishes_and_never_creates_twi
     assert res.lines[-1] == "CHECK publish pass already=yes url=https://example.test/r"
     assert len(release_creates(scratch)) == 2  # the refused one and the one that worked
 
+# -- back ----------------------------------------------------------------------------
+
+BACK_HEAD = "b" * 40
+
+
+def back_ready(scratch: Scratch, decision: str = "APPROVED") -> None:
+    """A tagged release whose merge-back pull request (9, head b...) is open."""
+    c, m = tag_ready(scratch)
+    assert run_tag(scratch, c).code == 0
+    row = {
+        "number": 9,
+        "headRefOid": BACK_HEAD,
+        "isDraft": False,
+        "reviewDecision": decision,
+    }
+    scratch.set_prs(open_prs=[row], merged_prs=[scratch.merged_pr(5, c, m)])
+    scratch.state["answers"].append({"match": "pr merge", "out": ""})
+    scratch.save_state()
+
+
+def run_back(scratch: Scratch) -> Result:
+    env = scratch.env(FAKE_POLL_OUT=poll_line(BACK_HEAD))
+    return scratch.release("back", VERSION, env=env)
+
+
+def test_tag_back_merges_an_approved_clean_merge_back_once_pinned_to_its_head(
+    scratch: Scratch,
+) -> None:
+    back_ready(scratch)
+    res = run_back(scratch)
+    assert res.lines[-1] == f"CHECK back pass pr=9 head={BACK_HEAD[:8]}", res.stdout
+    merges = [c for c in scratch.gh_calls() if c[:2] == ["pr", "merge"]]
+    assert merges == [
+        ["pr", "merge", "9", "--repo", FORK, "--merge", "--match-head-commit", BACK_HEAD]
+    ]
+
+
+def test_tag_back_waits_with_a_review_stop_when_nobody_approved(scratch: Scratch) -> None:
+    back_ready(scratch, "REVIEW_REQUIRED")
+    res = run_back(scratch)
+    assert res.code == 1
+    assert res.lines[-1].startswith("CHECK review stop code=REVIEW why=REVIEW_REQUIRED pr=9")
+    assert not any(c[:2] == ["pr", "merge"] for c in scratch.gh_calls())
+
+
+def test_tag_back_rerun_after_the_merge_landed_makes_no_second_merge(
+    scratch: Scratch,
+) -> None:
+    back_ready(scratch)
+    assert run_back(scratch).code == 0
+    scratch.seed_merge("trunk", "prod")  # what the merge of pull request 9 did on the remote
+    res = run_back(scratch)
+    assert res.code == 0 and res.lines[-1] == "CHECK already_final pass"
+    assert len([c for c in scratch.gh_calls() if c[:2] == ["pr", "merge"]]) == 1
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
