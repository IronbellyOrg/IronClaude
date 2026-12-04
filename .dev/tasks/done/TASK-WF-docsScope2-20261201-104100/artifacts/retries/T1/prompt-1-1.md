231e8f75e60ac52413a01a223a58f9b6e03186e7
Review one task for spec compliance.

Task brief: 
Before editing, search `plugins/superclaude` for the three texts this plan edits: `grep -rlE "files that pin a picker ID|Uses Sonnet agents|read by Claude Code as an alias" plugins/superclaude`; record the output in `./artifacts/t1-plugin-mirrors.txt`. Then edit the paragraph of `src/superclaude/skills/sc-issue-protocol/refs/tiers.md` that begins "Within the scope of `tests/skills/test_model_alias_policy.py`, the issue workers and the issue judges are the files that pin a picker ID" (line 68 at the time of writing; locate it by that text). First read `tests/skills/test_model_alias_policy.py` (`ISSUE_WORKER_PINS`, `OWNER_MODEL_PINS`, `test_frontmatter_model_is_an_alias_when_present`, `test_every_agent_has_an_explicit_model_outcome`, `test_cleanup_audit_docs_match_the_audit_scanner_pin`, and the rule for ordinary agents in `_model_allowed`) and the `model:` lines of the agent files. Rewrite the paragraph so it states only what the test enforces, then, in a separate sentence, what is only true today:
- Enforced by the test: exact picker-id pins for the six issue workers and judges; `opus` for the two owner exceptions `auggie-reviewer` and `eval-suite-author`; `claude-gw-tier1b` for `audit-scanner`; an explicit `model:` outcome in every agent file; skills and commands name an alias only; an ordinary agent may name an alias, `inherit`, a known tier picker id or the picker id of any non-image gateway model.
- True today, not enforced: the other 11 agents named in `./source.md` (audit-analyzer, audit-comparator, audit-consolidator, audit-validator, confidence-calibrator, eval-docs-loader, eval-run-reporter, evidence-validator, reflect-reviewer, reuse-auditor, workflow-reviser) pin `claude-gw-tier1b`, and the other agent files say `inherit`. The paragraph names these groups and gives no counts, so it does not go stale when an agent is added.
Keep the rest of the file as it is. Run `make sync-dev` after the edit.

Acceptance criteria:
- T1.AC1: The paragraph in `src/superclaude/skills/sc-issue-protocol/refs/tiers.md` has an enforced part and a true-today part as listed above, and no longer says that only the issue workers and judges pin a picker ID. `./artifacts/t1-rules-vs-test.md` lists each rule the paragraph credits to the test next to the test function or line that enforces it; a rule with no test behind it is not in the enforced part.
- T1.AC2: `grep -h "^model:" src/superclaude/agents/*.md | sort | uniq -c` prints exactly 14 `model: claude-gw-tier1b` (the 12 moved agents plus `issue-worker-t1` and `issue-judge-t1`), 2 `model: claude-gw-tier2`, 2 `model: claude-gw-tier2b`, 2 `model: opus` and 32 `model: inherit`; the output is saved in `./artifacts/t1-model-lines.txt` with the sentence "14 = 12 moved agents + issue-worker-t1 + issue-judge-t1", and the counts are recomputed, not copied, if the branch has been rebased since this plan was written.
- T1.AC3: `grep -l "^model: claude-gw-tier1b" src/superclaude/agents/*.md` lists exactly the 12 agents named in `./source.md` plus `issue-worker-t1.md` and `issue-judge-t1.md`; the list is saved in `./artifacts/t1-tier1b-files.txt`, and the paragraph's true-today sentence names the 11 of them that the test does not pin (every one of the 12 except `audit-scanner`).
- T1.AC4: `./artifacts/t1-plugin-mirrors.txt` is empty (no copy of any of the three texts under `plugins/superclaude`).
- T1.AC5: The tests that read this file pass: every `tests/skills/test_issue_*.py` file, `tests/skills/test_model_alias_policy.py`, and the files listed by `grep -rl --include='*.py' -e "refs/tiers" -e "tiers.md" -e "sc-issue-protocol" tests`, run with the settings of the Constraints, with the result in `./artifacts/t1-tests.log`. That set includes `tests/skills/test_issue_protocol.py`, which scans the whole skill folder for source-tree paths, so the paragraph names no `src/superclaude/agents/...` path as an allow-list key.
- T1.AC6: `make verify-sync` passes after `make sync-dev`, so the ignored `.claude/` copy of `refs/tiers.md` equals the source.
Global constraints: 
- Edit only: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, `src/superclaude/commands/cleanup-audit.md`, `tests/skills/test_model_alias_policy.py`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and `.dev/issues/916/` for evidence. The only other copies of these texts are the gitignored `.claude/` mirror (refreshed by `make sync-dev`) and an installed copy under `.venv/`, which is never edited; Task 1 records a search of `plugins/superclaude` for the three texts before any edit.
- Do not touch any file under `src/superclaude/agents/` or `plugins/superclaude/`, any `model:`, `effort:`, `tools:` or `permissionMode:` line, or `src/superclaude/skills/sc-reflect-protocol/SKILL.md`.
- No picker id (for example `claude-gw-tier1b`) and no undated native model id (for example `claude-sonnet-5-5`) is written into the cleanup-audit files or the developer guide. For the cleanup-audit files `test_tier_ids_appear_only_in_allowed_paths` enforces this (they sit under `src/superclaude/skills` and `src/superclaude/commands`). It does not scan `docs/`, so for the developer guide Task 4 carries its own search.
- This branch is `clayphi/issue-916-docs`, local only. Nothing is pushed, no pull request is opened and nothing is merged until pull request 1020 is merged; the branch `clayphi/issue-916-tiers` is not modified.
- This plan's run does not commit. `/sc:implement` archives the package after the last task and does not commit unless `--commit-tasks` is typed (the repository copy of the skill has that flag, the installed copy in the user's home folder does not). The agent commits afterwards on `clayphi/issue-916-docs`, staging `.dev/tasks`, the six edited files and `.dev/issues/916` and nothing under `.claude/` except `.claude/settings.json`, and pushes nothing.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run --with ruff==0.15.20 pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason that has nothing to do with this change, and `.venv` has no `ruff` module for tests that call `python -m ruff`. `pyproject.toml` pins `ruff==0.15.20` because format output changes between versions; the `ruff` on the path is a different version, so every ruff command of this plan is `uv run --with ruff==0.15.20 ruff ...`.
- A search for covering tests always carries `--include='*.py'`, so a `.json` fixture or a `.pyc` file is never passed to pytest (pytest exits with code 4 on a path it cannot collect).
- Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` writes there and `make verify-sync` must pass.
Start sha: 231e8f75e60ac52413a01a223a58f9b6e03186e7
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/tiers.md b/src/superclaude/skills/sc-issue-protocol/refs/tiers.md
index 7ef5627a7..48e299c33 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/tiers.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/tiers.md
@@ -65,7 +65,7 @@ E-TIER-UNAVAILABLE: ~/.claude/agents/issue-worker-t3.md pins claude-gw-tier2b, w
 
 There is no alias fallback (no retry with the `haiku`, `sonnet` or `opus` alias): a fallback to `haiku` follows `ANTHROPIC_DEFAULT_HAIKU_MODEL` and can land on a model of another tier or family than the pin, which defeats B13.
 
-Within the scope of `tests/skills/test_model_alias_policy.py`, the issue workers and the issue judges are the files that pin a picker ID in frontmatter `model:`; the other agent, skill and command files that have a frontmatter `model:` line name an alias (`docs/reference/model-aliases.md`).
+`tests/skills/test_model_alias_policy.py` enforces these frontmatter `model:` rules (`docs/reference/model-aliases.md`): the six issue workers and issue judges pin the exact picker ID of their row above; the two owner exceptions `auggie-reviewer` and `eval-suite-author` name `opus`; `audit-scanner` names `claude-gw-tier1b`; every agent file states an explicit `model:` outcome; skill and command files that have a `model:` line name an alias; and any other agent may name an alias, `inherit`, a known tier picker ID or the picker ID of any non-image gateway model. What is only true today, and is not enforced by that test: the other agents among the 12 that once said `sonnet` (`audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor` and `workflow-reviser`) also pin `claude-gw-tier1b`, and the remaining agent files say `inherit`.
 
 ## Next-step tier (defaults D6 and D25)
 
new empty file (0 bytes): .dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-plugin-mirrors.txt
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-model-lines.txt b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-model-lines.txt
new file mode 100644
index 000000000..23ffbf7e9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-model-lines.txt
@@ -0,0 +1,6 @@
+     14 model: claude-gw-tier1b
+      2 model: claude-gw-tier2
+      2 model: claude-gw-tier2b
+     32 model: inherit
+      2 model: opus
+14 = 12 moved agents + issue-worker-t1 + issue-judge-t1
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-tier1b-files.txt b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-tier1b-files.txt
new file mode 100644
index 000000000..e8765c676
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-tier1b-files.txt
@@ -0,0 +1,14 @@
+src/superclaude/agents/audit-analyzer.md
+src/superclaude/agents/audit-comparator.md
+src/superclaude/agents/audit-consolidator.md
+src/superclaude/agents/audit-scanner.md
+src/superclaude/agents/audit-validator.md
+src/superclaude/agents/confidence-calibrator.md
+src/superclaude/agents/eval-docs-loader.md
+src/superclaude/agents/eval-run-reporter.md
+src/superclaude/agents/evidence-validator.md
+src/superclaude/agents/issue-judge-t1.md
+src/superclaude/agents/issue-worker-t1.md
+src/superclaude/agents/reflect-reviewer.md
+src/superclaude/agents/reuse-auditor.md
+src/superclaude/agents/workflow-reviser.md
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md
new file mode 100644
index 000000000..af80575a3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md
@@ -0,0 +1,14 @@
+# Task 1: each rule the paragraph credits to the test, next to the test line that enforces it
+
+Paragraph: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68`. Test file: `tests/skills/test_model_alias_policy.py` (read 2026-12-01).
+
+| Rule in the paragraph (enforced part) | Enforced by |
+|---|---|
+| the six issue workers and issue judges pin the exact picker ID of their row | `ISSUE_WORKER_PINS` (`:29-38`), applied by `_model_allowed` (`:153-154`) in `test_frontmatter_model_is_an_alias_when_present` (`:168-182`) |
+| `auggie-reviewer` and `eval-suite-author` name `opus` | `OWNER_MODEL_PINS` (`:41-44`), applied by `_model_allowed` (`:155-156`) |
+| `audit-scanner` names `claude-gw-tier1b` | `test_cleanup_audit_docs_match_the_audit_scanner_pin` (`:346-348`, the first assertion) |
+| every agent file states an explicit `model:` outcome | `test_every_agent_has_an_explicit_model_outcome` (`:186-198`) |
+| skill and command files that have a `model:` line name an alias | `_model_allowed` (`:157-161`) returns true for a non-pinned file only when the value is in `ALIASES` (`:24`) or the file is an agent; `test_frontmatter_model_is_an_alias_when_present` walks skills and commands too (`:170-175`) |
+| any other agent may name an alias, `inherit`, a known tier picker ID or the picker ID of any non-image gateway model | `_model_allowed` (`:157-161`) with `_gateway_id_allowed` (`:95-103`); `ALIASES` (`:24`) holds `inherit` |
+
+The "true today, not enforced" part (the other 11 agents of the 12 name `claude-gw-tier1b`; the remaining agent files say `inherit`) has no test behind it except the `audit-scanner` line above; the evidence is the agent files' `model:` lines (`./t1-model-lines.txt`, `./t1-tier1b-files.txt`).
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-tests.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-tests.log
new file mode 100644
index 000000000..27f9bdf95
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-tests.log
@@ -0,0 +1,16 @@
+........................................................................ [ 72%]
+........................................................................ [ 75%]
+........................................................................ [ 78%]
+........................................................................ [ 80%]
+........................................................................ [ 83%]
+........................................................................ [ 86%]
+........................................................................ [ 88%]
+........................................................................ [ 91%]
+........................................................................ [ 94%]
+........................................................................ [ 96%]
+........................................................................ [ 99%]
+                                                                         [ 99%]
+tests/skills/test_workflow_criteria_citation.py ...........              [100%]
+
+============ 2686 passed, 3 skipped, 2 xfailed in 249.99s (0:04:09) ============
+rc=0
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
