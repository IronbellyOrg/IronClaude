de6dcd5cf5c1feaf47441418100ba8a4c0cc34db
Review one task for spec compliance.

Task brief: ## Task 2: Create `route_floor.py` with the step parser

Create `src/superclaude/cli/issue_pipeline/route_floor.py` (new, package code; requirements FR-01, FR-04, FR-05, `./source.md` section 4.1). It holds frozen dataclasses `Step(number, command, span)`, `ParsedSteps(steps, problems)`, `SummaryFacts(type, complexity)`, `FloorResult(floor, reason, steps, next_steps_sha256)` and the function `parse_steps(next_steps_text) -> ParsedSteps`. Import nothing from the GitHub code in `issue_watch`.

Grammar to implement:

- A line is step-shaped when it matches `^[0-9]+[a-z]?\. `. A parsed step has the form `N. ` followed by a backtick code span at the start; only that first span is judged and the text after it (a parenthetical with `;` in it, for example) is ignored.
- Lines that are not step-shaped (`- Input:`, `Route floor:`, `Plan boundary:`, `Stage:`, `Level:`, the first `/model` line) are never judged.
- The closed problem words are `no-steps` (no step-shaped line), `unparsed-step` (step-shaped with no code span, or a number with a letter such as `3a.`), `duplicate-step-number`, and `shell-step`.
- A span is valid when it is a slash command (`/sc:<name> ...` or `/task ...`), judged by its first token only so quoted arguments may hold any character, or when it is the criteria append. Every other span is `shell-step`. Every slash command other than the build set (see Task 3) is a valid step, for example `/sc:research`, `/sc:analyze`, `/sc:spec-panel`.
- The criteria append must fully match `uv run --no-project python <script> append --criteria .dev/issues/<N>/criteria.md --to <to>`. `<script>` is one of the two script paths named in line 16 of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (read that line and copy the two paths). `<N>` is a number or the literal placeholder `<N>`. `<to>` may be single-quoted and is one of: `.dev/issues/<N>/design-spec.md`; `.dev/brainstorms/<dir>/design-spec.md` with `<dir>` made of letters, digits, `.`, `_` and `-` and neither `.` nor `..`; or the literal placeholder `<brainstorm dir>/design-spec.md`, which contains a space and which the default rows of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` (lines 12-13) write. Match that placeholder as a unit before any whitespace split.

Acceptance criteria:
- `parse_steps` on the rendered Feature complex row (steps joined with newlines from the row at `refs/chains.md:13`) returns five steps and no problems; the same for the Feature medium row at `:12`.
- `parse_steps` returns no problems for every other default row of the default-chains table of `refs/chains.md` (the table that holds the rows at lines 12-13; read it in the test and split each row on `<br>`).
- A `3a.` line gives `unparsed-step`; two lines numbered `2.` give `duplicate-step-number`; a span that chains a second command with `;` outside a slash command gives `shell-step`; an input with no step-shaped line gives `no-steps`.
- The module reads no file and calls no network or subprocess function (it is a pure function of text).

AC ids (source order):
T2.AC1: `parse_steps` on the rendered Feature complex row (steps joined with newlines from the row at `refs/chains.md:13`) returns five steps and no problems; the same for the Feature medium row at `:12`.
T2.AC2: `parse_steps` returns no problems for every other default row of the default-chains table of `refs/chains.md` (the table that holds the rows at lines 12-13; read it in the test and split each row on `<br>`).
T2.AC3: A `3a.` line gives `unparsed-step`; two lines numbered `2.` give `duplicate-step-number`; a span that chains a second command with `;` outside a slash command gives `shell-step`; an input with no step-shaped line gives `no-steps`.
T2.AC4: The module reads no file and calls no network or subprocess function (it is a pure function of text).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: de6dcd5cf5c1feaf47441418100ba8a4c0cc34db
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/route_floor.py b/src/superclaude/cli/issue_pipeline/route_floor.py
new file mode 100644
index 000000000..f57cc248f
--- /dev/null
+++ b/src/superclaude/cli/issue_pipeline/route_floor.py
@@ -0,0 +1,146 @@
+"""The route floor: pure rules that judge the steps of ``next-steps.md``.
+
+The step parser, the summary reader, the floor rule and the design carry are
+pure functions of text: this module reads no file and makes no network, GitHub or
+subprocess call. ``cli.py`` (``route-floor check``, ``handoff-create``) and the
+``launch`` script of the sc-issue-protocol skill read the files and pass the text in.
+It imports nothing from ``superclaude.cli.issue_watch`` (the GitHub code), so the check
+stays offline.
+
+Step grammar. A line is step-shaped when it matches ``^[0-9]+[a-z]?\\. ``. A parsed
+step is ``N. `` followed by a backtick code span at the start of the rest of the line;
+only that first span is judged, so text after it (a parenthetical with ``;`` in it, for
+example) is ignored. Lines that are not step-shaped (``- Input:``, ``Route floor:``,
+``Plan boundary:``, ``Stage:``, ``Level:``, the first ``/model`` line) are never judged.
+"""
+
+from __future__ import annotations
+
+import re
+from dataclasses import dataclass
+
+# The closed parse problems.
+NO_STEPS = "no-steps"
+UNPARSED_STEP = "unparsed-step"
+DUPLICATE_STEP_NUMBER = "duplicate-step-number"
+SHELL_STEP = "shell-step"
+
+# The command word of the criteria append step (it is not a slash command).
+APPEND = "append"
+
+# The two script paths that templates/launch-prompt.md (line 16) allows an agent to run.
+_APPEND_SCRIPTS = (
+    "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
+    ".claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
+)
+
+_NUMBER = r"(?:[0-9]+|<N>)"
+# The three shapes of a design file (for the append ``--to`` and the design ``--output``).
+# ``<dir>`` is made of letters, digits, ``.``, ``_`` and ``-`` and is neither ``.`` nor ``..``.
+# The placeholder contains a space, so it is matched as a unit and never split on whitespace.
+_DESIGN_FILE = (
+    rf"\.dev/issues/{_NUMBER}/design-spec\.md"
+    r"|\.dev/brainstorms/(?!\.{1,2}/)[A-Za-z0-9._-]+/design-spec\.md"
+    r"|<brainstorm dir>/design-spec\.md"
+)
+
+_APPEND_RE = re.compile(
+    r"uv run --no-project python (?:"
+    + "|".join(re.escape(s) for s in _APPEND_SCRIPTS)
+    + r") append --criteria \.dev/issues/"
+    + _NUMBER
+    + r"/criteria\.md --to (?:'(?P<quoted>"
+    + _DESIGN_FILE
+    + r")'|(?P<plain>"
+    + _DESIGN_FILE
+    + r"))"
+)
+
+_STEP_SHAPED = re.compile(r"^([0-9]+)([a-z]?)\. ")
+_SPAN = re.compile(r"`([^`]+)`")
+_SLASH_COMMAND = re.compile(r"/sc:[a-z][a-z0-9-]*")
+
+
+@dataclass(frozen=True)
+class Step:
+    """One parsed step: its number, its command word and the code span it was read from."""
+
+    number: int
+    command: str
+    span: str
+
+
+@dataclass(frozen=True)
+class ParsedSteps:
+    """The steps in file order and the closed parse problems found (no duplicates)."""
+
+    steps: tuple[Step, ...]
+    problems: tuple[str, ...]
+
+
+@dataclass(frozen=True)
+class SummaryFacts:
+    """Type and complexity read from ``issue-summary.md``; ``None`` when unreadable."""
+
+    type: str | None
+    complexity: str | None
+
+
+@dataclass(frozen=True)
+class FloorResult:
+    """The decision: ``floor`` is held, violated or not-applicable; ``reason`` is a closed word."""
+
+    floor: str
+    reason: str | None
+    steps: tuple[str, ...]
+    next_steps_sha256: str
+    problems: tuple[str, ...] = ()
+
+
+def _command_of(span: str) -> str | None:
+    """The command word of a span, or ``None`` when the span is a shell step."""
+    if _APPEND_RE.fullmatch(span):
+        return APPEND
+    first = span.split(None, 1)[0] if span.strip() else ""
+    if first == "/task" or _SLASH_COMMAND.fullmatch(first):
+        return first
+    return None
+
+
+def parse_steps(next_steps_text: str) -> ParsedSteps:
+    """Parse the step lines of ``next-steps.md`` (a pure function of text)."""
+    steps: list[Step] = []
+    problems: list[str] = []
+    seen: set[int] = set()
+    shaped = 0
+
+    def problem(word: str) -> None:
+        if word not in problems:
+            problems.append(word)
+
+    for raw in next_steps_text.split("\n"):
+        line = raw.rstrip("\r")
+        shaped_match = _STEP_SHAPED.match(line)
+        if not shaped_match:
+            continue
+        shaped += 1
+        if shaped_match.group(2):  # a label such as ``3a.``
+            problem(UNPARSED_STEP)
+            continue
+        number = int(shaped_match.group(1))
+        if number in seen:
+            problem(DUPLICATE_STEP_NUMBER)
+        seen.add(number)
+        span_match = _SPAN.match(line, shaped_match.end())
+        if not span_match:
+            problem(UNPARSED_STEP)
+            continue
+        span = span_match.group(1).strip()
+        command = _command_of(span)
+        if command is None:
+            problem(SHELL_STEP)
+            continue
+        steps.append(Step(number, command, span))
+    if shaped == 0:
+        problem(NO_STEPS)
+    return ParsedSteps(tuple(steps), tuple(problems))
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t2.py b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t2.py
new file mode 100644
index 000000000..7104dd8f1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t2.py
@@ -0,0 +1,108 @@
+"""Task 2 acceptance check: the step parser reads the real default rows and the closed problems.
+
+Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t2.py
+"""
+
+import ast
+import re
+from pathlib import Path
+
+from superclaude.cli.issue_pipeline import route_floor as rf
+
+ROOT = Path(__file__).resolve().parents[6]
+CHAINS = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/chains.md"
+
+
+def cells(row: str) -> list[str]:
+    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]
+
+
+def default_rows() -> dict[str, str]:
+    rows = {}
+    for line in CHAINS.read_text(encoding="utf-8").split("\n"):
+        m = re.match(r"^\| ((?:Feature|Bug), (?:simple|medium|complex)) \|", line)
+        if m:
+            rows[m.group(1)] = cells(line)[2].replace("\\|", "|").replace("<br>", "\n")
+    return rows
+
+
+rows = default_rows()
+assert len(rows) == 6, sorted(rows)
+for name, text in sorted(rows.items()):
+    parsed = rf.parse_steps(text)
+    print(f"row {name}: {len(parsed.steps)} steps, problems={parsed.problems}")
+    assert parsed.problems == (), (name, parsed.problems)
+assert len(rf.parse_steps(rows["Feature, complex"]).steps) == 5
+assert len(rf.parse_steps(rows["Feature, medium"]).steps) == 5
+print("rows OK: Feature complex and Feature medium give five steps and no problems")
+
+# the append (step 3) is recognised by its full form, with the placeholder matched as a unit
+steps = rf.parse_steps(rows["Feature, complex"]).steps
+assert [s.command for s in steps] == [
+    "/sc:brainstorm",
+    "/sc:design",
+    "append",
+    "/sc:workflow",
+    "/sc:implement",
+], [s.command for s in steps]
+
+# the closed problem words
+assert rf.parse_steps("1. `/sc:research x`\n3a. `/sc:analyze`\n").problems == ("unparsed-step",)
+assert rf.parse_steps("2. `/sc:research`\n2. `/sc:analyze`\n").problems == (
+    "duplicate-step-number",
+)
+assert rf.parse_steps("1. `git add . ; rm -rf x`\n").problems == ("shell-step",)
+assert rf.parse_steps("1. no code span here\n").problems == ("unparsed-step",)
+assert rf.parse_steps("Plan boundary: after step 2\n- Input: x\n").problems == ("no-steps",)
+assert rf.parse_steps("").problems == ("no-steps",)
+# a slash command is judged by its first token, so quoted arguments may hold any character
+ok = rf.parse_steps('1. `/sc:brainstorm "a ; b | c" --blind`\n')
+assert ok.problems == () and ok.steps[0].command == "/sc:brainstorm"
+assert rf.parse_steps("1. `/task do it`\n").steps[0].command == "/task"
+# text after the first span is ignored (a parenthetical with a semicolon in it)
+assert rf.parse_steps("1. `/sc:analyze x` (then do y; then z)\n").problems == ()
+# the three --to shapes and the two script paths
+for to in (
+    ".dev/issues/12/design-spec.md",
+    ".dev/issues/<N>/design-spec.md",
+    ".dev/brainstorms/20261202-a.b_c/design-spec.md",
+    "<brainstorm dir>/design-spec.md",
+    "'.dev/brainstorms/x/design-spec.md'",
+):
+    for script in rf._APPEND_SCRIPTS:
+        text = (
+            f"1. `uv run --no-project python {script} append "
+            f"--criteria .dev/issues/<N>/criteria.md --to {to}`\n"
+        )
+        assert rf.parse_steps(text).problems == (), (to, script)
+for bad in (
+    ".dev/brainstorms/../design-spec.md",
+    ".dev/brainstorms/./design-spec.md",
+    ".dev/brainstorms/a/b/design-spec.md",
+    "other/design-spec.md",
+    ".dev/issues/12/design-spec.md; rm -rf x",
+):
+    text = (
+        "1. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/"
+        f"issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to {bad}`\n"
+    )
+    assert rf.parse_steps(text).problems == ("shell-step",), bad
+print("problem words and append shapes OK")
+
+# the module is a pure function of text: no file, network or subprocess call and no issue_watch import
+tree = ast.parse(Path(rf.__file__).read_text(encoding="utf-8"))
+imports = {
+    n.module if isinstance(n, ast.ImportFrom) else a.name
+    for n in ast.walk(tree)
+    if isinstance(n, (ast.Import, ast.ImportFrom))
+    for a in (n.names if isinstance(n, ast.Import) else [None])
+}
+assert imports <= {"__future__", "re", "dataclasses", "hashlib"}, imports
+called = {
+    n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
+    for n in ast.walk(tree)
+    if isinstance(n, ast.Call)
+}
+assert not called & {"open", "read_text", "read_bytes", "run", "Popen", "urlopen", "system"}, called
+print(f"pure-module check OK (imports: {sorted(imports)})")
+print("ALL TASK 2 CHECKS PASSED")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T2-check.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T2-check.log
new file mode 100644
index 000000000..4945f7b88
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T2-check.log
@@ -0,0 +1,11 @@
+row Bug, complex: 2 steps, problems=()
+row Bug, medium: 2 steps, problems=()
+row Bug, simple: 2 steps, problems=()
+row Feature, complex: 5 steps, problems=()
+row Feature, medium: 5 steps, problems=()
+row Feature, simple: 2 steps, problems=()
+rows OK: Feature complex and Feature medium give five steps and no problems
+problem words and append shapes OK
+pure-module check OK (imports: ['__future__', 'dataclasses', 're'])
+ALL TASK 2 CHECKS PASSED
+rc=0
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t2.py b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t2.py
deleted file mode 100644
index 7104dd8f1..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t2.py
+++ /dev/null
@@ -1,108 +0,0 @@
-"""Task 2 acceptance check: the step parser reads the real default rows and the closed problems.
-
-Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t2.py
-"""
-
-import ast
-import re
-from pathlib import Path
-
-from superclaude.cli.issue_pipeline import route_floor as rf
-
-ROOT = Path(__file__).resolve().parents[6]
-CHAINS = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/chains.md"
-
-
-def cells(row: str) -> list[str]:
-    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]
-
-
-def default_rows() -> dict[str, str]:
-    rows = {}
-    for line in CHAINS.read_text(encoding="utf-8").split("\n"):
-        m = re.match(r"^\| ((?:Feature|Bug), (?:simple|medium|complex)) \|", line)
-        if m:
-            rows[m.group(1)] = cells(line)[2].replace("\\|", "|").replace("<br>", "\n")
-    return rows
-
-
-rows = default_rows()
-assert len(rows) == 6, sorted(rows)
-for name, text in sorted(rows.items()):
-    parsed = rf.parse_steps(text)
-    print(f"row {name}: {len(parsed.steps)} steps, problems={parsed.problems}")
-    assert parsed.problems == (), (name, parsed.problems)
-assert len(rf.parse_steps(rows["Feature, complex"]).steps) == 5
-assert len(rf.parse_steps(rows["Feature, medium"]).steps) == 5
-print("rows OK: Feature complex and Feature medium give five steps and no problems")
-
-# the append (step 3) is recognised by its full form, with the placeholder matched as a unit
-steps = rf.parse_steps(rows["Feature, complex"]).steps
-assert [s.command for s in steps] == [
-    "/sc:brainstorm",
-    "/sc:design",
-    "append",
-    "/sc:workflow",
-    "/sc:implement",
-], [s.command for s in steps]
-
-# the closed problem words
-assert rf.parse_steps("1. `/sc:research x`\n3a. `/sc:analyze`\n").problems == ("unparsed-step",)
-assert rf.parse_steps("2. `/sc:research`\n2. `/sc:analyze`\n").problems == (
-    "duplicate-step-number",
-)
-assert rf.parse_steps("1. `git add . ; rm -rf x`\n").problems == ("shell-step",)
-assert rf.parse_steps("1. no code span here\n").problems == ("unparsed-step",)
-assert rf.parse_steps("Plan boundary: after step 2\n- Input: x\n").problems == ("no-steps",)
-assert rf.parse_steps("").problems == ("no-steps",)
-# a slash command is judged by its first token, so quoted arguments may hold any character
-ok = rf.parse_steps('1. `/sc:brainstorm "a ; b | c" --blind`\n')
-assert ok.problems == () and ok.steps[0].command == "/sc:brainstorm"
-assert rf.parse_steps("1. `/task do it`\n").steps[0].command == "/task"
-# text after the first span is ignored (a parenthetical with a semicolon in it)
-assert rf.parse_steps("1. `/sc:analyze x` (then do y; then z)\n").problems == ()
-# the three --to shapes and the two script paths
-for to in (
-    ".dev/issues/12/design-spec.md",
-    ".dev/issues/<N>/design-spec.md",
-    ".dev/brainstorms/20261202-a.b_c/design-spec.md",
-    "<brainstorm dir>/design-spec.md",
-    "'.dev/brainstorms/x/design-spec.md'",
-):
-    for script in rf._APPEND_SCRIPTS:
-        text = (
-            f"1. `uv run --no-project python {script} append "
-            f"--criteria .dev/issues/<N>/criteria.md --to {to}`\n"
-        )
-        assert rf.parse_steps(text).problems == (), (to, script)
-for bad in (
-    ".dev/brainstorms/../design-spec.md",
-    ".dev/brainstorms/./design-spec.md",
-    ".dev/brainstorms/a/b/design-spec.md",
-    "other/design-spec.md",
-    ".dev/issues/12/design-spec.md; rm -rf x",
-):
-    text = (
-        "1. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/"
-        f"issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to {bad}`\n"
-    )
-    assert rf.parse_steps(text).problems == ("shell-step",), bad
-print("problem words and append shapes OK")
-
-# the module is a pure function of text: no file, network or subprocess call and no issue_watch import
-tree = ast.parse(Path(rf.__file__).read_text(encoding="utf-8"))
-imports = {
-    n.module if isinstance(n, ast.ImportFrom) else a.name
-    for n in ast.walk(tree)
-    if isinstance(n, (ast.Import, ast.ImportFrom))
-    for a in (n.names if isinstance(n, ast.Import) else [None])
-}
-assert imports <= {"__future__", "re", "dataclasses", "hashlib"}, imports
-called = {
-    n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
-    for n in ast.walk(tree)
-    if isinstance(n, ast.Call)
-}
-assert not called & {"open", "read_text", "read_bytes", "run", "Popen", "urlopen", "system"}, called
-print(f"pure-module check OK (imports: {sorted(imports)})")
-print("ALL TASK 2 CHECKS PASSED")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T2-check.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T2-check.log
deleted file mode 100644
index 4945f7b88..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T2-check.log
+++ /dev/null
@@ -1,11 +0,0 @@
-row Bug, complex: 2 steps, problems=()
-row Bug, medium: 2 steps, problems=()
-row Bug, simple: 2 steps, problems=()
-row Feature, complex: 5 steps, problems=()
-row Feature, medium: 5 steps, problems=()
-row Feature, simple: 2 steps, problems=()
-rows OK: Feature complex and Feature medium give five steps and no problems
-problem words and append shapes OK
-pure-module check OK (imports: ['__future__', 'dataclasses', 're'])
-ALL TASK 2 CHECKS PASSED
-rc=0
diff --git a/src/superclaude/cli/issue_pipeline/route_floor.py b/src/superclaude/cli/issue_pipeline/route_floor.py
deleted file mode 100644
index 61f44beda..000000000
--- a/src/superclaude/cli/issue_pipeline/route_floor.py
+++ /dev/null
@@ -1,146 +0,0 @@
-"""The route floor: pure rules that judge the steps of ``next-steps.md``.
-
-The step parser, the summary reader, the floor rule and the design carry are
-pure functions of text: this module reads no file and makes no network, GitHub or
-subprocess call. ``cli.py`` (``route-floor check``, ``handoff-create``) and the
-``launch`` script of the sc-issue-protocol skill read the files and pass the text in.
-It imports nothing from ``superclaude.cli.issue_watch`` (the boundary is pinned by
-tests/issue_watch/test_module_boundaries.py).
-
-Step grammar. A line is step-shaped when it matches ``^[0-9]+[a-z]?\\. ``. A parsed
-step is ``N. `` followed by a backtick code span at the start of the rest of the line;
-only that first span is judged, so text after it (a parenthetical with ``;`` in it, for
-example) is ignored. Lines that are not step-shaped (``- Input:``, ``Route floor:``,
-``Plan boundary:``, ``Stage:``, ``Level:``, the first ``/model`` line) are never judged.
-"""
-
-from __future__ import annotations
-
-import re
-from dataclasses import dataclass
-
-# The closed parse problems.
-NO_STEPS = "no-steps"
-UNPARSED_STEP = "unparsed-step"
-DUPLICATE_STEP_NUMBER = "duplicate-step-number"
-SHELL_STEP = "shell-step"
-
-# The command word of the criteria append step (it is not a slash command).
-APPEND = "append"
-
-# The two script paths that templates/launch-prompt.md (line 16) allows an agent to run.
-_APPEND_SCRIPTS = (
-    "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
-    ".claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
-)
-
-_NUMBER = r"(?:[0-9]+|<N>)"
-# The three shapes of a design file (for the append ``--to`` and the design ``--output``).
-# ``<dir>`` is made of letters, digits, ``.``, ``_`` and ``-`` and is neither ``.`` nor ``..``.
-# The placeholder contains a space, so it is matched as a unit and never split on whitespace.
-_DESIGN_FILE = (
-    rf"\.dev/issues/{_NUMBER}/design-spec\.md"
-    r"|\.dev/brainstorms/(?!\.{1,2}/)[A-Za-z0-9._-]+/design-spec\.md"
-    r"|<brainstorm dir>/design-spec\.md"
-)
-
-_APPEND_RE = re.compile(
-    r"uv run --no-project python (?:"
-    + "|".join(re.escape(s) for s in _APPEND_SCRIPTS)
-    + r") append --criteria \.dev/issues/"
-    + _NUMBER
-    + r"/criteria\.md --to (?:'(?P<quoted>"
-    + _DESIGN_FILE
-    + r")'|(?P<plain>"
-    + _DESIGN_FILE
-    + r"))"
-)
-
-_STEP_SHAPED = re.compile(r"^([0-9]+)([a-z]?)\. ")
-_SPAN = re.compile(r"`([^`]+)`")
-_SLASH_COMMAND = re.compile(r"/sc:[a-z][a-z0-9-]*")
-
-
-@dataclass(frozen=True)
-class Step:
-    """One parsed step: its number, its command word and the code span it was read from."""
-
-    number: int
-    command: str
-    span: str
-
-
-@dataclass(frozen=True)
-class ParsedSteps:
-    """The steps in file order and the closed parse problems found (no duplicates)."""
-
-    steps: tuple[Step, ...]
-    problems: tuple[str, ...]
-
-
-@dataclass(frozen=True)
-class SummaryFacts:
-    """Type and complexity read from ``issue-summary.md``; ``None`` when unreadable."""
-
-    type: str | None
-    complexity: str | None
-
-
-@dataclass(frozen=True)
-class FloorResult:
-    """The decision: ``floor`` is held, violated or not-applicable; ``reason`` is a closed word."""
-
-    floor: str
-    reason: str | None
-    steps: tuple[str, ...]
-    next_steps_sha256: str
-    problems: tuple[str, ...] = ()
-
-
-def _command_of(span: str) -> str | None:
-    """The command word of a span, or ``None`` when the span is a shell step."""
-    if _APPEND_RE.fullmatch(span):
-        return APPEND
-    first = span.split(None, 1)[0] if span.strip() else ""
-    if first == "/task" or _SLASH_COMMAND.fullmatch(first):
-        return first
-    return None
-
-
-def parse_steps(next_steps_text: str) -> ParsedSteps:
-    """Parse the step lines of ``next-steps.md`` (a pure function of text)."""
-    steps: list[Step] = []
-    problems: list[str] = []
-    seen: set[int] = set()
-    shaped = 0
-
-    def problem(word: str) -> None:
-        if word not in problems:
-            problems.append(word)
-
-    for raw in next_steps_text.split("\n"):
-        line = raw.rstrip("\r")
-        shaped_match = _STEP_SHAPED.match(line)
-        if not shaped_match:
-            continue
-        shaped += 1
-        if shaped_match.group(2):  # a label such as ``3a.``
-            problem(UNPARSED_STEP)
-            continue
-        number = int(shaped_match.group(1))
-        if number in seen:
-            problem(DUPLICATE_STEP_NUMBER)
-        seen.add(number)
-        span_match = _SPAN.match(line, shaped_match.end())
-        if not span_match:
-            problem(UNPARSED_STEP)
-            continue
-        span = span_match.group(1).strip()
-        command = _command_of(span)
-        if command is None:
-            problem(SHELL_STEP)
-            continue
-        steps.append(Step(number, command, span))
-    if shaped == 0:
-        problem(NO_STEPS)
-    return ParsedSteps(tuple(steps), tuple(problems))
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/issue_pipeline/route_floor.py:7-8 anchor=tests/issue_watch/test_module_boundaries.py:1 chk=n,y,n,n family=docstring-claim fix=Reword the docstring to say the module imports nothing from issue_watch and drop the claim that a test pins it first=A1 origin=new: The docstring says "the boundary is pinned by tests/issue_watch/test_module_boundaries.py". That file checks the imports of superclaude.cli.issue_watch itself (PACKAGE at line 34); it never mentions route_floor or issue_pipeline, so it pins nothing about this module.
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
