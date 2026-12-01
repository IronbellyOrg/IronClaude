4d54a3b964cb2d0df4034d498f4df815d99a09a4
Review one task for spec compliance.

Task brief: ## Task 9: Add tests for the citation rule, the gate line and the mirrors

Depends on: Task 8

Create `tests/skills/test_workflow_criteria_citation.py` (new). It asserts that the template rule and the schema-min line from Task 8 are present in `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and `refs/quality-gates.md`, and that the two files under `plugins/superclaude/skills/sc-workflow-protocol/refs/` equal their `src/` copies byte for byte, and that `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` equals the skill ref. It also holds a small helper that applies the gate line to sample plan texts (block IDs read from a sample `source.md` block, `Covers:` lines read inside `## Task N:` bodies) and tests four plans: every ID cited on a `Covers:` line (accepted), an ID missing (rejected), an ID only in Constraints (rejected), and a range such as `REQ-899001-899003` (rejected).

Acceptance criteria:
- The presence and mirror assertions pass, and fail when either mirror file is edited without its source.
- The helper accepts the cited plan and rejects the other three.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: 4d54a3b964cb2d0df4034d498f4df815d99a09a4
Diff against the start snapshot: diff --git a/tests/skills/test_workflow_criteria_citation.py b/tests/skills/test_workflow_criteria_citation.py
new file mode 100644
index 000000000..3438d093a
--- /dev/null
+++ b/tests/skills/test_workflow_criteria_citation.py
@@ -0,0 +1,162 @@
+"""Tests for the plan citation rule and the schema-min gate line (issue 899).
+
+When `source.md` holds an `sc:issue:criteria` block, the workflow plan must cite
+every block ID on a `Covers:` line inside a task body and nowhere else. The rule
+lives in the plan template, the gate line in `quality-gates.md`; the plugin
+mirror and the `templates/workflow` copy must stay byte-identical to the skill
+refs. The gate is a grep in the protocol, so `gate_problems` below applies the
+same rule to sample plan texts.
+"""
+
+import importlib.util
+import re
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+SKILLS = ROOT / "src" / "superclaude" / "skills"
+REFS = SKILLS / "sc-workflow-protocol" / "refs"
+TEMPLATE = REFS / "00_mdtm_template_simple_task.md"
+TEMPLATE_COPY = ROOT / "src" / "superclaude" / "templates" / "workflow" / TEMPLATE.name
+GATES = REFS / "quality-gates.md"
+PLUGIN_REFS = (
+    ROOT / "plugins" / "superclaude" / "skills" / "sc-workflow-protocol" / "refs"
+)
+SCRIPT = SKILLS / "sc-issue-protocol" / "scripts" / "issue_criteria.py"
+
+RULE = (
+    "When the Source holds an `sc:issue:criteria` block, put the IDs a task delivers "
+    "on one `Covers:` line in that task's body"
+)
+GATE_LINE = (
+    "when `source.md` holds an `sc:issue:criteria` block with `items` above 0, every "
+    "`REQ-` ID that block defines appears on a `Covers:` line inside a `## Task N:` "
+    "body, and no block ID appears on any other plan line"
+)
+
+
+def _script():
+    spec = importlib.util.spec_from_file_location("issue_criteria_for_gate", SCRIPT)
+    module = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(module)
+    return module
+
+
+ic = _script()
+ID = re.compile(r"\bREQ-\d+\b")
+FULL_ID = re.compile(r"REQ-\d+")
+
+
+def gate_problems(source: str, plan: str) -> list[str]:
+    """Apply the schema-min criteria line to a source text and a plan text."""
+    block = re.search(
+        r"<!-- sc:issue:criteria v1 .*? items=(\d+) .*?-->\n(.*?)<!-- /sc:issue:criteria -->",
+        source,
+        re.S,
+    )
+    if not block or int(block.group(1)) == 0:
+        return []
+    block_ids = set(re.findall(r"^- (REQ-\d+):", block.group(2), re.M))
+
+    cited: set[str] = set()
+    allowed_lines: set[int] = set()
+    problems: list[str] = []
+    lines = plan.splitlines()
+    in_task = False
+    for number, line in enumerate(lines):
+        if line.startswith("## "):
+            in_task = bool(re.match(r"## Task \d+:", line))
+        if in_task and line.startswith("Covers:"):
+            allowed_lines.add(number)
+            for token in (t.strip() for t in line[len("Covers:") :].split(",")):
+                if FULL_ID.fullmatch(token):
+                    cited.add(token)
+                else:
+                    problems.append(f"Covers token {token!r} is not one full ID")
+    for missing in sorted(block_ids - cited):
+        problems.append(f"{missing} is not on a Covers line inside a task")
+    for number, line in enumerate(lines):
+        if number not in allowed_lines and block_ids & set(ID.findall(line)):
+            problems.append(
+                f"a block ID appears outside a Covers line: {line.strip()!r}"
+            )
+    return problems
+
+
+def _source(count: int = 3) -> str:
+    items = [f"criterion number {n}" for n in range(1, count + 1)]
+    return "# Summary\n\n" + ic.render_block(899, "a" * 64, items)
+
+
+def _plan(covers: dict[int, str], constraints: str = "- keep it small") -> str:
+    tasks = "".join(
+        f"## Task {n}: do part {n}\n\nBody of task {n}.\n"
+        + (f"Covers: {covers[n]}\n" if n in covers else "")
+        + "\nAcceptance criteria:\n- criterion number delivered\n\n"
+        for n in (1, 2)
+    )
+    return f"# Plan\n\nGoal: build it\n\n## Constraints\n\n{constraints}\n\n## Phase 1: all\n\n{tasks}"
+
+
+def test_the_template_rule_is_in_the_skill_ref_and_the_template_copy():
+    for path in (TEMPLATE, TEMPLATE_COPY):
+        text = path.read_text(encoding="utf-8")
+        assert RULE in text, path
+        assert "Covers: REQ-899001, REQ-899003" in text
+        assert "no ranges or shortened forms" in text
+        assert "Write a block ID nowhere else" in text
+
+
+def test_the_schema_min_gate_line_is_present_after_the_no_checkbox_line():
+    text = " ".join(GATES.read_text(encoding="utf-8").split())
+    assert GATE_LINE in text
+    assert text.index("enumerates them as tasks") < text.index(GATE_LINE)
+
+
+@pytest.mark.parametrize(
+    "name", ["00_mdtm_template_simple_task.md", "quality-gates.md"]
+)
+def test_the_plugin_mirror_equals_the_skill_ref_byte_for_byte(name):
+    assert (PLUGIN_REFS / name).read_bytes() == (REFS / name).read_bytes()
+
+
+def test_the_templates_workflow_copy_equals_the_skill_ref():
+    assert TEMPLATE_COPY.read_bytes() == TEMPLATE.read_bytes()
+
+
+def test_a_plan_that_cites_every_id_on_covers_lines_is_accepted():
+    plan = _plan({1: "REQ-899001, REQ-899002", 2: "REQ-899003"})
+    assert gate_problems(_source(), plan) == []
+
+
+def test_a_plan_with_a_missing_id_is_rejected():
+    plan = _plan({1: "REQ-899001, REQ-899002", 2: "none yet"})
+    problems = gate_problems(_source(), plan)
+    assert "REQ-899003 is not on a Covers line inside a task" in problems
+
+
+def test_an_id_only_in_constraints_is_rejected():
+    plan = _plan(
+        {1: "REQ-899001, REQ-899002"}, constraints="- REQ-899003 waits for later"
+    )
+    problems = gate_problems(_source(), plan)
+    assert "REQ-899003 is not on a Covers line inside a task" in problems
+    assert any("appears outside a Covers line" in p for p in problems)
+
+
+def test_a_range_is_rejected():
+    plan = _plan({1: "REQ-899001-899003"})
+    problems = gate_problems(_source(), plan)
+    assert any("not one full ID" in p for p in problems)
+    assert "REQ-899002 is not on a Covers line inside a task" in problems
+
+
+def test_a_source_with_no_criteria_needs_no_covers_lines():
+    assert gate_problems("# Summary\n\nno block\n", _plan({})) == []
+    assert gate_problems(_source(count=0), _plan({})) == []
+
+
+def test_a_covers_line_is_neither_a_checkbox_nor_a_numbered_line():
+    list_line = re.compile(r"^\s*(?:\d+[.)]\s|[-*]\s\[[ xX]\])")
+    assert not list_line.match("Covers: REQ-899001, REQ-899003")

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: new test file only; it reads the template, gate and plugin mirror files that Task 8 changed.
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
