af3cd154f267d4bef4343a3a28ba7c61790e20ac
Review one task for spec compliance.

Task brief: ## Task 5: Bring the coordinator rules in line

Depends on: Task 4

Change the text in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` (lines 5 and 22-33), `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (the wave 5 command row and the `orca orchestration reply` row), `src/superclaude/core/WORKER-CONTRACT.md` (the S14 bullet at line 160, the Decide paragraph at line 166, the S14 table row at line 191 and the input veto and typed-copy text near lines 202-209) and `docs/reference/decision-ledger.md` (the refusal table near line 157, the `sent` paragraph at line 167 and the closing paragraph of the routing section). Say:
- Live answers are on, so `route` runs with `--live` (owner, chat, 2026-12-24: "Decide trial is also sufficien, we can turn that on officially and have it respond now to workers and start making decisions").
- A screen question of a proven worker may get a Decide answer. For `delivery` `type` the coordinator first probes the terminal and goes on only when it positively shows an idle, empty prompt, then runs `type-answer` at once, then `delivered --read-back`. When the probe or `type-answer` refuses, nothing is typed and the question goes to the person; after a `send_failed` or `not_read_back` the person is told the line may or may not have arrived, and nothing is typed again.
- Every line the coordinator types into a worker starts with `[coordinator]`, so it is never taken for the person's words.
- Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action stay with the person. The shadow-trial rules still apply while `shadow-status` prints `on`.

Covers: REQ-1685003

Acceptance criteria:
T5.AC1: The four files no longer say that live answering waits for the owner's words or that a screen question is never answered without naming the proven-worker exception.
T5.AC2: The skill's reading rule names `origin.worktree`, and a request without it reads only the own checkout: `src/superclaude/skills/sc-decide-protocol/SKILL.md` step 5 is unchanged and `tests/skills/test_decide_dispatch.py` passes.
T5.AC3: `tests/skills/test_coordinator_decide_step.py`, `tests/skills/test_coordinator_decide_depth.py`, `tests/skills/test_worker_contract_decide.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` and `tests/asks/test_decision_decide_docs.py` pass, with pinned sentences updated to the new text where this task changes them.
T5.AC4: `tests/skills/test_coordinator_decide_step.py` pins in `watch.md`: probe first; type only on an idle, empty prompt; when refused, type nothing and ask the person; never retype after `send_failed` or `not_read_back` (A1).
T5.AC5: `make sync-dev` then `make verify-sync` passes, and no file under `.claude/` is staged.
T5.AC6: Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:166
Global constraints: - Owner ruling on questions 1 and 2 (chat, 2026-12-24 06:14Z, relayed by the coordinator): the owner's word was "yes." to "may Decide's answers be typed into a worker's terminal automatically, except when he has typed there recently".
- So nothing is sent automatically when the person typed in that session after the question appeared or in the 15 minutes before it, checked again just before typing.
- And a screen question's answer is one line, labelled as Decide's recommendation and starting with `[coordinator]`, typed only into an idle terminal with an empty prompt; otherwise nothing is typed and the question goes to a person; it counts as delivered only after it is read back from the transcript.
- Settled (Decide, high confidence, relayed by the coordinator): look the assignment up in Orca when routing, for both kinds of question, check it belongs to this coordinator's Run, never rely on the ledger's stored `dispatch` field. Anything unproven (unreadable transcript or Orca list, another Run, a Coordinator checkout) goes to a person.
- Rows of the owner's own sessions, of other projects and of unknown sessions never get an automatic answer. Reserved categories and actions, a missing pick and a low confidence still go to a person. Without `--live`, no route is ever `answer`.
- The coordinator never runs `orca terminal send` for an answer; only the command of Task 4 types, through an argument list with no shell. `tests/skills/test_coordinator_protocol.py` stays unchanged and passing.
- In `src/superclaude/cli/asks/decision_decide.py` change only `_rule`, `ROUTE_TOKENS`, the `route` docstring and one new function for the typed line: issue 1720 edits the pick and depth parts of that file at the same time.
- Never run a paid test with GLM 5.4 or give a large model two seats; never run `superclaude install` or copy files into `~/.claude`.
- Merge `origin/integration` into the branch again right before the pull request.
Start sha: af3cd154f267d4bef4343a3a28ba7c61790e20ac
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 16b3b3075..0c5b8078c 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -195,12 +195,13 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 **Answers and acks.** The coordinator never resends a mailbox copy of an answer; the worker confirms each answer with an ack line (WC-12). The ack timeline, from the moment the answer is sent:
 
 - A1, at 0: record the answer as pending_ack.
-- A1b, within 1 minute of every reply, before any ack is seen: the coordinator reads the worker's screen (the L1 probe of `agentWait`, the transcript tail and the screen). Only when the probe positively shows an idle, empty prompt, it types ONE copy (the L2 nudge) with `orca terminal send --text "<copy>" --enter --wait-submit <s>`. A worker that is working (a spinner or `esc to interrupt`), whose heartbeat shows the ask returned, or that has already sent its ack is left alone. When the read does not positively show an idle prompt, nothing is typed at this step and A2 and A3 still run at 5 minutes. The copy typed here is the one copy allowed for that message ID, so A3 does not type a second one. Except for a reply that carries a relayed Ruling: A1b types nothing for it, see the bullet after Input veto.
+- A1b, within 1 minute of every reply, before any ack is seen: the coordinator reads the worker's screen (the L1 probe of `agentWait`, the transcript tail and the screen). Only when the probe positively shows an idle, empty prompt, it types ONE copy (the L2 nudge) with `orca terminal send --text "<copy>" --enter --wait-submit <s>`. A worker that is working (a spinner or `esc to interrupt`), whose heartbeat shows the ask returned, or that has already sent its ack is left alone. When the read does not positively show an idle prompt, nothing is typed at this step and A2 and A3 still run at 5 minutes. The copy typed here is the one copy allowed for that message ID, so A3 does not type a second one. Except for a reply that carries a relayed Ruling: A1b types nothing for it, see the bullet after Input veto. The same holds for a reply that carries a Decide answer: A1b types nothing for it.
 - A2, at 5 minutes with no ack and no heartbeat showing the ask returned: L1 probe of `agentWait`, the transcript tail and the screen.
-- A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy into the terminal with `orca terminal send --text "<copy>" --enter --wait-submit <s>`, at most one per message ID. Except for a reply that carries a relayed Ruling: A3 types nothing for it, see the bullet after Input veto.
+- A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy into the terminal with `orca terminal send --text "<copy>" --enter --wait-submit <s>`, at most one per message ID. Except for a reply that carries a relayed Ruling: A3 types nothing for it, see the bullet after Input veto. The same holds for a reply that carries a Decide answer: A3 types nothing for it.
 - A4, at 15 minutes: L5 report to the person with the message ID, the answer, the receipt fields and the probe results.
 - Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4. A worker with no terminal skips A3. The line `superclaude asks decide type-answer` types is held to the same veto, and only that command types it.
 - A reply that carries a relayed Ruling is never copied into a terminal: A1b and A3 type nothing for it, while A2 (the read-only probe) and A4 (the report to the person at 15 minutes) still run.
+- A reply that carries a Decide answer, sent with `orca orchestration reply`, is never copied into a terminal either (issue 1685): A1b and A3 type nothing for it, because they do not check whether the person typed there, while A2 and A4 still run, so an unacknowledged answer still reaches the person. This does not limit `superclaude asks decide type-answer`, which answers a screen question and makes that check itself.
 - A duplicate ack is a no-op. An ack does not prove the answer was right: the outcome is still read from the contract after `worker_done`. At settlement, a pending ack closes as `unacked-at-settlement`.
 
 Every line the coordinator types into a worker starts with `[coordinator`, so it is never taken for the person's words (issue 1685). The one exception is a slash command, whose first line must be the command (for example Continuation of Implement); Decide's check for a person's typing counts it as the person's. The typed copy is one line:
diff --git a/tests/skills/test_worker_contract_decide.py b/tests/skills/test_worker_contract_decide.py
index d8f2ea17e..81fa85106 100644
--- a/tests/skills/test_worker_contract_decide.py
+++ b/tests/skills/test_worker_contract_decide.py
@@ -153,6 +153,29 @@ def test_the_paragraph_never_says_a_decide_answer_settles_a_screen_question():
     assert "settles" not in body.replace("not a settlement", "")
 
 
+def test_a_decide_reply_is_never_copied_into_a_terminal():
+    """The copy steps do not check whether the person typed there (issue 1685, final review)."""
+    text = contract()
+    block = text[text.index("**Answers and acks.**") : text.index("The typed copy is")]
+    lines = block.splitlines()
+    bullet = (
+        "- A reply that carries a Decide answer, sent with `orca orchestration reply`, "
+        "is never copied into a terminal either"
+    )
+    line = next(ln for ln in lines if ln.startswith(bullet))
+    assert "A1b and A3 type nothing for it" in line
+    assert "while A2 and A4 still run" in line
+    assert "This does not limit `superclaude asks decide type-answer`" in line
+    for step in ("A1b", "A3"):
+        row = next(ln for ln in lines if ln.startswith(f"- {step},"))
+        assert f"a Decide answer: {step} types nothing for it." in row
+    # the Ruling sentence beside it is unchanged
+    ruling = (
+        "- A reply that carries a relayed Ruling is never copied into a terminal: A1b"
+    )
+    assert any(ln.startswith(ruling) for ln in lines)
+
+
 # A text the contract quotes for the coordinator to type, and the first line of its two typed blocks.
 QUOTED_TYPED = re.compile(r'(?:L2|Interrupt with|Typed:) "([^"]+)"')
 TYPED_BLOCKS = ("The typed copy is one line:", "The nudge, typed with")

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
