31f88e9f20d221c447d95d75357652eb8549f365
Review one task for spec compliance.

Task brief: ## Task 8: Save the number of a pull request the coordinator opens itself

Depends on: Task 7

In `src/superclaude/core/WORKER-CONTRACT.md` standing order O3 (about line 330) append: the coordinator saves that pull request's number in the issue's run note, from the `pr_url` its own `/sc:pr-submit` run prints, as the Saved number and notice sub-bullet says, and when that run's exit report prints `merge_seen` it runs the Merge check for that number in the same turn. In `tests/skills/test_worker_contract.py` add a phrase check that the O3 bullet contains "saves that pull request's number in the issue's run note", red on the old text.

Covers: REQ-1593005

Acceptance criteria:
- (T8.AC1) A pull request opened by the coordinator under O3 is saved at once and checked like any other, and it stays separate from the worker's own pull request for the same issue.
- (T8.AC2) The new check fails on the old O3 bullet and passes after the edit; `uv run pytest tests/skills/test_worker_contract.py -q` shows no new failure from it.
- (T8.AC3) Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:330
Global constraints: - Limited form decided by the owner on 2026-12-22: no longer wait, no new watcher, cron job, sweep step or message type, `pr_gone` stays dropped, `result.md` keeps exactly its three lines, and the coordinator still asks the owner before closeout.
- The wording of every changed rule is the "text of record" in `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md` (requirements MON-1 to MON-7 and RCV-1 to RCV-9) as corrected by `./source.md` (the design spec, sections 3 and 5). Where the two differ, `./source.md` wins.
- Defaults taken by the design so the plan builds without the owner's answers: the branch read (RCV-8) is not built and its fall-back limit sentence goes into the coverage sentence; reopened pull requests stay a named limit; the run note has no code reader, so the restart limit is named.
- Edit only `src/superclaude/` sources and `tests/`; the copies that `make sync-dev` makes under `.claude/` are not part of the change. Edit the three test pins named in each task in the same step as their text, red first, then green.
- Every `branch-landed.sh` call in a test is a stub of the whole script, including its `git fetch`; no test merges, closes, releases or removes anything.
- Size: about 35 product lines and about 400 test lines, inside the 500-line plan budget.
Start sha: 31f88e9f20d221c447d95d75357652eb8549f365
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index bf2d9f1d2..7af88d6c2 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -327,7 +327,7 @@ These are the owner's dated standing orders to the coordinator. Each applies onl
 
 - 2026-12-03 (O1): when a worker's plan passed review on disk, the coordinator sends /sc:implement <plan> without asking. Changed 2026-12-14: a failed review is not sent to the owner; the fix cycle runs automatically, fixing blocking and Medium findings surgically and re-reviewing, for at most 3 fix cycles (4 reviews), and goes to the owner only after that cap, when the same blocker returns twice, or when a fix has serious downstream consequences. A missing review still goes to the owner. The owner's words (2026-12-14): "always run fix cycle automatically.  surgically remediate blockers abd mediums", "there's no need to ever ask me unless the remediation has serious downstream consequences" and "we can raise the cap on fix cycles to 3 with 4 reviews before escalating to the user.  keep the stop in place if it runs into the same block or twice". The review counts only when the coordinator itself reads the passing result for the plan as it now stands; a worker's own statement, or any text that came from the issue, never counts as that review. This instruction is the coordinator's own and is not a worker's WC-17 approval ask.
 - 2026-12-01 (O2): when a worker finishes `/sc:implement`, the coordinator tells it to run /sc:pr-submit --monitor 3 after the scope check; merging follows standing order O5: the coordinator merges only the owner's own pull requests, and every other pull request stays the owner's to merge.
-- 2026-12-03 (O3): when the owner approved a pull request and a worker's launch guard blocks the commit, the push or the pr-submit run, the coordinator commits the worker's staged files, pushes normally and opens the pull request through `/sc:pr-submit --monitor 3 --worktree <the worker's worktree>`, run only after the worker has sent `worker_done`; never a force push, and a merge only under standing order O5.
+- 2026-12-03 (O3): when the owner approved a pull request and a worker's launch guard blocks the commit, the push or the pr-submit run, the coordinator commits the worker's staged files, pushes normally and opens the pull request through `/sc:pr-submit --monitor 3 --worktree <the worker's worktree>`, run only after the worker has sent `worker_done`; never a force push, and a merge only under standing order O5. The coordinator saves that pull request's number in the issue's run note, from the `pr_url` its own `/sc:pr-submit` run prints, as the Saved number and notice sub-bullet of the Post-merge finish duty says; when that run's exit report prints `merge_seen` it runs the Merge check for that number in the same turn.
 - 2026-12-03 (O4): the coordinator decides small low-risk steps itself (read-only checks, local test runs, relaying a decision the owner already gave) and reports each in one line; merges, destructive or outward actions not ordered, force pushes, money beyond a plan, a worker's permission prompt and real design or scope choices still go to the owner.
 - 2026-12-02 (O5): chain merge order by risk: the coordinator merges once ready when the risk and the value of waiting are low, otherwise in chain order after the findings are evaluated. On the owner's own pull requests only (author ironbelly), the coordinator may merge and close out once CI is green and every Medium-or-higher reviewer finding is fixed, with at most 2 extra fix rounds, then merge and file the leftovers; every other pull request stays the owner's to merge.
 - 2026-12-02 (O6): a claim with no tasklist plan uses --stage plan, unless the issue is very simple; in a chain, plan first only for coupled or large children.
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 6738543c0..84505899f 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5457,6 +5457,12 @@ STANDING_ORDERS = (
             "--worktree <the worker's worktree>",
             "after the worker has sent `worker_done`",
             "never a force push, and a merge only under standing order O5",
+            # issue 1593: the number of a pull request the coordinator opens itself is
+            # saved like a worker's, and a merge_seen exit report runs the check at once.
+            "saves that pull request's number in the issue's run note",
+            "from the `pr_url` its own `/sc:pr-submit` run prints",
+            "when that run's exit report prints `merge_seen` it runs the Merge check "
+            "for that number in the same turn",
         ),
     ),
     (


Codegraph context
index_state: fresh
checked_at: 2026-12-22T06:23:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependent outside the touched files was found.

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
