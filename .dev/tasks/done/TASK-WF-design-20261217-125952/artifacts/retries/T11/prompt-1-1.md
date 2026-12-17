0731ae2db247223499901a031c1bb78d992b99d4
Review one task for spec compliance.

Task brief: ## Task 11: Make `/sc:release` end `next: none`

Depends on: Task 5, Task 9, Task 10

Section 5.4. Edit `src/superclaude/skills/sc-release-protocol/templates/result.md` (the `next:` line becomes `next: none`; re-read its first line for a sentence naming the post-release line), `SKILL.md` (the Waves line, the return contract and the result-keys sentences say `next: none` on `complete` and that `next` says what is left or why the run ended; the sentence that says the hand-off to post-release reads the merge commit loses that clause and keeps the reason that stays true; keep "This skill does not run post-release." and the Will Not line), and `src/superclaude/commands/release.md` (the three sentences that name the post-release line, and the Related Commands row becomes "Has no part in a release; it only repairs the docs after a tag"; keep the Will Not line that bans running it). Do not name `/sc:post-release` in any `next:` value and add no repair sentence. Update `tests/skills/test_release_protocol.py` (the pins that assert `next == "/sc:post-release vX.Y.Z"` and the test around `:4103-4139`, which also asserts a line at `:4139`) and `tests/commands/test_release_command.py` and add case 6 to `tests/skills/test_release_prep_runs_post_release.py` (no installed skill or command text prints a post-release command for a person: the release template holds no `next: /sc:post-release`; the prep, release-testing and release skills hold `/sc:post-release` only inside their parameter section or a Will Not line); read all three files first.

Acceptance criteria:
- A `complete` result block ends `next: none`; every other status still says what is left; no result block, template or `next:` value names the post-release command; `scripts/release.sh` is unchanged.
- `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/skills/test_release_prep_runs_post_release.py -v` passes; the pins that asserted the old `next` value are changed deliberately and the new case fails on the unchanged text.
- The Will Not line "run `/sc:post-release`" and "This skill does not run post-release." are still present.

AC ids (in source order):
T11.AC1: A `complete` result block ends `next: none`; every other status still says what is left; no result block, template or `n
T11.AC2: `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/skills/test_release_pr
T11.AC3: The Will Not line "run `/sc:post-release`" and "This skill does not run post-release." are still present.
Global constraints: - `./source.md` is the spec: sections 0 to 11 of the design plus a "Revision 1" section at its end that wins where it differs. A reference such as "section 5.2" means a section of that file. Line numbers in it are from `origin/integration` at acc38359b and are re-read in the live file before any edit relies on them.
- Edit only tracked repository files: skills, commands, refs, templates and scripts under `src/superclaude/`, `scripts/release_prep.py`, `docs/`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `README.md`, `CHANGELOG.md`, and tests under `tests/`. Never edit or stage a generated `.claude/` copy, except Task 1's one retry, restored with `make sync-dev` (finding N3): after editing `src/superclaude/` run `make sync-dev`, then `make verify-sync`. Never edit anything under the user's `~/.claude/` folder.
- Installed skill and command text never types a literal branch name (`integration`, `master`, `main`), never names a `src/superclaude/...` path (the prep skill's two pinned paths are the only exception), and prints no command for a person to run post-release. New or edited lines hold no em dash or en dash; untouched lines of the post-release command, skill, refs and templates keep theirs, and the staging guardrail line of the post-release skill is a worker-contract key (`tests/skills/test_worker_contract.py:3869-3871`) kept word for word.
- Every test of a new behavior is run first on the unchanged code and seen to fail (save the failing output under `./artifacts/t<N>-red.log`). A case that already passes on today's code (for example a usage error argparse already gives) is a regression guard: it is labelled as one and is not recorded as failing first. A new test reads only files tracked in the pull request, never `.dev/`. No test or text adds a size, line-count or file-count limit.
- Read each existing test file named in a task before editing it; a test that pins old wording changes deliberately with the new contract.
- Use UV for Python (`uv run pytest ...`). Do not use `rm`. Python helper scripts keep the read-only rules they have today (the same git read verbs).
- Text written for people names things by what they are and never by a bare issue or pull request number.
- Nothing in this build is a real release run, and nobody merges the pull request. The model run of `/sc:release-prep` on a scratch repository is an after-merge handoff: the build records it as a handoff in `.dev/issues/1374/progress.md` and does not run it. The final report and the pull request body list what is not proven: nested helper agents beyond the dry run, run time and permission prompts, install by tag name, and real install evidence (which only release testing's own rows give).
- End gates, run once after the last task and compared against a clean checkout of `origin/integration` made with `git worktree add` under a `mktemp -d` folder: `uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_post_release_base_branch.py tests/commands/test_release_prep_command.py tests/docs/test_release_procedure.py -v`, `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` (report skips; never call it a real install proof), `make test`, `make lint`, `make sync-dev` then `make verify-sync`, `make verify-deps`, `make lint-architecture`, and `git diff --check`.
- One pull request into the development branch through `/sc:pr-submit --monitor 3`, never a hand-made `gh pr create`, never stacked on another pull request.
- Task 10 removed 17 Dec 9:45 AM Central by the coordinator: its scratch-clone setup failed review twice (R1, then F1 and F2); the two script changes it proved are covered by the unit tests of Tasks 7 and 8, and stage 6 runs the real /sc:release-prep on a scratch repository after the merge. Later tasks were renumbered down by one (the release-testing task is now Task 10).
Start sha: 0731ae2db247223499901a031c1bb78d992b99d4
Diff against the start snapshot: diff --git a/src/superclaude/commands/release.md b/src/superclaude/commands/release.md
index d1a14d497..5f94746f0 100644
--- a/src/superclaude/commands/release.md
+++ b/src/superclaude/commands/release.md
@@ -17,7 +17,7 @@ After `/sc:release-prep X.Y.Z` merged the release data and `/sc:release-testing`
 2. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head`, shows the owner one go prompt, and stops at the review hand-off when nobody approved: the owner merges by hand in GitHub and runs the same command again.
 3. After the go, a script makes the one pinned merge (when the pull request is approved) and the annotated tag. Then the skill publishes the GitHub release from the merge commit, opens and settles the merge-back, posts the evidence on the parent issue and closes it.
 
-Only a person may run it, and a go relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope (the version and the sha8), the same rule as the skill: `/sc:release` is never a worker. It prints one fixed result block after everything else, also after a stop, and only the one `DECISION NEEDED:` line of an owner hand-off follows it as the last line of the chat message; its `next` is `/sc:post-release vX.Y.Z` only when the status is `complete`.
+Only a person may run it, and a go relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope (the version and the sha8), the same rule as the skill: `/sc:release` is never a worker. It prints one fixed result block after everything else, also after a stop, and only the one `DECISION NEEDED:` line of an owner hand-off follows it as the last line of the chat message; its `next` is `none` only when the status is `complete`.
 
 ## Triggers
 
@@ -56,7 +56,7 @@ One YAML result block, printed after everything else the run prints and also aft
 - `stopped`: a stop code, a failed read or an unanswered go ended the run.
 - `checked`: `--check` ended the run after the read; nothing was written.
 
-The stop code is a code of the skill's table; `stop:` is null after a failed read, a declined tag or an unanswered go. There is no reason key: the reason after a stop or a failed read is printed in `next`, which is the post-release line only when the status is `complete`. The four statuses and the failed-read rows are defined in the Return contract of `~/.claude/skills/sc-release-protocol/SKILL.md` (the project `.claude/skills/sc-release-protocol/SKILL.md` copy second). When the run needs the owner, the last line of the chat message starts with `DECISION NEEDED:`: the go prompt and both REVIEW hand-offs, after the result block.
+The stop code is a code of the skill's table; `stop:` is null after a failed read, a declined tag or an unanswered go. There is no reason key: the reason after a stop or a failed read is printed in `next`, which is `none` only when the status is `complete`. The four statuses and the failed-read rows are defined in the Return contract of `~/.claude/skills/sc-release-protocol/SKILL.md` (the project `.claude/skills/sc-release-protocol/SKILL.md` copy second). When the run needs the owner, the last line of the chat message starts with `DECISION NEEDED:`: the go prompt and both REVIEW hand-offs, after the result block.
 
 ## Boundaries
 
@@ -87,5 +87,5 @@ The full behavioral specification is in `~/.claude/skills/sc-release-protocol/SK
 |---|---|
 | `/sc:release-prep` | Makes the release data (version, changelog, notes) before testing; `/sc:release` refuses a candidate that lacks it |
 | `/sc:release-testing` | Tests the candidate and records the go; `/sc:release` reads that record and never writes it |
-| `/sc:post-release` | Runs after the tag; `/sc:release` ends by naming it |
+| `/sc:post-release` | Has no part in a release; it only repairs the docs after a tag |
 | `/sc:pr-submit` | Opens a pull request and watches its reviews; `/sc:release` calls it for the two pull requests |
diff --git a/src/superclaude/skills/sc-release-protocol/SKILL.md b/src/superclaude/skills/sc-release-protocol/SKILL.md
index 1cc35ed5a..0d5d61c4a 100644
--- a/src/superclaude/skills/sc-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-protocol/SKILL.md
@@ -51,7 +51,7 @@ A rerun always starts at wave 1; the word of `state` says what is left. The go i
    gh issue close <n> --repo IronbellyOrg/IronClaude --reason "not planned" --comment "left open when vX.Y.Z was released (tag vX.Y.Z)"
    gh issue close <parent> --repo IronbellyOrg/IronClaude --comment "Released as vX.Y.Z: <tag link>"
    ```
-   After the post, read the parent issue again (the second `gh issue view` line) and confirm the evidence marker is there before any close; if it is not, stop, say so and close nothing. Close the open row issues first, the parent last. Print the filled `<skill base>/templates/result.md` as the result block, also after a stop; its `next` is `/sc:post-release vX.Y.Z` only when the status is `complete` (see Return contract). When the run needs the owner (the go prompt or a REVIEW hand-off), the result block comes first and one `DECISION NEEDED:` line follows it as the last line of the chat message; the go prompt keeps its own last line. This skill does not run post-release.
+   After the post, read the parent issue again (the second `gh issue view` line) and confirm the evidence marker is there before any close; if it is not, stop, say so and close nothing. Close the open row issues first, the parent last. Print the filled `<skill base>/templates/result.md` as the result block, also after a stop; its `next` is `none` only when the status is `complete` (see Return contract). When the run needs the owner (the go prompt or a REVIEW hand-off), the result block comes first and one `DECISION NEEDED:` line follows it as the last line of the chat message; the go prompt keeps its own last line. This skill does not run post-release.
 
 ## The go
 
@@ -116,12 +116,12 @@ The go is the only consent for the permanent acts it lists, and the run never wa
 
 The result block is printed after everything else the run prints, also after a stop or a failed read; the one exception is the `DECISION NEEDED:` line of an owner hand-off, which follows it as the last line of the chat message. Its `status` is one of four words; the key set of `templates/result.md` is fixed, and no key holds a reason: the reason goes in `next`.
 
-- `complete`: the state is `DONE`, the evidence is posted or the parent issue was already closed, the parent issue is closed, `stop:` is `null` and `next: /sc:post-release vX.Y.Z`.
+- `complete`: the state is `DONE`, the evidence is posted or the parent issue was already closed, the parent issue is closed, `stop:` is `null` and `next: none`.
 - `partial`: the run ended with permanent work done and a recovery left, never by a stop code: the owner declined the tag after a valid merge, or a step after the tag failed or is left for the owner. `stop:` is `null` and `next:` says what is left. With no tag the parent issue stays open, `candidate_open` of release-testing refuses the next candidate until the owner drops it or a later run tags it, and a later tag is possible only while staging has not moved (once it moves `state` prints `NO_PR`; the merge-back still runs while it is outstanding, because `open --kind back` finds the untagged release merge by its version).
 - `stopped`: a stop code ended the run before the next write, so `stop:` holds the code and `next:` holds the `why=` token and what to do; or a failed read or an unanswered go ended it, so `stop:` is `null` and the reason in `next:`.
 - `checked`: `--check` ended the run after wave 1; `stop:` is `null` and nothing was written.
 
-`next` is the post-release line only when the status is `complete`; for every other status it says what is left or why the run ended.
+`next` is `none` only when the status is `complete`; for every other status it says what is left or why the run ended.
 
 ## Result keys
 
@@ -134,7 +134,7 @@ Every key of the block has one source, and a key whose read did not run in this
 - `release_pr` (`release_pr.number` and `release_pr.head`): `pr=` and `head=` of the `state` line.
 - `last_good_pin` and `merge_commit.first_parent`: `git rev-parse <merge>^1`, the release branch tip before the merge.
 - `merge_commit`: the merge commit of the release pull request, with the keys below.
-- `merge_commit.sha`: the full 40 characters of `git rev-parse <merge>`, because the hand-off to post-release reads it; every other sha key keeps 8.
+- `merge_commit.sha`: the full 40 characters of `git rev-parse <merge>`, because the whole commit id is the one exact name of the merge; every other sha key keeps 8.
 - `merge_commit.second_parent`: `git rev-parse <merge>^2`.
 - `shape`: the last `CHECK shape` line of `release.sh`.
 - `tag` (`tag.name`, `tag.kind` and `tag.peel`): the `CHECK tag pass` line of `release.sh` (`name=`, `kind=`, `peel=`).
diff --git a/src/superclaude/skills/sc-release-protocol/templates/result.md b/src/superclaude/skills/sc-release-protocol/templates/result.md
index 31a85a40b..e72435770 100644
--- a/src/superclaude/skills/sc-release-protocol/templates/result.md
+++ b/src/superclaude/skills/sc-release-protocol/templates/result.md
@@ -1,4 +1,4 @@
-<!-- stub: copy the block below, replace every placeholder (the text in angle brackets) with its value, write the filled block to the evidence file first (stub first), then print it last and post it; every key stays, none is added. A key whose read did not run in this run is null, never guessed. staging_tip is the first 8 characters of `git ls-remote origin refs/heads/<staging>` read before the merge; last_good_pin and merge_commit.first_parent are the first 8 characters of `git rev-parse <merge>^1`; merge_commit.sha is the full 40-character `git rev-parse <merge>`; every other sha is 8 characters. next is the literal /sc:post-release vX.Y.Z only for status complete; for every other status it says what is left or why the run ended -->
+<!-- stub: copy the block below, replace every placeholder (the text in angle brackets) with its value, write the filled block to the evidence file first (stub first), then print it last and post it; every key stays, none is added. A key whose read did not run in this run is null, never guessed. staging_tip is the first 8 characters of `git ls-remote origin refs/heads/<staging>` read before the merge; last_good_pin and merge_commit.first_parent are the first 8 characters of `git rev-parse <merge>^1`; merge_commit.sha is the full 40-character `git rev-parse <merge>`; every other sha is 8 characters. next is the literal none only for status complete; for every other status it says what is left or why the run ended -->
 
 ```yaml
 release:
@@ -27,5 +27,5 @@ release:
     pr: <number or null>
     state: <open | merged | not_opened | null>
   coder: "Coder: the bump for this release pins <merge-sha> (tag vX.Y.Z); this skill reports it and does not touch or judge the Coder bump PR."
-  next: /sc:post-release vX.Y.Z
+  next: none
 ```
diff --git a/tests/commands/test_release_command.py b/tests/commands/test_release_command.py
index 9684c602b..4cd7a5f56 100644
--- a/tests/commands/test_release_command.py
+++ b/tests/commands/test_release_command.py
@@ -123,11 +123,12 @@ def test_no_source_tree_path_and_no_write_verb():
     assert [verb for verb in WRITE_VERBS if verb in text] == []
 
 
-def test_result_block_next_is_the_post_release_line_only_for_complete():
+def test_result_block_next_is_none_only_for_complete_and_names_no_post_release_line():
     text = _text()
-    assert (
-        "`next` is `/sc:post-release vX.Y.Z` only when the status is `complete`" in text
-    )
+    assert "`next` is `none` only when the status is `complete`" in text
+    assert "which is `none` only when the status is `complete`" in text
+    assert "/sc:post-release vX.Y.Z" not in text
+    assert "the post-release line" not in text
     # The old intro clause promised the post-release line after every stop.
     assert "ending with `next: /sc:post-release vX.Y.Z`" not in text
     assert "also after a stop" in text
@@ -237,3 +238,12 @@ def test_user_guide_result_block_paragraph_says_only_the_decision_line_follows_i
     assert "printed after everything else the run prints" in paragraph
     assert EXCEPTION in paragraph
     assert "printed last" not in paragraph
+
+
+def test_the_related_commands_row_says_post_release_has_no_part_in_a_release():
+    related = _text().split("## Related Commands", 1)[1]
+    (row,) = [
+        ln for ln in related.splitlines() if ln.startswith("| `/sc:post-release`")
+    ]
+    assert "Has no part in a release; it only repairs the docs after a tag" in row
+    assert "ends by naming it" not in row
diff --git a/tests/skills/test_release_prep_runs_post_release.py b/tests/skills/test_release_prep_runs_post_release.py
index d2b69980a..be91605e5 100644
--- a/tests/skills/test_release_prep_runs_post_release.py
+++ b/tests/skills/test_release_prep_runs_post_release.py
@@ -203,3 +203,39 @@ def test_case_8_release_testing_has_docs_drift_before_go_and_the_fix_ref_says_fo
     fix = _flat((RELEASE_TESTING_DIR / "refs/fix.md").read_text(encoding="utf-8"))
     assert "four rules" in fix and "three rules" not in fix
     assert "When the fix has no doc effect, it says so in the pull request" in fix
+
+
+RELEASE_DIR = ROOT / "src/superclaude/skills/sc-release-protocol"
+
+
+def _without_allowed_sections(text: str) -> str:
+    """The skill text without its parameter section and its Will Not lines."""
+    return re.sub(
+        r"^## (?:Shared skill parameters|Will Not Do|Will Not)\n.*?(?=^## |\Z)",
+        "",
+        text,
+        flags=re.S | re.M,
+    )
+
+
+def test_case_6_no_installed_text_prints_a_post_release_command_for_a_person():
+    skills = (
+        PREP_SKILL,
+        RELEASE_TESTING_DIR / "SKILL.md",
+        RELEASE_DIR / "SKILL.md",
+    )
+    for path in skills:
+        text = path.read_text(encoding="utf-8")
+        assert "/sc:post-release" not in _without_allowed_sections(text), path.name
+    template = (RELEASE_DIR / "templates/result.md").read_text(encoding="utf-8")
+    assert "post-release" not in template
+    assert re.search(r"^\s+next: none$", template, re.M)
+    commands = (
+        PREP_COMMAND,
+        ROOT / "src/superclaude/commands/release.md",
+        ROOT / "src/superclaude/commands/release-testing.md",
+    )
+    for path in (*skills, *commands, RELEASE_DIR / "templates/result.md"):
+        assert not re.search(
+            r"next:\s*`?/sc:post-release", path.read_text(encoding="utf-8")
+        ), path.name
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index 0f8b498af..4b5b8382b 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -3840,7 +3840,7 @@ def test_result_template_has_exactly_the_keys_with_next_last() -> None:
     assert list(result_block(text)) == ["release"]
     assert result_key_paths(text) == RESULT_KEYS
     data = result_block(text)["release"]
-    assert list(data)[-1] == "next" and data["next"] == "/sc:post-release vX.Y.Z"
+    assert list(data)[-1] == "next" and data["next"] == "none"
     assert data["coder"] == CODER_SENTENCE
     assert "src/superclaude/" not in text
 
@@ -3881,7 +3881,7 @@ def test_result_template_stub_comment_names_the_sources_the_null_rule_and_stub_f
         "last_good_pin and merge_commit.first_parent",
         "`git rev-parse <merge>^1`",
         "merge_commit.sha is the full 40-character `git rev-parse <merge>`",
-        "next is the literal /sc:post-release vX.Y.Z only for status complete",
+        "next is the literal none only for status complete",
     ):
         assert needle in first, needle
 
@@ -4100,14 +4100,16 @@ def test_release_notes_come_from_the_merge_commit() -> None:
     assert "docs/releases/" not in line
 
 
-def test_skill_result_block_ends_with_the_post_release_next_line() -> None:
+def test_skill_result_block_ends_with_next_none_and_names_no_post_release_line() -> (
+    None
+):
     text = skill_text()
-    assert (
-        "its `next` is `/sc:post-release vX.Y.Z` only when the status is `complete`"
-        in text
-    )
+    assert "its `next` is `none` only when the status is `complete`" in text
     assert "it ends with `next: /sc:post-release vX.Y.Z`" not in text
+    assert "/sc:post-release vX.Y.Z" not in text
     assert "does not run post-release" in text
+    # the full merge sha stays 40 characters; the stated reason no longer names a hand-off
+    assert "because the hand-off to post-release reads it" not in text
 
 
 def skill_section(name: str) -> str:
@@ -4124,14 +4126,13 @@ def test_skill_return_contract_defines_the_four_statuses_and_the_next_rule() ->
         line = next(x for x in section.splitlines() if x.startswith(f"- `{status}`"))
         assert "`stop:`" in line, status
     complete = next(x for x in section.splitlines() if x.startswith("- `complete`"))
-    assert "`DONE`" in complete and "`next: /sc:post-release vX.Y.Z`" in complete
+    assert "`DONE`" in complete and "`next: none`" in complete
     partial = next(x for x in section.splitlines() if x.startswith("- `partial`"))
     assert "candidate_open" in partial and "staging has not moved" in partial
     stopped = next(x for x in section.splitlines() if x.startswith("- `stopped`"))
     assert "`why=`" in stopped and "reason in `next:`" in stopped
-    assert (
-        "`next` is the post-release line only when the status is `complete`" in section
-    )
+    assert "`next` is `none` only when the status is `complete`" in section
+    assert "for every other status it says what is left or why the run ended" in section
     # The wave 6 sentence and the section agree.
     wave6 = skill_text()[
         skill_text().index("6. **Report.**") : skill_text().index("## The go")

Codegraph context
index_state: fresh
checked_at: 2026-12-17T15:44:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1374-prep-runs-post-release
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Q2b ran for the symbols this task changed; see the task note below if any.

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
