f4edc3b7ac345da8ff48616021dcea69602114ea
Review one task for spec compliance.

Task brief: ## Task 6: Read the other moved items, pull requests 933, 937, 945, 948 and 952, and issues 766, 442, 825 and 468
The full task text is in the plan file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md, lines 102 to 115 (the heading above to the line before the next heading); read it there. Writes: `register`, `./artifacts/evidence-other.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.
Its acceptance criteria, with their ids in source order:
T6.AC1: `./artifacts/evidence-other.md` has a record for each of #933, #937, #945, #948, #952, #766, #442, #825 and #468 and, for each draft passage that cites one of them, whether it is still true with the draft sentence and the new fact quoted.
T6.AC2: The record for #933 states, with the quoted contract text at the pin, whether the neighbour mark of #901 for gap 12 stands.
T6.AC3: The register has rows for #933, #937, #945, #948 and #952 and no source has two rows.
T6.AC4: Every gap-N section is byte-equal to its `T1` hash.
Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 29 of /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/TASK-WF-revisionRequest2-20261130-223045.md (it is the only constraint section; the plan has no out-of-scope or non-goal section)
Start sha: f4edc3b7ac345da8ff48616021dcea69602114ea
Diff against the start snapshot: the full diff is in the file /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/review-inputs/T6-diff-1-2.txt (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths; untracked files appear as new files). Read it. The files themselves are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-761
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-other.md b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-other.md
index 48b8d5263..31daad9f7 100644
--- a/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-other.md
+++ b/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-other.md
@@ -1,6 +1,6 @@
 # Evidence for the other moved items at the pin (Task 6)
 
-Pin: `02076ed80ce47ac078d15bfacec47827b6722953` (register row S-253); baseline `44e877319`. In every command below `<pin>` stands for `02076ed80ce47ac078d15bfacec47827b6722953`, and for the commands written for one number `<n>` or `<c>` the line says which values were run. Every `path:line` below is at the pin unless it says "baseline". Register rows: #933 is S-174, #937 S-240, #945 S-244, #948 S-246, #952 S-249, #766 S-113, #442 S-137, #825 S-147, #468 S-235, and #901 (read because gap 12 cites it with #933) S-69; every one of these sources already has a row, so this task adds no row. All reads ran between 2026-12-01T01:27:06Z and 01:45:17Z (`date -u` before and after each call). Every command quoted below was run at least twice, the last time as written between 01:44:16Z and 01:45:17Z, before this file got its final form; each run printed what is quoted (a command that prints a whole body or diff was compared by size, or with `diff` against the first output). Most git commands ran inside read-only batch scripts that call `git` with the arguments as quoted. No live run was made and no test was run: test lines are read, not run. One more read, a `gh api graphql` query for the closing source of #442 at 01:27:57Z, names the repository inside the query and not in a `repos/IronbellyOrg/...` path, so nothing below rests on it.
+Pin: `02076ed80ce47ac078d15bfacec47827b6722953` (register row S-253); baseline `44e877319`. In every command below `<pin>` stands for `02076ed80ce47ac078d15bfacec47827b6722953`, and for the commands written for one number `<n>` or `<c>` the line says which values were run. Every `path:line` below is at the pin unless it says "baseline". Register rows: #933 is S-174, #937 S-240, #945 S-244, #948 S-246, #952 S-249, #766 S-113, #442 S-137, #825 S-147, #468 S-235, and #901 (read because gap 12 cites it with #933) S-69; every one of these sources already has a row, so this task adds no row. All reads ran between 2026-12-01T01:27:06Z and 01:45:17Z (`date -u` before and after each call). Every command quoted below was run at least twice, the last time as written between 01:44:16Z and 01:45:17Z, before this file got its final form; each run printed what is quoted (a command that prints a whole body or diff was compared by size, or with `diff` against the first output). Most git commands ran inside read-only batch scripts that call `git` with the arguments as quoted. No live run was made and no test was run: test lines are read, not run. One more read, a `gh api graphql` query for the closing source of #442 at 01:27:57Z, names the repository inside the query and not in a `repos/IronbellyOrg/...` path. That form is not one of the three the plan's Constraints list (`--repo IronbellyOrg/<repo>`, a `repos/IronbellyOrg/<repo>/...` path, `--owner IronbellyOrg`), so it breaches that rule as written. It was read-only and its text was not kept; nothing below rests on it, because every statement about #442 (R-12) rests on the REST reads quoted there. The breach is reported to the supervising session in the run summary, and no later task uses a graphql query.
 
 ## Reads
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-other.md:3 anchor="Every `gh` call names its repository (`--repo IronbellyOrg/<repo>`, a `repos/IronbellyOrg/<repo>/...` path, or `--owner IronbellyOrg`)" chk=n,n,n,y family=gh-call-form fix=record the breach for Clay and use only the REST forms in later tasks first=A1 origin=new: the executor ran one read-only gh api graphql query about #442 that names the repository inside the query text, a form outside the three the Constraints list; no evidence rests on it (R-12 rests on REST GETs, re-run by the reviewer with equal output).
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/ev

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
