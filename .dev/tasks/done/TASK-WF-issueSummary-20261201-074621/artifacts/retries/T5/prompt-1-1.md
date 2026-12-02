53ce5288afa496855eebc6148a96c3f7cbe5f65f
Review one task for spec compliance.

Task brief: ## Task 5: Replace the obsolete show-cap wording and state the bounds in one place

In `src/superclaude/cli/sweep/probes.py` rewrite the `_orca_reads` docstring (lines 1314-1318), which still says `min(D, 50)`, to describe the current rule: the default `Budget(shows=None)` sizes the detail reads from worker demand, so only the 90-second time budget bounds them, and an explicit integer cap is split across Runs. Extend the comment block above `WORKER_LIST_PAGE` (lines 108-112) with the single list of bounds: page size 100, at most 50 pages, five threads, 90-second total, 10-second per call, and that every skipped read is recorded as an unscanned source with its reason. Change comments only; no behavior change.

Acceptance criteria (ids Ti.ACk in order):
T5.AC1: `grep -n "min(D, 50)" src/superclaude/cli/sweep/probes.py` prints nothing.
T5.AC2: The bounds comment names `WORKER_LIST_PAGE`, `WORKER_LIST_MAX_PAGES`, `SHOW_THREADS` and the 90- and 10-second budget values that `Budget.__init__` (`probes.py:160-169`) actually uses.
T5.AC3: `uv run pytest tests/sweep/test_probes_allowlist.py -v` passes unchanged, including the default-versus-explicit-cap test near line 1224 and the 101 and 250 worker paging tests.

Global constraints: - Scope is the sweep subsystem only (`src/superclaude/cli/sweep/`, `tests/sweep/`, the sweep command and skill text). Do not build contract storage or retention; that is open issue 954.
- Do not reimplement the delivered fixes of PRs 937, 945 and 948 (paged worker list, demand-sized reads, relative contract paths, removed-worktree reason). Reuse their tests.
- Keep the eight class names in `src/superclaude/cli/sweep/models.py` (`CLASSES`) and the JSON `summary` key set unchanged: `tests/sweep/test_cli_contract.py` pins both exactly. A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.
- The sweep stays read-only. Keep the five-minute minimum between coordinator sweeps and no cleanup or retry from a label (WC-16).
- Accepted limitations FIN-F7 and D-01 on parent issue 534 and the 194 contracts accepted as lost on issue 766 stay out of scope.
- Edit `src/superclaude/` sources only, then run `make sync-dev`; never stage `.claude/` mirrors. Primitive text names installed paths, not `src/superclaude/...`.
Start sha: 53ce5288afa496855eebc6148a96c3f7cbe5f65f
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index afa696b67..3cde43030 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -105,6 +105,12 @@ OUTPUT_LIMIT = 8 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
 CONTRACT_LIMIT = LEDGER_LIMIT = 1024 * 1024  # proposed (DESIGN 17 open item 19)
 LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
 TRANSCRIPT_TAIL = 256 * 1024  # proposed (DESIGN 17 open item 19)
+# Bounds on the Orca worker reads, all in one place (issue 590). The worker list is read in
+# pages of ``WORKER_LIST_PAGE`` (100) workers, at most ``WORKER_LIST_MAX_PAGES`` (50) pages per
+# Run; ``SHOW_THREADS`` (5) threads read the ``worker-show`` replies; ``Budget.__init__`` allows
+# 90 seconds in total and 10 seconds per call. By default only that time budget bounds the
+# shows. Every read that is skipped (page cap, an explicit show cap, time) is recorded as an
+# unscanned source with its reason, never dropped silently.
 WORKER_LIST_PAGE = 100  # page size from the 1.0a capture; also the largest ``--limit``
 WORKER_LIST_MAX_PAGES = 50  # same page cap as the Run-list builder (ledger.py)
 # Threads that read the ``worker-show`` replies (issue 766 measured 4.6 times faster at five
@@ -1313,8 +1319,10 @@ def _orca_reads(
 ) -> list[OrcaObservation]:
     """worker-list and task-list (ready and all) for every Run, then worker-show.
 
-    The shows start only after every ``worker-list`` is read, so the show cap is split by
-    the rows each Run really has (DESIGN 7.1: ``min(D, 50)``).
+    The shows start only after every ``worker-list`` is read. With the default
+    ``Budget(shows=None)`` the show allowance is sized from the workers the Runs hold, so only
+    the 90-second time budget bounds the shows; an explicit integer cap is split across the
+    Runs by the rows each one really has. The bounds are listed above ``WORKER_LIST_PAGE``.
     """
     rows: list[OrcaObservation] = []
     fetched: list[tuple[str, list[dict], list[dict], dict[str, dict]]] = []

Codegraph context: index_state: fresh, checked_at: 2026-12-01T21:33:31Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-590, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-590. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (the diff changes one comment block and one docstring; no symbol or behaviour changed). Extras observed by the orchestrator after the edit: `grep -n "min(D, 50)" src/superclaude/cli/sweep/probes.py` printed nothing (exit 1); `uv run ruff check` and `ruff format --check` on probes.py pass; `uv run pytest tests/sweep/test_probes_allowlist.py`: 398 passed, with no test file changed.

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
