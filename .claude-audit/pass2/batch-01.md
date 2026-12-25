# Batch 01 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 01

Search conventions used below: "live tree" means `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `skills/`, `agents/`, `commands/`, root files, `.github/`, `.pre-commit-config.yaml`, `.gitignore`. `.dev/` was searched only to decide whether a file is a one-time artifact. No test was run (no shell in this agent).

Shared evidence for the 20 `agents/sc-*.md` files (cited as "S1" to "S7" in the profiles):

- **S1, no installer reads root `agents/`**: `src/superclaude/cli/install_agents.py:125` reads `package_root / "agents"` (the package folder). `pyproject.toml:74-92` packages only `src/` and `plugins/`. `package.json:11-15` ships only `bin/`, `README.md`, `LICENSE`. `scripts/build_superclaude_plugin.py:16,76` copies from `plugins/superclaude/`, not the root.
- **S2, two tests scan the folder by glob**: `tests/skills/test_issue_worker_agents.py:798` (`_SURFACE_DIRS` holds `"agents"`, read with `rglob("*.md")` at `:872`, skipped if the folder is absent at `:870`) and `tests/skills/test_review_severity_rule.py:28` (`_SCAN_TREES` holds `"agents"`, read through `git ls-files` at `:39`).
- **S3, only one file is pinned by name**: grep `sc-pm-agent` in `tests/` gives 4 hits: `tests/commands/test_help_text_fixes.py:93`, `tests/skills/test_issue_worker_agents.py:967`, `tests/skills/test_review_severity_rule.py:404`, `tests/skills/fixtures/review_severity_sweep_edits.yaml:22`. No other `agents/sc-*` name is pinned (grep `agents/sc-` in `tests/`, `scripts/`, `Makefile`, `pyproject.toml`, `package.json`, `.github/`, `.pre-commit-config.yaml`, `src/superclaude/cli/`, `bin/`: only those hits).
- **S4, a loading convention Pass 1 missed**: `.claude-plugin/plugin.json:2-3` exists at the repository root (plugin name `sc`, version `4.3.0`). Claude Code loads `agents/`, `commands/` and `skills/` at a plugin root by convention, so these files are loadable if the repository is used as a plugin folder. `docs/developer-guide/technical-architecture.md:547` says the plugin system "is planned for a later release; 6.1.0 does not include it". No doc tells a user to load the root as a plugin (grep `\.claude-plugin|plugin\.json|marketplace` in README, CHANGELOG, `docs/getting-started`, `docs/developer-guide`, `docs/releases`, tests, Makefile, `src/superclaude/cli/*.py`: no hit about the root plugin).
- **S5, the copies are old, not current**: every root copy lacks the `model: inherit` and `disallowedTools:` lines its `src/superclaude/agents/` counterpart has (grep `^(name|model|tools|category|...):` on both folders). Line counts differ in every pair. In the one pair read side by side, `agents/sc-backend-architect.md` (48 lines) lacks the "Use Codegraph Safely" step at `src/superclaude/agents/backend-architect.md:37`.
- **S6, no CI use**: grep `agents/sc-|[^/a-z.]agents/\*` in `.github/**`, `.pre-commit-config.yaml`, `.gitignore`, `scripts/**`, `bin/**`: 0 hits.
- **S7, no root-agent cross references**: grep of the `sc-` agent names in `commands/*.md`, `skills/**/*.md`, `agents/*.md` finds only each file's own `name:` line.

How deeply each agent file was read: `sc-README`, `sc-backend-architect`, `sc-repo-index`, `sc-self-review`, `sc-deep-research`, `sc-frontend-architect` in full; `sc-pm-agent` lines 1-60 plus its headings; `sc-business-panel-experts` and `sc-deep-research-agent` lines 1-40; `sc-learning-guide` lines 1-20. The other 10 were checked by line count, frontmatter grep and a grep for paths and commands (pattern `/sc:[a-z-]+|...\.md|mcp__|serena|\.superclaude/`), not read line by line.

## Profiles

### `POST-REFLECT-TASK.md`

| Field | Value |
|-------|-------|
| **What it does** | A 651-line task file (id `TASK-RF-reflect-reviewer-guard-20260622-200400`) for adding six protection layers so a `/sc:reflect` reviewer cannot change the repository it audits. Its status is "Blocked" (line 6) because the final check step was halted (line 52, log entry line 576). |
| **Nature** | one-time artifact |
| **References** | grep `POST-REFLECT-TASK` in the whole tree except `.dev/`: 1 live hit, `tests/review/test_review_card_convert.py:338-339`. That test passes the text `"POST-REFLECT-TASK.md:576: Status set to Blocked"` to a citation parser and checks the parsed tuple; it does not open the file. |
| **CI/CD usage** | None. grep `POST-REFLECT` in `.github/**`, `.pre-commit-config.yaml`, `scripts/**`, `bin/**`, `.gitignore`: 0 hits. |
| **Superseded by / duplicates** | The halted final check was run by hand later: `.dev/reflect/post-reflect-reviewer-guard-20260623185200/REPORT.md:8` says "This run is the corrected manual POST gate". The task's product exists: `src/superclaude/agents/reflect-reviewer.md`. No second copy of the task file was found. |
| **Risk notes** | Removing or moving it breaks no test (the test uses the name as a string only) and no code. The file's own links are dead: its task folder `.dev/tasks/to-do/TASK-RF-reflect-reviewer-guard-20260622-200400/` has no files (lines 28, 106-113, 147, 157), and `spec_path` (line 18) is missing. A reader who trusts "Blocked" would think the work is unfinished when it shipped. |
| **Recommendation** | FLAG — MISPLACED + BROKEN REFS — a finished task file sits at the repository root with a stale "Blocked" status and dead links. Action: the owner decides between moving it to `.dev/tasks/archive/TASK-RF-reflect-reviewer-guard-20260622-200400/` and deleting it. What settles it: whether the follow-up task `.dev/tasks/to-do/TASK-RF-reflect-d1d4-fix-20260623-192000/` (which names this id) still needs this file as input. |
| **Verification notes** | Read lines 1-171 and all headings, status lines and the line 576 log entry. Grepped the file name outside `.dev/`. Read the test at `tests/review/test_review_card_convert.py:333-340`. Globbed `.dev/**/TASK-RF-reflect-reviewer-guard-20260622-200400/*.md` (0 files) and `.dev/reflect-hardening/BUILD_REQUEST-reflect-reviewer-guard*` (0 files). Grepped the task id in `.dev/` (11 files, none is the task folder). Read the POST report header. Not read: lines 172-651 beyond headings. |

### `PROJECT_INDEX.json`

| Field | Value |
|-------|-------|
| **What it does** | A machine-readable summary of the repository (counts, entry points, module lists) written on 2026-10-14 for version 4.3.5. |
| **Nature** | data (generated snapshot) |
| **References** | grep `PROJECT_INDEX` outside `.dev/`: named as a thing to regenerate by `src/superclaude/agents/repo-index.md:17`, `plugins/superclaude/agents/repo-index.md:17`, `agents/sc-repo-index.md:14`; listed as a leftover by `docs/releases/v6.0.0.md:121,209` and `docs/generated/contributor-knowledge-base/repository-overview.md:94`; reported stale by `docs/testing/v6.4.0/post-release-report.md:34,124` and `docs/testing/master-51f0c9a1/post-release-report.md:131`. No code opens the `.json` file (the only code hit, `src/superclaude/execution/reflection.py:321`, opens the `.md`). |
| **CI/CD usage** | None. grep `PROJECT_INDEX` in `.github/**`, `.pre-commit-config.yaml`, `scripts/**`, `bin/**`, `Makefile`: 0 hits. |
| **Superseded by / duplicates** | Same content as `PROJECT_INDEX.md` in another format. `docs/releases/v6.0.0.md:121` names `/sc:graph` and codegraph as the replacement for the removed generator `/sc:index-repo` (`src/superclaude/commands/index-repo.md` does not exist). |
| **Risk notes** | No runtime, CI or test impact if removed. Keeping it misleads any reader or agent that trusts it. |
| **Recommendation** | FLAG — STALE — the snapshot is wrong and nothing can regenerate it. False claims: line 5 says version `4.3.5` (`pyproject.toml:7` is `6.5.0`); lines 62-71 list exactly 8 core files (15 exist in `src/superclaude/core/`); line 109 says 26 skills while `PROJECT_INDEX.md:16` says 36. True claims: both entry points (lines 44, 50; `pyproject.toml:66-67`), `tools/arch_lint.py`, `pr_submit/fsm.py`. Action: delete it together with `PROJECT_INDEX.md`, after the owner decision already requested at `docs/testing/v6.4.0/post-release-report.md:124` ("Owner decision: update or delete"). It is not a DELETE here because that decision is recorded as open. |
| **Verification notes** | Read the whole file (124 lines). Checked version against `pyproject.toml:7` and `src/superclaude/__init__.py:8`. Globbed `src/superclaude/core/*.md` (15 files). Confirmed `src/superclaude/commands/index-repo.md` is absent. Grepped the name outside `.dev/`. Not checked: the file counts on lines 12-21 (no shell to count). |

### `PROJECT_INDEX.md`

| Field | Value |
|-------|-------|
| **What it does** | A human-readable summary of the repository (structure, entry points, core files, tests) written on 2026-10-14 for version 4.3.5. |
| **Nature** | doc (generated snapshot) |
| **References** | `README.md:225` links to it and says it is "an older snapshot that is not kept current". `src/superclaude/execution/reflection.py:321-334` opens `<repo>/PROJECT_INDEX.md` and scores a task lower when the file is missing or older than 7 days. Pass 1 said no code loader exists: that is false for this file. Also named by the three `repo-index` agent copies and the release and post-release docs listed under `PROJECT_INDEX.json`. |
| **CI/CD usage** | None. Same grep as `PROJECT_INDEX.json`: 0 hits in workflows, pre-commit, scripts, Makefile. |
| **Superseded by / duplicates** | Twin of `PROJECT_INDEX.json`. Replacement for the removed generator is `/sc:graph` and codegraph (`docs/releases/v6.0.0.md:121`). |
| **Risk notes** | Removal needs an edit to `README.md:225`. The code reader in `reflection.py` is reached only through `superclaude.execution.intelligent_execute` and `safe_execute`; grep `intelligent_execute|reflect_before_execution|quick_execute|safe_execute` in `src/`, `tests/`, `scripts/`, `docs/`, `pyproject.toml` finds no caller outside `src/superclaude/execution/` itself. So no command, entry point, skill script or hook reaches it, and the file is already "stale" by that code's own 7-day rule. |
| **Recommendation** | FLAG — STALE — this doc describes things that no longer exist. False claims: line 4 version `4.3.5` (now `6.5.0`); line 13 and lines 42-51 "Exactly 8 files on disk" in `core/` (15 exist); line 16 "36 skill packages" against line 73 "Skills (26)" (the file contradicts itself); lines 35-36 list 6 commands and 5 groups (the post-release report at `docs/testing/master-51f0c9a1/post-release-report.md:131` counts 19 groups). True claims: `src/superclaude/modes/` has 7 `MODE_*.md` files; both CLI entry points exist. Action: owner decision, delete both index files and remove `README.md:225`, or build a generator. |
| **Verification notes** | Read the whole file (110 lines). Verified 5 claims against globs of `src/superclaude/{core,modes,mcp,tools,pr_submit,cli}` and `pyproject.toml:7,66-67`. Read `reflection.py:295-341` and grepped its callers. Read `README.md:225`. Not checked: the count of CLI groups (taken from the post-release report, not recounted). |

### `SECURITY.md`

| Field | Value |
|-------|-------|
| **What it does** | An 880-line security policy inherited from the upstream SuperClaude Framework: how to report a flaw, response times, supported versions, and long lists of claimed protections. |
| **Nature** | doc |
| **References** | grep `SECURITY\.md` outside `.dev/`: only `PROJECT_INDEX.md:87` and `PROJECT_INDEX.json:117` (both stale lists). `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:128` is an unrelated file name. GitHub shows a root `SECURITY.md` as the repository's security policy by convention, so zero text references does not make it unused. |
| **CI/CD usage** | None. grep `SECURITY\.md` in `.github/**`, `.pre-commit-config.yaml`, `scripts/**`: 0 hits. No `.github/SECURITY.md` or `docs/SECURITY.md` exists (glob). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | This is the highest-risk file in the batch. A person who finds a flaw in this private fork is told to mail it to an outside person and to file advisories on the upstream repository. That would send private fork details to a party the project rules say never to interact with. |
| **Recommendation** | FLAG — STALE + BROKEN REFS — the policy belongs to another project and routes reports outside this fork. False or dead items: lines 16, 20, 697, 719, 726 give the upstream maintainer's personal email as the contact; lines 711, 733, 871 point at `github.com/SuperClaude-Org/SuperClaude_Framework`; line 48 gives the command `SuperClaude --version` (the entry points are `superclaude` and `ic`, `pyproject.toml:66-67`); lines 178-181 list 4.1.x as the current supported version (package is 6.5.0); line 842 says "Version: 4.1.5", line 840 "Last Updated: December 2024"; lines 735, 773 link `docs/Reference/quick-start-practices.md`, which does not exist in any letter case; lines 774-776, 780-781, 787, 794 link `docs/Developer-Guide/`, `docs/User-Guide/`, `docs/Reference/` with capital letters, while the folders are lower case, so the links fail on a case-sensitive file system. Action: replace with a short policy that names this fork's own contact and GitHub private reporting, or delete. The owner must name the contact. |
| **Verification notes** | Read all 880 lines. Globbed the linked doc targets (found lower-case `technical-architecture.md`, `contributing-code.md`, `testing-debugging.md`, `mcp-servers.md`, `troubleshooting.md`, `agents.md`, `session-management.md`; `quick-start-practices.md` absent; no capitalised folders). Checked entry points in `pyproject.toml`. Grepped the file name. Not checked: whether the repository's GitHub settings show this file as the security policy. |

### `VERSION`

| Field | Value |
|-------|-------|
| **What it does** | A one-line file holding `3.7`. The plugin build script reads it as the plugin version. |
| **Nature** | config |
| **References** | grep `["'/ ]VERSION["')]|VERSION file|read_text.*VERSION|cat VERSION` in `scripts/**`, `Makefile`, `pyproject.toml`, `package.json`, `.github/**`, `src/superclaude/cli/*.py`, `bin/**`, `*.sh`, `.pre-commit-config.yaml`: 1 hit, `scripts/build_superclaude_plugin.py:25`. Reported stale by `docs/testing/v6.4.0/post-release-report.md:34,124`. |
| **CI/CD usage** | Only through `make build-plugin` (`Makefile:84-86`), which `Makefile:607` labels "broken: plugins/superclaude/manifest/ is missing". Confirmed: glob `plugins/superclaude/manifest/**` returns no file, and the script opens `MANIFEST_DIR / "metadata.json"` at line 22 before it reaches `VERSION` at line 25, so the read never happens. No workflow uses it. |
| **Superseded by / duplicates** | `pyproject.toml:7` and `src/superclaude/__init__.py:8` (`6.5.0`) are the real version. Two other stale version values exist: `package.json:3` (`4.1.7`) and `.claude-plugin/plugin.json:3` (`4.3.0`). |
| **Risk notes** | Removal changes nothing today: the script falls back to the metadata value or `0.0.0` when the file is absent (`scripts/build_superclaude_plugin.py:26-30`), and the script cannot run anyway. If the plugin build is repaired while this file stays, the plugin is stamped `3.7`. |
| **Recommendation** | FLAG — STALE — the value is four major versions behind and its only reader cannot run. Action: decide the fate of the plugin build first. If the build is dropped, delete `VERSION` with `scripts/build_superclaude_plugin.py` and the two Makefile targets. If it is repaired, make the script read `pyproject.toml` and delete `VERSION`. What settles it: the owner decision already requested at `docs/testing/v6.4.0/post-release-report.md:124`. |
| **Verification notes** | Read the file. Read all of `scripts/build_superclaude_plugin.py`. Grepped the Makefile for the build targets. Globbed the missing manifest folder. Compared with `pyproject.toml:7`, `package.json:3`, `.claude-plugin/plugin.json:3`. |

### `agents/sc-README.md`

| Field | Value |
|-------|-------|
| **What it does** | A 20-line readme for the root `agents/` folder. It lists three agents and says the files are copies from `plugins/superclaude/agents/`. |
| **Nature** | doc |
| **References** | grep `sc-README\.md` in the live tree: 0 by name. Read only through the folder scans in S2. |
| **CI/CD usage** | None (S6). |
| **Superseded by / duplicates** | `src/superclaude/agents/README.md` (17 lines) is the current readme and says the opposite. |
| **Risk notes** | Removing it breaks no test: neither scan pins it. Keeping it gives a contributor a wrong edit rule. |
| **Recommendation** | FLAG — STALE — every instruction in it is false. False claims: lines 7-9 list files named `deep-research.md`, `repo-index.md`, `self-review.md`, but the folder holds `sc-`-prefixed names and 20 agents, not 3; lines 13-18 say edit `plugins/superclaude/agents/` first and copy to `src/`, while `src/superclaude/agents/README.md:7-13` says `src/` is the source and `plugins/` the copy; line 20 "In v5.0, the plugin system will use `plugins/` directly" is contradicted at version 6.5.0 by `docs/developer-guide/technical-architecture.md:547`. Action: delete it with the rest of root `agents/` once the root-plugin question in S4 is answered. |
| **Verification notes** | Read the whole file. Read `src/superclaude/agents/README.md` in full. Globbed `agents/*` (21 files). Grepped the name. |

### `agents/sc-backend-architect.md`

| Field | Value |
|-------|-------|
| **What it does** | An older copy of the backend design persona agent, renamed `sc-backend-architect`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3 grep). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/backend-architect.md` (59 lines against 48) and `plugins/superclaude/agents/backend-architect.md` (58 lines). The root copy lacks the frontmatter lines `disallowedTools` and `model: inherit` and the codegraph step at source line 37. |
| **Risk notes** | Removal breaks no test (not pinned). It is loadable only through the root plugin convention (S4). |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy that no installer ships. Action: delete with the other root agent copies after the owner confirms the root `.claude-plugin/plugin.json` plugin surface is retired. Not a DELETE here because S4 is a loading convention that cannot be ruled out by grep. |
| **Verification notes** | Read both files in full and compared them line by line. Counted lines by grep. S1, S2, S3, S6 checks. |

### `agents/sc-business-panel-experts.md`

| Field | Value |
|-------|-------|
| **What it does** | A 247-line persona file describing nine business experts for a panel discussion, named `sc-business-panel-experts`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3, S7). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | No current version exists anywhere: the agent was removed by issue 1188 (`CHANGELOG.md:359`; `docs/developer-guide/agent-dispositions.md:26` marks it "removed"). Globs confirm no `src/superclaude/agents/business-panel-experts.md` and no plugin copy. The installer actively deletes installed copies (`src/superclaude/cli/install_retired_data.py:32`). |
| **Risk notes** | Removal breaks no test. Keeping it means the root plugin surface (S4) still offers an agent the project retired on purpose. |
| **Recommendation** | FLAG — STALE — a leftover copy of an agent the project removed. This is the strongest delete candidate among the agent files. Action: delete; the only thing to confirm first is that nobody loads the repository root as a plugin (S4). |
| **Verification notes** | Read lines 1-40 and the frontmatter grep. Checked the changelog, the dispositions page, the retire table and both globs. Not read: lines 41-247. |

### `agents/sc-deep-research-agent.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 185-line copy of the research specialist agent used by `/sc:research`, renamed `sc-deep-research-agent`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3, S7). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/deep-research-agent.md` (272 lines; it has a `tools:` list at line 5 and `model: inherit` at line 29 that the root copy lacks) and the plugin copy. |
| **Risk notes** | Removal breaks no test. Its one command reference, `/sc:research` (line 10), is valid: `src/superclaude/commands/research.md` exists. |
| **Recommendation** | FLAG — STALE (duplicate) — 87 lines behind the source and without its tool limits. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Read lines 1-40. Compared line counts and frontmatter by grep. Checked the command exists by glob. Not read: lines 41-185. |

### `agents/sc-deep-research.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 31-line copy of the short external-research agent, renamed `sc-deep-research`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3, S7). Folder scans only (S2). `agents/sc-README.md:7` names `deep-research.md`, which is not this file's name. |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/deep-research.md` (92 lines, with a `tools:` list and `model: inherit`) and `plugins/superclaude/agents/deep-research.md` (35 lines). |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — a third of the source's length and without its tool limits. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Read the whole file. Compared line counts and frontmatter by grep against the source and plugin copies. S1, S2, S3 checks. |

### `agents/sc-devops-architect.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 48-line copy of the infrastructure and deployment persona agent, renamed `sc-devops-architect`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/devops-architect.md` (58 lines, has `model: inherit` at line 6) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

### `agents/sc-frontend-architect.md`

| Field | Value |
|-------|-------|
| **What it does** | A 48-line persona agent for user-interface work, named `sc-frontend-architect`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3, S7). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | No current version exists: removed by issue 1188 (`CHANGELOG.md:360`; `docs/developer-guide/agent-dispositions.md:37`). No source or plugin copy (globs). The installer retires installed copies (`src/superclaude/cli/install_retired_data.py:33`). |
| **Risk notes** | Removal breaks no test. Keeping it offers a retired agent through the root plugin surface (S4). |
| **Recommendation** | FLAG — STALE — a leftover copy of a removed agent. Action: delete, after the S4 confirmation. |
| **Verification notes** | Read the whole file. Checked the changelog, the dispositions page, the retire table and both globs. |

### `agents/sc-learning-guide.md`

| Field | Value |
|-------|-------|
| **What it does** | A 48-line teaching persona agent, named `sc-learning-guide`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3, S7). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | No current version exists: removed by issue 1188 (`CHANGELOG.md:361`, which says `/sc:explain` now uses `socratic-mentor`; `docs/developer-guide/agent-dispositions.md:47`). No source or plugin copy. Retired by `src/superclaude/cli/install_retired_data.py:36`. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE — a leftover copy of a removed agent. Action: delete, after the S4 confirmation. |
| **Verification notes** | Read lines 1-20. Checked the changelog, the dispositions page, the retire table and both globs. Not read: lines 21-48. |

### `agents/sc-performance-engineer.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 48-line copy of the performance persona agent, renamed `sc-performance-engineer`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/performance-engineer.md` (59 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

### `agents/sc-pm-agent.md`

| Field | Value |
|-------|-------|
| **What it does** | A 686-line copy of the project-management agent (keeps notes in `.superclaude/memory/` and writes lessons after mistakes), renamed `sc-pm-agent`. |
| **Nature** | doc (agent definition) |
| **References** | Pinned by path in three tests: `tests/commands/test_help_text_fixes.py:93` (read at `:112`, checked for wording that promises automatic start), `tests/skills/test_issue_worker_agents.py:967` (must appear among the scanned files), `tests/skills/test_review_severity_rule.py:404` (an allowlist entry for its line 541, "Adds prevention checklist if issues found", which exists at `agents/sc-pm-agent.md:541`). Also `tests/skills/fixtures/review_severity_sweep_edits.yaml:22` (a comment). |
| **CI/CD usage** | Indirect: the three tests above run in the test suite. Not installed (S1). No workflow names it (S6). |
| **Superseded by / duplicates** | `src/superclaude/agents/pm-agent.md` and `plugins/superclaude/agents/pm-agent.md` (718 lines each; the source has `model: inherit`). Unlike the other root copies this one has been kept partly current: line 10 carries the corrected "nothing starts PM Agent ... at session start" wording that the test enforces. |
| **Risk notes** | Deleting it fails three tests: a file-not-found in `test_help_text_fixes.py:112`, the label check at `test_issue_worker_agents.py:973`, and the "stale allowlist entries" check at `test_review_severity_rule.py:455`. |
| **Recommendation** | FLAG — STALE (duplicate) — an unshipped copy that tests force maintainers to keep editing. Action: when root `agents/` is removed, in the same change drop `"agents/sc-pm-agent.md"` from `tests/commands/test_help_text_fixes.py:93`, from the expected list at `tests/skills/test_issue_worker_agents.py:967` (and decide on `commands/sc-pm.md` at `:968`), delete the allowlist entry at `tests/skills/test_review_severity_rule.py:403-406`, and fix the comment at `tests/skills/fixtures/review_severity_sweep_edits.yaml:22`. Until then it must stay. |
| **Verification notes** | Read lines 1-60 and all headings; confirmed line 541. Read the three test sites and the allowlist check logic (`test_review_severity_rule.py:442-458`). Grepped `sc-pm-agent` in `tests/`. Confirmed `/sc:pm` exists (`src/superclaude/commands/pm.md`). Not read: lines 61-686 beyond headings; not checked whether its example paths such as `docs/self-improvement-workflow.md` (lines 451, 632) exist. |

### `agents/sc-python-expert.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 48-line copy of the Python specialist persona agent, renamed `sc-python-expert`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/python-expert.md` (59 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

### `agents/sc-quality-engineer.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 48-line copy of the testing and quality persona agent, renamed `sc-quality-engineer`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/quality-engineer.md` (59 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

### `agents/sc-refactoring-expert.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 48-line copy of the code clean-up persona agent, renamed `sc-refactoring-expert`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/refactoring-expert.md` (59 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

### `agents/sc-repo-index.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 30-line copy of the agent that summarises a repository and tells the main session to refresh `PROJECT_INDEX.md` and `PROJECT_INDEX.json`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3, S7). Folder scans only (S2). `agents/sc-README.md:8` names `repo-index.md`, which is not this file's name. |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/repo-index.md` and `plugins/superclaude/agents/repo-index.md` (36 lines each). The body text is the same as the source; the source adds `disallowedTools`, `model: inherit` and blank lines. |
| **Risk notes** | Removal breaks no test. The content problem is shared with the source: line 28 says "run the automated index task", but the generator `/sc:index-repo` was removed in 6.0.0 (`docs/releases/v6.0.0.md:121`), and line 23 names a `pm/ (TypeScript agents)` folder as an example. |
| **Recommendation** | FLAG — STALE (duplicate) — an unshipped copy of an agent whose stated job has no tool behind it. Action: delete with the other root agent copies after the S4 confirmation. Separate follow-up, outside this file: the source agent `src/superclaude/agents/repo-index.md:17,34` still promises an index refresh that no command performs. |
| **Verification notes** | Read this file and the source in full and compared them. Confirmed `src/superclaude/commands/index-repo.md` is absent. S1, S2, S3 checks. |

### `agents/sc-requirements-analyst.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 48-line copy of the requirements-gathering persona agent, renamed `sc-requirements-analyst`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/requirements-analyst.md` (58 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

### `agents/sc-root-cause-analyst.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 48-line copy of the problem-investigation persona agent, renamed `sc-root-cause-analyst`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/root-cause-analyst.md` (59 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

### `agents/sc-security-engineer.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 50-line copy of the security review persona agent, renamed `sc-security-engineer`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/security-engineer.md` (61 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

### `agents/sc-self-review.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 33-line copy of the agent that checks finished work against four questions (tests run, edge cases, requirements, follow-ups), renamed `sc-self-review`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3, S7). Folder scans only (S2). `agents/sc-README.md:9` names `self-review.md`, which is not this file's name. |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/self-review.md` (40 lines, has `model: inherit`) and `plugins/superclaude/agents/self-review.md` (39 lines). |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Read the whole file. Compared line counts and frontmatter by grep against the source and plugin copies. S1, S2, S3 checks. |

### `agents/sc-socratic-mentor.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 280-line copy of the teaching-by-questions agent, renamed `sc-socratic-mentor`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3, S7). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/socratic-mentor.md` (312 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. Lines 157 and 266-268 name the commands `/sc:socratic-clean-code`, `/sc:socratic-patterns` and `/sc:socratic`; none exists (glob of `src/superclaude/commands/socratic*.md` and `commands/sc-socratic*.md`: 0 files). The source agent has the same dead names at `src/superclaude/agents/socratic-mentor.md:174,298-300`. |
| **Recommendation** | FLAG — STALE (duplicate) + BROKEN REFS — an out-of-date copy that names three commands that do not exist. Action: delete with the other root agent copies after the S4 confirmation. Separate follow-up, outside this file: the same three dead command names in the source agent. |
| **Verification notes** | Grepped all `/sc:` names in the file and in the source; globbed for the command files. Compared line counts and frontmatter by grep. Not read line by line. |

### `agents/sc-system-architect.md`

| Field | Value |
|-------|-------|
| **What it does** | An older 48-line copy of the system design persona agent, renamed `sc-system-architect`. |
| **Nature** | doc (agent definition) |
| **References** | None by name (S3). Folder scans only (S2). |
| **CI/CD usage** | None (S6). Not installed (S1). |
| **Superseded by / duplicates** | `src/superclaude/agents/system-architect.md` (59 lines, has `model: inherit`) and the plugin copy. |
| **Risk notes** | Removal breaks no test. |
| **Recommendation** | FLAG — STALE (duplicate) — an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. |
| **Verification notes** | Line count and frontmatter compared by grep; path and command grep found nothing in it. Not read line by line. |

## Broken References Found

- [ ] `POST-REFLECT-TASK.md:28` -> `.dev/tasks/to-do/TASK-RF-reflect-reviewer-guard-20260622-200400/reflect/pre/REPORT.md` — the whole task folder has no files (also lines 106-113, 147, 157)
- [ ] `POST-REFLECT-TASK.md:18` -> `.dev/reflect-hardening/BUILD_REQUEST-reflect-reviewer-guard-2026-06-22.md` — the driving request is missing (also lines 34, 119)
- [ ] `SECURITY.md:735` -> `docs/Reference/quick-start-practices.md` — no such file in any letter case (also line 773)
- [ ] `SECURITY.md:774` -> `docs/Developer-Guide/technical-architecture.md` — the folder is `docs/developer-guide/`; wrong capital letters (same fault at lines 775, 776, 780, 781, 787, 794 for `docs/User-Guide/` and `docs/Reference/`)
- [ ] `agents/sc-socratic-mentor.md:157` -> `/sc:socratic-clean-code`, `/sc:socratic-patterns` — no such commands (also lines 266-268, with `/sc:socratic`)
- [ ] `agents/sc-repo-index.md:28` -> "the automated index task" — its command `/sc:index-repo` was removed in 6.0.0
- [ ] `agents/sc-README.md:7` -> `deep-research.md`, `repo-index.md`, `self-review.md` — the folder's files are named `sc-*.md`
- [ ] `scripts/build_superclaude_plugin.py:22` -> `plugins/superclaude/manifest/metadata.json` — the folder is missing, so the only reader of `VERSION` cannot run (referrer finding, outside this batch)

## Remaining / Not Audited

- (none). Depth limits are stated per profile: 10 agent copies were checked by line count, frontmatter and reference grep, not read line by line; `POST-REFLECT-TASK.md` lines 172-651 were read by headings only.
- Outside this batch, seen while working: `agents/sc-technical-writer.md` is in the folder but not in this batch list, and root `commands/sc-*.md` (20 files) has the same standing as root `agents/`.

## Summary

- KEEP: 0 | MOVE: 0 | DELETE: 0 | FLAG: 25 | Broken references: 8
- One decision clears 20 of the 25: whether the root plugin surface (`.claude-plugin/plugin.json` with root `agents/`, `commands/`, `skills/`) is retired. If yes, root `agents/` can go in one change that also edits the three tests pinning `agents/sc-pm-agent.md`.
- `SECURITY.md` is the one with real exposure: it sends vulnerability reports to an outside person and to the upstream repository.
- Pass 1 corrections: `PROJECT_INDEX.md` does have a code reader (`src/superclaude/execution/reflection.py:321`), though nothing calls that code; root `agents/` does have a loading convention (the root plugin manifest).
