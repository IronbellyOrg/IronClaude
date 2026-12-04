9fbf2b43d0a38004ae05a5b33025454f243f2a34
Review one task for spec compliance.

Task brief: ## Task 8: Correct the order comment in handoff-create and pin the order

In `src/superclaude/cli/issue_pipeline/cli.py`, in `handoff_create_command.action`, replace the comment before `_route_floor_gate(texts)` (`The floor check runs after every refusal made above ...`) by one that says the check runs after the refusals this function makes (`input-missing`, `input-unreadable`, `ready-fields-missing` and the `--submit` `bad-level`) and before the setup refusals inside `handoff.create` (`bad-repo`, `bad-stage`, an unknown level as `bad-level` and the rest), so an input that breaks the floor and also carries a `handoff.create` fault reports `route-floor` (source section 4, item 4). In `tests/issue_pipeline/test_handoff_cli.py`, add a test next to `test_an_unknown_level_with_a_violating_chain_is_bad_level` that creates a handoff with `--repo not-a-repo` (rejected by `_REPO` in `src/superclaude/cli/issue_pipeline/handoff.py`): with the violating chain `NO_BRAINSTORM` for `FEATURE_COMPLEX` the output is `refused:route-floor`, with the held chain `HELD` it is `refused:bad-repo`, and no record is written in either case.

AC ids (T8):
T8.AC1: The comment in `cli.py` matches the code order of `handoff_create_command.action`.
T8.AC2: The new test passes and fails when `_route_floor_gate(texts)` is moved after `handoff.create`.
T8.AC3: `uv run pytest tests/issue_pipeline/test_handoff_cli.py` passes.
Global constraints: - Option B of the source decides item 1: no rendered marker line is added; the guarantee text and a docstring say that a hand-edited `Stage:` line exempts the claim.
- The stage text of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` stays unchanged for stage claims (owner decision 1 of issue 1083).
- Edit only `src/superclaude/` and `tests/` files named by a task, then refresh the gitignored `.claude/` mirror with `make sync-dev`; stage nothing under `.claude/`.
- The finished plan package of issue 1083 is not edited: items 2 and 4 are closed with the reasons in section 4 of `./source.md` (its items 2 and 4).
- No installed primitive gains a `src/superclaude/...` path.
- Keep the existing wording that tests pin: `an agent started outside `launch``, `a typed `--stage``, `--pipeline none`, `a misjudged type or complexity`, `does not follow `next-steps.md` in order`, and the H6 rule that the step names `adopt-create` and never names `full-submit`.
Start sha: 9fbf2b43d0a38004ae05a5b33025454f243f2a34
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 94c6908b0..fef2109d7 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -258,9 +258,13 @@ def handoff_create_command(
         texts: dict[str, bytes] = {}
         for name, p in paths.items():
             entries[name], texts[name] = _read_input(name, p, ready)
-        # The floor check runs after every refusal made above and after the input reads, and
-        # only for a ready handoff with a known level; an unknown level is refused by
-        # handoff.create as bad-level, exactly as before. It runs before handoff.create writes.
+        # The floor check runs after the refusals this function makes (issue-dir-mismatch,
+        # ready-fields-missing, bad-level for --submit, input-missing, input-unreadable) and
+        # before the setup refusals inside handoff.create (bad-repo, bad-stage and the rest),
+        # so an input that breaks the floor and also has one of those faults reports
+        # route-floor. It runs only for a ready handoff with a known level: an unknown level
+        # skips it and is refused by handoff.create as bad-level. It runs before
+        # handoff.create writes.
         if ready and eff_level in handoff.LEVELS:
             _route_floor_gate(texts)
         return handoff.create(
diff --git a/tests/issue_pipeline/test_handoff_cli.py b/tests/issue_pipeline/test_handoff_cli.py
index 57be58167..c10e87885 100644
--- a/tests/issue_pipeline/test_handoff_cli.py
+++ b/tests/issue_pipeline/test_handoff_cli.py
@@ -400,6 +400,25 @@ def test_an_unknown_level_with_a_violating_chain_is_bad_level(folder, tmp_path)
     assert _show(folder) == []
 
 
+def test_the_floor_check_comes_before_the_setup_refusals_of_handoff_create(
+    folder, tmp_path
+) -> None:
+    # a repo name that handoff.create refuses (bad-repo), on a chain that breaks the floor
+    bad = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
+    res = _run(*_create_args(folder, bad, **{"--repo": "not-a-repo"}))
+    assert res.exit_code == 1
+    assert res.output.strip() == "refused:route-floor"
+    assert _show(folder) == []
+    # the same repo name on a held chain gets past the floor and is refused by handoff.create
+    other = tmp_path / "second"
+    other.mkdir()
+    held = _floor_inputs(other, FEATURE_COMPLEX, HELD)
+    res = _run(*_create_args(folder, held, **{"--repo": "not-a-repo"}))
+    assert res.exit_code == 1
+    assert res.output.strip() == "refused:bad-repo"
+    assert _show(folder) == []
+
+
 def _no_output(text: str) -> str:
     return text.replace(f" --output {PLACEHOLDER}", "")
 

Codegraph context:
index_state=fresh checked_at=2026-12-04T06:20:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1108 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1108
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none. The change is a comment plus one new test; handoff_create_command behavior is unchanged (callers: the handoff-create CLI verb and tests/issue_pipeline/test_handoff_cli.py).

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
