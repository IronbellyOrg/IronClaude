42c42baaf236f66e0ed9f38ba74a9573abbde517
Review one task for spec compliance.

Task brief: ## Task 1: Add start_refusal and use it in cmd_launch and cmd_enforce

Source section 3 (item 7). In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, add `start_refusal(source: Path, wt: Path, number: int) -> str | None` directly after `route_floor_refusal`; it returns `stale_prompt(source, wt, number) or route_floor_refusal(wt, number)`. In `cmd_launch`, replace the two consecutive checks (the `stale_prompt` call and the `route_floor_refusal` call with their comment) by one call to `start_refusal`, keeping the refusal shape `finish(launch_result("failed", [(failed, text)]))`, the order (stale prompt first, then route floor) and the comment that the check reads the worktree copies. In `cmd_enforce`, replace the `stale_prompt` call by `start_refusal` and build the refusal the same way as today (`launch_result("failed", [("W-LAUNCH-FAILED", text)])`, `layers` null). Update the `cmd_enforce` docstring and its inline comment to say it also runs the route floor check and still writes no pending record, no launch entry and no `launch-result.json`. `stale_prompt` and `route_floor_refusal` have no other caller than these two commands, so no other file changes.

AC ids (T1):
T1.AC1: `start_refusal` exists once in `orca_worktree.py`; `stale_prompt(` and `route_floor_refusal(` are called nowhere except inside `start_refusal`.
T1.AC2: `cmd_launch` still refuses a stale prompt first and a route floor violation second, with the same `W-LAUNCH-FAILED` detail text as before, and writes `launch-result.json` through `finish` as before.
T1.AC3: `cmd_enforce` on a worktree whose `next-steps.md` breaks the floor returns status `failed`, warning `W-LAUNCH-FAILED`, a detail containing `route floor: <reason>` and `layers` null, and writes nothing.
T1.AC4: The existing launch and enforce tests still pass: `uv run pytest tests/skills/test_issue_orca_worktree.py -k "route_floor or enforce or launch"`.
Global constraints: - Option B of the source decides item 1: no rendered marker line is added; the guarantee text and a docstring say that a hand-edited `Stage:` line exempts the claim.
- The stage text of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` stays unchanged for stage claims (owner decision 1 of issue 1083).
- Edit only `src/superclaude/` and `tests/` files named by a task, then refresh the gitignored `.claude/` mirror with `make sync-dev`; stage nothing under `.claude/`.
- The finished plan package of issue 1083 is not edited: items 2 and 4 are closed with the reasons in section 4 of `./source.md` (its items 2 and 4).
- No installed primitive gains a `src/superclaude/...` path.
- Keep the existing wording that tests pin: `an agent started outside `launch``, `a typed `--stage``, `--pipeline none`, `a misjudged type or complexity`, `does not follow `next-steps.md` in order`, and the H6 rule that the step names `adopt-create` and never names `full-submit`.
Start sha: 42c42baaf236f66e0ed9f38ba74a9573abbde517
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 474c9a1ba..d3cd0aced 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1962,6 +1962,15 @@ def route_floor_refusal(wt: Path, number: int) -> str | None:
     return "route floor: not checked"
 
 
+def start_refusal(source: Path, wt: Path, number: int) -> str | None:
+    """Why no agent may start in the worktree, else None: the pre-start checks of launch.
+
+    The stale-prompt check runs first, then the route floor check; ``launch`` and
+    ``enforce`` both call this, so the two start paths cannot drift apart.
+    """
+    return stale_prompt(source, wt, number) or route_floor_refusal(wt, number)
+
+
 def check_enforcement(
     wt: str,
 ) -> tuple[dict | None, tuple[str, str], list[tuple[str, str]]]:
@@ -2006,7 +2015,9 @@ def check_enforcement(
 def cmd_enforce(args: argparse.Namespace) -> int:
     """Check (and install) the enforcement layers for the issue worktree; start nothing.
 
-    Writes no pending record, no launch entry and no launch-result.json.
+    Runs the same pre-start checks as launch (the stale prompt and the route floor), then
+    the enforcement layers. Writes no pending record, no launch entry and no
+    launch-result.json.
     """
     main_common = git_common_dir()
     wt = guarded_record_path(Path(args.source), main_common) if main_common else None
@@ -2016,12 +2027,12 @@ def cmd_enforce(args: argparse.Namespace) -> int:
         )
         layers = None
     else:
-        # The same stale-prompt refusal as launch (the handoff worker reads this
-        # worktree copy), then the enforcement layers.
-        stale = stale_prompt(Path(args.source), Path(wt), args.number)
-        if stale:
+        # The same stale-prompt and route floor refusals as launch (the handoff worker
+        # reads these worktree copies), then the enforcement layers.
+        refusal = start_refusal(Path(args.source), Path(wt), args.number)
+        if refusal:
             refused, l2, l2_notes = (
-                launch_result("failed", [("W-LAUNCH-FAILED", stale)]),
+                launch_result("failed", [("W-LAUNCH-FAILED", refusal)]),
                 None,
                 [],
             )
@@ -2074,13 +2085,11 @@ def cmd_launch(args: argparse.Namespace) -> int:
                 launched_at=at or None,
             )
         )
-    stale = stale_prompt(source, Path(wt), number)
-    if stale:
-        return finish(launch_result("failed", [(failed, stale)]))
-    # The route floor check reads the worktree copies, so a stale or edited copy is judged.
-    floor = route_floor_refusal(Path(wt), number)
-    if floor:
-        return finish(launch_result("failed", [(failed, floor)]))
+    # The stale prompt is refused first; the route floor check reads the worktree copies,
+    # so a stale or edited copy is judged.
+    refusal = start_refusal(source, Path(wt), number)
+    if refusal:
+        return finish(launch_result("failed", [(failed, refusal)]))
     # Order: the already-launched, stale-prompt and route-floor checks above come first,
     # the enforcement helper next, and only then publish_pending, so a refusal leaves
     # no launch record and starts no agent.

Codegraph context:
index_state=fresh checked_at=2026-12-04T06:20:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1108 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1108
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none. codegraph_callers rows (start): stale_prompt callers were cmd_enforce and cmd_launch, route_floor_refusal caller was cmd_launch; both are in the diff and now go through start_refusal. Grep over src, tests, plugins and docs finds no other call of either function.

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
