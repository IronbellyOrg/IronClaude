f482d944c1d3fbe4bdf78ca561a7de07d410b06f
Review one task for spec compliance.

Task brief: ## Task 7: Correct the stage block docstring and comment in route_floor.py

In `src/superclaude/cli/issue_pipeline/route_floor.py`, edit the docstring of `stage_of_prompt`: replace `so only the block that the code rendered counts` by text that says any line `Stage: <stage>. ` in the prompt counts, that the function cannot tell a line the render step wrote from one added by hand, and that a hand-edited prompt therefore exempts the claim (source section 2, item 1). Edit the comment above `_STAGE_BLOCK` (`A rendered stage block of templates/launch-prompt.md (the code writes it, never the agent).`) so it no longer says the agent never writes it. No regular expression and no behavior changes.

AC ids (T7):
T7.AC1: The docstring and the comment match the behavior of `stage_of_prompt` and `decide` (the stage exemption at the start of `decide`).
T7.AC2: `uv run pytest tests/issue_pipeline/test_route_floor.py` passes unchanged, including the tests that call `stage_of_prompt` and `decide` with a launch prompt text.
Global constraints: - Option B of the source decides item 1: no rendered marker line is added; the guarantee text and a docstring say that a hand-edited `Stage:` line exempts the claim.
- The stage text of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` stays unchanged for stage claims (owner decision 1 of issue 1083).
- Edit only `src/superclaude/` and `tests/` files named by a task, then refresh the gitignored `.claude/` mirror with `make sync-dev`; stage nothing under `.claude/`.
- The finished plan package of issue 1083 is not edited: items 2 and 4 are closed with the reasons in section 4 of `./source.md` (its items 2 and 4).
- No installed primitive gains a `src/superclaude/...` path.
- Keep the existing wording that tests pin: `an agent started outside `launch``, `a typed `--stage``, `--pipeline none`, `a misjudged type or complexity`, `does not follow `next-steps.md` in order`, and the H6 rule that the step names `adopt-create` and never names `full-submit`.
Start sha: f482d944c1d3fbe4bdf78ca561a7de07d410b06f
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/route_floor.py b/src/superclaude/cli/issue_pipeline/route_floor.py
index a82c6aa59..a7fbb15c2 100644
--- a/src/superclaude/cli/issue_pipeline/route_floor.py
+++ b/src/superclaude/cli/issue_pipeline/route_floor.py
@@ -89,7 +89,8 @@ _SUMMARY_TYPE = re.compile(r"^- Type: (feature|bug)(?=\s|$)", re.MULTILINE)
 _SUMMARY_COMPLEXITY = re.compile(
     r"^- Complexity: (simple|medium|complex)(?=\s|$)", re.MULTILINE
 )
-# A rendered stage block of templates/launch-prompt.md (the code writes it, never the agent).
+# A stage block line of templates/launch-prompt.md. The render step writes it for a stage
+# claim; a line typed by hand reads the same, and nothing here can tell the two apart.
 _STAGE_BLOCK = re.compile(
     r"^Stage: (research|spec|plan|implement|debug)\. ", re.MULTILINE
 )
@@ -207,7 +208,9 @@ def stage_of_prompt(launch_prompt_text: str | None) -> str | None:
     """The stage of a rendered ``Stage: <stage>. `` block of the launch prompt, else ``None``.
 
     The ``--stage`` option of the CLI is never an input: Wave 8 always passes a stage (its
-    default is ``plan``), so only the block that the code rendered counts.
+    default is ``plan``), so only a ``Stage: <stage>. `` line in the prompt counts. The
+    function cannot tell a line that the render step wrote from one added by hand, so a
+    launch prompt edited by hand to hold such a line exempts the claim the same way.
     """
     if not launch_prompt_text:
         return None

Codegraph context:
index_state=fresh checked_at=2026-12-04T06:20:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1108 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1108
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none. Only a comment and a docstring changed; stage_of_prompt callers (decide in route_floor.py, tests/issue_pipeline/test_route_floor.py) see no behavior change (codegraph_callers not needed for text-only edits; Grep over src and tests).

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
