42d0e08e7672908f6a926964d7777ef0f544c236
Review one task for spec compliance.

Task brief: Task 1 (id T1) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 35 to 50; Read them. The AC ids T1.AC1 to T1.AC5 are the five bullets under its 'Acceptance criteria:' line (plan lines 46 to 50), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 42d0e08e7672908f6a926964d7777ef0f544c236
Diff against the start snapshot: The start snapshot holds none of these files; each is new and untracked, so its full current contents are the diff. Read them at these paths under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file); .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t1-hits-core.txt, t1-hits-wide.txt, t1-hits-scripts.txt, places-ledger.md, t1-search.sh and t1-ledger-init.py in the same artifacts folder. No tracked file changed: 'git status --short -- src/superclaude plugins .claude' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds one Markdown file and evidence files).
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 06a13288d..0faa794a4 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -9,7 +9,7 @@ status: list for the owner, nothing wired
 
 ## In plain words
 
-Background: This is a ranked list of every place where a command or a skill of this repository stops to ask a person a question or puts a set of decisions to them. It was written for issue 919 (the request to review all commands and skills and say where a call to Decide, the tool behind `/sc:decide` that recommends an answer to an open decision, would be worth adding). Nothing is wired by this file: no command, skill or agent was changed.
+Background: This is a ranked list of every place where a command or a skill of this repository stops to ask a person a question or puts a set of decisions to them, written for issue 919 (the request to review all commands and skills and say where a call to Decide, the tool behind `/sc:decide` that recommends an answer to an open decision, would be worth adding). Nothing is wired by this file: no command, skill or agent was changed.
 
 What each answer does:
 
@@ -42,11 +42,11 @@ Risks: This list could be read as permission to call Decide everywhere. It is no
 
 **Two limits that apply to every entry.** Both were recorded in the analysis made when issue 919 was claimed (`.dev/issues/919/analysis/analyze-commands.md`) and were read again in the skill file for this list.
 
-1. With the basic setting, the only one that runs today, the calling session answers the question itself. Step 5 of `src/superclaude/skills/sc-decide-protocol/SKILL.md` (line 32) says: "answer it yourself in this session". A Decide call made directly from a command or a skill therefore adds no second model. Line 15 of the same file says: "Only `v0` runs for now."
+1. With the basic setting, the only one that runs today, the calling session answers the question itself. Step 5 of `src/superclaude/skills/sc-decide-protocol/SKILL.md` (line 32) says: "answer it yourself in this session". A Decide call made directly from a command or a skill therefore adds no second model. Line 15 of the same file says: "Only `v0` runs for now." (`v0` is the code name of the basic single-model setting.)
 2. A call that passes the question as typed text records this repository's name in its request file, even when the command runs in another project. Step 1 of the same file (line 28) writes the request "with `repo: "IronbellyOrg/IronClaude"`".
 
 ## Decide today
 
-One place calls Decide today. It is the coordinator's watch step, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. For each question that a worker session relays to the coordinator, line 25 of that file runs `superclaude asks decide build <ask id>`, and line 27 starts one helper agent that runs `/sc:decide` on the request that command printed. Line 18 of the same file limits this to one run of the basic setting.
+One place calls Decide today. It is the coordinator's watch step, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. A worker session (a separate Claude session doing one piece of work) can relay a question to the coordinator. For a relayed question whose class is an earlier answer, an open decision or high stakes, line 25 of that file runs `superclaude asks decide build <ask id>`. Unless that command reports that a result already exists (line 26), line 27 then starts one helper agent that runs `/sc:decide` on the request the command printed. A question of fact and a question only the owner may settle get no Decide run (lines 16 and 20), and neither does a relay that comes from the coordinator's own checkout (line 22). Line 23 says that only the basic single-model setting runs for now, and line 35 says never to run Decide twice for one question.
 
-The rule that says which questions a Decide answer may be sent for is in `src/superclaude/core/WORKER-CONTRACT.md`, line 166 (the paragraph that starts "Decide on a relayed Dispatch question"). It says a Decide answer is "a recommendation, not a settlement of the ask", and that a ruling, a plan approval, a permission prompt, a merge, a push or another outward action stays with the person.
+The rule that says which questions a Decide answer may be sent for is in `src/superclaude/core/WORKER-CONTRACT.md`, line 166 (the paragraph that starts "Decide on a relayed Dispatch question"; a Dispatch question is one that a worker sends to the coordinator through Orca, the tool that starts and messages the worker sessions). It says a Decide answer is "a recommendation, not a settlement of the ask", and that a ruling, a plan approval, a permission prompt, a merge, a push or another outward action stays with the person.
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T1.AC3 at=docs/designs/decide-call-sites.md:50 anchor=src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:25 chk=n,y,n,n family=decide-today-accuracy fix=Say that the watch step runs Decide only for questions classed as an open decision, an earlier answer or high stakes; that factual and owner-only questions, and relays from the coordinator's own checkout, get no run; and that no helper agent starts when a result already exists first=A1 origin=new: The file says "For each question that a worker session relays to the coordinator" the step runs the build command and starts a helper agent. That is false. Line 25 limits it to three of the five question classes, lines 16, 20 and 22 rule out the others, and line 26 skips the helper when a result is already there.
F1.2 sev=blocking trigger=B2 ac=T1.AC3 at=docs/designs/decide-call-sites.md:50 anchor=src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:18 chk=n,y,n,n family=decide-today-accuracy fix=Cite line 23 (only the basic single-model setting runs) and line 35 (never run Decide twice for one question) in place of line 18 first=A1 origin=new: The file says "Line 18 of the same file limits this to one run of the basic setting". Line 18 is only the table row for the open-decision class ("One `v0` run") and sets no limit for the step.
F1.3 sev=blocking trigger=B4 ac=scope at=docs/designs/decide-call-sites.md:45 anchor="every issue number or internal name is explained where it first appears" chk=n,n,n,y family=unexplained-names fix=Explain each at first use: `v0` is the code name of the basic single-model setting, a worker session is a separate Claude session doing one piece of work, and a Dispatch question is one a worker sends to the coordinator through Orca's messaging first=A1 origin=new: `v0` (line 45), "worker session" (line 50) and "Dispatch question" (line 52) appear with no explanation for a reader who has not seen this work.
F1.4 sev=blocking trigger=B4 ac=scope at=docs/designs/decide-call-sites.md:12 anchor="`Background:` says in one or two sentences what the list is and that nothing is wired by it." chk=n,n,n,y family=background-length fix=Cut to two sentences, for example by folding the issue 919 explanation into the first first=A1 origin=new: The `Background:` part has three sentences.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:45, docs/designs/decide-call-sites.md:50, docs/designs/decide-call-sites.md:52, docs/designs/decide-call-sites.md:12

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
