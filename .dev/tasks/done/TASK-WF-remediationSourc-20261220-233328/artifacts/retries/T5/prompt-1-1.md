9e2cbd495bcfa4daa9861c73c1053dfcf009668f
Review one task for spec compliance.

Task brief: Task 5: State in the engine guide that a tracked report is never removed. In docs/developer-guide/sweep-engine.md, at the sentence that says a tick on the default folder trims old reports but keeps the newest pair (around line 69, `keep_newest` and `_trim_history` in `sweep/commands.py`), add one sentence saying a report that git tracks is never removed, and that a failed tracked-list read leaves every old report in place with one stderr line; the same sentence states the accepted risk that an inherited `GIT_INDEX_FILE` or an absolute `GIT_DIR` can make the tracked list read as empty, with no production-code change. Do not edit the other guides that repeat "deletes its own reports older than one hour" (docs/user-guide/observer.md, docs/user-guide/commands.md, docs/user-guide/cli-groups.md, docs/user-guide/orchestrator-mode.md).
Acceptance criteria:
- T5.AC1: docs/developer-guide/sweep-engine.md holds one added sentence that names the tracked-file rule and the fail-safe, next to the existing `keep_newest` sentence.
- T5.AC2: No other documentation file is changed.
Global constraints: Change only the files named in the tasks: `src/superclaude/cli/sweep/commands.py`, the sweep tests named in the plan, and `docs/developer-guide/sweep-engine.md`. Leave the four committed reports under `.dev/sweeps/` in place; do not move, delete or untrack them. Add no git argument: `probes.ALLOWED_GIT` and its pinned tests stay unchanged.
Start sha: 9e2cbd495bcfa4daa9861c73c1053dfcf009668f
Diff against the start snapshot: one changed line, line 69 of /home/coder/workspaces/worktrees/IronClaude/issue-1278/docs/developer-guide/sweep-engine.md (read the file from disk; compare with `git diff HEAD -- docs/` run by you if you can, or with the sentence before and after the added text). The added text, inserted right after "(`keep_newest`, `_trim_history` in `sweep/commands.py`)." and before "The state of this rule is `publish.json`...", is: "The trim never removes a report that git tracks (it reads `git ls-files -z` in the report folder once, before the first deletion, and if that read fails it removes nothing more and writes one stderr line), with the accepted risk that an inherited `GIT_INDEX_FILE` or an absolute `GIT_DIR` can make that list read as empty and no production code guards against it." No other docs file changed since the start snapshot (the working tree shows only the Task 1 to 4 files besides this one).
Codegraph context: index_state: fresh, checked_at: 2026-12-20T23:40:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1278, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1278. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none; no test reads this file. The behaviour the sentence describes is `_trim_history` in src/superclaude/cli/sweep/commands.py (the tracked list is read at the first would-be deletion and a GitCallFailed stops further removal with one line); verify the sentence against it.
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
