89eb6a48a9443b1ed693f6c6bf05018df5cc69c0
Review one task for spec compliance.

Task brief: ## Task 13: Update the command-file tests

Depends on: Task 12

Covers: REQ-1088003, REQ-1088005

In `tests/commands/test_closeout_command.py`: change `OPTION_ROWS` to `["<PR>", "--issue", "--dispatch"]` and rename `test_options_table_lists_exactly_the_four_arguments` to say three; change the expected `argument-hint` in `test_frontmatter_fields` to `"<PR> [--issue <N>] [--dispatch <id>]"`; remove the `--entry-key` rule string from the `test_stop_rules_come_before_activation` tuple; add `test_entry_key_option_is_gone` asserting that `--entry-key` and `--issue-open` appear in neither the command file, `SKILL.md`, nor their `plugins/superclaude/` twins, and that the STOP rules paragraph still lists "an unknown flag", which covers `--entry-key`. Keep the byte-mirror test as it is.

Acceptance criteria:
- `uv run pytest tests/commands/test_closeout_command.py` passes.
- The new test fails if `--entry-key` is put back in the option table or the argument-hint.

AC ids (source order):
T13.AC1: `uv run pytest tests/commands/test_closeout_command.py` passes.
T13.AC2: The new test fails if `--entry-key` is put back in the option table or the argument-hint.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: 89eb6a48a9443b1ed693f6c6bf05018df5cc69c0
Diff against the start snapshot: diff --git a/tests/commands/test_closeout_command.py b/tests/commands/test_closeout_command.py
index 77ff95b69..6ed13f1c0 100644
--- a/tests/commands/test_closeout_command.py
+++ b/tests/commands/test_closeout_command.py
@@ -11,7 +11,7 @@ ROOT = Path(__file__).resolve().parents[2]
 COMMAND = ROOT / "src/superclaude/commands/closeout.md"
 SKILL = ROOT / "src/superclaude/skills/sc-closeout-protocol/SKILL.md"
 
-OPTION_ROWS = ["<PR>", "--issue", "--dispatch", "--entry-key"]
+OPTION_ROWS = ["<PR>", "--issue", "--dispatch"]
 FORBIDDEN_OPTIONS = ["--repo", "--dry-run", "--close", "--unattended"]
 
 
@@ -54,16 +54,33 @@ def test_frontmatter_fields():
     assert fields["complexity"]
     assert "mcp-servers" in fields
     assert "personas" in fields
-    assert (
-        fields["argument-hint"]
-        == '"<PR> [--issue <N>] [--dispatch <id>] [--entry-key <key>]"'
-    )
+    assert fields["argument-hint"] == '"<PR> [--issue <N>] [--dispatch <id>]"'
 
 
-def test_options_table_lists_exactly_the_four_arguments():
+def test_options_table_lists_exactly_the_three_arguments():
     assert _options_first_cells() == OPTION_ROWS
 
 
+def test_entry_key_option_is_gone():
+    """The owner dropped the work report entry step (issue 1088): no flag for it."""
+    plugins = ROOT / "plugins/superclaude"
+    files = [
+        COMMAND,
+        SKILL,
+        plugins / "commands/closeout.md",
+        plugins / "skills/sc-closeout-protocol/SKILL.md",
+    ]
+    for path in files:
+        text = path.read_text(encoding="utf-8")
+        for flag in ("--entry-key", "--issue-open"):
+            assert flag not in text, f"{flag} in {path.relative_to(ROOT)}"
+    # An unknown flag already prints the usage block and writes nothing.
+    text = _text()
+    stops = text.index("## STOP rules")
+    rules = text[stops : text.index("\n## ", stops + 1)]
+    assert "an unknown flag" in rules
+
+
 def test_no_forbidden_option_is_listed():
     cells = _options_first_cells()
     for flag in FORBIDDEN_OPTIONS:
@@ -82,7 +99,6 @@ def test_stop_rules_come_before_activation():
         "an unknown flag",
         "a flag with no value",
         "a repeated flag",
-        "an `--entry-key` that holds anything but letters, digits, `_`, `.` and `-`",
     ):
         assert rule in rules
     assert "usage block" in rules and "no write" in rules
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
