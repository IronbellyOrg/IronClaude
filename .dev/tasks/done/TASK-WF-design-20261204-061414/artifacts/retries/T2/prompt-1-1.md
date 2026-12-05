e0675e374e0ad761fff32268d9c927a236b75a77
Review one task for spec compliance.

Task brief: ## Task 2: Test the route floor check in enforce

Depends on: Task 1

Source section 3, Tests (item 7). In `tests/skills/test_issue_orca_worktree.py`, change `run_enforce` (next to `test_enforce_ok_changes_nothing_and_starts_no_agent`) to accept `**env: str` and pass it to `fake.env(SC_ORCA_SHIM_INTERVAL="0", **env)`, as `run_launch` does. Add four tests after `test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source`, using the existing `launch_scene`, `floor_files`, `REAL_FLOOR`, `FLOOR_BAD_STEPS`, `ROWS`, `folder_bytes`, `launch_calls` and `no_launch_happened`-style checks of that file: the floor-breaking chain is refused with `route floor: missing-brainstorm`, `layers` null, unchanged claim folder bytes and no launch call; a missing `superclaude` command (`fake_orca.path_without("superclaude")` as `PATH`) gives `route floor: not checked`; the held chain `ROWS["Feature, complex"]` with the real check gives status `ok`; a rendered `Stage: spec. ` line written to both the claim folder prompt and the worktree prompt exempts a floor-breaking chain.

AC ids (T2):
T2.AC1: Four new `test_enforce_*` tests exist in `tests/skills/test_issue_orca_worktree.py`; the floor-breaking chain test and the missing `superclaude` test fail when the `start_refusal` call in `cmd_enforce` is replaced by `stale_prompt` alone.
T2.AC2: `run_enforce` keeps its existing callers working: the existing `test_enforce_ok_changes_nothing_and_starts_no_agent`, `test_enforce_names_w_l2_absent_exactly_when_l2_is_not_owned`, `test_enforce_fails_with_w_enforcement_absent_and_names_the_condition`, `test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source` and `test_enforce_without_a_worktree_record_fails` pass unchanged.
T2.AC3: `uv run pytest tests/skills/test_issue_orca_worktree.py -k enforce` passes.
Global constraints: - Option B of the source decides item 1: no rendered marker line is added; the guarantee text and a docstring say that a hand-edited `Stage:` line exempts the claim.
- The stage text of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` stays unchanged for stage claims (owner decision 1 of issue 1083).
- Edit only `src/superclaude/` and `tests/` files named by a task, then refresh the gitignored `.claude/` mirror with `make sync-dev`; stage nothing under `.claude/`.
- The finished plan package of issue 1083 is not edited: items 2 and 4 are closed with the reasons in section 4 of `./source.md` (its items 2 and 4).
- No installed primitive gains a `src/superclaude/...` path.
- Keep the existing wording that tests pin: `an agent started outside `launch``, `a typed `--stage``, `--pipeline none`, `a misjudged type or complexity`, `does not follow `next-steps.md` in order`, and the H6 rule that the step names `adopt-create` and never names `full-submit`.
Start sha: e0675e374e0ad761fff32268d9c927a236b75a77
Diff against the start snapshot: diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index cbe45aad1..5ffdec511 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -2087,11 +2087,11 @@ def test_ir7_l2_absent_warns_and_the_launch_proceeds(
 
 
 def run_enforce(
-    fake: FakeOrca, git_repo: Path, source: Path, level: str = "full"
+    fake: FakeOrca, git_repo: Path, source: Path, level: str = "full", **env: str
 ) -> dict:
     args = ["enforce", "--number", str(NUMBER), "--source", str(source)]
     args += ["--level", level]
-    return run_json(*args, env=fake.env(SC_ORCA_SHIM_INTERVAL="0"), cwd=git_repo)
+    return run_json(*args, env=fake.env(SC_ORCA_SHIM_INTERVAL="0", **env), cwd=git_repo)
 
 
 def folder_bytes(root: Path) -> dict[str, bytes]:
@@ -2158,6 +2158,63 @@ def test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source(
     assert launch_calls(fake_orca) == []
 
 
+def test_enforce_refuses_a_chain_that_breaks_the_route_floor(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    floor_files(wt, FLOOR_BAD_STEPS)
+    before = folder_bytes(issue_dir)
+    data = run_enforce(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
+    assert set(data) == {"status", "warning", "detail", "layers"}
+    assert "route floor: missing-brainstorm" in data["detail"]
+    assert data["layers"] is None
+    assert folder_bytes(issue_dir) == before
+    assert launch_calls(fake_orca) == []
+    assert len(fake_orca.superclaude_calls()) == 1
+
+
+def test_enforce_without_the_superclaude_command_is_not_checked(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    floor_files(wt, ROWS["Feature, complex"])
+    path = fake_orca.path_without("superclaude")
+    data = run_enforce(fake_orca, git_repo, issue_dir, PATH=path, **REAL_FLOOR)
+    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
+    assert "route floor: not checked" in data["detail"]
+    assert data["layers"] is None
+    assert fake_orca.superclaude_calls() == []
+
+
+def test_enforce_passes_a_held_chain_through_the_real_check(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    floor_files(wt, ROWS["Feature, complex"])
+    before = folder_bytes(issue_dir)
+    data = run_enforce(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    assert data["status"] == "ok"
+    assert len(fake_orca.superclaude_calls()) == 1
+    assert folder_bytes(issue_dir) == before
+    assert launch_calls(fake_orca) == []
+
+
+def test_enforce_exempts_a_rendered_stage_block_from_the_route_floor(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    prompt = "Launch prompt\nStage: spec. Write the design only.\nLevel: worktree\n"
+    (issue_dir / "launch-prompt.md").write_text(prompt)
+    (wt / ".dev/issues/302/launch-prompt.md").write_text(prompt)
+    floor_files(wt, FLOOR_BAD_STEPS)
+    data = run_enforce(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    assert data["status"] == "ok"
+    # the check ran (one call) and exempted the claim
+    assert len(fake_orca.superclaude_calls()) == 1
+    assert launch_calls(fake_orca) == []
+
+
 def test_enforce_without_a_worktree_record_fails(
     fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
 ) -> None:

Codegraph context:
index_state=fresh checked_at=2026-12-04T06:20:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1108 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1108
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none. run_enforce callers are the test_enforce_* tests of the same file (codegraph_callers not run for test helpers; Grep found only those).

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
