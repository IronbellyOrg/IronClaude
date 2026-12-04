87acdede918a99da08580ab3d3bbb040ca584734
Review one task for spec compliance.

Task brief: ## Task 6: Run one read-only live sweep and write the comparison

Depends on: Task 5, and Task 2 only when the wording is retained (B1)

With the owner's authorization for a live read-only sweep, run `uv run superclaude sweep run --run <id>`, where `<id>` is `run_93bfa00cae2b` (the original Run) or the Run the owner names (B2). If Orca does not list that Run, write the `blocked:` outcome; the owner may name another Run, which then also goes in the file as not the original (B2). Before any count is tabled, the JSON `sources` entry named `orca worker-list <id>` must have `coverage` equal to `read`, else write the `blocked:` outcome (B2). Write `./artifacts/live-comparison.md`. Table the baseline from `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md` (264 rows: 1 waiting, 263 could not determine, 50 skipped worker reads, 45 read workers with no contract, 5 working-rule matches overridden, 163 transcript rows) against the new run: counts per class, the size of the new "Settled workers with no contract read" group, the number of cap-skipped or time-budget-skipped reads and their reasons, and the elapsed time. State which Run was used and, if it is not the original, that the comparison is not matched. If no live Run is reachable or the owner has not authorized it, write the file with outcome `blocked` and the reason; do not substitute invented numbers.

Acceptance criteria (ids Ti.ACk in order):
T6.AC1: `./artifacts/live-comparison.md` exists with a baseline column and a new-run column for each count above (except the group-size column when the wording is not retained (R3-1)), or a single `blocked:` line with the reason.
T6.AC2: When a live sweep ran: the file names the Run id, the sweep report path and the date, and says whether the Run is the original. A file holding only the `blocked:` line satisfies this list (B3).
T6.AC3: No file outside this package and the sweep report directory was written by the live run, and no worktree or terminal was closed.

Global constraints: - Scope is the sweep subsystem only (`src/superclaude/cli/sweep/`, `tests/sweep/`, the sweep command and skill text). Do not build contract storage or retention; that is open issue 954.
- Do not reimplement the delivered fixes of PRs 937, 945 and 948 (paged worker list, demand-sized reads, relative contract paths, removed-worktree reason). Reuse their tests.
- Keep the eight class names in `src/superclaude/cli/sweep/models.py` (`CLASSES`) and the JSON `summary` key set unchanged: `tests/sweep/test_cli_contract.py` pins both exactly. A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.
- The sweep stays read-only. Keep the five-minute minimum between coordinator sweeps and no cleanup or retry from a label (WC-16).
- Accepted limitations FIN-F7 and D-01 on parent issue 534 and the 194 contracts accepted as lost on issue 766 stay out of scope.
- Edit `src/superclaude/` sources only, then run `make sync-dev`; never stage `.claude/` mirrors. Primitive text names installed paths, not `src/superclaude/...`.
Start sha: 87acdede918a99da08580ab3d3bbb040ca584734
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/live-comparison.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/live-comparison.md
new file mode 100644
index 000000000..c404e3604
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/live-comparison.md
@@ -0,0 +1,36 @@
+# Live before and after counts for issue 590
+
+Outcome: a live read-only sweep ran (owner granted it in chat on 2026-12-01).
+
+- Command: `uv run superclaude sweep run --run run_93bfa00cae2b`, run from `/home/coder/workspaces/worktrees/IronClaude/issue-590`, exit code 0, on 2026-12-01 (observed `2026-12-01T21:40:17Z`).
+- Run used: `run_93bfa00cae2b`, the original Run of issue 590. It is the original, but the comparison is **not matched** (see "Why it is not matched").
+- Sweep report: `/home/coder/workspaces/worktrees/IronClaude/issue-590/.dev/sweeps/20261201-214017-sweep.md` (the `.dev/sweeps/` folder is git-ignored).
+- Worker list check: the JSON `sources` entries `orca worker-list run_93bfa00cae2b` and `orca worker-list run_93bfa00cae2b page 2` both have `coverage` equal to `read` (`./live-sweep-summary.json`, `sources_worker_list`).
+- Baseline: `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md` (observed 2026-11-17T06:56:33Z). Its figures are the ones the issue summary measured (`./source.md`).
+
+| Count | Baseline (2026-11-17) | New run (2026-12-01) |
+|---|---|---|
+| Sessions (rows) | 264 | 352 (162 Orca worker rows, 190 transcript rows) |
+| waiting on a person | 1 | 0 |
+| stalled (proved), fenced, working, finished, idle, person session (active) | 0 each | 0 each |
+| could not determine | 263 | 352 |
+| Worker detail reads skipped (show cap or time budget) | 50 | 0 (162 `orca worker-show` sources, all `read`) |
+| Reasons for skipped reads | show cap of 50 | none; the one unscanned source is a contract: `worktree removed: contract gone` |
+| Read workers with no contract | 45 | 162 (every Orca worker row carries the missing-contract note) |
+| Size of "Settled workers with no contract read" group | not available (group did not exist) | 162, printed as `### Settled workers with no contract read (162)` at line 458 of the new report, inside `## Could not determine` |
+| Working-rule matches overridden by tail-only uncertainty | 5 | not measured: the report and JSON carry no note for it, and no row is classed working |
+| Transcript rows | 163 | 190 |
+| Elapsed time (collected start to end) | 14 s | 19 s |
+| Worktrees in scope | 18 | 30 |
+
+## Why it is not matched
+
+- Same Run id and the same 6-hour window, but a different checkout root and a later date: 30 worktrees were in scope instead of 18, so the transcript rows and the could-not-determine total are not comparable one for one.
+- The baseline read 100 worker rows (first page only; "paging not yet captured") and skipped 50 detail reads. The new run read both worker-list pages and all 162 workers.
+- The `total_is_lower_bound` flag is still true in the new JSON; the report's own cause is remote hosts not scanned.
+
+## What the numbers show
+
+- The show cap no longer hides workers: 0 skipped reads, every worker was shown.
+- Every Orca worker still lands in could not determine, because none has a parsed contract. The new group lists all 162 of them in a table of their own, separate from the 190 transcript rows and other unknown rows. Why each worker has no contract was not investigated here (issue 954 and the 194 contracts accepted as lost on issue 766 are out of scope).
+- No file outside this package and the sweep report folder was written by the run, and no worktree or terminal was closed.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/live-sweep-summary.json b/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/live-sweep-summary.json
new file mode 100644
index 000000000..8e5211314
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/live-sweep-summary.json
@@ -0,0 +1,60 @@
+{
+ "observed_at": "2026-12-01T21:40:17Z",
+ "collected": {
+  "start": "2026-12-01T21:40:17Z",
+  "end": "2026-12-01T21:40:36Z"
+ },
+ "scope": {
+  "runs": [
+   "run_93bfa00cae2b"
+  ],
+  "root": "/home/coder/workspaces/worktrees/IronClaude/issue-590",
+  "worktrees": 30
+ },
+ "window": "6h",
+ "orca_available": true,
+ "summary": {
+  "counts": {
+   "waiting on a person": 0,
+   "stalled (proved)": 0,
+   "fenced": 0,
+   "working": 0,
+   "finished": 0,
+   "idle": 0,
+   "person session (active)": 0,
+   "could not determine": 352
+  },
+  "bound_reached": 0,
+  "visible": 352,
+  "historical": 0,
+  "total": 352,
+  "total_is_lower_bound": true
+ },
+ "report_path": "/home/coder/workspaces/worktrees/IronClaude/issue-590/.dev/sweeps/20261201-214017-sweep.md",
+ "sources_worker_list": [
+  {
+   "name": "orca worker-list run_93bfa00cae2b",
+   "coverage": "read",
+   "age_seconds": null,
+   "unscanned": null
+  },
+  {
+   "name": "orca worker-list run_93bfa00cae2b page 2",
+   "coverage": "read",
+   "age_seconds": null,
+   "unscanned": null
+  }
+ ],
+ "sources_unscanned": [
+  {
+   "name": "contract ctx_7cec9a04cd30",
+   "coverage": "unscanned",
+   "age_seconds": null,
+   "unscanned": "worktree removed: contract gone"
+  }
+ ],
+ "worker_show_sources": {
+  "total": 162,
+  "read": 162
+ }
+}
\ No newline at end of file

Codegraph context: index_state: fresh, checked_at: 2026-12-01T21:33:31Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-590, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-590. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none (no code changed in this task). Live evidence you may read (outside the retry folders): the full JSON the sweep printed, /tmp/impl/live.json (rows, sources, summary), the sweep report /home/coder/workspaces/worktrees/IronClaude/issue-590/.dev/sweeps/20261201-214017-sweep.md, and the baseline /home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md. Orchestrator facts: the command exited 0 after about 19 seconds; the run wrote only the report file under .dev/sweeps/ (git-ignored) and the package files; no worktree or terminal was closed by the run.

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
