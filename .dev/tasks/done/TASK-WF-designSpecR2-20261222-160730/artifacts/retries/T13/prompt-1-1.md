07c78737a0eadd6870a98ee4bdb7e8acf060a2a4
Review one task for spec compliance.

Task brief: ## Task 13: Update the pinned wording in the core-template test

Depends on: Task 12

Edit `tests/cli/test_issue_body_templates.py`, each spot located by its quoted text, each with the stated reason, and delete or loosen no assertion. Change `_COMMON = ["What was tried", "Relevant files and links", "Done when"]` to `["Priority", "What was tried", "Relevant files and links", "Acceptance Criteria"]`, because the Lite templates now carry five headings with Priority first (the exact-equality check on the heading list stays, and the check that each heading has a non-empty line directly under it holds because the Priority placeholder sits directly under its heading). Rename `test_body_file_has_exactly_its_four_headings` to `test_body_file_has_exactly_its_five_headings`; its body stays. In the two assertions `"Priority, the plan and Done when are never N/A"` (the Lite test and the Standard and Full test) use `"Priority, the plan and Acceptance Criteria are never N/A"`. In the Standard test replace the tuple `("## [HUMAN]", "## [AGENT]", "## Done when", "## Pick-up note")` by `("## Priority", "## [HUMAN]", "## [AGENT]", "## Acceptance Criteria", "## Pick-up note")` and add one assertion that `text.index("## Priority") < text.index("## [HUMAN]")`. In the Full guide test replace the comment and the line `assert text.index("## Done when") < 20_000` by `assert text.index("\n## Acceptance Criteria\n") < 20_000`, a whole-line match so that guide text quoting the heading cannot satisfy the check, with the comment renamed to match, and add one assertion that the `## Priority` heading comes before `## 👤 [HUMAN]`. Read the file once more before editing and handle any other assertion that expects the bold Priority line or Priority after the criteria; the level-bullet assertions (`"\n- {level}: "`) stay as they are.

Covers: REQ-1301002

Acceptance criteria:
- T13.AC1: `uv run pytest tests/cli/test_issue_body_templates.py -v` passes in full against the edited templates of Tasks 8 to 11 and the tiers guide of Task 12.
- T13.AC2: `git diff origin/integration -- tests/cli/test_issue_body_templates.py` shows only the lines above, and the number of lines containing `assert` does not drop.
- T13.AC3: `uv run pytest tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py tests/cli/test_ask_format.py` still passes.
Global constraints: ## Constraints

- Preconditions: the owner has answered decisions 1 to 3 (section 10 of `./source.md`): Priority stays at the top and nothing comes before it; decision 3 is yes, so the four extra files are in scope. The coordinator's approval of this plan is the yes to the readings R-1 to R-6 of that section: R-1, Priority is the first heading, above the TL;DR line; R-2, the four create templates move too; R-3, labels are checked and not written; R-4, the files outside the issue's own list for the field work are accepted; R-5, the size gate with a two-part split; R-6, the `## In plain words` section sits right after `## Priority`. If the approval carries a different answer, stop and revise this plan instead of continuing.
- Source of truth is `src/superclaude/`. Never stage anything under `.claude/`. This change edits skill files, so `make sync-dev` copies real files this time; run it as a gate, never edit `.claude/` by hand. `.dev/tasks` is staged by the submit step, not by a task.
- Layout contract (section 3 of `./source.md`): each of the eight bodies (the file `ISSUE-FULL.md` is cut at the line `<!-- issue-template: full -->`) has exactly one whole-line heading `## Acceptance Criteria` and exactly one whole-line heading `## Priority`; `## Priority` is the first level-2 heading of the body, so only the leading guide comment may precede it (no wrapper heading, no TL;DR line, no route section); `## Acceptance Criteria` comes after it and before the closing headings; the first non-empty line after `## Priority` contains `Exactly one of Urgent, High, Medium or Low`; no line starts with `**Priority.**`; the last non-wrapper level-2 headings equal the template's closing set, in order (create templates `Fix approach`, `Test plan`; `ISSUE-HANDOFF.md` `Who it is for`; `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md` `Pick-up note`; wrapper headings containing `[HUMAN]`, `[/HUMAN]`, `[AGENT]` or `[/AGENT]` are ignored); route sections are free between Priority and the closing set; the two bug create templates may also carry `Expected Behavior` as a criteria source. Counts and positions use whole lines, never substring search, because line 1 of each create template is a comment that quotes `## Priority, ## Fix approach and ## Test plan`.
- Scope is the files named in section 1 of `./source.md` and nothing else: the eight templates; `tests/skills/test_issue_template_consistency.py` (new); `tests/skills/test_issue_criteria.py` (new `SHAPES` rows only); `tests/skills/test_issue_protocol.py`; `tests/skills/test_issue_prepare.py`; `tests/commands/test_issue_command.py`; `tests/skills/test_worker_contract.py` (the classification keys of its write-verb audit only, no assertion deleted or loosened; F3); `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`; `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `refs/labels.md` and `refs/prepare.md`; `src/superclaude/skills/sc-issue-protocol/SKILL.md`; `src/superclaude/commands/issue.md`; and the four extra files `tests/cli/test_issue_body_templates.py`, `src/superclaude/core/ISSUE-TIERS.md`, `src/superclaude/cli/sweep/ask_format.py` (one comment line) and `docs/testing/release/G01-routing-help.md`; plus files under this package's `./artifacts/`. Everything from `issue_prepare.py` to `commands/issue.md` and the four extra files lies outside the issue's own allowed-file list by the owner's direction (decisions 2a and 3). `tests/skills/test_worker_contract.py` lies outside it too, and the coordinator's approval of this plan is the yes for it (F3).
- Byte-identical to `origin/integration`: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, `src/superclaude/core/CLAUDE.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, the three worker agent files `src/superclaude/agents/issue-worker-t1.md`, `issue-worker-t2.md` and `issue-worker-t3.md`, `tests/skills/test_issue_worker_agents.py`, and the sentence of `refs/create.md` that starts `At every depth (quick, standard and deep) the worker fills` (pinned by `PLAN_SECTIONS_SENTENCE` in `tests/skills/test_issue_protocol.py` with the comment "it must not change"). No front matter, metadata block or new template field is added (issue 971 owns that). The release-testing templates `sc-release-testing-protocol/templates/parent-body.md` and `test-body.md` are not touched.
- Every template and text edit is located by its quoted whole-line text; line numbers in this plan are hints. If the quoted text is not found exactly once, stop and re-read the file. No existing assertion is deleted or loosened; the only changes to existing tests are the insertion-only edit of expected output lists that Task 17 names (F1) and the pin changes that Tasks 7, 13 and 19 name. All Python commands use `uv run`.
- Red first: the new test is run red before any template edit (Task 3) and is green only after Tasks 5 to 12; between those tasks the template tests that read the moved text fail, and the task bodies say which. Push nothing and open no pull request before every task is done.
- Priority write path rules: the helper `issue_prepare.py` stays standard library only; it never creates a label, a Project field, an issue field or an option; it never writes `Approved`; with `--priority` it writes only the Priority issue field and the Project Priority field; labels are checked and never written or removed; a missing Project, item, field or option is a `not set` line and never stops the run; the helper's budget of 30 GitHub calls and its read-only-by-default safety scan (`check_argv` and `check_mutations` in `tests/skills/test_issue_prepare.py`) stay in force.
- Evidence rule (issue 1591): keep only the summary line and the `FAILED` or `ERROR` lines of a test run as evidence under `./artifacts/`, never a whole verbose log. Run one full test run alone, in the background, and wait on that process or bound the wait; a wait on a marker line must also stop when the test process is gone. If a gate is red, first fix the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts git records as 755). A failure that remains must be shown to fail the same way on a clean copy of `origin/integration` and be named in the notes.
- Size gate: the issue limits the whole diff to 300 changed lines and this scope is expected to exceed it. After Task 3, estimate the remaining diff; if it is likely to exceed 300 lines, stop and report to the coordinator, offering the two-part split (Part A, Tasks 1 to 15, layout and the four extra files; Part B, Tasks 16 to 21, the Priority write path) without assuming it.
Start sha: 07c78737a0eadd6870a98ee4bdb7e8acf060a2a4
Diff against the start snapshot: diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index db053e16a..018f42004 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -18,7 +18,12 @@ _REPO = Path(__file__).resolve().parents[2]
 _CORE = _REPO / "src/superclaude/core"
 _CLAUDE = _CORE / "CLAUDE.md"
 
-_COMMON = ["What was tried", "Relevant files and links", "Done when"]
+_COMMON = [
+    "Priority",
+    "What was tried",
+    "Relevant files and links",
+    "Acceptance Criteria",
+]
 _HEADINGS = {
     "ISSUE-HANDOFF.md": [*_COMMON, "Who it is for"],
     "ISSUE-BACKLOG.md": [*_COMMON, "Pick-up note"],
@@ -37,7 +42,7 @@ def test_body_files_shipped_and_installed_flat(tmp_path):
 
 
 @pytest.mark.parametrize("name", sorted(_HEADINGS))
-def test_body_file_has_exactly_its_four_headings(name):
+def test_body_file_has_exactly_its_five_headings(name):
     lines = (_CORE / name).read_text(encoding="utf-8").splitlines()
     headings = [line for line in lines if line.startswith("#")]
     assert headings == [f"## {title}" for title in _HEADINGS[name]]
@@ -85,7 +90,7 @@ def test_lite_stub_carries_priority_levels_and_the_bridge_phrase(name):
     for level in _PRIORITY_LEVELS:
         assert f"\n- {level}: " in text, level
     assert "N/A: not known: <what was searched>" in text
-    assert "Priority, the plan and Done when are never N/A" in text
+    assert "Priority, the plan and Acceptance Criteria are never N/A" in text
     assert "who needs it" in text
     assert "~/.claude/ISSUE-TIERS.md" in text
 
@@ -123,7 +128,7 @@ def test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file(name):
     for level in _PRIORITY_LEVELS:
         assert f"\n- {level}: " in text, level
     assert "N/A: not known: <what was searched>" in text
-    assert "Priority, the plan and Done when are never N/A" in text
+    assert "Priority, the plan and Acceptance Criteria are never N/A" in text
     assert "who needs it" in text
     assert "~/.claude/ISSUE-TIERS.md" in text
     assert "typed go in chat" in text
@@ -134,8 +139,15 @@ def test_standard_file_has_a_proposal_steps_item_and_a_failing_test_check():
     assert "(a proposal until the owner answers)" in text
     assert "a test that fails without the change" in text
     assert "Complexity" not in text  # Complexity is a GitHub field set from the depth
-    for heading in ("## [HUMAN]", "## [AGENT]", "## Done when", "## Pick-up note"):
+    for heading in (
+        "## Priority",
+        "## [HUMAN]",
+        "## [AGENT]",
+        "## Acceptance Criteria",
+        "## Pick-up note",
+    ):
         assert heading in text, heading
+    assert text.index("## Priority") < text.index("## [HUMAN]")
 
 
 _FULL_BODY_MARKER = "<!-- issue-template: full -->"
@@ -176,8 +188,10 @@ def test_full_file_guide_and_judge_changes():
     )
     assert "Type:" not in metadata and "Suggested label" not in metadata
     assert "Complexity" not in text  # Complexity is a GitHub field set from the depth
-    # "Done when" must sit inside the first 20,000 characters of an unfilled body
-    assert text.index("## Done when") < 20_000
+    # "Acceptance Criteria" must sit inside the first 20,000 characters of an unfilled body
+    # (a whole-line match, so that guide text quoting the heading cannot satisfy it)
+    assert text.index("\n## Acceptance Criteria\n") < 20_000
+    assert text.index("\n## Priority\n") < text.index("\n## 👤 [HUMAN]\n")
 
 
 def test_full_file_gates_do_not_hard_code_one_repository_make_targets():


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the task edits only tests/cli/test_issue_body_templates.py. Dependents of its names: none (no other file imports _COMMON, _HEADINGS or the renamed test function; Grep for the old name test_body_file_has_exactly_its_four_headings under tests and src finds nothing else). Orchestrator run after the edit: tests/cli/test_issue_body_templates.py 28 passed; tests/skills/test_issue_worker_agents.py, tests/commands/test_issue_command.py and tests/cli/test_ask_format.py 231 passed. Lines containing assert: 99 now, 97 on origin/integration; removed lines containing assert: 3 (the two phrase assertions and the 20_000 check, each replaced in place).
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
