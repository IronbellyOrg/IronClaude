634b6bf671dbb8e659dea1595648d08761ca5f53
Review one task for spec compliance.

Task brief: ## Task 8: Write the plain-language tests first and record the red run (owner switch D1, D2)

Depends on: Task 5

Create `tests/commands/test_plain_language_rule.py` with test names that contain `plain_language` so a name filter selects them. Cover design section 6: the heading `#### Documents a person decides on` occurs exactly once in `src/superclaude/output-styles/pragmatic.md` and after the heading `#### Decision requests`; the six in-set document names (hold files, review reports, issue summaries, closeout comments, issue bodies, files whose frontmatter holds `ask_format: 1`) and the five out-set names (logs, JSON, ledgers, return contracts, other machine-read files) appear in that subsection; the helper sentence of Task 9 is present in `src/superclaude/output-styles/pragmatic-helper.md`; each of the six template files named in Task 12 and Task 13 contains the heading `## In plain words`. The tests read the rule from the file the owner picks for D2 (the recommended D2-a path is `pragmatic.md`); keep that path in one constant at the top of the test file. Run the tests on the unedited tree and save the output to `./artifacts/red-run.txt` before any edit of Task 9, Task 12 or Task 13.

Covers: REQ-1298002

Acceptance criteria:
- At least four tests are selected by the name filter `plain_language`, and every one fails on the unedited tree; `./artifacts/red-run.txt` shows the failing run and its date.
- A test that fails without the change and passes with it exists for the rule heading, for the document set and for each template section, which is what the criterion on a test that fails without the change and passes with it asks for.
- The file runs after Task 9, Task 12 and Task 13 with all selected tests green (recorded in Task 29).

AC ids (source order):
T8.AC1: At least four tests are selected by the name filter `plain_language`, and every one fails on the unedited tree; `./artifacts/red-run.txt` shows the failing run and its date.
T8.AC2: A test that fails without the change and passes with it exists for the rule heading, for the document set and for each template section, which is what the criterion on a test that fails without the change and passes with it asks for.
T8.AC3: The file runs after Task 9, Task 12 and Task 13 with all selected tests green (recorded in Task 29).
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 634b6bf671dbb8e659dea1595648d08761ca5f53
Diff against the start snapshot: diff --git a/tests/commands/test_plain_language_rule.py b/tests/commands/test_plain_language_rule.py
new file mode 100644
index 000000000..9d7215256
--- /dev/null
+++ b/tests/commands/test_plain_language_rule.py
@@ -0,0 +1,120 @@
+"""Static tests for the plain-language rule for documents a person decides on (issue 1298, design section 6).
+
+Enforcement type: STATIC (text of the output style, the helper style and six templates).
+Every test name holds ``plain_language`` so ``pytest -k plain_language`` selects them.
+
+Red-then-green: the tests are written first and run on the unedited tree; the failing run is saved in the
+task package (``artifacts/red-run.txt``). The rule text is read from RULE_FILE, the one place that the owner
+decision D2 can move (the recommended D2-a answer is the Pragmatic output style).
+"""
+
+import re
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+RULE_FILE = (
+    ROOT / "src/superclaude/output-styles/pragmatic.md"
+)  # owner switch D2: the file that holds the rule
+HELPER_FILE = ROOT / "src/superclaude/output-styles/pragmatic-helper.md"
+
+RULE_HEADING = "#### Documents a person decides on"
+PREVIOUS_HEADING = "#### Decision requests"
+NEXT_HEADING = "#### Status and wrap-ups"
+SECTION_HEADING = "## In plain words"
+SECTION_LINES = ("Background:", "What each answer does:", "Risks:")
+
+# the document kinds the rule names (design decision DV-4), as the rule text writes them
+IN_SET = (
+    "hold files",
+    "review reports",
+    "issue summaries",
+    "closeout comments",
+    "issue bodies",
+    "ask_format: 1",
+)
+OUT_SET = ("logs", "JSON", "ledgers", "return contracts", "other machine-read files")
+
+# the helper sentence of FR-005; Task 10 changes this one constant if the 99-character fallback ships
+HELPER_SENTENCE = "A file a person decides on opens with background, what each answer does, risks. Return asks to your parent."
+
+# the six templates that carry the section (owner switch D1)
+TEMPLATES = (
+    "src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md",
+    "src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md",
+    "src/superclaude/skills/sc-reflect-protocol/refs/report-template.md",
+    "src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md",
+    "src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md",
+    "src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md",
+)
+
+
+def _rule_text() -> str:
+    return RULE_FILE.read_text(encoding="utf-8")
+
+
+def _rule_section() -> str:
+    """The text of the rule subsection: from its heading to the next heading of the same level."""
+    text = _rule_text()
+    assert RULE_HEADING in text, f"{RULE_HEADING!r} is missing from {RULE_FILE.name}"
+    after = text.split(RULE_HEADING, 1)[1]
+    return re.split(r"^#### ", after, maxsplit=1, flags=re.MULTILINE)[0]
+
+
+def _plain_section(text: str) -> str:
+    """The text of the `## In plain words` section: its heading to the next `## ` heading or the end."""
+    assert SECTION_HEADING in text, f"{SECTION_HEADING!r} is missing"
+    after = text.split(SECTION_HEADING, 1)[1]
+    return re.split(r"^## ", after, maxsplit=1, flags=re.MULTILINE)[0]
+
+
+def test_plain_language_rule_heading_occurs_once_and_after_decision_requests():
+    text = _rule_text()
+    assert text.count(RULE_HEADING) == 1
+    assert text.index(PREVIOUS_HEADING) < text.index(RULE_HEADING)
+    assert text.index(RULE_HEADING) < text.index(NEXT_HEADING)
+
+
+@pytest.mark.parametrize("name", IN_SET)
+def test_plain_language_rule_names_each_document_kind_it_covers(name):
+    assert name in _rule_section()
+
+
+@pytest.mark.parametrize("name", OUT_SET)
+def test_plain_language_rule_names_each_document_kind_it_leaves_out(name):
+    assert name in _rule_section()
+
+
+def test_plain_language_rule_describes_the_section_and_its_limits():
+    section = _rule_section()
+    assert SECTION_HEADING in section
+    for line in SECTION_LINES:
+        assert line in section
+    assert "No answer needed." in section
+    assert "15 lines" in section
+
+
+def test_plain_language_rule_keeps_a_machine_readable_header_first():
+    section = _rule_section().lower()
+    assert "machine-readable header" in section
+    assert "first prose section" in section
+
+
+def test_plain_language_helper_sentence_is_in_the_helper_style():
+    assert HELPER_SENTENCE in HELPER_FILE.read_text(encoding="utf-8")
+
+
+@pytest.mark.parametrize("template", TEMPLATES)
+def test_plain_language_template_has_the_section_once_with_its_three_lines(template):
+    text = (ROOT / template).read_text(encoding="utf-8")
+    assert text.count(SECTION_HEADING) == 1, f"{template}: heading count"
+    section = _plain_section(text)
+    for line in SECTION_LINES:
+        assert line in section, f"{template}: {line}"
+
+
+def test_plain_language_reflect_template_keeps_its_machine_header_before_the_section():
+    text = (ROOT / TEMPLATES[2]).read_text(encoding="utf-8")
+    header_end = text.index("```", text.index("```yaml") + 3)
+    assert header_end < text.index(SECTION_HEADING)


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds one new test file, tests/commands/test_plain_language_rule.py, and one evidence file, the task package's artifacts/red-run.txt (path /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/red-run.txt; it is not in the diff above, read it from that path). No existing symbol is renamed, deleted or given a new signature. The red run was made on the unedited tree: `uv run pytest tests/commands/test_plain_language_rule.py -k plain_language -q` gave 22 failed. Extras: `uv run ruff check` passes on the test file; the tests are meant to fail until Tasks 9, 10, 12 and 13 land (the plan says so), so there is no green test run for this task.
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
