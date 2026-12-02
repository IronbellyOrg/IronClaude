d0ee057ddb1fe8b8e5ade0a7fa0184a67452bbe8
Review one task for spec compliance.

Task brief: ## Task 4: Read pull requests 944 and 946 at the pin and check each criterion of issue 891 against the code
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md, lines 74 to 87 (the heading above to the line before the next heading); read it there. Writes: `register`, `./artifacts/evidence-891.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T4.AC1: `./artifacts/evidence-891.md` lists every acceptance criterion of #891 verbatim, each marked `built` with `path:line` at the pin, partial with the missing part, `not built` or `UNVERIFIED`, and answers each question above with a `path:line` or `UNVERIFIED`.
T4.AC2: The register has rows for #944, #946 and #943 with state, merge SHA and date, and no source has two rows.
T4.AC3: The feed names every gap entry that #891, #944, #946 or #943 changes, with the sub-claim IDs.
T4.AC4: Every gap-N section is byte-equal to its `T1` hash.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 29 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: d0ee057ddb1fe8b8e5ade0a7fa0184a67452bbe8
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/review-inputs/T4-diff-3-1.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T4.AC3 at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md:221 anchor="The feed names every gap entry that #891, #944, #946 or #943 changes, with the sub-claim IDs" chk=y,n,n,n family=feed-coverage fix=add a T4 queue record for gap-5 naming G5.c1 (draft 725, 743) and G5.c2 (726, 744) against WORKER-CONTRACT.md:321 and :322 at the pin, the 13 verbs in cli.py at the pin, and the empty git grep for stage.md and result.md under src/superclaude/cli/sweep and sc-sweep-protocol; and note in evidence-891.md that the coordinator finds stage.md only through a sweep report that does not read it covers="for each gap entry the evidence changes, add a feed record naming the entry, the sub-claim and the evidence line" first=A2 origin=fix-induced: commit 92337992f of PR #944 added the coordinator duties at WORKER-CONTRACT.md:321 and :322; the only T4 record for gap 5 (written by the A2 fix pass) names G5.c3 alone.
F2.2 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-891.md:88 anchor=src/superclaude/core/WORKER-CONTRACT.md:319 (at pin 02076ed80: "The verb prints one closed word") chk=n,y,n,n family=evidence-recipe fix=reword to say that git grep -n -i closed matches duty lines 319, 322, 323 and 324 only as "closed word", "closed transition set", "closed instruction" and "closed pattern", none about a closed issue first=A1 origin=late: the sentence says "git grep -n -i closed finds none in the duties"; run as written at the pin it returns four lines inside the duties; the conclusion (no duty says the coordinator sends nothing for a closed issue) still holds.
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
