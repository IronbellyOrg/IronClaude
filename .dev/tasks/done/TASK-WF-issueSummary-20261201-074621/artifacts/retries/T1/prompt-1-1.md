72a8c97c5cbf8bfc1cb347d6abe8566793b4c376
Review one task for spec compliance.

Task brief: ## Task 1: Write the scope reconciliation record

Create `./artifacts/scope-reconciliation.md` in this package. For each "Done when" item of issue 590 (read workers beyond 50 or explain every skip; show settled workers with no read contract separately; regression checks; before/after live counts) give one row: delivered by PR 937, 945 or 948 with the test that pins it (for example `tests/sweep/test_probes_allowlist.py` 101 and 250 worker paging, threaded equality, show-cap reason, removed-worktree reason), or remaining and owned by Task 2 to Task 6. Record the one open decision: the unread-result wording is shown as a separate group inside "could not determine" (this plan's choice) rather than as a ninth class, because a ninth class would change `CLASSES` and the pinned JSON contract; state this as UNRESOLVED for the owner to confirm and name issue 954 as not folded in.

Acceptance criteria (ids Ti.ACk in order):
T1.AC1: `./artifacts/scope-reconciliation.md` exists and has one row per Done-when item, each naming either a PR number plus a test file or one of Task 2 to Task 6.
T1.AC2: The file contains a line starting `Decision (unresolved, owner to confirm):` that names the separate group choice and the ninth-class alternative, or, once the owner has answered in chat, a line starting `Decision (confirmed by the owner in chat on <date>):` that names the retained choice (B1). Task 1 records the confirmed decision in this same file (B1).

Global constraints: - Scope is the sweep subsystem only (`src/superclaude/cli/sweep/`, `tests/sweep/`, the sweep command and skill text). Do not build contract storage or retention; that is open issue 954.
- Do not reimplement the delivered fixes of PRs 937, 945 and 948 (paged worker list, demand-sized reads, relative contract paths, removed-worktree reason). Reuse their tests.
- Keep the eight class names in `src/superclaude/cli/sweep/models.py` (`CLASSES`) and the JSON `summary` key set unchanged: `tests/sweep/test_cli_contract.py` pins both exactly. A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.
- The sweep stays read-only. Keep the five-minute minimum between coordinator sweeps and no cleanup or retry from a label (WC-16).
- Accepted limitations FIN-F7 and D-01 on parent issue 534 and the 194 contracts accepted as lost on issue 766 stay out of scope.
- Edit `src/superclaude/` sources only, then run `make sync-dev`; never stage `.claude/` mirrors. Primitive text names installed paths, not `src/superclaude/...`.
Start sha: 72a8c97c5cbf8bfc1cb347d6abe8566793b4c376
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/scope-reconciliation.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/scope-reconciliation.md
new file mode 100644
index 000000000..f74a885a6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-074621/artifacts/scope-reconciliation.md
@@ -0,0 +1,19 @@
+# Scope reconciliation for issue 590
+
+Issue 590: the first live sweep classified 1 of 264 sessions (show cap of 50, finished workers need an unread contract). Base checked: `origin/integration` as the issue summary names it (`2eba2d81f`). Sources: `./source.md` and the tests named below, read on disk on 2026-12-01.
+
+| Done-when item of issue 590 | Status | Delivered by or owned by | Test or evidence that pins it |
+|---|---|---|---|
+| 1. Read workers beyond the old 50-detail limit, or explain every skip | Delivered (code); one comment still says the old cap | PR 937 (paged worker list, demand-sized detail reads, threads; commit fceddeb72). Task 5 only fixes the stale `min(D, 50)` comment and documents the bounds. | `tests/sweep/test_probes_allowlist.py`: `test_large_runs_get_one_worker_show_per_worker` (101 and 250 workers, line 1312), `test_every_worker_page_is_followed_for_a_large_run` (100, 101, 250, line 1615), `test_sequential_and_parallel_shows_give_equal_rows` (threaded equality, line 1334), `test_an_explicit_show_cap_of_50_still_cuts_60_rows_to_50_shows` (show-cap reason, line 1242), `test_shows_the_time_budget_cuts_are_reported_unscanned_with_the_existing_reason` (line 1394) |
+| 2. Show settled workers with no read contract separately, not mixed into the general "could not determine" rows | Remaining | Owned by Task 2 (report split), Task 3 (tests), Task 4 (command text). PRs 945 and 948 improved contract discovery and the removed-worktree reason (commits 381045fc1, 12e440692), so fewer workers land here, but a settled worker without a parsed contract still prints in the general table. | `tests/sweep/test_classify.py` lines 645-673 pin the current unknown fallback (note `NOTE_NO_CONTRACT`, `classify.py:87`). Removed-worktree reason: `test_a_contract_in_a_removed_worktree_says_the_worktree_is_gone` (`test_probes_allowlist.py:2516`), delivered by PR 948. |
+| 3. Regression checks | Partly delivered, partly remaining | Paging, demand sizing, equality and skip reasons: delivered by PR 937 with the tests in row 1; reuse them, do not duplicate. Grouping and the literal: Task 3. | New tests in `tests/sweep/test_report.py` and one assertion in `tests/sweep/test_cli_contract.py` (Task 3). |
+| 4. Record before and after live counts | Remaining | Owned by Task 6 (one live read-only sweep, owner granted in chat), after Task 5 and, with the wording retained, Task 2. | `./artifacts/live-comparison.md` (Task 6). Baseline: `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md`. |
+
+## Not folded in
+
+- Issue 954 (keep contracts for future sweeps, a checked fallback in the sweep) is not part of this work. It stays open and no contract storage or retention is built here.
+- The 194 contracts accepted as lost on issue 766, and accepted limitations FIN-F7 and D-01 on parent issue 534, stay out of scope.
+
+## Decision
+
+Decision (confirmed by the owner in chat on 2026-12-01): the settled-with-no-contract wording is shown as a separate group inside "could not determine", titled "Settled workers with no contract read", rather than as a ninth class. A ninth class would change `CLASSES` in `src/superclaude/cli/sweep/models.py` and the JSON `summary` key set that `tests/sweep/test_cli_contract.py` pins exactly. Owner's words (relayed by the coordinator): "yes, keep the finished-but-unread group as a separate group inside could not determine (no ninth class)". The owner also said Task 6 may run one live read-only sweep. (B1)

Codegraph context: index_state: fresh, checked_at: 2026-12-01T21:33:31Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-590, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-590. Call codegraph only when index_state: fresh, never to widen scope. Q2b: this task changed no symbol, so there are no dependents to list.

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
