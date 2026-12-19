6c0e8b72c9a3fbed61dccfc73bf42aec429fa4d0
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T9.AC1, T9.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 9: Update the command file and its test

Depends on: Task 7

Edit `src/superclaude/commands/release-testing.md`: remove `--team` from the `argument-hint` (line 9), the usage block, the options table, the STOP rules (the `--team` clause), the example that uses `--team` and every sentence about the assignment question, the go or no-go question and the follow-up question (the intro paragraph, the Records bullet, the paragraph after it, `## Outputs` and `Will`); say that the command asks nothing before it files, waits for pull requests itself, files Medium findings as issues and posts GO on a PASS verdict, and that `next` after a passing record check says in words that the release stage is next. In `tests/commands/test_release_testing_command.py` delete the tests of `--team` and of the removed questions and keep the tests of the usage and STOP behaviour that still hold.

Acceptance criteria:
- The command file holds no `--team`, `assign` or `go or no-go` question text; the three remaining options (`--commit`, `--coder-repo`, `--coder-workflow`) are unchanged.
- `uv run pytest tests/commands/test_release_testing_command.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/commands/release-testing.md:9

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: 6c0e8b72c9a3fbed61dccfc73bf42aec429fa4d0
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/commands/release-testing.md b/src/superclaude/commands/release-testing.md
index 916714f68..90c0bce2d 100644
--- a/src/superclaude/commands/release-testing.md
+++ b/src/superclaude/commands/release-testing.md
@@ -1,26 +1,26 @@
 ---
 name: release-testing
 version: "1.0.0"
-description: "Put a chosen development commit on the staging branch through a pinned pull request, file and run the release regression tests, loop fixes (at most 2 cycles), then record the owner's go or no-go for /sc:release"
+description: "Put a chosen development commit on the staging branch through a pinned pull request, file and run the release regression tests, loop fixes (at most 2 cycles), then post the go for /sc:release when the verdict is PASS"
 category: workflow
 complexity: advanced
 mcp-servers: []
 personas: []
-argument-hint: "[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
+argument-hint: "[--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
 ---
 
 # /sc:release-testing: Test a Release Candidate
 
 Running `/sc:release-testing` is the owner's "promote now". On the repository that `origin` points at it:
 
-- **Checks the prep.** It checks the merged prep pull request first: it holds only the allowed release and docs files, and its merge commit is the commit to test (a read-only check; release prep is not run again after the merge).
+- **Checks the start.** One script checks the repository, the branch roles, `gh` and `jq`, and the merged prep pull request first: it holds only the allowed release and docs files, and its merge commit is the commit to test (a read-only check; release prep is not run again after the merge).
 - **Promotes.** Puts one development commit on the staging branch through a pull request pinned to that commit, after the checks of the skill pass.
 - **Builds the Coder test template.** Starts the Coder test template build for the promoted commit, reads that one run back and reports the template version it built. A build that fails or cannot be proven is reported in one plain line and the tests go on.
-- **Files and runs.** Opens one candidate parent issue and one issue per catalogue test, runs the tests, and posts each result as evidence on its issue.
-- **Fixes.** Turns each Blocking failure into a bug issue and a fix pull request into staging, and reruns the rows the fix touches, at most 2 fix cycles.
-- **Records.** Builds the Release Candidate Record and its verdict, asks the owner for go or no-go in chat (with the read-only list of files changed since the docs update), posts it, and runs the one check that `/sc:release` runs.
+- **Files and runs.** Opens one candidate parent issue and one issue per catalogue test (every issue is filed unassigned and nothing is asked first), runs the tests, and posts each result as evidence on its issue.
+- **Fixes.** Turns each Blocking failure into a bug issue and a fix pull request into staging, waits for that pull request to land (it asks nobody to run it again), and reruns the rows the fix touches, at most 2 fix cycles.
+- **Records.** Builds the Release Candidate Record and its verdict, files one issue for each Medium finding (a Medium finding never changes the verdict), shows the read-only list of files changed since the docs update, posts GO when the verdict is PASS without asking, and runs the one check that `/sc:release` runs.
 
-The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run. The one question asked before anything is filed is who each issue is assigned to. `/sc:release-testing` is for a person or the orchestrator, never a worker: it opens issues, merges pull requests and asks the owner.
+The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run. The one stop for the owner is the escalation after two failed fix rounds. `/sc:release-testing` is for a person or the orchestrator, never a worker: it opens issues and merges pull requests.
 
 ## Triggers
 
@@ -29,7 +29,7 @@ Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself
 ## Usage
 
 ```text
-/sc:release-testing [--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]
+/sc:release-testing [--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]
 ```
 
 ## Options
@@ -37,40 +37,40 @@ Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself
 | Argument | Required | Meaning |
 |---|---|---|
 | `--commit <sha>` | no | The development commit to test: 7 to 40 hex digits. Without it, the merge commit of the merged prep pull request (found by the prep check). A run in progress for another commit is not replaced |
-| `--team <path>` | no | The team file (or its pointer file) that proposes who each issue is assigned to. Without it, the default team file is used; when it is missing the owner names the people |
 | `--coder-repo <owner/repo>` | no | The Coder repository that holds the staging template workflow. Without it, the skill setting `CODER_REPO` is used |
 | `--coder-workflow <file>` | no | The workflow file of that repository that builds the Coder test template. Without it, the skill setting `CODER_WORKFLOW` is used |
 
 ## STOP rules (checked before Activation)
 
-Print the usage block and stop, with no write, for: an unknown flag; a flag with no value; a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--team` whose value starts with a dash; a `--coder-repo` that is not `owner/repo`; a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case); a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`; any argument that is not a flag.
+Print the usage block and stop, with no write, for: an unknown flag; a flag with no value; a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--coder-repo` that is not `owner/repo`; a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case); a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`; any argument that is not a flag.
 
 ## Examples
 
 ```text
 /sc:release-testing
 /sc:release-testing --commit 3f2a9c1
-/sc:release-testing --team ~/.config/superclaude/iteration-plan.json
 ```
 
 ## Outputs
 
-One fixed result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, the owner's decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`, which is `/sc:release X.Y.Z` only after a passing record check. The result block is unchanged (no new key), and the Coder test template build is said in plain words where it happens. The skill keeps its working files in a private temporary directory outside the checkout. Each time the session waits on the owner (the assignee question, a pull request approval, an escalation, the follow-up question, go or no-go) it ends its message with a last line that starts exactly `DECISION NEEDED:` and holds the question, placed after the result block.
+One fixed result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, the owner's decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`, which says in words that the release stage is next only after a passing record check (it names no command to type). The result block is unchanged (no new key), and the Coder test template build is said in plain words where it happens. The skill keeps its working files in a private temporary directory outside the checkout. The one time the session waits on the owner (the escalation after two failed fix rounds, or a waiver that needs the owner's own words) it ends its message with a last line that starts exactly `DECISION NEEDED:` and holds the question, placed after the result block.
 
 ## Boundaries
 
 **Will:**
-- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/build-template.sh`.
+- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh` and `scripts/build-template.sh`.
 - Read GitHub before every write; rerun safely after an interruption.
-- Ask the owner who each issue is assigned to, once, and go or no-go once.
+- File every issue unassigned, and ask the owner nothing before filing.
+- Wait for pull requests in the background instead of stopping, and run the same command again when one lands.
 - Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
-- Run `DOCS_DRIFT` once before go or no-go and show its list.
-- Print the result block last, also after a stop; on a wait, only the `DECISION NEEDED:` line follows it.
+- File one issue for each Medium cause, and post GO on a PASS verdict.
+- Run `DOCS_DRIFT` once before posting the record and show its list as information.
+- Print the result block last, also after a stop; on an escalation wait, only the `DECISION NEEDED:` line follows it.
 - Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on.
 
 **Will Not:**
 - Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
-- Type a branch name of the origin repository, or use the identity file anywhere but Wave 0.
+- Type a branch name of the origin repository, or read the identity file anywhere but in `scripts/preflight.sh`.
 - Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
 - Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
 - Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
diff --git a/tests/commands/test_release_testing_command.py b/tests/commands/test_release_testing_command.py
index d6bd4539b..f758ba887 100644
--- a/tests/commands/test_release_testing_command.py
+++ b/tests/commands/test_release_testing_command.py
@@ -12,7 +12,7 @@ ROOT = Path(__file__).resolve().parents[2]
 COMMAND = ROOT / "src/superclaude/commands/release-testing.md"
 SKILL = ROOT / "src/superclaude/skills/sc-release-testing-protocol/SKILL.md"
 
-OPTION_ROWS = ["--commit", "--team", "--coder-repo", "--coder-workflow"]
+OPTION_ROWS = ["--commit", "--coder-repo", "--coder-workflow"]
 FORBIDDEN_OPTIONS = [
     "--repo",
     "--dry-run",
@@ -66,7 +66,7 @@ def test_frontmatter_fields():
     assert "mcp-servers" in fields
     assert "personas" in fields
     assert fields["argument-hint"] == (
-        '"[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"'
+        '"[--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"'
     )
 
 
@@ -75,7 +75,7 @@ def test_no_model_is_set():
     assert not re.search(r"^model:", _text(), re.M)
 
 
-def test_options_table_lists_exactly_the_four_arguments():
+def test_options_table_lists_exactly_the_three_arguments():
     assert _options_first_cells() == OPTION_ROWS
 
 
@@ -88,18 +88,18 @@ def test_no_forbidden_option_is_listed():
 
 
 def test_options_agree_with_the_skill_text():
-    """The skill's opening paragraph names the same four options."""
+    """The skill's opening paragraph names the same three options."""
     skill = SKILL.read_text(encoding="utf-8")
-    # the sentence keeps its old pin and names the two new options after it
-    assert "`--commit <sha>` and `--team <path>`" in skill
-    assert (
-        "`--coder-repo <owner/repo>`" in skill and "`--coder-workflow <file>`" in skill
-    )
-    text = _text()
-    assert "`--commit <sha>`" in text and "`--team <path>`" in text
-    usage = text.split("## Usage", 1)[1].split("```", 2)[1]
+    for option in (
+        "`--commit <sha>`",
+        "`--coder-repo <owner/repo>`",
+        "`--coder-workflow <file>`",
+    ):
+        assert option in skill and option in _text()
+    assert "--team" not in skill and "--team" not in _text()
+    usage = _text().split("## Usage", 1)[1].split("```", 2)[1]
     assert (
-        "[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
+        "[--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
         in usage
     )
 
@@ -114,7 +114,6 @@ def test_stop_rules_come_before_activation():
         "a flag with no value",
         "a repeated flag",
         "a `--commit` that is not 7 to 40 hex digits",
-        "a `--team` whose value starts with a dash",
         "a `--coder-repo` that is not `owner/repo`",
         "a `--coder-repo` that names the public upstream project "
         "(`superclaude-org/superclaude_framework`, in any letter case)",
@@ -195,29 +194,8 @@ def test_boundaries_match_the_skill_will_do_and_will_not_do():
     assert will_not == skill_will_not
 
 
-def test_the_command_names_the_one_question_and_the_resume_rule():
-    text = _text()
-    assert "who each issue is assigned to" in text
-    assert "running the command again resumes an interrupted run" in text
-
-
-def test_the_command_says_each_wait_on_the_owner_ends_with_the_decision_line():
-    outputs = _text().split("## Outputs", 1)[1].split("\n## ", 1)[0]
-    flat = " ".join(outputs.split())
-    assert (
-        "Each time the session waits on the owner (the assignee question, a pull request "
-        "approval, an escalation, the follow-up question, go or no-go) it ends its message "
-        "with a last line that starts exactly `DECISION NEEDED:` and holds the question, "
-        "placed after the result block."
-    ) in flat
-
-
-def test_the_records_bullet_says_the_go_question_comes_with_the_docs_drift_list():
-    text = " ".join(_text().split())
-    assert (
-        "asks the owner for go or no-go in chat (with the read-only list of files changed "
-        "since the docs update), posts it"
-    ) in text
+def test_the_command_names_the_resume_rule():
+    assert "running the command again resumes an interrupted run" in _text()
 
 
 def test_the_related_commands_name_the_read_only_drift_route_of_post_release():
@@ -231,7 +209,10 @@ def test_the_related_commands_name_the_read_only_drift_route_of_post_release():
 def test_the_boundaries_hold_the_drift_will_do_and_the_no_docs_update_will_not():
     will = _bullets(_text(), "**Will:**", "**Will Not:**")
     will_not = _bullets(_text(), "**Will Not:**", "## Activation")
-    assert "Run `DOCS_DRIFT` once before go or no-go and show its list." in will
+    assert (
+        "Run `DOCS_DRIFT` once before posting the record and show its list as information."
+        in will
+    )
     assert "Run a docs update, or print a command for a person to run one." in will_not
 
 
@@ -272,15 +253,15 @@ def test_the_boundaries_carry_the_template_build_and_its_exceptions():
     ) in will
     assert (
         "Resolve `<R>` from `origin` only, and pass the three role values to every script "
-        "except `scripts/build-template.sh`."
+        "except `scripts/preflight.sh` and `scripts/build-template.sh`."
     ) in will
     assert (
         "Start a fourth pass on one candidate, or write to the Coder repo other than the one "
         "dispatch of `scripts/build-template.sh`."
     ) in will_not
     assert (
-        "Type a branch name of the origin repository, or use the identity file anywhere but "
-        "Wave 0."
+        "Type a branch name of the origin repository, or read the identity file anywhere but "
+        "in `scripts/preflight.sh`."
     ) in will_not
 
 
```

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
