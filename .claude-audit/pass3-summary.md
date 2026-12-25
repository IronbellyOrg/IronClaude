# Pass 3 Summary: Cross-cutting comparison

**Date Range**: 2026-12-25 to 2026-12-25
**Total Batches**: 14 groups (in Pass 3 the unit of work is a group of related files, not a batch)
**Total Files Audited**: about 3,323 group memberships in 14 groups (sum of each report's "Files in group" line; some files sit in two groups, and group 12 is given as "about 1500")
**Coverage**: 14 of 14 groups complete (100% of groups). The group reports do not give a file-level percentage.

---

## In plain words

Background: Pass 3 compared files across folders to find copies, near copies, files in the wrong place and files nothing uses. Fourteen comparison agents each wrote one group report; this file merges them. Nothing in the repository was changed.
What each answer does: No answer needed. Every item below is a recommendation for the final audit report. Items that need the owner's choice say so in their own text (for example: retire or regenerate the `plugins/superclaude/` copy; retire the three root folders `agents/`, `commands/`, `skills/`).
Risks: Most overlap percentages marked "estimated by reading" are a reader's estimate, not a measured diff. No agent had a shell, so no test, build or `git` command was run. Many long files were read only in part (see "Not Audited"). Four findings had incomplete "references to update" lists; the missing references are added here from the spot-check.

---

## Aggregate Summary

Counts are the sum of each group report's own summary line. KEEP mixes units (files in most groups, folders in groups 05, 11 and 13). A finding reported by two groups is counted in both groups here and listed once below.

| Category | Count | % of Total |
|----------|-------|-----------|
| DELETE | 2 | 0.2% |
| CONSOLIDATE | 37 | 4.2% |
| MOVE | 5 | 0.6% |
| FLAG | 135 | 15.4% |
| KEEP | 667 | 76.1% |
| BROKEN REF | 30 | 3.4% |
| **Total** | **876** | **100%** (rounded) |

Of the 135 FLAG, 42 are the root `agents/`, `commands/` and `skills/` files that group 04 carried from Pass 2. The list below holds 99 numbered findings: 2 DELETE, 13 CONSOLIDATE (covering 37 files), 5 MOVE and 79 FLAG.

---

## Coverage Metrics

- **Files in scope**: about 3,323 group memberships (see the header). The orchestrator's inventory total is not restated in the group reports.
- **Files audited**: 251 individual profiles, plus directory-level assessments and sampled reads in every group (per-group figures are in the index table near the end).
- **Coverage percentage**: 14 of 14 groups complete. File-level percentage not computed.
- **Files not reached**: see "Not Audited".
- **Default exclusions applied**: hidden paths (`.claude/`, `.dev/`, `.github/` and anything starting with `.`), BMAD directories, audit output (`.claude-audit/`). Several reports state that `.dev/` was not searched, as instructed. Hidden files were cited only as referrers (`.claude-plugin/plugin.json`, `.claude/settings.json`, `.pre-commit-config.yaml`, `.gitignore`).
- **Find-fallback exclusions**: not applicable (no group report mentions a non-git file listing).
- **Project exclusions applied**: none stated in the group reports.

---

## Findings by action

Each finding has a number (D for DELETE, C for CONSOLIDATE, M for MOVE, F for FLAG), the group or groups that reported it, and a tag saying whether it is new in Pass 3 or already tracked in Pass 1 or Pass 2. "Computed" means the figure comes from the orchestrator's measured tables under `.claude-audit/pass3/inputs/`.

### DELETE (2)

**Group 01**

- **D-1. `return-contract.yaml`** (repository root). New in Pass 3. It is the leftover result file of one finished run of `superclaude cli-portify`, a command removed in 6.0.0 (`docs/releases/v6.0.0.md:118`). Evidence: grep `suggested_resume_budget|release-spec-synthesis|resume_command` gives 0 hits in `src/`, `tests/`, `scripts/` and `plugins/`; hits only in `KNOWLEDGE.md:309` (a different feature) and `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:273,294,307,519` (which shows this file shape as that command's output). Its writer is gone: Glob of `src/superclaude/commands/cli-portify.md`, `src/superclaude/cli/cli_portify/**` and `src/superclaude/skills/sc-cli-portify*/SKILL.md` returns 0 files. Side effect of keeping it: `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:286-287` refuses a report folder that already holds a file of this name. Overlap with the same-named files that script writes: 0% of fields. Action: delete the file.

**Group 02**

- **D-2. `scripts/githubhttps.sh`**. Already tracked in Pass 1 (DELETE); re-confirmed in Pass 3. It rewrites the user's global git settings to use HTTPS for GitHub and probes an unrelated outside repository. Evidence: pattern `githubhttps` gives 0 hits in `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `skills/`, `agents/`, `commands/`, `.github/`, `Makefile`, `.pre-commit-config.yaml`, `pyproject.toml`, `package.json`, `update.sh`, the root `*.md` files and `.claude/settings.json`. Action: delete the file.

### CONSOLIDATE (13 findings covering 37 files)

**Group 03 (32 files in `plugins/superclaude/`; the canonical side is always the `src/superclaude/` file of the same relative path).** All are new in Pass 3 as single-file verdicts. Each differing file is listed in `docs/testing/release/plugin-drift.md:16-63`; refreshing one means deleting its line there, or `tests/skills/test_release_testing_baselines.py:111` fails. All of them disappear if the whole plugin copy is retired (finding F-10).

- **C-1. Ten persona agents** under `plugins/superclaude/agents/`: `backend-architect.md`, `performance-engineer.md`, `python-expert.md`, `quality-engineer.md`, `refactoring-expert.md`, `root-cause-analyst.md`, `security-engineer.md`, `self-review.md`, `system-architect.md`, `technical-writer.md`. Overlap with the source file: 99 to 100% (computed, 1 differing line each). The plugin copy lacks one line, the "Use Codegraph Safely" action (source line 37; line 39 in `security-engineer.md`; line 38 in `self-review.md`). References: `tests/agents/test_agent_frontmatter_policy.py:18`, `tests/unit/test_cli_install.py:353-361`, `tests/skills/test_issue_worker_agents.py:793`. Action: replace each with the source file; nothing unique to keep.
- **C-2. `plugins/superclaude/agents/socratic-mentor.md`**. Overlap 100% (4 differing lines). Plugin lines 184-187 still name the removed Sequential tool server (`sequential_thinking_integration`); the source says `native_reasoning`. Action: replace with the source file.
- **C-3. `plugins/superclaude/agents/deep-research-agent.md`**. Overlap 87% (67 differing lines). The plugin copy has no `tools:` list and no "Tavily first" rule; source lines 3-29 add both, so the plugin copy is unrestricted where the source allows 23 named tools. Action: replace with the source file.
- **C-4. Eleven commands** under `plugins/superclaude/commands/`: `analyze.md` (80%, 48 lines differ), `brainstorm.md` (97%), `business-panel.md` (79%), `cleanup.md` (95%), `design.md` (78%), `document.md` (91%), `explain.md` (93%), `reflect.md` (91%), `research.md` (95%), `task.md` (97%), `test.md` (94%). All computed. Every source file gained a `## Unattended mode` section and the `--unattended` flag (grep `[Uu]nattended`: 0 hits in these plugin files, 3 to 8 in each source file); the source files of `analyze.md`, `design.md` and `document.md` also gained code-graph sections; five plugin files still name the Sequential server (`business-panel.md:86`, `cleanup.md:93`, `explain.md:83`, `reflect.md:150`, `research.md:98`). Extra references: `tests/commands/test_help_text_fixes.py:16` and `:40`, `tests/unit/test_cli_install.py:363-369`. Action: replace each with the source file.
- **C-5. `plugins/superclaude/commands/troubleshoot.md`**. Overlap 25% (246 differing lines), the lowest in the group. The plugin file is the old 100-line single-pass command; the source is the tiered command that hands off to the skill `sc-troubleshoot-protocol`. Action: replace with the source file.
- **C-6. `plugins/superclaude/commands/spec-panel.md`**. Overlap 99% (18 differing lines). The source adds `--unattended` (source lines 23, 453-461). Plugin-only content to keep if the plugin stays: line 266, the fallback to `${CLAUDE_PLUGIN_ROOT}/rules/prompts/document_review_loop_prompts.md`. Tests that pin that line: `tests/skills/test_review_brief_placement.py:15,135`, `tests/skills/test_review_loop_extension.py:20`, `tests/skills/test_review_severity_mapping.py:26`, `tests/skills/test_spec_panel_diffgate_fold.py:35`, `tests/skills/test_spec_panel_review_loop.py:21`. Action: replace with the source file, keeping line 266.
- **C-7. Five edit-freshness hook scripts** under `plugins/superclaude/hooks/scripts/` (reported by groups 03 and 08; group 03 says CONSOLIDATE, group 08 says FLAG, same files and same evidence). The drift itself is a recorded baseline (`docs/testing/release/plugin-drift.md:49-53`); what is new is that the gap is behaviour, not wording.
  - `freshness-post-read.sh`: 87% (14 lines differ). The source builds the log line first and writes it once (source lines 42-53); the plugin streams `jq` output into the file (plugin lines 42-45), so an interrupted write can leave a broken line.
  - `freshness-pre-edit.sh`: 86% (38 lines differ). The plugin blocks a Write that creates a new file (plugin lines 70-72; the source allows it at lines 78-84) and stops reading at the first corrupt log line (plugin lines 60-62; source lines 57-69). Two bugs the source already fixed.
  - `freshness-session-start.sh`: 78% (57 lines differ). The source adds trimming of the read log (lines 24-54) and the "search with Augment first" reminder state (lines 120-143).
  - `freshness-subagent-start.sh`: 40% (68 lines differ). The source also injects the Bash inspection policy into each subagent (lines 33-84) and checks the session id (lines 16-18); the plugin only counts.
  - `freshness-user-prompt.sh`: 76% (113 lines differ). The source adds the whole "search first" reminder (lines 127-192).
  - References: `tests/unit/test_cli_install.py:385-388`. Action: replace each with the source file and remove its line from `docs/testing/release/plugin-drift.md`.
- **C-8. `plugins/superclaude/skills/confidence-check/SKILL.md` and `plugins/superclaude/skills/confidence-check/confidence.ts`**. `SKILL.md`: 98% (6 lines differ); the source adds a "Scope of this metric" paragraph (source line 20). `confidence.ts`: 93% (45 lines differ; 332 against 305 lines, same 12 exported names) and byte-identical to the root copy `skills/confidence-check/confidence.ts` (sha256 `10967ea05cc8`). So there are three copies, two stale and identical to each other. References: `tests/unit/test_cli_install.py:412-413`. Action: replace with the source files; decide together with the root copy (findings F-18 and F-20).

**Group 06**

- **C-9. `docs/reference/common-issues.md` into `docs/reference/troubleshooting.md`**. New in Pass 3. About 60% of the first file is restated in the second (estimated by reading both in full): the version check (lines 18 against 10), the pipx reinstall pair (25-26 against 36-37), the PyPI warning (48-49 against 40-41), the permission block (40-45 against 47-51), the `--no-mcp` note (58-59 against 79-80), the checklist (100-102 against 25-27). Unique parts to merge in: the `superclaude update` caveat (lines 33-35) and "Platform-Specific Issues" (lines 69-96). Links to update: `docs/reference/README.md:9`, `docs/reference/mcp-server-guide.md:564`, `docs/user-guide/agents.md:647` and `:718`, `docs/user-guide/modes.md:452` and `:531`.
- **C-10. `docs/developer-guide/documentation-index.md` into `docs/developer-guide/README.md`**. New in Pass 3. About 55% of the README is restated in the index (estimated by reading both in full): 21 of the 22 "Technical Notes" entries (`README.md:55-76` against `documentation-index.md:32-50` and `:116-132`) and the quick navigation (`README.md:33-51` against `documentation-index.md:7-13` and `:330-349`). Keep the README as the one list; move in the `git-standards-protocols.md` status paragraph (index lines 46-50) and the eval pipeline section (index lines 66-82). References: `docs/developer-guide/README.md:27` and `:76`.

**Group 07**

- **C-11. `src/superclaude/examples/release-spec-template.md` into `src/superclaude/templates/documents/release-spec-template.md`**. Already tracked in Pass 2; Pass 3 answers the diff Pass 2 asked for. Overlap 99% (6 differing lines, computed). The only content difference is the `spec_type` placeholder: 8 values in the examples copy (line 27) against 4 in the installed copy (line 26). Canonical: the installed copy. Action: carry over the 8-value line, then repoint `src/superclaude/commands/spec-panel.md:220` and `src/superclaude/commands/spec-panel-stoprule.md:229` (see also F-17).
- **C-12. `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` into `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`** (reported by groups 07 and 13; group 07 says CONSOLIDATE, group 13 says FLAG and asks for one source or an equality test). New in Pass 3. Overlap 100% (same sha256, group `49a30ced5d71` in `.claude-audit/pass3/inputs/exact-duplicates.md`); the plugin copy of the skill file is a third identical copy. The skill reads its own copy (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:73`, `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:18`); `tests/commands/test_workflow_command.py:83` forbids the skill from naming the `templates/workflow/` path. References of the templates copy: `tests/commands/test_workflow_command.py:17-24,84,89`, `tests/skills/test_workflow_remediation.py:4197-4201`, `tests/unit/test_cli_install.py:334`. The identity test's docstring (`tests/skills/test_workflow_criteria_citation.py:6`) shows the copy was deliberate, so this is an owner call. Action: keep the skill copy; remove the templates copy with the three test locations and the install list line, or keep both and pin equality with one test.

**Group 14**

- **C-13. `src/superclaude/agents/deep-research.md` into `src/superclaude/agents/deep-research-agent.md`**. New in Pass 3 for the source file (the plugin copy `plugins/superclaude/agents/deep-research.md` is already tracked in Pass 2). Both are titled `# Deep Research Agent`. About 33% of the short file (30 of 92 lines) is repeated in the long one (estimated by reading). The two disagree on the codes an agent records when it falls back from the Tavily search tool: `deep-research.md:71` uses `tavily_missing`, `tavily_rate_limit`, `tavily_auth`; `deep-research-agent.md:145-147` uses `tavily_unavailable`, `tavily_rate_limited` and has no auth code. Canonical: `deep-research-agent.md`, because `src/superclaude/commands/research.md:7,98` names it. Merge in from the short file: the four-condition "Tavily unavailable" test (lines 62-69), the "Never silent fallback" rule (73-75) and the report block (85-90); choose one set of codes. References to update: `src/superclaude/commands/agent.md:36,60`, `src/superclaude/skills/sc-recommend/SKILL.md:272`, `src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md:23`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:17`, the plugin and root copies. Added from the spot-check: the content-hash pin at `tests/agents/test_agent_frontmatter_policy.py:276` and the install file lists at `tests/unit/test_cli_install.py:60,356`.

### MOVE (5)

**Group 02**

- **M-1. `src/superclaude/scripts/session-init.sh` to `src/superclaude/hooks/scripts/`**. New in Pass 3. It is the only hook script outside that folder, which costs a separate list (`src/superclaude/cli/install_hooks.py:104`), a separate locate function (`install_hooks.py:600`) and a separate copy step (`Makefile:160-161`). References to update: `src/superclaude/hooks/hooks.json:8`, `src/superclaude/cli/install_hooks.py:32,104,185,276,600`, `Makefile:160-161`, `tests/unit/test_cli_install.py:165,987,992`, `tests/cli/test_install_hooks.py:114`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1596`, `docs/developer-guide/technical-architecture.md:70`. The plugin copy `plugins/superclaude/scripts/session-init.sh` is 100% identical (computed) and follows the plugin decision (F-10).

**Group 06**

- **M-2. `docs/dev/lens-contribution-policy.md` to `docs/swarm/lens-contribution-policy.md`**, replacing the 26-line pointer file there. New in Pass 3. Overlap of the two files: 1% (computed); the second only points at the first. Every referrer is swarm material: `docs/swarm/lens-contribution-policy.md:3` and `:7`, `docs/swarm/oq-resolutions.md:298`, `docs/swarm/release-notes-v1.md:271` and `:351`, `src/superclaude/cli/swarm/lenses/__init__.py:89`. Not checked: whether a test asserts the path text printed from `lenses/__init__.py:89`; grep `tests/` for `lens-contribution-policy` before moving.

**Group 12 (optional, low priority).** The three files test `superclaude.cli.install_*` and `superclaude.cli.doctor`; `tests/cli/` already holds the other 10 installer tests and has no file of the same name (Glob). New in Pass 3. The spot-check found the "references to update" lists incomplete for all three; the missing references are added here.

- **M-3. `tests/unit/test_cli_install.py` to `tests/cli/`**. References to update: `docs/developer-guide/agent-dispositions.md` lines 19-47 (9 mentions). Added from the spot-check: `tests/skills/test_review_severity_rule.py:536` (an allow-list keyed on this exact path), `src/superclaude/cli/install_skills.py:20`, `tests/ci_support/timings.json:4156`, `docs/designs/sc-closeout.md:515`, `docs/designs/sc-release-testing.md:222,371,638,645`, `docs/testing/release/G18-installer-doctor.md:5`, `docs/testing/release/XC-cross-cutting.md:40,55`.
- **M-4. `tests/unit/test_cli_doctor.py` to `tests/cli/`**. References to update: `docs/developer-guide/codegraph-integration.md:126`. Added from the spot-check: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1278,1335,1889,1933,1945`, `docs/testing/release/G18-installer-doctor.md:5`, `tests/ci_support/timings.json:4152`.
- **M-5. `tests/unit/test_install_ccsession.py` to `tests/cli/`**. The group report listed no reference. Added from the spot-check: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1278,1335,1889,1933,1945`, `docs/testing/release/G17-session-ccsession.md:5`, `tests/ci_support/timings.json:4168`.

### FLAG (79)

**Group 01: root files**

- **F-1. `Makefile`, target `translate`** (lines 104-121, help line 611). New in Pass 3. It is not in `.PHONY` (line 1), links a program from one person's home folder (`~/github/neural/src-tauri/target/release/neural-cli`, line 110), and its outputs do not exist (Glob `README-*.md`: 0). Grep `README-(zh|ja)|neural-cli|make translate` in the root, `docs/`, `src/`, `scripts/`, `tests/`, `.github/`: hits only in the `Makefile`. Action: delete the target. Settled by: the owner confirming nobody translates the README. Already tracked and not re-flagged: `build-plugin` and `sync-plugin-repo` (lines 83-102) cannot run.
- **F-2. `pyproject.toml`**, two points. New in Pass 3. (a) Lines 77, 82 and 87 ship the whole `plugins/` folder inside every built package as `superclaude/_plugins` (reported by groups 01 and 03). Grep `"_plugins"|superclaude/_plugins|_plugins/`: the only readers are `tests/unit/test_cli_install.py:345,455`, which only assert presence; the installers read `_src` (`src/superclaude/cli/install_templates.py:142`, `src/superclaude/cli/install_user_setup.py:83`). Action: when the plugin decision (F-10) is taken, drop the three lines and the `_PLUGIN_RESOURCES` baseline in that test, or name the reader. (b) Lines 59-62 send "Homepage", "Bug Tracker" and "Documentation" to the upstream project `SuperClaude-Org/SuperClaude_Framework`. This is a static mention, not a rule violation. Action: point them at the fork or remove them; owner decision. Note: line 129 registers a test marker "using hypothesis", but `hypothesis` is not in `uv.lock` and no test imports it (grep `^\s*(import|from) hypothesis` in `tests/`: 0).
- **F-3. `KNOWLEDGE.md`**. New in Pass 3. Four of its five lesson sections (lines 156, 209, 223, 269) describe the `roadmap` and `sprint` commands removed in 6.0.0 (Glob `src/superclaude/cli/roadmap/**` and `src/superclaude/cli/sprint/**`: 0 files); `README.md:224` warns about this instead of fixing it. Action: move those sections to an archive or label each "historical, code removed in 6.0.0". Settled by: the owner's choice between archive and label.
- **F-4. Small corrections on kept root files**. New in Pass 3. `CLAUDE.md:109` says `make install` gives "dev dependencies (ruff included)"; the dev extra at `pyproject.toml:46-51` has no ruff and `uv.lock` has no `ruff` package (`CONTRIBUTING.md:52` says it correctly). `README.md:124` names the missing folder `tests/pm_agent/` (listed under Broken References). Tests pin parts of `CLAUDE.md`; check them when editing.
- Already tracked in Pass 1 or Pass 2 and carried unchanged (7 FLAG, 1 DELETE): `POST-REFLECT-TASK.md`, `PROJECT_INDEX.md`, `PROJECT_INDEX.json`, `SECURITY.md`, `VERSION`, `package.json`, `repro/boundary_fork_repro.py` (FLAG) and the root `superclaude` wrapper (DELETE). New relations: deleting `PROJECT_INDEX.md` means editing `src/superclaude/agents/repo-index.md:17,30,31` and `README.md:225` in the same change; the two index files contradict each other (`PROJECT_INDEX.md:16` says 36 skills, `PROJECT_INDEX.json:109` says 26). Version numbers: seven different values sit in the tree (6.5.0, 0.4.0, 3.7, 4.1.7, 4.3.0, 4.3.5, 4.1.5); every wrong one is in a file already tracked.

**Group 02: scripts**

- **F-5. `scripts/run_swarm_real_e2e.sh`**. New in Pass 3. Line 20 hard-codes the settings file `/config/.aienv`, while its own test (`tests/swarm/test_e2e_real_proxy.py:6`), `docs/swarm/wizard-guide.md:141` and `src/superclaude/scripts/ic:38` say `~/.aienv`. On a host whose home is not `/config` the script stops at line 26. Action: use `${AIENV:-$HOME/.aienv}` as `ic` does. Settled by: the owner confirming the path.
- **F-6. `scripts/swarm_env_readiness.sh`**. New in Pass 3. It restates the swarm command's environment rules by hand (line 39 `T2_MODEL_MAX_SLOTS=9` and line 40 mirror `src/superclaude/cli/swarm/config.py:64` and `:58`) and no test ties the two; 0 hits in `tests/`. Action: add one test comparing the two constants, or have the script ask the command.
- **F-7. `scripts/precommit_verify_bare_review_sync.sh`**. New in Pass 3. A one-skill copy of the check `make verify-sync` (`Makefile:191`, run by `.github/workflows/test.yml:266`) already does for every skill; its header says it was written for a migration ("MIG-001 / T08.04", line 2). References: `.pre-commit-config.yaml:169`, `docs/dev/migration-skill.md:80`. Action: if that migration is closed, drop the hook entry, the script and the doc line together. Settled by: the owner confirming the migration status.
- **F-8. `scripts/reflect_cluster_pairs.py`, `scripts/reflect_shadow_exit.py`, `scripts/reflect_stage0a_replay.py`, `scripts/reflect_verdict_replay.py`** (four files, one family with `scripts/reflect_consumer_inventory.py`, which is already tracked in Pass 2). New in Pass 3. Each serves one named rollout stage of the reflect review panel and is named only by its own test and a sibling: patterns `stage0a|shadow[_-]exit|cluster[_ -]pairs|verdict[_ -]replay` (case-insensitive) give 0 hits in `docs/`, `src/` and `Makefile`. Action: the owner says which stages are closed; delete each closed stage's script with its test.
- **F-9. `scripts/README.md`**. New in Pass 3. It names none of the 31 other files in the folder; lines 20-36 are leftovers of the retired publishing flow. Lines 3-11 are cited by line number (`docs/developer-guide/release-procedure.md:22` and `:277`) and must stay. Action: replace the rest with a one-line-per-script index if the owner wants one.

**Group 03: the plugin copy `plugins/superclaude/`**

- **F-10. The whole tree `plugins/superclaude/` (149 files)**. New in Pass 3 as a tree verdict. Nothing reads it at run time: the build (`make build-plugin`, `Makefile:84-86`) cannot run because `scripts/build_superclaude_plugin.py:22` opens a missing folder (Glob `plugins/**/{manifest,tests}/**`: 0 files; `Makefile:607-608` says so); the package ships it unread (F-2); `.github/` has 0 mentions of `plugins/superclaude`, `build-plugin` or `sync-plugin`. 100 files are identical to the source, 48 differ, 1 has no counterpart by design. The plugin lacks 38 of 58 agents, 24 of 46 commands, 9 of 15 core files, 30 of 37 skill folders and 7 of 22 hook scripts. Action: the owner chooses retire or regenerate. Retire touches `scripts/build_superclaude_plugin.py`, `Makefile:80-102,607-608`, `pyproject.toml:77,82,87`, `src/superclaude/cli/install_commands.py:150-157`, `docs/testing/release/plugin-drift.md`, `docs/developer-guide/plugin-mirror.md`, `CLAUDE.md:84,186`, `src/superclaude/commands/README.md:9,11` and tests in about 60 files (grep `plugins/superclaude` in `tests/**/*.py`: 119 lines). Settled by: whether anyone installs IronClaude as a Claude Code plugin. If retired, C-1 to C-8 and F-11 to F-17 disappear with it.
- **F-11. `plugins/superclaude/hooks/hooks.json`** (reported by groups 03 and 08). New in Pass 3. Overlap with the source file 75% (154 against 252 lines, 102 differ, computed). (a) It lacks 10 registrations and two whole events (SessionEnd, Stop) that `src/superclaude/hooks/hooks.json` has (source lines 34-41, 54-61, 73-83, 115-143, 199-206, 220-228, 231-250). (b) Every command points at `~/.claude/hooks/...` (0 matches for `CLAUDE_PLUGIN_ROOT` in the folder), so the 15 scripts beside it are never run from the plugin folder. (c) It keeps `"async": true` on the subagent-start entry (line 136), which the source dropped. References: `tests/hooks/test_launch_level_guard_registration.py:19`, `tests/cli/test_install_hooks.py:715,798,890,996`, `tests/unit/test_cli_install.py:384`. Action: if the plugin stays, regenerate it from the source file with paths under `${CLAUDE_PLUGIN_ROOT}/hooks/scripts/`; otherwise drop it with the tree.
- **F-12. Four plugin commands start skills the plugin does not contain**: `plugins/superclaude/commands/brainstorm.md:141`, `plugins/superclaude/commands/pm.md:52`, `plugins/superclaude/commands/reflect.md:140`, `plugins/superclaude/commands/task.md:159`. New in Pass 3. `reflect.md` also names the agent `confidence-calibrator`, absent from `plugins/superclaude/agents/`. Action: ship the skills or remove the commands from the plugin.
- **F-13. `Makefile:96-101`** (target `sync-plugin-repo`). New in Pass 3. It syncs `agents`, `commands`, `hooks`, `scripts`, `skills` and `.claude-plugin`, but not `rules/`, which the build copies (`scripts/build_superclaude_plugin.py:76`) and `plugins/superclaude/commands/spec-panel.md:266` needs. Action: add the `rules/` line if the target is repaired.
- **F-14. `src/superclaude/cli/install_commands.py:150-157`** (reported by groups 03 and 09). New in Pass 3. A fallback to `plugins/superclaude/commands/` that cannot run today (the first candidate exists in a checkout and in a built package, and a package puts plugins at `superclaude/_plugins`, `pyproject.toml:82`); if reached it would install the stale plugin commands. Action: delete lines 150-157 and fix the docstring at `:134-136`. Same kind of stale docstring at `src/superclaude/cli/install_agents.py:115-117`.
- **F-15. `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh`** (group 03; group 08 notes the same under the plugin `hooks.json`). New in Pass 3. It is registered (`plugins/superclaude/hooks/hooks.json:119-126`) but the plugin copies of the two scripts that set its flag never do. Half a feature; resolved by C-7.
- **F-16. Stale numbers about the plugin copy**. New in Pass 3. `docs/testing/release/plugin-drift.md:7` says "143 twins"; the computed table shows 148. `tests/unit/test_cli_install.py:347-429` lists a plugin baseline that lacks `finding-grader.md`, `workflow-reviser.md`, `closeout.md`, `spec-panel-stoprule.md`, 7 hook scripts, `rules/` and 3 skill folders; only a presence check was seen (`_assert_present`, line 458), so it passes but no longer describes the tree.
- **F-17. Checkout path in installed commands** (repository rule: installed files must not point at `src/superclaude/...`; reported by group 03, noted by groups 07 and 13). `plugins/superclaude/commands/spec-panel.md:218`, `plugins/superclaude/commands/spec-panel-stoprule.md:229`, `src/superclaude/commands/spec-panel.md:220` and `src/superclaude/commands/spec-panel-stoprule.md:229` tell the agent to read `src/superclaude/examples/release-spec-template.md`, with no installed path first; the fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md:218` carries the same line. Pass 2 already tracks `src/superclaude/commands/spec-panel.md:220`; the stoprule line, both plugin lines and the fixture are new. Action: name `~/.claude/templates/documents/release-spec-template.md` first (goes with C-11).
- Already tracked in Pass 1 or Pass 2, not re-flagged: the broken build (the `VERSION` entry); 13 stale files under `plugins/superclaude/core/`, `examples/`, `mcp/`, `modes/`, `plugins/superclaude/agents/deep-research.md`, `plugins/superclaude/hooks/scripts/freshness-file-changed.sh`; `plugins/superclaude/scripts/clean_command_names.py`; the empty `__init__.py` markers. New relation: `core/`, `examples/`, `mcp/` and `modes/` are not in the build script's copy list (`scripts/build_superclaude_plugin.py:76`), so even a repaired build would not ship them.

**Group 04 (with two items from group 09): root `agents/`, `commands/`, `skills/`**

- **F-18. The three root folders `agents/` (21 files), `commands/` (21 files), `skills/confidence-check/` (2 files) as one stale third copy**. New in Pass 3 as a directory verdict; 42 of the files are already tracked in Pass 2 as FLAG, stale copy (`.claude-audit/pass2/index.tsv` lines 6-46 and 224). Only loader possible: Claude Code's plugin convention through `.claude-plugin/plugin.json` (name `sc`, version 4.3.0, no marketplace file, no generator). No installer reads root `agents/` or `commands/`; the built package ships only `src/**` and `plugins/**` (`pyproject.toml:73-82`). Health: command text names commands as `/sc:sc:sc:analyze` (`commands/sc-analyze.md:10,20,53,98`); `commands/sc-agent.md:1` has no opening `---`; both readme files state the opposite of the real rule (`agents/sc-README.md:13-18`, `commands/sc-README.md:13-18`); 9 of 20 root commands overlap their source file by 25% or less. For 30 of the 37 files with both counterparts, the root file is closer to the plugin copy than to the source. Action: retire all three folders in one change, together with `tests/skills/test_issue_worker_agents.py:798-800,967-968`, `tests/commands/test_help_text_fixes.py:17,41,92,93`, `tests/skills/test_review_severity_rule.py:403-406`, `tests/cli/test_install_retired_files.py:89-91`, the fallback in F-19 and the comment at `tests/skills/fixtures/review_severity_sweep_edits.yaml:22`. Settled by: the owner's answer on whether the repository root is still a supported Claude Code plugin. Not DELETE: a loading convention cannot be ruled out by search.
- **F-19. `src/superclaude/cli/install_skill.py:91-95` and `:132-134`** (reported by group 09; named in group 04's retirement plan). New in Pass 3. The installer also reads the root `skills/` folder in a source checkout; it is the only loader of root `skills/` found, and it changes nothing today because the packaged folder is found first (`:89`) and the name is de-duplicated (`:149-152`). Action: drop the fallback in the same change as F-18.
- **F-20. `skills/confidence-check/confidence.ts`** (reported by groups 04 and 03). New in Pass 3 (Pass 1 marked it KEEP). Byte-identical to the plugin copy (332 lines, 0 differing, computed), 93% of the source copy (45 differing lines, computed), read by nothing; `skills/confidence-check/SKILL.md:138` calls it "available... for reference". Action: retire with the folder (F-18).
- **F-21. `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md`** (reported by groups 09 and 04). New in Pass 3 as a relation. The installer removes these three agents from users' machines (`src/superclaude/cli/install_retired_data.py:32,33,36`) while the root folder still carries them. The strongest single argument for F-18; no separate action.

**Group 05: `docs/testing/` release records**

- **F-22. No retention rule, and two guide generations with no reader**: `docs/testing/master-51f0c9a1/` (31 files) and the 36 guides under `docs/testing/v6.4.0/user/` and `docs/testing/v6.4.0/sysop/`. New in Pass 3. Pattern `docs/testing/(v6\.4\.0|master-51f0c9a1)/(user|sysop)/` gives 0 matches outside the two folders; the two guide sets overlap 87% (3,057 differing of 24,163 lines, summed by the group agent from the computed table); the master manifest can never be picked as a baseline (`"tag": null` at `docs/testing/master-51f0c9a1/post-release-manifest.json:5`, `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:459-461`). Action: write one retention rule (a short `docs/testing/README.md`, or a paragraph near `docs/developer-guide/release-procedure.md:264`). If `master-51f0c9a1` is archived, first repoint `docs/getting-started/upgrading.md:44,414` and replace the pointer file `docs/testing/v6.4.0/sysop/E11-worktree-cleanup.md` with the guide text. Settled by: the owner's answer on whether "stay as history" means "in the working tree for good".
- **F-23. The live release test depends on the oldest folder**. Partly tracked in Pass 2 (the dependency for `docs/testing/v5.0.0/README.md`, where it said 45 lines); new in Pass 3: the newer generations are bypassed. 38 `reuse:` lines (pattern `^reuse: `) in 9 files of `docs/testing/release/` (`G01`, `G02`, `G03`, `G04`, `G06`, `G09`, `G12`, `G15`, `G17`) point at 11 guides of `docs/testing/v5.0.0/` (`D03`, `D05`, `D06`, `D07`, `D08`, `D09`, `D12`, `D14`, `D16`, `E01`, `E02`); `docs/testing/release/README.md:90` admits the expected values there are stale. Action: copy the reused blocks into the `release/` step files, or state in the retention rule that `v5.0.0` is a live dependency.
- **F-24. `audit.log` is a required record file that git ignores**. New in Pass 3. `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:856` and `src/superclaude/skills/sc-post-release-protocol/SKILL.md:114-126,289-332` treat it as part of the record; `.gitignore:86` ignores `*.log`. Three folders have it by force-add (`docs/testing/v6.0.0/`, `docs/testing/master-51f0c9a1/`, `docs/testing/v6.4.0/`), three do not (`v5.0.0`, `v6.4.1`, `v6.5.0`). Action: add an exception for `docs/testing/**/audit.log` to `.gitignore`, or stop listing the file as a committed record.
- **F-25. "History, never edited" is contradicted in `docs/testing/v5.0.0/`**. New in Pass 3. `tests/skills/test_model_alias_policy.py:376-381` fails if `docs/testing/v5.0.0/user/D12-reflect.md` contains `claude-opus-4-8`, and `docs/testing/v5.0.0/user/D07-pr-submit.md:3` carries a later banner. Action: reword `docs/testing/release/README.md:90` and the "stay as history" sentences, or drop the test. Wording only.
- Already tracked in Pass 1 or Pass 2, not re-flagged: stale counts and line numbers in the `master-51f0c9a1` and `v6.4.0` guides; `v5.0.0` guides D04, D10, D11, D13 describing removed commands; `docs/testing/v5.0.0/impact-validation/leandro.md` and `william.md`; the banner request for `docs/testing/v5.0.0/README.md`; absolute worktree paths in `audit.log` and report headers; `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt`.

**Group 06: documentation outside `docs/testing/`** (all new in Pass 3)

- **F-26. `docs/reference/diagnostic-reference.md` and `docs/developer-guide/testing-debugging.md`**. About 60% of the first 100 lines of each is the same (estimated by reading): the core-file loop (lines 63-70 against 78-84), the import check (76-94 against 90-93), the count commands (50-60 against 58-69). Action: merge into one page after a full read of lines 100-330 and 112-365; the canonical one is not named yet.
- **F-27. `docs/developer-guide/agent-dispositions.md`**. Its table is behind the tree: line 3 says 46 agent files, the tree has 58; rows 40 and 42 mark `issue-judge-t1` and `issue-judge-t3` "keep" though neither file exists; no row for the 10 `decide-seat-*` agents, `decide-collector`, `decide-grader`, `decide-reader` or `issue-allowed-files` (grep `^\| (decide-|issue-allowed-files)`: 0 rows). Action: rebuild the table or add a line saying it is a dated record.
- **F-28. `docs/user-guide/commands.md`**. The command `/sc:decide` appears nowhere in `docs/user-guide/` (grep `sc:decide`: 0); the count line (line 11) says 44, its own tables (lines 40-119) list 45, the tree has 46. Action: add `/sc:decide`; refresh the count or replace it with "run `superclaude install --list`".
- **F-29. `docs/user-guide/agents.md` and `docs/developer-guide/technical-architecture.md`**. `agents.md:3` and `:46` say 44 agent files against 58 in the tree; `technical-architecture.md:48` says "42 slash commands" against 46. Action: same as F-28.
- **F-30. `docs/designs/sc-closeout.md`**. Line 3 says "Nothing is built", but `src/superclaude/commands/closeout.md` and `src/superclaude/skills/sc-closeout-protocol/SKILL.md` exist. Action: replace the status line with a "Historical: shipped" banner.
- **F-31. `docs/designs/sc-issue-command.md`**. Line 3 says "Design only (nothing implemented)", but `src/superclaude/commands/issue.md` and `src/superclaude/skills/sc-issue-protocol/SKILL.md` exist. Same action.
- **F-32. `docs/dev/sync-discipline.md`**. Its only referrer is `docs/dev/migration-skill.md:13,30,69,119`, which Pass 2 already tracks as stale; it restates the sync rule that `CLAUDE.md` holds. Action: decide together with `docs/dev/migration-skill.md`.
- **F-33. `docs/swarm/README.md`**. Its "Document map" (lines 178-187) and "Start here" (21-32) omit `operator-runbook.md`, `env-readiness.md`, `observability-procedure.md`, `rollback-procedure.md` and `lens-contribution-policy.md` (grep of those names in the file: 0). Action: add them, and state the difference between `docs/swarm/runbook.md` and `docs/swarm/operator-runbook.md`.
- **F-34. `docs/memory/` (folder)**. Per-file fates are already tracked in Pass 1 and Pass 2; the new point is structural. The folder holds program output inside the documentation tree: every worktree that runs the reflect command adds a tracked `docs/memory/reflect/deviation-patterns-*.md` file (38 now, 26 orphaned). Its three 2025 note files share names with the real session store `.superclaude/memory/` (`docs/developer-guide/session-memory.md:41-43`). Action: decide whether the reflect notes belong in the git-ignored `.superclaude/memory/reflect/`.
- **F-35. The tool-server list written in four documents** (low priority): `docs/user-guide/mcp-servers.md:14-21`, `docs/user-guide/mcp-installation.md:95-106`, `docs/reference/mcp-server-guide.md:9-20`, `docs/mcp/mcp-integration-policy.md:5-43`. Overlap about 10 to 15% per pair (estimated by reading); the code-graph install facts are restated in all four, and `mcp-servers.md:14-21` leaves out two servers. Action: make `docs/user-guide/mcp-installation.md` the one place and link from the others.
- **F-36. `docs/onboarding/ironclaude-onboarding.html`**. No live link (grep `docs/onboarding|ironclaude-onboarding` in `src`, `tests`, `scripts`, `plugins`, `.github`, `README.md`, `CLAUDE.md`, `CONTRIBUTING.md`: 0); stale by its own release record (`docs/testing/master-51f0c9a1/post-release-report.md:143`). Action: rebuild and link it from `docs/getting-started/quick-start.md`, or remove it. The file was not opened.
- Already tracked in Pass 1 or Pass 2, not re-flagged: `docs/Templates/__init__.py` (DELETE), `docs/agents/pm-agent-guide.md`, `docs/designs/prd-spec-flag.md`, `docs/designs/spec-panel-review-loop.md`, `docs/designs/surgical-remediation.md`, `docs/dev/migration-skill.md`, `docs/developer-guide/git-standards-protocols.md`, all 7 files of `docs/generated/`, both `docs/guides/RELEASE-GUIDE-*` files, `docs/mcp/mcp-optional-design.md`, the `docs/memory` data files and reflect notes, `docs/reference/pm-agent-autonomous-reflection.md`, `docs/releases/v6.3.0.md`, `docs/swarm/post-release-metrics.md`.

**Group 07: templates and examples**

- **F-37. Three live variants of one task template**: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` (1342 lines), `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` (1519 lines), `src/superclaude/templates/workflow/01_mdtm_template_generic_task__gfdoc.md` (900 lines). New in Pass 3 (the third file was KEEP in Pass 2 and gets this relation). Overlap 01 with 02 about 90%, 01 with the third about 60% (both estimated by reading). The rules disagree on which to use: `src/superclaude/rules/core/ib_agent_core.md:464,850` names the third, `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:178` and `src/superclaude/rules/contextual/context_embedding.md:140` name 01. No command or skill reads any of them. Action: choose one and fix the three rule lines.
- **F-38. `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`** (reported by groups 07 and 13). New in Pass 3. Grep `finding-profile` in `src`, `tests`, `scripts`, `plugins`: one hit, the install list `tests/unit/test_cli_install.py:201`. Its Pass 3 table (lines 36-50) is written again in `src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md:39-49` and `src/superclaude/agents/audit-comparator.md:40` (about 90% of the 7-field table, estimated by reading). Action: name it from the rules and agents as the single source, or remove it with the list entry.
- **F-39. `src/superclaude/templates/modularization-template-review/` (28 files)**. Already tracked per file in Pass 2; the new fact is that this folder, which calls itself "set aside here for review" (`INDEX.md:3`), is installed for every user: `src/superclaude/cli/install_templates.py:61` and `Makefile:166` walk the whole templates folder, and the docstring at `install_templates.py:4-5` says otherwise. Action: exclude or remove the folder and correct the docstring.
- **F-40. `src/superclaude/examples/` (folder)**. Already tracked per file in Pass 2; folder-level action is new: after C-11 and the Pass 2 decision on `src/superclaude/examples/tdd_template.md`, the folder holds only `deep_research_workflows.md` (stale, Pass 2) and an empty `__init__.py`, so retire it with `tests/unit/test_cli_install.py:111-115`. New fact for the Pass 2 finding on the two `tdd_template.md` files (97%, 81 differing lines, computed): neither copy is a subset of the other, so a merge needs a real diff.

**Group 08: hooks**

- **F-41. `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`**. New in Pass 3. Its command scanner (lines 75-339) is a copy of `src/superclaude/hooks/scripts/block-bare-python.sh:77-328` with about 13 changed lines; overlap about 75% (estimated by reading); the header says so (lines 20-25). A scanner fix must be made twice. Action: add a test that the shared lines stay equal, or generate both from one source. Not searched: whether such a test exists.
- **F-42. `src/superclaude/hooks/auggie-projects.txt.example`**. New in Pass 3. Its 2 lines are host paths of one machine (`/config/workspace/InfraDocs`, `/config/workspace/IronClaude`), copied to every user by `src/superclaude/cli/install_hooks.py:111`. Action: ship an empty or commented seed.
- **F-43. `src/superclaude/cli/install_hooks.py`** (reported by groups 08 and 09; minor). New in Pass 3. (1) `validate_session_id` (lines 611-620) is called only by tests (`tests/cli/test_install_hooks.py:548-550`, 7 hits; 0 in `src/superclaude/**/*.py` besides the definition); the hooks check ids themselves with two different patterns (`src/superclaude/hooks/scripts/freshness-subagent-start.sh:16-18`, `src/superclaude/hooks/scripts/launch-level-guard.sh:33-35`); `CHANGELOG.md:1149` admits it is unused. Action: delete it with its test, or have the hooks use one pattern. (2) The list `_FRESHNESS_SCRIPTS` (lines 42-103) holds all 22 scripts, of which 7 are freshness scripts; renaming touches `Makefile:361-377` and at least 8 test assertions.
- Already tracked, not re-flagged: `src/superclaude/hooks/README.md`, `src/superclaude/hooks/scripts/freshness-file-changed.sh` and its plugin copy, `plugins/superclaude/hooks/__init__.py`. New relation: `freshness-file-changed.sh` is the only writer of `changes.jsonl`, which `src/superclaude/hooks/scripts/freshness-user-prompt.sh:82-100` and `freshness-pre-edit.sh:98-105` still read; retiring it leaves two dead branches. Note: `src/superclaude/hooks/scripts/run-ledger-record.sh` is installed but registered nowhere in this repository (a documented manual step, `docs/user-guide/run-ledger.md:54`); KEEP.

**Group 09: installers, rules, static data**

- **F-44. `src/superclaude/rules/core/anti_sycophancy.md` holds the wrong content** (reported by groups 09 and 14; group 09 calls it its highest-value finding). New in Pass 3 (grep `anti_sycophancy` in `.claude-audit/pass2/`: 0). It is a byte copy of `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` (same sha256 `5dda8215335d`, `.claude-audit/pass3/inputs/exact-duplicates.md:178-180`, 205 lines each); its title (line 2) reads "Anti-Hallucination Controls and Task Completion Standards" and grep `sycophan|agreement|flatter` in it returns 0. `src/superclaude/rules/core/ib_agent_core.md:291` promises "Truth over agreement, risk assessment, multi-perspective analysis" from it, so every agent told to read it gets the other rule twice. References: `src/superclaude/rules/core/ib_agent_core.md:46,291,303`, `src/superclaude/rules/core/quality_gates.md:44`, `src/superclaude/rules/contextual/context_embedding.md:91`, `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:144`, `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:470,1125`, `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:474`, `tests/unit/test_cli_install.py:152`, `tests/skills/test_review_severity_rule.py:476-479`. Action: restore the real text from history (frontmatter line 36 names the old source file) or write it; do not merge the two names; update the test allow-list with the fix. Settled by: `git log --follow` on the file.
- **F-45. The same copy loop and report written four times**: `src/superclaude/cli/install_agents.py:50-74,76-108`, `src/superclaude/cli/install_commands.py:54-82,85-127`, `src/superclaude/cli/install_core.py:72-95,97-143`, `src/superclaude/cli/install_templates.py:61-93,95-123`. New in Pass 3. About 80% of the first three files and about 65% of the fourth are the same code with different nouns (estimated by reading). `src/superclaude/cli/install_user_setup.py:87-128` (`_copy_tree`) and `:131-145` (`_keep_notes`) already hold the shared version. The copies have drifted: commands and core report kept files that differ from the shipped version (`install_commands.py:61-62`, `install_core.py:113-123`); agents and templates do not. Action: call the shared helpers.
- **F-46. Backup and safe-write helpers duplicated and shared through private names**. New in Pass 3. `src/superclaude/cli/install_hooks.py:535-538` (`_backup_path`) duplicates `src/superclaude/cli/install_keep.py:32-39` (`_backup_target`, about 60%, estimated by reading; only the second avoids overwriting a backup made in the same second); `src/superclaude/cli/install_user_setup.py:37` and `src/superclaude/cli/doctor.py:13` import underscore-prefixed helpers from `install_hooks`. Action: move `_atomic_write_json` and one backup-name function into `install_keep.py` as public names. The write-to-temp-then-rename part belongs to the family in F-49.
- **F-47. Folders `src/superclaude/modes/` (8 files) and `src/superclaude/mcp/` (15 files): shipped in the package, installed by nothing, read by no code**. New in Pass 3 as a folder verdict (several files are tracked singly in Pass 2). Grep `modes|MODE_` and `mcp/configs|superclaude/mcp|superclaude.mcp|MCP_[A-Z][a-z]` over `src/superclaude/cli/*.py`, `Makefile`, `scripts/**`, hooks, `.github/workflows/*`, `update.sh`: 0 loader hits; `src/superclaude/cli/install_mcp.py:42-116` uses its own server table. Both folders are held in place by `tests/unit/test_cli_install.py:128-142` and content tests on single files. Action: per folder, either delete it with its plugin copy and the test entries, moving the 5 test-pinned files (`MCP_Playwright.md`, `MCP_Tavily.md`, `MODE_Orchestration.md`, `morphllm.json`, `playwright.json`) under `docs/`, or add an installer.
- Note from group 09: the retired lists were checked. 13 retired commands, 14 retired skills and 11 retired agents are gone from `src/superclaude/` and `plugins/superclaude/`; only the three root agents in F-21 remain. `src/superclaude/rules/core/ib_agent_core.md:303` says "All 8 rule files" while the folder holds 10 (wording). `src/superclaude/__version__.py` stays tracked as DELETE in Pass 1.

**Group 10: large command packages** (all new in Pass 3; paths are under `src/superclaude/cli/`; overlap figures estimated by reading)

- **F-48. `src/superclaude/cli/pipeline/` (package, 27 files)**. Production code uses only `pipeline/process.py` (importers `eval/claude_process.py:84`, `reflect/ensemble.py:38`, `reflect/runner.py:31-32`, `review/decide/eval/runner_env.py:37,410`) and `pipeline/frontmatter.py` (`reflect/config.py:25`); pattern `(superclaude\.cli\.pipeline|from \.+pipeline[. ])` gives 13 hits, all listed or docstrings. `pipeline/__init__.py:23-89` imports 21 submodules eagerly, so every production import loads the test-only set. Pass 2 flagged 13 files singly. Action: separate the two live modules (or stop the eager imports), then decide the rest together with `tests/pipeline/` (F-65). Settled by: the owner's statement on whether the roadmap and sprint runners will return.
- **F-49. The "write to a temporary file, then rename" helper written many times** (reported by groups 10 and 11, and in part by group 09). The shared versions are `swarm/atomic.py:14` (`write_prepared_bytes`) and `engine/state.py:65-79` (`write_atomic`).
  - Group 10 copies (20): `review/decide/pipeline/models.py:155` (85%), `review/decide/contract.py:604` (95% of the previous), `review/decide/eval/runner_env.py:159` (90%), `review/decide/eval/calls.py:287`, `review/decide/eval/score.py:147` (90%), `review/decide/eval/report.py:467` (85%), `review/ledger.py:78`, `review/manifest.py:156` (60%), `review/decide/eval/cases.py:800` (80% of `pipeline/validation_text.py:43-45`, already tracked in Pass 2), `observe/export.py:276` (80%), `audit/checkpoint.py:74-88` (80%, package already tracked), and inside the package that owns the helper `swarm/commands.py:1331-1336`, `:3994`, `:4203`, `swarm/preflight.py:1143`, `:1517`, `swarm/state.py:174` (60 to 80%). Unsafe variants: `review/manifest.py:156`, `cases.py:800`, `calls.py:287`, `score.py:147`, `report.py:467` do not flush to disk before the rename; `cases.py:802` uses a fixed temporary name.
  - Group 11 copies (9): `reflect/runner.py:92-111`, `recommend/cache.py:173-195`, `src/superclaude/pr_submit/contract_setup/writer.py:184-190` (leaves its temporary file behind if the rename fails), `issue_watch/cycle.py:574-589`, `issue_watch/dispatch.py:190-200` (fixed temporary name), `issue_watch/first_run.py:167-184`, `evidence/spool.py:300-311`, `issue_pipeline/handoff.py:513-528`; only `engine`, `cycle`, `spool` and `handoff` sync to disk. Eight more found by grep outside group 11: `contract.py:45`, `init_lite.py:221`, `install_hooks.py:516`, `observe/export.py:276`, `review/decide/contract.py:604`, `review/decide/eval/runner_env.py:159`, `swarm/normalize.py:264`, `swarm/reduce.py:333`.
  - Action: one text-and-bytes helper in a neutral module, used by all. Smallest first step: `src/superclaude/pr_submit/contract_setup/writer.py:184-190`. Merging also fixes the copies that skip the flush.
- **F-50. Swarm recipe helpers**: `iso_now` identical in `swarm/recipes/bare_review_v1.py:123`, `findings_table_v1.py:137`, `hypothesis_table_v1.py:165`, `verdict_only_v1.py:226` (100% of the body); the truncate helper identical in `findings_table_v1.py:142`, `hypothesis_table_v1.py:170`, `verdict_only_v1.py:231`. Action: one copy each in `swarm/recipes/_primitives.py`.
- **F-51. Timestamp format and `_now`**: the string `"%Y-%m-%dT%H:%M:%SZ"` is defined 8 times (`review/decide/contract.py:89`, `review/decide/eval/cases.py:43`, `review/decide/pipeline/models.py:57`, `preflight.py:54`, `run.py:66`, `review/telemetry.py:142`, `swarm/state.py:133`, `swarm/recipes/_primitives.py:17`); `_now` is written 3 times (`review/decide/pipeline/models.py:114`, `run.py:75`, `quick.py:91`). Action: one constant per package at least.
- **F-52. Hash helpers, 11 one-line copies in `review/`**: `sha256_file` at `review/manifest.py:93`, `review/grader_eval/freeze.py:97`, `review/decide/eval/cases.py:521`, `runner_env.py:155`, `freeze.py:449` (95%); `_sha256` at `review/decide/pipeline/models.py:118`, `preflight.py:70`, `review/decide/eval/runner_env.py:151`, text variants `quick.py:95`, `review/ledger.py:59`; `sha256_json` at `review/manifest.py:87` and `review/panel.py:599` (second body not read). Action: one copy each.
- **F-53. `git` runners in `review/decide/`**: `review/decide/eval/cases.py:635` and `review/decide/eval/leak.py:417` are near-identical wrappers (85%) on the guarded runner `review/decide/eval/_proc.py`; `review/decide/invoke/shadow.py:53` calls `subprocess.run` directly, skipping the read-only guard and the timeout (60%). Action: keep the `leak` version; route `shadow` through `_proc.run_readonly` or document why not.
- **F-54. `src/superclaude/cli/review/__init__.py:24-25`** (low). The subcommand list names `lint_cmd` and `estimate_cmd`; neither file exists (Glob of `src/superclaude/cli/review/**`); the loader skips a missing module silently. Other mentions: `docs/reference/review-panel-callers.md:110`, `docs/testing/v6.4.0/user/D14-review-cli.md:7`. Action: remove the two names or add the modules.
- **F-55. `src/superclaude/cli/eval/claude_process.py:253` and `:286`**. The general eval harness imports one study's module (`superclaude.cli.review.decide.eval.case_audit`) to read one constant (`READER_MODEL`), and the same four lines are written twice (100%). Action: move the constant to a neutral place and build the settings once.
- Already tracked, not re-flagged: all of `src/superclaude/cli/audit/` (40 rows; Pass 3 confirms no module is reached from production by import, with two non-import ties: `audit/credential_scanner.py` is the reference copy pinned by `tests/skills/test_closeout_protocol.py:32` against `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:195`, and `audit/wiring_whitelist.yaml` is pinned at `tests/unit/test_cli_install.py:73`), 13 `pipeline/` rows, `observe/decision_adapter.py`, `review/decide/eval/canary.py`, `review/decide/pipeline/sensitivity.py`.

**Group 11: smaller command packages** (all new in Pass 3; paths are under `src/superclaude/cli/` unless written in full; overlap figures estimated by reading; no code was run)

- **F-56. `estimate/collect.py:108` runs the bare program name `orca`** and ignores `ORCA_CLI_COMMAND`, against the rule in `sweep/probes.py:68` ("never bare orca") and the warning at `install_user_setup.py:291-294` (a bare `orca` on Linux is usually the GNOME screen reader). It also does not check the reply's `truncated` flag (grep in the file: 0), which `coord_standing/owned.py:145` does. Action: call `engine.orca.orca_runner`. Related: four different rules for finding the Orca program (`engine/orca.py:97-115`, `sweep/probes.py:339-341`, `issue_watch/launch.py:333-373`, `estimate/collect.py:108`).
- **F-57. The rule for reading a GitHub project from a git address differs between packages**. `issue_watch/launch.py:379-382` and `estimate/collect.py:41-44` accept two address forms; `sweep/probes.py:1641-1644` accepts four (also `ssh://git@github.com/` and `https://user@github.com/`) and lower-cases the result. The same checkout can be a GitHub project for the sweep and not for the watcher. `estimate/collect.py:38-67` is about 95% a copy of `issue_watch/launch.py:376-400`. Action: one parser, one accepted set; owner decides whether the two extra forms count.
- **F-58. `coord_standing/owned.py:128-130`**. Its worker-list paging (about 80% a copy of `sweep/ledger.py:287-320`) stops after the first 100 rows when the reply has no `page` object; the sweep's copy handles that case (`sweep/ledger.py:308-312`). A Run with more than 100 workers would be reported with workers missing. Action: reuse the sweep's pager. Settled by: one live `orchestration worker-list --limit 100 --json` reply. The reply check `owned.py:78-101` is about 85% a copy of `sweep/ledger.py:249-271`.
- **F-59. `_fsync_dir` written five times**: `issue_pipeline/approval_record.py:78`, `issue_watch/audit.py:154`, `issue_watch/record.py:464` (100% equal), `evidence/spool.py:101`, `asks/decision_store.py:241` (about 90%). Action: one helper beside `engine/state.write_atomic`.
- **F-60. Three copies of one subprocess wrapper inside `estimate/`** (low): `estimate/visibility.py:38-44`, `estimate/survey.py:48-55`, `estimate/collect.py:70-76`; they differ only in timeout and failure value. Action: one wrapper with a timeout argument.
- **F-61. Project-folder key and location**: `_project_key` at `asks/relay.py:174-175` and `sweep/probes.py:2215-2217` (100% of the fragment), a third form at `coord_standing/evidence.py:105-110`; the folder `~/.claude/projects` is located in five files (`asks/module.py:144`, `coord_standing/evidence.py:102`, `estimate/transcripts.py:35`, `sweep/commands.py:173`, `sweep/probes.py:3338`). Action: import one.
- **F-62. Reading the git origin, three variants** (low): `asks/relay.py:307-324`, `coord_watch/target.py:45-63` (about 85%), `asks/decision_store.py:657-663`. Action: one function with an optional root.
- **F-63. Four one-line copies of `engine/clock.py:50` (`utc_now`)** (low): `asks/commands.py:57`, `issue_watch/dispatch.py:141`, `issue_watch/first_run.py:79`, `sweep/probes.py:2207`. Action: import `utc_now`.
- Already tracked, not re-flagged: `recommend/models.py`, `src/superclaude/execution/reflection.py`, `src/superclaude/execution/self_correction.py`. New relation: `src/superclaude/pm_agent/` is the live twin of those two modules (it is the shipped pytest plugin: `src/superclaude/__init__.py:12-14`, `src/superclaude/pytest_plugin.py:14-17`, `pyproject.toml:70-71`), which supports the Pass 2 action. Caution from group 11: several copies are deliberate and pinned by tests (`tests/issue_watch/test_origin_parity.py`, `tests/issue_watch/test_find_orca_parity.py`, `tests/engine/test_orca_identity.py`); check `tests/engine/test_import_boundaries.py` and `tests/run_ledger/test_imports.py` before removing one.

**Group 12: tests** (all new in Pass 3)

- **F-64. `tests/pipeline/test_release_gate_validation.py:123-139`**. The test `test_all_deliverable_types_present` is always skipped: line 130 hard-codes `/config/workspace/SuperClaude_Framework/.dev/releases/complete/v.2.11-roadmap-v4/tasklist/artifacts`, a path on another machine, and line 132 skips when it is absent. Action: delete the method.
- **F-65. `tests/pipeline/**` (33 test files)**. About 26 of them cover modules that no code outside `src/superclaude/cli/pipeline/` imports. Action: decide together with F-48.
- **F-66. `_state_home` written three times**: `tests/asks/conftest.py:19-26`, `tests/observe/conftest.py:52-59`, `tests/worktree_cleanup/conftest.py:40-47` (100% of the code line). Action: one shared fixture.
- **F-67. The guard `no_subprocess` written twice, with a third variant**: `tests/run_ledger/conftest.py:12-26` and `tests/sweep/conftest.py:22-42` (about 90%, estimated by reading), `tests/observe/conftest.py:38-49`. Action: one shared guard that takes the marker name.
- **F-68. Git test helpers**: `git_in` and the identity fixture twice (`tests/vcs/conftest.py:42-78`, `tests/worktree_cleanup/conftest.py:50-174`, about 75%); 17 identical lines in `tests/skills/test_plan_gate.py:30-46` and `tests/skills/test_plan_gate_head.py:30-46`; 29 private `git` or `_git` functions in test modules (grep `^def _?git\(` in `tests/`). Action: one shared `git_in`.
- **F-69. Script loading by file path written out in 79 test files** (92 hits for `spec_from_file_location` in `tests/`), with identical bodies, for example `tests/org_rulesets/conftest.py:23-28` and `tests/worktree_cleanup/conftest.py:26-31`, and `_load` in `tests/skills/test_issue_build_shortlist.py:23`, `test_issue_create_kinds.py:47`, `test_issue_post_guards.py:22`. Action: one shared loader.
- **F-70. `tests/commands`: 13 private frontmatter parsers in 3 variants** (9 identical `_frontmatter` bodies in the closeout, coordinator, git, issue, iteration_plan, post_release, release, release_testing and worktrees command tests; 3 more in `tests/commands/test_graph_command.py:97`, `test_impact_command.py:129`, `test_sweep_command.py:72`); and one fixture written twice in `tests/pr_submit/test_merge_guard_scenarios.py:47-51` and `tests/pr_submit/test_set_draft_state.py:219-223` (100%). Action: one helper per folder `conftest.py`.
- **F-71. `tests/conftest.py:213-318`** (low). Five fixtures (`sample_context`, `low_confidence_context`, `sample_implementation`, `failing_implementation`, `temp_memory_dir`) are used only by `tests/unit/test_confidence.py`, `tests/unit/test_self_check.py` and `tests/unit/test_reflexion.py`. Action: move them to a `tests/unit/conftest.py` and correct the comment at lines 17-18.
- Already tracked, not re-flagged: `tests/audit/` (20 rows in Pass 2), `tests/audit-trail/` (4 files), 26 unread fixture or record files in 7 families. Notes, not findings: three skip branches can no longer trigger (`tests/swarm/test_reduce.py:493-495`, `tests/swarm/test_inv012_tui_opt_in.py:452-457`, `tests/troubleshoot/backtest/_impl_guard.py:30-40`).

**Group 13: skills**

- **F-72. `refs/remediation-handoff.md` in three skills**: `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md`, `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`. New in Pass 3. One procedure in three hand-edited copies: 28% and 32% (computed), 40% for the reflect and troubleshoot pair (estimated by reading). They have drifted: grep `superseded_by|review_verdict` gives 3 hits in the reflect copy (guards against a replaced plan and a failed review) and 0 in the other two. Action: decide whether the other two need the same guards; if so, move the shared steps into one file the others cite by installed path.
- **F-73. `src/superclaude/commands/spec-panel-stoprule.md` and `src/superclaude/commands/spec-panel.md`** (reported by groups 13 and 14). New in Pass 3. The variant is a clone: about 90% (group 13) to 95% (group 14) identical, estimated by reading; 48 of 49 section headings in the same order. The variant adds `## Activation`, lacks `## Review-loop prompts (hard gate)` (`spec-panel.md:266-268`), and line 18 cites a "472-line" base that is now 488 lines. Both files show `/sc:code-to-spec` as a working example (`spec-panel.md:430-431`, `spec-panel-stoprule.md:436-437`) and that command does not exist. The skill `src/superclaude/skills/sc-spec-panel-stoprule-protocol/` is live and stays (used by `src/superclaude/cli/review/ledger.py:479` and four tests). The other arms the group definition named (skills `sc-diffgate`, `sc-review-ledger`; commands `spec-panel-armb`, `spec-panel-diffgate`, `spec-panel-ledger`, `spec-panel-ponytail`) do not exist (grep `sc-diffgate|sc-review-ledger`: 0). Action: the owner decides whether the experiment has ended; if it stays, cut the clone to its differing sections plus a pointer. Each group left the decision to the other; it is open.
- **F-74. `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json`**. New in Pass 3. Named by `tests/review/review_panel_golden.py:1`, `tests/review/test_decide_panels.py:3,33`, `tests/review/test_decide_seat_files.py:24`; grep in `src/superclaude/cli/review/decide/**/*.py`, the skill's Markdown files and `src/superclaude/commands/decide.md`: 0. It looks like test material shipped to users. Action: read the three tests; if only tests read it, move it under `tests/review/`. Open point: `src/superclaude/cli/review/decide/eval/decide_arm.py` mentions `panels/` and was not read; group 14's wiring table treats this file as the list of seat models.

**Group 14: agents and commands** (all new in Pass 3)

- **F-75. `src/superclaude/agents/rf-qa.md`**. Line 83 tells the reader to follow `~/.claude/skills/task-builder/SKILL.md`; no `task-builder` skill exists (Glob `src/superclaude/skills/task-builder/*`: 0); lines 339 and 349 describe its checks too. It shares hand-copied text with F-76: at least 15% verified (the 31-line tool list, the Parallel Partitioning section, the severity rule), about 40% estimated. Its pipeline siblings are retired (`src/superclaude/cli/install_retired_data.py:37-42`) but `/sc:reflect` still spawns it. Action: remove or repoint the references; decide whether the phases only the retired pipeline used still belong.
- **F-76. `src/superclaude/agents/rf-qa-qualitative.md`**. Line 84 has the same missing `task-builder` reference, and it holds the same shared blocks. Same action.
- **F-77. `src/superclaude/commands/agent.md`**. Line 12 says "this plugin launches `/sc:agent` automatically at session start"; nothing does (grep `sc:agent` over `src/` and `plugins/` finds no hook; `src/superclaude/core/HOW-WE-WORK.md:299` says startup announcements do not prove automatic activation). Action: delete or correct line 12 in this file and in `plugins/superclaude/commands/agent.md`.
- **F-78. `src/superclaude/agents/pm-agent.md`** (light). 718 lines whose only spawner reference is a `personas:` label (`src/superclaude/commands/pm.md:7`); the skill `sc-pm-protocol` never names it (grep `pm-agent` in `src/superclaude`: 3 files). Same weak link for `src/superclaude/agents/python-expert.md` (`src/superclaude/commands/task.md:8`). Action: read it beside `src/superclaude/skills/sc-pm-protocol/SKILL.md` and decide whether the agent file is still what runs.
- **F-79. `src/superclaude/skills/sc-decide-protocol/SKILL.md:22`**. It offers the `deep-opus` configuration, whose judge seat file is deliberately not shipped (`panels/golden-resolution.json:180-191`; `tests/review/test_decide_seat_files.py:6-8,97-98`). Action: say so in the skill, or drop the row. Not traced: what a real `deep-opus` run does when the seat is missing.
- Already tracked, not re-flagged: `src/superclaude/commands/validate-tests.md` (new fact: its default target `tests/sc-task/` holds no files), `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md`, `src/superclaude/rules/core/agent_discipline_hook.md`, `src/superclaude/agents/repo-index.md`.

---

## Duplication Matrix (merged)

Main rows of each group's matrix. "Computed" figures come from the measured tables; "est." means estimated by reading.

| Group | File A | File B | Overlap | Recommendation |
|---|---|---|---|---|
| 01 | `PROJECT_INDEX.md` | `PROJECT_INDEX.json` | about 85% (est.); they contradict each other | Already tracked in Pass 2: delete both together |
| 01 | `CLAUDE.md` | `src/superclaude/core/CLAUDE.md` | 23% (computed) | KEEP both |
| 01 | `CLAUDE.md` | `AGENTS.md` | 0% (est.) | KEEP both |
| 01 | `Makefile` target `clean` (lines 73-78) | `scripts/cleanup.sh` | 100% of the target, about 15% of the script (est.) | Makefile is canonical; script already tracked in Pass 2 |
| 01 | `pyproject.toml` | `package.json` | under 5% (est.) | Already tracked in Pass 2 |
| 01 | `return-contract.yaml` | files of that name written by `sc-implement-protocol` | 0% of fields (est.) | DELETE the root file (D-1) |
| 02 | `docs/testing/v6.4.0/c-e2e-run.sh` | `docs/testing/v6.4.1/c-e2e-run.sh` | 92% (computed) | KEEP both as frozen records |
| 02 | `docs/testing/master-51f0c9a1/c-e2e-run.sh` | `docs/testing/v6.4.0/c-e2e-run.sh` | 81% (computed) | KEEP both |
| 02 | `docs/testing/v6.0.0/c-e2e-run.sh` | `docs/testing/master-51f0c9a1/c-e2e-run.sh` | 48% (computed) | KEEP both |
| 02 | `docs/testing/v5.0.0/c-e2e-run.sh` | each later `c-e2e-run.sh` | 12 to 19% (computed) | KEEP |
| 02 | `docs/testing/v6.4.1/c-e2e-run.sh` | `docs/testing/release/e2e-install.sh` | about 15 to 20% (est.) | KEEP; `e2e-install.sh` is canonical |
| 02 | `scripts/merged_pr_log_orca_automation.md` | `scripts/worktree_cleanup_orca_automation.md` | about 40% (est.) | KEEP both (each pinned by a test) |
| 02 | `scripts/worktree_cleanup.py:2759` | `src/superclaude/cli/evidence/secrets.py:38` | one list copied, guarded by `tests/evidence/test_redaction.py:53` | KEEP |
| 02 | `scripts/release_prep.py` (name rules) | `src/superclaude/cli/branch_roles.py` | rule copy, guarded by `tests/release_prep/test_parity.py` | KEEP |
| 03 | 10 persona agents in `plugins/superclaude/agents/` | source files | 99 to 100% (computed) | CONSOLIDATE (C-1) |
| 03 | `plugins/superclaude/agents/deep-research-agent.md` | source file | 87% (computed) | CONSOLIDATE (C-3) |
| 03 | `plugins/superclaude/agents/deep-research.md` | source file | 48% (computed) | Pass 2 FLAG stands |
| 03 | 11 commands in `plugins/superclaude/commands/` | source files | 78 to 97% (computed) | CONSOLIDATE (C-4) |
| 03 | `plugins/superclaude/commands/troubleshoot.md` | source file | 25% (computed) | CONSOLIDATE (C-5) |
| 03 | `plugins/superclaude/commands/spec-panel.md` | source file | 99% (computed) | CONSOLIDATE, keep line 266 (C-6) |
| 03, 08 | `plugins/superclaude/hooks/hooks.json` | `src/superclaude/hooks/hooks.json` | 75% (computed) | FLAG (F-11) |
| 03, 08 | `freshness-post-read.sh`, `freshness-pre-edit.sh`, `freshness-session-start.sh`, `freshness-subagent-start.sh`, `freshness-user-prompt.sh` in `plugins/superclaude/hooks/scripts/` | source files | 87%, 86%, 78%, 40%, 76% (computed) | CONSOLIDATE (C-7) |
| 03, 08 | `plugins/superclaude/hooks/scripts/freshness-file-changed.sh` | source file | 94% (computed) | Already tracked in Pass 2 |
| 03 | `plugins/superclaude/skills/confidence-check/confidence.ts` | source file; root `skills/confidence-check/confidence.ts` | 93%; 100% (computed) | CONSOLIDATE (C-8) |
| 03, 09 | `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | `src/superclaude/core/HOW-WE-WORK.md` | 100% (same sha256) | KEEP (deliberate, test-held) |
| 03 | 100 other files in `plugins/superclaude/` | source files | 100% (computed) | KEEP while the plugin exists |
| 04 | 13 short persona agents `agents/sc-*.md` | source; plugin | 88 to 89%; 88 to 90% (computed) | FLAG, retire root (F-18) |
| 04 | `agents/sc-pm-agent.md`, `agents/sc-socratic-mentor.md` | source; plugin | 94%; 94 to 95% (computed) | FLAG, retire root |
| 04 | `agents/sc-deep-research-agent.md`, `agents/sc-deep-research.md` | source; plugin | 79% and 41%; 92% and 88% (computed) | FLAG, retire root |
| 04 | `agents/sc-README.md`, `commands/sc-README.md` | source readme files | 49%, 25% (computed) | FLAG, retire root |
| 04 | 9 root commands (`sc-agent` 94%, `sc-analyze` 73%, `sc-cleanup` 82%, `sc-research` 81%, `sc-test` 81%, `sc-explain` 79%, `sc-business-panel` 79%, `sc-document` 77%, `sc-design` 69%) | source files | as listed (computed) | FLAG, retire root |
| 04 | 10 root commands (`sc-spec-panel` 40%, `sc-task` 23%, `sc-workflow` 22%, `sc-implement` 21%, `sc-pm` 21%, `sc-brainstorm` 20%, `sc-help` 20%, `sc-troubleshoot` 19%, `sc-reflect` 16%, `sc-recommend` 10%) | source files | as listed (computed) | FLAG, retire root |
| 04 | `skills/confidence-check/SKILL.md` | source; plugin | 98%; 100% (computed) | FLAG, retire root |
| 05 | 25 guides in `docs/testing/master-51f0c9a1/` | same names in `docs/testing/v6.4.0/` | 87% over the 25 pairs (summed from the computed table); single pairs 61 to 98% | KEEP both under the stated policy; F-22 |
| 05 | `docs/testing/master-51f0c9a1/sysop/E11-worktree-cleanup.md` | `docs/testing/v6.4.0/sysop/E11-worktree-cleanup.md` | 4% (computed); the second is a 9-line pointer | KEEP |
| 05 | `post-release-manifest.json` of `v6.4.0` | of `v6.4.1`; of `master-51f0c9a1` | 84%; 82% (computed) | KEEP, carried forward by design |
| 05 | `c-e2e-transcript.txt` of `master-51f0c9a1` | of `v6.4.0` | 82% (computed) | KEEP both (each cited by `docs/getting-started/upgrading.md`) |
| 05 | `post-release-report.md`, any two folders | | 20 to 31% (computed) | KEEP, not duplicates |
| 06 | `docs/reference/common-issues.md` | `docs/reference/troubleshooting.md` | about 60% of the first (est.) | CONSOLIDATE (C-9) |
| 06 | `docs/reference/diagnostic-reference.md` | `docs/developer-guide/testing-debugging.md` | about 60% of the first 100 lines (est.) | FLAG (F-26) |
| 06 | `docs/developer-guide/README.md` | `docs/developer-guide/documentation-index.md` | about 55% of the first (est.) | CONSOLIDATE (C-10) |
| 06 | `docs/dev/lens-contribution-policy.md` | `docs/swarm/lens-contribution-policy.md` | 1% (computed) | MOVE (M-2) |
| 06 | `docs/eval/retry.md` | `docs/eval/runtime.md` | about 20% (est.) | KEEP both |
| 06 | `docs/user-guide/mcp-servers.md` | `docs/user-guide/mcp-installation.md` | about 15% (est.) | FLAG (F-35) |
| 06 | `docs/designs/orchestrator-mode.md` | `docs/user-guide/orchestrator-mode.md` | 9% (computed) | KEEP both |
| 06 | `docs/user-guide/brainstorm.md` | `src/superclaude/commands/brainstorm.md` | 41% (computed) | KEEP; not assessed further |
| 07 | `src/superclaude/examples/release-spec-template.md` | `src/superclaude/templates/documents/release-spec-template.md` | 99% (computed) | CONSOLIDATE (C-11) |
| 07 | `src/superclaude/examples/tdd_template.md` | `src/superclaude/templates/documents/tdd_template.md` | 97% (computed) | Already tracked in Pass 2; drift runs both ways |
| 07, 13 | `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` | `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` | 100% (same sha256) | CONSOLIDATE (C-12) |
| 07 | `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` | `02_mdtm_template_complex_task.md`; `01_mdtm_template_generic_task__gfdoc.md` | about 90%; about 60% (est.) | FLAG (F-37) |
| 07 | `src/superclaude/templates/workflow/05_prd_template.md` | `src/superclaude/templates/documents/prd_template.md` | under 5% (est.) | Not duplicates |
| 07 | six skill `templates/result.md` files | each other | under 10% pairwise (est.) | KEEP all |
| 08 | `src/superclaude/hooks/scripts/block-bare-python.sh` | `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` | about 75% (est.) | FLAG (F-41) |
| 08 | `src/superclaude/hooks/scripts/ask-format-check.sh` | `src/superclaude/hooks/scripts/worker-stop-guard.sh` | about 12% (est.) | KEEP; a fix to the shared settings reader must be made twice |
| 08 | 9 hook scripts in `src/superclaude/hooks/scripts/` | plugin copies | 100% | KEEP (7 held equal by tests) |
| 09, 14 | `src/superclaude/rules/core/anti_sycophancy.md` | `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` | 100% (same sha256) | FLAG (F-44) |
| 09 | `src/superclaude/cli/install_agents.py` | `install_core.py`; `install_commands.py` | about 80% each (est.) | FLAG (F-45) |
| 09 | `src/superclaude/cli/install_templates.py` | `src/superclaude/cli/install_user_setup.py:87-128` | copy loop about 90% (est.) | FLAG (F-45) |
| 09 | `src/superclaude/cli/install_hooks.py:535-538` | `src/superclaude/cli/install_keep.py:32-39` | about 60% (est.) | FLAG (F-46) |
| 09 | `src/superclaude/cli/contract.py` | four other `contract.py` files | 6 to 8% (computed) | KEEP all |
| 10 | `src/superclaude/cli/swarm/atomic.py:14` | 20 file-writer copies | 60 to 95% (est.) | FLAG (F-49) |
| 10 | `iso_now` in 4 recipe modules; truncate helper in 3 | each other | 100% of the body | FLAG (F-50) |
| 10 | `src/superclaude/cli/review/decide/eval/cases.py:635` | `leak.py:417`; `invoke/shadow.py:53` | 85%; 60% (est.) | FLAG (F-53) |
| 10 | `src/superclaude/cli/eval/retry.py` | `src/superclaude/cli/swarm/dispatch.py:195` | under 10% (est.) | KEEP both |
| 10 | `src/superclaude/cli/audit/credential_scanner.py` patterns | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:195` onward | about 100% by intent, test-guarded | KEEP |
| 11 | `src/superclaude/cli/issue_watch/launch.py:376-400` | `src/superclaude/cli/estimate/collect.py:38-67` | about 95% (est.) | FLAG (F-57) |
| 11 | `src/superclaude/cli/sweep/ledger.py:249-271` and `:287-320` | `src/superclaude/cli/coord_standing/owned.py:78-101` and `:104-137` | about 85% and 80% (est.) | FLAG (F-58) |
| 11 | `src/superclaude/cli/engine/state.py:65-79` | 8 copies in group 11 | same pattern | FLAG (F-49) |
| 11 | `src/superclaude/execution/reflection.py`, `self_correction.py` | `src/superclaude/pm_agent/confidence.py`, `reflexion.py` | about 0% shared code, same purpose | Already tracked in Pass 2 |
| 12 | 2 groups of 3 golden files under `tests/swarm/fixtures/bare_review_v1/golden/` | each other | 100% (computed) | KEEP (one folder per scenario) |
| 12 | `tests/run_ledger/conftest.py:12-26` | `tests/sweep/conftest.py:22-42` | about 90% (est.) | FLAG (F-67) |
| 12 | `tests/vcs/conftest.py:42-78` | `tests/worktree_cleanup/conftest.py:50-174` | about 75% (est.) | FLAG (F-68) |
| 12 | `_frontmatter` in 12 files of `tests/commands/` | each other | 100% of the body within each variant | FLAG (F-70) |
| 13 | three `refs/remediation-handoff.md` files | each other | 28%, 32% (computed), 40% (est.) | FLAG (F-72) |
| 13, 14 | `src/superclaude/commands/spec-panel-stoprule.md` | `src/superclaude/commands/spec-panel.md` | 90 to 95% (est.) | FLAG (F-73) |
| 13 | `src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md` | `src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md` | 34% (computed) | KEEP both |
| 07, 13, 14 | `src/superclaude/commands/handoff.md` | `src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md` | 34% (computed) | KEEP both (group 14); groups 07 and 13 did not assess it |
| 14 | `src/superclaude/agents/deep-research.md` | `src/superclaude/agents/deep-research-agent.md` | about 33% of the short file (est.) | CONSOLIDATE (C-13) |
| 14 | `src/superclaude/agents/rf-qa.md` | `src/superclaude/agents/rf-qa-qualitative.md` | 15% verified, about 40% (est.) | FLAG (F-75, F-76) |
| 14 | `src/superclaude/agents/issue-worker-t1.md`, `t2`, `t3` | each other | 73 to 78% (est.) | KEEP (one file per model pin by design) |
| 14 | 10 `src/superclaude/agents/decide-seat-*.md` | each other | 85% (est.) | KEEP (test-pinned) |

---

## Broken References (deduplicated)

New in Pass 3 (23 entries as the groups counted them):

- `README.md:124` -> `tests/pm_agent/` (missing; the tests are `tests/unit/test_confidence.py`, `tests/unit/test_self_check.py`, `tests/unit/test_reflexion.py`). Group 01.
- `KNOWLEDGE.md:205` -> `src/superclaude/cli/roadmap/integration_contracts.py`; `KNOWLEDGE.md:219` -> `src/superclaude/cli/roadmap/obligation_scanner.py`; `KNOWLEDGE.md:265` -> `src/superclaude/cli/roadmap/spec_parser.py` and `src/superclaude/cli/roadmap/structural_checkers.py` (4 entries, all missing). Group 01.
- `KNOWLEDGE.md:325` -> `docs/guides/sprint-cli-tools-release-guide.md` (missing). Group 06.
- `docs/developer-guide/agent-dispositions.md:40` and `:42` -> agents `issue-judge-t1` and `issue-judge-t3` (no such files in `src/superclaude/agents/`). Group 06.
- `plugins/superclaude/commands/brainstorm.md:141`, `pm.md:52`, `reflect.md:140`, `task.md:159` -> skills `sc-brainstorm-protocol`, `sc-pm-protocol`, `sc-reflect-protocol`, `sc-task-protocol` (not in `plugins/superclaude/skills/`; they exist in the source). 4 entries. Group 03.
- `plugins/superclaude/commands/spec-panel.md:218` and `plugins/superclaude/commands/spec-panel-stoprule.md:229` -> `src/superclaude/examples/release-spec-template.md` (exists in the checkout, absent from any plugin build). 2 entries. Group 03; the same line in the source commands is noted by groups 07 and 13 (F-17).
- `docs/testing/v6.4.1/post-release-report.md:120` -> `docs/testing/v6.4.1/audit.log`; `docs/testing/v6.5.0/post-release-report.md:103` -> `docs/testing/v6.5.0/audit.log` (both missing; see F-24). Group 05.
- `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:23-24` and `02_mdtm_template_complex_task.md:23-24` -> "task-builder" (no such skill or command). Group 07.
- `src/superclaude/agents/rf-qa.md:83` and `src/superclaude/agents/rf-qa-qualitative.md:84` -> `~/.claude/skills/task-builder/SKILL.md` (no `src/superclaude/skills/task-builder/`). 2 entries. Group 14. Same missing target as the previous entry.
- `src/superclaude/commands/spec-panel.md:430-431` and `src/superclaude/commands/spec-panel-stoprule.md:436-437` -> `/sc:code-to-spec` (no `src/superclaude/commands/code-to-spec.md`). 2 entries. Group 14.
- `src/superclaude/cli/eval/artifact_layout.py:109` -> `schemas/suite.schema.json` (the file is `src/superclaude/cli/eval/suites/suite.schema.json`). Group 10.
- `tests/ci_support/lanes.yaml:14` -> `tests/sprint/test_property_based.py` (folder missing; also named at `tests/conftest.py:18`). Group 12.
- `tests/pipeline/test_release_gate_validation.py:130` -> an absolute path on another machine (see F-64). Group 12.

Already tracked in Pass 1 or Pass 2, seen again (7 entries counted by groups 03 and 07, plus uncounted repeats):

- `scripts/build_superclaude_plugin.py:18,22` -> `plugins/superclaude/manifest/` and `metadata.json`; `:84` -> `plugin.template.json`; `:89` -> `marketplace.template.json` (missing). Groups 01, 02, 03 and 04.
- `src/superclaude/templates/modularization-template-review/INDEX.md:11-15,17-18,20-37` -> `.claude/templates/reports/<name>`; `INDEX.md:5` -> `.claude/skills/skill-eval/templates/ab-report_template.md`; `INDEX.md:7,43` -> `evals/engine/suites/`; `qa-research-depth_report_template.md:25` and `qa-research-evidence_report_template.md:25` -> `.claude/templates/reports/qa-lens_report_template.md` (all missing). Group 07.
- `scripts/cleanup.sh:99` -> `scripts/validate_pypi_ready.py`; `NOTICE:21` -> `src/superclaude/cli/eval/pty/LICENSE`; `package.json:6,7,12` -> `bin/`; `src/superclaude/commands/validate-tests.md:22` -> `tests/sc-task/`. Groups 01, 02 and 14.

Stale statements, not counted as broken references:

- `src/superclaude/agents/reuse-auditor.md:115` says "prd already imports from `cli.pipeline`"; no such importer exists (groups 10 and 12).
- `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml:31` carries an absolute path from another machine (group 10).
- `plugins/superclaude/hooks/hooks.json:8` runs `~/.claude/hooks/session-init.sh`, while the plugin's copy sits at `plugins/superclaude/scripts/session-init.sh` (groups 02 and 08).
- `docs/releases/v6.0.0.md:252` says no test reads root `commands/`; three root command files are now pinned by `tests/commands/test_help_text_fixes.py:17,41,92` (group 04).
- `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:134` names `anti_sycophancy_guide.md`; target not checked (group 09).

---

## Not Audited

Shared limits, stated by nearly every group: no shell, so no test, build, diff or `git` command was run and git history was not read; `.dev/` was not searched; overlap figures marked "estimated by reading" were not measured.

- **Group 01**: `CHANGELOG.md` body (headings only); most of `KNOWLEDGE.md`; `src/superclaude/core/CLAUDE.md`, `docs/memory/README.md`, `docs/developer-guide/README.md` not read; `.github/issue-watch-approvers/` and the link anchor at `CONTRIBUTING.md:82` not checked; the 33 pytest markers in `pyproject.toml:111-144` not checked one by one; whether the tag `v6.3.0` exists.
- **Group 02**: 13 Python scripts read for header and imports only; `pyproject.toml` packaging rules not read; the `read_env()` function that `scripts/swarm_env_readiness.sh` says it mirrors; most of two `c-e2e-run.sh` files.
- **Group 03**: bodies of 11 plugin commands and `confidence.ts` compared by headings, frontmatter and targeted greps only; whether the 7 plugin skills spawn agents missing from the plugin; whether `tests/unit/test_cli_install.py` has an exact-match check beyond the presence check; three Pass 2 index lines too long to display.
- **Group 04**: 34 of the 43 root files not re-read (rows rest on the computed table and Pass 2); `src/superclaude/cli/install_agents.py:125` and `install_commands.py:146` not read (Pass 1 citation); what wrote the `/sc:sc:sc:` names; the rest of `docs/` not searched for "load the root as a plugin"; no wiring table.
- **Group 05**: most files read only in their first 6 to 70 lines; not opened: 13 of 18 `docs/testing/release/G*.md` beyond their `reuse:` lines, 14 `v5.0.0` files, 21 `master-51f0c9a1` files, 31 `v6.4.0` files, every transcript and manifest body; `master-51f0c9a1` got 9 sampled files, one short of 10; several overlaps not computed; the Pass 2 recommendation for the red `v6.4.1` transcript could not be read.
- **Group 06**: not read at all: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md`, `docs/onboarding/ironclaude-onboarding.html`, the bodies of `docs/releases/*.md`, the `docs/reference/complexity-*.md` bodies, `docs/getting-started/installation.md` and `upgrading.md` bodies, 31 design bodies; several named comparisons not made (root `README.md` install steps against `docs/getting-started/installation.md`, `docs/user-guide/flags.md` and `modes.md` against the source, `docs/user-guide/codegraph.md` against `src/superclaude/core/CODEGRAPH.md`); five Pass 2 index rows for `docs/memory` were cut by the search tool.
- **Group 07**: not opened: 10 of 13 `templates/documents/` files, 25 of 28 `modularization-template-review/` files, 5 of 11 `templates/workflow/` files, 58 of 69 skill-local templates, both `deep_research_workflows.md` copies; the 81 differing lines of the two `tdd_template.md` files characterised from frontmatter and headings only; loader lines for 16 `sc-iteration-plan-protocol` templates not re-verified.
- **Group 08**: `estimate-agent-guard.sh`, `launch-job-identity.sh`, `launch-level-guard.sh`, `launch-level-pre-push.sh` read for the first 60 to 75 lines only; `tests/hooks/**` by file list only; whether a test already holds the two scanners equal; how a plugin user would receive `plugins/superclaude/hooks/`.
- **Group 09**: bodies of `install_mcp.py` beyond lines 24-117, `install_codegraph.py`, `install_ccsession.py`, `doctor.py`, `init_lite.py`, `contract.py`, `branch_roles.py`, `pragmatic_helper.py`, `ic.py`, `pytest_plugin.py`, `tools/arch_lint.py`, `contracts/*`; `rules/prompts/*` compared by headings only; references marked as Pass 1 citations not re-opened; `src/superclaude/contracts/__pycache__/*.pyc` not classified.
- **Group 10**: the medium tier asks for 10 to 15 files read per folder; met for `review` (20) and `swarm` (12) only; `eval` (3), `audit` (4), `observe` (2), `pipeline` (2 plus import lines of 5) rest mainly on grep. Not read: `review/data/*.json`, `review/decide/eval/data/limits-text*.md`, `swarm/lenses/**`, `observe/fixtures/**`, `eval/suites/*.yaml`, `eval/pty*`, `review/panel.py:599`; four Pass 2 index rows unreadable.
- **Group 11**: 32 files read across 14 folders, below the tier's target; thinnest: `reflect`, `recommend`, `evidence`, `issue_pipeline`, `pr_submit`, `coord_watch` (one fragment or file each). Not opened: most of `sweep/`, every `asks/decision_*.py` except `decision_store.py`, `issue_watch/record.py`, `issue_watch/github.py`, several `estimate/` and `pr_submit/` modules. Not compared: `src/superclaude/pr_submit/run_log.py:67` with `src/superclaude/cli/evidence/secrets.py:238`; the append-and-sync log writers.
- **Group 12**: no file read in 25 test folders (file lists, import lines and grep counts only); classes sharing a name across folders not compared (`World` 14 definitions, `FakeGh` 7, `FakeOrca` 4, `Repo` 3); "always skipped" rests on reading (124 skip calls in 71 files listed, about 50 read); `tests/ci_support/timings.json` not opened; possible module-name clashes from folders without `__init__.py` not checked. The group found 39 top-level folders under `tests/`, not 45.
- **Group 13**: 10 of 392 files opened (7 in part); no script under any `scripts/` folder read; not every `sc-iteration-plan-protocol/templates/**` file traced to a loader; the 16 root files of `ccsession-tag/` not checked singly; `tests/skills/test_spec_panel_diffgate_fold.py` and `docs/designs/spec-panel-stoprule.md` not read. Lead not verified: the plugin copy of `confidence-check/SKILL.md` may point at a skill the plugin lacks.
- **Group 14**: 44 agent definitions not read beyond frontmatter; 35 commands not read (skill and command references checked by grep); large parts of both `rf-qa` files and lines 60-254 of the two spec-panel commands not compared; the eight prompt files in `src/superclaude/rules/prompts/` not compared.

---

## Cross-Agent Patterns

### Pattern 1: Stale extra copies of the installable files, with no working reader

- **Observed in**: groups 01, 02, 03, 04, 07, 08, 09, 13, 14.
- **Description**: `src/superclaude/` is the source. `plugins/superclaude/` is a hand-kept second copy (48 of 148 paired files differ) and the root `agents/`, `commands/`, `skills/` are an older third copy. Neither has a working loader; tests are what keep them in place.
- **Impact**: 149 plugin files, 44 root files, about 60 test files, three `pyproject.toml` lines, two `Makefile` targets, two installer fallbacks.
- **Recommendation**: two owner decisions (F-10 and F-18) settle C-1 to C-8, F-2(a), F-11 to F-17, F-19 to F-21 and the plugin half of M-1 at once.

### Pattern 2: Small helpers copied instead of shared

- **Observed in**: groups 08, 09, 10, 11, 12.
- **Description**: the same few lines are written again per package: the temp-file-then-rename writer (37 places named), `_fsync_dir` (5), timestamp and hash helpers, Orca and `git` callers, the installer copy loop (4), a 250-line hook scanner (2), test fixtures and loaders. Shared homes already exist (`src/superclaude/cli/engine/`, `src/superclaude/cli/swarm/atomic.py`, `src/superclaude/cli/install_keep.py`).
- **Impact**: the copies have drifted in behaviour: some writers skip the flush to disk, one pager drops rows (F-58), one Orca call uses a wrong program name (F-56), two installers lack a warning.
- **Recommendation**: fix the three behaviour gaps first (F-56, F-58, the writer in `src/superclaude/pr_submit/contract_setup/writer.py:184-190`), then merge family by family. Where a copy must stay, guard it with a test, as groups 02 and 10 found already done in four places.

### Pattern 3: Pointers to things removed in 6.0.0 or never added

- **Observed in**: groups 01, 06, 07, 09, 10, 12, 14.
- **Description**: `task-builder` (4 files), `/sc:code-to-spec` (2), the `roadmap` and `sprint` code (`KNOWLEDGE.md`, `tests/ci_support/lanes.yaml`), `cli-portify` (D-1), `prd` (`src/superclaude/agents/reuse-auditor.md:115`), `lint_cmd` and `estimate_cmd` (F-54).
- **Recommendation**: one sweep over the Broken References list.

### Pattern 4: Files shipped to every user that nothing reads

- **Observed in**: groups 01, 07, 08, 09, 13.
- **Description**: `src/superclaude/modes/`, `src/superclaude/mcp/`, `src/superclaude/templates/modularization-template-review/`, `src/superclaude/examples/`, `finding-profile.md`, `golden-resolution.json`, the `_plugins` package content, one machine's project list (F-42). The templates installer has no allow-list (`src/superclaude/cli/install_templates.py:61`).

### Pattern 5: Counts and status lines behind the tree

- **Observed in**: groups 01, 03, 06.
- **Description**: seven version values; command and agent counts of 42 or 44 against 46 and 58; "143 twins" against 148; design notes that say "nothing built" for shipped features; a dispositions table with removed agents marked keep.

### Pattern 6: One machine's paths in shared files

- **Observed in**: groups 01, 02, 08, 10, 12, 13.
- **Description**: `Makefile:110`, `scripts/run_swarm_real_e2e.sh:20`, `src/superclaude/hooks/auggie-projects.txt.example`, `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml:31`, `tests/pipeline/test_release_gate_validation.py:130`, `src/superclaude/skills/sc-crash-recovery/SKILL.md:4`.

### Wiring links (from the two groups that produced a wiring table)

- Group 03: inside the plugin copy, 15 hook scripts are registered through paths outside the plugin (claim without a working link), four commands start skills the plugin lacks, and `auggie-flag-clear.sh` clears a flag the plugin scripts never set.
- Group 14: `pm-agent` and `python-expert` are named only as persona labels (weak link); the `deep-opus` seat is missing by design (F-79); all model pins in `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:13-25` match the agent files.

### Repository rule checks

No group found a violation of the fork-only pull-request rule or the "never stage `.claude/`" rule. One family breaks the "no `src/superclaude/` paths in installed files" rule: F-17.

---

## Validation Results (Spot-Check)

Source: `.claude-audit/validation/pass3-validation-result.md` (two validator reports, `.claude-audit/validation/pass3-validation-1.md` for groups 01 to 07 and `pass3-validation-2.md` for groups 08 to 14).

- **Files spot-checked**: 56 findings (29 in groups 01 to 07, 27 in groups 08 to 14): every DELETE and MOVE, named CONSOLIDATE findings, and a spread of FLAG, KEEP and broken-reference claims.
- **Confirmed**: 52.
- **Discrepancies found**: 4 (7.1%), 0 critical. All four are incomplete "references to update" lists; the recommendation stands in each case.
- **Discrepancy details**:
  - `tests/unit/test_cli_install.py` (MOVE): the list missed `tests/skills/test_review_severity_rule.py:536`, `tests/ci_support/timings.json`, `src/superclaude/cli/install_skills.py:20` and documents. Added in M-3.
  - `tests/unit/test_cli_doctor.py` (MOVE): the list missed `tests/ci_support/timings.json` and documents. Added in M-4.
  - `tests/unit/test_install_ccsession.py` (MOVE): no reference was listed; 3 files name it. Added in M-5.
  - `src/superclaude/agents/deep-research.md` (CONSOLIDATE): the list missed the hash pin at `tests/agents/test_agent_frontmatter_policy.py:276` and `tests/unit/test_cli_install.py:60,356`. Added in C-13.
- **Validation status**: PASS (under 20% discrepancies, no critical failure).
- **Limit**: the validators are the same model with the same search tools and no shell. No test was run.

---

## Deduplication Notes

Findings reported by more than one group, listed once above:

- **Plugin freshness hook scripts**: groups 03 (CONSOLIDATE) and 08 (FLAG). Single finding C-7.
- **`plugins/superclaude/hooks/hooks.json`**: groups 03 and 08. Single finding F-11; the `auggie-flag-clear.sh` half feature is F-15.
- **`src/superclaude/cli/install_commands.py:150-157`**: groups 03 and 09. Single finding F-14.
- **`pyproject.toml` shipping `plugins/`**: groups 01 and 03. Single finding F-2(a).
- **`src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`**: groups 07 (CONSOLIDATE) and 13 (FLAG). Single finding C-12.
- **`src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`**: groups 07 and 13. Single finding F-38.
- **`src/superclaude/rules/core/anti_sycophancy.md`**: groups 09 and 14. Single finding F-44.
- **`src/superclaude/commands/spec-panel-stoprule.md` against `spec-panel.md`**: groups 13 and 14. Single finding F-73. Group 13 estimates 90%, group 14 estimates 95%; both are reading estimates.
- **`src/superclaude/cli/install_hooks.py` `validate_session_id`**: groups 08 and 09. Single finding F-43.
- **Root `skills/` fallback in `src/superclaude/cli/install_skill.py`**: groups 04 and 09. Single finding F-19.
- **Three retired agents in root `agents/`**: groups 04 and 09. Single finding F-21.
- **`skills/confidence-check/confidence.ts`**: groups 03 and 04. Findings C-8 (plugin copy) and F-20 (root copy).
- **Temp-file-then-rename writer family**: groups 09, 10 and 11. Single finding F-49.
- **`src/superclaude/cli/pipeline/` and `tests/pipeline/`**: groups 10 and 12. Findings F-48 and F-65, to be decided together.
- **Checkout path in the spec-panel commands**: groups 03, 07 and 13. Single finding F-17.
- **`task-builder` references**: groups 07 and 14. Listed once under Broken References.
- **`c-e2e-run.sh` comparison**: groups 02 and 05 give the same computed figures; group 02 owns the verdict (KEEP as frozen records).
- **Missing `plugins/superclaude/manifest/`**: groups 01, 02, 03 and 04; already tracked in Pass 2.

Two figures differ between reports and are left as each report states them: group 03 counts 12 against 22 registered hook commands, group 08 counts 14 against 24 registrations (both agree 10 are missing); group 05 counts 38 `reuse:` lines where Pass 2 said 45.

---

## Quality Gate Status

| Gate | Status | Evidence |
|------|--------|---------|
| All batches complete | PASS | 14 of 14 group reports have status Complete |
| Required sections present | PASS | every report has a Duplication Matrix, an action list, Broken References, Remaining / Not Audited and a Summary line; profiles or directory-level assessments are present in all 14 |
| Mandatory profiles complete | PASS | 251 profiles; completion rate not computed by the reports. Groups 02, 03, 08 and 09 use one table row per file, group 03 states three shared fields once |
| Spot-check validation | PASS | 56 checked, 52 confirmed, 4 discrepancies (7.1%), 0 critical |
| Coverage threshold met | PASS for groups (14 of 14) | File-level percentage not computed. Groups 10, 11 and 12 state that they read fewer than the 10 to 15 files per folder the medium tier asks for; group 05 was one file short in one folder |

**Overall Pass Status**: PASS, with the sampling shortfall in groups 10, 11 and 12 recorded as a limit.

---

## Batch Reports Index

Counts are each report's own summary line.

| Group | Subject | Tier | Files | Profiled | DELETE | CONSOLIDATE | MOVE | FLAG | KEEP | Broken refs | Status | Report Path |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Root files and build | Deep | 21 | 13 | 1 | 0 | 0 | 3 | 9 | 5 | Complete | `.claude-audit/pass3/group-01.md` |
| 02 | Scripts | Deep | 47 | 31 | 1 | 0 | 1 | 8 | 21 | 0 | Complete | `.claude-audit/pass3/group-02.md` |
| 03 | Plugin copy against source | Deep | 149 | 34 | 0 | 32 | 0 | 9 | 101 | 9 (3 already tracked) | Complete | `.claude-audit/pass3/group-03.md` |
| 04 | Root `agents/`, `commands/`, `skills/` | Deep | 43 | 1 | 0 | 0 | 0 | 43 (42 carried from Pass 2) | 0 | 0 | Complete | `.claude-audit/pass3/group-04.md` |
| 05 | `docs/testing/` records | Medium | 135 | 4 | 0 | 0 | 0 | 4 | 7 (folders) | 2 | Complete | `.claude-audit/pass3/group-05.md` |
| 06 | Other documentation | Medium | 199 | 11 | 0 | 2 | 1 | 11 | 185 | 2 | Complete | `.claude-audit/pass3/group-06.md` |
| 07 | Templates and examples | Deep and Medium | 127 | 9 | 0 | 2 | 0 | 3 | 74 | 5 | Complete | `.claude-audit/pass3/group-07.md` |
| 08 | Hooks | Deep | 44 | 40 | 0 | 0 | 0 | 9 | 31 | 0 | Complete | `.claude-audit/pass3/group-08.md` |
| 09 | Installers, rules, static data | Deep | 96 | 79 | 0 | 0 | 0 | 8 | 71 | 0 | Complete | `.claude-audit/pass3/group-09.md` |
| 10 | Large command packages | Medium | 298 | 6 | 0 | 0 | 0 | 8 | 6 | 1 | Complete | `.claude-audit/pass3/group-10.md` |
| 11 | Smaller command packages | Medium | 164 | 4 | 0 | 0 | 0 | 9 | 14 (folders) | 0 | Complete | `.claude-audit/pass3/group-11.md` |
| 12 | Tests | Medium | about 1500 | 5 | 0 | 0 | 3 | 8 | 12 | 2 | Complete | `.claude-audit/pass3/group-12.md` |
| 13 | Skills | Medium | 392 | 7 | 0 | 0 | 0 | 5 | 37 (folders) | 0 | Complete | `.claude-audit/pass3/group-13.md` |
| 14 | Agents and commands | Medium | 108 | 7 | 0 | 1 | 0 | 7 | 99 | 4 | Complete | `.claude-audit/pass3/group-14.md` |
| **Total** | | | about 3,323 | 251 | 2 | 37 | 5 | 135 | 667 | 30 | | |

All 14 reports were written by the `audit-comparator` agent on 2026-12-25. Group definitions: `.claude-audit/batches/pass3-groups.md`. Measured inputs: `.claude-audit/pass3/inputs/exact-duplicates.md`, `mirror-plugins-vs-src.md`, `mirror-root-vs-src.md`, `docs-testing-cross-version.md`, `same-name-pairs.md`.

---

## Notes for Next Pass

- **Owner decisions that unlock the most findings**: (1) retire or regenerate `plugins/superclaude/` (F-10); (2) retire the root `agents/`, `commands/`, `skills/` (F-18); (3) a retention rule for `docs/testing/` (F-22, F-23); (4) whether the spec-panel stop-rule experiment has ended (F-73); (5) the fate of `src/superclaude/modes/` and `src/superclaude/mcp/` (F-47); (6) whether the removed roadmap and sprint runners will return (F-48, F-65).
- **Findings that change behaviour today and need no decision**: F-44 (a rule file with the wrong content, shipped to every user), F-56 (wrong program name for Orca), F-58 (worker list cut at 100 rows), the unsafe writers in F-49, F-42 (one machine's paths installed for everyone).
- **Only two files are plain deletions**: D-1 and D-2. Everything else in the plugin and root copies is pinned by tests, so removal is a planned change with test edits, not a file delete.
- **Before acting on any MOVE or CONSOLIDATE**, re-run the reference search: the spot-check found 4 of the checked reference lists incomplete, and `tests/ci_support/timings.json` keys on test paths.
- **Open hand-off between groups**: groups 13 and 14 each left the spec-panel pair to the other (F-73); groups 07 and 13 did not assess `src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md` and group 14 kept it.
- **Not verifiable without a shell**: git history for `src/superclaude/rules/core/anti_sycophancy.md`, whether stray `__pycache__` files are untracked (`src/superclaude/contracts/__pycache__/`, `src/superclaude/skills/sc-git-protocol/scripts/__pycache__/vcs_evidence.cpython-311.pyc`), and every "always skipped" or "cannot run" claim.
