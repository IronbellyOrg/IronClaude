26191cdf77bef6e625d1ae13ade8103512685d3e
Review one task for spec compliance.

Task brief: 
## Task 1: Archive the four original sections verbatim

In `docs/developer-guide/technical-architecture.md` the last section is `## Moved from CLAUDE.md` (it starts at line 341 and holds seven stage 1 parts, each under a `### ` subheading inside a four-backtick `markdown` fence; the file ends with the closing fence of the `Required Commands` part). After that closing fence append four subsections, in this order, each made of a blank line, the subheading, a blank line, an opening fence line of four backticks followed by `markdown`, the original text of the section, and a closing fence line of four backticks: `### Project Structure (before stage 2)` holding the section that starts at `## 📂 Project Structure`; `### Development Workflow (before stage 2)` holding the section that starts at `## 🔧 Development Workflow` (it includes its `### Essential Commands` code block); `### Component Sync (before stage 2)` holding `## 🔄 Component Sync`; `### Plugin Override (before stage 2)` holding `## Plugin Override — Skill-Creator Workspace Destination`. The text inside each fence is the original section from `git show origin/integration:CLAUDE.md`, byte for byte, trailing newlines stripped. Cut and write it with a short `uv run python -I` script that reads the git output, so no character is retyped, and keep the script out of the repository. Nothing else in the file changes. The sha256 values of the four original parts are `8cc0a4c5720c4c4cc32cc4cb45402aa45601733e97cfd275c34506e646291031` (Project Structure), `84b11166a091abfa10e70b8e2fca2f0dceb1f293222874dac6ff85309010dab2` (Development Workflow), `5b40bae35707a10e49c921319e01b120afe4d429baa8135f18dbb11be6d9b938` (Component Sync) and `59928393b89ce77f54ec83faa05f287b3a7c8df34e234930b7435d3b12619589` (Plugin Override).

Acceptance criteria:
- T1.AC1: `git diff --numstat -- docs/developer-guide/technical-architecture.md` shows only inserted lines and no deleted line, and the four new subheadings appear once each, after the `Required Commands` part, in the order given.
- T1.AC2: `./artifacts/t1-archive-hashes.log` shows, for each of the four parts, the sha256 of the fenced text read back from the archive file next to the sha256 of the same section cut from `git show origin/integration:CLAUDE.md`, and each pair is equal and equals the value named above.
- T1.AC3: `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q` still passes unchanged (the stage 1 archive test reads the same file), and `## Moved from CLAUDE.md` still appears exactly once in the file.
Global constraints: 
- Edit only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md` and `tests/core/test_project_claude_md_absolute_rules.py`. Nothing under `src/superclaude` or `.claude` changes, no other doc changes, and no other section of `CLAUDE.md` changes. No live model run.
- These stay byte-identical in `CLAUDE.md`: the title and preamble, `## 🐍 Python Environment Rules`, the five `## ABSOLUTE RULE:` sections, `## 🌿 Git Workflow` with the integration branch text, and its `### Parallel Development with Git Worktrees` subsection (the Orca paragraph and the ban on Orca link flags). The `HOW-WE-WORK.md` paragraph of Key Documentation Files stays byte for byte.
- Every existing test and pin in `tests/core/test_project_claude_md_absolute_rules.py` stays unchanged except the size ceiling.
- The original text of each replaced section is taken from `git show origin/integration:CLAUDE.md`, never from a working-tree copy that may already be edited. A section is its heading line to the line before the next `## ` heading, with trailing newlines stripped.
- Run Python only through `uv run`. Do not stage anything under `.claude/` (edit the three files, then `make sync-dev` if a gate needs it).
- Work on branch `ironbelly/issue-769-md2`, based on origin/integration.
Start sha: 26191cdf77bef6e625d1ae13ade8103512685d3e
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T16:06:47Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b): tests/core/test_project_claude_md_absolute_rules.py reads this archive file (ARCHIVE_MD, _archived_part_hashes); it is not changed by this task.
Package-relative paths: "./artifacts/<file>" in the task text means ".dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/<file>" in the repository.

diff --git a/docs/developer-guide/technical-architecture.md b/docs/developer-guide/technical-architecture.md
index 86fe40721..9270d8a0c 100644
--- a/docs/developer-guide/technical-architecture.md
+++ b/docs/developer-guide/technical-architecture.md
@@ -565,3 +565,118 @@ uv pip install package           # Install dependencies
 uv run python script.py          # Execute scripts
 ```
 ````
+
+### Project Structure (before stage 2)
+
+````markdown
+## 📂 Project Structure
+
+**Current v6.1.0 Architecture**: Python package with slash commands
+
+```text
+# Claude Code Configuration (v6.1.0)
+.claude/
+├── settings.json        # User settings
+├── commands/sc/         # Dev copies of the slash commands, synced from src/ by `make sync-dev`
+├── agents/              # Dev copies of the agents, synced from src/ by `make sync-dev`
+└── skills/              # Dev copies of the skills, synced from src/ by `make sync-dev`
+
+# Python Package
+src/superclaude/         # Pytest plugin + CLI tools
+├── core/                # Framework .md files installed to ~/.claude/ (CLAUDE.md, RULES, PRINCIPLES, etc.)
+├── commands/            # Slash command definitions
+├── pytest_plugin.py     # Auto-loaded pytest integration
+├── pm_agent/            # confidence.py, self_check.py, reflexion.py
+├── execution/           # parallel.py, reflection.py, self_correction.py
+├── cli/                 # Python CLI: audit, eval, reflect, swarm, pipeline
+├── agents/              # Agent definition source files (.md)
+└── skills/              # Skill packages (SKILL.md + rules/ + templates/ + scripts/)
+
+# Project Files
+tests/                   # Python test suite
+docs/                    # Documentation (docs/generated/ = CLI pipeline artifacts)
+scripts/                 # Analysis tools (workflow metrics, A/B testing)
+KNOWLEDGE.md             # Accumulated insights
+```
+````
+
+### Development Workflow (before stage 2)
+
+````markdown
+## 🔧 Development Workflow
+
+### Essential Commands
+
+```bash
+# Setup
+make install          # Install editable + dev dependencies (ruff included)
+make verify           # Verify installation (package, plugin, health)
+
+# Testing
+make test             # Run full test suite
+uv run pytest tests/pm_agent/ -v              # Run specific directory
+uv run pytest tests/test_file.py -v           # Run specific file
+uv run pytest -m confidence_check             # Run by marker
... (the diff continues with the same four parts; the full diff is git diff 26191cdf77bef6e625d1ae13ade8103512685d3e -- docs/developer-guide/technical-architecture.md, 115 inserted lines)

Evidence files (read from the repository under .dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/):

--- t1-archive-hashes.log
     1	fenced parts in the archive section: 11
     2	Project Structure (before stage 2): archive=8cc0a4c5720c4c4cc32cc4cb45402aa45601733e97cfd275c34506e646291031 git=8cc0a4c5720c4c4cc32cc4cb45402aa45601733e97cfd275c34506e646291031 equal=True
     3	Development Workflow (before stage 2): archive=84b11166a091abfa10e70b8e2fca2f0dceb1f293222874dac6ff85309010dab2 git=84b11166a091abfa10e70b8e2fca2f0dceb1f293222874dac6ff85309010dab2 equal=True
     4	Component Sync (before stage 2): archive=5b40bae35707a10e49c921319e01b120afe4d429baa8135f18dbb11be6d9b938 git=5b40bae35707a10e49c921319e01b120afe4d429baa8135f18dbb11be6d9b938 equal=True
     5	Plugin Override (before stage 2): archive=59928393b89ce77f54ec83faa05f287b3a7c8df34e234930b7435d3b12619589 git=59928393b89ce77f54ec83faa05f287b3a7c8df34e234930b7435d3b12619589 equal=True

--- t1-tests.log
     1	== pytest tests/core/test_project_claude_md_absolute_rules.py
     2	
     3	============================== 27 passed in 2.01s ==============================
     4	== count of the archive heading
     5	1
     6	== git diff --numstat
     7	115	0	docs/developer-guide/technical-architecture.md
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
