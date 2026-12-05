269575c71f70440596b271b8ac467d9306cf7003
Review one task for spec compliance.

Task brief: ## Task 5: Record the settlement step in the closeout route design

Depends on: Task 1, Task 3

Edit `docs/designs/issue-closeout-coordinator-route.md`. After its Grounding line (line 5) add one paragraph: "Update 2026-12-04: D1 to D4 are implemented (pull requests #1012, #1125 and #1149); the settlement step is added as section 9." Add **section 9, Terminal settlement (issue 771, remaining work)** at the end: a digest of the decisions of the source (one coordinator-side sub-bullet pair, marks and codes, the standing order of 2026-12-04 with its three conditions, the reread-release-readback steps, accounting), the split with issue 1209 (closeout side owned by 1209, coordinator side by 771), the unverified Orca syntax, and a note for the owner of the coordinator wave of issue 716 that `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md` must carry the settlement step when its body is written. Do not touch line 3 (a test requires "except row F12" and the commit there) or the `| F12 |` row, and do not edit `refs/closeout.md`.

Acceptance criteria:
- `docs/designs/issue-closeout-coordinator-route.md` contains a section headed "Terminal settlement" numbered 9, and line 3 and the `| F12 |` row are byte-for-byte unchanged (`git diff` shows no change on them).
- The existing test that pins the design document (`tests/skills/test_worker_contract.py` lines 4666 to 4679) and `tests/skills/test_coordinator_protocol.py` pass.

AC ids in source order: T5.AC1, T5.AC2
Global constraints: ## Constraints

- Owner decision of 2026-12-04 (section 0 of the source wins over every later section, and "Revision 1" at the end of the source adds the corrections of the failed first review): a standing order, no separate yes per terminal. Release happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. Every other closeout result keeps the terminal. The coordinator tells the owner afterwards in one line per pull request.
- The owner's word was "closes". The plan reads it as Orca's release operation (reread, release once, readback), never the terminal close command. No task may add the close command, stop or abandon. If the owner meant the close command, this plan must be revised before it is run.
- Issue 1209 (the closeout command itself closes the terminal) owns the closeout side. This plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`. This plan owns only the coordinator side: the two new sub-bullets, the line 446 clauses, the Never entry, the O9 order, the tests and the design document.
- Only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/designs/issue-closeout-coordinator-route.md` are edited, plus evidence files under `./artifacts/`. Nothing under `.claude/` is touched; `core/` is not synced there.
- Each new contract sub-bullet is one line, indented two spaces, because `_post_merge_block()` in `tests/skills/test_worker_contract.py` ends the block at the next line that starts with `- **` at column 0. The block must not contain the text "terminal send", and `continue.md` must keep occurring exactly once.
- Installed Orca release syntax is not verified. The contract names the operation by role and tells the coordinator to read the installed help; no task writes an Orca command line into the contract or a test.
- Commands use UV: `uv run pytest ...`, `make lint`, `make verify-sync`.
Start sha: 269575c71f70440596b271b8ac467d9306cf7003
Diff against the start snapshot: diff --git a/docs/designs/issue-closeout-coordinator-route.md b/docs/designs/issue-closeout-coordinator-route.md
index 3fbfbc92a..d5356759b 100644
--- a/docs/designs/issue-closeout-coordinator-route.md
+++ b/docs/designs/issue-closeout-coordinator-route.md
@@ -4,6 +4,8 @@ Status: design, revised 2026-12-01 after the owner's three answers and all four
 
 Grounding: `index_state: fresh` (`codegraph_status` only, checked 2026-12-01T05:27:22Z, with a note that 173167 references are unresolved from an interrupted index run); no lookup tool was used, so every claim below rests on Grep/Read of the files named. Not run: tests, closeout, cleanup, any GitHub write.
 
+Update 2026-12-04: D1 to D4 are implemented (pull requests #1012, #1125 and #1149); the settlement step is added as section 9.
+
 ## 1. The gap in one paragraph
 
 After a person merges an issue's pull request, nothing tells the coordinator what to do. `/sc:closeout` and `/sc:worktrees` exist but appear in `src/superclaude/core/WORKER-CONTRACT.md` only in the never-as-worker list (line 23). The Issue pipeline duties (lines 310-327) end at `complete` (line 321) and the stage and continuation rules; none reads a merge or a closeout result. The result of a not-done closeout (`issue.handback: remaining`, `refs/result.md`) has no named reader. The human route (`src/superclaude/core/HOW-WE-WORK.md:365`) is: lessons comment, `/sc:closeout`, unpin, then a person runs `/sc:worktrees archive`, `retire`, `--apply`.
@@ -128,3 +130,16 @@ Open items (my readings and gaps, not approvals):
 4. D3 plan boundary: answered "no" in chat 2026-12-01 to "should the plan go through the normal plan approval before `/sc:implement`?". Recorded: answer 2 is the approval, no separate plan approval, narrow exception as D3 states.
 5. Ruling after the review of the plan, 2026-12-01 13:37 (owner, chat: "Owner said yes: amend the design as you recommended. Key the notice on the saved pull request number with a once-only mark, add a wake-time re-check for the cleanup question after a person unpins the worktree, let the notice wait for amendment A5, and fix the three plan defects in the same pass."). Recorded in D1 step 1 (saved number, once-only "notice sent" mark, checks read, F12 and the wait for A5), D4 step 1 (the "cleanup pending" mark and the wake-time re-check) and section 5 items 1a, 2, 3a and 4 (the three plan defects: the pinned-worktree mutation, the dropped "reports the difference" duty, and the missing Lessons, order and notice pins).
 6. The wait for amendment A5 ended on 2026-12-03: the owner approved A5 in chat, recorded on issue 771 (comment 7372570791). The 2026-12-01 ruling quoted above is unchanged.
+
+## 9. Terminal settlement (issue 771, remaining work)
+
+Added after the owner's decision of 2026-12-04 (in chat to the coordinator): a standing order, no separate yes per terminal. After a closeout whose issue item is done, with a merged pull request and no hand-back pending, the coordinator releases the finished worker's terminal itself and tells the owner afterwards; every other result keeps the terminal. The owner's word was "closes"; it is read as Orca's release operation (reread, release once, readback), never the terminal close command. If the owner meant the close command, this section and the contract text must be revised first.
+
+- **Where it lives.** Two sub-bullets of the Post-merge finish duty in `src/superclaude/core/WORKER-CONTRACT.md` (Terminal settlement and Terminal accounting), the exception clause in the duty's opening sentence, one entry in its Never list and standing order O9. The rule tests are in `tests/skills/test_worker_contract.py`.
+- **The standing order and its three conditions.** Release happens only at a wake where all three hold: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. The coordinator tells the owner afterwards in one line per pull request.
+- **Marks and codes.** Three marks in the run note, each with the pull request number and the Dispatch id, one per Dispatch at a time: `terminal-pending` (states `waiting` and `waiting-on-person`), `terminal-released` and `terminal-retained`. A retained mark carries exactly one of six codes: `person-declined`, `person-kept`, `handback-open`, `not-releasable`, `release-failed`, `identity-uncertain`. The person's own message can reopen a kept mark and order one release.
+- **Steps.** At a wake the coordinator reads the bound Run's worker list once to the last page, treats a row as releasable only when its Run, Dispatch, terminal state and next action fit and nothing else holds the terminal handle, reads the list again, runs the release once per Dispatch, and reads the list again. Only a row showing `released` writes `terminal-released`. A failed release is reported once and never retried in a loop. The step runs before and independent of the cleanup question.
+- **Accounting.** One run-note line per wake counts released, retained per code, waiting and unexplained rows. The owner is told only when unexplained is not zero. Other reclaimable rows of the Run are counted on a second line and never touched.
+- **Split with issue 1209.** Issue 1209 (the closeout command itself closes the terminal) owns the closeout side: `src/superclaude/commands/closeout.md` and the closeout skill. Issue 771 owns the coordinator side only. This change edits neither closeout file. If 1209 lands first, the coordinator reads the terminal outcome in the closeout result first and releases only what the closeout did not.
+- **Not verified.** The installed Orca release syntax and the live worker-list row fields were not read. The contract names the operation by role and tells the coordinator to read the installed help. No live release was run.
+- **Note for the owner of the coordinator wave of issue 716.** `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md` must carry the settlement step when its body is written.


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:59Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task changes no code symbol (markdown, test tables or a design document); Q2b ran on the Grep/Read floor and lists none.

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
