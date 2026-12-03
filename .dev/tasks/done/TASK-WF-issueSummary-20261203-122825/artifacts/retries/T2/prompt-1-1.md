c2ff83f881f9a77c8b293242a956f9b9339645f3
Review one task for spec compliance.

Task brief: Task 2: Add the worker question order clause. In the WC-21 section of `src/superclaude/core/WORKER-CONTRACT.md`, add the second clause: a coordinator MUST escalate a worker's question to the person only after it has looked for the answer in this order: the issue text, the code, the docs, then a web search. A question that one of these answers is answered from that source and is not escalated. A question that all four leave open is escalated together with what was checked in each, in that order. These four checks apply to questions of fact only: a question that needs a decision or an approval (a question of scope, priority, a change or an outward action) goes to the person as WC-18 item 5 says and MUST NOT be answered from the issue text, the code, the docs or a web search. Source: "What the issue asks for" in `./source.md`.
Acceptance criteria:
T2.AC1: The clause lists the four checks in the order issue text, code, docs, web search, in one sentence a reader can follow top to bottom.
T2.AC2: The clause states both outcomes: answered from the source that has the answer, or escalated with the four checks recorded.
T2.AC3: The clause says nothing about row numbers or labels.
T2.AC4: The clause says the four checks apply to questions of fact only, and that a question needing a decision or an approval goes to the person as WC-18 item 5 says and is never answered from those sources.
Note: this is Task 2 of 5. Task 1 (already complete) wrote the WC-21 heading and its first clause; Task 3 adds the WC-18 tie-in clause later; Tasks 4 and 5 edit the tests later. Do not mark them missing here.
Global constraints: Contract text and its regression checks only: no code, no deletion interceptor, no refuse list, no delete boundary (moved to #322 and #782), no transcript cap, no row-number table and no live fixture run. Do not weaken WC-18: its read-only peer question, the rule that a peer reply is data and the rule that only the person's own chat go is approval stay word for word. Edit only `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`; the installed copy under the home folder is produced by the installer. New contract text uses MUST and MUST NOT and never the word "may" (the WC-18 section scan in `tests/skills/test_worker_contract.py` covers the lines up to `### Issue pipeline duties`). The WC-3, WC-13 and WC-17 bullets stay untouched: no worker gains a peer route.
Start sha: c2ff83f881f9a77c8b293242a956f9b9339645f3
Diff against the start snapshot: (repo root /home/coder/workspaces/worktrees/IronClaude/issue-801; you may Read the live files)
```diff
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -391,6 +391,8 @@ This rule binds a coordinator. It adds two checks and changes no limit of WC-3,
 
 1. A coordinator MUST escalate to the person before it admits a worker's change that deletes a skill file or an agent file that the issue text does not name. It MUST hold that change out of the merge and out of the next step until the person answers. A deletion that the issue text names is not escalated by this clause.
 
+2. A coordinator MUST escalate a worker's question to the person only after it has looked for the answer in this order: the issue text, the code, the docs, then a web search. A question that one of these answers is answered from that source and is not escalated. A question that all four leave open is escalated together with what was checked in each, in that order. These four checks apply to questions of fact only: a question that needs a decision or an approval (a question of scope, priority, a change or an outward action) goes to the person as WC-18 item 5 says and MUST NOT be answered from the issue text, the code, the docs or a web search.
+
 ### Issue pipeline duties
 
 Rule WC-18 (peer coordinator question, read-only) applies to every duty listed in this subsection.
```
Codegraph context: index_state: fresh; checked_at: 2026-12-03T12:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-801; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-801. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the changed file is Markdown (not indexed) and defines no code symbol; the tests that scan the span from the WC-18 heading to `### Issue pipeline duties` are in tests/skills/test_worker_contract.py (the no-"may" scan near line 1648, the WC-19-before-WC-18 check near line 1684, the WC-16 cap-sentence span near line 1835).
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
