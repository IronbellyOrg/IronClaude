1bee6c3c4b2c96a17f0d9fd31b7bdbfdbbe43113
Review one task for spec compliance.

Task brief: ## Task 8: Add the round arguments and validation to render_prompt

Depends on: Task 7

Before editing, render the same matrix as in Task 7 and save it to `./artifacts/t8-before-render.txt`; the second acceptance bullet compares against that file.

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, function `render_prompt` (lines 853-889), add keyword arguments `round_no: int = 1` and `prior_prs: tuple[int, ...] = ()`. Validate as in source section 4.2: `round_no` an `int` and not a `bool`, at least 1, no upper bound and no cap constant; round 1 takes no prior pull requests and round 2 or more takes at least one; each prior an `int` and not a `bool`, at least 1, no repeats. Raise `ValueError` with the fixed details `bad round` or `bad prior pull requests` and never the input. Select the block list as in source section 4.2 (`round` after the level block and before `submit`, only when `round_no >= 2`). Replace `<ROUND>` and `<PRS>` only inside the `round` block body, before the blocks are joined, writing the priors in the given order as `#21, #15`. Keep the final replacement of `<N>` and `<R>`. Update the docstring. Its only caller is `cmd_prompt` (line 908); the two direct callers in `tests/skills/test_issue_protocol.py` (`_render` and the stage-refusal test, found by name: Task 7 moved them down by one line) pass six positional arguments and must keep working.

Acceptance criteria (ids as written here):
T8.AC1: T1, T8, T9, T11, T12, T13, T15 and T16 pass, and the direct-call part of T10 passes.
T8.AC2: A call with the six existing positional arguments returns exactly the text in the matching render of `./artifacts/t8-before-render.txt` (`_render` based tests in `tests/skills/test_issue_protocol.py` pass unedited).
T8.AC3: Validation details contain no input text.
T8.AC4: The docstring of `render_prompt` states that a caller passes `round_no` of 2 or more only after the person has re-approved (the "Re-approval" paragraph of the spec).
Global constraints: - Plan A of the source is the design to build: the owner answered R7 (accept the scope cut) yes and R2 (ship the round renderer) yes in chat on 2026-12-01 (source section 8). The other rulings keep the spec's defaults.
- Every sentence of prompt text is normative in `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec"): section 5.1 (Secrets), 5.2 (the six `submit` steps), 5.2a (the Fixes or Refs sentence), 5.3 (the skill sentence) and section 6 (the `round` block). Copy the fenced text byte for byte. Add no wording of your own. Use plain punctuation: no em dashes and no en-dash ranges.
- Edit only files under `src/superclaude/` and `tests/`, apart from the files a task writes to its own `./artifacts/` folder. The `.claude/` copies are produced by `make sync-dev` and are never edited by hand.
- Do not change `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py` or `tests/issue_pipeline/test_brief.py` (source section 4.4 and test T18).
- No issue text may reach a prompt. The only slots are `<N>` and `<R>` everywhere, plus `<ROUND>` and `<PRS>` inside the `round` block only. The literal `<K>` in the `worktree` block of `launch-prompt.md` (line 27) is left untouched.
- Step 1 of the `submit` block (the `gh pr list --repo <R> --head <branch> --state all` step, line 39 today) stays byte-identical, so `test_pr425`, `test_st12` and its classification key keep their text.
- The `launch` subcommand of `orca_worktree.py` and the keep logic of `cmd_prompt` (lines 893-905) are not changed.
- Run Python and tests with `uv run`. This run makes no commit, no push and no pull request; the owner opens the pull request.
- Run the tasks in numeric order. A `Depends on:` line names only the minimum a task needs, not the order.
- Every line number in this plan is a line of the file as it is committed before Task 1. Once an earlier task has edited the same file, find the text, not the number: Task 2 moves the lines of `launch-prompt.md` below line 22 down by two, Task 7 moves the lines of `tests/skills/test_issue_protocol.py` below line 309 down by one, and Task 8 moves the lines of `orca_worktree.py` below line 853.
- If an acceptance check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/`; never weaken a test to make a check pass.
Start sha: 1bee6c3c4b2c96a17f0d9fd31b7bdbfdbbe43113
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 379dab516..aa23560dd 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -850,6 +850,11 @@ LEVEL_BLOCKS = {
 }
 
 
+def _whole_number(value: object) -> bool:
+    """A whole number of at least 1; a ``bool`` is not one."""
+    return isinstance(value, int) and not isinstance(value, bool) and value >= 1
+
+
 def render_prompt(
     template: str,
     level: str,
@@ -857,8 +862,10 @@ def render_prompt(
     number: int,
     repo: str,
     stage: str | None = None,
+    round_no: int = 1,
+    prior_prs: tuple[int, ...] = (),
 ) -> str:
-    """Keep ``common``, the level block, ``submit``, the stage block and ``result``.
+    """Keep ``common``, the level block, ``round``, ``submit``, the stage block and ``result``.
 
     The stage block is the stage's own (``research`` or ``spec``); ``plan`` is the
     ``plan`` block at level ``worktree`` (stop at the tasklist) and ``planfull`` at
@@ -871,21 +878,51 @@ def render_prompt(
     Markers and every other block are dropped. ``<N>`` becomes the issue number and
     ``<R>`` the origin repository (validated as ``owner/repo`` by the argument
     parser, so it carries no markup).
+
+    From round 2 on, the ``round`` block follows the level block: ``<ROUND>`` becomes
+    ``round_no`` and ``<PRS>`` the ``prior_prs`` in the order given (``#21, #15``);
+    both are replaced only inside that block. A call without these arguments renders
+    exactly as before. ``round_no`` is a whole number of at least 1 with no upper
+    bound; round 1 takes no ``prior_prs`` and round 2 or more takes at least one, each
+    a whole number of at least 1 and none repeated. Anything else raises
+    ``ValueError`` with a fixed detail (``bad round`` or ``bad prior pull requests``)
+    that never repeats the input. A caller passes ``round_no`` of 2 or more only after
+    the person has re-approved the next round (the "Re-approval" rule of the C9 spec);
+    the loop that enforces that rule is not here.
     """
     if stage is not None and stage not in STAGES:
         raise ValueError(f"unknown stage: {stage}")
+    if not _whole_number(round_no):
+        raise ValueError("bad round")
+    if (
+        not isinstance(prior_prs, (tuple, list))
+        or not all(_whole_number(pr) for pr in prior_prs)
+        or len(set(prior_prs)) != len(prior_prs)
+        or (round_no == 1) != (len(prior_prs) == 0)
+    ):
+        raise ValueError("bad prior pull requests")
     parts = BLOCK_MARKER.split(template)  # [preamble, name, body, name, body, ...]
     blocks = dict(zip(parts[1::2], parts[2::2]))
     stage_block = (
         [] if stage is None else [LEVEL_BLOCKS.get(stage, {}).get(level, stage)]
     )
     wanted = (
-        ["common", level] + (["submit"] if submit else []) + stage_block + ["result"]
+        ["common", level]
+        + (["round"] if round_no >= 2 else [])
+        + (["submit"] if submit else [])
+        + stage_block
+        + ["result"]
     )
     missing = [name for name in wanted if name not in blocks]
     if missing:
         raise ValueError(f"template has no block: {', '.join(missing)}")
-    text = "\n\n".join(blocks[name].strip() for name in wanted) + "\n"
+    bodies = {name: blocks[name].strip() for name in wanted}
+    if "round" in bodies:
+        prs = ", ".join(f"#{pr}" for pr in prior_prs)
+        bodies["round"] = (
+            bodies["round"].replace("<ROUND>", str(round_no)).replace("<PRS>", prs)
+        )
+    text = "\n\n".join(bodies[name] for name in wanted) + "\n"
     return text.replace("<N>", str(number)).replace("<R>", repo)
 
 

Codegraph context
index_state: fresh
checked_at: 2026-12-01T07:57:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: dependents of render_prompt outside the touched set (codegraph_callers, confirmed by Grep and Read): cmd_prompt in the same file (src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py) is its only production caller and passes six positional arguments, so it keeps the new defaults until Task 9; tests/skills/test_issue_protocol.py calls it through _render and in the stage-refusal test with six positional arguments; tests/skills/test_launch_prompt_handoff.py calls it directly (the round tests); tests/skills/test_issue_orca_worktree.py reaches it through the prompt command.
Task-owned evidence (read them yourself; task artifacts, not retry files) under .dev/tasks/to-do/TASK-WF-design-20261201-072839/: ./artifacts/t8-checks.log (ruff result, the equality of the 24 no-round renders to ./artifacts/t8-before-render.txt, the pytest summary of five files, and the point where T10 fails: line 316 of tests/skills/test_launch_prompt_handoff.py, the command-line combination cases that need the Task 9 flags) and ./artifacts/t8-before-render.txt (the 24 renders saved before this task's first edit).
Expected state at the end of this task: the round tests pass except T10 as a whole (its direct-call and exit-2 parts pass; its last loop needs the flags of Task 9) and T14 (needs the flags of Task 9).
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
