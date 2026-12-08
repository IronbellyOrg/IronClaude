47b602cacb74eb7c95eb63dc1e5bed7f87d8b781
Review one task for spec compliance.

Task brief: ## Task 4: Correct gaps 3, 9 and 10 for the claim, brief and launch text that changed
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md, lines 77 to 91 (the heading above to the line before the next heading); read it there. Writes: `gap-2` (MC-01), `gap-3`, `gap-9`, `gap-10`, `simplification` (the rows for gap 3 only), `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T4.AC1: Each change in the three gaps cites a read at pin 2 with path and line or a register row; no criterion of #891 is called `built` unless `./artifacts/evidence-891.md` marks it so and the entry carries the pull request number, merge SHA and date.
T4.AC2: The states of #891, #442, #825, #957 and #772 agree between the claim tables, the cover items and `state` of each gap.
T4.AC3: The roll-ups equal the mechanical roll-up of the claim rows and the slots state what is left for the owner.
T4.AC4: Rows 3a to 3c of the `simplification` section agree with the `simplification` field of gap 3, and the rows of gaps 1, 2 and 7 are byte-equal to before.
T4.AC5: Every section other than `gap-2`, `gap-3`, `gap-9`, `gap-10`, `simplification` and `register` is byte-equal to its previous hash line.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 32 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: 47b602cacb74eb7c95eb63dc1e5bed7f87d8b781
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T4-diff-3-1.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761 A = .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts. Rows of A/evidence-moved.md and the rows named in A/open-findings-t2.md (F9.1) are UNVERIFIED leads; do not accept a claim only because it appears there. Pin 2 is 6cc2e8291258e25d6fce531a72137ee8a7b0002e: read pin 2 text with git show and git grep -n, check every quoted fragment, line number and pull request credit (git blame at the pin) yourself. For AC checks of byte-equality run bash A/section-hashes.sh on the draft and compare with the D3 and D4 lines of A/draft-hashes.txt. Also check that each pull request credit follows one pull request per clause, that each GitHub fact carries its register row, and that every register row and claim-table row the diff changes has the cell count of its own table header (count pipes after removing each backslash-pipe).
Delta diff from the previous reviewed tree (empty on the first review): The delta diff from the last reviewed tree of the previous attempt (85c27c2e77d8027f5fda9327b3ce8b887ecf6943) to this reviewed tree is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T4-delta-3-1.diff; read it.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:560 anchor=6cc2e8291258e25d6fce531a72137ee8a7b0002e:src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1951 chk=n,y,n,n family=full-submit-runs fix=narrow "no Full Submit chain runs at pin 2" (also :570, :579, :601, :636, :1190, :1240, :1268) to: the claim and the coordinator's Handoff duty start none (WORKER-CONTRACT.md:337, handoff.py:622-623), while a by-hand orca_worktree.py launch --level full --submit still publishes a full-submit launch record (orca_worktree.py:1951, :2103), barred only by refs/claim.md:163 first=A1 origin=new: the wording says no Full Submit chain runs at pin 2, but the launch code at pin 2 accepts --submit with --level full and publishes a full-submit record
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:564 anchor=44e877319:src/superclaude/core/WORKER-CONTRACT.md:324 (the line is the brief's "Outward actions" line; line 314 is blank) chk=n,y,n,n family=baseline-label fix=change "baseline `:324`" (:564, :1214) and "baseline 314" (:647) to the pin 1 label (S-253) first=A1 origin=new: pin 1 line numbers are labelled baseline
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:294 anchor="escape any pipe character inside a table cell as `\|`" chk=n,n,n,y family=register-pipe-escape fix=in row S-265 write the fix-pass grep pattern as 'A5\|not-authorized\|amendment' so the row has 10 cell pipes like the register header (:28) covers="every edited or added register row keeps the register header's cell count" first=A2 origin=fix-induced: the fix pass added git grep -n -i -E 'A5|not-authorized|amendment' to the S-265 note with two unescaped pipes; the row has 16 pipes against the header's 10
Saved-probe re-check hit locations (may be empty): family full-submit-runs, hit lines in the draft:
560 570 575 579 598 601 608 611 626 627 631 636 638 1142 1150 1157 1167 1190 1210 1218 1233 1240 1245 1253 1263 1268
family baseline-label, hit lines in the draft and the feed: none
family register-pipe-escape, hit lines in the draft (bare pipes in list lines, which are not table rows): 560 1190; table rows with a bare pipe inside a quoted -E pattern: 282 (S-253, Task 7) and 1145 (unchanged from the start)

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
