141459f52d3b92dc4769801978f135822b9bb124
Review one task for spec compliance.

Task brief: ## Task 11: Record that the seven-day review itself is deferred until the first live enable

Depends on: Task 10

Coordinator instruction for this task: the seven-day review itself (run the four numbers after seven days live, record them, take the owner's decision) is not done by this plan and waits for the first live enable, because U5, U9 and U11 are not run yet in `docs/designs/issue-watcher-live-test.md`. Change `docs/designs/issue-watcher-setup.md` and `docs/designs/issue-watcher.md`: in the FU-10 row of each follow-up table (setup line 888 on the pre-change file, design line 892) say `DEFERRED` with that reason, and in the setup runbook add, right after the "Seven-day review (FU-10)" procedure of Task 10, a short "Deferred" paragraph that names the live-test record as the place where the first live enable date will be written, and lists the three steps to take once seven days have passed from that date: run `superclaude issue-watch slo`, record the printed block as an issue comment or ledger line, and take the keep-or-switch-off decision from the owner in chat. The task writes no enable date and edits no live-test record.

Acceptance criteria (ids added):
T11.AC1: The FU-10 row of `docs/designs/issue-watcher-setup.md` and the FU-10 row of `docs/designs/issue-watcher.md` each contain the word `DEFERRED`, the reason that the review waits for the first live enable, and the names U5, U9 and U11.
T11.AC2: The "Deferred" paragraph in `docs/designs/issue-watcher-setup.md` names `docs/designs/issue-watcher-live-test.md` as the place where the first live enable date will appear and lists the three steps above.
T11.AC3: No file states an enable date or says that the review ran, and `docs/designs/issue-watcher-live-test.md` is unchanged by this task.
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: 141459f52d3b92dc4769801978f135822b9bb124
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index d3ce03d6f..7d16f1f18 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -627,6 +627,12 @@ Wait until the watcher has been live for seven days. Then:
 
 Who posts the numbers and the first live enable date are open owner decisions, and this runbook fixes neither. The live-test record `docs/designs/issue-watcher-live-test.md` is where the enable date will be known, once its steps U5, U9 and U11, which have not been run, have run.
 
+**Deferred.** The seven-day review itself is not done yet: it waits for the first live enable. The first live enable date will be written in `docs/designs/issue-watcher-live-test.md`; this runbook states none. When seven days have passed from that date, take these three steps:
+
+- Run `superclaude issue-watch slo` and check that `evidence` is `complete`.
+- Record the printed block as an issue comment or a ledger line.
+- Take the keep-or-switch-off decision from the owner, in chat.
+
 ## 11. Recovery
 
 Recover only with the commands below. Never edit `dispatch.json`, `lock` or `audit.jsonl` by hand. `reset` takes the same lock as `once`; if it exits 75, wait a moment and run it again. Each `reset` outcome writes one audit line, a `decision` or `warning` line and never a `cycle` line.
@@ -905,7 +911,7 @@ None of these is built by this work.
 | FU-7 | Track the nine revisit conditions of section 15.2 | Ongoing |
 | FU-8 | Automatic retry with `--retry-launch`: built as W11 (issue 819) behind the gate `AUTO_RETRY_ALLOWED`, which is False; the live test (steps U1 to U12) is still open, so the watcher does not replay yet (section 11.4) | After FU-1 confirms the retry command and a reviewed commit opens the gate |
 | FU-9 | The role check itself is built (issue 753, section 3). What is left: confirm that the token every watcher host uses can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential on 2026-12-03; section 3.6) | Before `approver_roles` is set to `"on"` on a host (`check-config --roles` reads `readable`) |
-| FU-10 | SLO review with `superclaude issue-watch slo` (sections 10.5 and 10.6) | After 7 days live |
+| FU-10 | DEFERRED: the seven-day review itself waits for the first live enable (steps U5, U9 and U11 of `issue-watcher-live-test.md` are not run yet). SLO review with `superclaude issue-watch slo` (sections 10.5 and 10.6) | After 7 days live |
 | FU-11 | A size bound or pruning rule for finished entries, which are never removed and grow by about 2,200 a year at the day cap | When the store is above 1 MiB |
 | FU-12 | Replace the network-filesystem deny-list for `state_dir` with an allow-list of local filesystem types | When per-host facts are gathered |
 
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index afac0e482..5cbc34852 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -897,7 +897,7 @@ The implementer records each UNVERIFIED answer in the matching `_assumed_shape`
 | FU-7 | Revisit D1 and D2 (D2 was revised twice: 2026-11-14 claim at its default level, then 2026-11-17 claim-only again, with a coordinator handoff) | spec section 2 conditions |
 | FU-8 | Automatic `--retry-launch`: built as W11 (issue 819, T-14 and T-15), behind `launch.AUTO_RETRY_ALLOWED`, which is False; the live test steps U1 to U12 have not been run | C20 argv confirmed in FU-1; the gate opens only by a reviewed commit after the live test |
 | FU-9 | The role check is built (issue 753; T14). What is left: confirm that the token of every watcher host can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential, on 2026-12-03; `docs/designs/issue-watcher-setup.md` section 3.6) | before `approver_roles` is set to `"on"` on a host |
-| FU-10 | SLO review with the `issue-watch slo` verb (reader built, issue 820). Open owner decisions: who posts the numbers; where the reader lives (the verb is the plan's default, a `status` field is the other option); the first live enable date | after 7 days live |
+| FU-10 | DEFERRED: the seven-day review itself waits for the first live enable (steps U5, U9 and U11 of `issue-watcher-live-test.md` are not run yet). SLO review with the `issue-watch slo` verb (reader built, issue 820). Open owner decisions: who posts the numbers; where the reader lives (the verb is the plan's default, a `status` field is the other option); the first live enable date | after 7 days live |
 | FU-11 | Tombstone bound for `entries` | store above 1 MiB |
 | FU-12 | Local-filesystem allow-list for `state_dir` | per-host facts gathered |
 


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes two documents (docs/designs/issue-watcher.md, docs/designs/issue-watcher-setup.md). No code symbol changed. docs/designs/issue-watcher-live-test.md is untouched (git diff --name-only on it prints nothing). The command named in the new paragraph, `superclaude issue-watch slo`, exists (src/superclaude/cli/issue_watch/cli.py:256); the live-test record lists U5, U9 and U11 as NOT RUN (docs/designs/issue-watcher-live-test.md:112-114).
The FU-10 row of each document also carries wording from earlier plan tasks (Task 9 and Task 10): the open owner decisions and the verb name. This task adds only the DEFERRED wording and the paragraph after section 10.6 of the runbook.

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
