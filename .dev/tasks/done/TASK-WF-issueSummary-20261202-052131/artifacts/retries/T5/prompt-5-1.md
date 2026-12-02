0df7667824045743f8dd305a03d9145b32dee1ac
Review one task for spec compliance.

Task brief: Task 5: Put the peer-first rule into the real standing-coordinator launch prompts. Write `./artifacts/coordinator-launch-text.md` (package dir /home/coder/workspaces/worktrees/IronClaude/issue-725/.dev/tasks/to-do/TASK-WF-issueSummary-20261202-052131/): the exact MUST-worded block (the six rules, the question template and the receiving-side sentence, matching the worker contract wording of Task 2, in `src/superclaude/core/WORKER-CONTRACT.md` section WC-18) that every standing-coordinator prompt must carry, with a pointer to `~/.claude/WORKER-CONTRACT.md` for the full rule. For each in-repo coordinator-prompt builder that `./artifacts/launch-surface.md` (Task 1) records, add the same block to its template or renderer and its output. For the external Coder-template builder, the artifact is the hand-off text and states plainly that launch coverage for that builder is not claimed until its owner applies it. Do not edit the work-agent files listed in the Constraints.
AC ids:
T5.AC1: `./artifacts/coordinator-launch-text.md` exists and its block contains every one of the six rules and the template and the refusal sentence, copied from the Task 2 text.
T5.AC2: Every in-repo builder named in `./artifacts/launch-surface.md` now produces prompt text containing the block; if none exists, `./artifacts/launch-surface.md` says so and no source file is edited for this task.
T5.AC3: No file in the Constraints work-agent list changed (`git diff --stat` shows none of them).
Global constraints: Text and tests only; no session-discovery command, fixed wait duration, wake-up guarantee, permission-mode behavior or hook is invented. Cross-project supervision stays unchanged. A work-agent brief or issue launch prompt is not a standing-coordinator prompt and must not be edited or tested as launch coverage: `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` and its `templates/launch-prompt.md`.
Start sha: 0df7667824045743f8dd305a03d9145b32dee1ac
Diff against the start snapshot: new untracked file (full contents): /home/coder/workspaces/worktrees/IronClaude/issue-725/.dev/tasks/to-do/TASK-WF-issueSummary-20261202-052131/artifacts/coordinator-launch-text.md . Compare it against WC-18 in src/superclaude/core/WORKER-CONTRACT.md and against ./artifacts/launch-surface.md in the same package. Check also with `git diff --stat 0df7667824045743f8dd305a03d9145b32dee1ac` (read-only) that no source file changed. Codegraph context: index_state: fresh, checked_at: 2026-12-02T06:03:16Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-725, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-725. Call codegraph only when index_state: fresh, never to widen scope. Q2b: no source symbol changed.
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
