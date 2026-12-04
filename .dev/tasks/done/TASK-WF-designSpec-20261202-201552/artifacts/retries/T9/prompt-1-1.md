f6363ffa5b83c0fe2789e56d5f0ea75b203f7452
Review one task for spec compliance.

Task brief: ## Task 9: Check the worktree copies in `launch`, with the `superclaude` stub

Depends on: Task 6

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, in `cmd_launch` (lines 1952-2016), run the route-floor check after the stale-prompt check (the call at lines 1984-1986) and before `check_enforcement` (line 1990), so a refusal leaves no launch record and no pending file (requirements FR-13, FR-14, FR-30, `./source.md` section 4.6). Add a small helper next to `stale_prompt` that builds the argv `superclaude issue-pipeline route-floor check --json --summary <wt>/.dev/issues/<N>/issue-summary.md --next-steps <wt>/.dev/issues/<N>/next-steps.md --launch-prompt <wt>/.dev/issues/<N>/launch-prompt.md` (the three worktree copies) and runs it through the existing `run` helper (it never raises).

Mapping to the existing result type: exit 0 continues; exit 1 returns `finish(launch_result("failed", [("W-LAUNCH-FAILED", "route floor: <reason>")]))` with the reason read from the JSON `reason` key (first stdout line as a fallback); exit 2, a missing `superclaude` command (`Result.missing`) or a timeout returns the same with `route floor: not checked`. `launch` gets no new argument, and `prompt`, `render_prompt` and `cmd_enforce` do not change.

In the same task, in `tests/skills/test_issue_orca_worktree.py`, add a `superclaude` stub next to the `jq` and `uv` stubs in `FakeOrca` (lines 83-89), so no existing launch test is red after the code change: the default behaviour exits 0 and appends its argv to a log under the fake state directory. Add an opt-in mode (an environment variable read by the stub) that runs the real CLI by importing the click group `main` from `superclaude.cli.main` with the interpreter that runs the test (`sys.executable`, which has the package installed), so tests can exercise the real validator on the worktree files. `FakeOrca` is also used by `tests/skills/test_issue_l2_install.py`; the stub reaches it through the same tools directory.

Add two tests in the same task, using the file's `launch_scene` and `no_launch_happened` helpers: with the stub in real mode and a worktree whose `next-steps.md` is the issue 963 shape for a feature complex summary, `launch` prints a `failed` result with `W-LAUNCH-FAILED` and a detail containing `route floor`, makes no `orca agent launch` call and leaves no pending record and no launch entry; with a held chain in real mode, the launch proceeds as before.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py` passes, including every pre-existing launch test (they run against the default stub).
- With the check refusing, `launch` prints a `failed` result with `W-LAUNCH-FAILED` and a detail containing `route floor`, makes no `orca agent launch` call and leaves no pending record and no launch entry (the first new test).
- With the check passing, the launch proceeds exactly as before: same argv, same record, same result (the second new test).

AC ids (source order):
T9.AC1: `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py` passes, including every pre-existing launch test (they run against the default stub).
T9.AC2: With the check refusing, `launch` prints a `failed` result with `W-LAUNCH-FAILED` and a detail containing `route floor`, makes no `orca agent launch` call and leaves no pending record and no launch entry (the first new test).
T9.AC3: With the check passing, the launch proceeds exactly as before: same argv, same record, same result (the second new test).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: f6363ffa5b83c0fe2789e56d5f0ea75b203f7452
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 35466e42d..9788da626 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1869,6 +1869,31 @@ def stale_prompt(source: Path, wt: Path, number: int) -> str | None:
     )
 
 
+def route_floor_refusal(wt: Path, number: int) -> str | None:
+    """Why the worktree's copies of the claim files break the route floor, else None.
+
+    Runs the offline ``superclaude issue-pipeline route-floor check`` on the three copies
+    in the worktree, the files the launched agent reads. Exit 0 passes; exit 1 is a
+    violation (the reason word is read from the JSON); anything else, a missing command
+    or a timeout is "not checked", which also refuses.
+    """
+    base = wt / ".dev" / "issues" / str(number)
+    argv = ["superclaude", "issue-pipeline", "route-floor", "check", "--json"]
+    argv += ["--summary", str(base / "issue-summary.md")]
+    argv += ["--next-steps", str(base / "next-steps.md")]
+    argv += ["--launch-prompt", str(base / "launch-prompt.md")]
+    res = run(argv)
+    if res.ok:
+        return None
+    if res.rc == 1 and not res.timed_out and not res.missing:
+        data = parse_json(res.out)
+        reason = data.get("reason") if isinstance(data, dict) else None
+        if not isinstance(reason, str) or not reason:
+            reason = next((ln.strip() for ln in res.out.splitlines() if ln.strip()), "")
+        return f"route floor: {reason or 'violated'}"
+    return "route floor: not checked"
+
+
 def check_enforcement(
     wt: str,
 ) -> tuple[dict | None, tuple[str, str], list[tuple[str, str]]]:
@@ -1984,8 +2009,12 @@ def cmd_launch(args: argparse.Namespace) -> int:
     stale = stale_prompt(source, Path(wt), number)
     if stale:
         return finish(launch_result("failed", [(failed, stale)]))
-    # Order: the already-launched and stale-prompt checks above come first, the
-    # enforcement helper next, and only then publish_pending, so a refusal leaves
+    # The route floor check reads the worktree copies, so a stale or edited copy is judged.
+    floor = route_floor_refusal(Path(wt), number)
+    if floor:
+        return finish(launch_result("failed", [(failed, floor)]))
+    # Order: the already-launched, stale-prompt and route-floor checks above come first,
+    # the enforcement helper next, and only then publish_pending, so a refusal leaves
     # no launch record and starts no agent.
     refused, (l2, l2_reason), l2_notes = check_enforcement(wt)
     if refused:
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 24158c09f..b1505d6ab 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -19,6 +19,8 @@ from pathlib import Path
 
 import pytest
 
+from tests.issue_pipeline.test_route_floor import ROWS
+
 REPO_ROOT = Path(__file__).resolve().parents[2]
 SCRIPT = (
     REPO_ROOT
@@ -70,6 +72,26 @@ FAKE_ORCA = textwrap.dedent(
 )
 
 
+# The ``superclaude`` stub: logs its argv to superclaude.jsonl in the fake state directory
+# and exits 0, so a launch test that does not care about the route floor passes it. With
+# FAKE_SUPERCLAUDE_REAL=1 it runs the real click group of the interpreter that runs the
+# tests, so the real validator judges the worktree files.
+FAKE_SUPERCLAUDE = textwrap.dedent(
+    """\
+    #!{python}
+    import json, os, sys
+    d = os.environ.get("FAKE_ORCA_DIR")
+    if d:
+        with open(os.path.join(d, "superclaude.jsonl"), "a") as f:
+            f.write(json.dumps(sys.argv[1:]) + "\\n")
+    if os.environ.get("FAKE_SUPERCLAUDE_REAL") != "1":
+        sys.exit(0)
+    from superclaude.cli.main import main
+    main(prog_name="superclaude")
+    """
+)
+
+
 class FakeOrca:
     def __init__(self, root: Path, home: Path) -> None:
         self.dir = root / "orca-state"
@@ -87,6 +109,11 @@ class FakeOrca:
             stub = self.tools / name
             stub.write_text("#!/bin/sh\nexit 0\n")
             stub.chmod(0o755)
+        # The route floor check of ``launch`` runs ``superclaude``: the stub exits 0 and logs
+        # its argv; with FAKE_SUPERCLAUDE_REAL=1 it runs the real CLI of this checkout.
+        stub = self.tools / "superclaude"
+        stub.write_text(FAKE_SUPERCLAUDE.format(python=sys.executable))
+        stub.chmod(0o755)
 
     def path_without(self, *names: str) -> str:
         """A PATH holding orca, git and the tool stubs, minus ``names``."""
@@ -110,6 +137,12 @@ class FakeOrca:
             return []
         return [json.loads(line) for line in log.read_text().splitlines() if line]
 
+    def superclaude_calls(self) -> list[list[str]]:
+        log = self.dir / "superclaude.jsonl"
+        if not log.exists():
+            return []
+        return [json.loads(line) for line in log.read_text().splitlines() if line]
+
     def pending_at_calls(self) -> list[dict]:
         """For each orca call: its argv and the names in the pending store then."""
         log = self.dir / "pending-at-call.jsonl"
@@ -3176,3 +3209,48 @@ def test_ws_this_repository_ignores_the_settings_file() -> None:
         check=False,
     )
     assert ignored.returncode == 0, f"{WS_FILE} is no longer gitignored"
+
+
+# --- the route floor check of launch (issue 1083) ------------------------------------
+
+REAL_FLOOR = {"FAKE_SUPERCLAUDE_REAL": "1"}
+FLOOR_SUMMARY = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
+# the issue 963 shape: a plan and a build step with no brainstorm and no design step
+FLOOR_BAD_STEPS = (
+    "1. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`\n"
+    "2. `/sc:implement <plan path>`\n"
+)
+
+
+def floor_files(wt: Path, steps: str, summary: str = FLOOR_SUMMARY) -> None:
+    folder = wt / ".dev/issues/302"
+    (folder / "issue-summary.md").write_text(summary)
+    (folder / "next-steps.md").write_text(steps)
+
+
+def test_route_floor_refusal_stops_the_launch_before_anything_is_written(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    floor_files(wt, FLOOR_BAD_STEPS)
+    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
+    assert "route floor: missing-brainstorm" in data["detail"]
+    assert data["hand_command"] is None
+    assert no_launch_happened(fake_orca, issue_dir)
+    (call,) = fake_orca.superclaude_calls()
+    assert call[:4] == ["issue-pipeline", "route-floor", "check", "--json"]
+
+
+def test_route_floor_pass_leaves_the_launch_as_before(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    held = ROWS["Feature, complex"]
+    floor_files(wt, held)
+    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    assert data["status"] == "launched" and data["terminal"] == "term_abc"
+    (argv,) = launch_calls(fake_orca)
+    assert len(argv) == 11 and PROMPT_RE.match(argv[9])
+    assert "launch" in read_record(issue_dir)
+    assert len(fake_orca.superclaude_calls()) == 1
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
