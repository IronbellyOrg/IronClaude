26741de52c61f2ffa08eb2ca932d4341baa63360
Review one task for spec compliance.

Task brief: Task 1 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-823/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/TASK-WF-issueSummary-20261203-234545.md (lines 30 to 40; read them there). Task 1: "Record the owner decisions, the issue 774 split and the design-amendment gate". Body: Create `./artifacts/decisions.md` (that is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md`) with one entry each for decision 1, decision 2 and decision 3 of issue 823: the owner's own words, the date, and where they were given (chat, dashboard or coordinator relay), or the plain line "not answered". Add one machine line `decision-2-option: a`, `decision-2-option: b` or `decision-2-option: unanswered`. Add an entry for issue 774 from `gh issue view 774 --repo IronbellyOrg/IronClaude` (read only): whether it still claims the section 14.1 and 17 lines of the runbook. Add an entry for the design-amendment gate of SPEC.md line 569: the owner's answer on whether it still binds and whether the amendment merged, or "not answered". Never post a comment on, label or change any issue. Stop rules: if decision 1 names a file other than `docs/designs/issue-watcher-setup.md`, record it and end blocked, naming the file; if the machine line is `unanswered`, end blocked naming decision 2; if issue 774 still claims the 14.1 or 17 lines, end blocked naming issue 774; if the design-amendment gate entry is "not answered", or the owner answered that the gate binds and the amendment has not merged, end blocked naming the gate. Only the owner's words that the gate no longer binds, or that the amendment merged, clear it. Decision 3 does not block: it is recorded.
AC ids, in source order:
- T1.AC1: `./artifacts/decisions.md` exists with entries for decisions 1 to 3, issue 774 and the design-amendment gate, each with the owner's words and a date or the line "not answered".
- T1.AC2: The file holds exactly one `decision-2-option:` line whose value is `a`, `b` or `unanswered`, so Tasks 2, 3 and 5 can read it mechanically; the owner's quote stays in the entry above it.
- T1.AC3: Each stop rule above ends the run blocked and names the item; no runbook file is edited by this task.
- T1.AC4: No issue, label or Project field was changed.
Facts for the reviewer: the answers for decisions 1, 2 and the gate were relayed to the session by the coordinator in chat on 2026-12-04 (the session's earlier turns; decision 1: runbook is `docs/designs/issue-watcher-setup.md` only; decision 2: "option A, keep automatic switch-on; the live-test record stays an owner check"; gate: "No longer binds"). Decision 3 was relayed in the `/sc:implement` invocation text: "Decision 3, recorded by the coordinator under the owner's standing rule that the coordinator decides small low-risk items (2026-12-04): drop the name 'PR E'; call this work 'the issue 823 runbook rewrite'." Issue 774 can be re-read with `gh issue view 774 --repo IronbellyOrg/IronClaude` (you have no shell; judge the quotes in the entry for internal consistency and plausibility only, and mark a claim you cannot verify as an `ac-outcome-missing` only if an AC needs evidence you cannot check).
Global constraints: the plan's `## Constraints` section, lines 17 to 26 of the plan file named above (read them there; a quote you cite as a breach must be byte-present in that section or in the task text above).
Start sha: 26741de52c61f2ffa08eb2ca932d4341baa63360
Diff against the start snapshot: Touched file of this task: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md` (it existed at the start snapshot with decisions 1, 2 and the gate recorded; the task completed it). Read its current full contents from disk. The diff, verbatim from `git diff 26741de52c61f2ffa08eb2ca932d4341baa63360 -- <that path>`:
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md
index e39f2d493..4e3d7beb8 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/decisions.md
@@ -1,11 +1,13 @@
-# Owner decisions for issue 823 (partial record, not yet Task 1's final file)
+# Owner decisions for issue 823 (Task 1 record)
 
-Recorded 2026-12-04 from the coordinator's relay of the owner's answers (channel: coordinator relay). Task 1 of the plan re-reads this file and completes it; nothing here was invented.
+Recorded 2026-12-04. Each answer below was relayed by the coordinator into this session (channel: coordinator relay, in chat). Nothing here was invented. Task 1 of the plan read this file and completed it on 2026-12-04.
 
 ## Decision 1: which file is "the issue 442 runbook"
 
 Owner's answer (relayed 2026-12-04, coordinator relay): the runbook is `docs/designs/issue-watcher-setup.md` only. Confirmed: issue 442 is a closed test-gap issue about launch-level guard observations, and no other runbook file exists in `docs/designs` on `integration`.
 
+Result: names the file this plan already edits, so the first stop rule does not fire.
+
 ## Decision 2: how the section 14.1 versus 17 contradiction is settled
 
 Owner's answer (relayed 2026-12-04, coordinator relay): option A, keep automatic switch-on; the live-test record stays an owner check.
@@ -14,12 +16,31 @@ decision-2-option: a
 
 ## Decision 3: whether the plan keeps the name "PR E"
 
-not answered (still with the owner as of 2026-12-04).
+Not the owner's own words: the coordinator decided it, under the owner's standing rule that the coordinator decides small low-risk items (relayed 2026-12-04, coordinator relay, in the `/sc:implement` invocation): "drop the name 'PR E'; call this work 'the issue 823 runbook rewrite'."
+
+Result: Task 9 uses the name "the issue 823 runbook rewrite" for the live-test record line, which fits the form "Runbook rewrite for issue 823: pull request <number>". Decision 3 never blocks.
 
 ## Issue 774 split
 
-not yet recorded: Task 1 reads issue 774 (read only) when the implementation starts.
+Read on 2026-12-04 with `gh issue view 774 --repo IronbellyOrg/IronClaude` (read only). State: OPEN, last updated 2026-12-03T13:40:50Z. Title: "[FEATURE] Docs refresh for the issue watcher and coordinator: stale statements and one contradiction in the worker contract".
+
+Does it still claim the section 14.1 and 17 lines of `docs/designs/issue-watcher-setup.md`? No. It names the contradiction in its item A.6 but defers the rewrite to this work. Quotes from its body:
+- Out of Scope: "The runbook rewrite after the live test, already planned in #717, item W15. The overlap is the contradiction between sections 14.1 and 17 of `docs/designs/issue-watcher-setup.md`. We suggest W15 owns that rewrite and this issue owns the other lines."
+- Acceptance criterion: "The setup-guide contradiction is linked to #717, item W15, without taking over its runbook rewrite."
+- Components Affected: "`docs/designs/issue-watcher-setup.md`: overlap reference for #717 W15, not a runbook rewrite here."
+
+So this plan owns the section 14.1 and 17 lines. No open pull request touches `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-live-test.md` or `docs/designs/issue-watcher.md` (checked 2026-12-04 across all open pull requests).
+
+Note for Task 7 (a possible overlap, not a claim): issue 774 plans text changes to `docs/designs/issue-watcher.md` (line 3 status header, line 15 cadence), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (lines 13 and 23) and `docs/designs/issue-watcher-status-pipelines.md`. Task 7 edits citations in some of the same files. The line sets differ except line 3 of `docs/designs/issue-watcher.md`, so whichever lands second may need a merge.
 
 ## Design-amendment gate (SPEC.md line 569)
 
 Owner's answer (relayed 2026-12-04, coordinator relay): "No longer binds". Context given to the owner before the answer: the amendment is the one to `docs/designs/orchestrator.md` (SPEC.md lines 325, 389, 569); pull request 700 (merged 2026-11-20) deleted that file, and no amendment pull request exists on `IronbellyOrg/IronClaude`. The gate is cleared by the owner's words, not by a merged amendment.
+
+## Stop-rule check (Task 1)
+
+- Decision 1 names `docs/designs/issue-watcher-setup.md`: no stop.
+- The machine line is `a`, not unanswered: no stop.
+- Issue 774 does not claim the 14.1 or 17 lines: no stop.
+- The design-amendment gate is answered "No longer binds": no stop.
+- Decision 3 is recorded and never blocks.
+A "Stop-rule check (Task 1)" section listing the four stop rules and that none fired.
(The full text of every added line is in the file on disk; read the file, not this summary.)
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
