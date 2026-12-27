65c00886f274683ce96cc45e728b9b03539d63b4
Review one task for spec compliance.

Task brief: T7 "Update the current documents that describe the plugin copy" (CLAUDE.md lines 116 and 186 but not 84; README.md; PROJECT_INDEX.md; the README files under src/superclaude/; delete docs/developer-guide/plugin-mirror.md and its links; update the developer guide, agent-dispositions.md, codegraph-integration.md, review-severity-rule.md, test-suite-and-ci.md, technical-architecture.md (note only), docs/reference/model-aliases.md, docs/testing/release/README.md, docs/user-guide/commands.md). T7.AC1: plugin-drift.md is gone and the CLAUDE.md routing-guide sentence no longer requires a plugin copy. T7.AC2: ./artifacts/t7-refs.md records the reference search for plugin-mirror.md, each hit updated or explained. T7.AC3: make sync-dev && make verify-sync exits 0. T7.AC4: uv run pytest tests/core tests/docs tests/commands -q passes. T7.AC5: Start state: none, launch path unchanged: CLAUDE.md:186. Evidence files are under .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/ (t7-refs.md, t8-checks.md holds the hosted and local check results). Since this task finished, the development branch was joined into this branch: it deleted PROJECT_INDEX.md and the root agents/ and commands/ folders, so their absence now is not this task's doing.
Global constraints: do not edit the protected CLAUDE.md rule section (line 84); do not touch root `agents/`, `commands/`, `skills/`, `.claude-plugin/plugin.json` or historical records; file no follow-up issue.
Start sha: 65c00886f274683ce96cc45e728b9b03539d63b4
Diff against the start snapshot: read /home/coder/workspaces/worktrees/IronClaude/issue-1786/.dev/evidence/TASK-WF-issueSummary-20261227-091912/t7-redo-diff.md as needed (it also holds later changes joined in from the development branch).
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
