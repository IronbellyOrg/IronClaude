046f1ea6eec0ccef069b4a5e0c1e443c56101208
Review one task for spec compliance.

Task brief: 
## Task 5: Record that the sender, the rule exception and the supervised live run are not built

Depends on: Task 4

Covers: REQ-1264002, REQ-1264004, REQ-1264007

This plan delivers none of these three criteria; this task only records that, so that nothing reads as delivered. Write `./artifacts/t5-not-built.md` with one short paragraph for each: pressing Escape and sending a resume prompt with a limit per incident; the narrow exception in the worker contract with its regression test; the supervised live run and the owner's go for switching a sender on. Each paragraph says in its own words what the criterion asks, that nothing of it was built, and the reason: the three owner questions named in the Constraints are unanswered, and the coordinator's order quoted there forbids a sender and a rule change until they are answered. Add what Task 1 found that a later sender plan needs, copied from `./artifacts/t1-escape-reaction.md` with its file references: what one Escape did to the session stuck on a never-answered request, that it wrote no log record, what the input box held afterwards, and what happened to the resume prompt typed after it. This task changes no file outside `./artifacts/`.

Acceptance criteria:
- `./artifacts/t5-not-built.md` holds the three paragraphs, each with the words `not built` and the reason, and the Escape facts with the capture file each one was read from.
- The file states that the pull request for this plan refers to the issue and does not close it, because these three criteria are open.
- `git status --short` after this task shows no change outside this package's `./artifacts/` folder that this task made.
(AC ids: T5.AC1..ACn, one per bullet under Acceptance criteria, in order.)
Global constraints: 
## Constraints

- This plan replaces the plan of package `TASK-WF-issueSummary-20261225-040844`. The section "Hang test of 2026-12-25 and the Decide answer" in `./source.md` says why: Claude Code 2.1.358 writes no retry record for the reproduced hangs, so detection counts `api-request` records instead.
- Detection and reporting only. No task presses Escape, types into a terminal, starts a Claude Code process, adds an engine job, or changes a line of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or `src/superclaude/commands/coordinator.md`. The three owner questions (may a program press Escape in a busy session; are sessions a person started acted on or only reported; who sends) stay open and gate nothing in this plan. The coordinator wrote on 2026-12-25 (message msg_e312fe604157): "Build no sender and change no rule until his answers arrive, which I send you word for word."
- Detection is read-only and lives in the existing sweep job. It adds no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs are untrusted. Detection reads only these fixed fields of a record: `type`, `timestamp`, `sessionId`, `isSidechain`, and `message.model` of an assistant record. No message text, error text or request content is read or stored.
- Words used below. A request record is a log record whose `type` is `api-request` and whose `timestamp` parses. A record ends a run when its `type` is `assistant` or `user`, whatever it holds (a real answer, the error notice Claude Code writes as an assistant record with model `<synthetic>`, a tool result, an interrupt notice, a typed nudge); in a session log a record with `isSidechain` true ends nothing, in a helper log every such record counts. The current run of a log is the request records after the newest record that ends a run, cut again at every gap longer than `REQUEST_GAP_MAX_S` (420 seconds): a request record that follows the one before it by more than that starts the run anew with itself as the first record. A reply is an assistant record whose `message.model` is not `<synthetic>`.
- The numbers come from measurements: attempts of a never-answered request are 305 to 341 seconds apart; a read-only recount that reads whole lines (`.dev/reflect/pre-issue1264-20261225063817/artifacts/f3-recount.txt`) gave 9 marks and 0 false marks under the rule below (M-01). Task 1 reruns the count, and its outputs are the figures of record (M-01).
- A mark is a request to look, never proof that a session needs help: 4 of the 9 marked loops got a real reply by themselves after 15 to 24 minutes.
- `.dev/tasks/` is always staged. The tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.
Start sha: 046f1ea6eec0ccef069b4a5e0c1e443c56101208
Diff against the start snapshot: 
git diff 046f1ea6eec0ccef069b4a5e0c1e443c56101208 <snapshot of the working tree, untracked files included> -- <the files this task touched>. Files are under /home/coder/workspaces/worktrees/IronClaude/issue-1264/ ; read the current files at their absolute paths.

diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md
new file mode 100644
index 000000000..87929c0d7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md
@@ -0,0 +1,83 @@
+# What this plan did not build
+
+This plan delivers detection and reporting only. Three acceptance criteria of issue 1264 are open
+after it. The reason is the same for all three: the three owner questions named in the plan's
+Constraints are unanswered (may a program press Escape in a busy session; are sessions a person
+started acted on or only reported; who sends), and the coordinator wrote on 2026-12-25 (message
+msg_e312fe604157, quoted in the Constraints): "Build no sender and change no rule until his
+answers arrive, which I send you word for word."
+
+The pull request for this plan therefore refers to the issue and does not close it, because
+these three criteria are open.
+
+## The three criteria
+
+**Pressing Escape and sending a resume prompt, with a limit per incident (REQ-1264002).** The
+criterion asks that a confirmed hung session gets Escape once or twice and then a resume prompt,
+that the result and the evidence are recorded, and that there is a limit per incident with a
+report when the limit is reached. This is not built: this plan adds no program that answers a mark
+by sending Escape or a resume prompt to the marked session, and no limit per incident for such
+attempts. This does not mean that nothing is sent. A confirmed mark can make the existing change
+watcher send its wake message to the Run's coordinator
+(`src/superclaude/cli/coord_watch/send.py` lines 3 and 4). The hang test program carried over by
+Task 1 sends Escape and types a resume prompt into the throwaway session it starts itself
+(`tests/skills/api_retry_hang_harness.py` lines 645 and 677). Reason: the
+three owner questions are unanswered and the coordinator's order above forbids a sender until
+they are answered.
+
+**The narrow exception in the worker contract, with its regression test (REQ-1264004).** The
+criterion asks that the worker contract defines a narrow exception for a session that is busy in
+a retry, keeps the separate rule for a session at an idle prompt, and that a contract test and
+detector tests show both cases. This is not built: this plan does not edit
+`src/superclaude/core/WORKER-CONTRACT.md`,
+`src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or
+`src/superclaude/commands/coordinator.md`, and it adds no regression test for such an exception.
+The detector tests it does add (`tests/sweep/test_api_retry.py`) check when a session is marked,
+not when something may be typed into it. Reason:
+the three owner questions are unanswered and the coordinator's order above forbids a rule change
+until they are answered.
+
+**The supervised live run and the owner's go for switching a sender on (REQ-1264007).** The
+criterion asks for one supervised live run on a real hang that shows Escape and the resume prompt
+bring a session back to accepting instructions, and says that switching the sender on needs the
+owner's go in chat. This is not built: this plan adds no sender of Escape and resume prompts, so
+there is none to switch on and the owner's go for it is still open. This plan also made no
+supervised live run on a real hang. The captures carried over by Task 1 come from a Claude Code
+session run against a scripted stand-in gateway
+(`tests/skills/fixtures/api_retry_hang/PROVENANCE.md` line 9), so they are not that run. Reason: the three owner questions are unanswered and the coordinator's order above
+forbids a sender until they are answered.
+
+## What Task 1 found that a later sender plan needs
+
+Copied from `./artifacts/t1-escape-reaction.md`, section "Scenario `silent` (every request is
+accepted and never answered)". Capture files named without a folder are in
+`tests/skills/fixtures/api_retry_hang/`. The captures are from the second run of the hang test
+program on 2026-12-25 with Claude Code 2.1.358.
+
+- **What one Escape did to the session stuck on a never-answered request.** It returned the
+  session to a prompt. Two Escapes were sent, at 06:21:40.850 and 06:21:46.057
+  (`silent-result.json` lines 126 to 141), because the test program of that run waited for a log
+  record and Escape writes none (`PROVENANCE.md` line 17). The first alone ended the busy state:
+  the redraw after it no longer offers `esc to interrupt` (`silent-3-after-escape.pty` line 29),
+  and the hint `esc again to clear` comes only after that (line 30), as the answer to the second
+  Escape. The terminal bytes stopped changing 0.2 seconds after the first Escape
+  (`silent-result.json` line 130).
+- **It wrote no log record.** The log gained no record after the Escapes
+  (`silent-result.json` lines 131 and 138): `silent-after-escape.jsonl`, saved before the resume
+  prompt was typed, is byte-identical to `silent-session.jsonl` (`PROVENANCE.md` line 20). So the
+  log saved at that point holds no sign of the Escapes.
+- **What the input box held afterwards.** The prompt was not empty: the text of the original
+  request, `Reply with the single word OK.`, was back in the input box
+  (`silent-3-after-escape.pty` lines 29 to 31).
+- **What happened to the resume prompt typed after it.** It was answered
+  (`silent-result.json` line 142), but it was added to the request text that Escape had put back:
+  the `user` record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model
+  request was stuck in a retry and was interrupted. Continue the task you were doing.`
+  (`silent-final.jsonl` line 21), and the `assistant` record with model `claude-opus-5-6` follows
+  at 06:21:53.103 (line 28). So in this run the old request text was sent again in front of the
+  resume prompt. These captures do not show whether clearing the input box first avoids
+  that.
+
+Limits of these facts: one run, one client version, a scripted gateway. In the `error` scenario
+the session was already at a prompt when Escape was sent (`error-3-after-escape.pty` lines 40 to
+42), so that scenario shows nothing about Escape in a busy session.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:40:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes one text file under the package artifacts folder and no symbol; no dependents
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md
index c3a08204c..87929c0d7 100644
--- a/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md
+++ b/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md
@@ -15,29 +15,36 @@ these three criteria are open.
 **Pressing Escape and sending a resume prompt, with a limit per incident (REQ-1264002).** The
 criterion asks that a confirmed hung session gets Escape once or twice and then a resume prompt,
 that the result and the evidence are recorded, and that there is a limit per incident with a
-report when the limit is reached. This is not built: the sweep and change watcher code of this plan presses no key,
-types into no terminal and sends nothing to a session, and there is no incident counter. The only
-code in this pull request that sends Escape and types a resume prompt is the hang test program of
-Task 1 (`tests/skills/api_retry_hang_harness.py`), which does so into a throwaway session it
-starts itself against its scripted gateway, never into a working session. Reason: the
+report when the limit is reached. This is not built: this plan adds no program that answers a mark
+by sending Escape or a resume prompt to the marked session, and no limit per incident for such
+attempts. This does not mean that nothing is sent. A confirmed mark can make the existing change
+watcher send its wake message to the Run's coordinator
+(`src/superclaude/cli/coord_watch/send.py` lines 3 and 4). The hang test program carried over by
+Task 1 sends Escape and types a resume prompt into the throwaway session it starts itself
+(`tests/skills/api_retry_hang_harness.py` lines 645 and 677). Reason: the
 three owner questions are unanswered and the coordinator's order above forbids a sender until
 they are answered.
 
 **The narrow exception in the worker contract, with its regression test (REQ-1264004).** The
 criterion asks that the worker contract defines a narrow exception for a session that is busy in
 a retry, keeps the separate rule for a session at an idle prompt, and that a contract test and
-detector tests show both cases. This is not built: `src/superclaude/core/WORKER-CONTRACT.md`,
-`src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and
-`src/superclaude/commands/coordinator.md` are unchanged, and no contract test was added. Reason:
+detector tests show both cases. This is not built: this plan does not edit
+`src/superclaude/core/WORKER-CONTRACT.md`,
+`src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or
+`src/superclaude/commands/coordinator.md`, and it adds no regression test for such an exception.
+The detector tests it does add (`tests/sweep/test_api_retry.py`) check when a session is marked,
+not when something may be typed into it. Reason:
 the three owner questions are unanswered and the coordinator's order above forbids a rule change
 until they are answered.
 
 **The supervised live run and the owner's go for switching a sender on (REQ-1264007).** The
 criterion asks for one supervised live run on a real hang that shows Escape and the resume prompt
 bring a session back to accepting instructions, and says that switching the sender on needs the
-owner's go in chat. This is not built: there is no sender to run or to switch on, and no live run
-on a real hang took place. The hang test of Task 1 ran against a scripted stand-in gateway, not a
-real hang. Reason: the three owner questions are unanswered and the coordinator's order above
+owner's go in chat. This is not built: this plan adds no sender of Escape and resume prompts, so
+there is none to switch on and the owner's go for it is still open. This plan also made no
+supervised live run on a real hang. The captures carried over by Task 1 come from a Claude Code
+session run against a scripted stand-in gateway
+(`tests/skills/fixtures/api_retry_hang/PROVENANCE.md` line 9), so they are not that run. Reason: the three owner questions are unanswered and the coordinator's order above
 forbids a sender until they are answered.
 
 ## What Task 1 found that a later sender plan needs
@@ -55,9 +62,10 @@ program on 2026-12-25 with Claude Code 2.1.358.
   and the hint `esc again to clear` comes only after that (line 30), as the answer to the second
   Escape. The terminal bytes stopped changing 0.2 seconds after the first Escape
   (`silent-result.json` line 130).
-- **It wrote no log record.** The log gained no record kind after the Escapes
-  (`silent-result.json` lines 131 and 138), and `silent-after-escape.jsonl` is byte-identical to
-  `silent-session.jsonl`. In this run the session log therefore gave no sign of the Escape.
+- **It wrote no log record.** The log gained no record after the Escapes
+  (`silent-result.json` lines 131 and 138): `silent-after-escape.jsonl`, saved before the resume
+  prompt was typed, is byte-identical to `silent-session.jsonl` (`PROVENANCE.md` line 20). So the
+  log saved at that point holds no sign of the Escapes.
 - **What the input box held afterwards.** The prompt was not empty: the text of the original
   request, `Reply with the single word OK.`, was back in the input box
   (`silent-3-after-escape.pty` lines 29 to 31).
@@ -67,7 +75,8 @@ program on 2026-12-25 with Claude Code 2.1.358.
   request was stuck in a retry and was interrupted. Continue the task you were doing.`
   (`silent-final.jsonl` line 21), and the `assistant` record with model `claude-opus-5-6` follows
   at 06:21:53.103 (line 28). So in this run the old request text was sent again in front of the
-  resume prompt. Whether clearing the input box first avoids that was not tested.
+  resume prompt. These captures do not show whether clearing the input box first avoids
+  that.
 
 Limits of these facts: one run, one client version, a scripted gateway. In the `error` scenario
 the session was already at a prompt when Escape was sent (`error-3-after-escape.pty` lines 40 to
Earlier blocking findings of this start (empty on the first review): 
F2.1 sev=blocking trigger=B2 ac=T5.AC1 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md:18 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1264/src/superclaude/cli/coord_watch/send.py:3 chk=n,y,n,n family=overstated-absence fix=say "presses no key, types into no terminal and sends nothing to the stuck session; the change watcher only sends its wake message to the coordinator" first=A1 origin=late: The file says the sweep and change watcher code of this plan "sends nothing to a session". The change watcher sends a [SWEEP-CHANGE] event to the Run's coordinator, which is a session, with `orca orchestration send` (send.py lines 3-4 and 43-61). This plan's goal says "the coordinator is woken for the mark" (plan line 15).
F1.1 sev=blocking trigger=B2 ac=T5.AC1 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t5-not-built.md:18 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/skills/api_retry_hang_harness.py:645 chk=n,y,n,n family=overstated-absence fix=say "the sweep and watcher code of this plan presses no key, types into no terminal and sends nothing; only the Task 1 hang test program does, into a throwaway session it starts itself" first=A1 origin=new: The file says "no code in this plan presses a key, types into a terminal or sends anything to a session". That is false. The hang test program, carried over by Task 1 of this plan, sends Escape (line 645 of that program) and types the resume prompt into its session (line 677). The same file reports those keys at P:48-53.
Saved-probe re-check hit locations (may be empty): 
overstated-absence: t5-not-built.md:6:started acted on or only reported; who sends), and the coordinator wrote on 2026-12-25 (message
overstated-absence: t5-not-built.md:7:msg_e312fe604157, quoted in the Constraints): "Build no sender and change no rule until his
overstated-absence: t5-not-built.md:23:Task 1 sends Escape and types a resume prompt into the throwaway session it starts itself
overstated-absence: t5-not-built.md:25:three owner questions are unanswered and the coordinator's order above forbids a sender until
overstated-absence: t5-not-built.md:40:**The supervised live run and the owner's go for switching a sender on (REQ-1264007).** The
overstated-absence: t5-not-built.md:42:bring a session back to accepting instructions, and says that switching the sender on needs the
overstated-absence: t5-not-built.md:43:owner's go in chat. This is not built: this plan adds no sender of Escape and resume prompts, so
overstated-absence: t5-not-built.md:48:forbids a sender until they are answered.
overstated-absence: t5-not-built.md:50:## What Task 1 found that a later sender plan needs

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
