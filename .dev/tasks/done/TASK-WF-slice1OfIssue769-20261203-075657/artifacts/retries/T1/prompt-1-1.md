b86492bd6ae1f6b9f3da2dcfa6048e23b31868b4
Review one task for spec compliance.

Task brief: 
## Task 1: Create the table-driven frontmatter policy test

Create `tests/agents/test_agent_frontmatter_policy.py`. Read the frontmatter of every `src/superclaude/agents/*.md` (skip `README.md`) and of every `plugins/superclaude/agents/*.md`; the plugin copy has no `debate-orchestrator.md` or `merge-executor.md`, so skip a missing mirror file. A tool field is either a comma line (`tools: Read, Grep`) or a YAML list (`tools:` followed by `  - Read` lines, some with trailing `#` comments, as in `rf-qa.md`); the reader must handle both. Encode these rules as tables, parametrized per agent and per root (src and plugin mirror):

- `disallowedTools` must contain `Artifact`, `ArtifactComments` and `ArtifactData` (a superset is accepted, extra tools are fine) for exactly these 20 agents: backend-architect, business-panel-experts, debate-orchestrator, devops-architect, frontend-architect, learning-guide, merge-executor, performance-engineer, pm-agent, python-expert, quality-engineer, refactoring-expert, repo-index, requirements-analyst, root-cause-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer. For debate-orchestrator, merge-executor and quality-engineer, `Skill` must not appear in `disallowedTools`.
- `memory: project` appears only in `rf-task-builder.md` and `rf-task-researcher.md`; no other agent has a `memory:` line with that value.
- `omitClaudeMd: true` appears only in evidence-validator, audit-validator and audit-comparator, and each of those three bodies still contains the heading `## Repo Rules (IronClaude)`.
- `Skill` is absent from the tool list of rf-qa, rf-analyst and rf-qa-qualitative.

Models are not pinned: the `model:` lines added by issue 916 must not make any assertion fail.

Acceptance criteria:
- T1.AC1: `uv run pytest tests/agents/test_agent_frontmatter_policy.py -q` passes on the current branch.
- T1.AC2: An extra `memory: project` line is detected: an in-memory copy of an agent text with that line added, fed to the same checking function, fails (one negative test on a string, as `test_workflow_reviser_readonly.py` does for Bash).
- T1.AC3: A negative in-memory test shows that removing `ArtifactData` from a required agent's `disallowedTools` fails the check, and that adding an extra tool to that line still passes.
- T1.AC4: The existing tests `tests/agents/test_tavily_tool_parity.py`, `tests/agents/test_codegraph_rosters.py`, `tests/agents/test_workflow_reviser_readonly.py`, `tests/cli/reflect/test_reviewer_readonly_tools.py` and `tests/skills/test_issue_worker_agents.py` still pass unchanged.
Global constraints: 
- Tests only: create `tests/agents/test_agent_frontmatter_policy.py` and `tests/core/test_project_claude_md_absolute_rules.py`. Edit no file under `src/superclaude/agents/`, `plugins/superclaude/agents/` or `CLAUDE.md`, and no existing test.
- Pin the state of the branch as it is now (it equals origin/integration at 806810a3a). Do not fix, trim or "improve" anything the tests find.
- No live model run. Run Python only through `uv run`. Do not stage anything under `.claude/`.
- Style follows the neighbouring tests: plain pytest functions, `Path(__file__).resolve().parents[2]` for the repo root, a regex frontmatter reader like the one in `tests/agents/test_workflow_reviser_readonly.py`.
- Every pin carries a failure message that says what changed and that the change needs the owner's yes in the issue 769 thread before the pin is refreshed.
Start sha: b86492bd6ae1f6b9f3da2dcfa6048e23b31868b4
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T08:13:02Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b ran: the task adds one new test file and changes no existing symbol).

diff --git a/tests/agents/test_agent_frontmatter_policy.py b/tests/agents/test_agent_frontmatter_policy.py
new file mode 100644
index 000000000..bf488e63b
--- /dev/null
+++ b/tests/agents/test_agent_frontmatter_policy.py
@@ -0,0 +1,205 @@
+"""Pin the agent frontmatter policy of issue 769 (start-up token trim).
+
+The rules describe the state shipped by PR 862 and kept since. A change to any of
+them needs the issue 769 owner's yes before the table below is edited.
+"""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+import pytest
+
+_ROOT = Path(__file__).resolve().parents[2]
+_AGENT_DIRS = {
+    "src": _ROOT / "src/superclaude/agents",
+    "plugin": _ROOT / "plugins/superclaude/agents",
+}
+
+_ARTIFACT_TOOLS = frozenset({"Artifact", "ArtifactComments", "ArtifactData"})
+# The 20 agents with no `tools:` list that must keep the three Artifact tools out.
+_ARTIFACT_BLOCKED = (
+    "backend-architect",
+    "business-panel-experts",
+    "debate-orchestrator",
+    "devops-architect",
+    "frontend-architect",
+    "learning-guide",
+    "merge-executor",
+    "performance-engineer",
+    "pm-agent",
+    "python-expert",
+    "quality-engineer",
+    "refactoring-expert",
+    "repo-index",
+    "requirements-analyst",
+    "root-cause-analyst",
+    "security-engineer",
+    "self-review",
+    "socratic-mentor",
+    "system-architect",
+    "technical-writer",
+)
+# `Skill` in disallowedTools would hide the whole skills listing; never on these three.
+_SKILL_ALLOWED_IN_LIST = ("debate-orchestrator", "merge-executor", "quality-engineer")
+_MEMORY_PROJECT = frozenset({"rf-task-builder", "rf-task-researcher"})
+_OMIT_CLAUDE_MD = frozenset(
+    {"audit-comparator", "audit-validator", "evidence-validator"}
+)
+_REPO_RULES_HEADING = "## Repo Rules (IronClaude)"
+_RF_WITHOUT_SKILL = ("rf-analyst", "rf-qa", "rf-qa-qualitative")
+
+
+def _split(text: str) -> tuple[str, str]:
+    m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
+    assert m, "no frontmatter"
+    return m.group(1), m.group(2)
+
+
+def _scalar(fm: str, key: str) -> str | None:
+    m = re.search(rf"^{key}:[ \t]*([^\s#]+)", fm, re.M)
+    return m.group(1) if m else None
+
+
+def _items(fm: str, key: str) -> list[str] | None:
+    """Items of a comma line (`k: A, B`, optional brackets) or a YAML list; None if absent."""
+    m = re.search(rf"^{key}:[ \t]*(.*)$", fm, re.M)
+    if not m:
+        return None
+    inline = m.group(1).split("#", 1)[0].strip().strip("[]")
+    if inline:
+        return [t.strip() for t in inline.split(",") if t.strip()]
+    items: list[str] = []
+    for line in fm[m.end() :].splitlines()[1:]:
+        item = re.match(r"\s*-\s*([^\s#]+)", line)
+        if item:
+            items.append(item.group(1))
+        elif line.strip() and not line.strip().startswith("#"):
+            break
+    return items
+
+
+def _agent_names(root: Path) -> list[str]:
+    return sorted(p.stem for p in root.glob("*.md") if p.name != "README.md")
+
+
+def _read(root_key: str, name: str) -> str | None:
+    path = _AGENT_DIRS[root_key] / f"{name}.md"
+    return path.read_text(encoding="utf-8") if path.is_file() else None
+
+
+def _missing_artifact_tools(text: str) -> set[str]:
+    fm, _ = _split(text)
+    return set(_ARTIFACT_TOOLS) - set(_items(fm, "disallowedTools") or [])
+
+
+def _has_memory_project(text: str) -> bool:
+    return _scalar(_split(text)[0], "memory") == "project"
+
+
+def _omits_claude_md(text: str) -> bool:
+    return _scalar(_split(text)[0], "omitClaudeMd") == "true"
+
+
+_CASES = [
+    (root, name) for root in _AGENT_DIRS for name in _agent_names(_AGENT_DIRS[root])
+]
+
+
+def test_agent_directories_are_populated() -> None:
+    assert _agent_names(_AGENT_DIRS["src"]), (
+        "no agent files under src/superclaude/agents"
+    )
+    assert _agent_names(_AGENT_DIRS["plugin"]), (
+        "no agent files under plugins/superclaude/agents"
+    )
+
+
+@pytest.mark.parametrize("root", list(_AGENT_DIRS))
+@pytest.mark.parametrize("name", _ARTIFACT_BLOCKED)
+def test_artifact_tools_stay_disallowed(root: str, name: str) -> None:
+    text = _read(root, name)
+    if text is None:
+        # The plugin mirror has no copy of debate-orchestrator or merge-executor.
+        assert root == "plugin", f"src/superclaude/agents/{name}.md is missing"
+        pytest.skip(f"no {root} copy of {name}")
+    missing = _missing_artifact_tools(text)
+    assert not missing, (
+        f"{root} {name}: disallowedTools lost {sorted(missing)}; changing it needs the issue 769 owner's yes"
+    )
+
+
+@pytest.mark.parametrize("name", _SKILL_ALLOWED_IN_LIST)
+def test_skill_is_not_disallowed_on_three_agents(name: str) -> None:
+    for root in _AGENT_DIRS:
+        text = _read(root, name)
+        if text is not None:
+            assert "Skill" not in (_items(_split(text)[0], "disallowedTools") or [])
+
+
+@pytest.mark.parametrize(("root", "name"), _CASES)
+def test_memory_project_only_on_two_rf_agents(root: str, name: str) -> None:
+    text = _read(root, name)
+    assert text is not None
+    assert _has_memory_project(text) == (name in _MEMORY_PROJECT), (
+        f"{root} {name}: `memory: project` belongs only on {sorted(_MEMORY_PROJECT)}"
+    )
+
+
+@pytest.mark.parametrize(("root", "name"), _CASES)
+def test_omit_claude_md_only_on_three_validators(root: str, name: str) -> None:
+    text = _read(root, name)
+    assert text is not None
+    if root == "plugin":
+        # The plugin mirror carries no copy of the three validators today; never more than src.
+        assert not _omits_claude_md(text) or name in _OMIT_CLAUDE_MD
+    else:
+        assert _omits_claude_md(text) == (name in _OMIT_CLAUDE_MD), (
+            f"{name}: `omitClaudeMd: true` belongs only on {sorted(_OMIT_CLAUDE_MD)}"
+        )
+
+
+@pytest.mark.parametrize("name", sorted(_OMIT_CLAUDE_MD))
+def test_omit_claude_md_agents_keep_the_repo_rules_block(name: str) -> None:
+    text = _read("src", name)
+    assert text is not None
+    body = _split(text)[1]
+    assert body.count(f"\n{_REPO_RULES_HEADING}\n") == 1, (
+        f"{name}: the `{_REPO_RULES_HEADING}` block must stay while omitClaudeMd is on"
+    )
+
+
+@pytest.mark.parametrize("name", _RF_WITHOUT_SKILL)
+def test_three_rf_agents_have_no_skill_tool(name: str) -> None:
+    text = _read("src", name)
+    assert text is not None
+    assert "Skill" not in (_items(_split(text)[0], "tools") or [])
+
+
+# --- negative checks on in-memory text: the rules above must be able to fail ---
+
+_SAMPLE = "---\nname: x\ndisallowedTools: Artifact, ArtifactComments, ArtifactData\n---\nbody\n"
+
+
+def test_missing_artifact_tool_is_detected() -> None:
+    assert _missing_artifact_tools(_SAMPLE) == set()
+    broken = _SAMPLE.replace(", ArtifactData", "")
+    assert _missing_artifact_tools(broken) == {"ArtifactData"}
+
+
+def test_extra_disallowed_tool_is_accepted() -> None:
+    wider = _SAMPLE.replace("ArtifactData", "ArtifactData, WebSearch")
+    assert _missing_artifact_tools(wider) == set()
+
+
+def test_extra_memory_project_line_is_detected() -> None:
+    assert not _has_memory_project(_SAMPLE)
+    assert _has_memory_project(
+        _SAMPLE.replace("name: x\n", "name: x\nmemory: project\n")
+    )
+
+
+def test_yaml_list_tools_are_read() -> None:
+    fm = "name: x\ntools:\n  - Read   # note\n  - Skill\nmodel: inherit"
+    assert _items(fm, "tools") == ["Read", "Skill"]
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
