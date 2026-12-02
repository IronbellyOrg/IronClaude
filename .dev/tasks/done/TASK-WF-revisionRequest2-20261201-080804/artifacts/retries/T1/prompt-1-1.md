df4ad7f3023f9e0bd54fcc9318c365ff0834d043
Review one task for spec compliance.

Task brief: ## Task 1: Set up this package's artifacts, take pin 2, fast-forward the branch and list the moved cited paths
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md, lines 35 to 46 (the heading above to the line before the next heading); read it there. Writes: `header`, `./artifacts/section-hashes.sh`, `./artifacts/draft-hashes.txt`, `./artifacts/change-feed.md`, `./artifacts/moved-cited-paths.md`.
Its acceptance criteria, with their ids in source order:
T1.AC1: `./artifacts/draft-hashes.txt` holds `T0` to `T14` unchanged and a `D1` line equal to the script's output on the draft as it now stands; the other 25 sections of `D1` equal those of `T14`.
T1.AC2: `./artifacts/moved-cited-paths.md` names pin 2, the commit and file counts, and one row for every path of the intersection with its commits, pull requests and citing sections; it includes `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/skills/sc-issue-protocol/refs/claim.md` with their citing gap sections.
T1.AC3: `git rev-parse HEAD` equals pin 2, `git log origin/integration..HEAD` prints nothing, `git diff --cached --name-only` lists only paths under `.dev/tasks/`, and the draft is not staged or committed.
T1.AC4: The `header` section holds the two new lines and its status line is byte-equal to the original.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 32 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/TASK-WF-revisionRequest2-20261201-080804.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: df4ad7f3023f9e0bd54fcc9318c365ff0834d043
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/review-inputs/T1-diff-1-1.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761 Files that the task copied byte for byte from the old plan's artifacts folder (`.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/`) are left out of the diff file to keep it small: `section-hashes.sh`, `changed-cited-files.tsv`, `evidence-891.md`, `evidence-698.md`, `evidence-other.md`, `new-sources-screen.md`, `register-recompare.tsv`, `owner-addition-mc05.md`, `t15-stop-cited-paths-moved.md`; the two copied files that the task then added to (`change-feed.md`, `draft-hashes.txt`) are left out as well; the package's `old-plan.md`, `plan.diff`, `prior-findings.md` and `revision-log.md` are workflow files, not task output. The current files are in `/home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/` and you may compare them with the old ones (read-only `cmp`, `diff`, `tail`, `wc`, `git` and the hash script are fine). The start tree has no `change-feed.md` or `draft-hashes.txt` in the package, so read their current content directly.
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
