2dd6b052b77edb06d78bd792d9a29be194683996
Review one task for spec compliance.

Task brief: 
## Task 1: Append the "Moved from CLAUDE.md" section to the developer archive

In `docs/developer-guide/technical-architecture.md` (17,391 bytes today, no such section yet) append a top-level `## Moved from CLAUDE.md` section with a one-sentence intro and one subsection per part, in CLAUDE.md order, each titled with the part's own heading text and holding the part's exact bytes inside a four-backtick fence opened with ````markdown and closed with ````. The seven parts, cut from `git show HEAD:CLAUDE.md`: `## 📦 Core Architecture`, `## 🧪 Testing with PM Agent`, `## 💡 Core Development Principles`, `## 🔧 MCP Server Integration`, `## 🚀 Development & Installation` (it holds the `Plugin System (Not Yet Available)` note), `## 📊 Package Information`, and `### Required Commands`. The Required Commands part runs from its heading line up to, not including, the blank line before `## 📂 Project Structure`, and so ends with the closing fence of its bash block. The fence keeps the text byte for byte, including each part's own heading line, and the four-backtick fence cannot clash with the three-backtick blocks inside the parts (CLAUDE.md holds no four-backtick run).

Acceptance criteria:
- T1.AC1: The archive file ends with a `## Moved from CLAUDE.md` section holding exactly seven fenced parts, and every text before that section is unchanged (`git diff` of the file shows added lines only).
- T1.AC2: Each fenced part is byte-identical to its cut from `git show HEAD:CLAUDE.md` (check by cutting both with the same code and comparing sha256, not by eye); the parts total about 7,400 bytes.
- T1.AC3: No part contains a four-backtick run, so each fence closes where intended.
Global constraints: 
- Edit only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md` and `tests/core/test_project_claude_md_absolute_rules.py`. No change under `src/superclaude`, `plugins`, `.claude` or any other test.
- Work on branch `ironbelly/issue-769-md1`, which is stacked on PR 1122 (that branch holds the test file and its pins). Do not merge, rebase onto anything else, or touch PR 1122's branch.
- Cut every part from the pre-trim text of CLAUDE.md, read with `git show HEAD:CLAUDE.md` before the first edit of CLAUDE.md; a part is the heading line up to, not including, the next line that starts with `## `, except the Required Commands block (below). Hash and compare every part after stripping its trailing newlines (`rstrip("\n")`), on both sides, so the blank line between parts never decides a pin.
- Keep byte-identical: the ABSOLUTE RULE sections on skill invocation, on `.claude/` contents, on `.dev/tasks/` and on the PR target (its Orca paragraph and the ban on Orca link flags `--issue` and `--pr` included), the hardcode rule text through its Rationale paragraph, the whole Git Workflow section (the integration branch text and the worktree subsection included), Project Structure, Development Workflow, Component Sync, Plugin Override and Key Documentation Files (except the one pointer line added to the last).
- Run Python only through `uv run`. Do not stage anything under `.claude/`. No live model run.
Start sha: 2dd6b052b77edb06d78bd792d9a29be194683996
Diff against the start snapshot: 
Codegraph context: index_state=stale checked_at=2026-12-03T09:27:54Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b ran on the Grep/Read floor: the task appends text to a documentation file and changes no symbol).

diff --git a/docs/developer-guide/technical-architecture.md b/docs/developer-guide/technical-architecture.md
index a47709df4..86fe40721 100644
--- a/docs/developer-guide/technical-architecture.md
+++ b/docs/developer-guide/technical-architecture.md
@@ -337,3 +337,231 @@ There is no way to add a mode that switches on by itself. Modes ship under `src/
 ## Summary
 
 SuperClaude is mostly a well-organized collection of context files that Claude Code reads to modify its behavior, plus a Python CLI and a set of hook scripts that do run. The context files carry the workflows and expertise; the CLI installs and checks them and runs the long multi-step pipelines; the hooks keep sessions honest about what has been read and keep the code graph indexed.
+
+## Moved from CLAUDE.md
+
+These parts were moved out of the repo-root `CLAUDE.md` by issue 769 (start-up token trim, stage 1). Each part is kept byte for byte, heading line included, inside a four-backtick fence; `tests/core/test_project_claude_md_absolute_rules.py` pins the sha256 of every part.
+
+### 📦 Core Architecture
+
+````markdown
+## 📦 Core Architecture
+
+### Pytest Plugin (Auto-loaded)
+
+Registered via `pyproject.toml` entry point, automatically available after installation.
+
+**Fixtures**: `confidence_checker`, `self_check_protocol`, `reflexion_pattern`, `token_budget`, `pm_context`
+
+**Auto-markers**:
+
+- Tests in `/unit/` → `@pytest.mark.unit`
+- Tests in `/integration/` → `@pytest.mark.integration`
+
+**Custom markers**: `@pytest.mark.confidence_check`, `@pytest.mark.self_check`, `@pytest.mark.reflexion`
+
+### PM Agent - Three Core Patterns
+
+**1. ConfidenceChecker** (src/superclaude/pm_agent/confidence.py)
+
+- Pre-execution confidence assessment: ≥90% required, 70-89% present alternatives, <70% ask questions
+- Prevents wrong-direction work, ROI: 25-250x token savings
+
+**2. SelfCheckProtocol** (src/superclaude/pm_agent/self_check.py)
+
+- Post-implementation evidence-based validation
+- No speculation - verify with tests/docs
+
+**3. ReflexionPattern** (src/superclaude/pm_agent/reflexion.py)
+
+- Error learning and prevention
+- Cross-session pattern matching
+
+### Parallel Execution
+
+**Wave → Checkpoint → Wave pattern** (src/superclaude/execution/parallel.py):
+
+- 3.5x faster than sequential execution
+- Automatic dependency analysis
+- Example: [Read files in parallel] → Analyze → [Edit files in parallel]
+
+### Slash Commands (v6.1.0)
+
+- Install via: `pipx install git+https://github.com/IronbellyOrg/IronClaude && superclaude install` (the PyPI `superclaude` package is the upstream project, not this fork)
+- Commands installed to: `~/.claude/commands/sc/`
+- Available: run `/sc:help` to list every installed command and skill
+
+> **Note**: A TypeScript plugin system is planned for a later release; it is not part of 6.1.0.
+````
+
+### 🧪 Testing with PM Agent
+
+````markdown
+## 🧪 Testing with PM Agent
+
+### Example Test with Markers
+
+```python
+@pytest.mark.confidence_check
+def test_feature(confidence_checker):
+    """Pre-execution confidence check - skips if < 70%"""
+    context = {"test_name": "test_feature", "has_official_docs": True}
+    assert confidence_checker.assess(context) >= 0.7
+
+@pytest.mark.self_check
+def test_implementation(self_check_protocol):
+    """Post-implementation validation with evidence"""
+    implementation = {"code": "...", "tests": [...]}
+    passed, issues = self_check_protocol.validate(implementation)
+    assert passed, f"Validation failed: {issues}"
+
+@pytest.mark.reflexion
+def test_error_learning(reflexion_pattern):
+    """If test fails, reflexion records for future prevention"""
+    pass
+
+@pytest.mark.complexity("medium")  # simple: 200, medium: 1000, complex: 2500
+def test_with_budget(token_budget):
+    """Token budget allocation"""
+    assert token_budget.limit == 1000
+```
+````
+
+### 💡 Core Development Principles
+
+````markdown
+## 💡 Core Development Principles
+
+### 1. Evidence-Based Development
+
+**Never guess** - verify with official docs (Context7 MCP, WebFetch, WebSearch) before implementation.
+
+### 2. Confidence-First Implementation
+
+Check confidence BEFORE starting: ≥90% proceed, 70-89% present alternatives, <70% ask questions.
+
+### 3. Parallel-First Execution
+
+Use **Wave → Checkpoint → Wave** pattern (3.5x faster). Example: `[Read files in parallel]` → Analyze → `[Edit files in parallel]`
+
+### 4. Token Efficiency
+
+- Simple (typo): 200 tokens
+- Medium (bug fix): 1,000 tokens
+- Complex (feature): 2,500 tokens
+- Confidence check ROI: spend 100-200 to save 5,000-50,000
+````
+
+### 🔧 MCP Server Integration
+
+````markdown
+## 🔧 MCP Server Integration
+
+**Recommended**: Use **airis-mcp-gateway** for unified MCP management.
+**HIGHEST PRIORITY SERVER**
+Auggie MCP should be used whenever broader codebase context and knowledge would be valuable.  It is free and costs little to no tokens
+
+```bash
+superclaude mcp  # Interactive install, gateway is default (requires Docker)
+```
+
+**Gateway Benefits** (advertised figures, also used in this repo's installer text; not measured here; UNVERIFIED): 60+ tools, 98% token reduction, single SSE endpoint, Web UI
+
+**Servers the gateway can offer** depend on the backend configuration the installer downloads from the upstream gateway repository; that content and its availability are UNVERIFIED here:
+
+- **Tavily**: Web search (Deep Research)
+- **Context7**: Official documentation (prevent hallucination)
+
+**Built-in install, successful fresh-template path: Mindbase and Airis Agent are disabled.** When the installer downloads the backend configuration (`mcp-config.json`) and parses it, it marks any `mindbase` and `airis-agent` entries `enabled: false`, because their containers are not in the distribution Compose file (`src/superclaude/cli/install_mcp.py`). Other paths differ: an already-existing `mcp-config.json` is reused unchanged, a failed download (non-zero exit) writes a minimal default config, any other exception writes an empty config, and an unparseable download is used as-is. Do not assume every installation matches, and whether the gateway honors the disabled flag at runtime is UNVERIFIED. The manual guides (`src/superclaude/mcp/MCP_Mindbase.md`, `src/superclaude/mcp/MCP_Airis-Agent.md`) describe a separate git clone plus `docker compose up` deployment; whether MindBase is available there is UNVERIFIED.
+
+**Individual servers (not in the gateway; install with `superclaude mcp --servers <name>`)**:
+
+- **Morphllm** (`morphllm-fast-apply`): Fast bulk edits (needs `MORPH_API_KEY`)
+- **Auggie** (`auggie`): Codebase context retrieval (needs the global `auggie` npm binary and a one-time `auggie login`)
+
+**Optional**: Playwright (browser automation)
+
+**Usage**: TypeScript plugins and Python pytest plugin can call MCP servers. Always prefer MCP tools over speculation for documentation/research.
+````
+
+### 🚀 Development & Installation
+
+````markdown
+## 🚀 Development & Installation
+
+### Current Installation Method (v6.1.0)
+
+**Standard Installation**:
+
+```bash
+# Option 1: pipx (recommended; the PyPI "superclaude" package is upstream, so install from the fork)
+pipx install git+https://github.com/IronbellyOrg/IronClaude
+superclaude install        # Installs core files, commands, agents, skills, hooks, templates and user setup
+
+# Option 2: From a clone
+git clone https://github.com/IronbellyOrg/IronClaude.git
+cd IronClaude
+uv venv && make install && uv run superclaude install
+```
+
+**`superclaude install` installs these component types (plus ccsession, hooks, templates and user setup)**:
+
+1. Core framework files (`.md`) → `~/.claude/`
+2. Slash commands (`.md`) → `~/.claude/commands/sc/`
+3. Agent definitions (`.md`) → `~/.claude/agents/`
+4. Skills (directories with `SKILL.md`) → `~/.claude/skills/`
+
+**Development Mode**:
+
+```bash
+# Install in editable mode
+make install
+
+# Run tests
+make test
+
+# Verify installation
+make verify
+```
+
+### Plugin System (Not Yet Available)
+
+The TypeScript plugin system (`.claude-plugin/`, marketplace) is planned for a later release; 6.1.0 does not include it.
+See `docs/plugin-reorg.md` for details.
+````
+
+### 📊 Package Information
+
+````markdown
+## 📊 Package Information
+
+**Package name**: `superclaude`
+**Version**: 6.1.0 (see `version` in `pyproject.toml`)
+**Python**: >=3.10
+**Build system**: hatchling (PEP 517)
+
+**Entry points**:
+
+- CLI: `superclaude` command
+- Pytest plugin: Auto-loaded as `superclaude`
+
+**Dependencies**:
+
+- pytest>=7.0.0
+- click>=8.0.0
+- rich>=13.0.0
+````
+
+### Required Commands
+
+````markdown
+### Required Commands
+
+```bash
+# All Python operations must use UV
+uv run pytest                    # Run tests
+uv run pytest tests/pm_agent/   # Run specific tests
+uv pip install package           # Install dependencies
+uv run python script.py          # Execute scripts
+```
+````

Task-owned evidence file (full contents on disk): .dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t1-part-hashes.txt lists sha256, byte length and heading of each part cut by the plan rule (rstrip of newlines) from the pre-trim CLAUDE.md, which is unchanged at HEAD (`git show HEAD:CLAUDE.md`, 29163 bytes); its last line `total 7387` is the sum of the seven part lengths in bytes. Four-backtick check: `grep -c "````" CLAUDE.md` printed 0 before the edit.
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
