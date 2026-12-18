1ee61b4e79c27b5f7a776cc645006c6b7b4f9232
Review one task for spec compliance.

Task brief: ## Task 11: Keep the style and the module equal with a test (owner switch D2)

Depends on: Task 9, Task 6

Add to `tests/cli/test_ask_format.py` a test that reads the four labelled lines (`Keys:`, `Categories:`, `Authority labels:`, `Reserved for issues 917 and 989:`) between `<!-- ask-format:begin -->` and `<!-- ask-format:end -->` in the file that holds the ask block prose (the D2-a path is `src/superclaude/output-styles/pragmatic.md`; keep the path in one constant) and asserts they equal `BLOCK_KEYS`, `CATEGORIES`, `AUTHORITY_LABELS` and `RESERVED_KEYS` of `src/superclaude/cli/sweep/ask_format.py`, in order. Do not widen `tests/skills/test_turn_end_marker.py`; its docstring excludes core documents on purpose.

Acceptance criteria:
- The test passes, and changing one token in the module or in the prose on a scratch copy makes it fail.
- Callers and dependents: no other test reads the comment pair; `tests/skills/test_turn_end_marker.py` is unchanged and green.

AC ids (source order):
T11.AC1: The test passes, and changing one token in the module or in the prose on a scratch copy makes it fail.
T11.AC2: Callers and dependents: no other test reads the comment pair; `tests/skills/test_turn_end_marker.py` is unchanged and green.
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
Start sha: 1ee61b4e79c27b5f7a776cc645006c6b7b4f9232
Diff against the start snapshot: diff --git a/tests/cli/test_ask_format.py b/tests/cli/test_ask_format.py
index 5375c7ac7..a5c29a11d 100644
--- a/tests/cli/test_ask_format.py
+++ b/tests/cli/test_ask_format.py
@@ -10,6 +10,8 @@ from superclaude.cli.sweep import ask_format as af
 
 ROOT = Path(__file__).resolve().parents[2]
 MODULE = ROOT / "src" / "superclaude" / "cli" / "sweep" / "ask_format.py"
+# owner switch D2: the file that holds the ask block prose (the recommended D2-a answer is the output style)
+PROSE_FILE = ROOT / "src" / "superclaude" / "output-styles" / "pragmatic.md"
 
 
 def block(**over):
@@ -500,3 +502,34 @@ def test_module_imports_only_the_standard_library_names_it_may_use():
         "typing",
     }, names
     assert not names & {"os", "subprocess", "click", "shutil"}
+
+
+# ---- the prose and the module name the same tokens (design section 6, FR-062) --------------------------
+
+
+def _prose_lines():
+    """The four labelled lines between the comment pair, as {label: [tokens in order]}."""
+    text = PROSE_FILE.read_text(encoding="utf-8")
+    assert text.count("<!-- ask-format:begin -->") == 1
+    assert text.count("<!-- ask-format:end -->") == 1
+    between = text.split("<!-- ask-format:begin -->", 1)[1].split(
+        "<!-- ask-format:end -->", 1
+    )[0]
+    found = {}
+    for label in (
+        "Keys:",
+        "Categories:",
+        "Authority labels:",
+        "Reserved for issues 917 and 989:",
+    ):
+        line = next(ln for ln in between.splitlines() if ln.startswith(label))
+        found[label] = [t.strip() for t in line[len(label) :].split(",")]
+    return found
+
+
+def test_the_prose_names_the_same_keys_categories_labels_and_reserved_keys_as_the_module():
+    found = _prose_lines()
+    assert found["Keys:"] == list(af.BLOCK_KEYS)
+    assert found["Categories:"] == list(af.CATEGORIES)
+    assert found["Authority labels:"] == list(af.AUTHORITY_LABELS)
+    assert found["Reserved for issues 917 and 989:"] == list(af.RESERVED_KEYS)


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds a constant `PROSE_FILE` and one test function (with a helper `_prose_lines`) to tests/cli/test_ask_format.py; no existing symbol of that file changes. Dependents: a Grep of src/ and tests/ for `ask-format:begin` finds only the prose file src/superclaude/output-styles/pragmatic.md (line 127) and this test file, so no other test reads the comment pair. tests/skills/test_turn_end_marker.py is unchanged (empty git diff) and passes. Extras: `uv run ruff check tests/cli/test_ask_format.py` passes; `uv run pytest tests/cli/test_ask_format.py tests/skills/test_turn_end_marker.py -q` gives 63 passed. Scratch mutation run on copies under /tmp/sc-implement-review/mut11/ (the repository files were not touched): changing the token `fact` to `facts` on the `Categories:` line of a copy of the prose file makes the new test fail (1 failed).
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
