f142ffd77d0c5341a247283d5de400406dbfc0bc
Review one task for spec compliance.

Task brief: ## Task 12: Correct gaps 12, 13, 15 and 16 for the contract change, the Stop hook issue and the return-contract issue
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md, lines 194 to 207 (the heading above to the line before the next heading); read it there. Writes: `gap-12`, `gap-13`, `gap-15`, `gap-16`, `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T12.AC1: Each of #901, #933, #949, #950 and #954 has a stated role (or `unrelated`) for the gap sub-claims it touches, with the deciding sentence quoted, in the entries or in `./artifacts/change-feed.md`.
T12.AC2: The rule that #901 is not restart cover for gap 12 either stands with the quoted contract text at the pin or is changed with that quote, and K-1's text in the draft is queued for Task 16 by a feed record.
T12.AC3: The roll-ups of gaps 12, 13, 15 and 16 equal the mechanical roll-up of their claim rows.
T12.AC4: Every section other than `gap-12`, `gap-13`, `gap-15`, `gap-16` and `register` is byte-equal to its previous hash line.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 29 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: f142ffd77d0c5341a247283d5de400406dbfc0bc
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/review-inputs/T12-diff-3-1.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:1638 anchor=src/superclaude/cli/issue_watch/audit.py:89 (at pin 02076ed80ce47ac078d15bfacec47827b6722953, git blame: d50de8e6e) chk=n,y,n,n family=skip-reason-attribution fix=credit PR #944 (92337992f) with four reasons (audit.py:86, :87, :88, :90) and PR #946 (d50de8e6e) with implement_mover_unauthorized (:89); fix draft lines 1638, 1645, 1654, 1687 and 1722 and the feed records first=start origin=new: gap 15 says PR #944 added all five new exit-0 skip reasons while git blame at the pin puts audit.py:89 on d50de8e6e, the commit of PR #946, whose body says the audit table goes from 64 to 65 reasons.
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:1687 anchor=src/superclaude/cli/issue_watch/cycle.py:1101 (at pin 02076ed80cec47... git blame 92337992f, PR #944; :1102 "# Issue 891: a claimed issue is read once per cycle.") chk=n,y,n,n family=read-attribution fix=reorder the row to credit four skip reasons and the one Project read per cycle of each claimed entry (cycle.py:1101 to :1108) to PR #944 and the fifth skip reason (audit.py:89) and the Status-events read to PR #946; make the same fix in feed record 596, then rebuild the T12 hash line first=A2 origin=fix-induced: the F1.1 repair placed "and #946 the fifth, implement_mover_unauthorized (audit.py:89)" in front of "and one Project read per cycle of each claimed entry", so the row now reads as crediting that read to PR #946; git blame puts it on 92337992f, PR #944; PR #946 adds only the Status-events read.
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
