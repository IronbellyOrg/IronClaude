dcde2cf5e2eca8b10803ce691823831ecac2021f
Review one task for spec compliance.

Task brief: 
Create `.dev/issues/916/reflect-per-call-model-note.md`. Read `src/superclaude/skills/sc-reflect-protocol/SKILL.md` around section 7.1 (reviewer composition, where `reflect-reviewer` is started with a per-call model class from a rotation table) and section 11.3 (blind calibration, where a model class is picked for `confidence-calibrator` by a rule), `.dev/issues/916/caller-override-inventory-tiers.md`, and `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` around the line that starts `reflect-reviewer`. The note states, with the file and line number of each passage read from the live file:
- what is documented: the section 7.1 rotation table gives each reviewer a model class, and the section 11.3 rule picks the calibrator's class from the classes the reviewers do not use;
- what is UNVERIFIED: the literal Agent-call argument for `confidence-calibrator` is not written in these files (the inventory says so); the statement that the `/sc:workflow` re-review path starts `reflect-reviewer` with no model rests on a passage that names `reflect-reviewer` and no model, so it is a reading of that passage, not an observed run;
- that a per-call model beats the agent file's `model:` line, so where a per-call model is passed, `claude-gw-tier1b` does not apply on that path, and that `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` together with `CLAUDE_CODE_SUBAGENT_MODEL` overrides every agent file and cannot be inventoried from the repository;
- that this is a design choice of the reflect protocol (heterogeneous reviewer classes, a calibrator class disjoint from the reviewers), not stale text, that changing it would change reflect's behaviour, and that it is therefore left unchanged here;
- the one question for the owner: whether reflect should keep passing a per-call model for these two agents, or leave the choice to the agent file.
The note is written for the pull request description to quote. The reflect `SKILL.md` is not edited.

Acceptance criteria:
- T5.AC1: `.dev/issues/916/reflect-per-call-model-note.md` exists, cites `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 and section 11.3 each with a line number that matches the live file, carries the word UNVERIFIED on the two statements named above, names `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`, and ends with the single owner question.
- T5.AC2: `git diff --stat` for `src/superclaude/skills/sc-reflect-protocol/SKILL.md` is empty and no file under `src/superclaude/agents/` or `plugins/superclaude/` changed in this plan.
Global constraints: 
- Edit only: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, `src/superclaude/commands/cleanup-audit.md`, `tests/skills/test_model_alias_policy.py`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and `.dev/issues/916/` for evidence. The only other copies of these texts are the gitignored `.claude/` mirror (refreshed by `make sync-dev`) and an installed copy under `.venv/`, which is never edited; Task 1 records a search of `plugins/superclaude` for the three texts before any edit.
- Do not touch any file under `src/superclaude/agents/` or `plugins/superclaude/`, any `model:`, `effort:`, `tools:` or `permissionMode:` line, or `src/superclaude/skills/sc-reflect-protocol/SKILL.md`.
- No picker id (for example `claude-gw-tier1b`) and no undated native model id (for example `claude-sonnet-5-5`) is written into the cleanup-audit files or the developer guide. For the cleanup-audit files `test_tier_ids_appear_only_in_allowed_paths` enforces this (they sit under `src/superclaude/skills` and `src/superclaude/commands`). It does not scan `docs/`, so for the developer guide Task 4 carries its own search.
- This branch is `clayphi/issue-916-docs`, local only. Nothing is pushed, no pull request is opened and nothing is merged until pull request 1020 is merged; the branch `clayphi/issue-916-tiers` is not modified.
- This plan's run does not commit. `/sc:implement` archives the package after the last task and does not commit unless `--commit-tasks` is typed (the repository copy of the skill has that flag, the installed copy in the user's home folder does not). The agent commits afterwards on `clayphi/issue-916-docs`, staging `.dev/tasks`, the six edited files and `.dev/issues/916` and nothing under `.claude/` except `.claude/settings.json`, and pushes nothing.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run --with ruff==0.15.20 pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason that has nothing to do with this change, and `.venv` has no `ruff` module for tests that call `python -m ruff`. `pyproject.toml` pins `ruff==0.15.20` because format output changes between versions; the `ruff` on the path is a different version, so every ruff command of this plan is `uv run --with ruff==0.15.20 ruff ...`.
- A search for covering tests always carries `--include='*.py'`, so a `.json` fixture or a `.pyc` file is never passed to pytest (pytest exits with code 4 on a path it cannot collect).
- Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` writes there and `make verify-sync` must pass.
Start sha: dcde2cf5e2eca8b10803ce691823831ecac2021f
Diff against the start snapshot: diff --git a/.dev/issues/916/reflect-per-call-model-note.md b/.dev/issues/916/reflect-per-call-model-note.md
new file mode 100644
index 000000000..6ced3fc0b
--- /dev/null
+++ b/.dev/issues/916/reflect-per-call-model-note.md
@@ -0,0 +1,25 @@
+# Issue 916 follow-up: reflect's per-call model choices (owner decision, no edit made)
+
+Date: 2026-12-01. Written for the pull request description to quote. The reflect protocol (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`) is not edited by this follow-up.
+
+## What the protocol documents
+
+- Section 7.1 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:631`, "Reviewer composition rules"): "All reviewers are spawned as the fixed read-only `reflect-reviewer` agent-type" (`:633`), and the rotation table directly below gives each reviewer a model class: `sonnet, haiku` for two reviewers (`:641`), `sonnet, haiku`, then a third class or `opus`, for three (`:642`), and `sonnet, haiku, opus` with `--strategy enterprise` (`:643`).
+- Section 11.3 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219`, "Blind calibration"): the calibrator's class is chosen by a rule, `calibrator_model_class ∈ {opus, sonnet, haiku, qwen, kimi, deepseek} \ reviewer_model_classes` (`:1227`), so it differs from every reviewer's class when it can.
+
+## What is UNVERIFIED
+
+- UNVERIFIED: the literal Agent-call argument for `confidence-calibrator`. Neither section writes an Agent call with a `model` argument; the inventory says so (`.dev/issues/916/caller-override-inventory-tiers.md:17`, "The literal Agent-call argument is not written in these files: UNVERIFIED"). The same file records that one run of reflect on 2026-12-01 started its calibrators with `model: opus` (same line), which is one observed run, not a rule of the text.
+- UNVERIFIED: the statement that the `/sc:workflow` re-review path starts `reflect-reviewer` with no model, so that the new `claude-gw-tier1b` line applies there (`.dev/issues/916/caller-override-inventory-tiers.md:24`). It is a reading of `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:71` ("Agent type `reflect-reviewer`, started with the Agent tool, read-only"), a line that names the agent and says nothing about a model; no run was observed.
+
+## What a per-call model does
+
+A per-call model beats the agent file's `model:` line (Claude Code sub-agents documentation, "Model resolution order", as recorded in `.dev/issues/916/caller-override-inventory-tiers.md:34`). So wherever reflect passes a model for `reflect-reviewer` or `confidence-calibrator`, `claude-gw-tier1b` does not apply on that path. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`, set together with `CLAUDE_CODE_SUBAGENT_MODEL`, overrides every agent file and every per-call model for a person who sets it, and the repository cannot inventory that (`.dev/issues/916/caller-override-inventory-tiers.md:34`).
+
+## Why nothing was changed
+
+This is a design choice of the reflect protocol, not stale text: reviewers on different model classes and a calibrator class that differs from them are the mechanisms that stop one model's bias from stacking (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:633` and `:1219`). Changing it would change reflect's behaviour (which models review and calibrate), so this follow-up, which changes text only, leaves both sections as they are.
+
+## Question for the owner
+
+Should reflect keep passing a per-call model for `reflect-reviewer` and `confidence-calibrator` (the reviewer and calibrator classes stay heterogeneous, and tier 1b does not apply on those paths), or should it leave the model to each agent file (both agents then run on tier 1b unless the person's environment overrides it, and the heterogeneity rules of sections 7.1 and 11.3 need another way to be met)?
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t5-unchanged.txt b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t5-unchanged.txt
new file mode 100644
index 000000000..858261042
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t5-unchanged.txt
@@ -0,0 +1,6 @@
+git diff --stat -- src/superclaude/skills/sc-reflect-protocol/SKILL.md (output follows, empty = unchanged):
+[end]
+git diff --stat HEAD -- src/superclaude/agents plugins/superclaude (output follows, empty = unchanged):
+[end]
+git status --short -- src/superclaude/agents plugins/superclaude src/superclaude/skills/sc-reflect-protocol (output follows):
+[end]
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
