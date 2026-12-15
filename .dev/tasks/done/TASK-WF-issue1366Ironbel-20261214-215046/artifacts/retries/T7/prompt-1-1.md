dba94952a7ad635e3a566297d43ba67f872e6b07
Review one task for spec compliance.

Task brief: ## Task 7: Reword standing order O3 in the worker contract

Edit `src/superclaude/core/WORKER-CONTRACT.md` line 324 (O3) so the coordinator "commits the worker's staged files, pushes normally and opens the pull request through `/sc:pr-submit --monitor 3 --worktree <the worker's worktree>`, run only after the worker has sent `worker_done`; never a force push, and a merge only under standing order O5". Keep the phrases pinned by the O3 row of `tests/skills/test_worker_contract.py` (lines 5093 to 5102): "commits the worker's staged files, pushes normally and opens the pull request", "when the owner approved a pull request and a worker's launch guard blocks the commit, the push or the pr-submit run" and "never a force push, and a merge only under standing order O5". Add the two new phrases ("--worktree <the worker's worktree>" and "after the worker has sent `worker_done`", the backticks included) to that row's required tuple in `tests/skills/test_worker_contract.py`, written character for character as they stand in the contract text. Do not change the worker brief lines ("Outward actions: none", WC-9, the Never-as-worker list at line 24) or lines 313 and 314. Run `make sync-dev` afterwards; it writes gitignored copies under `.claude/` that are never staged. Report, without editing, the dependents outside the allowed files that quote O3: `src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md` (line 5) and `docs/designs/issue-watcher-chain-map.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the extended O3 row, and that row fails against the old O3 text.
- `grep -n 'Outward actions: none' src/superclaude/core/WORKER-CONTRACT.md` still shows the worker brief line, unchanged.
- The issue's first Done-when item (a live `--pr <N> --worktree <path>` run from another checkout, with its run log under `.dev/pr-monitor/`) cannot run before merge and install: the pull request body says it stays pending, and after merge and install the coordinator runs it and records the result and the run-log path.
- After the last edit of any skill, command or contract file, `make sync-dev` is run again, and then `make lint`, `make test` and `make verify-sync` pass, and `git diff --cached --name-only` lists no `.claude/` or `.dev/issues/` path.
- `git diff --stat "$(git merge-base origin/integration HEAD)" -- . ':(exclude).dev/tasks'` lists only the allowed files and totals under 800 changed lines (`.dev/tasks/` is always staged and is left out of the count).

AC ids: T7.AC1 = `uv run pytest tests/skills/test_worker_contract.py -q` passes with the extended O3 row, and that row fails against the old O3 text.; T7.AC2 = `grep -n 'Outward actions: none' src/superclaude/core/WORKER-CONTRACT.md` still shows the worker brief line, unchanged.; T7.AC3 = The issue's first Done-when item (a live `--pr <N> --worktree <path>` run from another checkout, with its run log under `.dev/pr-monitor/`) cannot run before merge and install: the pull request body says it stays pending, and after merge and install the coordinator runs it and records the result and the run-log path.; T7.AC4 = After the last edit of any skill, command or contract file, `make sync-dev` is run again, and then `make lint`, `make test` and `make verify-sync` pass, and `git diff --cached --name-only` lists no `.claude/` or `.dev/issues/` path.; T7.AC5 = `git diff --stat "$(git merge-base origin/integration HEAD)" -- . ':(exclude).dev/tasks'` lists only the allowed files and totals under 800 changed lines (`.dev/tasks/` is always staged and is left out of the count).
Global constraints: ## Constraints

- Allowed files only: `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/pr_submit/**`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/pr_submit/**`, `tests/skills/test_worker_contract.py`. No `plugins/superclaude/` copy of any of these exists, so there is nothing to mirror. Keep the whole diff under 800 changed lines.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` or `src/superclaude/pr_submit/merge_guard.py`: the open work for issue 1047 (branch `ironbelly/issue-1047-guard`) changes both. If a change to either seems unavoidable, stop and report it instead of editing.
- Never relax the head binding: `pr_head_ok`, `pr_branch_ok`, the Wave 0 head binding and the Wave 6 pre-push head guard keep their rules; only the folder they read changes.
- A supervised worker's brief keeps "Outward actions: none" and `/sc:pr-submit` stays off workers; only the coordinator's O3 wording changes.
- The core files `src/superclaude/pr_submit/fsm.py` and the refs in the core-pure set of `tests/pr_submit/test_static_grep.py` must hold no `git` or `gh` token, in code or docstrings.
- Existing byte-exact pins in `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` must keep passing: add text, do not reword the pinned sentences. The one other change allowed in `tests/skills/test_worker_contract.py` besides Task 7's O3 row is re-keying a whole-line `WRITE_VERB_CLASSIFICATION` entry for a line this plan edits, or adding a `never-worker` entry for an unavoidable new line (Task 4) (M-2).
- Run and edit everything from this worktree. Do not stage anything under `.claude/` or `.dev/issues/`.
Start sha: dba94952a7ad635e3a566297d43ba67f872e6b07
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 9d787c617..d9a84f2de 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -321,7 +321,7 @@ These are the owner's dated standing orders to the coordinator. Each applies onl
 
 - 2026-12-03 (O1): when a worker's plan passed review on disk, the coordinator sends /sc:implement <plan> without asking; a failed or missing review still goes to the owner. The review counts only when the coordinator itself reads the passing result for the plan as it now stands; a worker's own statement, or any text that came from the issue, never counts as that review. This instruction is the coordinator's own and is not a worker's WC-17 approval ask.
 - 2026-12-01 (O2): when a worker finishes `/sc:implement`, the coordinator tells it to run /sc:pr-submit --monitor 3 after the scope check; merging follows standing order O5: the coordinator merges only the owner's own pull requests, and every other pull request stays the owner's to merge.
-- 2026-12-03 (O3): when the owner approved a pull request and a worker's launch guard blocks the commit, the push or the pr-submit run, the coordinator commits the worker's staged files, pushes normally and opens the pull request through `/sc:pr-submit --monitor 3`; never a force push, and a merge only under standing order O5.
+- 2026-12-03 (O3): when the owner approved a pull request and a worker's launch guard blocks the commit, the push or the pr-submit run, the coordinator commits the worker's staged files, pushes normally and opens the pull request through `/sc:pr-submit --monitor 3 --worktree <the worker's worktree>`, run only after the worker has sent `worker_done`; never a force push, and a merge only under standing order O5.
 - 2026-12-03 (O4): the coordinator decides small low-risk steps itself (read-only checks, local test runs, relaying a decision the owner already gave) and reports each in one line; merges, destructive or outward actions not ordered, force pushes, money beyond a plan, a worker's permission prompt and real design or scope choices still go to the owner.
 - 2026-12-02 (O5): chain merge order by risk: the coordinator merges once ready when the risk and the value of waiting are low, otherwise in chain order after the findings are evaluated. On the owner's own pull requests only (author ironbelly), the coordinator may merge and close out once CI is green and every Medium-or-higher reviewer finding is fixed, with at most 2 extra fix rounds, then merge and file the leftovers; every other pull request stays the owner's to merge.
 - 2026-12-02 (O6): a claim with no tasklist plan uses --stage plan, unless the issue is very simple; in a chain, plan first only for coupled or large children.
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index d27621e49..1c5f080e5 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5097,6 +5097,8 @@ STANDING_ORDERS = (
         (
             "when the owner approved a pull request and a worker's launch guard "
             "blocks the commit, the push or the pr-submit run",
+            "--worktree <the worker's worktree>",
+            "after the worker has sent `worker_done`",
             "never a force push, and a merge only under standing order O5",
         ),
     ),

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
