1e2dd1ca63b057392f68e9873f917c442838cd23
Review one task for spec compliance.

Task brief: T5: Write the plain-reply procedure into the worker contract and pin it
Depends on: Task 3

Add one bullet to `src/superclaude/core/WORKER-CONTRACT.md` directly after the S14 bullet "What counts as answered" (about line 158): the exact text of section "WORKER-CONTRACT.md bullet" in `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md` (record a plain owner reply with `superclaude asks answer <ask id or code> --channel chat --transcript <own transcript> --record <uuid>` where the uuid is the owner's own record; the owner need not type a code; say which question the reply closed; on a refusal: tell the owner what was refused, re-read the original relay and the owner's record against `detail`, `candidates`, `window_start_uuid` and `owner_record`, report a recording defect instead of recording by other means when one relay was clearly answered, explain the interpretations that remain, suggest one clearer reply naming the question; the owner's words are kept exactly as typed; the suggestion is never recorded as the owner's answer and is never an approval; only the owner's next reply is recorded, as a new record with its own uuid). Add one line to `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` pointing at that bullet (installed path `~/.claude/WORKER-CONTRACT.md`; the file is a scaffold capped at 25 lines by `tests/skills/test_coordinator_protocol.py:26`, must keep its "Scaffolding" wording, an issue number and its Template line, and may not use the forbidden write verbs of that test). Add a `RULE_PHRASES` entry to `tests/skills/test_worker_contract.py` (dict at line 25) pinning "need not type a code", "never recorded as the owner's answer", "only the owner's next reply is recorded" and "exactly as typed", with its must-becomes-may mutation case if the file's pattern requires one. Run `make sync-dev` then `make verify-sync`.
Acceptance criteria:
- T5.AC1: The bullet sits after the "What counts as answered" bullet and contains the four pinned phrases and every step of the refusal procedure; `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_protocol.py -q` passes and the new phrase test fails when a phrase is removed (REQ-1628007, REQ-1628005).
- T5.AC2: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` has at most 25 lines, holds the pointer line and still passes the scaffold checks.
- T5.AC3: `make verify-sync` exits 0 after `make sync-dev`, and `git status --short` shows no path under `.claude/` staged.
- T5.AC4: Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:158
Global constraints: - The specification of every rule is `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md` (read it in full: Gate 0, reader and window, relay grammar, competitors, rules R1 to R9, label parser, refusal payload, contract bullet text, docs text, test plan) plus the implementer notes in `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/REPORT.md`; where this plan and that file differ, that file wins. Every task below also points at the rules it implements, so a task read alone gives the same answer.
- A reply ending in `?` stays `context_request` with no `candidates` (specification, "Accept and refuse rules" and "Refusal payload" give `candidates` to the `ambiguous` refusal only); where REQ-1628002 asks for a candidate list for a question reply, the specification wins (R1:F15).
- `_closing_event` in `src/superclaude/cli/asks/decision_commands.py` stays the only closing-event builder and the stored `evidence` stays unchanged (a retried body must stay byte-identical: `src/superclaude/cli/asks/decision_store.py:296-308`); `match` stays `named_by_cli`; `_owner_record` (lines 422-478) stays untouched; `src/superclaude/cli/asks/decision_match.py` stays pure (no file, no clock, no Orca call); the sweep prefix tuple `src/superclaude/cli/sweep/asks.py:39-46` is not changed.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Tests are written failing first on the unchanged code, and every guard row that passes on the old code names the mutant that makes it fail. Every new transcript fixture is written compact (`json.dumps(record, ensure_ascii=False, separators=(",", ":"))`), as real transcripts are, so the reader's byte filter parses them.
- Deferred, not part of this plan: the coordinator's recording of the two original refused replies, REQ-1628008 (q-8f5f00, owner record c95bbd15-661c-4c5b-87bc-c167135db75c; q-be8830, owner record 1058960e-2b57-458d-a4ae-31e1c47d5679), which runs after this change is merged and installed; the coordinator verifies both in resolved history through `superclaude asks outstanding --json --all` without closing unrelated entries and without fabricating a replacement owner message; also deferred: the `--corrects` fit gate; the sweep detector accepting `<task-notification>` records as typed replies; an append-time lock against double closure; the "unambiguous issue reference" route beyond the number test inside the relay window.
- After the last task, the independent post review (`/sc:reflect --mode post`) and the pull request review monitor run; they are not tasks of this plan.
Start sha: 1e2dd1ca63b057392f68e9873f917c442838cd23
Diff against the start snapshot: 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index b6e61a5d9..75e44e87e 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -156,6 +156,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant, ruling or approval. Only the person's own answer (WC-3, WC-17) settles it. A person-started session is never messaged (WC-16); its ask goes to the person only. Standing order O4 does not reach it: a worker's permission prompt and a DECISION NEEDED line still go to the person.
 - **One ask, one relay.** The ask id is the dedupe key (WC-20). An ask that also arrived as a `question` on the Dispatch channel is one ask: the coordinator relays it once. The polling channel suppresses its own relay for an ask only while a durable delivery receipt for that id exists; with no receipt, polling relays it, so a lost push cannot leave an ask unseen.
 - **What counts as answered.** A selection is answered by its own `tool_result`. A marker ask stops being pending only when a later human user record (not a `tool_result`, not an injected system record) appears; the coordinator then records "reply observed; no longer pending; never approved", because approval is only the WC-17 check. A worker's own later message, a coordinator message, elapsed time and a bare `continue` settle nothing. A pending ask is re-reported every 15 minutes. An ask closed as `coverage_excluded` is no longer tracked by the ask net, is not settled and is not a reply.
+- Plain owner replies: when the owner's reply to a relayed question carries no `q-` code, record it with `superclaude asks answer <ask id or code> --channel chat --transcript <own transcript> --record <uuid>`, where `<uuid>` is the owner's own record. The owner need not type a code. Say which question the reply closed. If the command refuses (exit 2, reason `ambiguous`), the coordinator: (1) tells the owner what was refused; (2) re-reads the original relay and the owner's record and checks them against the refusal's `detail` and `candidates` (with `window_start_uuid` and `owner_record`) to confirm the ambiguity is genuine; if one relay was clearly answered, it reports a recording defect and never records by other means; (3) explains which interpretations remain; (4) suggests one clearer reply naming the question, for the owner to send as written. The owner's words are kept exactly as typed. The suggestion is never recorded as the owner's answer and is never an approval; only the owner's next reply is recorded, as a new record with its own uuid.
 - **Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt, and the marker words inside a quote, a code fence or a tool result. They show on a screen read as plain `❯ <text>`, so a screen read never opens or settles an ask; it may only add context to one the transcript opened.
 
 **Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is the `asks` module of the Sweep Engine tick (`superclaude engine tick`), with no Claude session and no model, and never a Monitor or a wait held in one session's memory. It is due every 5 minutes with the sweep (cadence 300 seconds, which is more often than the 10 minute delivery limit needs) and needs the sweep module of the same tick.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
index 5950328ff..eee51307c 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
@@ -6,3 +6,5 @@ Purpose: read the worker's reports and questions, answer by rule, and escalate t
 Commands: `superclaude coordinator answer-check`, `superclaude coordinator escalate`, Orca's check and wait verbs of the orchestration family (SPEC FR-26, FR-37; verbs not built yet).
 Template: `templates/escalation.md`
 Ends when: every worker question is answered by rule or sits in a filed escalation; the coordinator answers none of the worker's permission prompts.
+
+- Plain owner replies with no `q-` code: record and refusal handling follow the "Plain owner replies" bullet in `~/.claude/WORKER-CONTRACT.md`.
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index ae87fec94..50c15598d 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -372,6 +372,18 @@ RULE_PHRASES = {
             "Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`",
         ],
     ),
+    # Issue 1628: a plain owner reply with no `q-` code is recorded through the relay window; a
+    # refusal is reported, checked against the original exchange and answered with a suggestion
+    # that is never recorded as the owner's answer.
+    "plain-owner-replies": (
+        None,
+        [
+            "need not type a code",
+            "never recorded as the owner's answer",
+            "only the owner's next reply is recorded",
+            "exactly as typed",
+        ],
+    ),
     # Issue 1347: the change watcher, its receiver rule and the status reads (Edits 3, 4, 6, 8, 9)
     "net-status-reads": (
         None,
--- a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/failing-first.log
@@ -218,3 +218,7 @@
 ================== 15 failed, 193 passed, 1 warning in 6.90s ===================
 Note: the tests of Task 4 that pass on the base code are the guard rows that name a mutant in their docstring (machine records other than <task-notification>, the code checks, the question-shaped reply); the 15 listed fail on the base code on an assertion or, for the four untrusted-transcript cases, because the base module has no window reader to replace.
 
+## Task 5: the new RULE_PHRASES entry against the base WORKER-CONTRACT.md (before the bullet), 2026-12-22T23:16:52Z
+base contract: AssertionError: plain-owner-replies: missing phrase 'need not type a code'
+changed contract: all four phrases present
+

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T22:03:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1628
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1628
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Q2b ran on the Grep/Read floor: the new bullet is read by tests/skills/test_worker_contract.py (the generic rule tests iterate RULE_PHRASES) and pointed at from refs/watch.md; no plugin mirror of WORKER-CONTRACT.md exists in the repository (grep of the whole checkout outside .dev, tests and the dev copy folder); make sync-dev and make verify-sync passed (All components in sync).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 454b0161e..50c15598d 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -372,7 +372,6 @@ RULE_PHRASES = {
             "Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`",
         ],
     ),
-    # Issue 1347: the change watcher, its receiver rule and the status reads (Edits 3, 4, 6, 8, 9)
     # Issue 1628: a plain owner reply with no `q-` code is recorded through the relay window; a
     # refusal is reported, checked against the original exchange and answered with a suggestion
     # that is never recorded as the owner's answer.
@@ -385,6 +384,7 @@ RULE_PHRASES = {
             "exactly as typed",
         ],
     ),
+    # Issue 1347: the change watcher, its receiver rule and the status reads (Edits 3, 4, 6, 8, 9)
     "net-status-reads": (
         None,
         [

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=tests/skills/test_worker_contract.py:375-379 anchor="# Issue 1347: the change watcher, its receiver rule and the status reads (Edits 3, 4, 6, 8, 9)" chk=n,y,n,n family=comment-placement fix=move the new "plain-owner-replies" entry, with its 1628 comment, above the "# Issue 1347" comment so that comment sits directly above "net-status-reads" again first=A1 origin=new: the new entry was inserted between the Issue 1347 comment and its own entry, so that comment now sits above the wrong rule. It is a misleading comment only and does not change any test result.
Saved-probe re-check hit locations (may be empty): tests/skills/test_worker_contract.py:375-398 (the comment above net-status-reads)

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
