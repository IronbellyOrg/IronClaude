9f6182ec80c6f7e13099fbd8677808e915d343af
Review one task for spec compliance.

Task brief: ## Task 3: Correct gaps 12 and 11 for issue 774's answers, the contract text at pin 2 and the closeout and Run rules
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md, lines 63 to 76 (the heading above to the line before the next heading); read it there. Writes: `gap-12`, `gap-11`, `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T3.AC1: Each change in `gap-12` and `gap-11` cites a read at pin 2 with path and line, or a register row; #774's part B answer is quoted in gap 12 with its comment id, time and register row.
T3.AC2: The rule that #901 is not restart cover either stands with the quoted contract text at pin 2 or is changed with that quote, and the K-1 text is queued for Task 8 by a `queue` record.
T3.AC3: The roll-ups of gaps 12 and 11 equal the mechanical roll-up of their claim rows; slot S12 states what is left for the owner after #774's answers.
T3.AC4: Every section other than `gap-12`, `gap-11` and `register` is byte-equal to its previous hash line.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 32 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: 9f6182ec80c6f7e13099fbd8677808e915d343af
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T3-diff-1-2.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761 Rows :2395, :2404, :2443, :2465, :2483 and :2484 of A/evidence-moved.md (A = .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts) are UNVERIFIED leads; do not accept a claim only because it appears there. Pin 2 is 6cc2e8291258e25d6fce531a72137ee8a7b0002e: read pin 2 text with git show and git grep -n; check every quoted fragment and line number against it yourself. For AC4 run bash A/section-hashes.sh on the draft and compare with the D2 and D3 lines of A/draft-hashes.txt (D3 was rebuilt after the fix).
Delta diff from the previous reviewed tree (empty on the first review): The delta diff from the first reviewed tree (4423c49563990a36af4e732eb577d2074d4a083a) is in the file /tmp/impl761/delta-T3-1-2.diff; read it.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T3.AC1 at=.dev/issues/761/gap-coverage-761.draft.md:1286 anchor=6cc2e8291258e25d6fce531a72137ee8a7b0002e:docs/designs/issue-closeout-coordinator-route.md:108-112 (git blame: 9d6119c8f and other PR #987 commits; PR #978 is dcacf3e10 only) chk=n,y,n,n family=answers-credited-to-pr978 fix=say only PR #987 (S-262) carries the owner's answers and PR #978 (S-260) created the design before them, at :1286, :1374 and any coupled site first=A1 origin=new: the premise and the re-check text credit the owner's three answers to PR #978 as well as PR #987
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:1286 anchor="with one pull request per clause (no sentence credits two pull requests with one verb)" chk=n,n,n,y family=one-pr-per-clause fix=split each into one clause per pull request, at :1286, :1337 and :1374 first=A1 origin=new: three added clauses credit a change to two pull requests with one verb
Saved-probe re-check hit locations (may be empty): family one-pr-per-clause (D and feed hits):

family answers-credited-to-pr978: plain mentions of PR 978 / S-260 in the draft at lines:
89 289 295 1286 1287 1298 1322 1323 1337 1346 1374 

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
