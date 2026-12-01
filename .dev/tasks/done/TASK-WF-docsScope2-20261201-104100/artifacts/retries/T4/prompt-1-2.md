a1301aba777df5da629049cae2ef926fc89da917
Review one task for spec compliance.

Task brief: 
Edit the paragraph of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` that begins "The optional `model:` field is read by Claude Code as an alias" (line 414 at the time of writing; locate it by that text). It says `tests/skills/test_model_alias_policy.py` requires `opus`, `sonnet`, `haiku` or `inherit` except for the allow-listed issue workers, and gives `claude-gw-tier3` as an example pin, which is false (the workers and judges pin tier 2b, tier 2 and tier 1b). Read the test (`ALIASES`, `ISSUE_WORKER_PINS`, `OWNER_MODEL_PINS`, `test_frontmatter_model_is_an_alias_when_present`, `test_every_agent_has_an_explicit_model_outcome`, `test_plugin_agent_copies_carry_their_sources_model_line` and `_model_allowed`) and the live agent files, then rewrite the first two sentences of the paragraph so they are true and name no picker id: the test requires an explicit `model:` outcome for every agent file; an agent file may name an alias, `inherit`, a known ccsession tier picker ID or the picker ID of any non-image gateway model (the 12 agents named in `./source.md` name a tier picker ID), the issue workers and judges and the two `opus` exceptions are allow-listed with exact pins, and each plugin agent copy carries its source's model line. Describe a picker ID in words (the name a ccsession tier or gateway model has in the model picker), and remove the `claude-gw-tier3` example without replacing it by another literal id. Keep the last two sentences of the paragraph unchanged ("The Agent call's `model` parameter accepts aliases only and overrides the frontmatter. So a skill that needs a pinned tier spawns the agent by `subagent_type` and must not pass `model`."). Do not touch line 485 or any other paragraph.

Acceptance criteria:
- T4.AC1: `grep -c "claude-gw-" docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` prints 0 after the edit (the paragraph held the only occurrence), and no `claude-` followed by a model name and a version number (an undated native model id such as `claude-sonnet-5-5`) appears in the paragraph; the two outputs are saved in `./artifacts/t4-no-picker-id.txt`.
- T4.AC2: The paragraph no longer says the test requires only `opus`, `sonnet`, `haiku` or `inherit`; it names the picker-ID case in words, the allow-lists and the plugin-copy parity test, and each statement matches the test file as it is on disk (the task output lists each statement next to the test function or line that supports it in `./artifacts/t4-statements-vs-test.md`).
- T4.AC3: The last two sentences of the paragraph are byte-identical to the text before the edit, and `git diff` for `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` shows changes only inside that one paragraph.
- T4.AC4: Tests that read the developer guide pass: those found with `grep -rl --include='*.py' "Developer-Guide-Commands-Skills-Agents" tests`, run with the settings of the Constraints, with the result in `./artifacts/t4-tests.log` (if the search finds none, the log says so).
Global constraints: 
- Edit only: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, `src/superclaude/commands/cleanup-audit.md`, `tests/skills/test_model_alias_policy.py`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and `.dev/issues/916/` for evidence. The only other copies of these texts are the gitignored `.claude/` mirror (refreshed by `make sync-dev`) and an installed copy under `.venv/`, which is never edited; Task 1 records a search of `plugins/superclaude` for the three texts before any edit.
- Do not touch any file under `src/superclaude/agents/` or `plugins/superclaude/`, any `model:`, `effort:`, `tools:` or `permissionMode:` line, or `src/superclaude/skills/sc-reflect-protocol/SKILL.md`.
- No picker id (for example `claude-gw-tier1b`) and no undated native model id (for example `claude-sonnet-5-5`) is written into the cleanup-audit files or the developer guide. For the cleanup-audit files `test_tier_ids_appear_only_in_allowed_paths` enforces this (they sit under `src/superclaude/skills` and `src/superclaude/commands`). It does not scan `docs/`, so for the developer guide Task 4 carries its own search.
- This branch is `clayphi/issue-916-docs`, local only. Nothing is pushed, no pull request is opened and nothing is merged until pull request 1020 is merged; the branch `clayphi/issue-916-tiers` is not modified.
- This plan's run does not commit. `/sc:implement` archives the package after the last task and does not commit unless `--commit-tasks` is typed (the repository copy of the skill has that flag, the installed copy in the user's home folder does not). The agent commits afterwards on `clayphi/issue-916-docs`, staging `.dev/tasks`, the six edited files and `.dev/issues/916` and nothing under `.claude/` except `.claude/settings.json`, and pushes nothing.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run --with ruff==0.15.20 pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason that has nothing to do with this change, and `.venv` has no `ruff` module for tests that call `python -m ruff`. `pyproject.toml` pins `ruff==0.15.20` because format output changes between versions; the `ruff` on the path is a different version, so every ruff command of this plan is `uv run --with ruff==0.15.20 ruff ...`.
- A search for covering tests always carries `--include='*.py'`, so a `.json` fixture or a `.pyc` file is never passed to pytest (pytest exits with code 4 on a path it cannot collect).
- Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` writes there and `make verify-sync` must pass.
Start sha: a1301aba777df5da629049cae2ef926fc89da917
Diff against the start snapshot: diff --git a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
index c2c85ee1c..609c4bad0 100644
--- a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
+++ b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
@@ -411,7 +411,7 @@ maxTurns: 10                   # Maximum conversation turns
 permissionMode: restricted     # Permission level
 ```
 
-The optional `model:` field is read by Claude Code as an alias (`sonnet`, `opus`, `haiku`, `fable`), a full model ID or `inherit`. For the agent files under `src/superclaude/agents/`, `tests/skills/test_model_alias_policy.py` requires `opus`, `sonnet`, `haiku` or `inherit`, except for the allow-listed issue workers, which pin a picker ID such as `claude-gw-tier3` (see [model-aliases](../reference/model-aliases.md)). The Agent call's `model` parameter accepts aliases only and overrides the frontmatter. So a skill that needs a pinned tier spawns the agent by `subagent_type` and must not pass `model`.
+The `model:` field is read by Claude Code as an alias (`sonnet`, `opus`, `haiku`, `fable`), a full model ID or `inherit`. It is optional for skills and commands, but `tests/skills/test_model_alias_policy.py` requires every agent file under `src/superclaude/agents/` to state one: `opus`, `sonnet`, `haiku`, `inherit`, a ccsession tier picker ID (the 12 agents that once said `sonnet` name one; the test allows this and requires it only for `audit-scanner`) or the picker ID of any non-image gateway model. The six issue workers and judges and the two `opus` exceptions (`auggie-reviewer`, `eval-suite-author`) are allow-listed with exact pins, and each agent copy under `plugins/superclaude/agents/` must carry its source's `model:` line (see [model-aliases](../reference/model-aliases.md)). The Agent call's `model` parameter accepts aliases only and overrides the frontmatter. So a skill that needs a pinned tier spawns the agent by `subagent_type` and must not pass `model`.
 
 **Markdown Body** (standard sections):
 
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-no-picker-id.txt b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-no-picker-id.txt
new file mode 100644
index 000000000..a40e35fc6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-no-picker-id.txt
@@ -0,0 +1,8 @@
+grep -c "claude-gw-" docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:
+0
+undated-or-dated native id pattern 'claude-(opus|sonnet|haiku|fable)-[0-9]' in the paragraph (line 414):
+0
+paragraph tail check (last two sentences unchanged):
+1
+last two sentences byte-identical
+ 1 file changed, 1 insertion(+), 1 deletion(-)
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md
new file mode 100644
index 000000000..c192fba52
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md
@@ -0,0 +1,13 @@
+# Task 4: each statement of the rewritten guide paragraph, next to the test line or file that supports it
+
+Paragraph: `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414`. Test file: `tests/skills/test_model_alias_policy.py` (read 2026-12-01).
+
+| Statement in the paragraph | Support |
+|---|---|
+| the `model:` field is optional for skills and commands | `test_frontmatter_model_is_an_alias_when_present` skips a file with no `model:` line (`:178-179`) |
+| every agent file under `src/superclaude/agents/` must state one | `test_every_agent_has_an_explicit_model_outcome` (`:186-198`) |
+| an agent may name `opus`, `sonnet`, `haiku` or `inherit` | `ALIASES` (`:24`), applied by `_model_allowed` (`:157-158`) |
+| an agent may name a ccsession tier picker ID or the picker ID of any non-image gateway model | `_gateway_id_allowed` (`:95-103`), applied by `_model_allowed` (`:159-161`) |
+| the 12 agents that once said `sonnet` name a tier picker ID | not a test rule: the agent files' `model:` lines (`./t1-tier1b-files.txt`, `./t1-model-lines.txt`); the test requires it only for `audit-scanner` (`:351`), as the paragraph says |
+| the six issue workers and judges and the two `opus` exceptions are allow-listed with exact pins | `ISSUE_WORKER_PINS` (`:29-38`) and `OWNER_MODEL_PINS` (`:41-44`), applied by `_model_allowed` (`:153-156`) |
+| each plugin agent copy must carry its source's `model:` line | `test_plugin_agent_copies_carry_their_sources_model_line` (`:202`) |
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-search.txt b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-search.txt
new file mode 100644
index 000000000..e04200fd4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-search.txt
@@ -0,0 +1,3 @@
+search: grep -rl --include='*.py' Developer-Guide-Commands-Skills-Agents tests
+tests/skills/test_closeout_protocol.py
+tests/docs/test_retired_docs_absent.py
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-tests.log b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-tests.log
new file mode 100644
index 000000000..137c52a58
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-tests.log
@@ -0,0 +1,6 @@
+tests/skills/test_model_alias_policy.py ................................ [ 65%]
+........................................................................ [ 82%]
+........................................................................ [ 99%]
+..                                                                       [100%]
+
+======================= 424 passed in 111.24s (0:01:51) ========================
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md
index af80575a3..5940367f7 100644
--- a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md
@@ -6,7 +6,7 @@ Paragraph: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68`. Test fil
 |---|---|
 | the six issue workers and issue judges pin the exact picker ID of their row | `ISSUE_WORKER_PINS` (`:29-38`), applied by `_model_allowed` (`:153-154`) in `test_frontmatter_model_is_an_alias_when_present` (`:168-182`) |
 | `auggie-reviewer` and `eval-suite-author` name `opus` | `OWNER_MODEL_PINS` (`:41-44`), applied by `_model_allowed` (`:155-156`) |
-| `audit-scanner` names `claude-gw-tier1b` | `test_cleanup_audit_docs_match_the_audit_scanner_pin` (`:346-348`, the first assertion) |
+| `audit-scanner` names `claude-gw-tier1b` | `test_cleanup_audit_docs_match_the_audit_scanner_pin` (`:346-361`; its first assertion is `:351`, after Task 2 added six lines to the function) |
 | every agent file states an explicit `model:` outcome | `test_every_agent_has_an_explicit_model_outcome` (`:186-198`) |
 | skill and command files that have a `model:` line name an alias | `_model_allowed` (`:157-161`) returns true for a non-pinned file only when the value is in `ALIASES` (`:24`) or the file is an agent; `test_frontmatter_model_is_an_alias_when_present` walks skills and commands too (`:170-175`) |
 | any other agent may name an alias, `inherit`, a known tier picker ID or the picker ID of any non-image gateway model | `_model_allowed` (`:157-161`) with `_gateway_id_allowed` (`:95-103`); `ALIASES` (`:24`) holds `inherit` |
diff --git a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md
index b1a2d8843..c192fba52 100644
--- a/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md
+++ b/.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md
@@ -8,6 +8,6 @@ Paragraph: `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Age
 | every agent file under `src/superclaude/agents/` must state one | `test_every_agent_has_an_explicit_model_outcome` (`:186-198`) |
 | an agent may name `opus`, `sonnet`, `haiku` or `inherit` | `ALIASES` (`:24`), applied by `_model_allowed` (`:157-158`) |
 | an agent may name a ccsession tier picker ID or the picker ID of any non-image gateway model | `_gateway_id_allowed` (`:95-103`), applied by `_model_allowed` (`:159-161`) |
-| the 12 agents that once said `sonnet` name a tier picker ID | not a test rule: the agent files' `model:` lines (`./t1-tier1b-files.txt`, `./t1-model-lines.txt`); the test requires it only for `audit-scanner` (`:348`), as the paragraph says |
+| the 12 agents that once said `sonnet` name a tier picker ID | not a test rule: the agent files' `model:` lines (`./t1-tier1b-files.txt`, `./t1-model-lines.txt`); the test requires it only for `audit-scanner` (`:351`), as the paragraph says |
 | the six issue workers and judges and the two `opus` exceptions are allow-listed with exact pins | `ISSUE_WORKER_PINS` (`:29-38`) and `OWNER_MODEL_PINS` (`:41-44`), applied by `_model_allowed` (`:153-156`) |
 | each plugin agent copy must carry its source's `model:` line | `test_plugin_agent_copies_carry_their_sources_model_line` (`:202`) |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T4.AC2 at=.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md:11 anchor=tests/skills/test_model_alias_policy.py:351 chk=amiss:n,false:y,harm:n,constraint:n family=evidence-citation fix=change "`:348`" to "`:351`" in the row about the 12 agents (the assert on `audit-scanner` is at line 351; line 348 is a blank line in the docstring) covers="each statement matches the test file as it is on disk" first=A1 origin=new: the evidence row cites `:348` for the `audit-scanner` requirement, but the supporting line is 351. The guide text itself is correct. The paragraph's claim is true, and only the line number in the evidence table is wrong.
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
