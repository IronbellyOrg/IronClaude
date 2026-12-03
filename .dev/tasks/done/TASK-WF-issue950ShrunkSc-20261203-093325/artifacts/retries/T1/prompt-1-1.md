2e2dfef60c6a5fe5252a9d67d51ca1cc5ae7a4cc
Review one task for spec compliance.

Task brief: ## Task 1: Add the one-minute screen-check step to "Answers and acks" in the worker contract

Edit `src/superclaude/core/WORKER-CONTRACT.md`, the paragraph "Answers and acks" (about lines 172 to 179; read the whole paragraph and the S5 row at line 161 first). Today A2 starts "at 5 minutes with no ack and no heartbeat showing the ask returned" with an L1 probe, and A3 types one copy "at 5 minutes, only when the probe positively shows an idle, empty prompt". Keep A2 and A3 as they are and add one new step after A1 (R-5): within one minute of every reply to a worker the coordinator reads the worker's screen (the L1 probe of `agentWait`, the transcript tail and the screen) and, only when the probe positively shows an idle, empty prompt, types ONE copy (the L2 nudge) with the same `orca terminal send --text "<copy>" --enter --wait-submit <s>` command; a worker that is working (a spinner or `esc to interrupt`, a heartbeat showing the ask returned, or an ack already received) is left alone; this typed copy counts against the one-copy-per-message-ID limit, so A3 does not type a second one (WSG-01). Keep unchanged: A1, A2 and A3 at 5 minutes, A4 at 15 minutes (L5 report), the input veto (never type into a busy, S11 or S4 session, never answer a person prompt, skip to A4 without a positive idle identification, a worker with no terminal skips the typing), at most one typed copy per message ID, the duplicate-ack rule, the `pending_ack` closing at settlement, the typed copy line, and the S5 row text. Make the one-minute rule apply to every reply (an answer sent through the mailbox reply path), and say it in plain words the coordinator can act on: who reads the screen, by when, what counts as idle, what to type.

Acceptance criteria:
- T1.AC1: The paragraph states the new one-minute screen read and the nudge-if-idle step for every reply, and A1, A2 and A3 at 5 minutes, A4 (15 minutes), the veto line, the one-copy-per-message-ID limit and the typed-copy line are present and word for word unchanged (WSG-01).
- T1.AC2: `grep -n "at 5 minutes" src/superclaude/core/WORKER-CONTRACT.md` shows A2 and A3 still reading "at 5 minutes" (WSG-01); no other row, rule id (WC-n) or step of the contract is edited (`git diff --stat` shows only this file for this task).
- T1.AC3: The text names no `src/superclaude/` path (it is installed outside a checkout).
Global constraints: 
- Scope is exactly requirements R-1 to R-6 of `./source.md`. Files this plan may create or edit: `src/superclaude/hooks/scripts/worker-stop-guard.sh`; `src/superclaude/core/WORKER-CONTRACT.md`; `tests/skills/test_worker_contract.py`; `tests/hooks/test_worker_stop_guard.py` (three named tests only, Task 7); the new `tests/hooks/test_worker_stop_guard_identity.py`; the new folder `tests/hooks/fixtures/worker_stop/`; this package's `./artifacts/`. Nothing else is edited. `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/sweep/`, `plugins/superclaude/` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` stay byte for byte unchanged (that reference restates the ack timeline, so it will drift by one timing; the pull request note names this as a follow-up, R-6). Nothing under `.claude/` is staged: `make sync-dev` writes there and git ignores it.
- The hook stays log-only (R-4). In every mode, `enforce` included, it prints nothing on stdout, exits 0 on every path, and the `decision` of every row stays `allow`. It never sends, asks, checks, heartbeats or reads a screen through Orca. Its only Orca call is the read-only `orca orchestration worker-list` (R-1). It reads no transcript and does not read `transcript_path` (R-3): the script text must hold no `transcript_path` and no preamble pattern.
- Allow on anything uncertain (R-2): no row, a row that is not open, a missing tool, an Orca error, a timeout or unparsable output all give identity `unknown` with an `identity_reason` code and an allow. The log row's existing `reason_code` chain of W1 (`payload_malformed`, `mode_invalid`, `ok`) is never changed by the resolver; the resolver writes only `signals.identity`, `task_id`, `dispatch_id`, `orca_exit` and the one new key `identity_reason`.
- Out of scope (R-6): blocking, the enforce flip, the cap row, the StopFailure hook, the live matrix, any transcript or preamble reading, the sweep change for an idle worker with an unacknowledged answer, and every W3, W4, W8, E9 and W10 item. No live `claude -p` run is part of this plan. Never merge; this plan does not open or merge a pull request (the owner's later steps do).
- "Open dispatch" is defined once, in Task 3, from the real status values Orca reports, and used by name afterwards. The newest row for the handle decides: `worker-list` is newest first, so the first row whose `agentTerminalHandle` equals the handle is the only one examined.
- Run Python through `uv run`. Never run `tests/cli/test_verify_sync_hooks.py` under xdist. The executor does not stage `.dev/tasks`; the coordinator does.
Start sha: 2e2dfef60c6a5fe5252a9d67d51ca1cc5ae7a4cc
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-03T09:38:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the index holds no bash or markdown symbols). Diff follows.

diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index a1446d991..801a6eb15 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -172,6 +172,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 **Answers and acks.** The coordinator never resends a mailbox copy of an answer; the worker confirms each answer with an ack line (WC-12). The ack timeline, from the moment the answer is sent:
 
 - A1, at 0: record the answer as pending_ack.
+- A1b, within 1 minute of every reply, before any ack is seen: the coordinator reads the worker's screen (the L1 probe of `agentWait`, the transcript tail and the screen). Only when the probe positively shows an idle, empty prompt, it types ONE copy (the L2 nudge) with `orca terminal send --text "<copy>" --enter --wait-submit <s>`. A worker that is working (a spinner or `esc to interrupt`), whose heartbeat shows the ask returned, or that has already sent its ack is left alone. When the read does not positively show an idle prompt, nothing is typed at this step and A2 and A3 still run at 5 minutes. The copy typed here is the one copy allowed for that message ID, so A3 does not type a second one.
 - A2, at 5 minutes with no ack and no heartbeat showing the ask returned: L1 probe of `agentWait`, the transcript tail and the screen.
 - A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy into the terminal with `orca terminal send --text "<copy>" --enter --wait-submit <s>`, at most one per message ID.
 - A4, at 15 minutes: L5 report to the person with the message ID, the answer, the receipt fields and the probe results.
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
