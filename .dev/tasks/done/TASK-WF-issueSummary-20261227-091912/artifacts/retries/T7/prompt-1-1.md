65c00886f274683ce96cc45e728b9b03539d63b4
Review one task for spec compliance.

Task brief: T7 "Update the current documents that describe the plugin copy". Edit so each says what is true now: `CLAUDE.md` (line 116 target list; line 186 routing-guide copy sentence; not line 84), `README.md` (lines 183 and 202), `PROJECT_INDEX.md` (line 26), the README files under `src/superclaude/agents/`, `commands/`, `hooks/` and `scripts/` (the hooks and scripts ones must name `src/superclaude/` as the place to edit); delete `docs/developer-guide/plugin-mirror.md` and its links in `docs/developer-guide/README.md` and `documentation-index.md`; update `SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, `agent-dispositions.md` (the plugin-copy column), `codegraph-integration.md`, `review-severity-rule.md` (row h), `test-suite-and-ci.md` and `technical-architecture.md` (only the note near line 625; the archived four-backtick block is checksum-locked and stays unchanged) in the same folder; also `docs/reference/model-aliases.md`, `docs/testing/release/README.md` and `docs/user-guide/commands.md`. Covers REQ-1786008, REQ-1786002.
T7.AC1: `docs/testing/release/plugin-drift.md` is gone and the `CLAUDE.md` routing-guide sentence no longer requires a plugin copy.
T7.AC2: before deleting `plugin-mirror.md`, ./artifacts/t7-refs.md records `git grep -n -F 'plugin-mirror.md' -- . ':!.dev' ':!.claude-audit'`, and each hit is updated or explained.
T7.AC3: `make sync-dev && make verify-sync` exits 0 (parent run: both exit 0).
T7.AC4: `uv run pytest tests/core tests/docs tests/commands -q` passes, including the pinned `CLAUDE.md` sections (parent run with two further test files: 1344 passed, 3 skipped).
T7.AC5: Start state: none, launch path unchanged: CLAUDE.md:186.
Evidence files are under .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/.
Global constraints: do not edit the protected CLAUDE.md rule section about hardcoded source paths (line 84); do not touch the root `agents/`, `commands/`, `skills/` folders, `.claude-plugin/plugin.json` or historical records (`CHANGELOG.md`, `docs/testing/v*`, `docs/testing/master-*`, `docs/designs/`, `docs/architecture/`, `docs/generated/`, `docs/memory/`); file no follow-up issue.
Start sha: 65c00886f274683ce96cc45e728b9b03539d63b4
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/t7-diff.md (about 107 KB; read it in pieces). It includes a one-line docstring correction in tests/docs/test_watcher_docs_wording.py. Codegraph context: index_state: fresh; checked_at: 2026-12-27T09:11:00Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1786. call codegraph only when index_state: fresh, never to widen scope.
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
