c7f5a6e68ce0ccebe7cd7ffbdaea96d32f74b70e
Review one task for spec compliance.

Task brief: (Task 9 of the plan; AC ids T9.AC1, T9.AC2, ... in order of the Acceptance criteria list)
## Task 9: Make the launch prompt level-aware, add the implement block and the stage-start file rules

Depends on: Task 8

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. Split the plan block (line 45) as the debug blocks are split: `plan` (levels none and worktree: stop at the tasklist package, never run `/sc:implement` or `/task`) and `planfull` (levels full and full submit: after the tasklist package exists continue with the implement step of the chain). Add an `implement` block: at levels full and full submit run `/sc:implement` on the located tasklist through the Skill tool, treating Status Implement plus the issue's approval as the owner's go, and write `blocked` when the locator finds none or several; at level worktree the agent runs no implement step itself (the guard would refuse it): after the locator found one tasklist it writes `continue.md` (one line `continue: implement`) in `.dev/issues/<N>/`, prints the tasklist path and the words `Waiting for the coordinator`, and waits. Extend the worktree block (lines 22 to 25) with that exception and with this one: at level worktree the plan stage writes `result.md` before it prints any wait line, and has no wait for implementation approval beyond the written result (M-05). Add to the `common` block: at the start of every stage, including a stage a person tells the agent in the session to begin, delete `.dev/issues/<N>/result.md` if it exists and write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>`. Edit `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: `STAGES` (line 757) gets `implement`; `render_prompt` (line 760) chooses `plan` or `planfull` and `implement` by level the way it chooses `debugworktree` or `debugfull` (lines 782 to 788), and its docstring says so; the `--stage` argument choices (line 1918) follow `STAGES`. Update `tests/skills/test_issue_orca_worktree.py` for the blocks and the argparse choices.

Acceptance criteria:
- A rendered prompt for `--level full --stage plan` and `--level full --submit --stage plan` contains the continue-to-implement text and not the unconditional prohibition; `--level worktree --stage plan` still contains the prohibition.
- `--level worktree --stage implement` renders `common`, `worktree`, `implement`, `result` in that order and tells the agent to write `continue.md` and wait; `--level full --stage implement` tells it to run `/sc:implement`.
- Every rendered prompt tells the agent to delete a stale `result.md` and write `stage.md` at stage start and still forbids it to post, label or change a Project field; `tests/skills/test_issue_orca_worktree.py` passes and `make verify-sync` shows no drift after `make sync-dev`.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: c7f5a6e68ce0ccebe7cd7ffbdaea96d32f74b70e
Diff against the start snapshot:
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index d010b0e88..492571cfa 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -754,7 +754,13 @@ def cmd_worktree(args: argparse.Namespace) -> int:
 BLOCK_MARKER = re.compile(r"^<!-- block:([a-z]+) -->[ \t]*$", re.M)
 
 
-STAGES = ("research", "spec", "plan", "debug")
+STAGES = ("research", "spec", "plan", "implement", "debug")
+# Stages whose block depends on the level; every other stage uses the block of its name.
+LEVEL_BLOCKS = {
+    "plan": {"worktree": "plan", "full": "planfull"},
+    "implement": {"worktree": "implementworktree", "full": "implementfull"},
+    "debug": {"worktree": "debugworktree", "full": "debugfull"},
+}
 
 
 def render_prompt(
@@ -767,9 +773,13 @@ def render_prompt(
 ) -> str:
     """Keep ``common``, the level block, ``submit``, the stage block and ``result``.
 
-    The stage block is the stage's own (``research``, ``spec`` or ``plan``), or for
-    ``debug`` the ``debugworktree`` block at level ``worktree`` (no ``--fix``) and
-    ``debugfull`` at level ``full`` with or without ``--submit`` (with ``--fix``).
+    The stage block is the stage's own (``research`` or ``spec``); ``plan`` is the
+    ``plan`` block at level ``worktree`` (stop at the tasklist) and ``planfull`` at
+    level ``full`` (continue with the implement step); ``implement`` is
+    ``implementworktree`` (write ``continue.md`` and wait for the coordinator) or
+    ``implementfull`` (run ``/sc:implement``); ``debug`` is the ``debugworktree``
+    block at level ``worktree`` (no ``--fix``) and ``debugfull`` at level ``full``
+    (with ``--fix``). Level ``full`` covers a run with or without ``--submit``.
     ``result`` is always last: the launched agent's final step is its result file.
     Markers and every other block are dropped. ``<N>`` becomes the issue number and
     ``<R>`` the origin repository (validated as ``owner/repo`` by the argument
@@ -780,11 +790,7 @@ def render_prompt(
     parts = BLOCK_MARKER.split(template)  # [preamble, name, body, name, body, ...]
     blocks = dict(zip(parts[1::2], parts[2::2]))
     stage_block = (
-        []
-        if stage is None
-        else [("debugfull" if level == "full" else "debugworktree")]
-        if stage == "debug"
-        else [stage]
+        [] if stage is None else [LEVEL_BLOCKS.get(stage, {}).get(level, stage)]
     )
     wanted = (
         ["common", level] + (["submit"] if submit else []) + stage_block + ["result"]
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index 0381353a8..b9c52d041 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -1,8 +1,10 @@
 <!--
-Template of `launch-prompt.md` (claim Wave 5). Four blocks, each opened by a marker
+Template of `launch-prompt.md` (claim Wave 5). Each block is opened by a marker
 line of the form `block:<name>` inside an HTML comment. `orca_worktree.py prompt`
 keeps `common` plus the level block (`worktree` or `full`), plus `submit` when
-`--submit` was passed, drops every other block and every marker line, and replaces
+`--submit` was passed, plus the stage block (`plan` or `planfull`, `implementworktree`
+or `implementfull`, `debugworktree` or `debugfull`, chosen by level) when `--stage`
+was passed, then `result`; it drops every other block and every marker line, and replaces
 `<N>` with the issue number and `<R>` with the origin repository (`owner/repo`).
 Text before the first marker is dropped. Code, not the
 model, assembles the file, so a block cannot be paraphrased away.
@@ -19,11 +21,15 @@ Never merge anything, and never push to `master` or `main`.
 
 Only the coordinator writes to an issue, a label or a Project. You never post an issue comment, never change an issue, a label or a Project field, and never run the coordinator's completion step; you report only through your result file (the last step below).
 
+At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/<N>/result.md` if it exists, then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.
+
 <!-- block:worktree -->
 Level: worktree. Follow the steps of `next-steps.md` up to the line `Plan boundary: after step <K>` (the number after `after step` is the last step you may run before a human approves). If the line reads `Plan boundary: before step 1`, there is nothing to run yet. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`.
 
 When the plan exists, print its path and the words `Waiting for approval`, then wait. A human approves only by running the printed implement command in this session, a prompt whose first line starts `/sc:implement`, `/sc:task` or `/task`. After that, run the remaining steps, still with no commit, no push and no `/sc:pr-submit`.
 
+Two exceptions. For the stage `plan`, write `.dev/issues/<N>/result.md` before you print any wait line; the stage has no wait for implementation approval beyond that written result. For the stage `implement`, you run no implement step yourself (the launch guard would refuse it); the `implement` block below says what to do instead.
+
 <!-- block:full -->
 Level: full. Run every step of `next-steps.md` through the last one; the `Plan boundary` line does not apply. Leave all changes in the working tree and stage nothing. Make no commit, push no branch and open no pull request, by any command or skill; if a step would do any of these, skip that part and say so. Finish by printing `git status --short`.
 
@@ -44,6 +50,15 @@ Stage: spec. Step 1 of `next-steps.md` is `/sc:design` when `issue-summary.md` h
 <!-- block:plan -->
 Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. Stop at the tasklist package it writes; never run `/sc:implement` or `/task` for this stage.
 
+<!-- block:planfull -->
+Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. When the tasklist package exists, do not stop: continue with the implement step of the chain in `next-steps.md`, which runs the tasklist locator it describes and then `/sc:implement`. At the start of that step, delete `.dev/issues/<N>/result.md` if it exists and write `.dev/issues/<N>/stage.md` with the one line `stage: implement`.
+
+<!-- block:implementworktree -->
+Stage: implement. You run no implement step yourself at this level. Run the tasklist locator of `next-steps.md`. When it finds none or several tasklists, write `.dev/issues/<N>/result.md` with outcome `blocked` and stop. When it finds exactly one, write `.dev/issues/<N>/continue.md` with exactly one line `continue: implement`, print the tasklist path and the words `Waiting for the coordinator`, then wait. The coordinator sends the `/sc:implement` instruction in this session.
+
+<!-- block:implementfull -->
+Stage: implement. Run the tasklist locator of `next-steps.md`. When it finds none or several tasklists, write `.dev/issues/<N>/result.md` with outcome `blocked` and stop. When it finds exactly one, run `/sc:implement` on that tasklist through the Skill tool. The issue's Status Implement and its approval are the owner's go for this step.
+
 <!-- block:debugworktree -->
 Stage: debug. Step 1 of `next-steps.md` is `/sc:troubleshoot` on `.dev/issues/<N>/issue-summary.md`, run without `--fix`. Report the cause and the next steps it proposes, then stop.
 
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index d8418bb32..036d78d7e 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -1123,13 +1123,20 @@ PROMPT_NOT_RUN = (
 
 
 def render(
-    tmp_path: Path, level: str, *, submit: bool = False, template: Path = TEMPLATE
+    tmp_path: Path,
+    level: str,
+    *,
+    submit: bool = False,
+    template: Path = TEMPLATE,
+    stage: str | None = None,
 ) -> tuple[subprocess.CompletedProcess[str], Path]:
-    out = tmp_path / f"launch-prompt-{level}-{submit}.md"
+    out = tmp_path / f"launch-prompt-{level}-{submit}-{stage}.md"
     args = ["prompt", "--template", str(template), "--level", level]
     args += ["--number", "302", "--repo", REPO, "--out", str(out)]
     if submit:
         args.append("--submit")
+    if stage:
+        args += ["--stage", stage]
     return run_script(*args, env=dict(os.environ)), out
 
 
@@ -1250,6 +1257,65 @@ def test_pr425_full_level_forbids_commit_push_and_pr_without_the_pinned_tokens(
         assert token not in full, token
 
 
+def stage_text(tmp_path: Path, level: str, stage: str, *, submit: bool = False) -> str:
+    proc, out = render(tmp_path, level, submit=submit, stage=stage)
+    assert proc.returncode == 0, proc.stderr
+    assert json.loads(proc.stdout)["status"] == "written"
+    return out.read_text()
+
+
+PLAN_PROHIBITION = "never run `/sc:implement` or `/task` for this stage"
+CONTINUE_TEXT = "continue with the implement step of the chain"
+
+
+def test_stage_plan_is_level_aware(tmp_path: Path) -> None:
+    for level, submit in (("full", False), ("full", True)):
+        text = stage_text(tmp_path, level, "plan", submit=submit)
+        assert CONTINUE_TEXT in text and PLAN_PROHIBITION not in text
+    worktree = stage_text(tmp_path, "worktree", "plan")
+    assert PLAN_PROHIBITION in worktree and CONTINUE_TEXT not in worktree
+    # M-05: the worktree plan stage writes result.md before any wait line.
+    assert (
+        "write `.dev/issues/302/result.md` before you print any wait line" in worktree
+    )
+
+
+def test_stage_implement_blocks_by_level(tmp_path: Path) -> None:
+    worktree = stage_text(tmp_path, "worktree", "implement")
+    order = [
+        "You were started by",
+        "Level: worktree.",
+        "Stage: implement.",
+        "Last step, after every other step",
+    ]
+    positions = [worktree.index(part) for part in order]
+    assert positions == sorted(positions)
+    assert "`continue: implement`" in worktree
+    assert "Waiting for the coordinator" in worktree
+    assert "run `/sc:implement` on that tasklist" not in worktree
+    full = stage_text(tmp_path, "full", "implement")
+    assert "run `/sc:implement` on that tasklist through the Skill tool" in full
+    assert "Level: full." in full and "continue: implement" not in full
+
+
+def test_every_stage_prompt_has_the_stage_start_rules(tmp_path: Path) -> None:
+    for level in ("worktree", "full"):
+        for stage in ("research", "spec", "plan", "implement", "debug"):
+            text = stage_text(tmp_path, level, stage)
+            assert "delete `.dev/issues/302/result.md` if it exists" in text
+            assert "`stage: <research|spec|plan|implement|debug>`" in text
+            assert "never post an issue comment" in text
+            assert "a Project field" in text
+            assert "<N>" not in text and "block:" not in text
+
+
+def test_stage_argument_choices_follow_stages(tmp_path: Path) -> None:
+    proc, _ = render(tmp_path, "full", stage="implement")
+    assert proc.returncode == 0
+    proc, _ = render(tmp_path, "full", stage="nonsense")
+    assert proc.returncode == 2
+
+
 # --- launch ------------------------------------------------------------------
 
 LAUNCH_OK = {"ok": True, "result": {"terminal": {"handle": "term_abc"}}}
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 95dd04202..8115cf9c1 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -300,6 +300,9 @@ LAUNCH_BLOCKS = [
     "research",
     "spec",
     "plan",
+    "planfull",
+    "implementworktree",
+    "implementfull",
     "debugworktree",
     "debugfull",
     "result",

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents outside the diff: tests/skills/test_issue_protocol.py (LAUNCH_BLOCKS edited, in diff), WORKER-CONTRACT/coordinator text (Task 14). Implementer disclosure: the plan says "an implement block"; the implementer split it into implementworktree and implementfull (as debug is split) and LEVEL_BLOCKS maps stages to level blocks; judge whether the AC wording "renders common, worktree, implement, result in that order" is met in substance.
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
