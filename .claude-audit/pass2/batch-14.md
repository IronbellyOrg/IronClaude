# Batch 14 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 14

All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`. "Live tree" means `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `.github/`, `Makefile`, `pyproject.toml`, `.pre-commit-config.yaml`; `.dev/` was not counted as a reference. "The package file list" means `_PACKAGE_RESOURCES` in `tests/unit/test_cli_install.py`, which `test_package_resource_class_present` (`tests/unit/test_cli_install.py:847-849`) checks for presence, so removing a listed file fails that test until the list is edited.

## Profiles

### `src/superclaude/mcp/configs/context7.json`

| Field | Value |
|-------|-------|
| **What it does** | A 9-line JSON template that starts the Context7 documentation server with `npx -y @upstash/context7-mcp@latest`. |
| **Nature** | config |
| **References** | Grep `mcp/configs\|mcp_configs\|configs/\w+\.json\|context7\.json` over the live tree: only `tests/unit/test_cli_install.py:132` (package file list) and `:394` (plugin file list). No code opens it. `tests/cli/test_install_mcp_registry.py:45-50` reads this folder but only `morphllm.json`. |
| **CI/CD usage** | None. Grep of `Makefile`, `pyproject.toml`, `.github/**`, `.pre-commit-config.yaml` for `mcp/configs\|mindbase\|MODE_`: 0 hits. It ships in the wheel only because `pyproject.toml:75-78` includes `src/**`. |
| **Superseded by / duplicates** | The installer uses its own table instead: `src/superclaude/cli/install_mcp.py:43-49` (`npx -y @upstash/context7-mcp`, no `@latest`). A byte-identical copy is at `plugins/superclaude/mcp/configs/context7.json` (both read). |
| **Risk notes** | Removing it fails the presence test (lines 132 and 394) until the lists are edited. No runtime effect: the installer never reads it. |
| **Recommendation** | FLAG - STALE - no loader, and its command (`@latest`) disagrees with the installer's table, which no test pins for this file. Action: either delete both copies and the two list entries, or add it to `expected` in `tests/cli/test_install_mcp_registry.py:45` and drop `@latest`. A code path that opens `mcp/configs/*.json` would settle it as KEEP; none was found. |
| **Verification notes** | Read the file and the plugin copy; grepped filename and folder name; read `install_mcp.py:38-53`; read `test_install_mcp_registry.py:43-66`; checked build config and CI files. |

### `src/superclaude/mcp/configs/mindbase.json`

| Field | Value |
|-------|-------|
| **What it does** | A JSON template for a "mindbase" memory server reached through `mcp-remote` at `http://localhost:8001/sse`; its own `_notice` field says "DEPRECATED: Use airis-mcp-gateway instead". |
| **Nature** | config |
| **References** | Same grep as above: only `tests/unit/test_cli_install.py:133`. Grep `mindbase` (case-insensitive) in `src/superclaude/cli`: `install_mcp.py:346` and `:381-382`, which disable or configure mindbase inside the gateway and do not read this file. |
| **CI/CD usage** | None (same checks as `context7.json`). |
| **Superseded by / duplicates** | Superseded by the gateway install path (`install_airis_gateway`, `src/superclaude/cli/install_mcp.py:243`), as the file itself states. Not in the plugin mirror (glob `plugins/**/mcp/configs/**` shows 3 json files, no mindbase). |
| **Risk notes** | Removal fails the presence test at line 133 until edited. The port also disagrees with the gateway code (`MINDBASE_URL=...:18003`, `install_mcp.py:382`). |
| **Recommendation** | FLAG - STALE - self-declared deprecated, no loader, absent from the mirror. Action: delete it and remove `configs/mindbase.json` from `tests/unit/test_cli_install.py:133`. Not marked DELETE only because the reference count is 1 (the file list), not 0. |
| **Verification notes** | Read the file; grepped filename and `mindbase` in the CLI; globbed the plugin mirror; checked CI files. `src/superclaude/mcp/MCP_Mindbase.md` (not in this batch) was not read. |

### `src/superclaude/modes/MODE_Introspection.md`

| Field | Value |
|-------|-------|
| **What it does** | A 43-line text describing a "self-reflection" response style and its flags `--introspect` / `--introspection`. |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:139` (package list) and `:401` (plugin list). `docs/developer-guide/technical-architecture.md:242` and `docs/user-guide/modes.md:5,22` say mode files are shipped but not installed or loaded. Grep `--introspect\|--uc\b\|--ultracompressed\|--task-manage` in `docs/user-guide`: 32 hits (`flags.md` 5, `modes.md` 27). |
| **CI/CD usage** | None. Not copied by `make sync-dev` (`Makefile:125-181` copies skills, agents, commands, hooks, templates, output styles only). |
| **Superseded by / duplicates** | Copy at `plugins/superclaude/modes/MODE_Introspection.md` (existence confirmed, bytes not compared). No `_v2` variant. |
| **Risk notes** | Removal fails the presence test at 139 and 401 and leaves `docs/user-guide/modes.md` describing a mode with no source text. |
| **Recommendation** | KEEP - VERIFIED OK - a documented reference text whose "not installed" status is stated by the docs on purpose; no false technical claim found in it. |
| **Verification notes** | Read the whole file; grepped the filename, `superclaude/modes` and the flag names in `src/superclaude` (flags appear only in the three mode files) and `docs/user-guide`; read the Makefile sync target. |

### `src/superclaude/modes/MODE_Task_Management.md`

| Field | Value |
|-------|-------|
| **What it does** | A 107-line text describing a task-tracking style that writes plan, phase and task notes to `<project>/.superclaude/memory/*.md`. |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:139` and `:401`; `docs/mcp/mcp-integration-policy.md:446` (historical checklist line); `docs/testing/release/plugin-drift.md:61` lists the plugin copy as drifted. |
| **CI/CD usage** | None (same checks as above). |
| **Superseded by / duplicates** | Copy at `plugins/superclaude/modes/MODE_Task_Management.md`, recorded as differing from this one in `docs/testing/release/plugin-drift.md:61` (bytes not compared by me). |
| **Risk notes** | Removal fails the presence test. Low runtime risk: nothing loads it. |
| **Recommendation** | FLAG - STALE - line 60 names "Magic MCP" as the tool for UI work, but that server was removed (`tests/cli/test_install_mcp_registry.py:32-40` asserts `magic` is not in the registry), and line 59 names "MultiEdit". Action: fix lines 59-60 and re-sync the plugin copy. |
| **Verification notes** | Read the whole file; checked the removed-server test; grepped the filename in the live tree; noted the drift record. Whether any session follows the `.superclaude/memory` convention was not checked. |

### `src/superclaude/modes/MODE_Token_Efficiency.md`

| Field | Value |
|-------|-------|
| **What it does** | An 84-line text describing a compressed, symbol-based answer style and its flags `--uc` / `--ultracompressed`. |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:140` and `:402`; the "not installed" statements at `docs/developer-guide/technical-architecture.md:242`; flag documentation in `docs/user-guide/flags.md` and `modes.md` (32 hits for the mode flags). |
| **CI/CD usage** | None (same checks as above). |
| **Superseded by / duplicates** | Copy at `plugins/superclaude/modes/MODE_Token_Efficiency.md` (existence confirmed, bytes not compared). |
| **Risk notes** | Removal fails the presence test and orphans the user-guide section. |
| **Recommendation** | KEEP - VERIFIED OK - documented reference text; it names no file, command or server that is missing. |
| **Verification notes** | Read the whole file; grepped filename and flags; checked sync target and CI files. |

### `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md`

| Field | Value |
|-------|-------|
| **What it does** | A 266-line map of the "Rigorflow Framework" repository (version 5.2, dated 2025-10-29) that says it is loaded into every session by a hook. |
| **Nature** | doc |
| **References** | `src/superclaude/rules/core/ib_agent_core.md:303` and `:977`; `tests/unit/test_cli_install.py:150`. Installed by folder copy to `~/.claude/rules/core/` (`src/superclaude/cli/install_user_setup.py:172-180`). |
| **CI/CD usage** | None. Grep `DIRECTORY_STRUCTURE` in `Makefile`, `.github/**`, `pyproject.toml`: 0. |
| **Superseded by / duplicates** | No superseding file found. The real layout of this repo is described in `CLAUDE.md` and `docs/developer-guide/technical-architecture.md`. |
| **Risk notes** | It is shipped to every user's `~/.claude/rules/core/`; an agent that reads it gets a map of a different repository. Removal needs the list entry at line 150 and the two `ib_agent_core.md` mentions updated. |
| **Recommendation** | FLAG - STALE - it describes things that do not exist here. False claims: (1) lines 3 and 57 say "auto-loaded into LLM context via session hooks", but the installer adds the rules folders to `claudeMdExcludes` and reports "never auto-loaded" (`install_user_setup.py:192-198`); (2) lines 89-94 list `/rf:` commands, none exist (glob `src/superclaude/commands/rf/*`: 0); (3) lines 97-98 list hooks `ibtask_prompt.py` and `load-context2.py`, neither exists (glob: 0); (4) lines 76-77 list `RELEASE_MANIFEST_v2.0.0.md` and `RELEASE_NOTES_v2.0.0.md`, neither exists; (5) line 142 says "Core rules (9 files)", the package list has 10 under `core/`. Action: owner decides between deleting it (and the two mentions) or rewriting it for this repo. |
| **Verification notes** | Read the whole file; globbed the named commands, hooks and release files; read the rules installer; grepped the filename in the live tree. |

### `src/superclaude/rules/core/agent_discipline_hook.md`

| Field | Value |
|-------|-------|
| **What it does** | A 35-line "MANDATORY CHECKPOINT" list of 19 working rules for agents (write to disk, no claims without evidence, follow the delegation prompt). It has no frontmatter. |
| **Nature** | doc |
| **References** | Grep `agent_discipline_hook\|MANDATORY CHECKPOINT` over the live tree: only the file itself and `tests/unit/test_cli_install.py:151`. No hook, command, skill or agent names it. |
| **CI/CD usage** | None. Not in `Makefile` or `.github/**`. |
| **Superseded by / duplicates** | Near-duplicate wording lives in the output style: `src/superclaude/output-styles/pragmatic-helper.md:37,60` and `pragmatic.md:222,303` carry the same "NO UNSOLICITED ADDITIONS" and "FOLLOW YOUR DELEGATION PROMPT" rules. |
| **Risk notes** | Installed to `~/.claude/rules/core/` but excluded from automatic loading (`install_user_setup.py:192-198`), so it has no effect unless something reads it by path; nothing does. Removal needs the list entry at line 151 edited. |
| **Recommendation** | FLAG - STALE - the name says "hook" but no hook reads it, and its content is now carried by the output style. Action: delete it and its list entry, or name the hook that should inject it. Evidence that would settle KEEP: a hook script that reads this path (none in `src/superclaude/hooks/`). |
| **Verification notes** | Read the whole file; grepped name and first line; grepped two of its rule sentences across `src/`; read the rules installer. Whether `pragmatic-subagent.js` injects the helper file was not traced. |

### `src/superclaude/scripts/README.md`

| Field | Value |
|-------|-------|
| **What it does** | A 20-line folder note that lists two scripts and tells maintainers to edit them in `plugins/superclaude/scripts/` first and copy them here. |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:165` only (grep `scripts/README` and the filename context in the live tree). |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | No README in `plugins/superclaude/scripts/` (glob shows `__init__.py`, `clean_command_names.py`, `session-init.sh`). |
| **Risk notes** | Misleads a maintainer about which copy is the source. Removal needs the list entry at line 165 edited. |
| **Recommendation** | FLAG - STALE - false claims: (1) lines 12-18 say the plugin folder is the place to edit, but the project rule is that `src/superclaude/` is the source of truth; (2) line 20 says "In v5.0, the plugin system will use `plugins/` directly", a future tense for a version already passed (docs record 6.x releases); (3) the file list omits `ic` and `__init__.py`, both present. Action: rewrite in 5 lines or delete with its list entry. |
| **Verification notes** | Read the file; globbed both scripts folders; grepped the filename; compared with the Component Sync rule in the project `CLAUDE.md`. |

### `src/superclaude/scripts/clean_command_names.py`

| Field | Value |
|-------|-------|
| **What it does** | A standalone script that finds a `plugin.json` in one of its three parent folders, then rewrites every `commands/*.md` there to remove `name:` lines. |
| **Nature** | script |
| **References** | Grep `clean_command_names` over the live tree: its own usage line (`:10`), the plugin copy's usage line, `src/superclaude/scripts/README.md:7`, `tests/unit/test_cli_install.py:165` and `:407`. No caller, no import. |
| **CI/CD usage** | None. Grep in `Makefile`, `pyproject.toml`, `package.json`, `.pre-commit-config.yaml`, `.github/**`: 0. Not an entry point (`pyproject.toml:65-67`). |
| **Superseded by / duplicates** | Second copy at `plugins/superclaude/scripts/clean_command_names.py` (bytes not compared). No successor found. |
| **Risk notes** | As shipped it cannot run: line 38 looks for `plugin.json` in `src/superclaude`, `src` and the repo root, and the only `plugin.json` in the tree is `.claude-plugin/plugin.json`, so it raises `FileNotFoundError` (line 42). If the lookup were fixed it would be harmful: command files here carry a needed `name:` line (for example `src/superclaude/commands/validate-tests.md:2`) and the regex at line 57 removes any line starting with `name:` anywhere in the file, not only in frontmatter. |
| **Recommendation** | FLAG - STALE - one-time utility for an older plugin layout, unreachable and unsafe for today's command files. Action: delete both copies, the README line and the list entries at `tests/unit/test_cli_install.py:165` and `:407`. Not marked DELETE because the reference count is not 0 (two file-list entries). |
| **Verification notes** | Read the whole script; globbed `**/plugin.json`; grepped the name everywhere listed; checked entry points and CI files. The script was not executed. |

### `src/superclaude/skills/confidence-check/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | An empty file (0 bytes) marking the skill folder as a Python package. |
| **Nature** | source code |
| **References** | `tests/unit/test_cli_install.py:176` (package list) and `:412` (plugin list). Grep for an import of any hyphen-named skill folder (`skills[/.](confidence[-_]check\|...)[/.]__init__\|import_module\(.*skills\|superclaude\.skills\.`) over `src`, `tests`, `scripts`, `plugins`, `docs`: 1 hit, a docstring about a retired module (`src/superclaude/cli/swarm/recipes/bare_review_v1.py:208`). |
| **CI/CD usage** | `make sync-dev` and `make verify-sync` skip it on purpose (`Makefile:133`, `Makefile:203`). `superclaude install` does copy it to `~/.claude/skills/confidence-check/` because the copy ignores only `__pycache__` and `*.pyc` (`src/superclaude/cli/install_skill.py:53-57`). |
| **Superseded by / duplicates** | Copy at `plugins/superclaude/skills/confidence-check/__init__.py`. No superseding file. |
| **Risk notes** | A folder name with a hyphen cannot be imported, so the file does nothing. Removal needs the two list entries edited. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - dead package marker that is also shipped into users' skill folders. Action: remove it (and the plugin copy) together with the other seven markers in this batch in one change, editing the file lists. Evidence that would settle KEEP: any tool that needs it; ruff's rule for folders without `__init__.py` is not configured (`grep INP001` in `pyproject.toml`: 0). |
| **Verification notes** | Read the file (empty); globbed all `__init__.py` under both skills trees; read the Makefile sync lines and the skill installer; grepped for importers. |

### `src/superclaude/skills/sc-adversarial-protocol/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | An empty file marking the hyphen-named skill folder as a Python package. |
| **Nature** | source code |
| **References** | `tests/unit/test_cli_install.py:178` only. Importer grep (pattern in the `confidence-check` profile): 0 real importers. |
| **CI/CD usage** | Skipped by `Makefile:133` and `:203`; copied to users by `install_skill.py:53-57`. |
| **Superseded by / duplicates** | No plugin copy (glob `plugins/superclaude/skills/**/__init__.py` shows only the top level and `confidence-check`). No superseding file. |
| **Risk notes** | None at runtime. The skill's own script (`scripts/validate_scoring.py`) sits in a subfolder with no marker, so it does not depend on this one. Removal needs the list entry at 178 edited. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers and edit line 178. |
| **Verification notes** | Read the file (empty); globbed the skill folder; grepped for importers; read sync and install code. |

### `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json`

| Field | Value |
|-------|-------|
| **What it does** | Three evaluation cases for the code-review skill (review pull request 62, review a branch diff, review the CLI folder), each with pass checks. |
| **Nature** | data |
| **References** | Grep `evals/evals\.json\|evals\.json\|auggie-review-protocol/evals` over the live tree: `tests/unit/test_cli_install.py:183` (file list) and `tests/identity/test_no_typed_names.py:25`, which allows the file with the note "fixture, old default". The skill's own `SKILL.md` and `refs/` never name it. No runner reads it. |
| **CI/CD usage** | None. |
| **Superseded by / duplicates** | An eval workspace for the same skill already exists outside the package, with its own case file: `.dev/eval-workspaces/sc-auggie-review/iteration-1/evals.json` (existence confirmed, content not compared). |
| **Risk notes** | Shipped to every user under `~/.claude/skills/sc-auggie-review-protocol/evals/`. Its checks point at `/config/workspace/IronClaude` (lines 13, 25, 37), an old workspace location, so the "no invented file citations" check would fail or pass wrongly anywhere else. |
| **Recommendation** | FLAG - MISPLACED - evaluation input inside the distributable skill, against the project rule that evaluation material lives under `.dev/eval-workspaces/<skill>/`. Action: compare with the `.dev` copy, keep one there, delete this one, and edit `tests/unit/test_cli_install.py:183` and `tests/identity/test_no_typed_names.py:25`. |
| **Verification notes** | Read the whole file; grepped its name; globbed the `.dev` workspace; read the allow-list line. |

### `src/superclaude/skills/sc-bare-review/SKILL.md`

| Field | Value |
|-------|-------|
| **What it does** | An 80-line skill that tells Claude to run `superclaude swarm run --lens bare-review` on a file (2 to 4 outside models review it) and pass the result file on to the adversarial debate command. |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:186`; `tests/docs/test_post_release_docs.py:694`; `docs/testing/release/G03-review-reflect.md:260`; `docs/designs/sc-release-testing.md:208` (listed as one of four skills with no command); `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:54`; many swarm tests use the string as a caller label (for example `tests/swarm/test_commands_run.py:72`). |
| **CI/CD usage** | Yes: a dedicated pre-commit check, `.pre-commit-config.yaml:159-172`, runs `scripts/precommit_verify_bare_review_sync.sh` when this folder is staged. |
| **Superseded by / duplicates** | The work itself moved into the CLI (`src/superclaude/cli/swarm/lenses/bare_review.py`, `recipes/bare_review_v1.py`); this file is the remaining thin caller. No `_v2`. |
| **Risk notes** | Removing it breaks the pre-commit hook target, the release-test doc and two tests. The stale caller list misleads a reader into thinking four commands use it. |
| **Recommendation** | FLAG - STALE - lines 20-21 say it is invoked by `/sc:troubleshoot`, `/sc:reflect`, `/sc:auggie-review`, `/sc:code-review` and `/sc:adversarial`. Grep `bare-review\|bare_review\|swarm run` in `src/superclaude/{commands,agents,core}/**/*.md`: 1 hit, `commands/swarm-wizard.md:95`, which is not one of those. There is no `code-review` command file at all (glob: absent). `--suspect-source` appears in no command or skill except this file (4 hits, all here). Verified true: the swarm flags it lists exist (`src/superclaude/cli/swarm/commands.py:1440-1545`) and the three test files it names exist. Action: correct the caller list and the hand-off line, or wire a caller. |
| **Verification notes** | Read the whole file; grepped the skill name in `src/superclaude` and tests; globbed the named command files and test files; checked the CLI flags; read the pre-commit entry. |

### `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md`

| Field | Value |
|-------|-------|
| **What it does** | A 135-line description of the per-reviewer output file that the bare-review recipe writes (header fields, findings table, verdict, notes). |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:187`; `docs/dev/migration-skill.md:37` names the `refs/` folder. Grep `refs/templates` in `src/superclaude/cli/**/*.py` and `tests/swarm/**/*.py`: 0 hits for this path. Its own `SKILL.md` names no `refs/` file. |
| **CI/CD usage** | Covered only by the folder-level pre-commit mirror check (`.pre-commit-config.yaml:172`). |
| **Superseded by / duplicates** | Pass 1 called it a second copy of `src/superclaude/cli/swarm/lenses/templates/bare-review-output.md`. It is not: that file is 20 lines with a different table (`Severity, File:line, Title, Evidence, Suspect-source?`), this one documents `ID, Sev, Claim, Cite, SelfConf`. The code reads the lens file (`src/superclaude/cli/swarm/lenses/bare_review.py:35`), never this one. |
| **Risk notes** | Two files with the same name describe two different output shapes. Removal needs the list entry at 187 edited; nothing at runtime changes. |
| **Recommendation** | FLAG - STALE - unread reference doc with one false claim: line 8 says "Validator U-008 asserts this path resolves", but that check runs on the lens's own template path (`bare_review.py:35`; `tests/swarm/test_per_lens_templates.py:124-139`). Verified true: `tests/swarm/test_recipe_no_judging.py`, `tests/swarm/fixtures/bare_review_v1/` and the two named test files exist. Action: decide which of the two same-named files is the contract, link the surviving one from `SKILL.md`, and fix line 8. Whether the documented shape matches `BareReviewV1.render_markdown` was not checked. |
| **Verification notes** | Read both same-named files in full; grepped for readers in CLI code and swarm tests; globbed the named tests and fixtures. |

### `src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | One comment line (`# sc-cleanup-audit skill package`) marking the hyphen-named skill folder as a Python package. |
| **Nature** | source code |
| **References** | `tests/unit/test_cli_install.py:192` only. Importer grep (pattern in the `confidence-check` profile): 0. |
| **CI/CD usage** | Skipped by `Makefile:133` and `:203`; copied to users by `install_skill.py:53-57`. |
| **Superseded by / duplicates** | No plugin copy. No superseding file. |
| **Risk notes** | None at runtime; the skill's only script is a shell file. Removal needs line 192 edited. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. |
| **Verification notes** | Read the file; globbed the skill folder; grepped for importers; read sync and install code. |

### `src/superclaude/skills/sc-cli-eval-protocol/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | One comment line (`# sc-cli-eval skill package`) marking the hyphen-named skill folder as a Python package. |
| **Nature** | source code |
| **References** | `tests/unit/test_cli_install.py:203` only. Importer grep: 0. |
| **CI/CD usage** | Skipped by `Makefile:133` and `:203`; copied to users by `install_skill.py:53-57`. |
| **Superseded by / duplicates** | No plugin copy. No superseding file. |
| **Risk notes** | None at runtime; the folder holds no Python. Removal needs line 203 edited. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. |
| **Verification notes** | Read the file; globbed the skill folder (only `.md` and `.yaml` besides this); grepped for importers. |

### `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`

| Field | Value |
|-------|-------|
| **What it does** | The 1,962-line command driver of the iteration planning skill: one verb per call (`intake`, `pull`, `select`, `apply` and 24 more), each printing one `ITERPLAN ...` status line. |
| **Nature** | script |
| **References** | Grep `iterplan` over the live tree: 115 hits in 49 files. Active ones: `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:15,17`; `src/superclaude/commands/iteration-plan.md`; `src/superclaude/agents/iterplan-worker.md`; tests `tests/skills/iteration_plan/test_driver.py:1`, `test_shared_code_import.py:14`, `test_live_smoke.py:26`, `tests/skills/test_iteration_plan_protocol.py:201`. |
| **CI/CD usage** | Run by pytest through the tests above (`tests/skills/iteration_plan/`). Not named in `Makefile` or `.github/**` directly. |
| **Superseded by / duplicates** | No superseding file found. A sibling skill has its own `scripts/lib` (`sc-iteration-clickup-protocol`), not a replacement. |
| **Risk notes** | Removing or moving it breaks the `/sc:iteration-plan` command, its worker agent and about 20 test files. |
| **Recommendation** | KEEP - VERIFIED OK - live driver; the optional `add_args` hook is fully wired. |
| **Verification notes** | Read all 1,962 lines; counted 28 names in `ALL_VERBS` (lines 76-105) against 28 `register(...)` calls, all matched; traced `add_args`; grepped references and tests. Tests were not run. One note, not a defect: `check qa` is registered with the argument set of `prepare qa` (line 1616), so it accepts `--recheck` and ignores it. |
| **Wiring path** | Declaration: `Verb.add_args: Callable \| None = None` at `iterplan.py:128`, and the `register(..., add_args: Callable \| None = None, ...)` parameter at `iterplan.py:139`, stored at `:144`. Registration: 12 verbs pass a concrete function, at `iterplan.py:407`, `:408`, `:446`, `:619`, `:1173`, `:1504`, `:1599`, `:1616`, `:1711`, `:1835`, `:1890-1895`, `:1957`; the other 16 leave it `None` on purpose (they take only `--run`), for example `:620`, `:806`, `:1214`. Invocation: `build_parser` calls `verb.add_args(p)` at `iterplan.py:223-224`, reached from `_main` at `:281`. No link missing. |

### `src/superclaude/skills/sc-reflect-protocol/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | An empty file marking the hyphen-named skill folder as a Python package. |
| **Nature** | source code |
| **References** | `tests/unit/test_cli_install.py:247` only. Importer grep: 0. |
| **CI/CD usage** | Skipped by `Makefile:133` and `:203`; copied to users by `install_skill.py:53-57`. |
| **Superseded by / duplicates** | No plugin copy. No superseding file. |
| **Risk notes** | None at runtime; the folder holds only `SKILL.md` and `refs/`. Removal needs line 247 edited. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. |
| **Verification notes** | Read the file (empty); globbed the skill folder; grepped for importers. |

### `src/superclaude/skills/sc-reflect-protocol/refs/cost-profile.yaml`

| Field | Value |
|-------|-------|
| **What it does** | An 82-line table of expected token, time and turn costs for the three depths of the reflect review, published so a caller can check its budget before starting. |
| **Nature** | data |
| **References** | Grep `cost-profile\|cost_profile` over the live tree: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1839,1868,1891`; `refs/ops-integration.md:69`; `tests/skills/test_codegraph_adoption.py:134` (the file is one of six scanned for banned tool names); `tests/unit/test_cli_install.py:247`; `Makefile:574-578`. No program parses its numbers. |
| **CI/CD usage** | `Makefile:577-578` has a `sync-cost-profile` target, but it only prints "Hand-edit ..."; nothing generates or checks the file. |
| **Superseded by / duplicates** | No superseding file. Its stated source, `.dev/brainstorms/sc-reflect-rebuild/merged-requirements.md`, exists. |
| **Risk notes** | Removal breaks `test_codegraph_adoption.py` (it reads the path) and three `SKILL.md` mentions. The numbers can drift from the source table unnoticed. |
| **Recommendation** | FLAG - STALE - false claim about its own upkeep: line 10 and line 23 say a make target "regenerates this file", and `refs/ops-integration.md:69` says the target is idempotent, but the target only echoes a reminder. Action: reword those three lines to "edited by hand", or write the generator. Keep the file. |
| **Verification notes** | Read the whole file; read `Makefile:574-578`; grepped readers in `src`, `tests`, `scripts`; read `test_codegraph_adoption.py:118-157`; confirmed the source spec file exists. The numbers were not compared with the spec table. |

### `src/superclaude/skills/sc-release-split-protocol/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | An empty file marking the hyphen-named skill folder as a Python package. |
| **Nature** | source code |
| **References** | `tests/unit/test_cli_install.py:259` only. Importer grep: 0. |
| **CI/CD usage** | Skipped by `Makefile:133` and `:203`; copied to users by `install_skill.py:53-57`. |
| **Superseded by / duplicates** | No plugin copy. No superseding file. |
| **Risk notes** | None at runtime; the folder holds only `SKILL.md` and `refs/`. Removal needs line 259 edited. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. |
| **Verification notes** | Read the file (empty); globbed the skill folder; grepped for importers. |

### `src/superclaude/skills/sc-task-protocol/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | One comment line (`# sc-task skill package`) marking the hyphen-named skill folder as a Python package. |
| **Nature** | source code |
| **References** | `tests/unit/test_cli_install.py:267` only. Importer grep: 0. |
| **CI/CD usage** | Skipped by `Makefile:133` and `:203`; copied to users by `install_skill.py:53-57`. |
| **Superseded by / duplicates** | No plugin copy. No superseding file. |
| **Risk notes** | None at runtime; the folder holds only `SKILL.md`. Removal needs line 267 edited. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. |
| **Verification notes** | Read the file; globbed the skill folder; grepped for importers. |

### `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`

| Field | Value |
|-------|-------|
| **What it does** | A 465-line skill behind `/sc:validate-tests`: Claude reads YAML test cases, applies the task-tier rules by hand (STRICT, EXEMPT, LIGHT, STANDARD) and reports which cases match. |
| **Nature** | doc |
| **References** | Activated by `src/superclaude/commands/validate-tests.md:112`; named at `:135`; routing table `src/superclaude/core/HOW-WE-WORK.md:241`; `tests/core/test_how_we_work_routing_table.py:301,637`; `tests/recommend/fixtures/routing_refresh_cases.json:251-265`; `tests/identity/test_no_typed_names.py:27`. |
| **CI/CD usage** | None directly; the tests above check routing text, not the skill's behaviour. |
| **Superseded by / duplicates** | No superseding file. The sibling `classification-algorithm.yaml` holds the rules in machine form, but this file never names it (only the command does, at `validate-tests.md:72`). |
| **Risk notes** | A user who runs `/sc:validate-tests --all` gets nothing to test. The sample report with "300 tests, 287 pass" (lines 316-319) can be mistaken for a real result. |
| **Recommendation** | FLAG - BROKEN REFS - it describes inputs that do not exist: (1) default folder `tests/sc-task/` (lines 24, 47, 311): glob `tests/sc-task/**` returns 0 files; (2) the seven YAML files of lines 58-64: none exist anywhere under `tests/`; (3) `config/tier-keywords.yaml` (line 374): absent; (4) `--report [path]` "Save detailed report to file" (line 52), but the allowed tools (line 4) are Read, Glob, Grep, TodoWrite, so it cannot write. `HOW-WE-WORK.md:241` already admits the default folder is absent. Action: owner decides between restoring a test suite and retiring the command and skill together. |
| **Verification notes** | Read the whole file and the command file; globbed the default folder, the YAML names and `tier-keywords.yaml`; grepped `validate-tests` in `src`, `tests`, `plugins`. |

### `src/superclaude/skills/sc-validate-tests-protocol/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | One comment line (`# sc-validate-tests skill package`) marking the hyphen-named skill folder as a Python package. |
| **Nature** | source code |
| **References** | Importer grep: 0. Grep `validate-tests` found no file-list entry for this marker in the lines read (`tests/unit/test_cli_install.py:168-269`); the rest of the skills list (lines 270-296) was not read, so a list entry there is possible. |
| **CI/CD usage** | Skipped by `Makefile:133` and `:203`; copied to users by `install_skill.py:53-57`. |
| **Superseded by / duplicates** | No plugin copy. No superseding file. |
| **Risk notes** | None at runtime; the folder holds `SKILL.md` and one YAML file. Check `tests/unit/test_cli_install.py:270-296` for a list entry before removal. |
| **Recommendation** | FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. |
| **Verification notes** | Read the file; globbed the skill folder; grepped for importers; read the Makefile lines. |

### `src/superclaude/templates/documents/GFxAI_Master_Documentation_Template.md`

| Field | Value |
|-------|-------|
| **What it does** | A fill-in documentation outline for a different product, "Ironbelly GameFrame + GFxAI" (a game-engine assistant): business model, pricing, Unreal testing, deployment. |
| **Nature** | doc |
| **References** | Grep `GFxAI_Master` in `src`, `tests`, `scripts`, `plugins`: only `tests/unit/test_cli_install.py:299`. No command, skill or agent names it. Past release transcripts (for example `docs/testing/master-51f0c9a1/c-e2e-transcript.txt:476`) show it being installed. |
| **CI/CD usage** | Copied to `.claude/templates/` by `make sync-dev` (`Makefile:164-173`) and to `~/.claude/templates/documents/` by `superclaude install` (`src/superclaude/cli/install_templates.py:5,47`). |
| **Superseded by / duplicates** | No `_v2`. The generic templates beside it (`prd_template.md`, `technical_reference_template.md`, `tdd_template.md`) cover the same ground without the product name. |
| **Risk notes** | Every user of the framework receives another product's internal documentation outline. Removal needs the list entry at line 299 edited. Six other files in `src/` mention "GFxAI" (count grep), so removing this one does not remove the name from the package. |
| **Recommendation** | FLAG - MISPLACED - product-specific content inside a general framework's installed templates. Action: owner decides whether it ships; if not, move it to that product's repository and edit line 299. No one in this repo reads it, so nothing else changes. |
| **Verification notes** | Read frontmatter and all headings (grep of `GFxAI` and heading lines, first 70 matches up to line 428; the rest of the body was not read); grepped the filename; read the template installer header and the sync target. |

### `src/superclaude/templates/documents/agent_template_analysis.md`

| Field | Value |
|-------|-------|
| **What it does** | An 876-line skeleton for writing a new "analysis or research" agent file, with placeholder tables and copy-in sections. |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:300`; `docs/developer-guide/agent-dispositions.md:58` (a record that the `rf-analyst` agent it modelled was removed). Grep `agent_template_` in `src`, `tests`, `scripts`, `plugins`: every other hit is for the sibling `agent_template_qa.md`. No command, skill or agent names this file. |
| **CI/CD usage** | Copied by `make sync-dev` (`Makefile:164-173`) and installed to `~/.claude/templates/documents/` by `superclaude install`. |
| **Superseded by / duplicates** | Siblings `agent_template_qa.md` and `agent_template_worker.md` share its boilerplate sections (the file says so at lines 411 and 839). No newer version. |
| **Risk notes** | Removal needs the list entry at line 300 edited. An agent built from it would get `permissionMode: bypassPermissions` and 19 tools by default (lines 48-69), which is worth a look before anyone uses it. |
| **Recommendation** | FLAG - STALE - its own line 4 says "COVERS: none (no agent in src/superclaude/agents/ follows this template today)", and nothing reads it. Action: owner decides between deleting it with its list entry and keeping it as an authoring aid; evidence that would settle KEEP is a command or skill that tells an author to start from it (none found). |
| **Verification notes** | Read all 876 lines; grepped the filename and the `agent_template_` prefix; read the dispositions record; checked the template install path. |

## Broken References Found
- [ ] `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:24` -> `tests/sc-task/` - default test folder (also lines 47 and 311); no such folder
- [ ] `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:58` -> `tests/sc-task/test_tier_classification.yaml` and the six other YAML files of lines 59-64 - none exist
- [ ] `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:374` -> `config/tier-keywords.yaml` - file the sample report tells the user to edit; absent
- [ ] `src/superclaude/skills/sc-bare-review/SKILL.md:21` -> `/sc:code-review` (`src/superclaude/commands/code-review.md`) - named as a caller; no such command
- [ ] `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:76` -> `RELEASE_MANIFEST_v2.0.0.md`, `RELEASE_NOTES_v2.0.0.md` - listed as root files; absent
- [ ] `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:89` -> `.claude/commands/rf/` (`task.md`, `taskbuilder.md`, `opinion.md`, `opinion_v2_deterministic.md`) - no `rf` commands in `src/superclaude/commands/`
- [ ] `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:97` -> `.claude/hooks/ibtask_prompt.py`, `.claude/hooks/load-context2.py` - no such hooks in `src/superclaude/hooks/`
- [ ] `src/superclaude/scripts/clean_command_names.py:38` -> `plugin.json` in `src/superclaude`, `src` or the repo root - the only one is `.claude-plugin/plugin.json`, so the script stops with an error
- [ ] `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json:13` -> `/config/workspace/IronClaude` - hardcoded old workspace path (also lines 25 and 37)

## Remaining / Not Audited
- (none)

## Summary
- KEEP: 3 | MOVE: 0 | DELETE: 0 | FLAG: 22 | Broken references: 9

Not checked: no test or script was run (read-only tools only), plugin copies of the three mode files and of `clean_command_names.py` were not compared byte for byte, and the body of the GFxAI template past its headings was not read. Risk to know: the eight `__init__.py` markers and the two unused files in `mcp/configs` and `scripts` all sit in the package file list of `tests/unit/test_cli_install.py`, so any removal must edit that list in the same change.
