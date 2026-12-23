90819fc9ebf623f0bc1511e398ab45ed7e9c7389
Review one task for spec compliance.

Task brief: ## Task 7: Update the create-template pins, the position sentence and the file table

Depends on: Task 5, Task 6

Edit `tests/skills/test_issue_protocol.py`, each spot located by its quoted text, with no assertion deleted or loosened. Before editing, search `tests/` for `## Priority`, `Fix approach`, `PLAN_SECTIONS` and `plan_block` and list every test that reads a create template by heading order; the spots known from reading are these. Replace the comment above `PLAN_SECTIONS` (lines 44 and 45, "the last three headings of every issue-body template") by a comment that says `## Priority` is the first heading and `## Fix approach` and `## Test plan` are the last two; keep `PLAN_SECTIONS = ["Priority", "Fix approach", "Test plan"]` for the per-section checks and add `_TAIL_SECTIONS = ["Fix approach", "Test plan"]`; change `BUG_SIMPLE`, `BUG_COMPLEX`, `FEATURE_SIMPLE` and `FEATURE_COMPLEX` so that each is `["Priority"] + <its body list> + _TAIL_SECTIONS` (the `ISSUE_TEMPLATES` dictionary and `test_issue_template_headings_in_order` stay as they are). In `plan_section_problems` keep the per-name count and body checks, and replace the final check on the last three headings by two checks with the messages `Priority is not the first heading` (when `headings(text)[0] != "Priority"`) and `the plan sections are not the last two headings, in order` (when `headings(text)[-2:] != _TAIL_SECTIONS`); update its docstring. In `test_plan_section_check_fails_when_a_body_is_emptied` the slice `lines.index("## Priority") + 1 : lines.index("## Fix approach")` must now stop at the next `## ` line after `## Priority` and keep the expected result `["## Priority has an empty body"]`. Change `plan_block` to start at `## Fix approach` (still ending at the closing marker line) and add `priority_block(text)`, the lines from `## Priority` up to the next line that starts with `## `, with one new test `test_priority_block_is_identical_across_all_four_create_templates` asserting that the four blocks are equal. Leave `PLAN_SECTIONS_SENTENCE`, `PLAN_SECTIONS_RULE` and the tests that carry them unchanged. Then edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`: reword only the sentence at line 86 (`The three sections ... are the last three headings of every issue-body template, in that order, so an issue arrives with a proposed approach ...`) so that it says `## Priority` is the first heading and `## Fix approach` and `## Test plan` are the last two headings of every issue-body template, keeping the rest of that sentence; leave the sentence that starts `At every depth (quick, standard and deep) the worker fills` byte-identical. Then edit the four rows of `src/superclaude/skills/sc-issue-protocol/SKILL.md` that describe the create templates (the lines that end `ends with the required Priority, Fix approach and Test plan sections`) to say `starts with the required Priority section and ends with the required Fix approach and Test plan sections`.

Covers: REQ-1301002

Acceptance criteria:
- T7.AC1: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py` passes in full against the edited create templates, including the ordered-heading, plan-section, plan-block and the new priority-block tests, and the test count does not drop.
- T7.AC2: `git diff origin/integration -- tests/skills/test_issue_protocol.py` shows no removed `assert` line except those replaced one for one by the checks above, and the sentence pinned by `PLAN_SECTIONS_SENTENCE` is still found exactly once in `refs/create.md` and in each worker agent file.
- T7.AC3: `git diff origin/integration -- src/superclaude/agents tests/skills/test_issue_worker_agents.py` is empty.
- T7.AC4: The edits of `refs/create.md` and `SKILL.md` are limited to the sentence and the four rows above (`git diff origin/integration` for each file).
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
Start sha: 90819fc9ebf623f0bc1511e398ab45ed7e9c7389
Diff against the start snapshot: diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index f659bb158..0a9647714 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -41,9 +41,11 @@ JUDGES = [ROOT / "src/superclaude/agents/issue-judge-t2.md"]
 SPAWN_RULE = "never pass the `model` parameter"
 ALLOWED_TOOLS = "Read, Glob, Grep, Write, Edit, Bash, Task, Skill, AskUserQuestion"
 
-# The three required plan sections (issue 651): the last three headings of every
-# issue-body template, in this order, before the closing marker line.
+# The three required plan sections (issue 651): `## Priority` is the first heading of
+# every issue-body template (issue 1301), and `## Fix approach` and `## Test plan` are
+# the last two, in this order, before the closing marker line.
 PLAN_SECTIONS = ["Priority", "Fix approach", "Test plan"]
+_TAIL_SECTIONS = ["Fix approach", "Test plan"]
 
 _BUG_SIMPLE_BODY = [
     "Bug Summary",
@@ -58,9 +60,10 @@ _BUG_SIMPLE_BODY = [
     "Root Cause (from /sc:analyze)",
     "Related Issues",
 ]
-BUG_SIMPLE = _BUG_SIMPLE_BODY + PLAN_SECTIONS
+BUG_SIMPLE = ["Priority"] + _BUG_SIMPLE_BODY + _TAIL_SECTIONS
 BUG_COMPLEX = (
-    _BUG_SIMPLE_BODY
+    ["Priority"]
+    + _BUG_SIMPLE_BODY
     + [
         "Frequency",
         "User Impact",
@@ -70,7 +73,7 @@ BUG_COMPLEX = (
         "Attempted Solutions",
         "Proposed Solution",
     ]
-    + PLAN_SECTIONS
+    + _TAIL_SECTIONS
 )
 _FEATURE_SIMPLE_BODY = [
     "Feature Summary",
@@ -82,9 +85,10 @@ _FEATURE_SIMPLE_BODY = [
     "Components Affected (from `/sc:analyze`)",
     "Related Issues/PRs",
 ]
-FEATURE_SIMPLE = _FEATURE_SIMPLE_BODY + PLAN_SECTIONS
+FEATURE_SIMPLE = ["Priority"] + _FEATURE_SIMPLE_BODY + _TAIL_SECTIONS
 FEATURE_COMPLEX = (
-    _FEATURE_SIMPLE_BODY
+    ["Priority"]
+    + _FEATURE_SIMPLE_BODY
     + [
         "Success Metrics",
         "Architecture Impact",
@@ -95,7 +99,7 @@ FEATURE_COMPLEX = (
         "Risks & Mitigation",
         "Effort Estimate (hours) and Complexity",
     ]
-    + PLAN_SECTIONS
+    + _TAIL_SECTIONS
 )
 ISSUE_TEMPLATES = {
     "issue-bug-simple": BUG_SIMPLE,
@@ -881,8 +885,9 @@ def plan_section_problems(text: str) -> list[str]:
     """Return one message per problem with the three required plan sections.
 
     Each of ``## Priority``, ``## Fix approach`` and ``## Test plan`` must appear
-    exactly once with a non-empty body that does not say "Not known yet", and the
-    three must be the last three headings, in that order (issue 651).
+    exactly once with a non-empty body that does not say "Not known yet";
+    ``## Priority`` must be the first heading (issue 1301) and ``## Fix approach``
+    and ``## Test plan`` the last two, in that order (issue 651).
     """
     lines = text.splitlines()
     problems = []
@@ -906,8 +911,11 @@ def plan_section_problems(text: str) -> list[str]:
             problems.append(f"{heading} has an empty body")
         elif "Not known yet" in body:
             problems.append(f'{heading} says "Not known yet"')
-    if headings(text)[-len(PLAN_SECTIONS) :] != PLAN_SECTIONS:
-        problems.append("the plan sections are not the last three headings, in order")
+    found = headings(text)
+    if found[:1] != ["Priority"]:
+        problems.append("Priority is not the first heading")
+    if found[-len(_TAIL_SECTIONS) :] != _TAIL_SECTIONS:
+        problems.append("the plan sections are not the last two headings, in order")
     return problems
 
 
@@ -934,7 +942,9 @@ def test_plan_section_check_fails_when_a_heading_is_removed(stem, tmp_path):
 @pytest.mark.parametrize("stem", sorted(ISSUE_TEMPLATES))
 def test_plan_section_check_fails_when_a_body_is_emptied(stem, tmp_path):
     lines = _text(TEMPLATES / f"{stem}.md").splitlines()
-    lines[lines.index("## Priority") + 1 : lines.index("## Fix approach")] = [""]
+    start = lines.index("## Priority") + 1
+    end = next(i for i in range(start, len(lines)) if lines[i].startswith("## "))
+    lines[start:end] = [""]
     problems = plan_section_problems(_mutated_template(stem, tmp_path, lines))
     assert problems == ["## Priority has an empty body"]
 
@@ -969,15 +979,23 @@ _BUG_ONLY_LINE_STARTS = ("Commands, in order:", "- Tests to add or change:")
 
 
 def plan_block(text: str) -> list[str]:
-    """The lines from ``## Priority`` up to the closing marker line."""
+    """The lines from ``## Fix approach`` up to the closing marker line."""
     lines = text.splitlines()
-    start = lines.index("## Priority")
+    start = lines.index("## Fix approach")
     end = next(
         i for i, line in enumerate(lines) if line.startswith("<!-- sc:issue:create")
     )
     return lines[start:end]
 
 
+def priority_block(text: str) -> list[str]:
+    """The lines from ``## Priority`` up to the next ``## `` heading."""
+    lines = text.splitlines()
+    start = lines.index("## Priority")
+    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("## "))
+    return lines[start:end]
+
+
 def _shared_plan_lines(block: list[str]) -> list[str]:
     return [line for line in block if not line.startswith(_BUG_ONLY_LINE_STARTS)]
 
@@ -990,6 +1008,13 @@ def test_plan_block_is_identical_in_each_pair_and_across_all_four():
     assert len(set(shared.values())) == 1
 
 
+def test_priority_block_is_identical_across_all_four_create_templates():
+    blocks = {
+        s: tuple(priority_block(_text(TEMPLATES / f"{s}.md"))) for s in ISSUE_TEMPLATES
+    }
+    assert len(set(blocks.values())) == 1, blocks
+
+
 def test_plan_block_check_fails_when_one_template_drifts():
     bug = plan_block(_text(TEMPLATES / "issue-bug-simple.md"))
     drifted = [
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/create.md b/src/superclaude/skills/sc-issue-protocol/refs/create.md
index 1df31277a..7cdd026c1 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/create.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/create.md
@@ -91,7 +91,7 @@ At the end of Wave 4, before Wave 5 step 0, the orchestrator writes one `<D>/spl
 
 ### Required plan sections (Priority, Fix approach, Test plan)
 
-The three sections `## Priority`, `## Fix approach` and `## Test plan` are the last three headings of every issue-body template, in that order, so an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and where a claim starts is decided by the start rule of the routing guide (`~/.claude/HOW-WE-WORK.md`).
+`## Priority` is the first heading and `## Fix approach` and `## Test plan` are the last two headings of every issue-body template, in that order, so an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and where a claim starts is decided by the start rule of the routing guide (`~/.claude/HOW-WE-WORK.md`).
 
 At every depth (quick, standard and deep) the worker fills `## Priority`, `## Fix approach` and `## Test plan` from its `/sc:analyze` pass; "Not known yet" is not allowed in these three sections; where the pass leaves a gap, the worker states its assumption in the section and lists it in `draft-notes.md`; every other section keeps the "Not known yet" rule.
 
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 6139a7225..48781224a 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -54,10 +54,10 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `templates/launch-prompt.md` | `launch-prompt.md` (claim, not for `--pipeline none`): four blocks that `scripts/orca_worktree.py prompt` assembles |
 | `templates/description.md` | `description.md` (create) |
 | `templates/flags-decision.md` | `flags.md`, `flags-user.md`, `flags-t1.md` (create) |
-| `templates/issue-feature-simple.md` | `issue-body.md` (create, feature, quick or standard; ends with the required Priority, Fix approach and Test plan sections) |
-| `templates/issue-feature-complex.md` | `issue-body.md` (create, feature, deep; ends with the required Priority, Fix approach and Test plan sections) |
-| `templates/issue-bug-simple.md` | `issue-body.md` (create, bug, quick or standard; ends with the required Priority, Fix approach and Test plan sections) |
-| `templates/issue-bug-complex.md` | `issue-body.md` (create, bug, deep; ends with the required Priority, Fix approach and Test plan sections) |
+| `templates/issue-feature-simple.md` | `issue-body.md` (create, feature, quick or standard; starts with the required Priority section and ends with the required Fix approach and Test plan sections) |
+| `templates/issue-feature-complex.md` | `issue-body.md` (create, feature, deep; starts with the required Priority section and ends with the required Fix approach and Test plan sections) |
+| `templates/issue-bug-simple.md` | `issue-body.md` (create, bug, quick or standard; starts with the required Priority section and ends with the required Fix approach and Test plan sections) |
+| `templates/issue-bug-complex.md` | `issue-body.md` (create, bug, deep; starts with the required Priority section and ends with the required Fix approach and Test plan sections) |
 | `templates/draft-notes.md` | `draft-notes.md` (create) |
 | `templates/create-review-comment.md` | `create-review.md` (create, posted when needed) |
 | `templates/related-issues.md` | each judge's reply `related-<g>.md` and the joined `related-issues.md` (create, Wave 1b: one ruling for every flagged issue) |


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): dependents of the edited pins and sentences: tests/skills/test_issue_worker_agents.py and the three worker agent files pin the sentence `At every depth (quick, standard and deep) the worker fills ...` (found exactly once in refs/create.md, unchanged); tests/skills/test_worker_contract.py audits write-verb lines of SKILL.md and refs/create.md (the edited lines hold no write verb). Grep of src/superclaude and tests for `last three headings` / `ends with the required Priority` found only the lines this task edits. Orchestrator run of tests/skills/test_issue_protocol.py, test_issue_worker_agents.py, tests/commands/test_issue_command.py, tests/skills/test_worker_contract.py, tests/skills/test_issue_criteria.py and tests/skills/test_issue_template_consistency.py after the edits: 5 failed, 2312 passed; the 5 failures are the four core-template cases and the tiers-guide test of the new consistency file, which later tasks fix. `git diff origin/integration -- src/superclaude/agents tests/skills/test_issue_worker_agents.py` is empty. Count of lines containing `assert` in tests/skills/test_issue_protocol.py: 521 now, 520 on origin/integration.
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
