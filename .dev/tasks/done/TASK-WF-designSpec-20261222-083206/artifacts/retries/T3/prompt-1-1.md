4fcd7bb20e4daea37500198cf871d5e6c12aee40
Review one task for spec compliance.

Task brief: ## Task 3: Add the two-checkout wiring tests

Covers: REQ-1453003

Depends on: Task 1, Task 2

In `tests/skills/test_issue_estimate_claim_wiring.py` change the helper `_script` (about line 327) to take an optional `cwd` argument passed to the subprocess (keep its `-I` flag). Add two tests built on the existing fixtures (`_claim`, `_step_b`, the failure-file and `apply` pattern of `test_failure_rule_a_not_valid_validated_file_gives_the_estimate_job_basis`). First, a two-checkout chain labelled "passes before and after": checkout A holds a stale active-run pointer from an older run, checkout B is the claim session; run the preflight with working folder B and `--root` B (result `run: true`; `_script` passes no `--home` or `--jq`, so import `World` from `tests/skills/test_issue_estimate_preflight.py`, call `hook()`, `jq()` and `user()` on `World(tmp_path / "fake")` for the fake home, guard hook, jq copy and agent copy, and pass its `--home` and `--jq` to `_script`; the wrong-root test passes them too, because the hook check comes first; these added test lines count in the line budget of Constraints), run the real filter with working folder B so it writes B's pointer, then run the real guard script `src/superclaude/hooks/scripts/estimate-agent-guard.sh` through a copy of the `run_hook` pattern of `tests/hooks/test_estimate_agent_guard.py` (about lines 85 to 99; copy it, do not import it or edit that file) with hook input `cwd` B, and assert: a Read of B's `input` is allowed, a Write of B's `output` is allowed, a Write to A's `output` is refused, B's `guard.log` exists with the allow lines, and A's pointer bytes are unchanged. The guard needs `jq`, GNU `realpath -m`, `find` and `timeout` (the guard tests have no skip for a missing tool; they assert a refusal when `jq` is missing): the chain test skips visibly (`pytest.skip` with a reason that names the missing tool) when any of the four is missing. Second, a wrong-root test labelled "fails before": session B with `--root` A makes the preflight return cause K, and the cause goes through the existing failure-file and `apply` pattern so the summary basis equals `estimate job: ` followed by K and the headline lines are unchanged. Task 1 is already in place when this test is written, so produce its before-run by temporarily removing the Task 1 condition from `estimate_lookup.py`, running the wrong-root test, and restoring the condition; confirm with `git diff` that the restored file equals the Task 1 version.

Acceptance criteria:
- T3.AC1: `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py -v` passes with both new tests and every existing test.
- T3.AC2: The estimate runs when a claim starts from another checkout: with working folder and root both B, the chain produces B's `guard.log` and allows the output write, and A's stale pointer is neither read nor changed (the `guard.log` and pointer clauses are waived, with the waiver recorded, only if the line budget trims the chain test); on a machine without one of the four tools the chain test is reported as skipped with the tool named, never silently passing.
- T3.AC3: The wrong-root test fails on the integration branch code (the preflight returned `run: true`) and passes after Task 1; evidence `./artifacts/t3-fails-before.log` (from the temporary removal described above) and `./artifacts/t3-pass.log` hold only summary and failure lines.
- T3.AC4: `tests/hooks/test_estimate_agent_guard.py` is not edited and the guard script is byte-identical to the integration branch; `./artifacts/line-count.md` has a line for this task.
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
Start sha: 4fcd7bb20e4daea37500198cf871d5e6c12aee40
Diff against the start snapshot: diff --git a/tests/skills/test_issue_estimate_claim_wiring.py b/tests/skills/test_issue_estimate_claim_wiring.py
index 81b25b5a0..0c7b5074b 100644
--- a/tests/skills/test_issue_estimate_claim_wiring.py
+++ b/tests/skills/test_issue_estimate_claim_wiring.py
@@ -15,11 +15,14 @@ import hashlib
 import json
 import re
 import shlex
+import shutil
 import subprocess
 import sys
 from pathlib import Path
 from types import SimpleNamespace
 
+import pytest
+
 from tests.skills.test_issue_estimate_apply import (
     _SHIPPED_CONSTANTS,
     _SHIPPED_TABLE,
@@ -30,8 +33,10 @@ from tests.skills.test_issue_estimate_apply import (
     _edit_table,
     _write_env,
 )
+from tests.skills.test_issue_estimate_preflight import World
 
 ROOT = Path(__file__).resolve().parents[2]
+GUARD = ROOT / "src/superclaude/hooks/scripts/estimate-agent-guard.sh"
 SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol"
 SCRIPTS = SKILL / "scripts"
 CLAIM_MD = SKILL / "refs/claim.md"
@@ -354,12 +359,13 @@ def _filled_summary() -> str:
     return "\n".join(out) + "\n"
 
 
-def _script(name: str, *args) -> subprocess.CompletedProcess:
+def _script(name: str, *args, cwd=None) -> subprocess.CompletedProcess:
     return subprocess.run(
         [sys.executable, "-I", str(SCRIPTS / name), *map(str, args)],
         capture_output=True,
         text=True,
         check=False,
+        cwd=cwd,
     )
 
 
@@ -384,7 +390,7 @@ def _claim(tmp_path: Path, phase: int = 1) -> SimpleNamespace:
     return SimpleNamespace(d=d, env=env, root=env.root, run=d / "estimate" / RUN)
 
 
-def _step_b(c: SimpleNamespace) -> dict:
+def _step_b(c: SimpleNamespace, cwd=None) -> dict:
     """Step 4b (b): the filter."""
     done = _script(
         "estimate_filter.py",
@@ -398,6 +404,7 @@ def _step_b(c: SimpleNamespace) -> dict:
         c.d,
         "--root",
         c.root,
+        cwd=cwd,
     )
     return _json_line(done, "estimate_filter")
 
@@ -672,6 +679,73 @@ def test_failure_rule_a_failed_filter_leaves_no_input_and_no_pointer(tmp_path):
     assert _split(after)[0] == _split(before)[0]
 
 
+def _preflight(c, root, fake):
+    """Step 4b preflight run from the working folder of claim ``c`` (root ``root``)."""
+    jq = fake.bin / "jq"
+    done = _script(
+        "estimate_lookup.py",
+        *("preflight", "--root", root, "--home", fake.home, "--jq", jq),
+        cwd=c.root,
+    )
+    return _json_line(done, "preflight")
+
+
+def _fake_home(tmp_path):
+    fake = World(tmp_path / "fake")
+    fake.hook(), fake.jq(), fake.user()
+    return fake
+
+
+def _guard(cwd, tool, path):
+    """The real guard script, called the way the host calls it (a copy of run_hook)."""
+    payload = {
+        "tool_name": tool,
+        "tool_input": {"file_path": str(path)},
+        "cwd": str(cwd),
+    }
+    return subprocess.run(
+        ["bash", str(GUARD)], input=json.dumps(payload).encode(), capture_output=True
+    )
+
+
+def test_a_claim_started_in_another_checkout_still_gets_its_own_guard_log(tmp_path):
+    """passes before and after: checkout A keeps a stale run pointer, B is the session."""
+    for tool in ("jq", "find", "timeout", "realpath"):
+        if shutil.which(tool) is None:
+            pytest.skip(f"the estimate guard needs {tool}")
+    if subprocess.run(["realpath", "-m", "/"], capture_output=True).returncode:
+        pytest.skip("the estimate guard needs GNU realpath -m")
+    a, b = _claim(tmp_path / "a"), _claim(tmp_path / "b")
+    _step_b(a)
+    stale = (a.root / ".dev/estimate-active-run.json").read_bytes()
+    assert _preflight(b, b.root, _fake_home(tmp_path))["run"] is True
+    _step_b(b, cwd=b.root)
+    assert _guard(b.root, "Read", b.run / "input.md").returncode == 0
+    assert _guard(b.root, "Write", b.run / "output.md").returncode == 0
+    assert _guard(b.root, "Write", a.run / "output.md").returncode == 2
+    log = (b.run / "guard.log").read_text(encoding="utf-8")
+    assert sum(" allow " in line for line in log.splitlines()) == 2
+    assert (a.root / ".dev/estimate-active-run.json").read_bytes() == stale
+
+
+def test_a_session_given_the_root_of_another_checkout_takes_the_basis_path(tmp_path):
+    """fails before: the preflight must refuse a working folder that is not the root."""
+    a, b = _claim(tmp_path / "a"), _claim(tmp_path / "b")
+    before = (b.d / "issue-summary.md").read_text(encoding="utf-8")
+    pre = _preflight(b, a.root, _fake_home(tmp_path))
+    assert pre["run"] is False and "not the checkout root" in pre["cause"]
+    b.run.mkdir(parents=True)
+    failure = {"valid": False, "pieces": [], "total": None, "cause": pre["cause"]}
+    (b.run / "validated.json").write_text(json.dumps(failure), encoding="utf-8")
+    _apply(b)
+    after = (b.d / "issue-summary.md").read_text(encoding="utf-8")
+    basis = _line(_split(after)[1], "Estimate basis")
+    assert basis.startswith("- Estimate basis: estimate job: ")
+    assert basis.endswith(pre["cause"])
+    for label in ("Effort estimate", "Complexity", "spec-route"):
+        assert _line(after, label) == _line(before, label)
+
+
 def test_an_invalid_agent_output_takes_the_same_path_through_validate_breakdown(
     tmp_path,
 ):

Codegraph context
index_state: fresh
checked_at: 2026-12-22T08:39:53Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1453
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1453
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: `_script` and `_step_b` are called only inside tests/skills/test_issue_estimate_claim_wiring.py (the new `cwd` keyword defaults to None, so every existing call is unchanged); `World` is imported from tests/skills/test_issue_estimate_preflight.py (touched by Task 1, not by this task). The guard script src/superclaude/hooks/scripts/estimate-agent-guard.sh and tests/hooks/test_estimate_agent_guard.py are unchanged (git diff --stat empty). The temporary removal of the Task 1 condition was restored byte for byte (cmp against a backup copy made first, sha256 98c282c0d2e307d5b71ff9903cdc33edcd67982c5bc5ceb73c8138d28c925b65). Evidence: artifacts/t3-fails-before.log, artifacts/t3-pass.log (252 passed, 1 skipped over the wiring, preflight and guard test files), artifacts/line-count.md line 5.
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
