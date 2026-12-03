d5344b41a0edcb4209f85ac931811871047dc233
Review one task for spec compliance.

Task brief: 
## Task 2: Replace the four sections and the Key Documentation tail

Depends on: Task 1

In the repo-root `CLAUDE.md` replace, in place, the body of four sections and the tail of one. Keep each heading line exactly as it is, including `## 📂 Project Structure`, `## 🔧 Development Workflow`, `## 🔄 Component Sync` and `## Plugin Override — Skill-Creator Workspace Destination`. The `### Essential Commands` subheading is removed with its block. Project Structure body, exactly: Python package in `src/superclaude/` (`core/`, `commands/`, `agents/`, `skills/`, `cli/`, `pm_agent/`, `execution/`, `pytest_plugin.py`); `tests/`, `docs/`, `scripts/`, `KNOWLEDGE.md`. `.claude/` holds dev copies of `src/` made by `make sync-dev`. Development Workflow body, exactly: a fenced `bash` block of these five lines, `make install       # editable install with dev dependencies (ruff included)`, `make test          # full suite; one file: uv run pytest tests/test_file.py -v`, `make lint          # ruff check (make format runs ruff format)`, `make sync-dev      # copy src/superclaude/{skills,agents,commands,hooks,templates} → .claude/` and `make verify-sync   # check src/ and .claude/ agree (run before committing)`, then after the block one line: Other targets (`make verify`, `doctor`, `build-plugin`, `clean`) are in the Makefile; the rest of the command list is in the archive. Component Sync body, exactly: `src/superclaude/` is the source of truth for skills, agents, commands and core files (`superclaude install` reads it). Edit there, run `make sync-dev`, confirm with `make verify-sync`. If you edited `.claude/` directly, copy the change to `src/superclaude/` first. Plugin Override body, exactly: A plugin that makes an eval workspace beside the skill (for example `skill-creator`'s `.claude/skills/<skill-name>-workspace/`) is overridden here: write it to `.dev/eval-workspaces/<skill-name>/`, whatever path the plugin suggests. `.claude/skills/<skill-name>/` is only for the distributable skill package; anything an evaluation, debugging or release run generates goes under `.dev/`. A PreToolUse hook in `.claude/settings.json` rejects writes to `.claude/skills/*-workspace/**`, `.gitignore` blocks committing them, and `.dev/README.md` has the full "where things go" guide. In `## 📝 Key Documentation Files` keep the heading and the `HOW-WE-WORK.md` paragraph byte for byte, then replace everything after it with two paragraphs, exactly: **KNOWLEDGE.md** - accumulated insights and troubleshooting. More docs: `docs/user-guide/`, `docs/developer-guide/`, `docs/reference/`. and Moved out of this file, verbatim: `docs/developer-guide/technical-architecture.md`, section "Moved from CLAUDE.md" (Core Architecture, Testing with PM Agent, Core Development Principles, MCP Server Integration, Development & Installation, Package Information, Required Commands, and the long forms of Project Structure, Development Workflow, Component Sync and Plugin Override). Separate blocks by one blank line as the file does today and end the file with one newline. Before writing, check every claim in these texts against the repo (the directories and files named, the make targets named, what `make sync-dev` copies, the hook and `.gitignore` statements) and log the results; a claim found false is reported and not written.

Acceptance criteria:
- T2.AC1: `./artifacts/t2-claims-check.log` lists each checked claim with its result from a read-only command (directories and files exist, each make target is defined in the `Makefile`, the `sync-dev` recipe copies skills, agents, commands, hooks and templates, `.claude/settings.json` describes the workspace-write hook, `.gitignore` ignores `.claude/*`) and shows no false claim.
- T2.AC2: `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q` passes with its existing pins untouched except the size ceiling that Task 3 lowers (the five rule sections and the worktree section keep their sha256), and `git diff -U0 origin/integration -- CLAUDE.md` has hunks only inside the four named sections and the Key Documentation Files tail (the hunk line ranges are recorded in `./artifacts/t2-hunks.log` and none overlaps the preamble, the Python Environment Rules, the five ABSOLUTE RULE sections or Git Workflow).
- T2.AC3: `./artifacts/t2-size.log` records `wc -c CLAUDE.md` before (22046 on origin/integration) and after the edit, the after value is below 19,000 bytes, and the file is valid UTF-8 ending in exactly one newline.
Global constraints: 
- Edit only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md` and `tests/core/test_project_claude_md_absolute_rules.py`. Nothing under `src/superclaude` or `.claude` changes, no other doc changes, and no other section of `CLAUDE.md` changes. No live model run.
- These stay byte-identical in `CLAUDE.md`: the title and preamble, `## 🐍 Python Environment Rules`, the five `## ABSOLUTE RULE:` sections, `## 🌿 Git Workflow` with the integration branch text, and its `### Parallel Development with Git Worktrees` subsection (the Orca paragraph and the ban on Orca link flags). The `HOW-WE-WORK.md` paragraph of Key Documentation Files stays byte for byte.
- Every existing test and pin in `tests/core/test_project_claude_md_absolute_rules.py` stays unchanged except the size ceiling.
- The original text of each replaced section is taken from `git show origin/integration:CLAUDE.md`, never from a working-tree copy that may already be edited. A section is its heading line to the line before the next `## ` heading, with trailing newlines stripped.
- Run Python only through `uv run`. Do not stage anything under `.claude/` (edit the three files, then `make sync-dev` if a gate needs it).
- Work on branch `ironbelly/issue-769-md2`, based on origin/integration.
Start sha: d5344b41a0edcb4209f85ac931811871047dc233
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T16:06:47Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b): tests/core/test_project_claude_md_absolute_rules.py pins the five ABSOLUTE RULE sections and the worktree section of this file by sha256 (they are not edited) and holds a size ceiling of 22046 that this task leaves for Task 3. The original text of the four replaced sections is held in docs/developer-guide/technical-architecture.md (Task 1).
Package-relative paths: "./artifacts/<file>" in the task text means ".dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/<file>" in the repository.

diff --git a/CLAUDE.md b/CLAUDE.md
index a76677d06..2122d9f72 100644
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -101,102 +101,27 @@ Commands, skills, agents, hooks and core files are copied to `~/.claude/` by `su
 
 ## 📂 Project Structure
 
-**Current v6.1.0 Architecture**: Python package with slash commands
-
-```text
-# Claude Code Configuration (v6.1.0)
-.claude/
-├── settings.json        # User settings
-├── commands/sc/         # Dev copies of the slash commands, synced from src/ by `make sync-dev`
-├── agents/              # Dev copies of the agents, synced from src/ by `make sync-dev`
-└── skills/              # Dev copies of the skills, synced from src/ by `make sync-dev`
-
-# Python Package
-src/superclaude/         # Pytest plugin + CLI tools
-├── core/                # Framework .md files installed to ~/.claude/ (CLAUDE.md, RULES, PRINCIPLES, etc.)
-├── commands/            # Slash command definitions
-├── pytest_plugin.py     # Auto-loaded pytest integration
-├── pm_agent/            # confidence.py, self_check.py, reflexion.py
-├── execution/           # parallel.py, reflection.py, self_correction.py
-├── cli/                 # Python CLI: audit, eval, reflect, swarm, pipeline
-├── agents/              # Agent definition source files (.md)
-└── skills/              # Skill packages (SKILL.md + rules/ + templates/ + scripts/)
-
-# Project Files
-tests/                   # Python test suite
-docs/                    # Documentation (docs/generated/ = CLI pipeline artifacts)
-scripts/                 # Analysis tools (workflow metrics, A/B testing)
-KNOWLEDGE.md             # Accumulated insights
-```
+Python package in `src/superclaude/` (`core/`, `commands/`, `agents/`, `skills/`, `cli/`, `pm_agent/`, `execution/`, `pytest_plugin.py`); `tests/`, `docs/`, `scripts/`, `KNOWLEDGE.md`. `.claude/` holds dev copies of `src/` made by `make sync-dev`.
 
 ## 🔧 Development Workflow
 
-### Essential Commands
-
 ```bash
-# Setup
-make install          # Install editable + dev dependencies (ruff included)
-make verify           # Verify installation (package, plugin, health)
-
-# Testing
-make test             # Run full test suite
-uv run pytest tests/pm_agent/ -v              # Run specific directory
-uv run pytest tests/test_file.py -v           # Run specific file
-uv run pytest -m confidence_check             # Run by marker
-uv run pytest --cov=superclaude               # With coverage
-
-# Code Quality
-make lint             # Run ruff linter
-make format           # Format code with ruff
-make doctor           # Health check diagnostics
-
-# Component Sync (skills + agents)
-make sync-dev         # Copy src/superclaude/{skills,agents,commands,hooks,templates} → .claude/
-make verify-sync      # Check src/ and .claude/ are in sync (CI-friendly)
-
-# Pipelines
-superclaude reflect run <tasklist.md> --fix   # Run the reflect gate
-
-# MCP Servers
-superclaude mcp                              # Interactive install (gateway default)
-superclaude mcp --list                       # List available servers
-superclaude mcp --servers airis-mcp-gateway  # Install AIRIS Gateway (recommended)
-superclaude mcp --servers tavily --servers context7  # Install individual servers (one --servers per server)
-
-# Plugin Packaging
-make build-plugin            # Build plugin artefacts into dist/
-make sync-plugin-repo        # Sync artefacts into ../SuperClaude_Plugin
-
-# Maintenance
-make clean            # Remove build artifacts
+make install       # editable install with dev dependencies (ruff included)
+make test          # full suite; one file: uv run pytest tests/test_file.py -v
+make lint          # ruff check (make format runs ruff format)
+make sync-dev      # copy src/superclaude/{skills,agents,commands,hooks,templates} → .claude/
+make verify-sync   # check src/ and .claude/ agree (run before committing)
 ```
 
-## 🔄 Component Sync
-
-**Source of truth**: `src/superclaude/` is the canonical location for all distributable components (skills, agents, commands, core files). The `superclaude install` CLI reads from here.
-
-**Dev copies**: `.claude/skills/` and `.claude/agents/` in the repo root are convenience copies that Claude Code reads directly during development.
+Other targets (`make verify`, `doctor`, `build-plugin`, `clean`) are in the Makefile; the rest of the command list is in the archive.
 
-**Workflow when adding/editing components**:
-
-1. Edit files in `src/superclaude/skills/` or `src/superclaude/agents/`
-2. Run `make sync-dev` to copy changes to `.claude/`
-3. Run `make verify-sync` to confirm sync (also run before committing)
-
-**If you edited `.claude/` directly** (e.g., iterating on a skill with Claude Code):
+## 🔄 Component Sync
 
-1. Copy your changes to `src/superclaude/` manually
-2. Run `make verify-sync` to confirm both sides match
+`src/superclaude/` is the source of truth for skills, agents, commands and core files (`superclaude install` reads it). Edit there, run `make sync-dev`, confirm with `make verify-sync`. If you edited `.claude/` directly, copy the change to `src/superclaude/` first.
 
 ## Plugin Override — Skill-Creator Workspace Destination
 
-**Override:** The `skill-creator` plugin (and any plugin following the same convention) creates an eval/iteration workspace as a **sibling to the skill directory** — e.g. `.claude/skills/<skill-name>-workspace/`. **In this project that convention is overridden.**
-
-**Destination rule:** When invoking `skill-creator` or any plugin that uses a sibling-workspace convention, the eval workspace **MUST** be written to `.dev/eval-workspaces/<skill-name>/` instead of `.claude/skills/<skill-name>-workspace/`. This applies regardless of any path the plugin itself suggests or attempts.
-
-**Rationale (behavior, not file path):** `.claude/skills/<skill-name>/` is reserved for the distributable skill package (`SKILL.md` + `refs/`, `rules/`, `templates/`, `scripts/`). Anything generated by a skill's evaluation, debugging, or release workflow belongs under `.dev/`, never under `.claude/skills/`. This addendum cites the *sibling-workspace behavior* rather than a specific plugin file or line number so the override survives upstream skill-creator updates.
-
-**Authoritative source:** See `.dev/README.md` for the canonical convention and the full "where things go" decision guide. Enforcement is layered: the PreToolUse hook in `.claude/settings.json` rejects writes to `.claude/skills/*-workspace/**` with a redirect to `.dev/eval-workspaces/<skill-name>/`, and `.gitignore` matches `.claude/skills/*-workspace/` so any misplaced workspace cannot be committed.
+A plugin that makes an eval workspace beside the skill (for example `skill-creator`'s `.claude/skills/<skill-name>-workspace/`) is overridden here: write it to `.dev/eval-workspaces/<skill-name>/`, whatever path the plugin suggests. `.claude/skills/<skill-name>/` is only for the distributable skill package; anything an evaluation, debugging or release run generates goes under `.dev/`. A PreToolUse hook in `.claude/settings.json` rejects writes to `.claude/skills/*-workspace/**`, `.gitignore` blocks committing them, and `.dev/README.md` has the full "where things go" guide.
 
 ## 🌿 Git Workflow
 
@@ -259,8 +184,6 @@ orca worktree rm --worktree name:issue-289-wtrule
 
 **`src/superclaude/core/HOW-WE-WORK.md`** - the routing guide: which command or skill to use for each kind of work, in what order, with which required flags. Edit it here; it installs to `~/.claude/HOW-WE-WORK.md`. After editing, copy it byte-for-byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and re-run the level-table copy into `src/superclaude/core/CLAUDE.md` (tests check both). Never add it as an `@` import.
 
-**KNOWLEDGE.md** - Accumulated insights and troubleshooting
-
-Additional docs in `docs/user-guide/`, `docs/developer-guide/`, `docs/reference/`
+**KNOWLEDGE.md** - accumulated insights and troubleshooting. More docs: `docs/user-guide/`, `docs/developer-guide/`, `docs/reference/`.
 
-Moved out of this file, verbatim: see `docs/developer-guide/technical-architecture.md`, section "Moved from CLAUDE.md": Core Architecture, Testing with PM Agent, Core Development Principles, MCP Server Integration, Development & Installation, Package Information, Required Commands.
+Moved out of this file, verbatim: `docs/developer-guide/technical-architecture.md`, section "Moved from CLAUDE.md" (Core Architecture, Testing with PM Agent, Core Development Principles, MCP Server Integration, Development & Installation, Package Information, Required Commands, and the long forms of Project Structure, Development Workflow, Component Sync and Plugin Override).

Evidence files (read from the repository under .dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/):

--- t2-claims-check.log
     1	== directories and files named in the new texts exist
     2	ok src/superclaude/core
     3	ok src/superclaude/commands
     4	ok src/superclaude/agents
     5	ok src/superclaude/skills
     6	ok src/superclaude/cli
     7	ok src/superclaude/pm_agent
     8	ok src/superclaude/execution
     9	ok src/superclaude/pytest_plugin.py
    10	ok tests
    11	ok docs
    12	ok scripts
    13	ok KNOWLEDGE.md
    14	ok .dev/README.md
    15	== make targets named are defined in the Makefile
    16	ok make install
    17	ok make test
    18	ok make lint
    19	ok make format
    20	ok make sync-dev
    21	ok make verify-sync
    22	ok make verify
    23	ok make doctor
    24	ok make build-plugin
    25	ok make clean
    26	== the sync-dev recipe copies skills, agents, commands, hooks and templates
    27	ok sync-dev copies src/superclaude/skills/
    28	ok sync-dev copies src/superclaude/agents/
    29	ok sync-dev copies src/superclaude/commands/
    30	ok sync-dev copies src/superclaude/hooks/scripts/
    31	ok sync-dev copies src/superclaude/templates
    32	== .claude/settings.json describes the workspace-write hook
    33	matches: 1
    34	== .gitignore ignores .claude/*
    35	line 127:.claude/*
    36	== superclaude install reads src/superclaude (the CLI's package source)
    37	_package_dir uses: 3

--- t2-hunks.log
     1	old-file line ranges this task may change: [(102, 131), (132, 173), (174, 190), (191, 200), (262, 267)]
     2	hunk old lines 104-130 (new +104,1): inside an allowed range = True
     3	hunk old lines 134-135 (new +107,0): inside an allowed range = True
     4	hunk old lines 137-171 (new +109,5): inside an allowed range = True
     5	hunk old lines 174-178 (new +116,1): inside an allowed range = True
     6	hunk old lines 180-186 (new +118,1): inside an allowed range = True
     7	hunk old lines 188-189 (new +120,1): inside an allowed range = True
     8	hunk old lines 193-199 (new +124,1): inside an allowed range = True
     9	hunk old lines 262-264 (new +187,1): inside an allowed range = True
    10	hunk old lines 266-266 (new +189,1): inside an allowed range = True
    11	all hunks inside the allowed ranges: True

--- t2-size.log
     1	CLAUDE.md before (origin/integration): 22046 bytes
     2	CLAUDE.md after: 18563 bytes
     3	ends with exactly one newline:  . \n
     4	valid UTF-8: yes

--- t2-tests.log
     1	== pytest tests/core/test_project_claude_md_absolute_rules.py after the CLAUDE.md edit
     2	
     3	============================== 27 passed in 0.63s ==============================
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
