f9ab95ed3985c869d5a026a411bb640d098594fd
Review one task for spec compliance.

Task brief: ## Task 1: Add a test that pins reflect's ID regex and parse-density guard

Create `tests/skills/test_reflect_coverage_parsing.py` (new; no test pins these today). It reads `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md` and `src/superclaude/skills/sc-reflect-protocol/SKILL.md` relative to the repository root. It extracts the line `ID_REGEX = r"..."` of the "Requirement-ID parsing rules" section and asserts it equals `\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b`. It compiles the regex it read and asserts that `REQ-899001` and `REQ-899002` each match as one whole token, that `AC-1` and `REQ-899-1` give no `REQ-899001`-style token (the second yields only `REQ-899`), that an incidental `R-6` matches, and that the same text with U+2011 in place of the hyphen does not. It asserts that Step 1B.2b in `SKILL.md` still names `inferred_count > parsed_count`, `coverage_degraded: parsed-sparse` and the forbidden Tier-1 stop. It also asserts that `coverage-mapping.md` carries the issue-criteria note that Task 2 adds (the test-first failing check).

Acceptance criteria:
- `tests/skills/test_reflect_coverage_parsing.py` exists and runs under `uv run pytest tests/skills/test_reflect_coverage_parsing.py -q`; before Task 2 only the issue-criteria-note assertion fails.
- Changing the `ID_REGEX` line or deleting the parse-density sentence makes the test fail.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: f9ab95ed3985c869d5a026a411bb640d098594fd
Diff against the start snapshot: diff --git a/tests/skills/test_reflect_coverage_parsing.py b/tests/skills/test_reflect_coverage_parsing.py
new file mode 100644
index 000000000..fadedd3d8
--- /dev/null
+++ b/tests/skills/test_reflect_coverage_parsing.py
@@ -0,0 +1,68 @@
+"""Pins reflect's requirement-ID rule and parse-density guard (issue 899).
+
+The `/sc:issue` claim writes an `sc:issue:criteria` block whose bullets are
+`REQ-<issue><ddd>` IDs. They reach reflect as ordinary parsed IDs only while
+the `ID_REGEX` line of `coverage-mapping.md` and the Step 1B.2b guard of the
+reflect `SKILL.md` stay as they are, so both are pinned here. No other test
+pinned either before this file.
+"""
+
+import re
+from pathlib import Path
+
+ROOT = Path(__file__).resolve().parents[2]
+REFLECT = ROOT / "src" / "superclaude" / "skills" / "sc-reflect-protocol"
+COVERAGE_MAPPING = REFLECT / "refs" / "coverage-mapping.md"
+REFLECT_SKILL = REFLECT / "SKILL.md"
+
+EXPECTED_REGEX = r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b"
+
+
+def _id_regex_line() -> str:
+    text = COVERAGE_MAPPING.read_text(encoding="utf-8")
+    section = text.split("## Requirement-ID parsing rules", 1)[1]
+    match = re.search(r'^ID_REGEX = r"(.*)"$', section, re.M)
+    assert match, "ID_REGEX line missing from the Requirement-ID parsing rules section"
+    return match.group(1)
+
+
+def _compiled() -> re.Pattern:
+    return re.compile(_id_regex_line())
+
+
+def test_id_regex_line_is_pinned():
+    assert _id_regex_line() == EXPECTED_REGEX
+
+
+def test_generated_ids_parse_as_one_whole_token():
+    regex = _compiled()
+    assert regex.findall("- REQ-899001: first criterion") == ["REQ-899001"]
+    assert regex.findall("- REQ-899002: second criterion") == ["REQ-899002"]
+
+
+def test_shortened_and_foreign_forms_do_not_give_a_block_id():
+    regex = _compiled()
+    assert regex.findall("AC-1") == []
+    # A hyphenated tail collapses to the shorter token: not a REQ-899001-style ID.
+    assert regex.findall("REQ-899-1") == ["REQ-899"]
+
+
+def test_incidental_token_matches_until_its_hyphen_is_neutralised():
+    regex = _compiled()
+    assert regex.findall("rows R-6 and T-1000") == ["R-6", "T-1000"]
+    assert regex.findall("rows R‑6 and T‑1000") == []
+
+
+def test_parse_density_guard_text_is_pinned():
+    text = REFLECT_SKILL.read_text(encoding="utf-8")
+    step = text.split("**Step 1B.2b", 1)[1].split("**Step 1B.3", 1)[0]
+    assert "inferred_count > parsed_count" in step
+    assert "coverage_degraded: parsed-sparse" in step
+    assert "FORBID the Tier-1 stop" in step
+
+
+def test_coverage_mapping_carries_the_issue_criteria_note():
+    text = " ".join(COVERAGE_MAPPING.read_text(encoding="utf-8").split())
+    assert "`sc:issue:criteria` block written by `/sc:issue`" in text
+    assert "`REQ-<issue><ddd>` bullets are ordinary parsed IDs" in text
+    assert "the block's marker line holds no ID-shaped token" in text

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: Markdown/new-file task; dependents were looked up with Grep and Read (see the package's codegraph-grounding.md for the planned dependents).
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
