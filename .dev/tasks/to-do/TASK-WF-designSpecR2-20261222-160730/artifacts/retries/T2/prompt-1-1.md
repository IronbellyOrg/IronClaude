42cb0176a66a87c9fdd57b3d6adb003f549c4bf6
Review one task for spec compliance.

Task brief: ## Task 2: Add the template-driven test groups

Depends on: Task 1

In `tests/skills/test_issue_template_consistency.py` add the groups that read the real templates, one pytest item per case and never one looping test (section 4 of `./source.md`). T-real: `test_every_template_follows_the_shared_layout[row]`, parametrized over `ROWS` with the file name as id, asserting `layout_problems(path.read_text(encoding="utf-8"), row) == []` (eight items). T-count: `test_rows_cover_exactly_the_eight_templates`, asserting that the set of `ROWS` paths equals the files matching `issue-*-*.md` in the create templates folder plus `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md` in the core folder (the file `issue-summary.md` has one hyphen and is not matched), so that a new create template without a row fails (one item). T-leak: `test_live_templates_never_yield_a_priority_level_as_a_criterion[row]`, parametrized over `ROWS`, calling the reader's `extract_items(body)` on each body (FULL cut with `_cut_body`) and asserting that kept items plus the texts of dropped items are not empty and that none starts with `Urgent:`, `High:`, `Medium:` or `Low:` (eight items). T-base: two items, one create-shaped and one core-wrapper-shaped in-memory body (Priority first, then the route sections, then `## Acceptance Criteria`, then the closing headings), each asserting `layout_problems(body, row) == []` against a matching create row and core row; these bodies are the starting points of the mutation tests of Task 3.

Covers: REQ-1301003

Acceptance criteria:
- T2.AC1: Collection shows 19 items for these groups (8 T-real, 1 T-count, 8 T-leak, 2 T-base), each parametrized case its own item with the template file name as id.
- T2.AC2: On the current files T-count, T-leak and T-base pass and all eight T-real cases fail (the create templates because Priority is not first, the core templates because of the old layout), with messages that name `## Acceptance Criteria`, `## Priority` or the first heading; this is inferred from static reading and the run of Task 3 confirms it.
- T2.AC3: No test in the file writes a file or needs `tmp_path`.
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
Start sha: 42cb0176a66a87c9fdd57b3d6adb003f549c4bf6
Diff against the start snapshot: diff --git a/tests/skills/test_issue_template_consistency.py b/tests/skills/test_issue_template_consistency.py
deleted file mode 100644
index 2d1783e00..000000000
--- a/tests/skills/test_issue_template_consistency.py
+++ /dev/null
@@ -1,257 +0,0 @@
-"""The eight issue-body templates share one layout (issue 1301).
-
-The four `/sc:issue --create` templates and the four general `ISSUE-*.md`
-templates start with one `## Priority` section, hold one `## Acceptance Criteria`
-section and end with their own closing headings. This module checks that layout
-on the real files and on small in-memory bodies, and it reads criteria headings
-through the reader that extracts them (`scripts/issue_criteria.py`), so the
-templates and the reader cannot drift apart.
-
-Counts and positions use whole lines, never substring search: line 1 of each
-create template is a guide comment that quotes `## Priority, ## Fix approach and
-## Test plan`.
-"""
-
-from __future__ import annotations
-
-import importlib.util
-import re
-from dataclasses import dataclass
-from pathlib import Path
-
-ROOT = Path(__file__).resolve().parents[2]
-CREATE_DIR = ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol" / "templates"
-CORE_DIR = ROOT / "src" / "superclaude" / "core"
-READER = (
-    ROOT
-    / "src"
-    / "superclaude"
-    / "skills"
-    / "sc-issue-protocol"
-    / "scripts"
-    / "issue_criteria.py"
-)
-
-CRITERIA = "Acceptance Criteria"
-PRIORITY = "Priority"
-PRIORITY_PHRASE = "Exactly one of Urgent, High, Medium or Low"
-WRAPPER_TOKENS = ("[HUMAN]", "[/HUMAN]", "[AGENT]", "[/AGENT]")
-FULL_BODY_END = "<!-- issue-template: full -->"
-
-_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
-_COMMENT = re.compile(r"<!--.*?-->")
-
-
-def _load_reader():
-    # A module name that differs from the one tests/skills/test_issue_criteria.py uses.
-    spec = importlib.util.spec_from_file_location(
-        "issue_criteria_layout_under_test", READER
-    )
-    module = importlib.util.module_from_spec(spec)
-    spec.loader.exec_module(module)
-    return module
-
-
-ic = _load_reader()
-
-
-@dataclass(frozen=True)
-class Row:
-    """One template: its file, the headings that close it, and extra criteria names."""
-
-    path: Path
-    closing: tuple[str, ...]
-    extra_criteria: tuple[str, ...] = ()
-
-
-_CREATE_CLOSING = ("Fix approach", "Test plan")
-
-ROWS = (
-    Row(CREATE_DIR / "issue-bug-simple.md", _CREATE_CLOSING, ("Expected Behavior",)),
-    Row(CREATE_DIR / "issue-bug-complex.md", _CREATE_CLOSING, ("Expected Behavior",)),
-    Row(CREATE_DIR / "issue-feature-simple.md", _CREATE_CLOSING),
-    Row(CREATE_DIR / "issue-feature-complex.md", _CREATE_CLOSING),
-    Row(CORE_DIR / "ISSUE-HANDOFF.md", ("Who it is for",)),
-    Row(CORE_DIR / "ISSUE-BACKLOG.md", ("Pick-up note",)),
-    Row(CORE_DIR / "ISSUE-STANDARD.md", ("Pick-up note",)),
-    Row(CORE_DIR / "ISSUE-FULL.md", ("Pick-up note",)),
-)
-ROW_IDS = [row.path.name for row in ROWS]
-
-
-def _cut_body(text: str, row: Row) -> str:
-    """ISSUE-FULL.md carries a second part after its body marker; the rest is whole."""
-    if row.path.name != "ISSUE-FULL.md":
-        return text
-    end = text.index(FULL_BODY_END)
-    return text[: end + len(FULL_BODY_END)]
-
-
-def _visible_lines(body: str) -> list[str]:
-    """Body lines with fenced code and HTML comments blanked; <details> stays visible.
-
-    Test-local on purpose: the reader's own visibility rules also hide <details>.
-    """
-    out: list[str] = []
-    fence: str | None = None
-    in_comment = False
-    for line in body.splitlines():
-        if fence is not None:
-            match = _FENCE.match(line)
-            if (
-                match
-                and match.group(1)[0] == fence[0]
-                and len(match.group(1)) >= len(fence)
-            ):
-                fence = None
-            out.append("")
-            continue
-        if in_comment:
-            if "-->" not in line:
-                out.append("")
-                continue
-            in_comment = False
-            line = line.split("-->", 1)[1]
-        match = _FENCE.match(line)
-        if match:
-            fence = match.group(1)
-            out.append("")
-            continue
-        while "<!--" in line:
-            if "-->" in line.split("<!--", 1)[1]:
-                line = _COMMENT.sub("", line, count=1)
-            else:
-                line = line.split("<!--", 1)[0]
-                in_comment = True
-                break
-        out.append(line)
-    return out
-
-
-def layout_problems(text: str, row: Row) -> list[str]:
-    """One message per broken rule of the shared layout; empty when the body follows it."""
-    lines = [line.rstrip() for line in _visible_lines(_cut_body(text, row))]
-    problems: list[str] = []
-
-    criteria_at = [i for i, line in enumerate(lines) if line == f"## {CRITERIA}"]
-    priority_at = [i for i, line in enumerate(lines) if line == f"## {PRIORITY}"]
-    if len(criteria_at) != 1:
-        problems.append(f"## {CRITERIA} appears {len(criteria_at)} times, expected 1")
-
-    # What the reader treats as the start of a criteria section (D-1 of the design).
-    found_sources = set()
-    for line in lines:
-        info = ic._classify(line)
-        if info is not None and ic._starts_section(info[2]):
-            found_sources.add(info[2])
-    expected_sources = {
-        CRITERIA.casefold(),
-        *(n.casefold() for n in row.extra_criteria),
-    }
-    if found_sources != expected_sources:
-        problems.append(
-            f"criteria sources are {sorted(found_sources)}, expected {sorted(expected_sources)}"
-        )
-
-    if len(priority_at) != 1:
-        problems.append(f"## {PRIORITY} appears {len(priority_at)} times, expected 1")
-    if priority_at:
-        value_line = next((ln for ln in lines[priority_at[0] + 1 :] if ln.strip()), "")
-        if PRIORITY_PHRASE not in value_line:
-            problems.append("Priority value line lacks the level phrase")
-    if any(line.startswith("**Priority.**") for line in lines):
-        problems.append("old bold Priority line present")
-
-    headings = [
-        (i, line[3:].strip()) for i, line in enumerate(lines) if line.startswith("## ")
-    ]
-    if not headings or headings[0][1] != PRIORITY:
-        problems.append("Priority is not the first heading")
-    if (
-        len(criteria_at) == 1
-        and len(priority_at) == 1
-        and criteria_at[0] < priority_at[0]
-    ):
-        problems.append("Acceptance Criteria is not after Priority")
-
-    # The criteria heading is left out here, so that a criteria section sitting inside or
-    # after the closing run is reported by its own message below and not only as a
-    # wrong tail.
-    shared = [
-        (i, name)
-        for i, name in headings
-        if name != CRITERIA and not any(t in name for t in WRAPPER_TOKENS)
-    ]
-    tail = shared[-len(row.closing) :]
-    found_tail = [name for _, name in tail]
-    if found_tail != list(row.closing):
-        problems.append(
-            f"headings at the end are {found_tail}, expected {list(row.closing)}"
-        )
-    elif len(criteria_at) == 1 and criteria_at[0] > tail[0][0]:
-        problems.append("Acceptance Criteria is not before the closing headings")
-    return problems
-
-
-# In-memory bodies that follow the layout; the starting points of the mutation tests.
-_CREATE_BODY = (
-    "<!-- guide: ## Priority, ## Fix approach and ## Test plan stay -->\n"
-    "\n"
-    "## Priority\n"
-    "\n"
-    "<Exactly one of Urgent, High, Medium or Low, then a colon and a reason. Never blank.>\n"
-    "\n"
-    "## Feature Summary\n"
-    "\n"
-    "One sentence.\n"
-    "\n"
-    "## Acceptance Criteria\n"
-    "\n"
-    "- it works\n"
-    "\n"
-    "## Fix approach\n"
-    "\n"
-    "Do it.\n"
-    "\n"
-    "## Test plan\n"
-    "\n"
-    "Run it.\n"
-    "\n"
-    "<!-- sc:issue:create template=issue-feature-simple -->\n"
-)
-_CREATE_ROW = Row(CREATE_DIR / "issue-feature-simple.md", _CREATE_CLOSING)
-
-_CORE_BODY = (
-    "<!-- guide: Priority, the plan and Acceptance Criteria are never N/A -->\n"
-    "\n"
-    "## Priority\n"
-    "\n"
-    "<REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a reason:>\n"
-    "- Urgent: data loss\n"
-    "- High: a gate fails\n"
-    "\n"
-    "## [HUMAN]\n"
-    "\n"
-    "**TL;DR.** One sentence.\n"
-    "\n"
-    "## [/HUMAN]\n"
-    "\n"
-    "## [AGENT]\n"
-    "\n"
-    "## What was tried\n"
-    "\n"
-    "Nothing.\n"
-    "\n"
-    "## Acceptance Criteria\n"
-    "\n"
-    "- [ ] it works\n"
-    "\n"
-    "## Pick-up note\n"
-    "\n"
-    "Start here.\n"
-    "\n"
-    "## [/AGENT]\n"
-    "\n"
-    "<!-- issue-template: standard -->\n"
-)
-_CORE_ROW = Row(CORE_DIR / "ISSUE-STANDARD.md", ("Pick-up note",))


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the task only adds test functions to the file created by Task 1; no existing symbol changed and no dependent outside the touched set needs an update. Run of the file after the edit (orchestrator): 19 tests collected; 8 failed (the eight follows_the_shared_layout cases), 11 passed.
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
