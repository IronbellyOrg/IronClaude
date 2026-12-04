e8e2b167036b05023d732dd0f7e94959bf7c7c3f
Review one task for spec compliance.

Task brief: Task 9 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-823/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/TASK-WF-issueSummary-20261203-234545.md (lines 135 to 145; read them there). Task 9: "Add the line to the live-test record that names the pull request carrying the runbook change". Body, verbatim: This task is re-runnable: run it again after the branch is pushed. List the pull requests of this branch with `gh pr list --repo IronbellyOrg/IronClaude --head <branch> --state all --json number,state`. A pull request qualifies when `gh pr diff <number> --repo IronbellyOrg/IronClaude --name-only` lists `docs/designs/issue-watcher-setup.md`; a plan-stage pull request that carries only the plan does not. In `docs/designs/issue-watcher-live-test.md` add one line under Part B (after the "Still NOT RUN" line, near line 134; re-read the file first) in the form "Runbook rewrite for issue 823: pull request <number>", using the name for the item that the owner chose in decision 3 (for example "PR E", or only "issue 823"). Count the open qualifying pull requests. Exactly one: add the line, or correct the existing line that starts "Runbook rewrite for issue 823:" instead of adding a second. Two or more, or only merged ones: end blocked and say so, and add no line. None: write ./artifacts/task9-pending.md saying that no pull request carries the runbook change yet, add no line and end partial. The named follow-up is this same task re-run after the push, checked by the last acceptance bullet. Never merge, close or comment on a pull request.
AC ids, in source order (verbatim):
- T9.AC1: The record holds exactly one line that starts "Runbook rewrite for issue 823:", it names the qualifying pull request, `gh pr diff <number> --repo IronbellyOrg/IronClaude --name-only` lists `docs/designs/issue-watcher-setup.md`, and line 93 (the existing line naming pull request 1027) is unchanged.
- T9.AC2: The line does not start with a U-step or B-step id, so `tests/issue_watch/test_auto_retry_gate.py` still reads the same results and passes.
- T9.AC3: The task never merges, closes or comments on the pull request; the merge state is left to the coordinator's closeout.
- T9.AC4: When no pull request qualifies, ./artifacts/task9-pending.md exists, the record gains no line, and the task ends partial; when two or more open ones qualify, or only merged ones, the task ends blocked and the record gains no line.
Facts for the reviewer. (1) Decision 3 (recorded by the coordinator under the owner's standing rule): drop the name "PR E"; call this work "the issue 823 runbook rewrite"; so the line form "Runbook rewrite for issue 823: pull request <number>" is the name to use. (2) Pull requests of the branch `ironbelly/issue-823`, read with `gh pr list --repo IronbellyOrg/IronClaude --head ironbelly/issue-823 --state all --json number,state`: 1217 OPEN, 1195 MERGED, 1185 MERGED. `gh pr diff <n> --repo IronbellyOrg/IronClaude --name-only` lists the runbook for 1217 (yes) and 1195 (yes, merged), and not for 1185 (the plan only, merged). So exactly one open pull request qualifies: 1217. (3) Result of the checks run on this tree: the count of lines starting "Runbook rewrite for issue 823:" in `docs/designs/issue-watcher-live-test.md` is 1 (line 136); line 93 is still "- Pull request 1027 on `IronbellyOrg/IronClaude`, merged 2026-12-01T21:11:31Z ..."; the whole diff of the record against the start snapshot is the added line and one blank line; `uv run pytest tests/issue_watch/test_auto_retry_gate.py tests/docs/` printed "82 passed". (4) The earlier file `./artifacts/task9-pending.md` of this package was written before pull request 1217 existed, when no open pull request qualified; it is a record of that earlier partial state, and the task is the re-run it names. (5) Judge only the live-test record change (shown below as a diff). Read the real file from disk.
Global constraints: the plan's `## Constraints` section, lines 17 to 26 of the plan file named in the task brief (read them there, and the runbook-file rule of its scope bullet; a quote you cite as a breach must be byte-present in that section or in the task text above).
Start sha: e8e2b167036b05023d732dd0f7e94959bf7c7c3f
Diff against the start snapshot: Touched file of this task (modified): `docs/designs/issue-watcher-live-test.md`. Its diff against the start snapshot:

diff --git a/docs/designs/issue-watcher-live-test.md b/docs/designs/issue-watcher-live-test.md
index 1da8da275..333c1be15 100644
--- a/docs/designs/issue-watcher-live-test.md
+++ b/docs/designs/issue-watcher-live-test.md
@@ -133,6 +133,8 @@ U2: PASS (normal launch, 2026-12-02 19:28 to 19:30 UTC, disposable issue 1098, n
 
 Still NOT RUN: U5, U9 and U11 (they need the Orca restart, planned for the end of the work; the owner said wait). The retry gate `AUTO_RETRY_ALLOWED` stays False: it needs a recorded PASS for U1, U2 and U9; U1 and U2 now have one, and only U9 is missing. Nothing in this record opens it.
 
+Runbook rewrite for issue 823: pull request 1217
+
 ## Full-chain live test (issue 770)
 
 **Not run.** This section is the record that is ready to receive the full-chain run: cron tick, claim, listing, adoption, Run worker, result and `issue-pipeline complete`. No row below has been observed, so every verdict reads `Not observed` until a run produces the evidence named for it.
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
