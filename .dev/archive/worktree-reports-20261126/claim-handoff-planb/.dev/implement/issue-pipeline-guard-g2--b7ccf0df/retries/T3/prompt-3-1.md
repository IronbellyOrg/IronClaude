81e81eec61d96052ce58f2a3f866b2c3c4c3d5ce
Review one task for spec compliance.

Task brief: ## Task 3: design note and any doc that states the rule

AC:
- T3.AC1: `docs/designs/issue-pipeline-guard-g2.md`: section 5 rule (line 32) says the worker passes no `--to` and any `--to` is blocked; the "Known residual risk (found in the PR #591 review)" paragraph is replaced by one sentence saying the gap is closed by this rule, with the fail-closed risk of fact 3 named.
- T3.AC2: `grep -rn "names .run:<id>\|--to. names\|run:<id>" docs/designs docs/architecture` hits are each checked; a statement of the old rule is corrected, other hits (Orca address forms, `dispatchReportMailbox`) are left.
- T3.AC3: The design note names no new open fact beyond fact 3.
Global constraints: ## Out of scope

No change to the launch record, `orca_worktree.py`, the brief, `release-worker`, or any non-worker session. No live test, commit or push.
Start sha: 81e81eec61d96052ce58f2a3f866b2c3c4c3d5ce
Diff against the start snapshot (git diff 81e81eec61d96052ce58f2a3f866b2c3c4c3d5ce cde328198f4970b9ee07eb69e44c72f36ff0153b, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T14:36:30Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Shell and markdown files are not in the graph, so the dependents were checked with Grep.
diff --git a/docs/designs/issue-pipeline-guard-g2.md b/docs/designs/issue-pipeline-guard-g2.md
index 956de21d4..8c96517e9 100644
--- a/docs/designs/issue-pipeline-guard-g2.md
+++ b/docs/designs/issue-pipeline-guard-g2.md
@@ -27,13 +27,13 @@ A worker is bound by the strict launch marker: its first prompt carries `[sc-lau
 
 ## 5. The address a bound worker may send to
 
-Letting a bound worker run `orchestration send` and `ask` would otherwise let it message another worker or every worker. Orca's own help (`orca orchestration send --help`, 2026-11-17) lists the address forms `run:<id>`, `dispatch:<id>`, a legacy handle and the groups `@all`, `@idle` and `@worktree:<id>`; it says that from an active Dispatch an omitted recipient defaults to the owning Run mailbox, and that `heartbeat` and `worker_done` cannot target groups. `ask` takes only `--to <run:id>`.
+Letting a bound worker run `orchestration send` and `ask` would otherwise let it message another worker or every worker. Orca's own help (`orca orchestration send --help`, 2026-11-17) lists the address forms `run:<id>`, `dispatch:<id>`, a legacy handle and the groups `@all`, `@idle` and `@worktree:<id>`; it says that from an active Dispatch an omitted recipient defaults to the owning Run mailbox, and that `heartbeat` and `worker_done` cannot target groups. `ask` accepts only a `run:<id>` as `--to`, and its help says a new question from an active Dispatch defaults to the owning Run mailbox (`orca orchestration ask --help`, 2026-11-17).
 
-**The coordinator-only address rule (Task 14 turns this into tests):** the allow-list admits `orchestration send` and `orchestration ask` for a bound session only when the command has no `--to`, or its `--to` names `run:<id>`; a command with `--to dispatch:<anything>`, `--to @all`, any other group, a legacy handle or any other `--to` value is blocked as ESCAPE. Every other orca word stays blocked.
+**The coordinator-only address rule (Task 14 turns this into tests; changed after the PR #591 review):** the allow-list admits `orchestration send` and `orchestration ask` for a bound session only when the command has no `--to` at all, so Orca uses its default, the worker's own coordinator Run. Any `--to` (`--to x`, `--to=x`, any letter case, any `run:<id>` included) is blocked as ESCAPE, as is `--run`, `--environment` and `--pairing-code`. Every other orca word stays blocked.
 
 If the first measurement below shows the guard cannot read the address reliably, Task 14 records the residual risk instead, in one paragraph in this note: a bound worker could message another worker, and the coordinator treats any message it did not ask for as untrusted data.
 
-**Known residual risk (found in the PR #591 review):** the guard checks only that `--to` has the shape `run:<id>`. It does not check that the id is the worker's own coordinator Run, because the hook has no trusted source for that id (neither the marker nor the pending record carries it). A bound worker that learns another Run's id could message that Run's mailbox. The coordinator must treat any message it did not ask for as untrusted data. Closing this needs the coordinator's Run id recorded in the pending record at launch; that is a follow-up, not part of this change.
+**Run-address gap (found in the PR #591 review, closed here):** an earlier version of the guard accepted any `--to run:<id>`, so a bound worker that learned another Run's id could message that Run's mailbox. The hook has no trusted source for the worker's own Run id, so the guard now refuses every `--to` and relies on Orca's default. The remaining risk is fact 3 below: if the default does not reach the coordinator for some verb, that verb is blocked for a bound worker (it fails closed).
 
 ## 6. Facts to measure before Task 14 chooses
 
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
