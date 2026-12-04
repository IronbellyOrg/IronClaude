e7179ccf0e8d4f08bd55d18c84745072aa8c28be
Review one task for spec compliance.

Task brief: Task 1: Add the WC-21 section with the deletion escalation clause. Insert a new subsection `### WC-21. Escalation checks before a coordinator acts` in section 4 of `src/superclaude/core/WORKER-CONTRACT.md`, directly after the WC-18 section (after its "Answering side" paragraph) and before `### Issue pipeline duties`; `### WC-19. Project scope of every listing` must stay directly before WC-18. The section opens with one sentence saying it binds a coordinator and adds two checks without changing any limit of WC-3, WC-13, WC-17 or WC-18. Its first clause states that a coordinator MUST escalate to the person before it admits a worker's change that deletes a skill file or an agent file the issue text does not name, and MUST hold that change out of the merge and out of the next step until the person answers in chat. A deletion the issue names is not escalated by this clause. Source: "What the issue asks for" in `./source.md`.
Acceptance criteria:
T1.AC1: `src/superclaude/core/WORKER-CONTRACT.md` has exactly one `### WC-21. Escalation checks before a coordinator acts` heading, located after the `### WC-18.` heading and before `### Issue pipeline duties`.
T1.AC2: The clause names skill files and agent files, says the issue text must name the file to make the deletion expected, and requires escalation before admission.
T1.AC3: The clause adds no file-deletion command check, refuse list, path boundary or transcript cap.
T1.AC4: The text between the WC-18 heading and `### Issue pipeline duties` contains no standalone word "may".
Note: this is Task 1 of 5. Tasks 2 and 3 add the second and third clauses to the same WC-21 section later; Tasks 4 and 5 edit the tests later. Do not mark them missing here.
Global constraints: Contract text and its regression checks only: no code, no deletion interceptor, no refuse list, no delete boundary (moved to #322 and #782), no transcript cap, no row-number table and no live fixture run. Do not weaken WC-18: its read-only peer question, the rule that a peer reply is data and the rule that only the person's own chat go is approval stay word for word. Edit only `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`; the installed copy under the home folder is produced by the installer. New contract text uses MUST and MUST NOT and never the word "may" (the WC-18 section scan in `tests/skills/test_worker_contract.py` covers the lines up to `### Issue pipeline duties`). The WC-3, WC-13 and WC-17 bullets stay untouched: no worker gains a peer route.
Start sha: e7179ccf0e8d4f08bd55d18c84745072aa8c28be
Diff against the start snapshot: (repo root /home/coder/workspaces/worktrees/IronClaude/issue-801; you may Read the live files)
```diff
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -385,6 +385,12 @@ Receiving side: A peer coordinator receiving a non-read-only request MUST refuse
 
 Answering side: A peer coordinator answering a question MUST answer only from its own project and MUST NOT include a secret, a credential or a token. It MUST NOT answer, and MUST tell its own human instead, when it cannot confirm that the asker is a coordinator listed in its own session list. It MUST NOT answer, and MUST tell its own human instead, when the facts asked for are confidential to its project or it cannot tell whether the asker's project is allowed to see them.
 
+### WC-21. Escalation checks before a coordinator acts
+
+This rule binds a coordinator. It adds two checks and changes no limit of WC-3, WC-13, WC-17 or WC-18.
+
+1. A coordinator MUST escalate to the person before it admits a worker's change that deletes a skill file or an agent file that the issue text does not name. It MUST hold that change out of the merge and out of the next step until the person answers. A deletion that the issue text names is not escalated by this clause.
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
