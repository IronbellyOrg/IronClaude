60933aefb6c23b22972f64a1450713c4c7252cc7
Review one task for spec compliance.

Task brief: ## Task 9: Assert the refusal text in the network test and run the regression command

Depends on: Task 8

In `tests/issue_pipeline/test_handoff_cli.py`, in `test_handoff_create_makes_no_network_call`, change the last line so the refusing call is stored as `res`, asserts `res.exit_code == 1` and asserts `res.output.strip() == "refused:route-floor"`; a patched `AssertionError` also gives exit 1 but prints no such text (source section 4, item 6).

AC ids (T9):
T9.AC1: The test asserts the refusal text, so it tells an exit 1 caused by the route floor refusal apart from an exit 1 caused by the `AssertionError` that the `refuse` stub raises (that case prints no `refused:route-floor`).
T9.AC2: The regression command of item 2 passes: `uv run pytest tests/issue_pipeline tests/skills/test_issue_protocol.py tests/skills/test_issue_orca_worktree.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_handoff_agreement.py`.
T9.AC3: `make sync-dev` then `make verify-sync` pass, and `make lint` passes.
T9.AC4: `git status --short` shows no path under `.claude/` as staged.
Global constraints: - Option B of the source decides item 1: no rendered marker line is added; the guarantee text and a docstring say that a hand-edited `Stage:` line exempts the claim.
- The stage text of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` stays unchanged for stage claims (owner decision 1 of issue 1083).
- Edit only `src/superclaude/` and `tests/` files named by a task, then refresh the gitignored `.claude/` mirror with `make sync-dev`; stage nothing under `.claude/`.
- The finished plan package of issue 1083 is not edited: items 2 and 4 are closed with the reasons in section 4 of `./source.md` (its items 2 and 4).
- No installed primitive gains a `src/superclaude/...` path.
- Keep the existing wording that tests pin: `an agent started outside `launch``, `a typed `--stage``, `--pipeline none`, `a misjudged type or complexity`, `does not follow `next-steps.md` in order`, and the H6 rule that the step names `adopt-create` and never names `full-submit`.
Start sha: 60933aefb6c23b22972f64a1450713c4c7252cc7
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_handoff_cli.py b/tests/issue_pipeline/test_handoff_cli.py
index c10e87885..9e7c3d466 100644
--- a/tests/issue_pipeline/test_handoff_cli.py
+++ b/tests/issue_pipeline/test_handoff_cli.py
@@ -471,4 +471,7 @@ def test_handoff_create_makes_no_network_call(folder, tmp_path, monkeypatch) ->
     other = tmp_path / "second"
     other.mkdir()
     bad = _floor_inputs(other, FEATURE_COMPLEX, NO_BRAINSTORM)
-    assert _run(*_create_args(folder, bad)).exit_code == 1
+    res = _run(*_create_args(folder, bad))
+    # an AssertionError from refuse() also gives exit 1 but prints no refusal text
+    assert res.exit_code == 1
+    assert res.output.strip() == "refused:route-floor"

Codegraph context:
index_state=fresh checked_at=2026-12-04T06:20:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1108 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1108
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none (only one test body changed).
Evidence files for the command ACs (produced by the orchestrator, read-only context), all in /home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/tasks/to-do/TASK-WF-design-20261204-061414/artifacts/: t9-regression.log (the single pytest run of the five paths: 1729 passed), t9-make.log (make sync-dev, make verify-sync and make lint, each rc=0), t9-gitstatus.log (the staged paths and the tracked changes; the dot-claude mirror folder has no staged path), t9-mutation.log (the test fails when handoff-create raises an AssertionError instead of the refusal).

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
