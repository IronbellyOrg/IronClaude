b6a9fdb5b88c63373219893d63f5677718abb561
Review one task for spec compliance.

Task brief: ## Task 3: Add mutation tests and the contract-text test, and record the red run

Depends on: Task 2

In `tests/skills/test_issue_template_consistency.py` add T-mut, eight items, each applying one defect to a T-base body that was first checked to return an empty list, and asserting that the named message is in the returned list (not that the list equals it): rename `## Acceptance Criteria` to `## Done when` (the criteria-sources message; the count message also fires); place a route heading above `## Priority` (the `Priority is not the first heading` message); add an extra `##` heading after the closing set (the `headings at the end` message); add an old bold `**Priority.**` line (the bold-line message); put `Expected Behavior` on a feature row (the criteria-sources message); use the wrong case `## Acceptance criteria` (the count message, the uniform-wrong-name control); use `### Priority` instead of `## Priority` (the Priority count message); keep a shared heading only inside an HTML comment (the count message of that heading). Add T6 (one item), `test_tiers_doc_names_the_contract_strings`: `src/superclaude/core/ISSUE-TIERS.md` must contain the heading line `## Shared layout of issue bodies`, and the text from that heading to the end of the file must contain the code span form of every name in `{Acceptance Criteria, Priority}` plus every row's closing set (six names: `Acceptance Criteria`, `Priority`, `Fix approach`, `Test plan`, `Who it is for`, `Pick-up note`), the list derived from `ROWS` and not from a second hand-written list. Then run the file alone (`uv run pytest tests/skills/test_issue_template_consistency.py -q`) before any template edit and save only its summary line and its `FAILED` lines to `./artifacts/t3-red-run.txt`. Outside the 28 items (F2), a short in-memory check, a plain script run once and not a test item, shows the three messages that none of the eight mutations produces: `Priority value line lacks the level phrase`, `Acceptance Criteria is not before the closing headings` and `Acceptance Criteria is not after Priority` (for the last one, a body whose `## Acceptance Criteria` sits above `## Priority`); its result is written as one line to `./artifacts/t3-red-run.txt`.

Covers: REQ-1301003

Acceptance criteria:
- T3.AC1: The test file holds 28 items in six groups (T-real 8, T-count 1, T-leak 8, T-base 2, T-mut 8, T6 1), and automated tests compare the template layouts and fail on the current inconsistent layout before the fix.
- T3.AC2: `./artifacts/t3-red-run.txt` records exit status 1, 28 items collected, exactly 9 failed (all eight T-real cases and T6) and 19 passed, and names the nine failing ids. If the count or the failing set differs, stop before editing any template and re-read the test and section 4 of `./source.md`; if the plan's test list changes, re-derive and write down the new count and failing ids before the first run.
- T3.AC3: `./artifacts/t3-red-run.txt` holds only the summary line, the `FAILED` lines, the exit-status line, the in-memory check line and the size line, never the full output.
- T3.AC4: The size estimate of the Constraints is made and recorded in one line at the end of `./artifacts/t3-red-run.txt`: `git diff --shortstat origin/integration` plus the line count of the new test file, and the expected total for the remaining edits (26 template edits, the helper change, the tests and the text files).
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
Start sha: b6a9fdb5b88c63373219893d63f5677718abb561
Diff against the start snapshot: diff --git a/tests/skills/test_issue_template_consistency.py b/tests/skills/test_issue_template_consistency.py
index 8cc1584f2..1a95206a8 100644
--- a/tests/skills/test_issue_template_consistency.py
+++ b/tests/skills/test_issue_template_consistency.py
@@ -297,3 +297,71 @@ def test_create_shaped_body_follows_the_layout():
 
 def test_core_wrapper_shaped_body_follows_the_layout():
     assert layout_problems(_CORE_BODY, _CORE_ROW) == []
+
+
+# One defect applied to the good create-shaped body, and the message it must produce.
+MUTATIONS = {
+    "criteria-renamed-done-when": (
+        _CREATE_BODY.replace("## Acceptance Criteria", "## Done when"),
+        "criteria sources are",
+    ),
+    "route-heading-above-priority": (
+        _CREATE_BODY.replace(
+            "\n## Priority\n", "\n## Related Issues\n\nNone\n\n## Priority\n", 1
+        ),
+        "Priority is not the first heading",
+    ),
+    "extra-heading-after-the-closing-set": (
+        _CREATE_BODY + "\n## Extra\n\ntext\n",
+        "headings at the end are",
+    ),
+    "old-bold-priority-line": (
+        _CREATE_BODY.replace(
+            "## Feature Summary", "**Priority.** High: x\n\n## Feature Summary"
+        ),
+        "old bold Priority line present",
+    ),
+    "expected-behavior-on-a-feature-row": (
+        _CREATE_BODY.replace(
+            "## Fix approach", "## Expected Behavior\n\nIt works.\n\n## Fix approach"
+        ),
+        "criteria sources are",
+    ),
+    "wrong-case-criteria-heading": (
+        _CREATE_BODY.replace("## Acceptance Criteria", "## Acceptance criteria"),
+        "## Acceptance Criteria appears 0 times",
+    ),
+    "level-3-priority-heading": (
+        _CREATE_BODY.replace("\n## Priority\n", "\n### Priority\n", 1),
+        "## Priority appears 0 times",
+    ),
+    "criteria-heading-only-in-a-comment": (
+        _CREATE_BODY.replace(
+            "## Acceptance Criteria", "<!-- ## Acceptance Criteria -->"
+        ),
+        "## Acceptance Criteria appears 0 times",
+    ),
+}
+
+
+@pytest.mark.parametrize("name", sorted(MUTATIONS))
+def test_a_broken_layout_is_reported(name):
+    assert layout_problems(_CREATE_BODY, _CREATE_ROW) == [], (
+        "the base body must be good"
+    )
+    body, message = MUTATIONS[name]
+    problems = layout_problems(body, _CREATE_ROW)
+    assert any(p.startswith(message) for p in problems), problems
+
+
+TIERS_DOC = CORE_DIR / "ISSUE-TIERS.md"
+TIERS_HEADING = "## Shared layout of issue bodies"
+
+
+def test_tiers_doc_names_the_contract_strings():
+    lines = TIERS_DOC.read_text(encoding="utf-8").splitlines()
+    assert TIERS_HEADING in lines, f"{TIERS_DOC.name} has no {TIERS_HEADING!r} section"
+    section = "\n".join(lines[lines.index(TIERS_HEADING) :])
+    names = {CRITERIA, PRIORITY}.union(*(row.closing for row in ROWS))
+    missing = sorted(n for n in names if f"`## {n}`" not in section)
+    assert missing == [], f"the section does not name {missing} as code spans"
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t3-red-run.txt b/.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t3-red-run.txt
new file mode 100644
index 000000000..63afda390
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t3-red-run.txt
@@ -0,0 +1,13 @@
+exit status: 1; items collected: 28 (9 failed + 19 passed)
+FAILED tests/skills/test_issue_template_consistency.py::test_every_template_follows_the_shared_layout[issue-bug-simple.md]
+FAILED tests/skills/test_issue_template_consistency.py::test_every_template_follows_the_shared_layout[issue-bug-complex.md]
+FAILED tests/skills/test_issue_template_consistency.py::test_every_template_follows_the_shared_layout[issue-feature-simple.md]
+FAILED tests/skills/test_issue_template_consistency.py::test_every_template_follows_the_shared_layout[issue-feature-complex.md]
+FAILED tests/skills/test_issue_template_consistency.py::test_every_template_follows_the_shared_layout[ISSUE-HANDOFF.md]
+FAILED tests/skills/test_issue_template_consistency.py::test_every_template_follows_the_shared_layout[ISSUE-BACKLOG.md]
+FAILED tests/skills/test_issue_template_consistency.py::test_every_template_follows_the_shared_layout[ISSUE-STANDARD.md]
+FAILED tests/skills/test_issue_template_consistency.py::test_every_template_follows_the_shared_layout[ISSUE-FULL.md]
+FAILED tests/skills/test_issue_template_consistency.py::test_tiers_doc_names_the_contract_strings
+=================== 9 failed, 19 passed, 1 warning in 0.15s ====================
+in-memory check (three messages outside the 28 items): produced: Priority value line lacks the level phrase; produced: Acceptance Criteria is not before the closing headings; produced: Acceptance Criteria is not after Priority
+size estimate: git diff --shortstat origin/integration shows no tracked change yet; new test file 367 lines; expected for the remaining edits about 900 more changed lines (26 template edits about 110, tiers section about 12, pin tests about 90, SHAPES rows about 80, helper about 160, helper tests about 250, text files about 120), so the total is far above the 300-line limit and the coordinator's two-part split applies (tasks 1 to 15, then 16 to 21)


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the task adds test functions to the new test file and one evidence file; no existing symbol changed. The recorded red run is .dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t3-red-run.txt (in the touched set). The orchestrator's own run of the file: 9 failed, 19 passed.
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
