# Batch 02 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 02

## Shared evidence (cited by label in the profiles)

All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`.

- **S1, filename search.** One regex over the whole tree except `.claude-audit/`, `.dev/`, `.git/`, `node_modules/`: `sc-(technical-writer|README|agent|analyze|brainstorm|business-panel|cleanup|design|document|explain|help|implement|pm|recommend|reflect|research|spec-panel|task|test|troubleshoot|workflow)\.md`. It returned 7 lines:
  - `docs/designs/spec-panel-review-loop.md:38`, `:156`, `:157`
  - `tests/commands/test_help_text_fixes.py:17`, `:41`, `:92`
  - `tests/skills/test_issue_worker_agents.py:968`
- **S2, folder scan by a test.** `tests/skills/test_issue_worker_agents.py:783-801` lists the root folders `agents`, `commands`, `skills` among the folders whose `*.md` files it reads (`:865-878`, skipped when the folder is absent). It scans them for instructions to write files with refused names. Only `agents/sc-pm-agent.md` and `commands/sc-pm.md` are required to be present (`:962-973`).
- **S3, not installed and not built.**
  - `Makefile:142-148`, `:228-254`, `:421-451` loop over `src/superclaude/agents/*.md` and `src/superclaude/commands/*.md` only.
  - `scripts/build_superclaude_plugin.py:16`, `:76` copies from `plugins/superclaude/` only.
  - `Makefile:96-97` syncs from `dist/plugins/superclaude/` to another repository.
  - A search for root `commands/` or `agents/` in `Makefile`, `pyproject.toml`, `package.json`, `MANIFEST.in`, `.gitignore`, `.pre-commit-config.yaml`, `.github/**`, `scripts/**` found nothing else.
- **S4, the one loading route not ruled out.** `.claude-plugin/plugin.json` at the repository root declares a plugin named `sc`, version `4.3.0`.
  - Claude Code's plugin convention loads `commands/` and `agents/` beside such a manifest. I state this from knowledge of the convention and did not test it here.
  - That would explain the `sc-` file prefix and the `/sc:sc:` text.
  - No root `marketplace.json` exists, and no doc found tells anyone to load the repository root as a plugin. `docs/developer-guide/technical-architecture.md:547` says the plugin system "is planned for a later release".
- **S5, successors exist.** `src/superclaude/commands/` holds `README`, `agent`, `analyze`, `brainstorm`, `business-panel`, `cleanup`, `design`, `document`, `explain`, `help`, `implement`, `pm`, `recommend`, `reflect`, `research`, `spec-panel`, `task`, `test`, `troubleshoot`, `workflow` (`.md`). `src/superclaude/agents/technical-writer.md` and `plugins/superclaude/agents/technical-writer.md` exist.
- **S6, the corrupted prefix is unique to the root set.** `/sc:sc:|sc-technical-writer|name: sc-` over `src/`, `plugins/`, `tests/`, `scripts/`, `docs/` gives 7 one-line hits, all prose mentions (three skill files and three old test or release records). No live command or agent uses the doubled prefix.

**One decision covers the 21 root files.** They are the leftover root-plugin copy set (`.claude-plugin/plugin.json` plus `commands/sc-*.md` and `agents/sc-*.md`). The owner should retire the set as one unit:
1. Confirm nobody loads the repository root as a plugin (S4).
2. Remove the three path pins and the two expected labels in the tests (S1, S2).
3. Delete root `commands/`, root `agents/` and `.claude-plugin/plugin.json` together.

I did not mark any of them DELETE, because S4 is a loading route I could not rule out.

## Profiles

### `agents/sc-technical-writer.md`

| Field | Value |
|-------|-------|
| **What it does** | Agent definition for a technical-writer persona (triggers, focus areas, outputs, boundaries). Frontmatter name is `sc-technical-writer`. |
| **Nature** | source code (agent prompt), legacy copy |
| **References** | S1: 0 hits for `sc-technical-writer\.md`. Read only through the folder scan S2 (`tests/skills/test_issue_worker_agents.py:798`). S6: the name `sc-technical-writer` is used by nothing in `src/`, `plugins/`, `tests/`. |
| **CI/CD usage** | None. S3: Makefile and build script read `src/superclaude/agents/` and `plugins/superclaude/agents/` only. |
| **Superseded by / duplicates** | `src/superclaude/agents/technical-writer.md` (same description line, name `technical-writer`) and `plugins/superclaude/agents/technical-writer.md`. |
| **Risk notes** | Removing it breaks no test: S2 does not require this file. The only risk is S4 (root plugin loading). |
| **Recommendation** | FLAG: STALE. Retire with the root plugin set after the S4 check; no test edit is needed for this file. |
| **Verification notes** | Read all 49 lines. Ran S1. Read the scanner `:783-878` and its required labels `:962-973`. Checked Makefile and build script (S3). Confirmed both successor files by glob. |

### `commands/sc-README.md`

| Field | Value |
|-------|-------|
| **What it does** | A 21-line readme saying the folder's commands install to `~/.claude/commands/sc/`. It lists three commands and gives an edit rule: edit in `plugins/`, copy to `src/`. |
| **Nature** | doc (legacy) |
| **References** | S1: 0 hits for `sc-README\.md`. Read only by the folder scan S2 (`:799`). |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/README.md`, which states the opposite rule: "Edit it here first (this folder is the source of truth)" (line 7). |
| **Risk notes** | A reader who follows it edits the wrong copy. No test or build impact if removed. |
| **Recommendation** | FLAG: STALE. The doc describes things that are not true; retire with the root plugin set. |
| **Verification notes** | Checked 4 claims: |
| | 1. "This directory ... installed to `~/.claude/commands/sc/`" (line 3): false. The installer and Makefile read `src/superclaude/commands/` (S3). |
| | 2. "Available Commands" lists `agent.md`, `recommend.md`, `research.md` (lines 7-9): false. The folder holds 20 `sc-*.md` command files and none has those names. |
| | 3. "Edit files in `plugins/superclaude/commands/`, copy to `src/`" (lines 16-17): false, contradicted by `src/superclaude/commands/README.md:7-9` and the repository `CLAUDE.md` Component Sync section. |
| | 4. "In v5.0, the plugin system will use `plugins/` directly" (line 20): not true at the current state, per `docs/developer-guide/technical-architecture.md:547`. |

### `commands/sc-agent.md`

| Field | Value |
|-------|-------|
| **What it does** | Old "SC Agent" session-controller command: a startup checklist, then a five-step task protocol using helper agents. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-agent\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/agent.md` (same `name: sc:agent` and description; heading `# /sc:agent - SC Agent Activation` at line 10). |
| **Risk notes** | Structurally broken: line 1 is `name: sc:agent` with no opening `---`, so the frontmatter is not valid. Line 9 says "this plugin launches `/sc:sc:agent` automatically at session start", a command that exists nowhere (S6). No test impact if removed. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE. Invalid frontmatter and a wrong command name; retire with the root plugin set. |
| **Verification notes** | Read all 72 lines. Ran S1 and S6. Compared the header with the `src` copy. Not checked: whether `/sc:context`, `@confidence-check`, `@deep-research`, `@repo-index`, `@self-review` named in the body still exist. |

### `commands/sc-analyze.md`

| Field | Value |
|-------|-------|
| **What it does** | Old text of the code-analysis command (quality, security, performance, architecture). |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-analyze\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/analyze.md` (same name and description; heading `# /sc:analyze` at line 10). The `src` examples start at line 78, the root ones at line 53, so the root copy is shorter and older. |
| **Risk notes** | Heading is `/sc:sc:sc:analyze` (line 10) and the usage says `/sc:sc:analyze` (line 20); neither exists (S6). No test impact if removed. |
| **Recommendation** | FLAG: STALE. Corrupted command names and older text than the source; retire with the root plugin set. |
| **Verification notes** | Read all 98 lines. Ran S1 and S6. Compared heading and example line numbers with the `src` copy. Checked S3. |

### `commands/sc-brainstorm.md`

| Field | Value |
|-------|-------|
| **What it does** | Old single-agent "Socratic dialogue" brainstorm command with persona and MCP server lists. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-brainstorm\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/brainstorm.md`, now a different design: "Orchestrated multi-agent brainstorm: Socratic dialogue + parallel proposals + adversarial merge" (lines 3, 12). |
| **Risk notes** | Describes a command behaviour that was replaced. Uses `/sc:sc:sc:brainstorm` (line 10) and `/sc:sc:design`, `/sc:sc:workflow` (line 119). No test impact if removed. |
| **Recommendation** | FLAG: STALE. Describes the pre-rewrite brainstorm; retire with the root plugin set. |
| **Verification notes** | Read all 120 lines. Ran S1. Compared the description and heading with the `src` copy. Checked S3. |

### `commands/sc-business-panel.md`

| Field | Value |
|-------|-------|
| **What it does** | Old text of the business expert panel command (nine named experts, three modes). |
| **Nature** | source code (command prompt), legacy copy |
| **References** | `tests/commands/test_help_text_fixes.py:17` pins the path. The tests at `:29-35` require a `description:` line and no `purpose:` line in it. Also read by S2. |
| **CI/CD usage** | Indirect: the pytest suite reads it (`make test`). No build or install use (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/business-panel.md` (heading `# /sc:business-panel` at line 12) and `plugins/superclaude/commands/business-panel.md`. |
| **Risk notes** | Deleting it fails `test_business_panel_supplies_a_description_the_help_listing_reads[commands/sc-business-panel.md]`. Its frontmatter sits inside a code fence after the heading (lines 3-11), so it is not real frontmatter. Heading is `/sc:sc:sc:business-panel`. |
| **Recommendation** | FLAG: STALE. A test keeps a corrupted legacy copy alive; drop line 17 of the test, then retire with the root plugin set. |
| **Verification notes** | Read all 113 lines. Read the test file `:1-35`. Ran S1. Checked S3 and S5. |

### `commands/sc-cleanup.md`

| Field | Value |
|-------|-------|
| **What it does** | Old text of the code cleanup command (dead code, imports, structure), with usage and examples. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | `tests/commands/test_help_text_fixes.py:41` pins the path. The tests at `:62-83` check that every example flag is in the usage line and that `--preview` is explained. Also read by S2. |
| **CI/CD usage** | Indirect: pytest reads it. No build or install use (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/cleanup.md` (heading `# /sc:cleanup` at line 10; its examples start at line 71 against line 57 here) and `plugins/superclaude/commands/cleanup.md`. |
| **Risk notes** | Deleting it fails two parametrized tests. Heading is `/sc:sc:sc:cleanup` (line 10). |
| **Recommendation** | FLAG: STALE. A test keeps a corrupted legacy copy alive; drop line 41 of the test, then retire with the root plugin set. |
| **Verification notes** | Read all 113 lines. Read the test file `:38-83`. Ran S1. Checked S3 and S5. |

### `commands/sc-design.md`

| Field | Value |
|-------|-------|
| **What it does** | Old text of the design command (architecture, API, component, database designs). |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-design\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/design.md` (same description; heading `# /sc:design` at line 10; examples start at line 89 against line 52 here, so the source is longer and newer). |
| **Risk notes** | Heading `/sc:sc:sc:design` (line 10), body says `/sc:sc:design` and `/sc:sc:implement`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Corrupted names and older text; retire with the root plugin set. |
| **Verification notes** | Read all 96 lines. Ran S1 and S6. Compared with the `src` copy. Checked S3. |

### `commands/sc-document.md`

| Field | Value |
|-------|-------|
| **What it does** | Old text of the documentation generation command (inline, external, API, guide). |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-document\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/document.md` (same description; heading `# /sc:document` at line 10; examples at line 66 against line 53 here). |
| **Risk notes** | Heading `/sc:sc:sc:document` (line 10). No test impact if removed. |
| **Recommendation** | FLAG: STALE. Corrupted names and older text; retire with the root plugin set. |
| **Verification notes** | Read all 88 lines. Ran S1 and S6. Compared with the `src` copy. Checked S3. |

### `commands/sc-explain.md`

| Field | Value |
|-------|-------|
| **What it does** | Text of the explain command (code and concept explanations at three levels), including a codegraph lookup step. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-explain\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/explain.md` (same description; heading `# /sc:explain` at line 10). This root copy is fairly recent: line 44 carries the codegraph rule and names `src/superclaude/core/CODEGRAPH.md` as the labelled fallback. Something kept rewriting the root copies after the source changed. |
| **Risk notes** | Heading `/sc:sc:sc:explain` (line 10), usage `/sc:sc:explain`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Corrupted names; find and stop whatever rewrites the root copies, then retire with the root plugin set. |
| **Verification notes** | Read all 92 lines. Ran S1 and S6. Compared with the `src` copy. Checked S3. Not found: the script that produced the root copies (no hit in Makefile, `scripts/`, `.github/`). |

### `commands/sc-help.md`

| Field | Value |
|-------|-------|
| **What it does** | Old static help page: a hand-written table of 17 commands plus tables of framework flags. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | `docs/designs/spec-panel-review-loop.md:38` and `:157` mention `commands/sc-help.md:91` only to say it is not edited. Also read by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/help.md`, a different design: "List the SuperClaude commands and skills installed here, show the six process levels, and point to the routing guide" (line 3). |
| **Risk notes** | Lists commands that do not exist. Its own last line admits "This list is manually generated and may become outdated". The design-note line cite `:91` is already wrong: the `--iterations` row is at line 87. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Describes commands that do not exist; retire with the root plugin set and leave the dated design note as it is. |
| **Verification notes** | Read all 137 lines. Checked the table against `src/superclaude/commands/`: `estimate.md` and `select-tool.md` do not exist (glob), `git.md` does. Ran S1. Checked S3. |

### `commands/sc-implement.md`

| Field | Value |
|-------|-------|
| **What it does** | Old "feature implementation" command with persona activation and `--type`, `--framework`, `--with-tests` flags. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-implement\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/implement.md`, a different command: "Middleweight spec executor — walk a spec/PRD/tasklist, per-task spec-compliance QA, one-line ledger" (line 3). |
| **Risk notes** | Describes behaviour and flags the current `/sc:implement` does not have. Heading `/sc:sc:sc:implement`; line 109 points to `/sc:sc:test` and `/sc:sc:git`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Describes the pre-protocol implement command; retire with the root plugin set. |
| **Verification notes** | Read all 110 lines. Ran S1. Compared the description and heading with the `src` copy. Checked S3. |

### `commands/sc-pm.md`

| Field | Value |
|-------|-------|
| **What it does** | Text of the Project Manager command: start-of-run memory files under `.superclaude/memory/`, sub-agent delegation patterns, the plan-do-check-act document layout. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | `tests/commands/test_help_text_fixes.py:92` (it must not promise that PM starts by itself, `:110-114`). `tests/skills/test_issue_worker_agents.py:968` (its label must be among the scanned texts). |
| **CI/CD usage** | Indirect: pytest reads it. No build or install use (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/pm.md` (same description; heading `# /sc:pm` at line 10) and `plugins/superclaude/commands/pm.md`. |
| **Risk notes** | Deleting it fails two tests. The file contradicts itself: line 12 says "It runs when you invoke `/sc:pm`", while the heading is `/sc:sc:sc:pm` and the examples use `/sc:sc:pm` (lines 25, 234, 249). The memory key list has corrupted keys such as `plan/[feature]/sc:hypothesis` (lines 398-410). |
| **Recommendation** | FLAG: STALE. Two tests keep a corrupted legacy copy alive; drop `test_help_text_fixes.py:92` and `test_issue_worker_agents.py:968`, then retire with the root plugin set. |
| **Verification notes** | Read all 591 lines. Read both tests. Ran S1. Checked that none of the phrases at `test_help_text_fixes.py:97-107` appears in the file as read. Checked S3 and S5. |

### `commands/sc-recommend.md`

| Field | Value |
|-------|-------|
| **What it does** | Old 1000-line "ultra-intelligent command recommender": keyword tables, persona flags, time and budget estimates, invented community statistics. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-recommend\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/recommend.md`, a different command: "Build a refined, paste-ready prompt that delegates the user's goal to the right local skill, command, agent, or native-tool sequence" (line 3). |
| **Risk notes** | Recommends commands that do not exist and quotes statistics with no source ("Success Rate: 87% (from 2,847 projects)", line 934). No test impact if removed. |
| **Recommendation** | FLAG: STALE. Describes commands and features that do not exist; retire with the root plugin set. |
| **Verification notes** | Read all 999 lines. Checked the commands it recommends against `src/superclaude/commands/`: `scan` (line 145), `refactor` (line 186), `migrate` (line 400), `deploy` (line 489) have no file (glob). Ran S1. Compared the description with the `src` copy. |

### `commands/sc-reflect.md`

| Field | Value |
|-------|-------|
| **What it does** | Old "task reflection and validation" command using native tools and memory files, with `--type task|session|completion`. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-reflect\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/reflect.md`, a different command: "Tiered reflection protocol — UC-1 pre-execution coverage/gap audit and UC-2 post-execution deviation audit" (line 3). |
| **Risk notes** | Describes flags and behaviour the current `/sc:reflect` does not have. Heading `/sc:sc:sc:reflect`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Describes the pre-protocol reflect command; retire with the root plugin set. |
| **Verification notes** | Read all 87 lines. Ran S1. Compared the description and heading with the `src` copy (`:3`, `:13`). Checked S3. |

### `commands/sc-research.md`

| Field | Value |
|-------|-------|
| **What it does** | Old deep web research command (plan, search, validate, write a report to `claudedocs/`). |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-research\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/research.md` exists (S5). I did not compare the two bodies line by line. |
| **Risk notes** | Heading `/sc:sc:sc:research` (line 10), usage `/sc:sc:research`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Corrupted names in a copy nothing installs; retire with the root plugin set. |
| **Verification notes** | Read all 121 lines. Ran S1 and S6. Confirmed the successor file by glob. Checked S3. Not checked: how far the body differs from the `src` copy. |

### `commands/sc-spec-panel.md`

| Field | Value |
|-------|-------|
| **What it does** | Old text of the expert specification review panel (ten named experts, three modes, focus areas). |
| **Nature** | source code (command prompt), legacy copy |
| **References** | `docs/designs/spec-panel-review-loop.md:156` names it as "the legacy `commands/sc-spec-panel.md`". Also read by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/spec-panel.md` (S5). I did not compare the two bodies line by line. |
| **Risk notes** | Heading `/sc:sc:sc:spec-panel` (line 10). Lines 351-354 describe a workflow with `/sc:sc:code-to-spec`, which has no command file, and a corrupted path `./sc:authentication_service`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. A design note already calls it legacy; retire with the root plugin set. |
| **Verification notes** | Read all 436 lines. Ran S1. Checked `code-to-spec.md` by glob: absent. Confirmed the successor file. Checked S3 and S4 (the Pass 1 note about `plugin.json` holds: the manifest exists and declares the plugin `sc`). |

### `commands/sc-task.md`

| Field | Value |
|-------|-------|
| **What it does** | Old "enhanced task management" command with strategies, personas and delegation. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-task\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/task.md` (S5). I did not compare the two bodies line by line. |
| **Risk notes** | Heading `/sc:sc:sc:task`. Line 96 describes `/sc:sc:pm` as "background monitoring, continuous", which the PM text denies (`commands/sc-pm.md:12`) and a test forbids for the PM files (`tests/commands/test_help_text_fixes.py:96-114`). No test impact if removed. |
| **Recommendation** | FLAG: STALE. Corrupted names and a claim about PM that the project removed elsewhere; retire with the root plugin set. |
| **Verification notes** | Read all 115 lines. Ran S1 and S6. Confirmed the successor file. Checked S3. |

### `commands/sc-test.md`

| Field | Value |
|-------|-------|
| **What it does** | Old text of the test execution command (unit, integration, end-to-end, coverage, watch mode). |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-test\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/test.md` (S5). I did not compare the two bodies line by line. |
| **Risk notes** | Heading `/sc:sc:sc:test` (line 10), usage `/sc:sc:test`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Corrupted names in a copy nothing installs; retire with the root plugin set. |
| **Verification notes** | Read all 93 lines. Ran S1 and S6. Confirmed the successor file. Checked S3 and S4. |

### `commands/sc-troubleshoot.md`

| Field | Value |
|-------|-------|
| **What it does** | Old diagnose-first troubleshooting command with `--type`, `--trace`, `--fix`. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-troubleshoot\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/troubleshoot.md` (S5). The current command has `--output-dir` and `--report-dir` and a published `REPORT.md` (`tests/skills/test_issue_worker_agents.py:902-904` quotes those lines). None of that is in this copy. |
| **Risk notes** | Describes a much simpler command than the one installed. Heading `/sc:sc:sc:troubleshoot`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Describes the pre-protocol troubleshoot command; retire with the root plugin set. |
| **Verification notes** | Read all 120 lines. Ran S1. Compared against the option names quoted from the `src` copy in the test allowlist. Checked S3. |

### `commands/sc-workflow.md`

| Field | Value |
|-------|-------|
| **What it does** | Old "implementation workflow generator from PRDs" command with `--strategy` and `--depth shallow|normal|deep`. |
| **Nature** | source code (command prompt), legacy copy |
| **References** | S1: 0 hits for `sc-workflow\.md`. Read only by S2. |
| **CI/CD usage** | None (S3). |
| **Superseded by / duplicates** | `src/superclaude/commands/workflow.md` (S5). The project's own instructions describe the current command as `/sc:workflow "<what to change>" --depth standard --handoff none`, writing a plan under `.dev/tasks/to-do/<id>/`. This copy writes `claudedocs/workflow_*.md` (line 109) and has no such depth value. |
| **Risk notes** | Describes flags and an output path the current command does not use. Heading `/sc:sc:sc:workflow`. No test impact if removed. |
| **Recommendation** | FLAG: STALE. Describes the old PRD-workflow command; retire with the root plugin set. |
| **Verification notes** | Read all 116 lines. Ran S1. Compared its usage line and output path with the level-3 row of the routing table in `CLAUDE.md`. Checked S3. Not checked: the `src` body line by line. |

### `docs/agents/pm-agent-guide.md`

| Field | Value |
|-------|-------|
| **What it does** | A philosophy guide for the Project Manager agent: mindset, focus areas, quality standards, three example workflows. |
| **Nature** | doc |
| **References** | None by name: `pm-agent-guide` over the tree (except `.claude-audit/`, `.dev/`, `.git/`, `node_modules/`) gives 0 hits. `docs/testing/v6.0.0/post-release-manifest.json:1737` names the folder `docs/agents/` in an old release record. It is the only file in `docs/agents/`. |
| **CI/CD usage** | None. No hit in Makefile, `.github/**`, `scripts/**`, `tests/**`. |
| **Superseded by / duplicates** | `src/superclaude/agents/pm-agent.md` holds the same material: the "Task Execution Flow" block (guide lines 108-126) is at `pm-agent.md:551-562`, and the example workflows (guide lines 181, 209) are at `:622` and `:650`. |
| **Risk notes** | No runtime or test impact if removed. Keeping it leaves a doc that points to a missing file and describes automatic behaviour the project says does not exist. |
| **Recommendation** | FLAG: STALE and BROKEN REFS. A developer should delete it (the agent file already holds the content) or fix line 5 and the three "auto" claims. A side-by-side diff with `src/superclaude/agents/pm-agent.md:540-680` would settle whether anything is unique to the guide. |
| **Verification notes** | Read all 277 lines. Checked 4 claims: |
| | 1. Line 5 points to `superclaude/agents/pm-agent.md`: missing. The real path is `src/superclaude/agents/pm-agent.md`. |
| | 2. "PM Agent (Auto-triggered)" (line 112) and "(Auto-activated after implementation)" (line 181): no mechanism. `src/superclaude/hooks/hooks.json` has 0 matches for `pm`, `pm-agent`, `sc:pm`, and `tests/commands/test_help_text_fixes.py:117-119` asserts that. |
| | 3. "PM Agent (Scheduled activation)" monthly (line 235): no scheduler for it was found in the hooks file. I did not search cron or workflow files for one. |
| | 4. Lines 220 and 269 name `docs/self-improvement-workflow.md`, and line 215 `docs/kong-gateway.md`: neither exists here (glob). They read as examples from another project, so I do not count them as broken references. |

### `docs/designs/issue-881-run-evidence-handover/README-paragraph.md`

| Field | Value |
|-------|-------|
| **What it does** | One paragraph meant for the README of the evidence repository (another repository). It says `/sc:worktrees archive` and `retire` now own saving a worktree, and that the old `tools/archive-workspace.sh` only prints a notice. |
| **Nature** | doc (handover text for another repository) |
| **References** | None by name: `README-paragraph` gives 0 hits in the live tree. Its sibling in the same folder is tested: `tests/commands/test_worktrees_command.py:339` reads `docs/designs/issue-881-run-evidence-handover/archive-workspace.sh`. |
| **CI/CD usage** | None for this file. The sibling script is run by pytest (`:338-358`). |
| **Superseded by / duplicates** | No superseding file found. `src/superclaude/commands/worktrees.md` is the full command text; this paragraph is a short pointer to it for another repository. |
| **Risk notes** | No test or runtime impact if removed. If the paragraph has not yet been pasted into the evidence repository, deleting it loses the agreed wording. Nothing in the folder says whether that hand-over happened. |
| **Recommendation** | KEEP: VERIFIED OK. Every claim in it matches the code, and it sits beside its tested sibling in the design folder of its issue. |
| **Verification notes** | Read the whole file (one paragraph). Checked 4 claims: |
| | 1. `scripts/worktree_cleanup.py` exists (glob). |
| | 2. `/sc:worktrees archive <worktree> --as <label> --apply` and `retire ... --as <label> --apply` exist (`src/superclaude/commands/worktrees.md:29-30`). |
| | 3. The six labels match `scripts/worktree_cleanup.py:5326` (`oneoff`, `abandoned`, `cancelled`, `detached`) and `:5335` (`closed-pr<N>`, `landed-pr<N>`). |
| | 4. The replacement script prints a notice and exits with an error (`archive-workspace.sh:3`; test asserts a non-zero exit at `test_worktrees_command.py:350`). |
| | Not checked: whether the paragraph is already in the other repository. |

### `docs/designs/issue-pipeline-guard-g2-no-to.md`

| Field | Value |
|-------|-------|
| **What it does** | Design note plus four-task list, dated 2026-11-17, for one rule: a supervised worker may not pass `--to` on `orca orchestration send` or `ask`. It closes a gap found in the review of pull request 591. |
| **Nature** | doc (design record of finished work) |
| **References** | None by name: `issue-pipeline-guard-g2-no-to` gives 0 hits in the live tree. Its parent design `docs/designs/issue-pipeline-guard-g2.md:34` states the resulting rule ("changed after the PR #591 review") without linking this file. |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | No superseding file found. `docs/designs/issue-pipeline-guard-g2.md` section 5 holds the outcome in one paragraph; this file holds the reasoning and the rejected option. |
| **Risk notes** | No runtime or test impact if removed; the rejected-alternative reasoning would be lost. Its line numbers are out of date: the guard's address block is cited at lines 500-549 and is now around 650-672; the parent design rule is cited at line 32 and is at 34. The repository treats design docs as dated records that are not edited (`docs/testing/v6.4.0/post-release-manifest.json:2914`). |
| **Recommendation** | KEEP: VERIFIED OK. It is a dated record of a change that landed in full; a one-line "implemented" status note at the top would stop it reading as open work. |
| **Verification notes** | Read all 57 lines. Checked all four tasks against the code: |
| | 1. Guard: `LL_RE_RUN` gives 0 hits in both copies; `--to* \| --run* \| --environment* \| --pairing-code*) LL_SBAD=1` is at `src/superclaude/hooks/scripts/launch-level-guard.sh:666` and at the same line of the `plugins/` copy. |
| | 2. Tests: the blocked cases `--to=run:run_93bf`, `--To run:r1`, `--TO=run:r1` are at `tests/hooks/test_launch_level_guard_worker.py:116-122`. |
| | 3. Parent design: the no-`--to` rule is at `docs/designs/issue-pipeline-guard-g2.md:34`. |
| | 4. Worker contract: "Messages carry no `--to`" at `src/superclaude/core/WORKER-CONTRACT.md:81`, pinned at `tests/skills/test_worker_contract.py:823`. |
| | Not run: the tests themselves. |

### `docs/designs/issue-watcher-chain-map.md`

| Field | Value |
|-------|-------|
| **What it does** | A 441-line map of every step one issue takes from filing to merge and cleanup: 54 rows, each labelled automatic, manual by design, or manual by gap, with its source and any open proposal. Written 2026-12-12 and 2026-12-13 at a named commit for issue 777. |
| **Nature** | doc (dated design record that also asks for decisions) |
| **References** | `docs/testing/v6.4.0/post-release-report.md:127` and `docs/testing/v6.4.0/post-release-manifest.json:2914` (the latter says its row HND-01 is out of date). `docs/testing/v6.4.1/post-release-manifest.json:2665`. Self references at lines 384 and 440. No link from the sibling `issue-watcher*.md` design files was found by the name search. |
| **CI/CD usage** | None. The file says so itself: "It has no regression test of its own" (line 435). |
| **Superseded by / duplicates** | No superseding file found. It draws on `docs/designs/issue-watcher.md`, `issue-watcher-status-pipelines.md`, `issue-closeout-coordinator-route.md`, `issue-watcher-live-test.md`, `issue-watcher-setup.md` (all exist) and does not repeat them. |
| **Risk notes** | No runtime or test impact if moved or removed. Three things a reader must know: |
| | 1. Its location is declared provisional: "this file's place under `docs/designs/` is a working assumption pending question 2 of the Open decisions" (line 16). Question 2 (line 384) is still open in the file. |
| | 2. Line citations have drifted since the stamp commit, as the file predicts (lines 434-435). |
| | 3. Row HND-01 says no scheduled wake of the coordinator is built. The 6.4.0 release record says a `coord_watch` module now exists, and `src/superclaude/cli/coord_watch/` is present with 9 files. I did not read that module, so I cannot confirm it does the wake. |
| **Recommendation** | KEEP: VERIFIED OK as a dated record. Clay and Ryan should answer its open question 2 (stay under `docs/designs/` or move into `issue-watcher.md`) before anyone moves it. |
| **Verification notes** | Read all 442 lines in three pages. Checked 6 cited symbols: |
| | 1. `cycle.py:36` `DAY_CAP`: correct (`DAY_CAP = 50`). |
| | 2. `launch.py:84` `GOVERNED_LEVELS_ALLOWED`: value `True` is correct; now at line 86. |
| | 3. `launch.py:81` `READY_STATUS`: now at line 83. |
| | 4. `dispatch.py:350` `run_sweep`: now at line 358. |
| | 5. `issue_pipeline/cli.py:117` `adopt-create`: now at line 137. |
| | 6. `issue_pipeline/cli.py:1025` `pending-list`: now at line 1059. |
| | All six symbols exist; five line numbers are off by 2 to 34 lines. Confirmed by glob that the six source docs and `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` exist. Not checked: the GitHub issue states it quotes, and the other roughly 100 line citations. |

## Broken References Found

- [ ] `commands/sc-help.md:35` -> `/sc:sc:estimate` (no `estimate.md` in `src/superclaude/commands/`): listed as an available command
- [ ] `commands/sc-help.md:40` -> `/sc:sc:select-tool` (no `select-tool.md`): listed as an available command
- [ ] `commands/sc-recommend.md:145` -> `/sc:sc:scan` (no `scan.md`): recommended command, repeated through the file
- [ ] `commands/sc-recommend.md:186` -> `/sc:sc:refactor` (no `refactor.md`): recommended command
- [ ] `commands/sc-recommend.md:400` -> `/sc:sc:migrate` (no `migrate.md`): recommended command
- [ ] `commands/sc-recommend.md:489` -> `/sc:sc:deploy` (no `deploy.md`): recommended command
- [ ] `commands/sc-spec-panel.md:351` -> `/sc:sc:code-to-spec` (no `code-to-spec.md`): workflow integration section
- [ ] `docs/agents/pm-agent-guide.md:5` -> `superclaude/agents/pm-agent.md` (real path is `src/superclaude/agents/pm-agent.md`): "For execution workflows, see"

Also, as wrong statements, not missing paths:
- Every `/sc:sc:` and `/sc:sc:sc:` command name in the 20 root command files names a command that does not exist (S6).
- `commands/sc-agent.md:1` lacks the opening `---` of its frontmatter.
- `docs/designs/spec-panel-review-loop.md:38` and `:157` cite `commands/sc-help.md:91`; the row is at line 87.

## Remaining / Not Audited

- (none)

Limits that apply to the whole batch:
- I had no shell, so no test was run and git history was not read.
- The plugin loading convention in S4 is stated from knowledge, not tested.
- For `sc-research`, `sc-spec-panel`, `sc-task`, `sc-test`, `sc-workflow` the successor file was confirmed to exist but not compared line by line.

## Summary

- KEEP: 3 | MOVE: 0 | DELETE: 0 | FLAG: 22 | Broken references: 8
