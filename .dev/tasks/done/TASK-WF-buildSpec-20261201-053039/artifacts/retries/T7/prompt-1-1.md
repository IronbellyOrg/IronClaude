4a5c3f82513f42746c14385f7652ad851ac6c751
Review one task for spec compliance.

Task brief: ## Task 7: Extend the issue-protocol tests for the criteria steps

Depends on: Task 5, Task 6

Extend `tests/skills/test_issue_protocol.py` with assertions that: `SKILL.md` names `scripts/issue_criteria.py`; `refs/claim.md` Wave 4 names `extract` and `append` after the worker; claim Wave 5 step 2 names `--output` and the append for every `/sc:design` step of the final chain, and that the planning step after it reads `<design file>`; the default medium and complex rows of `refs/chains.md` carry `--output` and the append line; the append line names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` before `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`; and none of these new texts contains `src/superclaude/`.

Acceptance criteria:
- The new assertions pass, and each fails when the corresponding sentence is removed from the ref.
- The existing assertions in the file still pass unchanged.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: 4a5c3f82513f42746c14385f7652ad851ac6c751
Diff against the start snapshot: diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 8115cf9c1..172bc9b20 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -1738,3 +1738,114 @@ def test_create_secrets_rule_is_in_the_ref_and_the_template():
         assert "never copies anything that looks like a secret" in text
         assert "~/.env" in text
         assert "so the contradiction question is asked" in text
+
+
+# --- Acceptance criteria handoff (issue 899) -----------------------------------
+
+CRITERIA_SCRIPT = "scripts/issue_criteria.py"
+INSTALLED_CRITERIA = "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py"
+PROJECT_CRITERIA = ".claude/skills/sc-issue-protocol/scripts/issue_criteria.py"
+DESIGN_OUTPUT = "--output <brainstorm dir>/design-spec.md"
+PLANNING_CLAUSE = "the planning step after it reads `<design file>`"
+
+
+def _between(text: str, start: str, end: str) -> str:
+    """The text after `start` up to `end`; empty when `start` is missing."""
+    if start not in text:
+        return ""
+    return text.split(start, 1)[1].split(end, 1)[0]
+
+
+def criteria_handoff_problems(skill: str, claim: str, chains: str) -> list[str]:
+    """What the criteria handoff text of SKILL.md, claim.md and chains.md lacks."""
+    problems: list[str] = []
+    if CRITERIA_SCRIPT not in skill:
+        problems.append("SKILL.md does not name scripts/issue_criteria.py")
+
+    wave4 = _between(claim, "## Wave 4:", "### Effort and complexity rubric")
+    after_worker = wave4.split("Missing or empty file: retry the worker once", 1)[-1]
+    for needle in (
+        'issue_criteria.py" extract --repo',
+        'issue_criteria.py" append --criteria',
+        "never a STOP",
+    ):
+        if needle not in after_worker:
+            problems.append(f"claim Wave 4 does not say {needle!r} after the worker")
+
+    step2 = _between(claim, "\n2. Write `<D>/next-steps.md`", "\n3. Resolve the level")
+    for needle in ("`--output <design file>`", "`append`", PLANNING_CLAUSE):
+        if needle not in step2:
+            problems.append(f"claim Wave 5 step 2 does not say {needle!r}")
+
+    rows = chain_rows(chains)
+    for label in ("Feature, medium", "Feature, complex"):
+        row = next((r for r in rows if r.startswith(f"| {label} ")), "")
+        for needle in (DESIGN_OUTPUT, "issue_criteria.py append"):
+            if needle not in row:
+                problems.append(f"the {label} row does not carry {needle!r}")
+        installed = row.find(INSTALLED_CRITERIA)
+        project = row.find(f"project copy `{PROJECT_CRITERIA}")
+        if not 0 <= installed < project:
+            problems.append(f"the {label} row does not name the installed script first")
+
+    rule = _between(chains, "Criteria carry rule.", "\nNotes:")
+    for needle in (
+        PLANNING_CLAUSE,
+        INSTALLED_CRITERIA,
+        f"then the project copy `{PROJECT_CRITERIA}`",
+    ):
+        if needle not in rule:
+            problems.append(f"the carry rule does not say {needle!r}")
+
+    new_texts = [after_worker, step2, rule, *rows[1:3]]
+    new_texts += [line for line in skill.splitlines() if CRITERIA_SCRIPT in line]
+    if any("src/superclaude/" in text for text in new_texts):
+        problems.append("the criteria handoff text names a src/superclaude/ path")
+    return problems
+
+
+def _criteria_texts() -> tuple[str, str, str]:
+    return _text(SKILL), _text(REFS / "claim.md"), _text(REFS / "chains.md")
+
+
+def test_criteria_handoff_text_is_complete():
+    assert criteria_handoff_problems(*_criteria_texts()) == []
+
+
+@pytest.mark.parametrize(
+    ("index", "old", "new"),
+    [
+        (0, CRITERIA_SCRIPT, "scripts/other.py"),
+        (1, "never a STOP", "a STOP"),
+        (
+            1,
+            'issue_criteria.py" append --criteria',
+            'issue_criteria.py" join --criteria',
+        ),
+        (1, 'issue_criteria.py" extract --repo', 'issue_criteria.py" pull --repo'),
+        (1, "`--output <design file>`", "`--out <design file>`"),
+        (1, PLANNING_CLAUSE, "the plan reads something"),
+        (2, DESIGN_OUTPUT, "--output design.md"),
+        (2, "issue_criteria.py append", "issue_criteria.py add"),
+        (2, f"{INSTALLED_CRITERIA} append", f"{PROJECT_CRITERIA} append"),
+        (2, "Criteria carry rule.", "Carry rule."),
+        (2, f"then the project copy `{PROJECT_CRITERIA}`", "then a copy"),
+    ],
+)
+def test_criteria_handoff_check_fails_when_a_sentence_is_removed(index, old, new):
+    texts = list(_criteria_texts())
+    assert old in texts[index], old
+    texts[index] = texts[index].replace(old, new)
+    assert criteria_handoff_problems(*texts) != []
+
+
+def test_criteria_handoff_check_rejects_a_source_tree_path():
+    texts = list(_criteria_texts())
+    texts[2] = texts[2].replace(
+        "Criteria carry rule.",
+        "Criteria carry rule. See src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py.",
+    )
+    assert (
+        "the criteria handoff text names a src/superclaude/ path"
+        in criteria_handoff_problems(*texts)
+    )

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: test file only; the new assertions read SKILL.md, claim.md and chains.md, which Tasks 5 and 6 changed.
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
