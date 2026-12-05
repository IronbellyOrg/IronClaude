fbdacee55c956bd0030ea5da1b78741ade8cf3d4
Review one task for spec compliance.

Task brief: 
## Task 12: Correct the rebuild module docstring

Edit `src/superclaude/cli/estimate/rebuild.py`, module docstring (lines 1 to 11): replace the run line at line 3 with ``Run from the repository root: ``uv run superclaude estimate rebuild <first snapshot id> [--rescan-transcripts] [--projects <folder>]``.`` (options at `src/superclaude/cli/estimate/cli.py` lines 67 to 81), qualify the existing sentence about reading the interval file of the first snapshot with "without `--rescan-transcripts`", and add one sentence: "With `--rescan-transcripts` the session transcripts are scanned again and the new interval file replaces the first snapshot's; every other input hash must still equal the first snapshot's (see `rebuild`)." Change no code.

Add `test_module_docstring_names_the_cli_and_the_rescan` (T-27) to `tests/estimate/test_rebuild.py`: `rebuild.__doc__` contains `uv run superclaude estimate rebuild` and `--rescan-transcripts` and no longer contains `.dev/estimation/tools/rebuild.py`.

Acceptance criteria:
- T12.AC1: `uv run pytest tests/estimate/test_rebuild.py -v` passes (the existing refusal tests unchanged) and the new test fails before the docstring edit.
- T12.AC2: `git diff src/superclaude/cli/estimate/rebuild.py` shows only docstring lines.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: fbdacee55c956bd0030ea5da1b78741ade8cf3d4
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/estimate/rebuild.py b/src/superclaude/cli/estimate/rebuild.py
index 9c1e788bb..685863de1 100644
--- a/src/superclaude/cli/estimate/rebuild.py
+++ b/src/superclaude/cli/estimate/rebuild.py
@@ -1,13 +1,14 @@
 """Rebuild a finished snapshot with the draft subsystem registry so every record carries ``subsystems`` (no network).
 
-Run from the repository root: ``uv run python -I .dev/estimation/tools/rebuild.py <first snapshot id>``.
+Run from the repository root: ``uv run superclaude estimate rebuild <first snapshot id> [--rescan-transcripts] [--projects <folder>]``.
 
-The rebuild reads raw pages, the survey files and the transcript interval file from the folders of the first snapshot
-(``dataset/<id>/`` and ``local/<id>/``), runs no acquisition, writes the rebuilt records into the pending folders,
+The rebuild reads raw pages, the survey files and, without ``--rescan-transcripts``, the transcript interval file from the
+folders of the first snapshot (``dataset/<id>/`` and ``local/<id>/``), runs no acquisition, writes the rebuilt records into the pending folders,
 computes the new identifier (the registry hash is one of its inputs), finalizes so the new records sit under it, and runs
 the table on the new snapshot. It copies none of its inputs: the new manifest names the first snapshot in
 ``input_snapshot`` and holds the same raw hashes, so the 69 MB raw folder stays in one place. The first snapshot is never
-written to.
+written to. With ``--rescan-transcripts`` the session transcripts are scanned again and the new interval file replaces the
+first snapshot's; every other input hash must still equal the first snapshot's (see ``rebuild``).
 """
 
 from __future__ import annotations
diff --git a/tests/estimate/test_rebuild.py b/tests/estimate/test_rebuild.py
index 9cec903ae..bc7049b47 100644
--- a/tests/estimate/test_rebuild.py
+++ b/tests/estimate/test_rebuild.py
@@ -225,3 +225,10 @@ def test_the_command_passes_the_projects_folder_only_with_the_flag(
     assert calls == [("f1", {"projects": None}), ("f1", {"projects": str(tmp_path)})]
     help_text = runner.invoke(estimate_group, ["rebuild", "--help"]).output
     assert "--rescan-transcripts" in help_text and "--projects DIRECTORY" in help_text
+
+
+def test_module_docstring_names_the_cli_and_the_rescan():
+    doc = rebuild.__doc__
+    assert "uv run superclaude estimate rebuild" in doc
+    assert "--rescan-transcripts" in doc
+    assert ".dev/estimation/tools/rebuild.py" not in doc


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep `rebuild.__doc__` and `tools/rebuild.py` over src, tests, docs): the task changes only the module docstring of src/superclaude/cli/estimate/rebuild.py (comment text; no code line, signature or behaviour changed) and adds one static test. The only reader of the docstring is the new test (`rebuild.__doc__`). The existing refusal tests in tests/estimate/test_rebuild.py are unchanged and the whole file passes (9 passed); before the docstring edit the new test failed and the other 8 passed. The CLI options named in the new run line (`--rescan-transcripts`, `--projects`) are those of src/superclaude/cli/estimate/cli.py lines 67-81, read before writing.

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
