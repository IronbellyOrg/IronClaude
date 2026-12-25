# Pass 3 groups (14). Each comparator reads only its own section.

Computed input tables (folder `.claude-audit/pass3/inputs/`):
- `exact-duplicates.md`: groups of in-scope files with the same sha256 (95 groups).
- `mirror-plugins-vs-src.md`: every `plugins/superclaude/` file against its `src/superclaude/` counterpart (100 identical, 48 differ, 1 without counterpart).
- `mirror-root-vs-src.md`: root `agents/sc-*.md`, `commands/sc-*.md`, `skills/` against `src/superclaude/` and `plugins/superclaude/`.
- `docs-testing-cross-version.md`: same-named files across the `docs/testing/` release folders.
- `same-name-pairs.md`: files with the same file name in more than one in-scope folder, compared pairwise.

## Group 01: Root files and build infrastructure
Tier: Deep. Files: every tracked file directly in the repository root (`Makefile`, `pyproject.toml`, `package.json`, `uv.lock`, `VERSION`, `update.sh`, `superclaude`, `LICENSE`, `NOTICE`, `README.md`, `CHANGELOG.md`, `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `KNOWLEDGE.md`, `SECURITY.md`, `PROJECT_INDEX.md`, `PROJECT_INDEX.json`, `POST-REFLECT-TASK.md`, `return-contract.yaml`) and `repro/`.
Questions: do the version numbers agree everywhere (`pyproject.toml`, `VERSION`, `package.json`, `src/superclaude/__init__.py`, `src/superclaude/__version__.py`, `.claude-plugin/plugin.json`, README badges)? Which root files are clutter that belongs elsewhere or nowhere? Does `package.json` point at files that exist (`bin/`)? Are Makefile targets broken (targets that call missing scripts or folders)? Does README/CONTRIBUTING describe commands, folders or files that do not exist? Do `CLAUDE.md` and `AGENTS.md` overlap? Inputs: `exact-duplicates.md`.

## Group 02: Scripts
Tier: Deep. Files: `scripts/**` (32), `src/superclaude/scripts/**` (5), `plugins/superclaude/scripts/**` (3), and the shell scripts under `docs/` (`docs/testing/*/c-e2e-run.sh`, `docs/testing/release/e2e-install.sh`, `docs/designs/**/**.sh`).
Questions: which scripts have no caller (Makefile, CI workflows under `.github/workflows/`, `.pre-commit-config.yaml`, commands, skills, tests)? Which do the same job as another script or as a `superclaude` CLI command? Which point at missing paths? Compare the five `c-e2e-run.sh` versions with each other and with `docs/testing/release/e2e-install.sh`. Inputs: `docs-testing-cross-version.md`, `same-name-pairs.md`, `mirror-plugins-vs-src.md`.

## Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`
Tier: Deep for the 48 differing files and the 1 without counterpart; one line each for the 100 identical ones. Files: `plugins/superclaude/**` (149).
Questions: is the mirror maintained at all (who builds it: `scripts/build_superclaude_plugin.py`, `Makefile` targets `build-plugin`/`sync-plugin-repo`; do they work; which tests pin plugin files)? For each differing pair: which side is newer/canonical, what differs (read both), is the drift intended (a pinned baseline such as `docs/testing/release/plugin-drift.md`) or neglect? Which src primitives have no plugin copy (agents 60 vs 21, commands 48 vs 23, core 16 vs 7, skills 392 vs 57 files, hooks 26 vs 17)? Is the whole `plugins/` tree a candidate to regenerate or retire? Inputs: `mirror-plugins-vs-src.md`.

## Group 04: Root `agents/`, `commands/`, `skills/` against `src/superclaude/` and `plugins/superclaude/`
Tier: Deep (directory-level verdict plus the matrix; the single files were profiled in Pass 2). Files: `agents/sc-*.md` (21), `commands/sc-*.md` (20), `skills/confidence-check/**` (2).
Questions: three-way comparison (root copy, src, plugin copy): overlap, which is canonical, what loads the root copy (`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, any install path), is the root copy a stale third copy? One recommendation for the three folders. Inputs: `mirror-root-vs-src.md`.

## Group 05: `docs/testing/` release records
Tier: Medium (directory-level per release folder) with the matrix. Files: `docs/testing/**` (135): `v5.0.0` (25), `v6.0.0` (6), `master-51f0c9a1` (31), `v6.4.0` (42), `v6.4.1` (5), `release` (24), plus loose files.
Questions: how much of each release folder repeats an earlier one (use the computed table)? Which code reads these folders (`src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` rglob, `src/superclaude/skills/sc-release-testing-protocol/**`, tests under `tests/skills/test_release_testing_*`, `tests/docs/**`)? Which folders are pure history that an archive tag could hold, and which must stay because code or tests read them? Is there a written retention rule (`docs/testing/README*`, `docs/developer-guide/release-procedure.md`)? Inputs: `docs-testing-cross-version.md`, `exact-duplicates.md`.

## Group 06: Documentation outside `docs/testing/`
Tier: Medium. Files: `docs/user-guide` (18), `docs/developer-guide` (28), `docs/reference` (19), `docs/designs` (33), `docs/memory` (49), `docs/generated` (7), `docs/swarm` (16), `docs/releases` (7), `docs/guides` (4), `docs/eval` (5), `docs/getting-started` (3), `docs/dev` (3), `docs/mcp` (2), and the single-file folders `docs/Templates`, `docs/agents`, `docs/architecture`, `docs/docs-product`, `docs/onboarding`.
Questions: which documents say the same thing as another document or as a core file under `src/superclaude/core/` (for example command lists, agent lists, flag lists, MCP server lists, install steps)? Which folders overlap in purpose (`docs/dev` vs `docs/developer-guide`, `docs/guides` vs `docs/user-guide`, `docs/generated` vs the rest, `docs/memory` vs `KNOWLEDGE.md`)? Which single-file folders are leftovers? Do the command/agent counts stated in the docs match `src/superclaude/commands/*.md` (48 files) and `src/superclaude/agents/*.md` (60 files)? Inputs: `same-name-pairs.md`, `exact-duplicates.md`.

## Group 07: Templates and examples
Tier: Deep for duplicates, Medium otherwise. Files: `src/superclaude/templates/**` (52), `src/superclaude/examples/**` (4), `plugins/superclaude/examples/**` (2), and every `templates/` folder inside `src/superclaude/skills/*/`.
Questions: which templates are exact or near copies of each other (`src/superclaude/templates/documents/release-spec-template.md` vs `src/superclaude/examples/release-spec-template.md`; `modularization-template-review/**`; skill-local copies of a shared template)? Which templates does no command, skill, agent or installer name? What installs `src/superclaude/templates/` (`src/superclaude/cli/install_templates.py`) and which sub-folders does it copy? Inputs: `exact-duplicates.md`, `same-name-pairs.md`.

## Group 08: Hooks
Tier: Deep. Files: `src/superclaude/hooks/**` (26), `plugins/superclaude/hooks/**` (17), with `src/superclaude/cli/install_hooks.py`, `.claude/settings.json` (referrer only), `.pre-commit-config.yaml` (referrer only), `tests/hooks/**` (directory-level only).
Questions: for every hook script: is it registered (`hooks.json`, `install_hooks.py`, an agent frontmatter, `.claude/settings.json`)? Which scripts are installed but registered nowhere? Do `src/.../hooks.json` and `plugins/.../hooks.json` disagree, and on what? Do hook scripts duplicate each other's helper code (shared functions copied between `freshness-*.sh`, `launch-*.sh`)? Inputs: `mirror-plugins-vs-src.md`.

## Group 09: Installer modules, small CLI modules, configs and static data
Tier: Deep. Files: `src/superclaude/cli/*.py` (top-level modules: `main.py`, the 16 `install_*.py`, `doctor.py`, `ic.py`, `init_lite.py`, `contract.py`, `branch_roles.py`, `vocabulary.py`, `prompt_policy.py`, `pragmatic_helper.py`), `src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/mcp/**` (15), `src/superclaude/modes/**` (8), `src/superclaude/rules/**` (21), `src/superclaude/core/**` (16), `src/superclaude/output-styles/**` (2), `src/superclaude/tools/**`, `src/superclaude/contracts/**`, `src/superclaude/__init__.py`, `src/superclaude/__version__.py`, `src/superclaude/pytest_plugin.py`.
Questions: do the `install_*.py` modules repeat the same copy/backup/list logic (quantify by reading 4 to 6 of them side by side)? Which of `modes/`, `rules/`, `mcp/`, `tools/` are installed or read by anything (name the installer line), and which are leftovers of an older layout? `install_retired_*.py`: what do they retire, and are the retired things still in the tree? Inputs: `same-name-pairs.md`, `exact-duplicates.md`.

## Group 10: Large CLI packages
Tier: Medium. Files: `src/superclaude/cli/review/**` (101), `eval/**` (46), `swarm/**` (44), `audit/**` (43), `observe/**` (37), `pipeline/**` (27).
Questions: per package: is it reachable from `src/superclaude/cli/main.py` (name the `add_command` or import line) or from an entry point, a skill script or a hook? Pass 1/2 found most of `cli/audit/` imported only by tests: confirm or correct at package level (which `cli/audit` modules ARE reached from production, by which line). Cross-package duplication: the same helper written more than once (subprocess runners, `gh`/`git` callers, atomic file write, JSON/YAML load, timestamp helpers, token counting, retry). Name each duplicate family with `path:line` of every copy. Is `cli/pipeline/` (27 files) still used, by what?

## Group 11: Smaller CLI packages and the non-CLI Python packages
Tier: Medium. Files: `src/superclaude/cli/{asks,issue_pipeline,estimate,issue_watch,sweep,recommend,engine,reflect,coord_watch,coord_standing,evidence}/**` (133), `src/superclaude/pr_submit/**` (22), `src/superclaude/pm_agent/**` (5), `src/superclaude/execution/**` (4).
Questions: same as Group 10: reachability per package from `main.py`, entry points, skills or hooks; duplicate helper families across packages with `path:line`; packages that only tests import (`pm_agent`, `execution`: are they used by `pytest_plugin.py` or by anything else?). Do `cli/sweep`, `cli/coord_watch`, `cli/observe` and `cli/engine` overlap in what they read (Orca worker lists, transcripts)?

## Group 12: Tests
Tier: Medium. Files: `tests/**` (about 1500 files in 45 folders; the largest: `tests/skills` 230, `tests/cli` 206, `tests/troubleshoot` 186, `tests/swarm` 153, `tests/audit` 102, `tests/review` 100, `tests/pr_submit` 98).
Questions: tests whose target is dead or test-only code (`tests/audit/**` against `src/superclaude/cli/audit/**`; `tests/pipeline`, `tests/unit`, `tests/integration`); fixture files no test opens (Pass 1/2 list some: do not repeat them, count the family); helper code copied between `conftest.py` files or test modules (name the copies); overlapping test folders (`tests/unit` vs the per-package folders, `tests/cli/eval` vs `tests/cli/**`, `tests/audit` vs `tests/audit-trail`); tests that are always skipped (`pytest.mark.skip`, `skipif(True)`, env gates that nothing sets). Inputs: `exact-duplicates.md`, `same-name-pairs.md`.

## Group 13: Skills
Tier: Medium. Files: `src/superclaude/skills/**` (392 files in about 60 skill folders).
Questions: skills whose `refs/`, `rules/`, `scripts/` or `templates/` files are copies of another skill's files (use the computed tables); the spec-panel family (`sc-spec-panel-stoprule-protocol`, `sc-diffgate`, `sc-review-ledger`, and the commands `spec-panel`, `spec-panel-armb`, `spec-panel-diffgate`, `spec-panel-ledger`, `spec-panel-ponytail`, `spec-panel-stoprule`): how much do the variants overlap and are the experiment arms still needed; skills no command activates and no document names; skill folders without `SKILL.md`; ref files their own `SKILL.md` never names. Inputs: `exact-duplicates.md`, `same-name-pairs.md`.

## Group 14: Agents and commands
Tier: Medium. Files: `src/superclaude/agents/**` (60), `src/superclaude/commands/**` (48).
Questions: agents that overlap (`deep-research.md` vs `deep-research-agent.md`; the `rf-*` family; `issue-worker-t1/t2/t3`; `audit-*`): quantify the overlap of each pair you read; agents no command, skill or other agent spawns (grep the agent name in `src/superclaude/{commands,skills,agents,core}`); commands whose protocol skill does not exist, and skills whose command does not exist; commands that overlap in purpose (`index` vs `index-repo`, `research` vs deep-research agents, `task` vs `tasklist` vs `workflow`, `validate-tests`, `cli-portify`, `roadmap`, `validate-roadmap`): are the older ones still wired to working code (for example a command that calls a `superclaude` CLI group that no longer exists in `src/superclaude/cli/main.py`)?
