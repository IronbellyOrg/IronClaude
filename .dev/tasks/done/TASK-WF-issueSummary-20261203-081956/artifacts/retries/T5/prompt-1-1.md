373be37b69ee237ede276885b6eda3511feaf90b
Review one task for spec compliance.

Task brief: Task 5 (id T5): Draft the Coder launch-prompt follow-up. Depends on Task 2 (complete). Write `./artifacts/coder-launch-prompt-followup.md` in this package (package path `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081956/`): a ready-to-file issue body for the Coder repository that asks `templates/VSCode-AIDev02/image/bin/coordinator-ensure` to make the coordinator's launch prompt call the `sc-coordinator-protocol` skill first (so Wave 0 runs), states that a launch prompt that skips the skill leaves the guide unloaded, links issue 785 on `IronbellyOrg/IronClaude`, and says the Coder file path comes from the issue comment of 2026-12-02 and was not checked from this repository. It follows the section headings of `~/.claude/ISSUE-HANDOFF.md` (read the template, fill every section in this file). The worker does not file it: the coordinator does, so filing stays an open step.
AC ids:
T5.AC1: `./artifacts/coder-launch-prompt-followup.md` exists, fills every section of the handoff template, names the skill `sc-coordinator-protocol`, and carries no `.claude/` path as something to stage.
T5.AC2: The final chat report and the result file list this path and say the follow-up is drafted, not filed.
Global constraints: Do not touch the Coder repository, and do not create or comment on a GitHub issue: the follow-up is drafted as a file for the coordinator to file. Do not edit `src/superclaude/core/WORKER-CONTRACT.md` or `src/superclaude/hooks/scripts/launch-level-guard.sh`. Edit distributable primitives under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. No copy, excerpt or paraphrase of Orca's guide is stored under `src/superclaude/skills/sc-coordinator-protocol/` or `tests/`.
Start sha: 373be37b69ee237ede276885b6eda3511feaf90b
Diff against the start snapshot: One new untracked file, the only file changed by this task: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081956/artifacts/coder-launch-prompt-followup.md` (read it from disk at that path; its full contents are the diff). The headings of the handoff template (`/home/coder/.claude/ISSUE-HANDOFF.md`) are `## What was tried`, `## Relevant files and links`, `## Done when` and `## Who it is for`. Evidence for T5.AC2: the orchestrator wrote the result file `.dev/issues/785/result.md` now (its `artifacts:` line lists the follow-up path; the file is rewritten at the end of the run), and the final chat report is written after every other step, so that half is a statement the orchestrator makes at the end and is not part of this diff. Codegraph context: index_state: unresolved; checked_at: 2026-12-03T08:26Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-785; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-785. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none.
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
