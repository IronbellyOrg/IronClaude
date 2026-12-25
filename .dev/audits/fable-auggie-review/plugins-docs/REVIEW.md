# Manual code review in the format of /sc:auggie-review: snapshot of plugins, docs, root agents/commands/skills and root documents

**Target**: snapshot, plugins, docs, root agents/commands/skills and root documents (commit 46dd933c7 of branch ironbelly/cleanupaudit-fable)
**Reviewer**: manual review in the format of /sc:auggie-review (depth=deep, focus=all). THE AUGGIE PASS DID NOT RUN. The command itself did not succeed: its contract is `.dev/audits/fable-auggie-review/cli/return-contract.yaml` (failed).
**Generated**: 2026-12-25 02:30 UTC
**Source PR**: none (snapshot)
**Base ↔ Head**: none (snapshot)
**Stats**: 1 reviewer chunks, 24 findings (0 dropped during grounding)

> **The auggie pass did not run.** The `auggie` program is not installed on this machine and the protocol says to
> stop without it. On the recommendation of the coordinator's decision tool this is a manual review in the command's
> format: one `auggie-reviewer` agent (model alias `fable`) per chunk wrote the findings, a second, separate agent
> re-read the real lines for every finding (confirmed, refuted or uncertain), and a script checked every quoted line
> against the cited file. A confirmed finding carries the checker's grade. An uncertain one is lowered one tier unless
> its category floor prevents that. A refuted one is dropped (see `audit.log`). Nothing was run.

---

## Summary

24 grounded findings: 0 critical, 0 high, 1 medium, 23 low, 0 nit. Recommendation by the rubric's table: **Approve with comments**. This is a whole-area snapshot, so the recommendation describes the state of the code, not a pull request.

## Findings

### 🔴 Critical (block merge)

None.

### 🟠 High (should fix before merge)

None.

### 🟡 Medium (fix if cheap, otherwise file followup)

#### M1. Security policy sends vulnerability reports and questions to the upstream project
- **File**: `SECURITY.md:711`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#14`)
- **Evidence**:
  ```markdown
  - **Security Advisories**: <[the public parent repository]/security/advisories>
  ```
- **Why this matters**: The repository CLAUDE.md forbids any issue, comment or other interaction on the upstream repository, and this fork is private. SECURITY.md names the upstream advisories page (line 711), the upstream discussions page (line 733) and, at lines 16 and 20, the personal mailbox of an upstream author as the only reporting contacts. A reader who follows the policy discloses a weakness in private fork code to people outside the fork, and the fork's own maintainers never hear of it.
- **Recommendation**: Replace the contacts with the fork's own private reporting channel (for example private vulnerability reporting on IronbellyOrg/IronClaude) and remove the upstream links.
- **Orchestrator check**: SECURITY.md:711 and :733 link to the upstream project's advisories and discussions pages, and lines 16 and 20 give one address on a consumer mail domain (not an IronbellyOrg one) as the only reporting contact; CLAUDE.md:41-43 forbids any interaction with the upstream project and calls this the private fork. Not established from the repository: that the mailbox belongs to an upstream author.

### 🟢 Low (nice-to-have)

#### L1. CLAUDE.md says make install includes ruff, but it does not install ruff
- **File**: `CLAUDE.md:109`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#22`)
- **Evidence**:
  ```markdown
  make install       # editable install with dev dependencies (ruff included)
  ```
- **Why this matters**: make install runs 'uv pip install -e ".[dev]"' (Makefile line 8) and the dev extras in pyproject.toml lines 46-51 are pytest-cov, pytest-benchmark, scipy and mypy. Ruff is run through scripts/ruff.sh, which downloads the pinned version with uvx at call time. CONTRIBUTING.md line 52 already says a bare 'ruff' or 'uv run ruff' is not a supported gate, so the comment misleads a reader into expecting ruff in the environment.
- **Recommendation**: Drop '(ruff included)' or replace it with 'ruff runs through scripts/ruff.sh'.
- **Orchestrator check**: CLAUDE.md:109 says 'ruff included', Makefile:8 runs 'uv pip install -e ".[dev]"', and the dev extras at pyproject.toml:45-50 are pytest-cov, pytest-benchmark, scipy and mypy with no ruff; ruff runs through scripts/ruff.sh from the version in .ruff-version (CONTRIBUTING.md:52).

#### L2. A blocked task file from June sits at the repository root, assigned to a removed agent
- **File**: `POST-REFLECT-TASK.md:11`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: medium; id `plugins-docs#24`)
- **Evidence**:
  ```markdown
  assigned_to: "rf-task-executor"
  ```
- **Why this matters**: The file is a 650-line task list with status Blocked (line 6), 90 checked and 20 unchecked items, last changed on 2026-06-25. Its assignee, the agent rf-task-executor, was removed (docs/developer-guide/agent-dispositions.md), and the task folder it reads from under .dev/tasks/to-do/ no longer exists. Task files belong under .dev/tasks/ by the repository rules; the only thing that names this root file is one test fixture string.
- **Recommendation**: Move the file to .dev/tasks/archive/ (updating tests/review/test_review_card_convert.py line 338 if the path matters there) or delete it.
- **Orchestrator check**: POST-REFLECT-TASK.md is 650 lines, line 6 is status Blocked, line 11 is assigned_to rf-task-executor, it has 90 checked and 20 unchecked items and its last commit is dated 2026-06-25; src/superclaude/agents/rf-task-executor.md does not exist (agent-dispositions.md:63 marks it removed), the .dev/tasks/to-do/TASK-RF-reflect-reviewer-guard-20260622-200400 folder is absent, and the only other mention is the fixture string at tests/review/test_review_card_convert.py:338-339.

#### L3. Project index is a 4.3.5 snapshot that contradicts itself and the code
- **File**: `PROJECT_INDEX.md:36`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#21`)
- **Evidence**:
  ```markdown
  - Groups: `eval`, `swarm`, `recommend`, `init-lite`, `reflect`
  ```
- **Why this matters**: src/superclaude/cli/main.py registers 16 groups; the index lists five. The index says the package is version 4.3.5 (it is 6.5.0), gives '36 skill packages' at line 16 and 'Skills (26)' at line 73, names a cli/prd/ subpackage that does not exist, and lists uv.lock, which is not tracked. PROJECT_INDEX.json carries the same numbers. README.md line 225 warns that the file is old, but the file itself carries no such warning.
- **Recommendation**: Regenerate both index files or delete them; if kept, put the 'old snapshot' warning at the top of the files themselves.
- **Orchestrator check**: PROJECT_INDEX.md:4 says version 4.3.5, line 16 says 36 skill packages and line 73 'Skills (26)', line 36 lists five groups while src/superclaude/cli/main.py:570-631 registers 16, line 67 names a prd subpackage that does not exist under src/superclaude/cli, and line 81 lists uv.lock, which git does not track; PROJECT_INDEX.json:5 also says 4.3.5 and README.md:225 carries the only 'older snapshot' warning.

#### L4. README test command points at a folder that does not exist
- **File**: `README.md:124`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#13`)
- **Evidence**:
  ```markdown
  uv run pytest tests/pm_agent/ -v
  ```
- **Why this matters**: There is no tests/pm_agent folder; the confidence tests live in tests/unit/ (for example tests/unit/test_confidence.py). A new contributor who copies the 'Run tests' block gets a pytest 'file or directory not found' error on the second line.
- **Recommendation**: Replace the line with a path that exists, for example 'uv run pytest tests/unit/test_confidence.py -v'.
- **Orchestrator check**: README.md:124 reads 'uv run pytest tests/pm_agent/ -v', tests/pm_agent does not exist and tests/unit/test_confidence.py does; docs/developer-guide/technical-architecture.md:361 already records that this folder does not exist. Lowered from medium: one wrong path in a test example, with a clear pytest error and the working 'make test' on the line above it.

#### L5. Security policy names PyPI and npm as official download sources, the README says PyPI is a different product
- **File**: `SECURITY.md:400`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#17`)
- **Evidence**:
  ```markdown
  - Download SuperClaude only from official sources (PyPI, npm, GitHub releases)
  ```
- **Why this matters**: README.md line 57 states that the 'superclaude' package on PyPI is the upstream framework and not this project, and that the package must be installed from this repository. A user who follows the security advice installs a different code base while believing it is the safe choice.
- **Recommendation**: Change the line to name only the IronbellyOrg/IronClaude repository as the source.
- **Orchestrator check**: SECURITY.md:400 names PyPI, npm and GitHub releases as official sources, while README.md:57 says the 'superclaude' package on PyPI is the upstream framework and that the package must be installed from this repository.

#### L6. Security policy links to documentation paths that do not exist
- **File**: `SECURITY.md:773`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#16`)
- **Evidence**:
  ```markdown
  - [Quick Start Practices Guide](docs/Reference/quick-start-practices.md) - Security-focused usage patterns
  ```
- **Why this matters**: Nine links use the folder names docs/Reference, docs/Developer-Guide and docs/User-Guide. The real folders are lower case (docs/reference, docs/developer-guide, docs/user-guide), so the links are dead on a case-sensitive file system and on GitHub. quick-start-practices.md does not exist under either spelling.
- **Recommendation**: Lower-case the folder names and drop or replace the two links to quick-start-practices.md.
- **Orchestrator check**: SECURITY.md has nine links (lines 735, 773-776, 780, 781, 787, 794) under docs/Reference, docs/Developer-Guide and docs/User-Guide; the docs folder holds only the lower-case reference, developer-guide and user-guide, and quick-start-practices.md does not exist under docs/reference.

#### L7. Security policy describes version 4.1.5 and a command that does not exist
- **File**: `SECURITY.md:842`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#15`)
- **Evidence**:
  ```markdown
  **Version**: 4.1.5 (Updated for v4 architectural changes)
  ```
- **Why this matters**: The package is at 6.5.0 (pyproject.toml line 7), yet the policy says it was last updated in December 2024 for version 4.1.5 and its supported-versions table at line 178 lists 4.1.x as current. Line 48 tells reporters to run 'SuperClaude --version'; the installed command is the lower-case 'superclaude' (pyproject.toml line 66), so on Linux the documented command is not found.
- **Recommendation**: Update the version table and footer to the 6.x line and change the command to 'superclaude --version'.
- **Orchestrator check**: SECURITY.md:842 reads 'Version: 4.1.5', line 840 says last updated December 2024, line 178 lists 4.1.x as current, and line 48 gives 'SuperClaude --version'; pyproject.toml:7 is 6.5.0 and pyproject.toml:66 defines the command as lower-case 'superclaude'.

#### L8. Root agents and commands READMEs tell editors to edit the plugin copy first
- **File**: `agents/sc-README.md:16`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#10`)
- **Evidence**:
  ```markdown
  1. Edit files in `plugins/superclaude/agents/`
  ```
- **Why this matters**: Both root READMEs say the plugin folder is where edits are made and that src/superclaude is the copy ('Copy changes to src/superclaude/agents/'). The repository CLAUDE.md and src/superclaude/agents/README.md say the opposite: src/superclaude is the source of truth. A contributor who follows the root README edits a file that no installer reads and that a later copy from the source overwrites. The same file lists three agents and promises a change 'in v5.0' while the package is at 6.5.0.
- **Recommendation**: Delete the two root READMEs or replace their text with a pointer to src/superclaude/agents/README.md and src/superclaude/commands/README.md.
- **Orchestrator check**: agents/sc-README.md:13-20 and commands/sc-README.md:13-20 say the files are copies from plugins/superclaude, tell the editor to edit the plugin folder first, list three items and promise a change 'In v5.0'; src/superclaude/agents/README.md:7 and CLAUDE.md say src/superclaude is the source of truth, and pyproject.toml:7 is 6.5.0. Lowered from medium: these are old documentation files in an unused root folder, not documentation of a public interface.

#### L9. Three root agent files have no source file any more
- **File**: `agents/sc-business-panel-experts.md:2`
- **Category**: dead-code
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#11`)
- **Evidence**:
  ```markdown
  name: sc-business-panel-experts
  ```
- **Why this matters**: docs/developer-guide/agent-dispositions.md records that business-panel-experts, frontend-architect and learning-guide were removed by issue 1188 together with their plugin copies. The root copies agents/sc-business-panel-experts.md, agents/sc-frontend-architect.md and agents/sc-learning-guide.md were left behind and have no file in src/superclaude/agents/ or plugins/superclaude/agents/.
- **Recommendation**: Remove the three root files after checking the two tests that name root agent paths.
- **Orchestrator check**: agents/sc-business-panel-experts.md, agents/sc-frontend-architect.md and agents/sc-learning-guide.md exist, and no file of those names exists in src/superclaude/agents or plugins/superclaude/agents; docs/developer-guide/agent-dispositions.md:26, 37 and 47 mark all three 'removed' by issue 1188 together with their plugin copies.

#### L10. Root commands, agents and skills folders are a stale third copy that a root plugin manifest still exposes
- **File**: `commands/sc-recommend.md:2`
- **Category**: architecture
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: medium; id `plugins-docs#12`)
- **Evidence**:
  ```markdown
  name: sc:recommend
  ```
- **Why this matters**: All 20 root command files, all 18 root agent files that still have a source file, and skills/confidence-check/SKILL.md differ from src/superclaude. The gaps are large: commands/sc-recommend.md has 999 lines against 154 in the source, commands/sc-pm.md 591 against 112, commands/sc-reflect.md 87 against 315. .claude-plugin/plugin.json at the repository root (name 'sc', version 4.3.0) makes the repository root loadable as a plugin, so anyone who adds it gets these old commands. No Makefile target, sync step or drift list covers the root folders; only three tests pin single lines in four of the files.
- **Recommendation**: Delete the root agents, commands and skills folders and the root manifest, or add them to the same drift baseline as plugins/superclaude so the state is at least recorded.
- **Orchestrator check**: Every root command file and every root agent file that has a source twin differs from it (cmp), skills/confidence-check/SKILL.md differs, the line counts 999/154, 591/112 and 87/315 are right, and .claude-plugin/plugin.json is name 'sc', version 4.3.0. Corrections: there are 19 root command files and 17 root agent files with a source twin (the finding says 20 and 18, which only fits if the README is counted), and whether Claude Code loads the repository root as a plugin from that manifest is outside-tool behaviour that was not run. Lowered from medium: long-standing state, not a new violation.

#### L11. Agent disposition table still marks two removed agents as kept
- **File**: `docs/developer-guide/agent-dispositions.md:40`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#20`)
- **Evidence**:
  ```markdown
  | issue-judge-t1 | keep | Tier 1 judge of related issues for /sc:issue --create; it is named by 4 callers and no defect is tracked. | `skills/sc-issue-protocol/SKILL.md`, `skills/sc-issue-protocol/refs/create.md`, `skills/sc-issue-protocol/refs/tiers.md`, `skills/sc-issue-protocol/templates/related-issues.md` | 5: `tests/agents/test_agent_frontmatter_policy.py`, `tests/skills/test_issue_judge_agents.py`, `tests/skills/test_issue_protocol.py` ... | no |
  ```
- **Why this matters**: README.md line 75 says release 6.5.0 removed the agents issue-judge-t1 and issue-judge-t3, and src/superclaude/agents/ holds only issue-judge-t2.md. The table rows at lines 40 and 42 still say 'keep' for both, and the opening paragraph's count of 46 agents does not match the 58 agent files now in the source folder.
- **Recommendation**: Mark the two rows as removed with the release that removed them and correct the count in the first paragraph.
- **Orchestrator check**: docs/developer-guide/agent-dispositions.md:40 and :42 mark issue-judge-t1 and issue-judge-t3 'keep', README.md:75 says 6.5.0 removed both, and src/superclaude/agents holds only issue-judge-t2.md; the first paragraph's total of 46 does not match the 58 agent files (59 .md files less the README) now in the folder.

#### L12. Canonical eval validation sequence starts with a make target that does not exist
- **File**: `docs/eval/validation-commands.md:175`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#18`)
- **Evidence**:
  ```markdown
  make dev
  ```
- **Why this matters**: The Makefile has no 'dev' target (its install target is 'install'), so the first step of the document's copy-and-run block fails with 'No rule to make target dev'. The document calls itself the canonical sequence an operator or CI must run.
- **Recommendation**: Change the line to 'make install'.
- **Orchestrator check**: docs/eval/validation-commands.md:175 reads 'make dev' and the Makefile target list (.PHONY at line 1; install at line 6) has no 'dev' target. Lowered from medium and narrowed: 'make dev' is the pre-requisite line of the section 6 'Reproducibility' block, not one of the four numbered commands the document calls canonical in section 1, all four of which name things that exist.

#### L13. Generated contributor guide lists a missing make target and a missing test folder
- **File**: `docs/generated/contributor-knowledge-base/contributor-workflow.md:32`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#19`)
- **Evidence**:
  ```markdown
  make dev
  ```
- **Why this matters**: The 'Setup and verification' block tells the reader to run 'make dev', which the Makefile does not define, and lines 22 and 40 use 'uv run pytest tests/pm_agent/ -v' although tests/pm_agent does not exist. The page says its sources are the Makefile and CLAUDE.md, and neither contains these.
- **Recommendation**: Replace 'make dev' with 'make install' and the pytest path with one that exists, or regenerate the page.
- **Orchestrator check**: docs/generated/contributor-knowledge-base/contributor-workflow.md:32 reads 'make dev' and lines 22 and 40 read 'uv run pytest tests/pm_agent/ -v'; the Makefile has no 'dev' target, tests/pm_agent does not exist, and a search of CLAUDE.md for 'tests/pm_agent' finds nothing.

#### L14. Memory documents show bare python and pip commands that the repository rules forbid
- **File**: `docs/memory/WORKFLOW_METRICS_SCHEMA.md:203`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#23`)
- **Evidence**:
  ```markdown
  python scripts/analyze_workflow_metrics.py --period week
  ```
- **Why this matters**: The repository CLAUDE.md says never to run 'python script.py', 'python -m' or 'pip install' directly, and a hook (block-bare-python.sh) rejects such calls. This file, docs/memory/last_session.md (lines 102, 103, 119) and docs/memory/next_actions.md (lines 22, 25, 27, 92, 131) present those forms as the commands to run.
- **Recommendation**: Rewrite the examples as 'uv run python scripts/...' and 'uv pip install ...', or mark the three files as historical records.
- **Orchestrator check**: docs/memory/WORKFLOW_METRICS_SCHEMA.md:203 and :217, docs/memory/last_session.md:102, 103 and 119, and docs/memory/next_actions.md:22, 25, 27, 92 and 131 show bare 'python scripts/...', 'pip install' and 'python -m venv' forms, which the Python rule at the top of CLAUDE.md forbids; src/superclaude/hooks/scripts/block-bare-python.sh exists. These are old session-memory notes, so the practical effect is small.

#### L15. Plugin agent copies miss the tool policy and safety line added in the source
- **File**: `plugins/superclaude/agents/deep-research.md:16`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#6`)
- **Evidence**:
  ```markdown
  - Execute searches in parallel using approved tools (Tavily, WebFetch, Context7, Sequential).
  ```
- **Why this matters**: The source deep-research agent has a tools list and a rule to use the Tavily server first and fall back to WebSearch and WebFetch; the plugin copy (35 lines against 92) has neither and still names a 'Sequential' tool. deep-research-agent.md is 59 lines behind in the same way, and ten persona agents (backend-architect, performance-engineer, python-expert, quality-engineer, refactoring-expert, root-cause-analyst, security-engineer, self-review, system-architect, technical-writer) lack the one line that limits codegraph use to a fresh index. src/superclaude/agents/README.md tells editors to copy every agent change to the plugin when a copy exists, and that was not done.
- **Recommendation**: Copy the 13 differing agent files from src/superclaude/agents/ to plugins/superclaude/agents/ and shrink the drift list.
- **Orchestrator check**: cmp shows 13 plugin agent files differ from src/superclaude/agents; plugins/superclaude/agents/deep-research.md is 35 lines with 'Sequential' at line 16 and no tools list, against 92 lines with a tools list and the Tavily-first rule in the source, and backend-architect and self-review each lack the one codegraph line. Small error in the finding: its named list has 12 files; the thirteenth is socratic-mentor.md, whose difference is a renamed heading, not the codegraph line. src/superclaude/agents/README.md:12 gives the copy rule.

#### L16. Plugin commands activate skills that the plugin copy does not contain
- **File**: `plugins/superclaude/commands/brainstorm.md:141`
- **Category**: api-contract
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#1`)
- **Evidence**:
  ```markdown
  > Skill sc:brainstorm-protocol
  ```
- **Why this matters**: plugins/superclaude/skills/ holds only seven folders (confidence-check, sc-closeout-protocol, sc-git-protocol, sc-implement-protocol, sc-recommend, sc-spec-panel-stoprule-protocol, sc-workflow-protocol). The plugin commands brainstorm, task, pm and reflect each hand off to a skill that is not among them (sc-brainstorm-protocol, sc-task-protocol, sc-pm-protocol, sc-reflect-protocol). On an install that only has the plugin copy, these four commands stop at their activation step because the skill cannot be found.
- **Recommendation**: Either copy the four skill folders into plugins/superclaude/skills/ or remove the four commands from the plugin copy, and add a test that every 'Skill sc:<name>' line in a plugin command resolves to a plugin skill folder.
- **Orchestrator check**: plugins/superclaude/skills holds only the seven folders named, and plugins/superclaude/commands/brainstorm.md:141, task.md:159, pm.md:52 and reflect.md:140 hand off to sc-brainstorm-protocol, sc-task-protocol, sc-pm-protocol and sc-reflect-protocol, which exist only under src/superclaude/skills. Lowered from medium: no working path delivers a plugin-only install (no manifest folder, Makefile:607 marks build-plugin broken, and src/superclaude/cli/install_commands.py:147-158 uses the plugin commands only when the package commands folder is missing).

#### L17. Thirteen plugin commands are old versions, five untouched since May
- **File**: `plugins/superclaude/commands/troubleshoot.md:3`
- **Category**: docs
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#7`)
- **Evidence**:
  ```markdown
  description: "Diagnose and resolve issues in code, builds, deployments, and system behavior"
  ```
- **Why this matters**: The plugin troubleshoot command is 100 lines and has no skill hand-off, while the source is 226 lines and hands off to sc-troubleshoot-protocol, so the two give different behaviour under the same command name. analyze, design, document and test were also last changed on 2026-05-22 in the plugin and months later in the source; brainstorm, business-panel, cleanup, explain, reflect, research, spec-panel and task differ too. Only six commands are held equal by a test.
- **Recommendation**: Refresh the 13 commands from src/superclaude/commands/ or delete the ones the plugin is not meant to carry; keep the one deliberate difference in spec-panel.md.
- **Orchestrator check**: cmp shows exactly the 13 named plugin commands differ from src/superclaude/commands; plugins/superclaude/commands/troubleshoot.md is 100 lines with no skill hand-off, the source is 226 lines with 'Skill sc:troubleshoot-protocol' at line 84, and git log gives 2026-05-22 as the last plugin change for analyze, design, document, test and troubleshoot. src/superclaude/commands/README.md:9 names the six commands held equal.

#### L18. Plugin hook registration is far behind the source and points outside the plugin
- **File**: `plugins/superclaude/hooks/hooks.json:8`
- **Category**: api-contract
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#2`)
- **Evidence**:
  ```json
  "command": "~/.claude/hooks/session-init.sh",
  ```
- **Why this matters**: The plugin file is 154 lines against 252 in src/superclaude/hooks/hooks.json. It has no Stop or SessionEnd section, and lacks the registrations for block-detached-background.sh, ask-format-check.sh, sc-recommend-phase0.sh, worker-stop-guard.sh and pragmatic-subagent.js; it also still marks freshness-subagent-start.sh as async, which the source made synchronous so it can inject the Bash inspection policy. Every command path is under ~/.claude/hooks/, a folder only 'superclaude install' fills, so a plugin-only install registers hooks whose scripts are not there.
- **Recommendation**: Regenerate the plugin hooks.json from the source file (or delete it and let the build copy the source), and decide whether plugin hook paths should use the plugin root instead of ~/.claude/hooks.
- **Orchestrator check**: plugins/superclaude/hooks/hooks.json is 154 lines against 252 in the source, has no Stop or SessionEnd section, lacks the five registrations named (and the ccsession-tag ones), and still has async true at line 136 where src/superclaude/hooks/hooks.json:194-195 has none; every path is under ~/.claude/hooks. Lowered from medium: the 'plugin-only install registers missing scripts' consequence is hypothetical, because nothing in the repository builds or installs the plugin copy today.

#### L19. Plugin copy of the read tracker can leave a torn record and nothing ever trims the log
- **File**: `plugins/superclaude/hooks/scripts/freshness-post-read.sh:42`
- **Category**: data-integrity
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#4`)
- **Evidence**:
  ```bash
  jq -nc --arg ts "$NOW_ISO" --argjson tu "$NOW_UNIX" --arg sid "$SESSION_ID" \
  ```
- **Why this matters**: The plugin copy streams jq output straight into reads.jsonl, so an interrupted write (for example a full disk) leaves a partial line with no newline and the next append joins onto it. The source builds the whole line first and writes it with one printf. The plugin copy of freshness-session-start.sh also lacks the start-up compaction that drops corrupt lines and trims to seven days, so the file grows without bound and, together with the plugin edit gate, one bad line keeps blocking edits. Graded medium and not higher because the plugin copy is not the path 'superclaude install' uses.
- **Recommendation**: Copy the source versions of freshness-post-read.sh, freshness-file-changed.sh and freshness-session-start.sh into the plugin folder.
- **Orchestrator check**: plugins/superclaude/hooks/scripts/freshness-post-read.sh:42-45 streams jq straight into reads.jsonl while the source (lines 50-53) builds the line and writes it with one printf; the plugin freshness-session-start.sh (97 lines, read in full) has no compaction, which the source has at lines 24-45, and the plugin freshness-file-changed.sh:37 has the same whole-file jq. Lowered from medium: the torn write needs an interrupted append and the plugin copy is not run by any install path.

#### L20. Plugin copy of the edit gate blocks creating new files and fails closed on one corrupt log line
- **File**: `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh:70`
- **Category**: correctness
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#3`)
- **Evidence**:
  ```bash
  if [ "$LAST_READ_TS_UNIX" -le 0 ] 2>/dev/null; then
  ```
- **Why this matters**: When no earlier Read of the target is recorded the plugin copy always blocks with exit 2, so a Write that creates a brand-new file is refused with 'You have not Read ...' although the file cannot be read. The source copy allows the call when the path does not exist. The lookup at lines 60-62 also feeds the whole reads.jsonl to one jq run, so a single torn line stops the stream and every later record is hidden, which blocks edits that were preceded by a valid Read; the source parses line by line with 'fromjson? // empty'.
- **Recommendation**: Copy src/superclaude/hooks/scripts/freshness-pre-edit.sh over the plugin file and remove it from the drift list.
- **Orchestrator check**: plugins/superclaude/hooks/scripts/freshness-pre-edit.sh:70-72 blocks whenever no Read is recorded, with no file-exists test, and lines 60-62 run one jq over the whole reads.jsonl; src/superclaude/hooks/scripts/freshness-pre-edit.sh:66-68 and 82-84 parse line by line and allow a create. Lowered from medium because the plugin hooks.json points at ~/.claude/hooks, which superclaude install fills from the source copy, so nothing runs this plugin script.

#### L21. Plugin copy of the subagent counter builds a file path from an unchecked session id
- **File**: `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh:11`
- **Category**: security
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: medium; id `plugins-docs#5`)
- **Evidence**:
  ```bash
  BG_FILE="$STATE_DIR/bg-agents/$SESSION_ID.txt"
  ```
- **Why this matters**: session_id is read from the hook input with jq and placed in a path with no check, then the script writes to that path and to '<path>.lock'. A session id that contains '../' makes the hook create or overwrite a file outside ~/.claude/state/bg-agents. The source copy rejects any id with characters outside A-Z, a-z, 0-9, dot, underscore and hyphen; the plugin copy never got that guard, and it also blocks on flock with no time limit where the source waits 0.2 seconds. The id normally comes from Claude Code itself, so this is a missing hardening step, not a known exploit.
- **Recommendation**: Copy src/superclaude/hooks/scripts/freshness-subagent-start.sh over the plugin file, and apply the same id check in the other plugin freshness scripts that build per-session paths.
- **Orchestrator check**: plugins/superclaude/hooks/scripts/freshness-subagent-start.sh:10-11 puts session_id into the path unchecked and line 18 uses flock with no time limit; the source has the character check at lines 16-18 and 'flock -w 0.2' at line 25. Lowered from medium: it is a missing hardening step on a script nothing runs, the write is only a counter into a '.txt' path, and the source freshness-pre-edit.sh:39 and freshness-post-read.sh:31 build per-session paths with no check either, so the source is not uniformly guarded.

#### L22. Command name cleanup script cannot find its project root and always exits 1
- **File**: `plugins/superclaude/scripts/clean_command_names.py:38`
- **Category**: correctness
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: medium, confidence: high; id `plugins-docs#8`)
- **Evidence**:
  ```python
  if (current_dir / "plugin.json").exists():
  ```
- **Why this matters**: The script looks for a file named plugin.json in plugins/superclaude, plugins and the repository root. The only tracked manifest is .claude-plugin/plugin.json, so none of the three folders matches and the script raises FileNotFoundError and returns 1 on every run. Even with a root found, it would process '<root>/commands', which at the repository root is the stale sc-*.md folder and not plugins/superclaude/commands.
- **Recommendation**: Delete the script (nothing calls it) or make it take the commands folder as an argument.
- **Orchestrator check**: plugins/superclaude/scripts/clean_command_names.py:33-42 looks for plugin.json in plugins/superclaude, plugins and the repository root; none of the three exists (the only manifest is .claude-plugin/plugin.json), so main() at lines 156-158 prints the error and returns 1, and line 141 would use '<root>/commands'. Lowered from medium: no code calls the script (only two file listings in tests/unit/test_cli_install.py and a README name it), so it is dead code that fails safely before writing anything.

#### L23. Cleanup script removes every line that starts with name:, not only the frontmatter one
- **File**: `plugins/superclaude/scripts/clean_command_names.py:57`
- **Category**: correctness
- **Source**: claude reviewer + independent verifier agent re-read (both) (reviewer grade: low, confidence: high; id `plugins-docs#9`)
- **Evidence**:
  ```python
  name_pattern = re.compile(r"^\s*name\s*:\s*.*$", re.MULTILINE | re.IGNORECASE)
  ```
- **Why this matters**: The docstring and the comment say the pattern removes the name attribute from the YAML frontmatter, but the pattern is applied to the whole file with MULTILINE. Any body line that begins with 'name:' (for example inside a YAML example in a command file) is deleted too, and the file is written back in place with no backup. Graded low because the root lookup failure above stops the script before it reaches this code in this repository.
- **Recommendation**: Limit the substitution to the text between the first two '---' lines.
- **Orchestrator check**: plugins/superclaude/scripts/clean_command_names.py:57 compiles the pattern with MULTILINE and line 64 applies it to the whole file text, not to the frontmatter the docstring at line 47 names; line 109 writes the result back in place. Unreachable in this repository because of the root lookup failure in finding 8.

### 💬 Nits (style, naming, comments)

None.

## Architectural / Cross-Cutting Observations

These were written by the reviewer agents and were NOT re-checked by a second agent.

- **The plugin copy is a recorded, hand-kept stale mirror that still ships in the wheel** (architecture, reviewer grade medium, chunk plugins-docs). 48 of the plugin files that have a source twin differ from it; the list in docs/testing/release/plugin-drift.md matches today's tree exactly and a test freezes it, so the drift is known and deliberate. The plugin also lacks 24 commands, 30 skills, 38 agents and 7 hook scripts that the source has. pyproject.toml lines 77 and 82 still pack the whole plugins folder into the wheel, and 'make build-plugin' cannot run because plugins/superclaude/manifest/ does not exist (the Makefile help text says so). The mirror therefore costs upkeep (six commands, seven hook scripts and one skill must be copied by hand on every change) while no working path delivers it to a user. Recommendation: Decide whether the plugin install path is still wanted. If not, delete plugins/superclaude apart from what tests need and drop it from the wheel; if yes, generate it from src/superclaude in the build so no hand copy is needed. Files: `plugins/superclaude/hooks/hooks.json`, `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh`, `plugins/superclaude/core/RESEARCH_CONFIG.md`, `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`, `plugins/superclaude/mcp/MCP_Tavily.md`, `plugins/superclaude/examples/deep_research_workflows.md`, `docs/testing/release/plugin-drift.md`, `docs/developer-guide/plugin-mirror.md`, `pyproject.toml`
- **Four tracked files give four different version numbers** (docs, reviewer grade low, chunk plugins-docs). pyproject.toml and src/superclaude/__init__.py say 6.5.0, .claude-plugin/plugin.json says 4.3.0, the root VERSION file says 3.7 and src/superclaude/__version__.py says 0.4.0. scripts/build_superclaude_plugin.py line 25 would stamp a built plugin with the VERSION file value, 3.7. Three of these files are outside this chunk; they are listed because the plugin manifest depends on them. Recommendation: Keep one source for the version and delete or generate the others. Files: `pyproject.toml`, `.claude-plugin/plugin.json`, `VERSION`, `src/superclaude/__version__.py`
- **Current documentation matched the command line program in every scripted check** (docs, reviewer grade nit, chunk plugins-docs). Every 'superclaude <group> <subcommand>' pair and every '--option' found in docs/user-guide, docs/getting-started, docs/reference, docs/developer-guide, docs/guides, docs/swarm, docs/eval, docs/mcp, README.md and CONTRIBUTING.md was looked up in src/superclaude/cli. All were found, apart from names the documents themselves mark as removed (for example 'superclaude mcp --uninstall' and 'superclaude uninstall'). Mentions of removed groups (sprint, roadmap, prd, cli-portify, tasklist, cleanup-audit) occur only in release notes, the changelog and the per-release test records under docs/testing, which are history. The check was a text search, so an option that exists on one subcommand but is documented on another would not be caught. Recommendation: No action; recorded so the reader knows what the search covered. Files: `docs/user-guide/cli-groups.md`, `docs/getting-started/installation.md`, `docs/getting-started/upgrading.md`

## Coverage

- **plugins-docs**: 21 files read fully, 19 skimmed, 4 not read. The chunk was far too large to read, so the work was by proof. Mirrors: every plugin file was compared with its source twin (diff -rq, cmp, and a diff of the hook scripts, hooks.json and several agents); the root agents, commands and skills folders were compared by cmp and line count only, so their content was not reviewed for defects. Docs: searched for make targets, 'superclaude' subcommands and options, repository file paths, bare python and pip, pull request and git instructions, and upstream references, then verified hits against the Makefile, pyproject.toml and src/superclaude/cli/main.py; only user-facing and developer folders were checked for paths, while docs/testing, docs/releases, docs/designs and docs/memory were treated as history and only sampled. Options were verified by text search over src/superclaude/cli and src/superclaude/skills, not per subcommand. No command was run to confirm a failure (no make, no pytest, no superclaude); every 'fails' statement is read from source. Secrets: a pattern search over the whole chunk found only ordinary hyphenated words; no secret was found. Not verified: whether 'superclaude update' really skips codegraph as README says, the content of CHANGELOG.md, and any claim inside the 135 files under docs/testing. Deviation from the brief: one doc-option check wrote two temporary files under /tmp and removed them in the same command; nothing else was written outside the result file.

## Audit

- Auggie chunks: 0 (the program is not installed; succeeded: 0, retried: 0, skipped: all)
- Reviewer agent chunks: 1 (unreadable results: 0)
- Findings dropped during grounding: 0 (see `audit.log`)
- Persona cross-check: disabled (no Auggie findings to compare with)
- Reviewer agent model: fable (passed as the Agent tool model argument on every spawn)
- Token cost: not measured
