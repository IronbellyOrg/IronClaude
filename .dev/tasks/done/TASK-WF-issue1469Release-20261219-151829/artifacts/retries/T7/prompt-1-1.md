0c2cbd79ebdda834f730c44f82280d9fd90ea74b
Review one task for spec compliance.

Task brief: ## Task 7: Update the command file `release.md`

Depends on: Task 6

Edit `src/superclaude/commands/release.md` and `tests/commands/test_release_command.py`. Rewrite the three-step summary: it opens the release pull request, waits in the background for an approval or the release owner's merge (no question, no go), then tags, publishes the GitHub release, opens the merge-back, waits for its merge, posts the evidence and closes the issues; every permanent write is one `release.sh` subcommand. Remove: the go prompt and the review stop of the summary, the sentence about a go relayed by the orchestrator, the `DECISION NEEDED:` text of Outputs, the `go release X.Y.Z at <sha8>` and `go merge-back` lines of Will, "take any switch that skips the owner's go" of Will Not, and "the one typed merge-back merge". Keep: only a person may run it and it is never a worker, the usage and options, the four statuses and `next` being `none` only when `complete`, and the Activation block. In `tests/commands/test_release_command.py` delete the tests that pin the removed wording (`test_decision_needed_line_is_named`, `test_outputs_puts_the_decision_needed_line_after_the_result_block`, `test_relayed_go_wording_matches_the_skill_word_for_word`, `test_boundaries_name_the_go_reply_the_skill_pins`, `test_will_not_names_the_one_typed_merge_back_merge_like_the_skill`, `test_outputs_says_only_the_decision_line_follows_the_result_block`, `test_the_intro_sentence_says_only_the_decision_line_follows_the_result_block`, `test_user_guide_result_block_paragraph_says_only_the_decision_line_follows_it`) and fix the tests that stay (for example `test_result_block_next_is_none_only_for_complete_and_names_no_post_release_line` and `test_will_not_agrees_with_the_skill_will_not_sentence`) so they match the new text without pinning more prose.

Acceptance criteria (ids added by the orchestrator):
- T7.AC1: `src/superclaude/commands/release.md` holds no `go release`, `go merge-back`, `DECISION NEEDED` or "hand merge ... run the same command again" text, and still states that only a person may run it.
- T7.AC2: `uv run pytest tests/commands/test_release_command.py -q` passes.
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: 0c2cbd79ebdda834f730c44f82280d9fd90ea74b
Diff against the start snapshot: 
diff --git a/src/superclaude/commands/release.md b/src/superclaude/commands/release.md
index 5f94746f0..c3d8d0567 100644
--- a/src/superclaude/commands/release.md
+++ b/src/superclaude/commands/release.md
@@ -1,7 +1,7 @@
 ---
 name: release
 version: "1.0.0"
-description: "Release a tested candidate: take the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back, on one go from the owner"
+description: "Release a tested candidate: take the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back; it asks nothing and waits in the background for the two pull request merges"
 category: workflow
 complexity: standard
 mcp-servers: []
@@ -14,10 +14,10 @@ argument-hint: "<X.Y.Z> [--check]"
 After `/sc:release-prep X.Y.Z` merged the release data and `/sc:release-testing` recorded a go for the exact commit, `/sc:release X.Y.Z` takes that commit from the staging branch to a published release:
 
 1. It reads where the last run stopped (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED` or `DONE`) from git and GitHub, never from a file, and checks the record, the ancestry of the release branch, the prep data, the CI checks and the shape of the merge before any permanent step.
-2. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head`, shows the owner one go prompt, and stops at the review hand-off when nobody approved: the owner merges by hand in GitHub and runs the same command again.
-3. After the go, a script makes the one pinned merge (when the pull request is approved) and the annotated tag. Then the skill publishes the GitHub release from the merge commit, opens and settles the merge-back, posts the evidence on the parent issue and closes it.
+2. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head` and asks nothing. Where the pull request needs an approval or the release owner's merge, it waits in the background and carries on from the state when the wait ends.
+3. A script makes the one pinned merge (when the pull request is approved), the annotated tag and the GitHub release. The skill then opens the merge-back, waits for its merge the same way, posts the evidence on the parent issue and closes the issues.
 
-Only a person may run it, and a go relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope (the version and the sha8), the same rule as the skill: `/sc:release` is never a worker. It prints one fixed result block after everything else, also after a stop, and only the one `DECISION NEEDED:` line of an owner hand-off follows it as the last line of the chat message; its `next` is `none` only when the status is `complete`.
+Only a person may run it: `/sc:release` is never a worker. It prints one fixed result block after everything else, also after a stop; its `next` is `none` only when the status is `complete`.
 
 ## Triggers
 
@@ -49,29 +49,28 @@ Print the usage block and stop, with no result block and no write, for: no `<X.Y
 
 ## Outputs
 
-One YAML result block, printed after everything else the run prints and also after a stop (a usage stop prints only the usage); only the one `DECISION NEEDED:` line of an owner hand-off follows it, as the last line of the chat message. It holds the status, the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and its peel, the GitHub release, the merge-back and one next step. The status is one of four words:
+One YAML result block, printed after everything else the run prints and also after a stop (a usage stop prints only the usage). It holds the status, the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and its peel, the GitHub release, the merge-back and one next step. The status is one of four words:
 
 - `complete`: the release is settled and the parent issue is closed.
-- `partial`: permanent work is done and a recovery is left, for example the owner declined the tag after a valid merge.
-- `stopped`: a stop code, a failed read or an unanswered go ended the run.
+- `partial`: permanent work is done and a step after it failed or cannot be made, for example the tag can no longer be made because staging moved after a merge whose tag step failed.
+- `stopped`: a stop code or a failed read ended the run.
 - `checked`: `--check` ended the run after the read; nothing was written.
 
-The stop code is a code of the skill's table; `stop:` is null after a failed read, a declined tag or an unanswered go. There is no reason key: the reason after a stop or a failed read is printed in `next`, which is `none` only when the status is `complete`. The four statuses and the failed-read rows are defined in the Return contract of `~/.claude/skills/sc-release-protocol/SKILL.md` (the project `.claude/skills/sc-release-protocol/SKILL.md` copy second). When the run needs the owner, the last line of the chat message starts with `DECISION NEEDED:`: the go prompt and both REVIEW hand-offs, after the result block.
+The stop code is a code of the skill's table; `stop:` is null after a failed read. There is no reason key: the reason after a stop or a failed read is printed in `next`, which is `none` only when the status is `complete`. The four statuses and the failed-read rows are defined in the Return contract of `~/.claude/skills/sc-release-protocol/SKILL.md` (the project `.claude/skills/sc-release-protocol/SKILL.md` copy second).
 
 ## Boundaries
 
 **Will:**
 - Check the remote is the fork, read the three branch roles from the roles file, and name the fork on every GitHub call.
-- Ask for one go, `go release X.Y.Z at <sha8>`, and accept no other reply (after a declined tag, a separate `go merge-back X.Y.Z at <sha8>` alone allows the merge-back merge).
-- Resume from the state word, skipping what is done.
-- Hand an unapproved pull request to the owner and stop.
+- Ask nothing: resume from the state word, skipping what is done.
+- Wait in the background where a pull request needs an approval or the owner's merge.
 
 **Will Not:**
 - Approve a pull request, use an administrator merge, or open the question pop-up.
-- Merge, tag or push by any command other than the script's own pinned ones and the one typed merge-back merge.
+- Merge, tag or push by any command other than the script's own pinned ones.
 - Retry a refused merge, or delete or move a tag.
 - Run `/sc:post-release`, or touch the Coder bump pull request.
-- Run as a worker, or take any switch that skips the owner's go.
+- Run as a worker.
 
 ## Activation
 
diff --git a/tests/commands/test_release_command.py b/tests/commands/test_release_command.py
index 4cd7a5f56..5e5f4ecbe 100644
--- a/tests/commands/test_release_command.py
+++ b/tests/commands/test_release_command.py
@@ -105,11 +105,6 @@ def test_activation_names_the_skill():
     assert ".claude/skills/sc-release-protocol/SKILL.md" in activation
 
 
-def test_decision_needed_line_is_named():
-    assert "`DECISION NEEDED:`" in _text()
-    assert "DECISION NEEDED:" in SKILL.read_text(encoding="utf-8")
-
-
 def test_never_a_worker_and_no_unattended_section():
     text = _text()
     assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
@@ -153,42 +148,6 @@ def test_outputs_names_the_four_statuses_and_the_reason_in_next():
     )
 
 
-def test_outputs_puts_the_decision_needed_line_after_the_result_block():
-    outputs = _outputs()
-    assert "the last line of the chat message starts with `DECISION NEEDED:`" in outputs
-    assert "the go prompt and both REVIEW hand-offs, after the result block" in outputs
-    skill = SKILL.read_text(encoding="utf-8")
-    assert (
-        "one `DECISION NEEDED:` line follows it as the last line of the chat message"
-        in skill
-    )
-
-
-def test_relayed_go_wording_matches_the_skill_word_for_word():
-    text = _text()
-    clause = (
-        "quotes the person's own go text word for word and names this scope "
-        "(the version and the sha8)"
-    )
-    assert clause in text
-    assert clause in SKILL.read_text(encoding="utf-8")
-    assert "go merge-back X.Y.Z at <sha8>" in text
-
-
-def test_boundaries_name_the_go_reply_the_skill_pins():
-    text = _text()
-    assert "go release X.Y.Z at <sha8>" in text
-    assert "Reply exactly: go release X.Y.Z at <sha8>" in SKILL.read_text(
-        encoding="utf-8"
-    )
-
-
-def test_will_not_names_the_one_typed_merge_back_merge_like_the_skill():
-    will_not = _text().split("**Will Not:**", 1)[1].split("## Activation", 1)[0]
-    assert "the script's own pinned ones and the one typed merge-back merge" in will_not
-    assert "the one typed merge-back line" in SKILL.read_text(encoding="utf-8")
-
-
 def test_will_not_agrees_with_the_skill_will_not_sentence():
     skill = SKILL.read_text(encoding="utf-8")
     will_not = _text().split("**Will Not:**", 1)[1].split("## Activation", 1)[0]
@@ -208,38 +167,6 @@ def test_will_not_agrees_with_the_skill_will_not_sentence():
         assert needle in skill.lower(), phrase
 
 
-EXCEPTION = "only the one `DECISION NEEDED:` line of an owner hand-off follows it"
-
-
-def test_outputs_says_only_the_decision_line_follows_the_result_block():
-    outputs = _outputs()
-    assert "printed after everything else the run prints" in outputs
-    assert EXCEPTION in outputs
-    assert "as the last line of the chat message" in outputs
-    assert "printed last" not in outputs
-
-
-def test_the_intro_sentence_says_only_the_decision_line_follows_the_result_block():
-    sentence = next(
-        line for line in _text().splitlines() if line.startswith("Only a person may")
-    )
-    assert "result block after everything else" in sentence
-    assert EXCEPTION in sentence
-    assert "block last" not in sentence
-
-
-def test_user_guide_result_block_paragraph_says_only_the_decision_line_follows_it():
-    guide = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
-    paragraph = next(
-        p
-        for p in guide.split("\n\n")
-        if p.startswith("**The result block:** one fixed YAML block")
-    )
-    assert "printed after everything else the run prints" in paragraph
-    assert EXCEPTION in paragraph
-    assert "printed last" not in paragraph
-
-
 def test_the_related_commands_row_says_post_release_has_no_part_in_a_release():
     related = _text().split("## Related Commands", 1)[1]
     (row,) = [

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
