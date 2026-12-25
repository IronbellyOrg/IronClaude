# Batch 08 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 08

Search conventions used below: "live tree" means `src/`, `tests/`, `scripts/`, `plugins/`, `docs/`, `.github/`, `Makefile`, `pyproject.toml` and root files. `.dev/` was not searched. No test was run (no shell); test behaviour is read from the test source.

## Profiles

### `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-test guide (16 steps) for the `/sc:cleanup-audit` and `/sc:swarm-wizard` commands, pinned to release tag v6.4.0. Steps 1-9 were run by its author; steps 10-16 are marked UNVERIFIED. |
| **Nature** | doc (version-pinned release record) |
| **References** | Grep `D13-cleanup-audit-swarm-wizard` in live tree: `docs/testing/v6.4.0/post-release-manifest.json:2970`, `docs/testing/v6.4.0/user/D10-swarm.md:5,67,626`, `docs/testing/v6.4.0/README.md:14` (as "D01 to D13"). The hits in `docs/testing/master-51f0c9a1/` name that folder's own older copy. Outside `docs/testing/`: 0. |
| **CI/CD usage** | None. Grep `testing/v6\.4\.[01]` over `.github/`, `Makefile`, `scripts/`, `src/`, `tests/`: 0 matches. |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D13-cleanup-audit-swarm-wizard.md` (own line 3) and `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md` (line 7). The guide format itself was dropped (`docs/testing/v6.4.0/README.md:5`); the current test rows for these commands are in `docs/testing/release/G11-code-quality-audit.md` and `G09-swarm.md` (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:15,13`). |
| **Risk notes** | Removing it leaves `post-release-manifest.json:2970` and three `D10-swarm.md` cross-references pointing at nothing. No runtime, CI or test impact. |
| **Recommendation** | KEEP - VERIFIED OK - a pinned record of the v6.4.0 release that its own manifest lists; it is accurate for the tag it names, not for today's tree. |
| **Verification notes** | Read all 494 lines. Checked 5 claims against today's tree (version 6.5.0, `pyproject.toml:7`): (1) no `cleanup-audit` command group: true, `src/superclaude/cli/main.py:570-631` registers none; (2) default excludes string: true, `repo-inventory.sh:20`; (3) `classify_domain` at lines 121-143: true, `repo-inventory.sh:121`; (4) rule id `imm4.target_too_small` at `preflight.py:117`: true; (5) "Twenty commands": no longer true at HEAD, `main.py:610,631` add `coordinator-standing` and `evidence`. All named source files exist. Tier C steps are unverified by the guide's own statement. |

### `docs/testing/v6.4.0/user/D14-review-cli.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-test guide (13 steps) for the `superclaude review` helper commands (panel, merge, ledger, fixcheck, safety-scan, manifest, telemetry), pinned to tag v6.4.0. |
| **Nature** | doc (version-pinned release record) |
| **References** | Grep `D14-review-cli`: `docs/testing/v6.4.0/post-release-manifest.json:2971`; `docs/testing/v6.4.0/README.md:14` ("D14 to D16 (new)"). Outside `docs/testing/v6.4.0/`: 0. |
| **CI/CD usage** | None (same grep as D13: 0 matches in `.github/`, `Makefile`, `scripts/`, `src/`, `tests/`). |
| **Superseded by / duplicates** | No earlier guide (own line 3). Current-format coverage: `docs/testing/release/G03-review-reflect.md` (`catalogue.md:7`, `cli:review`); the guide itself says the two share fixtures (line 245). |
| **Risk notes** | Removal breaks `post-release-manifest.json:2971`. No runtime, CI or test impact. |
| **Recommendation** | KEEP - VERIFIED OK - the only step-by-step record of the review helpers at v6.4.0, listed in that release's manifest. |
| **Verification notes** | Read all 610 lines. Claims checked against today's tree: (1) review cap 4: true, `ledger.py:64,149-151`; (2) `--cap` option on merge: true, `merge_cmd.py:65`; (3) "exactly nine commands": no longer true, `src/superclaude/cli/review/__init__.py:19-33` now loops 13 names and 11 `*_cmd.py` files exist (`decide_cmd.py`, `grader_eval_cmd.py` added); (4) tier file version `1.4.0`: now `1.6.0` (`review-tiers.default.json:3`); (5) `lint_cmd` and `estimate_cmd` absent: still true (glob: 0). |

### `docs/testing/v6.4.0/user/D15-spec-panel-stoprule.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-test guide (13 steps) for `/sc:spec-panel-stoprule` and its verdict script `stoprule.py`, pinned to tag v6.4.0. Steps 1-8 were run; the Claude-session steps 9-13 are UNVERIFIED. |
| **Nature** | doc (version-pinned release record) |
| **References** | Grep `D15-spec-panel-stoprule`: `docs/testing/v6.4.0/post-release-manifest.json:2972`; `README.md:14` of the same folder. Outside the folder: 0. |
| **CI/CD usage** | None (0 matches, same grep as D13). |
| **Superseded by / duplicates** | No earlier guide (line 3). Current-format coverage: `docs/testing/release/G05-ideation-panels.md` (`catalogue.md:9`). |
| **Risk notes** | Removal breaks `post-release-manifest.json:2972`. No runtime, CI or test impact. |
| **Recommendation** | KEEP - VERIFIED OK - pinned record listed in the v6.4.0 manifest; its checked claims still hold today. |
| **Verification notes** | Read all 416 lines. Claims checked: (1) `--cap` default 4: true, `stoprule.py:1951`; (2) skill folder holds `SKILL.md`, `refs/canaries.json`, `refs/rubric.md`, `scripts/stoprule.py`: true (glob); (3) `commands/spec-panel-stoprule.md` exists: true. Not checked: the rubric hash `dbc4926c7421` and the 14-subcommand list (would need to run the script). |

### `docs/testing/v6.4.0/user/D16-git-modular-ops.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-test guide (17 steps) for `/sc:git` and its read-only helper `vcs.py`, pinned to tag v6.4.0. Steps 1-8 were run; session steps 9-17 are UNVERIFIED. |
| **Nature** | doc (version-pinned release record) |
| **References** | Grep `D16-git-modular`: `docs/testing/v6.4.0/post-release-manifest.json:2973`; `README.md:14` of the same folder. Outside the folder: 0. |
| **CI/CD usage** | None (0 matches, same grep as D13). |
| **Superseded by / duplicates** | No earlier guide (line 3). Current-format coverage: `docs/testing/release/G06-pr-git-closeout.md` (`catalogue.md:10`, `cmd:git`). |
| **Risk notes** | Removal breaks `post-release-manifest.json:2973`. No runtime, CI or test impact. |
| **Recommendation** | KEEP - VERIFIED OK - pinned record listed in the v6.4.0 manifest. |
| **Verification notes** | Read all 389 lines. Claims checked: (1) `vcs_rules.py:36` holds `PROTECTED_BRANCHES = ("master", "main", "integration", "staging")`: true, exact line; (2) verbs `preflight`, `submodules`, `stage-plan`, `verify`, `check-message`: present at `vcs.py:670-743`; (3) "scripts lists `vcs.py vcs_plan.py vcs_rules.py vcs_submodules.py`": incomplete at HEAD, `vcs_evidence.py` now also exists. |

### `docs/testing/v6.4.1/c-e2e-run.sh`

| Field | Value |
|-------|-------|
| **What it does** | Bash script that ran the five install and upgrade scenarios for release v6.4.1 in throwaway home folders and printed GREEN or RED. It is the saved record of that run. |
| **Nature** | script (one-time artifact kept as a release record) |
| **References** | `docs/testing/v6.4.1/post-release-report.md:111,121`; `docs/testing/v6.4.1/post-release-manifest.json:2705,2733`. Its output `c-e2e-transcript.txt` is cited by live docs: `docs/getting-started/upgrading.md:42,124,241`. Grep `c-e2e-run` in `src/`, `tests/`, `scripts/`, `.github/`, `Makefile`: 0. |
| **CI/CD usage** | None. Nothing runs it; it needs tags v6.4.0, v6.1.0, v5.0.0 and a `.venv` (lines 20-21, 34-35). |
| **Superseded by / duplicates** | Successor for new runs: `docs/testing/release/e2e-install.sh` (its header, lines 2-4, says it is the parametrised copy and that the old script "stays as it is"); that one is tested by `tests/skills/test_release_testing_e2e_install.py:23`. Sibling copies: `docs/testing/{v5.0.0,v6.0.0,v6.4.0,master-51f0c9a1}/c-e2e-run.sh`. |
| **Risk notes** | Removing it leaves the committed transcripts without the script that produced them, and breaks 4 references in the v6.4.1 record. No runtime or CI impact. |
| **Recommendation** | KEEP - VERIFIED OK - it is the provenance of transcripts that `upgrading.md` cites; do not run or edit it. |
| **Verification notes** | Read all 287 lines. Confirmed the manifest's note that lines 259-260 were corrected after the run (`post-release-manifest.json:2733`), so both transcripts show an older line. Noted: `docs/testing/v6.4.1/` has no `README.md` or `audit.log`, unlike `v6.4.0/` (glob). The five sibling scripts are a Pass 3 duplication question. |

### `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt`

| Field | Value |
|-------|-------|
| **What it does** | Full output (4,420 lines) of the first v6.4.1 install run, which ended RED because another process wrote one cache file into the real home folder. |
| **Nature** | one-time artifact (generated log) |
| **References** | `docs/testing/v6.4.1/post-release-report.md:10,92,113,122`; `docs/testing/v6.4.1/post-release-manifest.json:2711,2721`. Grep `run1-red` elsewhere in the live tree: 0. |
| **CI/CD usage** | None (0 matches in `.github/`, `Makefile`, `scripts/`, `tests/`). |
| **Superseded by / duplicates** | Near-duplicate of `docs/testing/v6.4.1/c-e2e-transcript.txt` (4,415 lines, GREEN). The two differ in the throwaway folder name (line 1) and the ending: `REAL_HOME_CHANGED` at line 4412 and `RESULT: RED` at line 4420, against `REAL_HOME_UNCHANGED` and `RESULT: GREEN`. The report says only the last 15 lines matter (`post-release-report.md:113`). |
| **Risk notes** | Removing it breaks 6 references and the evidence for gap row 13 of the report. No runtime impact. |
| **Recommendation** | FLAG - STALE - a 4,420-line generated log whose only unique content is its last 15 lines. Action: the owner decides whether to replace it with those lines plus a sha256 and update the 6 references. The owner's recorded rule for such files (memory file `long-generated-records-stay-out-of-git.md`, 2026-12-23) reads: "no files longer than 1000 lines kept out but only log files ir evidence, not code or planning docs. just generated artifacts". Whether that rule reaches back to already-committed release records is the open point. |
| **Verification notes** | Read lines 1-30; grepped both transcripts for `RESULT:`, `REAL_HOME_`, `ROOT=`. Not done: a line-by-line diff of the two transcripts (no shell), so "near-duplicate" rests on the line counts, the matching headers and the report's own statement. |

### `package.json`

| Field | Value |
|-------|-------|
| **What it does** | npm manifest for a package named `@bifrost_inc/superclaude` version 4.1.7, described as a Node wrapper that installs the Python package through `bin/install.js`. |
| **Nature** | config |
| **References** | As this file: only `docs/testing/v6.4.0/post-release-report.md:34,124` and `docs/testing/v6.4.1/post-release-report.md:35,102`, both listing it as stale metadata awaiting an owner decision. Grep `package\.json|bifrost_inc|bin/install\.js|bin/update\.js` in `Makefile`, `pyproject.toml`, `*.sh`, `scripts/`, `.github/`, `src/superclaude/cli/`, `docs/getting-started/`: 0 hits for this file (other hits are Orca's or fixture `package.json` files). |
| **CI/CD usage** | None. `.github/workflows/test.yml:319-328` sets up Node only to install Claude Code globally. Not in the sdist include list (`pyproject.toml:85-92`). |
| **Superseded by / duplicates** | Replaced in practice by the Python install (`pipx install`, `pyproject.toml:65-67`). Project version is 6.5.0 (`pyproject.toml:7`) against 4.1.7 here. |
| **Risk notes** | Running `npm install` in the repo root triggers `postinstall: node ./bin/install.js` (line 6), which fails because the file does not exist. Tools that look for `package.json` (`src/superclaude/cli/audit/profiler.py:144`) will treat the repo as a Node project. Lines 18-27 point at the upstream organisation that the project's rules forbid interacting with. |
| **Recommendation** | FLAG - BROKEN REFS - lines 6, 7 and 12 name `bin/install.js`, `bin/update.js` and `bin/`, none of which exist (glob `bin/**`: 0 files). Action: delete it, or the owner states a reason to keep an npm wrapper. It is not marked DELETE here only because two release reports record it as an open owner decision. |
| **Verification notes** | Read all 52 lines. Glob `{bin/**,package-lock.json,.npmignore}`: 0. Checked Makefile, CI workflow, pyproject build lists, installer code. Dynamic use ruled out: no import, no entry point, no glob loader; npm reads it only when someone runs npm in the root. |

### `plugins/superclaude/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty file (0 bytes) marking the plugin copy folder as a Python package. |
| **Nature** | source code (package marker) |
| **References** | `tests/unit/test_cli_install.py:348-351` lists it as a required member (checked at 859-865). `docs/testing/release/plugin-drift.md:16` lists it as differing from `src/superclaude/__init__.py`, and `tests/skills/test_release_testing_baselines.py:116-122` fails if a listed file is gone. Grep `from plugins|import plugins|plugins\.superclaude` in `src/`, `tests/`, `scripts/`: 0 importers. |
| **CI/CD usage** | Shipped in the wheel by `pyproject.toml:77,82` (`plugins` copied to `superclaude/_plugins`). The two tests above run in the normal pytest suite. |
| **Superseded by / duplicates** | No superseding file. Its "twin" `src/superclaude/__init__.py` is the real package file. |
| **Risk notes** | Deleting it fails two tests until their baselines are edited. No runtime effect: nothing imports the plugin folder. |
| **Recommendation** | KEEP - VERIFIED OK - inert, but pinned by two tests. |
| **Verification notes** | Read (empty). Checked importers, the wheel build lists, both baseline tests. Grep `_plugins` in `src/**/*.py` found no reader of the wheel copy. |

### `plugins/superclaude/agents/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty package marker in the plugin copy's agents folder. |
| **Nature** | source code (package marker) |
| **References** | `tests/unit/test_cli_install.py:355` (required member). No importer (same grep as above: 0). Not on the drift list. |
| **CI/CD usage** | Shipped by `pyproject.toml:77,82`; checked by the test above. The plugin build would copy it with `agents/` (`scripts/build_superclaude_plugin.py:76`), but that build is broken (see "Broken References"). |
| **Superseded by / duplicates** | Mirrors `src/superclaude/agents/__init__.py`. No superseding file. |
| **Risk notes** | Deleting it fails `test_plugins_duplicate_resource_class_present[agents]`. `tests/agents/test_agent_frontmatter_policy.py:84-85` globs `*.md` only, so it is unaffected. |
| **Recommendation** | KEEP - VERIFIED OK - inert, pinned by a test. |
| **Verification notes** | Read (empty). Checked importers, test baseline, drift list. |

### `plugins/superclaude/agents/deep-research.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the short "deep-research" agent definition (35 lines): plan, search, validate, report with sources. |
| **Nature** | doc (agent definition) |
| **References** | `plugins/superclaude/commands/agent.md:36,60` (`@deep-research`); `plugins/superclaude/skills/sc-recommend/SKILL.md:272`; `tests/unit/test_cli_install.py:356`; `docs/testing/release/plugin-drift.md:19`; parametrised by `tests/agents/test_agent_frontmatter_policy.py:18,106-108`. |
| **CI/CD usage** | Shipped in the wheel (`pyproject.toml:77,82`); covered by the tests above. |
| **Superseded by / duplicates** | Stale against its twin `src/superclaude/agents/deep-research.md` (35 lines here, 92 there). Overlaps `deep-research-agent.md` (same heading and job); both names are in use (`commands/agent.md:36` and `commands/research.md:7`). |
| **Risk notes** | Deleting it fails three tests and leaves `commands/agent.md:36` naming an agent the plugin does not have. |
| **Recommendation** | FLAG - STALE - known, test-recorded drift from the source agent. Action: on the next plugin refresh copy the source file and remove line 19 from `plugin-drift.md`; whether `deep-research` and `deep-research-agent` merge must be decided in `src/` first (Pass 3). |
| **Verification notes** | Read all 35 lines. Line counts of both copies taken by grep count. Did not diff content line by line. Line 16 names a "Sequential" tool that the install registry does not offer (`src/superclaude/cli/install_mcp.py:43-107`). |

### `plugins/superclaude/commands/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty package marker in the plugin copy's commands folder. |
| **Nature** | source code (package marker) |
| **References** | `tests/unit/test_cli_install.py:365`. The folder (not this file) is a fallback command source at `src/superclaude/cli/install_commands.py:154`, used only when the package's own `commands/` folder is missing (lines 146-148). No importer. |
| **CI/CD usage** | Shipped by `pyproject.toml:77,82`; checked by the test above. |
| **Superseded by / duplicates** | Mirrors `src/superclaude/commands/__init__.py`. No superseding file. |
| **Risk notes** | Deleting it fails `test_plugins_duplicate_resource_class_present[commands]`. |
| **Recommendation** | KEEP - VERIFIED OK - inert, pinned by a test. |
| **Verification notes** | Read (empty). Read `install_commands.py:130-160` to confirm the fallback lists `*.md` from the folder and does not need the marker. |

### `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of usage examples for the business-panel command (293 lines). |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:373`; `docs/testing/release/plugin-drift.md:43`; folder scanned as text by `tests/skills/test_issue_worker_agents.py:795`; listed in `docs/developer-guide/plugin-mirror.md:26`. Grep `BUSINESS_` in `plugins/superclaude/{commands,agents,skills,modes,rules}`: 0, so no plugin primitive points at it. |
| **CI/CD usage** | Shipped in the wheel only. The plugin build skips `core/` (`scripts/build_superclaude_plugin.py:76`). The installer reads `src/superclaude/core/`, not this copy (`install_core.py:15-33`). |
| **Superseded by / duplicates** | Stale against `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` (293 lines here, 210 there). |
| **Risk notes** | Deleting it fails two tests until baselines are edited. No user ever receives this copy through a documented path. |
| **Recommendation** | FLAG - STALE - a drifted copy that no installer, build or primitive reads. Action: owner decides whether `plugins/superclaude/core/` is retired or refreshed; retiring needs edits to `test_cli_install.py:371-376` and `plugin-drift.md:43-45`. |
| **Verification notes** | Checked build folder list, installer source, plugin-internal references, both baseline tests. Read the heading only (line 1), not the full body; content not diffed against the twin. |

### `plugins/superclaude/core/BUSINESS_SYMBOLS.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the symbol table used in business-panel output (226 lines). |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:373`; `docs/testing/release/plugin-drift.md:44`; `tests/skills/test_issue_worker_agents.py:795` (folder scan); `plugin-mirror.md:26`. No plugin primitive names it (grep above: 0). |
| **CI/CD usage** | Wheel only; build skips `core/` (`build_superclaude_plugin.py:76`). |
| **Superseded by / duplicates** | Stale against `src/superclaude/core/BUSINESS_SYMBOLS.md` (226 lines here, 225 there; listed as differing). |
| **Risk notes** | Same as the file above. |
| **Recommendation** | FLAG - STALE - same finding and action as `BUSINESS_PANEL_EXAMPLES.md`. |
| **Verification notes** | Same checks as the file above; heading read, body not diffed. |

### `plugins/superclaude/core/PRINCIPLES.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the engineering principles file (68 lines). |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:373`; `tests/skills/test_issue_worker_agents.py:795` (folder scan); `plugin-mirror.md:26`. |
| **CI/CD usage** | Wheel only; build skips `core/`. |
| **Superseded by / duplicates** | Duplicate of `src/superclaude/core/PRINCIPLES.md`: same line count (68) and absent from the drift list, which `test_release_testing_baselines.py:55-61` would fail on if the bytes differed. |
| **Risk notes** | Deleting it fails `test_plugins_duplicate_resource_class_present[core]`. |
| **Recommendation** | KEEP - VERIFIED OK - in step with the source and pinned by a test; it shares the "no reader" question of the whole `core/` folder. |
| **Verification notes** | Line counts compared; drift list read; byte equality inferred from the baseline test, not measured by me. |

### `plugins/superclaude/core/RESEARCH_CONFIG.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the deep-research settings file (441 lines), an older and much longer version than the source. |
| **Nature** | doc (config written as prose and YAML) |
| **References** | `plugins/superclaude/commands/research.md:93,97` (prose: "see RESEARCH_CONFIG.md Depth Profiles"); `tests/unit/test_cli_install.py:374`; `docs/testing/release/plugin-drift.md:45`. |
| **CI/CD usage** | Wheel only; build skips `core/`. Tests of the real file target `src/` (`tests/core/test_research_config.py:13`, `tests/commands/test_research_command.py:13`). |
| **Superseded by / duplicates** | Stale against `src/superclaude/core/RESEARCH_CONFIG.md` (441 lines here, 141 there). |
| **Risk notes** | The plugin's own research command points at a "Depth Profiles" section that this copy does not contain (grep `Depth Profiles` in this file: 0). A plugin-only reader would not find it. |
| **Recommendation** | FLAG - STALE - drifted copy that also fails its one in-plugin reference. Action: same owner decision as the other `core/` files; if kept, copy the source file and shrink the drift list. |
| **Verification notes** | Read lines 1-80; grepped for `Depth Profiles`, `Discovery Routing`, `tavily-mcp@` (all 0 here, present in the source per `src/superclaude/core/RESEARCH_CONFIG.md:61-63`). |

### `plugins/superclaude/core/RULES.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the behaviour rules file (245 lines). |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:374`; `tests/skills/test_issue_worker_agents.py:795` (folder scan); `plugin-mirror.md:26`. |
| **CI/CD usage** | Wheel only; build skips `core/`. |
| **Superseded by / duplicates** | Duplicate of `src/superclaude/core/RULES.md` (245 lines each; not on the drift list). |
| **Risk notes** | Deleting it fails `test_plugins_duplicate_resource_class_present[core]`. |
| **Recommendation** | KEEP - VERIFIED OK - in step with the source and pinned by a test. |
| **Verification notes** | Line counts compared; drift list read; byte equality inferred from the baseline test. |

### `plugins/superclaude/core/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty package marker in the plugin copy's core folder. |
| **Nature** | source code (package marker) |
| **References** | `tests/unit/test_cli_install.py:374`. No importer (grep: 0). |
| **CI/CD usage** | Shipped by `pyproject.toml:77,82`; checked by the test above. |
| **Superseded by / duplicates** | Mirrors `src/superclaude/core/__init__.py`. |
| **Risk notes** | Deleting it fails one test. |
| **Recommendation** | KEEP - VERIFIED OK - inert, pinned by a test. |
| **Verification notes** | Read (empty). Checked importers and test baseline. |

### `plugins/superclaude/examples/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty package marker in the plugin copy's examples folder. |
| **Nature** | source code (package marker) |
| **References** | `tests/unit/test_cli_install.py:379`. No importer (grep: 0). |
| **CI/CD usage** | Shipped by `pyproject.toml:77,82`; checked by the test above. Build skips `examples/`. |
| **Superseded by / duplicates** | Mirrors `src/superclaude/examples/__init__.py`. |
| **Risk notes** | Deleting it fails `test_plugins_duplicate_resource_class_present[examples]`. |
| **Recommendation** | KEEP - VERIFIED OK - inert, pinned by a test. |
| **Verification notes** | Read (empty). Checked importers and test baseline. |

### `plugins/superclaude/examples/deep_research_workflows.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of worked examples for the `/sc:research` command (535 lines). |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:379`; `docs/testing/release/plugin-drift.md:46`. Grep `deep_research_workflows` in `plugins/`: 0 referrers. |
| **CI/CD usage** | Wheel only; build skips `examples/` (`build_superclaude_plugin.py:76`). |
| **Superseded by / duplicates** | Stale against `src/superclaude/examples/deep_research_workflows.md` (535 lines here, 594 there). |
| **Risk notes** | Deleting it fails two tests until baselines are edited. |
| **Recommendation** | FLAG - STALE - drifted copy with no reader. Action: owner decides retire or refresh together with `core/` and `mcp/`. |
| **Verification notes** | Read lines 1-60. Grepped plugin tree for the file name. The source version's closing note about `RESEARCH_CONFIG.md` and `MCP_Tavily.md` (`src/.../deep_research_workflows.md:472-474`) is absent here (grep `Depth Profiles`: 0). |

### `plugins/superclaude/hooks/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Empty package marker in the plugin copy's hooks folder, beside `hooks.json`. |
| **Nature** | source code (package marker) |
| **References** | `tests/unit/test_cli_install.py:384`. No importer (grep: 0). |
| **CI/CD usage** | Shipped by `pyproject.toml:77,82`; checked by the test above. |
| **Superseded by / duplicates** | Mirrors `src/superclaude/hooks/__init__.py`. |
| **Risk notes** | Deleting it fails `test_plugins_duplicate_resource_class_present[hooks]`. |
| **Recommendation** | KEEP - VERIFIED OK - inert, pinned by a test. |
| **Verification notes** | Read (empty). Checked importers and test baseline. |

### `plugins/superclaude/hooks/scripts/freshness-file-changed.sh`

| Field | Value |
|-------|-------|
| **What it does** | Hook script that would log outside changes to files a session has read. Its own header (lines 6-14) says it is not registered and is kept for a later redesign. |
| **Nature** | script |
| **References** | `tests/unit/test_cli_install.py:385`; `docs/testing/release/plugin-drift.md:48`. Not registered: `plugins/superclaude/hooks/hooks.json` has no `FileChanged` entry and no line naming this script (read all 155 lines). The source copy is kept on purpose (`src/superclaude/cli/install_hooks.py:35-47`). |
| **CI/CD usage** | Wheel only. The plugin build would copy it with `hooks/`, but the build is broken. |
| **Superseded by / duplicates** | Stale against `src/superclaude/hooks/scripts/freshness-file-changed.sh` (55 lines here, 58 there). |
| **Risk notes** | Deleting it fails two tests and changes the `hook_scripts=15` count that `plugin-drift.md:78` pins. It never runs. |
| **Recommendation** | FLAG - STALE - an unregistered script whose plugin copy has also drifted from the source. Action: keep until the owner rules on the source script's "v1.5" plan; if the source is retired, retire both and update `test_cli_install.py:385`, `plugin-drift.md:48,78`. |
| **Verification notes** | Read all 55 lines and the whole plugin `hooks.json`. Checked the installer comment and both baselines. |

### `plugins/superclaude/mcp/MCP_Context7.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the short note on when to use the Context7 documentation server (34 lines). |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:393`; `docs/testing/release/plugin-drift.md:54`. Grep `mcp/MCP_` in plugin commands, agents, skills, modes, rules: 0. |
| **CI/CD usage** | Wheel only; build skips `mcp/` (`build_superclaude_plugin.py:76`). |
| **Superseded by / duplicates** | Stale against `src/superclaude/mcp/MCP_Context7.md` (34 lines here, 33 there; listed as differing). |
| **Risk notes** | Deleting it fails two tests until baselines are edited. |
| **Recommendation** | FLAG - STALE - drifted copy with no reader. Lines 23-24 recommend "Sequential" and "Magic" servers that the install registry does not offer (`install_mcp.py:43-107` lists context7, playwright, morphllm-fast-apply, tavily, auggie, codegraph, litellm). Action: owner decides retire or refresh `plugins/superclaude/mcp/`. |
| **Verification notes** | Read all 34 lines. Checked the registry, plugin-internal references, both baselines. Twin not diffed line by line. |

### `plugins/superclaude/mcp/MCP_Morphllm.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the note on when to use the Morphllm bulk-edit server (32 lines). |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:393`; `docs/testing/release/plugin-drift.md:55`. No plugin referrer (grep: 0). |
| **CI/CD usage** | Wheel only; build skips `mcp/`. |
| **Superseded by / duplicates** | Stale against `src/superclaude/mcp/MCP_Morphllm.md` (32 lines here, 27 there). |
| **Risk notes** | Deleting it fails two tests until baselines are edited. |
| **Recommendation** | FLAG - STALE - drifted copy with no reader; line 22 names a "Sequential" server not in the registry. Same action as `MCP_Context7.md`. |
| **Verification notes** | Read all 32 lines. Registry has `morphllm-fast-apply` (`install_mcp.py:57`), so the server itself exists. |

### `plugins/superclaude/mcp/MCP_Playwright.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the note on when to use the Playwright browser server (36 lines). |
| **Nature** | doc |
| **References** | `tests/docs/test_chrome_devtools_mcp_removed.py:16` (the test fails if this file is missing); `tests/unit/test_cli_install.py:393`; `docs/testing/release/plugin-drift.md:56`. |
| **CI/CD usage** | Wheel only; build skips `mcp/`. Three tests in the normal suite touch it. |
| **Superseded by / duplicates** | Stale against `src/superclaude/mcp/MCP_Playwright.md` (36 lines here, 35 there). |
| **Risk notes** | Deleting it fails three tests, one of which exists specifically to keep it. |
| **Recommendation** | FLAG - STALE - drifted copy; lines 24-25 name "Sequential" and "Magic" servers not in the registry. Retiring it needs an edit to `test_chrome_devtools_mcp_removed.py:13-18` as well as the two baselines. |
| **Verification notes** | Read all 36 lines and the whole chrome-devtools test (Pass 1 had not read its body: it only asserts the file exists). |

### `plugins/superclaude/mcp/MCP_Tavily.md`

| Field | Value |
|-------|-------|
| **What it does** | Plugin copy of the Tavily web-search server note (313 lines), an older version than the source. |
| **Nature** | doc |
| **References** | `tests/unit/test_cli_install.py:393`; `docs/testing/release/plugin-drift.md:57`. No plugin referrer by path (grep: 0). |
| **CI/CD usage** | Wheel only; build skips `mcp/`. The alignment test targets the source copy (`tests/docs/test_tavily_doc_alignment.py:114`). |
| **Superseded by / duplicates** | Stale against `src/superclaude/mcp/MCP_Tavily.md` (313 lines here, 362 there). |
| **Risk notes** | Deleting it fails two tests until baselines are edited. |
| **Recommendation** | FLAG - STALE - drifted copy with no reader; it lacks the pinned version and depth-profile text the source carries (grep `tavily-mcp@` and `Depth Profiles` here: 0; present at `src/superclaude/core/RESEARCH_CONFIG.md:61` and `src/superclaude/mcp/MCP_Tavily.md:78`). Same action as the other `mcp/` files. |
| **Verification notes** | Read lines 1-80. Grepped for the version pin and section names. Lines 81-313 not read. |

## Broken References Found
- [ ] `package.json:6` -> `bin/install.js` - the `postinstall` script; `bin/` holds no files
- [ ] `package.json:7` -> `bin/update.js` - the `update` script; same missing folder (also named by `files` at line 12)
- [ ] `plugins/superclaude/commands/research.md:93` -> section "Depth Profiles" of `plugins/superclaude/core/RESEARCH_CONFIG.md` - the plugin copy has no such section
- [ ] `scripts/build_superclaude_plugin.py:18,22` -> `plugins/superclaude/manifest/metadata.json` - the folder does not exist (glob: 0), so `make build-plugin` cannot work; `Makefile:607-608` and `docs/developer-guide/plugin-mirror.md:13` already say so. Context for every plugin file above: the only build that would ship the plugin copy is broken.

## Remaining / Not Audited
- (none)

Limits that apply to the whole batch: no test or script was run; byte equality of plugin files with their source twins is taken from the baseline test's logic and the drift list, not measured; `.dev/` was not searched.

## Summary
- KEEP: 13 | MOVE: 0 | DELETE: 0 | FLAG: 12 | Broken references: 4
