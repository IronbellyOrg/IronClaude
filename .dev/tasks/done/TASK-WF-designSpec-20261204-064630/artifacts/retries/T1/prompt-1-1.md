b3de5877304114bf4610a8bfd1953c1ca63674ac
Review one task for spec compliance.

Task brief: ## Task 1: Make the kept-prompt reader public in the watcher

In `src/superclaude/cli/issue_watch/cycle.py` rename `_read_prompts` (the reader of `launch-prompts.json`, constant `PROMPTS_FILE`) to `read_prompts`, keeping its behavior: it returns `{}` for an unreadable or malformed file and only string keys and string values. Update its two callers in the same file: `_remember_prompt` and `status_report`. No other file refers to the old name (source section 3.1). Add tests to `tests/issue_watch/test_cycle.py` for the public name.

Acceptance criteria:
- `read_prompts(state_dir)` exists and `_read_prompts` no longer does; a grep over `src/` and `tests/` finds no remaining reference to `_read_prompts`.
- New tests in `tests/issue_watch/test_cycle.py` show: a missing file gives `{}`; invalid JSON gives `{}`; a non-object JSON gives `{}`; a file with a non-string key or value keeps only the string pairs; a valid file returns its pairs.
- The callers keep working: `_remember_prompt` still writes mode 0600 atomically and `status_report` still prints a retry argv from a kept prompt; `uv run pytest tests/issue_watch -q` passes, including `test_module_boundaries.py`, `test_no_text.py` and `test_security_invariants.py`.

AC ids (source order):
T1.AC1: `read_prompts(state_dir)` exists and `_read_prompts` no longer does; a grep over `src/` and `tests/` finds no remaining reference to `_read_prompts`.
T1.AC2: New tests in `tests/issue_watch/test_cycle.py` show: a missing file gives `{}`; invalid JSON gives `{}`; a non-object JSON gives `{}`; a file with a non-string key or value keeps only the string pairs; a valid file returns its pairs.
T1.AC3: The callers keep working: `_remember_prompt` still writes mode 0600 atomically and `status_report` still prints a retry argv from a kept prompt; `uv run pytest tests/issue_watch -q` passes, including `test_module_boundaries.py`, `test_no_text.py` and `test_security_invariants.py`.
Global constraints: ## Constraints

- Scope is option (c) of the source (section 1). Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty (steps H1 to H10 of `src/superclaude/core/WORKER-CONTRACT.md`) and are only counted by the new command. Out of scope, each its own issue: a scheduler or wake timer (issue 757), any change to `/sc:sweep` or `src/superclaude/cli/sweep/`, any change to watcher launching, to the adoption row schema or to `dispatch.json`, a second claim store, and the proposed verbs of `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`.
- The command is read-only: no write, no lock, no rename, no subprocess, no network, no GitHub or ClickUp call, no migration save. Its output is data and authorizes nothing; claim-status, steps-check, the grant row and `adopt-create` still decide.
- Edit sources only under `src/superclaude/`, `tests/` and `docs/designs/`. The generated project mirrors made by `make sync-dev` are never edited by hand.
- Existing pinned tests must stay green. The wake-order bullet of the contract must stay word for word inside `docs/designs/issue-watcher-status-pipelines.md` (parity test in `tests/skills/test_worker_contract.py`); the step markers `(1) read` of `claim-status`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` keep their order. The write-sign scan of `tests/issue_watch/test_security_invariants.py` (only `complete.py` and `repo_init.py` may contain a write sign), the membership scan of `tests/issue_watch/test_membership_single_path.py`, and the import-boundary scan of `tests/issue_watch/test_module_boundaries.py` all cover the new module and the edited watcher files.
- The closed `report` word set is one module constant with seven words: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief`, `adoption-row-invalid`, `next-steps-unreadable` (source section 4.1) and `worktree-too-large` (source section 5, step 5, which section 4.1 omits). A `worktree-too-large` row carries the `worktree` path in place of an `issue`.
- The live run of source section 10 needs a test issue named by the owner and the outward-action grants of the contract. This plan only prepares its record; no task runs it, and every row stays `Not observed` until a run exists.
Start sha: b3de5877304114bf4610a8bfd1953c1ca63674ac
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 47af2574a..3836b835f 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -1990,7 +1990,7 @@ Pipeline that chose the prompt (R23), so the prompt is kept beside it.
 """
 
 
-def _read_prompts(state_dir: Path) -> dict[str, str]:
+def read_prompts(state_dir: Path) -> dict[str, str]:
     """The kept prompts; an unreadable or malformed file reads as none."""
     try:
         data = json.loads((state_dir / PROMPTS_FILE).read_text(encoding="utf-8"))
@@ -2005,7 +2005,7 @@ def _remember_prompt(state_dir: Path, n: int, prompt: str) -> None:
     """Keep ``prompt`` for issue ``n`` (mode 0600, atomic). Best effort: a failure
     only means ``status`` prints no retry command for this launch."""
     try:
-        data = _read_prompts(state_dir)
+        data = read_prompts(state_dir)
         data[str(n)] = prompt
         tmp = state_dir / (PROMPTS_FILE + ".tmp")
         fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
@@ -2125,7 +2125,7 @@ def status_report(
     since = store.disabled_since()
     next_at = doc.next_permitted_at
     orca = _retry_orca(which)
-    kept = _read_prompts(getattr(store, "state_dir", Path("/nonexistent")))
+    kept = read_prompts(getattr(store, "state_dir", Path("/nonexistent")))
     stale: list[dict] = []
     retry: list[dict] = []
     pending_items: dict[int, dict] = {}
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 52f778fbe..dc3bdf223 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -8504,3 +8504,36 @@ def test_status_roster_warning_pending_cycle_in_progress__t_status(tmp_state):
         )
     )
     assert cycle._roles_warning(log) == {"role_read_kind": "gh_timeout", "wait_s": None}
+
+
+def test_read_prompts_is_public_and_the_private_name_is_gone__i770(tmp_state):
+    assert callable(cycle.read_prompts)
+    assert not hasattr(cycle, "_read_prompts")
+
+
+def test_read_prompts_reads_none_for_a_missing_or_bad_file__i770(tmp_state):
+    prompts = tmp_state.state_dir / cycle.PROMPTS_FILE
+    assert cycle.read_prompts(tmp_state.state_dir) == {}  # missing file
+    prompts.write_text("{not json", encoding="utf-8")
+    assert cycle.read_prompts(tmp_state.state_dir) == {}  # invalid JSON
+    prompts.write_text('["a", "b"]', encoding="utf-8")
+    assert cycle.read_prompts(tmp_state.state_dir) == {}  # not an object
+
+
+def test_read_prompts_keeps_only_the_string_pairs__i770(tmp_state):
+    prompts = tmp_state.state_dir / cycle.PROMPTS_FILE
+    prompts.write_text(
+        json.dumps({"9": "/sc:issue --claim 9", "10": 5, "11": None, "12": "ok"}),
+        encoding="utf-8",
+    )
+    assert cycle.read_prompts(tmp_state.state_dir) == {
+        "9": "/sc:issue --claim 9",
+        "12": "ok",
+    }
+
+
+def test_read_prompts_returns_a_valid_file_unchanged__i770(tmp_state):
+    prompts = tmp_state.state_dir / cycle.PROMPTS_FILE
+    data = {"7": "/sc:issue --claim 7 --pipeline none --stage plan"}
+    prompts.write_text(json.dumps(data), encoding="utf-8")
+    assert cycle.read_prompts(tmp_state.state_dir) == data

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:54:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-770
call codegraph only when index_state: fresh, never to widen scope
Dependents of the renamed symbol not in the diff (Q2b): none. codegraph_callers of `_read_prompts` (before the edit) gave `_remember_prompt` and `status_report`, both in src/superclaude/cli/issue_watch/cycle.py (in the diff); a word-boundary grep over src/ and tests/ for `_read_prompts` and `read_prompts` finds only those definition and call lines.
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
