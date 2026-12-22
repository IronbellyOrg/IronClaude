d30abce8c58c848e46498b670f557ef37d4c9bf6
Review one task for spec compliance.

Task brief: ## Task 1: Add the checkout-root condition to preflight and its tests

Covers: REQ-1453003

In `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, function `preflight(root, home, jq)` (about line 1823), add one condition after the `guard hook not installed` check (about lines 1854 to 1855) and before the `try:` block (about line 1856). It returns the existing `skip(...)` result with cause K (Constraints) when `root` is empty, or `Path(root)` is not absolute, or `Path.cwd().resolve() != Path(root).resolve()`. Keep it outside the `try:` block, so a deleted working folder makes the script exit non-zero (failure rule f of `refs/claim.md` then applies) and never prints the false cause `not run, cannot read the estimator copies`. Add no parameter and no command-line flag (`build_parser` about lines 1958 to 1968 keeps `--root`, `--home`, `--jq`); extend the docstring sentence that lists the skip rules. `preflight` has one caller, `cmd_preflight` (about line 1944); no test calls it in process.

In `tests/skills/test_issue_estimate_preflight.py`: change `World.run` (about line 70) so it takes optional `cwd` and `root` keywords, both defaulting to the fixture's checkout root, `cwd` passed to `subprocess.run` and `root` used as the `--root` argument, so the `empty-root`, `relative-root`, `missing-root` and `file-root` cases can be built; no existing assertion changes. Write the new tests first and run them once against the unedited script (they fail), then add the condition. Add a parametrized refusal test with the case ids `empty-root`, `relative-root`, `descendant-folder`, `sibling-folder`, `shared-prefix` (a root `/a/root2` against `/a/root`), `missing-root` and `file-root`, valid hook, jq and user copy, asserting the result equals `{"run": False, "copy": "", "cause": K}` (fails before). Add a test where a wrong working folder and a project copy that differs from the user copy still return that same dictionary (fails before). Add a test that an exact root, a root path containing a space and a symlink alias of the root each return `{"run": True, "copy": "user", "cause": None}` (passes before and after). Add a test that a wrong working folder with a missing hook returns the cause `guard hook not installed` (passes before and after). Keep `test_preflight_writes_nothing` unchanged.

Acceptance criteria:
- T1.AC1: `uv run pytest tests/skills/test_issue_estimate_preflight.py -v` passes after the change, including every existing test with its original assertions.
- T1.AC2: For each of the seven refusal cases the preflight returns exactly the refusal dictionary with cause K; a subfolder of the root, a sibling checkout and a shared-prefix lookalike are all refused, and a symlink alias of the root runs.
- T1.AC3: The estimate preflight keeps its hook and jq precedence: with a missing hook the cause is still `guard hook not installed` whatever the working folder is, and the twenty bad-copy cases keep their existing causes.
- T1.AC4: No `cwd` parameter and no new command-line flag exist in `estimate_lookup.py`; `git diff` shows no change to `estimate_filter.py` or the guard script.
- T1.AC5: Evidence: `./artifacts/t1-fails-before.log` holds only the summary and failure lines of the new refusal and precedence tests run before the condition was added (they fail), and `./artifacts/t1-pass.log` holds only the summary line of the run after it; `./artifacts/line-count.md` has its first line.
- T1.AC6: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1944
Global constraints: ## Constraints

- Scope (owner, 2026-12-22, quoted): "1453 - limit it to the two parts you recommended". The two parts are the estimate checkout agreement and the cross-repository split. The sizing rubric, the complexity classifier and any rule that makes mechanical replacements Simple are out of scope (they overlap issue 1545) and are recorded, not built.
- Only these files change: `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `tests/skills/test_issue_estimate_preflight.py`, `tests/skills/test_issue_estimate_claim_wiring.py` and `tests/skills/test_issue_protocol.py`, plus evidence files under `./artifacts/` in this package (the `t<N>-*.log` files, `line-count.md`, `out-of-scope.md` and `manual-runs.md`). These are not edited: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py`, `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, `tests/hooks/test_estimate_agent_guard.py`, `tests/estimate/test_classify_paths.py`, `tests/skills/test_worker_contract.py`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, everything under `src/superclaude/skills/sc-issue-protocol/templates/`, `src/superclaude/agents/issue-worker-t1.md`, `src/superclaude/agents/issue-worker-t2.md` and `src/superclaude/agents/issue-worker-t3.md`. Baseline: HEAD of the working branch at the start of implementation (its merge-base with `origin/integration`; `origin/integration` itself is not the baseline because HEAD is behind it), its commit id recorded in `./artifacts/line-count.md` before Task 1; every "integration branch" below, in a byte-identical, no-change, line-number or fails-before check, means this baseline. The guard script stays byte-identical to the baseline. The line budget counts only the `git diff --stat` of the six named files; the touch check counts the six named files and the `./artifacts/` evidence; neither counts this package's own `source.md` and plan file.
- Edit `src/superclaude/` only. The `.claude/` development copies come from `make sync-dev`, are never edited by hand and are never staged: stage only `src/`, `tests/` and `.dev/tasks`. Installed primitives must not tell an agent to read a path under `src/superclaude/`.
- The skill touches only the origin repository: no `gh` command and no `repos/` path naming another repository in any new text, except the printed, never-run back-link line; no issue-body edit after creation; no native cross-repository dependency; no `gh repo view` call.
- Write-verb registry: `tests/skills/test_worker_contract.py` keys a registry on whole lines of `refs/claim.md` and `refs/create.md` that hold a write verb (`gh api`, `gh pr`, `git add`, `git commit`, `git push`, `git merge`, `git stash`, `git worktree add`, `git worktree remove`; the regex is at `:3245-3248` and the check at `:3302-3309`). `refs/create.md` line 115 (the step 0 stop-branch line, key at `:4723-4726`) stays byte-identical: every addition near it goes on its own new separate line (a new line, never added to line 115 or to any other existing line). New or edited prose in both reference files contains none of those verbs. After every edit of `refs/claim.md` or `refs/create.md`, run `uv run pytest tests/skills/test_worker_contract.py -v`; it must pass without an edit to that file.
- Fixed strings (exact; tests pin them). Cause K is `not run, the claim's working folder is not the checkout root given as --root`. The repository root definition contains `git rev-parse --show-toplevel` and `computed once`. The no-`cd` sentence is `Run the preflight, steps a to e and the spawn from the claim session's own working folder, with no cd from session start to the spawn.` The step d hint is `(possible causes: estimator started outside the root, hook disabled, or workspace not trusted)` appended after `estimate job: guard hook did not run`, which stays intact. The claim spawn sentence is `For each repository other than <R> that the issue asks to change (not one it only cites), add under the summary title one line: Cross-repository: <owner/repo>; linked: <companion issue URL, pending, or none>; part: <one line>`. The create spawn sentence is `Draft only <R>'s work; list each other repository's work under New material as Moved to <owner/repo>: <text>`.
- Fixed strings, continued. Body lines in `## Fix approach`: `Merge order: <a/x> -> <b/y> [-> <c/z>]` or `Merge order: any (no dependency): <reason>`, exactly one per body, and `Linked issue: <owner/repo> <URL or pending>`, one per companion. Split file name `split-<owner>--<repo>.md` (owner and repo each match `[A-Za-z0-9._-]+`, are not `.` or `..`, and the pair is not the origin repository `<R>`; a name that fails any of these is refused with a warning and the run continues); its first line is `Split from <first issue URL>` (or `Split from pending` until create step 6c fills it). Printed lines: `cross-repo handoff: <path>; run /sc:issue --create "@<path>" in a checkout whose origin is <owner/repo>`; `cross-repo back-link: in a checkout whose origin is <first owner/repo>, run: gh issue comment <n> --repo <first owner/repo> --body-file <file>` (printed, never run; `<file>` is the absolute path of `.dev/issues/<N>/back-link.md`, written by create step 8 on a companion run with one line naming the new issue URL); `cross-repo handoff unwritten: <reason>` (a warning, never a STOP); `cross-repo handoff: <path> (no issue created)` (on a stop branch). In every printed line `<path>` is the absolute path of the split file (the working folder's absolute path joined to its relative path), because the line is run in another checkout where a relative path does not exist; the plan's absolute paths govern over the spec's relative ones. A claim-mode split file carries no `Merge order:` line (spec DD-5): the companion's own create run infers the order and records an `Assumption:` line.
- Test labels: a test written to fail on the integration branch before the change and pass after is labelled "fails before"; a regression test is labelled "passes before and after". For each "fails before" test, produce one run before the code or text change it pins and one run after, and keep only the summary and failure lines of each run as evidence under `./artifacts/` (never a whole verbose log). Where an earlier task has already made the change, the task states how its before-run is produced.
- Line budget: the whole change stays under 200 changed lines, helper changes counted, and a running total is recorded in `./artifacts/line-count.md` (one line per finished task, from `git diff --stat` of the six named files) after each of Tasks 1 to 6. If it would pass 200, drop in this order: the negative pins, then the shell-split check of the quoted root, then trim the two-checkout hook test to its three essential asserts. Never drop the refusal test, the precedence test, the wrong-root test or the text pins on the split. Trimming the chain test waives the Task 3 acceptance clauses that need the removed part (the `guard.log` and unchanged-pointer asserts), and the waiver is recorded in `./artifacts/line-count.md`. If the count stays over 200 after all three drops, record the count and the reason in `./artifacts/line-count.md` and continue; do not stop.
- Run Python through `uv run` only (never `python -m`, bare `pip` or `python script.py`). After the last edit to `src/superclaude/`, `make sync-dev` and `make verify-sync` must exit 0.
- Existing pins stay valid: 7 files in `src/superclaude/skills/sc-issue-protocol/refs/`, the `SKILL.md` origin-only line, the hash pins of claim Wave 5 steps 1, 2, 4 and 5, the step-number tests of create Wave 5 (a new step takes the letter suffix 6c), and every existing preflight and wiring assertion except the one preflight text pin that Task 2 updates.
Start sha: d30abce8c58c848e46498b670f557ef37d4c9bf6
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index 423635cb3..9625640ca 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -1833,7 +1833,9 @@ def preflight(root: str, home: str | None = None, jq: str = "") -> dict:
       to the user-level file, or, as an in-checkout fallback, to the shipped source copy
       of the agent in a checkout of this project (the mirror of a trusted checkout);
 
-    and that copy declares the guard (``declares_guard``). Anything else (a project copy
+    and that copy declares the guard (``declares_guard``); the working folder must also be
+    the checkout root (the estimate run pointer is found from it, so a claim started in
+    another folder gets no guard log). Anything else (a project copy
     that differs from both, only a plugin copy, no copy, a copy without the guard) is a
     skip with a cause. Returns ``{"run": bool, "copy": "user" | "project" | "", "cause":
     None | str}``; nothing is written.
@@ -1853,6 +1855,11 @@ def preflight(root: str, home: str | None = None, jq: str = "") -> dict:
 
     if not _is_executable_file(hook) or not jq or not _is_executable_file(Path(jq)):
         return skip("guard hook not installed")
+    # outside the try: a deleted working folder must fail the script (claim failure rule f)
+    if not root or not base.is_absolute() or Path.cwd().resolve() != base.resolve():
+        return skip(
+            "not run, the claim's working folder is not the checkout root given as --root"
+        )
     try:
         if project.is_file():
             data = project.read_bytes()
diff --git a/tests/skills/test_issue_estimate_preflight.py b/tests/skills/test_issue_estimate_preflight.py
index 00c8bb0f5..403e09623 100644
--- a/tests/skills/test_issue_estimate_preflight.py
+++ b/tests/skills/test_issue_estimate_preflight.py
@@ -67,7 +67,7 @@ class World:
         folder = self.root / "src" / ("super" + "claude") / "agents"
         (folder / "issue-estimator.md").write_text(text)
 
-    def run(self):
+    def run(self, cwd=None, root=None):
         jq = self.bin / "jq"  # the claim passes the output of `command -v jq`
         done = subprocess.run(
             [
@@ -75,7 +75,7 @@ class World:
                 str(SCRIPT),
                 "preflight",
                 "--root",
-                str(self.root),
+                str(self.root if root is None else root),
                 "--home",
                 str(self.home),
                 "--jq",
@@ -84,6 +84,7 @@ class World:
             capture_output=True,
             text=True,
             env=dict(os.environ),
+            cwd=str(self.root if cwd is None else cwd),
         )
         assert done.returncode == 0, done.stderr
         return json.loads(done.stdout)
@@ -268,6 +269,61 @@ def test_preflight_writes_nothing(world):
     assert before == after
 
 
+CAUSE_K = "not run, the claim's working folder is not the checkout root given as --root"
+FOLDER_CASES = (
+    "empty-root",
+    "relative-root",
+    "descendant-folder",
+    "sibling-folder",
+    "shared-prefix",
+    "missing-root",
+    "file-root",
+)
+
+
+def _folder_case(w, case):
+    (w.root / "file").write_text("x")
+    for folder in (w.root / "sub", w.root.parent / "other", w.root.parent / "repo2"):
+        folder.mkdir()
+    return {
+        "empty-root": {"root": ""},
+        "relative-root": {"root": "repo", "cwd": w.root.parent},
+        "descendant-folder": {"cwd": w.root / "sub"},
+        "sibling-folder": {"cwd": w.root.parent / "other"},
+        "shared-prefix": {"root": w.root.parent / "repo2"},
+        "missing-root": {"root": w.root.parent / "missing"},
+        "file-root": {"root": w.root / "file"},
+    }[case]
+
+
+@pytest.mark.parametrize("case", FOLDER_CASES)
+def test_a_working_folder_that_is_not_the_root_is_refused_with_cause_k(world, case):
+    world.user()
+    refusal = {"run": False, "copy": "", "cause": CAUSE_K}
+    assert world.run(**_folder_case(world, case)) == refusal
+
+
+def test_a_wrong_folder_beats_a_project_copy_that_differs(world):
+    world.user()
+    world.project(AGENT + "changed\n")
+    assert world.run(cwd=world.root.parent)["cause"] == CAUSE_K
+
+
+def test_the_exact_root_a_root_with_a_space_and_a_symlink_alias_run(world, tmp_path):
+    world.user()
+    spaced = World(tmp_path / "a b")
+    spaced.hook(), spaced.jq(), spaced.user()
+    (tmp_path / "alias").symlink_to(world.root)
+    ok = {"run": True, "copy": "user", "cause": None}
+    assert [world.run(), spaced.run(), world.run(root=tmp_path / "alias")] == [ok] * 3
+
+
+def test_a_wrong_folder_with_a_missing_hook_keeps_the_hook_cause(world):
+    world.user()
+    (world.home / ".claude" / "hooks" / "estimate-agent-guard.sh").unlink()
+    assert world.run(cwd=world.root.parent)["cause"] == "guard hook not installed"
+
+
 def test_the_real_checkout_mirror_is_identical_to_the_shipped_agent():
     """In this repository the project mirror of the agent, when present, matches the source."""
     root = Path(__file__).resolve().parents[2]

Codegraph context
index_state: fresh
checked_at: 2026-12-22T08:39:53Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1453
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1453
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: `preflight` has one caller, `cmd_preflight` (src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1944), in the touched file and unchanged. `refs/claim.md` Wave 4 step 4b invokes the script's `preflight` command line and is changed by Task 2, not by this task. `tests/skills/test_issue_estimate_claim_wiring.py` holds only text pins of that command line (no in-process or subprocess call of `preflight`).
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
