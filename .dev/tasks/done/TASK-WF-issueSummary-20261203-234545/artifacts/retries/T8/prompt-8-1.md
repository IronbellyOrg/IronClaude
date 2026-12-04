708ba3cd151c4f726d9e5e47094adabecb6fb3fe
Review one task for spec compliance.

Task brief: Task 8 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-823/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/TASK-WF-issueSummary-20261203-234545.md (lines 122 to 131; read them there). Task 8: "Add a pin test for the settled runbook wording and run the documentation and watcher tests". Body, verbatim: Create `tests/docs/test_watcher_runbook_unified.py` in the style of `tests/docs/test_watcher_docs_wording.py` (a `_REPO` path, a `_text` helper, plain asserts). It asserts, on `docs/designs/issue-watcher-setup.md`: the strings "tracked as item W15", "neither accepts nor fixes it" and "`enabled` changes to `true` only in section 8.6" are absent; the heading that holds the automatic path appears before the heading `## 2. The configuration file`, and the text between the start of the file and that heading names `run-all` and `first-run.txt`; section 1.4 names `run-all`; and the headings `### 8.5 The live-test record`, `### 14.1 The live test (follow-up FU-1)` and `### 14.2 Permissions of the launched session` still exist, so the anchors cited by other files hold.
AC ids, in source order (verbatim):
- T8.AC1: `uv run pytest tests/docs/test_watcher_runbook_unified.py tests/docs/test_watcher_docs_wording.py` passes, and the first test file fails when the stale "neither accepts nor fixes it" sentence is put back.
- T8.AC2: `uv run pytest tests/issue_watch/ tests/docs/` passes with no test that passed before the change failing now.
- T8.AC3: `make lint` reports no new finding for the added test file.
Facts for the reviewer. (1) Run results on this tree: `uv run pytest tests/docs/test_watcher_runbook_unified.py tests/docs/test_watcher_docs_wording.py` printed "13 passed"; `uv run pytest tests/issue_watch/ tests/docs/` printed "4082 passed in 42.74s" (no failure, so no test that passed before can be failing now); `make lint` printed "All checks passed!" and `uv run ruff format --check tests/docs/test_watcher_runbook_unified.py` printed "1 file already formatted". (2) Mutation checks were run without touching the runbook: with the module's `_text` patched to append "this runbook neither accepts nor fixes it." the stale-string test raised AssertionError ("mutation caught"); with the automatic-path heading moved after `## 2. The configuration file` the ordering test raised AssertionError. (3) The runbook headings the test pins are: `### 0.1 The automatic path` (line 11), `## 2. The configuration file`, `### 1.4 The watcher's own check`, `### 8.5 The live-test record`, `### 14.1 The live test (follow-up FU-1)`, `### 14.2 Permissions of the launched session`; read the runbook to confirm. (4) Judge only the new test file (shown in full below as a new file).
Global constraints: the plan's `## Constraints` section, lines 17 to 26 of the plan file named in the task brief (read them there, and the runbook-file rule of its scope bullet; a quote you cite as a breach must be byte-present in that section or in the task text above).
Start sha: 708ba3cd151c4f726d9e5e47094adabecb6fb3fe
Diff against the start snapshot: Touched file of this task (created; not in the start snapshot): `tests/docs/test_watcher_runbook_unified.py`. Read the real file from disk. Its full contents, as a new-file diff:

(new file, not in the start snapshot: tests/docs/test_watcher_runbook_unified.py; full contents follow)
diff --git a/tests/docs/test_watcher_runbook_unified.py b/tests/docs/test_watcher_runbook_unified.py
new file mode 100644
index 000000000..37384fee8
--- /dev/null
+++ b/tests/docs/test_watcher_runbook_unified.py
@@ -0,0 +1,72 @@
+"""Pin the settled wording of the owner runbook (issue 823, decision 2 option A): the automatic path
+leads, the old "sections 14.1 and 17 disagree" notes are gone, and the headings that other files link
+to still exist."""
+
+from pathlib import Path
+
+import pytest
+
+_REPO = Path(__file__).resolve().parents[2]
+_RUNBOOK = "docs/designs/issue-watcher-setup.md"
+_AUTOMATIC_PATH_HEADING = "### 0.1 The automatic path"
+_CONFIG_HEADING = "## 2. The configuration file"
+_COMMANDS_HEADING = "### 1.4 The watcher's own check"
+
+
+def _text(rel: str) -> str:
+    return (_REPO / rel).read_text(encoding="utf-8")
+
+
+def _section(text: str, heading: str) -> str:
+    """The text from ``heading`` (a whole line) to the next heading of the same or a higher level."""
+    lines = text.splitlines()
+    level = len(heading) - len(heading.lstrip("#"))
+    body = []
+    in_fence = False
+    for line in lines[lines.index(heading) + 1 :]:
+        if line.startswith("```"):
+            in_fence = not in_fence
+        hashes = len(line) - len(line.lstrip("#"))
+        if not in_fence and 0 < hashes <= level and line[hashes : hashes + 1] == " ":
+            break
+        body.append(line)
+    return "\n".join(body)
+
+
+@pytest.mark.parametrize(
+    "stale",
+    [
+        "tracked as item W15",
+        "neither accepts nor fixes it",
+        "`enabled` changes to `true` only in section 8.6",
+    ],
+)
+def test_runbook_no_longer_carries_the_contradiction_notes(stale):
+    assert stale not in _text(_RUNBOOK)
+
+
+def test_automatic_path_comes_before_the_hand_steps():
+    text = _text(_RUNBOOK)
+    lines = text.splitlines()
+    assert _AUTOMATIC_PATH_HEADING in lines
+    assert _CONFIG_HEADING in lines
+    assert lines.index(_AUTOMATIC_PATH_HEADING) < lines.index(_CONFIG_HEADING)
+    lead = text[: text.index(_CONFIG_HEADING)]
+    assert "run-all" in lead
+    assert "first-run.txt" in lead
+
+
+def test_command_list_names_run_all():
+    assert "run-all" in _section(_text(_RUNBOOK), _COMMANDS_HEADING)
+
+
+@pytest.mark.parametrize(
+    "heading",
+    [
+        "### 8.5 The live-test record",
+        "### 14.1 The live test (follow-up FU-1)",
+        "### 14.2 Permissions of the launched session",
+    ],
+)
+def test_headings_that_other_files_link_to_still_exist(heading):
+    assert heading in _text(_RUNBOOK).splitlines()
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
