1f12d44c173a6af84651003e1955f7b734151b6a
Review one task for spec compliance.

Task brief: Task 11 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 11: Write the release command and its test", plan lines 172-182; read them). Work asked: create `src/superclaude/commands/release.md` (target 95 lines, ceiling 100; the builder's file is 84), modelled on `src/superclaude/commands/closeout.md` (frontmatter, options table, STOP-rules-before-activation shape). Usage `/sc:release <X.Y.Z> [--check]` with the version as `X.Y.Z` and no `v`; a bad value prints the usage only, before the skill starts, with no result block; `--check` runs `state` and, only in NO_PR or PR_OPEN, `before`, and prints the block with `status: checked`. It lists no `--record`, `--unattended`, `--repo`, `--no-tag`, `--dry-run` or `--yes`, has no unattended section, states never-as-worker, carries the `DECISION NEEDED:` line, and ends its Activation section with `Skill sc:release-protocol` (the builder mirrors closeout: the `> Skill sc:release-protocol` line, then the "Do NOT proceed" sentence and the skill paths; judge whether that satisfies the plan). Create `tests/commands/test_release_command.py` modelled on `tests/commands/test_closeout_command.py`. Design: `.dev/designs/20261210-release/design.md` sections 3 and 14 (untracked, read-only). Do not require a plugin mirror (design section 16, cut 16).
AC ids in bullet order:
T11.AC1: `uv run pytest tests/commands/test_release_command.py` passes: frontmatter fields, options table with exactly the version and `--check`, no forbidden option, STOP rules before Activation, at most 100 lines, activation names the skill, `DECISION NEEDED:` present, no unattended section.
T11.AC2: The command names no `src/superclaude/` path and no write verb.
T11.AC3: `make lint-architecture` exits 0 now that the skill and its command both exist, and `uv run pytest tests/skills/test_turn_end_marker.py` passes with `release.md` and `result.md` in place.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 1f12d44c173a6af84651003e1955f7b734151b6a
Diff against the start snapshot: Both files are new and untracked: `src/superclaude/commands/release.md` and `tests/commands/test_release_command.py` (neither exists in the start snapshot tree 1f12d44c173a6af84651003e1955f7b734151b6a). Read them in full. You may run read-only commands and the tests (no edits, no git writes): `uv run pytest tests/commands/test_release_command.py -q`, `make lint-architecture` (prints a summary, 5 warnings that name other commands are expected), `uv run pytest tests/skills/test_turn_end_marker.py -q`. Judge the command text against the skill `src/superclaude/skills/sc-release-protocol/SKILL.md` and the script for faithfulness. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
