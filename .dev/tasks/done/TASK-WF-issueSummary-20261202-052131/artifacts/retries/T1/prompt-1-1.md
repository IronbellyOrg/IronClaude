d1ba9a747edc88aae7366c0ddf386c19bf0d7922
Review one task for spec compliance.

Task brief: Task 1: Record the standing-coordinator launch surface and the four open points. Create `./artifacts/launch-surface.md` in this package (package dir: /home/coder/workspaces/worktrees/IronClaude/issue-725/.dev/tasks/to-do/TASK-WF-issueSummary-20261202-052131/). Search `src/superclaude/commands`, `src/superclaude/skills` and `src/superclaude/cli` for any builder that renders a coordinator's own initial or standing prompt (not a worker Task brief), and read `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (it assigns the standing coordinator session and prompt to the Coder template scope, name `COORD-<RepoName>`) and `docs/designs/orchestrator-mode.md` for any peer rule. For each real in-repo builder, record its path and the test file that checks its output. For the builder that lives outside this repository, record "Not known yet" with the reason (external code is outside this worker's access) instead of guessing a path. Also list the four open points (reliable peer discovery with today's `ORCH-<Repo>` name versus the target `COORD-<Repo>`, whether replies wake a waiting coordinator, held messages across permission modes, whether a hook can enforce the rule) as open, each with what was and was not verified.
AC ids:
T1.AC1: `./artifacts/launch-surface.md` names every in-repo coordinator-prompt builder with its test file, or states in one line that none exists in the repository; it names the five work-agent files of the Constraints as not coordinator builders.
T1.AC2: The external standing-coordinator builder is recorded as "Not known yet" (or its real path when found), never as covered.
T1.AC3: The four open points appear as open findings; no naming, wait time, wake-up, permission-mode or hook behavior is decided.
Global constraints: Text and tests only; no session-discovery command, fixed wait duration, wake-up guarantee, permission-mode behavior or hook is invented; those four points stay open research. Cross-project supervision stays unchanged. A work-agent brief or issue launch prompt is not a standing-coordinator prompt and must not be edited or tested as launch coverage: `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` and its `templates/launch-prompt.md`.
Start sha: d1ba9a747edc88aae7366c0ddf386c19bf0d7922
Diff against the start snapshot: New untracked file (full contents): /home/coder/workspaces/worktrees/IronClaude/issue-725/.dev/tasks/to-do/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md . No other file changed. Codegraph context: index_state: fresh, checked_at: 2026-12-02T06:03:16Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-725, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-725. Call codegraph only when index_state: fresh, never to widen scope. Q2b: no source symbol changed (no dependents).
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
