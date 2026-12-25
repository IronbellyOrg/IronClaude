# Batch 13 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 13

All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`. Greps were run on the live tree (`src/`, `tests/`, `scripts/`, `plugins/`, `docs/`, root files); `.dev/` was not searched.

## Profiles

### `src/superclaude/cli/review/decide/pipeline/sensitivity.py`

| Field | Value |
|-------|-------|
| **What it does** | Helpers for the "sensitivity" stage of the Decide pipeline (what would change each pick). It builds the brief for the judge seat (`sensitivity_brief`) and validates the judge's reply (`validate_sensitivity`). |
| **Nature** | source code |
| **References** | Grep `sensitivity` in `src/`: the only importer-style hits are comments (`pipeline/claims.py:55`) and the stage name as a string (`pipeline/run.py:51`). Grep `sensitivity_brief\|validate_sensitivity\|pipeline import .*debate` in `src,scripts,docs,plugins`: 0 callers outside the file. The only importer is `tests/skills/test_decide_debate.py:11` (used at lines 260, 346, 424-451). |
| **CI/CD usage** | None directly. It runs only through pytest (`tests/skills/test_decide_debate.py`). No row in the Decide command table (`src/superclaude/cli/review/decide/commands.py:119-204`, read in full: 14 commands, none for sensitivity). |
| **Superseded by / duplicates** | No superseding file found. Its sibling `pipeline/debate.py` is imported by production modules (`pipeline/cards.py:22`, `pipeline/claims.py:32`); this file is not. |
| **Risk notes** | Removing it breaks `tests/skills/test_decide_debate.py` and nothing at runtime. Keeping it as is means the sensitivity reply is never checked by code in a real run: `src/superclaude/skills/sc-decide-protocol/refs/stages.md:14` gives that stage's gate as "the reply format of `refs/roles/judge.md`", which is a prose format and not a command. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — the module is imported only by its own test and no production path (CLI command, skill script, hook) reaches it. A developer should either add a `superclaude review decide` command that calls `validate_sensitivity`, or record that the stage is prompt-only by design. What settles it: the Decide spec section 8 and the owner of the Decide pipeline. |
| **Verification notes** | Read the whole file (98 lines). Read `decide/commands.py:100-213`. Read `refs/stages.md` in full. Grepped `sensitivity` in `src/` and `tests/`. Confirmed `refs/roles/judge.md:31` has the "## Sensitivity" section the brief builder reads. |

### `src/superclaude/cli/review/grader_eval/freeze.py`

| Field | Value |
|-------|-------|
| **What it does** | Hashes the gated inputs of a grader-evaluation study (cases, scorers, arms), stores a freeze file, and verifies later runs against it. It also records the environment (git commit, Python version, lock file). |
| **Nature** | source code |
| **References** | `src/superclaude/cli/review/grader_eval/runner.py:39`, `src/superclaude/cli/review/grader_eval/scorecard.py:18`, `src/superclaude/cli/review/grader_eval_cmd.py:18` and `:41` (builds `Layout`). Tests: `tests/review/test_grader_evaluation.py:315, 533, 543, 645, 1273`. |
| **CI/CD usage** | Reached through the `superclaude` CLI (`grader_eval_cmd.py`) and pytest. The file defines `verify_ci` (line 257); I did not check which workflow calls it. |
| **Superseded by / duplicates** | No superseding file found. `tests/review/grader_eval/record-grader-eval-1438-1/freeze.py.txt` is a stored text record of an older copy, not a live module. |
| **Risk notes** | Removing it breaks the grader-evaluation CLI and its tests. |
| **Recommendation** | KEEP — VERIFIED OK — the `head` callable is a test seam with a working default, not an unwired declaration. |
| **Verification notes** | Read lines 70-199. Grepped `\bhead\b` in the `grader_eval` folder and `Layout\(` in `tests/review`. Confirmed the default branch runs `git rev-parse HEAD` (lines 171-181). |
| **Wiring path** | Declaration: `Layout.head: Callable[[], str] \| None = None` [`freeze.py:87`] → Registration: production MISSING by design (`grader_eval_cmd.py:41` builds `Layout(repo=repo)` or `Layout()` with no `head`); tests supply it [`tests/review/test_grader_evaluation.py:543`, `:645`] → Invocation: `layout.head()` [`freeze.py:169-170`], else the git fallback [`freeze.py:173-181`]. |

### `src/superclaude/cli/review/manifest.py`

| Field | Value |
|-------|-------|
| **What it does** | Holds the run manifest of a review panel run (its states and stages) and publishes the three result files atomically before marking the run published. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/review/manifest_cmd.py:16` (import) and `:260` (`mf.publish_files`). Tests: `tests/review/test_review_manifest.py:14`, `tests/cli/reflect/test_panel_engine.py:16`, `tests/cli/reflect/test_shadow_exit_script.py:15`, `tests/cli/reflect/test_panel_contract_lint.py:433`. |
| **CI/CD usage** | Reached through the `superclaude review` CLI (`manifest_cmd.py`) and pytest. No direct workflow or Makefile reference was searched for. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks the manifest CLI and four test files. |
| **Recommendation** | KEEP — VERIFIED OK — the `commit` parameter is a test seam (used to simulate a crash) with a real default. |
| **Verification notes** | Read lines 495-559. Grepped `publish_files\(\|commit_published\|commit=` in `src/superclaude/cli/review`, `src/superclaude/cli/reflect` and their tests. |
| **Wiring path** | Declaration: `publish_files(..., commit: Callable[[Path, dict[str, str]], None] \| None = None)` [`manifest.py:518`] → Registration: production MISSING by design (`manifest_cmd.py:260` passes no `commit`); test supplies it [`tests/review/test_review_manifest.py:608`] → Invocation: `(commit or commit_published)(manifest_path, hashes)` [`manifest.py:554`], default defined at [`manifest.py:558`]. |

### `src/superclaude/cli/swarm/dispatch.py`

| Field | Value |
|-------|-------|
| **What it does** | Sends one prompt to N model workers in parallel (the first wave of a swarm run) and returns their results in slot order. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/reflect/ensemble.py:43` (per the Pass 1 note) and `:345`; `src/superclaude/cli/reflect/fallback.py:393`; `src/superclaude/cli/swarm/commands.py:2012, 2037, 2865`. Tests: `tests/swarm/test_dispatch.py:40`, `tests/swarm/test_commands_run.py:316-353`. |
| **CI/CD usage** | Reached through the `superclaude swarm` and reflect CLI paths and pytest. No direct workflow reference searched. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks swarm runs and the reflect ensemble. |
| **Recommendation** | KEEP — VERIFIED OK — the per-slot transport factory is supplied by three production call sites and invoked. |
| **Verification notes** | Read lines 404-463. Grepped `transport_for_slot` in `src`, `tests`, `scripts` (40 hits shown, limit reached). Confirmed the import of `superclaude.execution.parallel` at `dispatch.py:116`. |
| **Wiring path** | Declaration: `transport_for_slot: Optional[Callable[[int], Transport]] = None` [`dispatch.py:338`] → Registration: `commands.py:2012`, `commands.py:2037`, `commands.py:2865`, `reflect/ensemble.py:345`, `reflect/fallback.py:393` → Invocation: `transport_for_slot(slot_index)` [`dispatch.py:454`]. |

### `src/superclaude/cli/swarm/lenses/_validate.py`

| Field | Value |
|-------|-------|
| **What it does** | Checks each swarm lens entry (a named review angle): its files exist, its recipe is registered, its normalizer strategy is known. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/swarm/commands.py:48-51` (imports `validate_all`), called at `commands.py:437` inside `_run_validate_lenses`, which runs at `commands.py:489`. Tests: `tests/swarm/test_lens_validator.py:38-39, 129-131, 147-148`. |
| **CI/CD usage** | Reached through the swarm CLI lens-validation command and pytest. No direct workflow reference searched. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks the swarm lens validation command and its test. |
| **Recommendation** | KEEP — VERIFIED OK — the three checker parameters are test seams with defaults that production uses. |
| **Verification notes** | Grepped `recipe_checker\|file_resolver\|strategy_checker` in `src`, `tests`, `scripts`. Grepped `validate_all\(` in `src/superclaude`. Read `commands.py:44-55`. |
| **Wiring path** | Declaration: `recipe_checker`, `file_resolver`, `strategy_checker` `= None` [`_validate.py:542-544` and `:625-627`] → Registration: production MISSING by design (`commands.py:437` calls `validate_all(registry)` with no checkers; defaults assigned at `_validate.py:596-601` and `:675-680`); tests supply stubs [`tests/swarm/test_lens_validator.py:129-131`] → Invocation: `file_resolver(path)` [`_validate.py:342`], `recipe_checker(recipe_name)` [`:379`], `strategy_checker(strategy)` [`:519`]. |

### `src/superclaude/cli/swarm/preflight.py`

| Field | Value |
|-------|-------|
| **What it does** | The check that runs before a swarm job starts: it validates the job spec, loads the target file, and writes the run manifest. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/swarm/dispatch.py:114` (per the Pass 1 note); `src/superclaude/cli/swarm/commands.py:1875` (calls `run_preflight`). Tests: `tests/swarm/test_caller_metadata.py:292`, `tests/swarm/test_custom_prompt_dir.py:451`, `tests/swarm/test_imm4_empty_target.py:193`, and others. |
| **CI/CD usage** | Reached through the swarm CLI and pytest. No direct workflow reference searched. |
| **Superseded by / duplicates** | No superseding file found. `src/superclaude/cli/review/decide/pipeline/preflight.py` has a function of the same name for a different pipeline; it is not a duplicate. |
| **Risk notes** | Removing it breaks every swarm run. |
| **Recommendation** | KEEP — VERIFIED OK — `target_loader` is a test seam with a file-reading default. |
| **Verification notes** | Read lines 1558-1571 and 1764-1777. Read `commands.py:1872-1885`. Grepped `target_loader` in `src`, `tests`, `scripts`. |
| **Wiring path** | Declaration: `target_loader: Optional[Callable[[str], bytes]] = None` [`preflight.py:1641`] → Registration: production MISSING by design (`commands.py:1875-1879` passes no loader; default `_default_target_loader` at `preflight.py:1561`, chosen at `:1770`); tests supply it [`tests/swarm/test_caller_metadata.py:292`] → Invocation: `loader(job.target.path)` [`preflight.py:1774`]. |

### `src/superclaude/cli/swarm/recipes/__init__.py`

| Field | Value |
|-------|-------|
| **What it does** | Defines the recipe interface (a recipe turns a worker's raw reply into a normal form) and the registry of the six built-in recipes. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/swarm/normalize.py:83-84` (imports `REGISTRY`) and `:247-252` (lookup). `src/superclaude/cli/swarm/lenses/_validate.py:230, 280` (reads it with `getattr`). |
| **CI/CD usage** | Reached through swarm runs and pytest. No direct workflow reference searched. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks swarm normalization and lens validation. |
| **Recommendation** | KEEP — VERIFIED OK — every registry entry maps to a class imported at module load, and the registry is read by two production modules. |
| **Verification notes** | Read lines 148-231. Globbed `src/superclaude/cli/swarm/recipes/*.py`: `bare_review_v1.py`, `custom.py`, `findings_table_v1.py`, `hypothesis_table_v1.py`, `passthrough.py`, `verdict_only_v1.py` all exist. Grepped `\bREGISTRY\b` in `src/superclaude/cli/swarm`. |
| **Wiring path** | Declaration: `REGISTRY: dict[str, Optional[Recipe]]` [`recipes/__init__.py:183`] → Registration: `bare-review-v1` → `BareReviewV1` [`:184`, import `:159`]; `findings_table_v1` → `FindingsTableV1` [`:185`, import `:168-170`]; `hypothesis_table_v1` → `HypothesisTableV1` [`:186`, import `:173-175`]; `verdict_only_v1` → `VerdictOnlyV1` [`:187`, import `:181`]; `passthrough` → `Passthrough` [`:188`, import `:178`]; `custom` → `CustomPyDispatcher` [`:189`, import `:160-164`] → Invocation: `REGISTRY[name]` [`normalize.py:252`] and `getattr(recipes, "REGISTRY", None)` [`_validate.py:230`, `:280`]. |

### `src/superclaude/cli/swarm/reduce.py`

| Field | Value |
|-------|-------|
| **What it does** | The last wave of a swarm run: it decides the run status from how many workers succeeded and, in one mode, merges the worker outputs into one file. |
| **Nature** | source code |
| **References** | `src/superclaude/cli/reflect/ensemble.py:58` (import) and `:404` (call); `src/superclaude/cli/swarm/commands.py:2161, 2246, 2644, 3003` (`reduce_wave3`), `:2280, 3026` (`emit_done_sentinel`). Tests: `tests/swarm/test_reduce.py`, `tests/swarm/test_amalgamation_modes.py`, `tests/swarm/test_resume_regenerates_merge.py`. |
| **CI/CD usage** | Reached through swarm and reflect CLI paths and pytest. No direct workflow reference searched. |
| **Superseded by / duplicates** | No superseding file found. Line 309 keeps an alias `_select_mode = select_mode` "for callers that imported the underscore-prefixed name"; grep `_select_mode` in `src/superclaude` finds no such caller (only the definition). I did not grep `tests/` for it. |
| **Risk notes** | Removing it breaks swarm runs and the reflect ensemble. |
| **Recommendation** | KEEP — VERIFIED OK — the mode table and the merge parameter are both wired; the merge parameter is a test seam with a real default. |
| **Verification notes** | Read lines 200-335 and 650-671. Grepped `_MODE_DISPATCH\|merge_callable` in `src` and `tests` (in `src` the only file is `reduce.py`). Grepped `reduce_wave3\(` in `src/superclaude`. |
| **Wiring path** | Registry: Declaration `_MODE_DISPATCH` [`reduce.py:268`] → Registration: `raw` → `_reducer_raw` [`:269`, def `:223`]; `normalize` → `_reducer_normalize` [`:270`, def `:235`]; `normalize+merge` → `_reducer_normalize_merge` [`:271`, def `:247`] → Invocation: `_MODE_DISPATCH[mode]` [`:303`] via `select_mode(mode)` [`:663-664`]. Callable: Declaration `merge_callable: Optional[MergeCallable] = None` [`reduce.py:555`] → Registration: production MISSING by design (no `merge_callable=` in `src/` outside `reduce.py`; default `_default_merge` at `:312` calls `swarm.merge.mechanical_merge` at `:323`); tests supply it [`tests/swarm/test_reduce.py:176`] → Invocation: `callable_(list(worker_results))` [`reduce.py:264-265`]. |

### `src/superclaude/cli/vocabulary.py`

| Field | Value |
|-------|-------|
| **What it does** | Word lists for a scanner that flags placeholder words ("mock", "stub", "placeholder") in plans, plus a function that builds a prompt block telling a model which words to avoid. |
| **Nature** | source code |
| **References** | None found. Grep `build_prompt_constraint_block\|PREFERRED_ALTERNATIVES\|cli\.vocabulary\|import vocabulary\|from \.+vocabulary\|obligation_scanner` in `src,tests,scripts,plugins,docs`: only the file itself, plus two comment lines in `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1129, 1131` that name a past release folder, not this module. Grep `vocabulary\|SCAFFOLD_TERMS\|DISCHARGE_TERMS` in `src,tests,scripts,plugins` code files: no importer (other "vocabulary" hits are unrelated words and a different `data/vocabulary.json`). |
| **CI/CD usage** | None. Not an entry point, not a Click command, and no test imports it. |
| **Superseded by / duplicates** | No superseding file found. Its docstring (lines 3-5) names two users: `obligation_scanner.py` (glob `{src,tests,scripts}/**/*obligation*`: 0 files) and `prompts.py` (no `prompts.py` imports it). |
| **Risk notes** | Removal has no runtime, test or CI effect that I could find. It is a Python module inside the shipped package, so an outside project could in theory import it. |
| **Recommendation** | FLAG — STALE — the module's stated consumers no longer exist and nothing imports it. Action: confirm with `git log --follow` when `obligation_scanner.py` was removed, then delete this file in the same spirit. I did not mark DELETE because I have no successor and could not run git to prove the removal was deliberate. |
| **Verification notes** | Read the whole file (90 lines). Two greps as above. One glob for the named scanner. Dynamic loading: no `importlib`, entry-point or glob loader names "vocabulary" in the grep results. |

### `src/superclaude/commands/validate-tests.md`

| Field | Value |
|-------|-------|
| **What it does** | The command file for `/sc:validate-tests`, which checks the task-tier classifier against test cases written in YAML and loads the `sc:validate-tests-protocol` skill. |
| **Nature** | doc (shipped command primitive) |
| **References** | Loaded by name as a command. `src/superclaude/core/HOW-WE-WORK.md:241` routes to it. `tests/core/test_how_we_work_routing_table.py:301, 637`, `tests/identity/test_no_typed_names.py:26`, `tests/unit/test_cli_install.py:102` (install list), `tests/recommend/fixtures/routing_refresh_cases.json:251-265`. `CHANGELOG.md:447` says it was "Kept on purpose". |
| **CI/CD usage** | The install test requires the file to ship (`tests/unit/test_cli_install.py:848-849`). No workflow runs the command. |
| **Superseded by / duplicates** | No superseding file found. Not in the plugin mirror's command list (`tests/unit/test_cli_install.py:363-369`). |
| **Risk notes** | Removing it breaks the install test, the routing-table test and the routing guide. As it stands, a user who runs it with no target gets nothing to run. |
| **Recommendation** | FLAG — BROKEN REFS — the command describes things that do not exist. Claims checked: (1) default target `tests/sc-task/` (line 22): FALSE, glob `tests/sc-task/**` returns 0 files, and `HOW-WE-WORK.md:241` says so too; (2) example file `tests/sc-task/test_compound_phrases.yaml` (line 45): FALSE, same glob; (3) category counts "100 / 40 / 30 / 25 / 40 / 35 / 30" tests and the sample "300 tests" report (lines 60-68, 97): unsupported, no such suite exists; (4) `skills/sc-validate-tests-protocol/classification-algorithm.yaml` (line 72): TRUE, the file exists; (5) skill `sc:validate-tests-protocol` (line 112): TRUE, `SKILL.md:2`. Action: either add the YAML suite or change the default and delete the invented counts. |
| **Verification notes** | Read the whole file (135 lines). Globbed `tests/sc-task/**` and `src/superclaude/skills/sc-validate-tests-protocol/**`. Grepped `validate-tests` in `src/superclaude`, `tests/` and `CHANGELOG.md`. |

### `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`

| Field | Value |
|-------|-------|
| **What it does** | Usage examples for `/sc:business-panel` (a panel of simulated business experts): example commands, expert selection tables and output formats. |
| **Nature** | doc (core file installed to `~/.claude/`) |
| **References** | Installed by glob: `src/superclaude/cli/install_core.py:62` copies every `core/*.md`; named in `install_core.py:18`. Listed in `tests/unit/test_cli_install.py:107` and `:373`. `docs/developer-guide/technical-architecture.md:41`. Grep `BUSINESS_\|business-panel` in `src/superclaude`: no command, skill, agent or `@` import points at this file (`commands/business-panel.md` never names it; `core/CLAUDE.md` imports only `@BASH_INSPECTION_POLICY.md`). |
| **CI/CD usage** | The install tests require it to ship. Nothing else. |
| **Superseded by / duplicates** | A second copy is at `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` (not compared). No newer version found. |
| **Risk notes** | Removing it means editing `install_core.py:18`, the two test lists, the plugin copy and the architecture doc. No agent behaviour changes, because nothing loads it. |
| **Recommendation** | FLAG — STALE — it is installed to every user's `~/.claude/` but no instruction ever sends an agent to read it, and it documents options the command does not have. Claims checked against `src/superclaude/commands/business-panel.md:46-82`: `--experts`, `--mode debate/socratic`, `--focus`, `--synthesis-only`, `--structured`, `--verbose`, `--questions`, `--all-experts`: TRUE. `--christensen-focus`, `--porter-focus`, `--interaction`, `--symbols`, `--depth`, `--quick`, `--experts-max`, `--comprehensive`, `--budget` (lines 169-199): FALSE, none is in the command file. `/analyze ... --business-panel` and `/design ... --business-panel` (lines 73, 81): FALSE, written without the `/sc:` prefix and no such flag was found. Action: either link it from `business-panel.md` after removing the invented flags, or retire it. |
| **Verification notes** | Read the whole file (210 lines). Read `business-panel.md:1-106`. Read `install_core.py` in full. Grepped `BUSINESS_PANEL_EXAMPLES\|BUSINESS_SYMBOLS` across `src,tests,scripts,plugins,docs`. |

### `src/superclaude/core/BUSINESS_SYMBOLS.md`

| Field | Value |
|-------|-------|
| **What it does** | A table of emoji symbols and report templates for business-panel output, plus a settings block and abbreviations. |
| **Nature** | doc (core file installed to `~/.claude/`) |
| **References** | Installed by glob (`install_core.py:62`), named at `install_core.py:19`. Listed in `tests/unit/test_cli_install.py:107` and `:373`. `docs/developer-guide/technical-architecture.md:40`. No command, skill, agent or `@` import names it (same grep as the file above). `business-panel.md:79` says `--structured` will "Use symbol system" but does not name or load this file. |
| **CI/CD usage** | The install tests require it to ship. Nothing else. |
| **Superseded by / duplicates** | A second copy is at `plugins/superclaude/core/BUSINESS_SYMBOLS.md` (not compared). No newer version found. |
| **Risk notes** | Same as the examples file: removal touches the installer list, two test lists, the plugin copy and one doc; no agent reads it today. |
| **Recommendation** | FLAG — STALE — installed but never loaded. Claims checked: the nine experts in its tables (lines 26-34) match `business-panel.md:22-30`: TRUE. The `business_panel_config` settings block (lines 181-201, for example `max_experts: 5`, `expert_voice_preservation: 0.85`): no code or command reads any of these keys (grep `business_panel_config` in `src/superclaude` finds only this file). "Expert Caching" and "Framework Reuse" (lines 206-207): no implementation found. Action: decide together with the examples file; if kept, name it in `business-panel.md` under `--structured`. |
| **Verification notes** | Read the whole file (225 lines). Compared the expert list with the command file. Grepped `BUSINESS_` in `src/superclaude`. |

### `src/superclaude/examples/deep_research_workflows.md`

| Field | Value |
|-------|-------|
| **What it does** | Eleven worked examples of `/sc:research` runs, with patterns and a checklist. |
| **Nature** | doc |
| **References** | Only file lists: `tests/unit/test_cli_install.py:113` and `:379`. Grep `examples/\|deep_research_workflows` in `src`, `tests/**/*.py`, `scripts`, `plugins`, `pyproject.toml`, `Makefile`: no command, skill or agent points at it. The `sc-recommend` fallback reads `src/superclaude/examples/*-template.md` (`skills/sc-recommend/SKILL.md:124`), which does not match this file name. |
| **CI/CD usage** | The package-content test requires it to ship (`tests/unit/test_cli_install.py:848-849`). No installer copies `examples/` to `~/.claude/` (grep `examples` in `src/superclaude/cli/install*.py`: 0 loader hits). |
| **Superseded by / duplicates** | A second copy is at `plugins/superclaude/examples/deep_research_workflows.md` (not compared). |
| **Risk notes** | Removing it requires editing the two test lists and the plugin copy. No runtime effect. |
| **Recommendation** | FLAG — STALE — most examples use options that the command does not have. Checked against `src/superclaude/commands/research.md:25`, which gives `--depth quick\|standard\|deep\|exhaustive` and `--strategy planning\|intent\|unified`: `--strategy planning-only` (line 12) and `--strategy intent-planning` (line 42): FALSE, wrong values. `--hops` (83, 376), `--memory` (129), `--confidence` (170), `--scrape`, `--screenshots`, `--interactive`, `--auth` (212, 252, 293, 334), `--parallel` (376): FALSE, grep finds none of them in `research.md`. `--depth deep` and `--strategy unified`: TRUE. Example 11's tool names (`mcp__litellm__Tavily-tavily_map`) match the names used in the project instructions. Action: rewrite examples 1 to 10 to real flags, or delete the file and both list entries. |
| **Verification notes** | Read the whole file (595 lines). Grepped the ten flag names in `commands/research.md`. Grepped for referrers as above. |

### `src/superclaude/examples/release-spec-template.md`

| Field | Value |
|-------|-------|
| **What it does** | A fill-in template for a release specification, with placeholders to replace. |
| **Nature** | doc (template) |
| **References** | `src/superclaude/commands/spec-panel.md:220` and `src/superclaude/commands/spec-panel-stoprule.md:229` tell the agent to Read it at `src/superclaude/examples/release-spec-template.md`; the plugin copies do the same (`plugins/superclaude/commands/spec-panel.md:218`, `spec-panel-stoprule.md:229`). Matched by the `sc-recommend` fallback glob `src/superclaude/examples/*-template.md` (`skills/sc-recommend/SKILL.md:124`, `hooks/scripts/sc-recommend-phase0.sh:77`). `tests/unit/test_cli_install.py:113`. |
| **CI/CD usage** | The package-content test requires it to ship. No installer copies it to `~/.claude/`. |
| **Superseded by / duplicates** | A same-named file is at `src/superclaude/templates/documents/release-spec-template.md`, which IS installed (`tests/unit/test_cli_install.py:303`). The first 60 lines differ in two places: this copy has a blank line 8, and its `spec_type` placeholder (line 27) lists eight types where the other lists four (line 26). So this copy looks like the newer one. I did not compare past line 60. |
| **Risk notes** | Outside an IronClaude checkout, `/sc:spec-panel` is told to read a path that does not exist there, because `examples/` is not installed. That breaks the project rule against `src/superclaude/...` paths in installed commands. |
| **Recommendation** | FLAG — BROKEN REFS — two shipped commands read this file by a source-tree path that exists only in this repository. Action: pick one canonical copy (merge this copy's extra spec types into `templates/documents/release-spec-template.md`), point `spec-panel.md:220` and `spec-panel-stoprule.md:229` and their plugin copies at `~/.claude/templates/documents/release-spec-template.md`, then remove this copy and its entry at `tests/unit/test_cli_install.py:113`. What settles it: a full diff of the two copies. |
| **Verification notes** | Read lines 1-60 of both copies. Grepped `examples/\|release-spec-template` across `src`, `tests`, `scripts`, `plugins`. Globbed `src/superclaude/templates/documents/*`. |

### `src/superclaude/examples/tdd_template.md`

| Field | Value |
|-------|-------|
| **What it does** | A fill-in template for a Technical Design Document (how to build a component), marked version 1.2. |
| **Nature** | doc (template) |
| **References** | Only the file list at `tests/unit/test_cli_install.py:113`. Grep `tdd_template` in `src`, `tests/**/*.py`, `scripts`, `plugins`: the other hits point at the `templates/documents/` copy by relative link (`templates/documents/prd_template.md:1385`, `technical_reference_template.md:697`). The `sc-recommend` glob `*-template.md` does not match this name, because it uses an underscore. |
| **CI/CD usage** | The package-content test requires it to ship. No installer copies it. |
| **Superseded by / duplicates** | `src/superclaude/templates/documents/tdd_template.md` is a second file of the same name and the same stated version ("1.2" at line 5 in both). They are not identical: the same "Naming Note" sits at line 1354 here and line 1309 there, so this copy is about 45 lines longer. I did not diff them. |
| **Risk notes** | Removal needs one test-list edit. No reader was found, so no runtime effect. |
| **Recommendation** | FLAG — STALE — an unreferenced second copy of an installed template, with content that has drifted. Action: diff the two files, carry any wanted lines into `templates/documents/tdd_template.md`, then delete this copy and its list entry. I did not mark DELETE because the two copies differ and I could not prove which one is current. |
| **Verification notes** | Grepped version lines in both copies. Grepped `tdd_template` for referrers. Globbed both folders. I did not read the 1,354-line body. |

### `src/superclaude/execution/reflection.py`

| Field | Value |
|-------|-------|
| **What it does** | A "think three times before acting" scorer: it rates a task's clarity, past mistakes and context, and blocks when the score is under 70%. |
| **Nature** | source code |
| **References** | `src/superclaude/execution/__init__.py:23` imports it, and `__init__.py:82` uses it inside `intelligent_execute`. Grep `superclaude\.execution\|ReflectionEngine\|reflect_before_execution\|intelligent_execute` in `src,tests,scripts,plugins`: no caller of `intelligent_execute`, `ReflectionEngine` or `reflect_before_execution` outside the `execution/` folder. No test imports it. |
| **CI/CD usage** | None directly. It is loaded as a side effect: `src/superclaude/cli/swarm/dispatch.py:116` imports `superclaude.execution.parallel`, which runs `execution/__init__.py`, which imports this module. |
| **Superseded by / duplicates** | No superseding file found. The live confidence check in this project is the `confidence-check` skill; I did not compare them. |
| **Risk notes** | Deleting this file alone breaks every swarm run, because `execution/__init__.py:23` would fail to import. Its constructor creates a `docs/memory` folder under the repository path (lines 77-78), which nothing in the project now expects. |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — the module is loaded on every swarm import but none of its functions is ever called and it has no test. Action: remove it together with `self_correction.py` and cut `execution/__init__.py` down to the `parallel` exports, in one change. What settles it: a grep for `intelligent_execute`, `quick_execute` and `safe_execute` callers (I found none) and the owner's word that the old "execution engine" is retired. |
| **Verification notes** | Read lines 1-110. Read `execution/__init__.py` in full (227 lines). Grep as above, 60 hits shown, all for `ParallelExecutor` or inside `execution/`. |

### `src/superclaude/execution/self_correction.py`

| Field | Value |
|-------|-------|
| **What it does** | A "learn from failures" store: it records failures and their causes in a JSON file and builds prevention rules. |
| **Nature** | source code |
| **References** | `src/superclaude/execution/__init__.py:24` imports it; used at `__init__.py:142` and `:175` inside `intelligent_execute`. Same grep as above (`SelfCorrectionEngine\|learn_from_failure`): no caller outside the `execution/` folder, and no test. |
| **CI/CD usage** | None directly. Loaded as a side effect of the swarm import chain (`dispatch.py:116` → `execution/__init__.py:24`). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Deleting this file alone breaks every swarm run through the package import. If ever constructed, it writes `docs/memory/reflexion.json` into the repository (lines 84-104). |
| **Recommendation** | FLAG — STRUCTURAL ISSUE — same finding as `reflection.py`: imported at load time, never called, untested. Action: remove both in one change with the `__init__.py` trim described above. |
| **Verification notes** | Read lines 1-110. Read `execution/__init__.py` in full. Same grep as above. |

### `src/superclaude/hooks/README.md`

| Field | Value |
|-------|-------|
| **What it does** | A 20-line note saying this folder holds hook configuration and that the files are copies of `plugins/superclaude/hooks/`. |
| **Nature** | doc |
| **References** | Only the file list at `tests/unit/test_cli_install.py:118`. Grep `hooks/README` in `src`, `tests/**/*.py`, `scripts`, `Makefile`, `pyproject.toml`, `docs/developer-guide`: no other hit. |
| **CI/CD usage** | The package-content test requires it to ship. `install_hooks.py` does not copy it (grep `README` there: 0 hits). |
| **Superseded by / duplicates** | `docs/developer-guide/plugin-mirror.md:49` gives the current rule (copy from `src/` to the plugin). No `plugins/superclaude/hooks/README.md` exists (glob). |
| **Risk notes** | A contributor who follows it edits the wrong copy first. Removal needs one test-list edit. |
| **Recommendation** | FLAG — STALE — the note states the opposite of the project rule. Claims checked: "These hooks are copies from `plugins/superclaude/hooks/`" and "Edit files in `plugins/superclaude/hooks/`" (lines 11, 15): FALSE, the project instructions make `src/superclaude/` the source and the plugin the mirror, and the tests check the plugin against `src/` (`tests/cli/test_install_hooks.py:735`). "Both locations must stay in sync" (line 17): FALSE as written, `src/superclaude/hooks/scripts/` has 24 scripts and the plugin has 15 (two globs). "In v5.0, the plugin system will use `plugins/` directly" (line 19): outdated, the tests already cite release 6.x. "Files: hooks.json" only (line 7): incomplete, the folder also holds `scripts/` and `auggie-projects.txt.example`. Action: rewrite it to say `src/` is the source and point to `plugin-mirror.md`. |
| **Verification notes** | Read the whole file. Globbed `src/superclaude/hooks/**` and `plugins/superclaude/hooks/**`. Grepped for referrers. |

### `src/superclaude/hooks/scripts/freshness-file-changed.sh`

| Field | Value |
|-------|-------|
| **What it does** | A hook script meant to run when a file changes on disk: it records the change if some session had read that file in the last 24 hours. |
| **Nature** | script |
| **References** | Copied on install: `src/superclaude/cli/install_hooks.py:47` (with the note at lines 35-37). `tests/cli/test_install_hooks.py:94`, `tests/unit/test_cli_install.py:120` and `:385`. A mirror copy is at `plugins/superclaude/hooks/scripts/freshness-file-changed.sh`. Not registered: grep `freshness\|FileChanged` in `src/superclaude/hooks/hooks.json` lists six other freshness scripts and not this one. |
| **CI/CD usage** | The install tests require it to be copied. No hook event ever runs it. |
| **Superseded by / duplicates** | No superseding file found. The file it writes, `changes.jsonl`, still has readers (`freshness-pre-edit.sh:13`, `freshness-user-prompt.sh:82-83`), so with this script unregistered those readers have no writer that I found. |
| **Risk notes** | Removal needs edits to `install_hooks.py:47`, two test lists, `test_install_hooks.py:94` and the plugin copy. Nothing at runtime changes, because it never fires. |
| **Recommendation** | FLAG — STALE — the script is shipped to every user but, by its own header (lines 6-14), is registered nowhere and waits for a "v1.5" rework. Action: the owner decides between registering it with a real file list and removing it with the reader code for `changes.jsonl`. What settles it: whether the "v1.5" rework is still planned. |
| **Verification notes** | Read the whole file (58 lines). Grepped `freshness-file-changed\|FileChanged` across `src`, `tests/**/*.py`, `scripts`, `plugins`, `Makefile`, `.claude/settings.json`, `.github`. Grepped `hooks.json` and `changes\.jsonl`. |

### `src/superclaude/mcp/MCP_Airis-Agent.md`

| Field | Value |
|-------|-------|
| **What it does** | A short description of the Airis Agent tool server (confidence check, research, repository index) with install steps through the AIRIS gateway. |
| **Nature** | doc |
| **References** | Only the file list at `tests/unit/test_cli_install.py:130`. Grep `MCP_Airis\|MCP_[A-Za-z]+\.md\|superclaude/mcp` in `src`, `tests/**/*.py`, `scripts`, `plugins`, `Makefile`, `pyproject.toml`: no installer or primitive names it. |
| **CI/CD usage** | The package-content test requires it to ship. No installer copies `mcp/*.md` (grep `examples\|mcp/` in `install*.py`: 0 loader hits). |
| **Superseded by / duplicates** | Not in the plugin mirror (glob `plugins/superclaude/mcp/**`: only Context7, Morphllm, Playwright, Tavily). The project instructions list the servers in use (litellm, codegraph, context7, tavily, playwright); Airis Agent is not one of them. |
| **Risk notes** | Removal needs one test-list edit. No reader found. |
| **Recommendation** | FLAG — STALE — an unloaded description of a server the project no longer lists. Claims checked: the gateway install exists in code (`install_mcp.py:27-33`, `:243`): TRUE. A standalone `airis-agent` server in the registry: FALSE, `MCP_SERVERS` has no such entry (`install_mcp.py:43-107`), and the installer lists `airis-agent` among servers to disable (`install_mcp.py:346`). The five tool names (lines 7-11) could not be checked here: they belong to an outside project. Action: remove with its list entry, or keep one gateway doc. |
| **Verification notes** | Read the whole file (27 lines). Grepped the registry keys in `install_mcp.py`. Globbed the plugin mirror. |

### `src/superclaude/mcp/MCP_Auggie.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes the Auggie code-search server: when to use it, its tools, and how to install it. |
| **Nature** | doc |
| **References** | Only the file list at `tests/unit/test_cli_install.py:130`. Same grep as above: no installer or primitive names it. |
| **CI/CD usage** | The package-content test requires it to ship. Not installed, not loaded. |
| **Superseded by / duplicates** | Not in the plugin mirror. The same guidance now sits in the project instructions (`src/superclaude/core/CLAUDE.md`, MCP Servers table and rule 8). |
| **Risk notes** | Removal needs one test-list edit. No reader found. |
| **Recommendation** | FLAG — MISPLACED — the content is current but sits where nothing reads it. Claims checked: `superclaude mcp --servers auggie` (line 47): TRUE, `auggie` is a registry key (`install_mcp.py:76`). `npm install -g @augmentcode/auggie@0.36.0` (line 55): TRUE, same pin at `install_mcp.py:84, 86`. Proxy tool `mcp__litellm__augment_code-augment_code_search` (line 33): TRUE, same name as in `core/CLAUDE.md`. Args `--mcp --mcp-auto-workspace` (line 57): matches `mcp/configs/auggie.json:5-6`. Action: decide for the whole `mcp/` folder whether these descriptions get installed or linked; if not, remove them. |
| **Verification notes** | Read the whole file (65 lines). Checked four claims against `install_mcp.py` and `core/CLAUDE.md`. |

### `src/superclaude/mcp/MCP_Mindbase.md`

| Field | Value |
|-------|-------|
| **What it does** | A short description of the MindBase memory server (saved conversations and memories in a database) with install steps through the AIRIS gateway. |
| **Nature** | doc |
| **References** | Only the file list at `tests/unit/test_cli_install.py:130`. Same grep as above: no other referrer. |
| **CI/CD usage** | The package-content test requires it to ship. Not installed, not loaded. |
| **Superseded by / duplicates** | Not in the plugin mirror. Project memory now lives in files (`docs/developer-guide/session-memory.md:26-33` describes a `.superclaude/` store); I did not check whether any skill still calls a MindBase tool. |
| **Risk notes** | Removal needs one test-list edit. No reader found. |
| **Recommendation** | FLAG — STALE — an unloaded description of a server with no registry entry. Claims checked: a `mindbase` server in `MCP_SERVERS`: FALSE (`install_mcp.py:43-107`); the installer lists `mindbase` among servers to disable (`install_mcp.py:346`). The gateway install path: TRUE (`install_mcp.py:243`). The ten tool names are an outside project's and were not checked. Action: remove with its list entry unless a skill still uses MindBase; a grep for `memory_write\|conversation_save` in `src/superclaude/skills` would settle it. |
| **Verification notes** | Read the whole file (34 lines). Grepped the registry in `install_mcp.py`. Globbed the plugin mirror. |

### `src/superclaude/mcp/MCP_Morphllm.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes the Morphllm bulk-edit server: when to use it for pattern edits across files. |
| **Nature** | doc |
| **References** | File lists at `tests/unit/test_cli_install.py:130` and `:393`. A mirror copy is at `plugins/superclaude/mcp/MCP_Morphllm.md`. Same grep as above: no installer or primitive names it. |
| **CI/CD usage** | The package-content tests require both copies to ship. Not installed, not loaded. |
| **Superseded by / duplicates** | The plugin copy (not compared). No newer version found. |
| **Risk notes** | Removal needs two test-list edits and the plugin copy. No reader found. |
| **Recommendation** | FLAG — MISPLACED — the server is real and installable but this description is never loaded. Claims checked: a Morphllm server exists in the registry as `morphllm-fast-apply` with command `npx -y @morphllm/morphmcp`: TRUE (`install_mcp.py:57-61`, pinned by `tests/cli/test_install_mcp_registry.py:43-66`). The file gives no install step or tool name, so nothing else could be checked. "efficiency gains 30-50%" (line 11): unsupported by anything in the repository. Action: same folder-level decision as `MCP_Auggie.md`. |
| **Verification notes** | Read the whole file (27 lines). Grepped the registry. Globbed the plugin mirror. |

### `src/superclaude/mcp/configs/airis-agent.json`

| Field | Value |
|-------|-------|
| **What it does** | A server settings template for the standalone Airis Agent server. Its own first key says it is deprecated in favour of the gateway. |
| **Nature** | config |
| **References** | Only the file list at `tests/unit/test_cli_install.py:132`. Grep `mcp/configs\|airis-agent\.json` in `src`, `tests/**/*.py`, `scripts`, `plugins`: the only code that opens `mcp/configs` is `tests/cli/test_install_mcp_registry.py:53-54`, and it reads `morphllm.json` only. |
| **CI/CD usage** | The package-content test requires it to ship. No runtime, build or CI system loads it: `install_mcp.py` builds its commands from its own `MCP_SERVERS` table. |
| **Superseded by / duplicates** | Superseded by the gateway install in `install_mcp.py:27-33, 243`, as the file's own `_notice` (line 2) says. Not in the plugin mirror. |
| **Risk notes** | Removal needs one test-list edit. No loader, so no runtime effect. |
| **Recommendation** | FLAG — STALE — a self-declared deprecated template that nothing loads. Action: delete it and its entry at `tests/unit/test_cli_install.py:132`. I did not mark DELETE only because the package-content test pins it and I could not run the suite to confirm that is the sole dependent. Precedent: the sibling `tavily.json` was removed as an orphan (`tests/cli/test_install_mcp_tavily.py:46-49`). |
| **Verification notes** | Read the whole file (11 lines). Grepped for loaders. Read `test_install_mcp_registry.py:36-66` and `test_install_mcp_tavily.py:36-49`. |

### `src/superclaude/mcp/configs/auggie.json`

| Field | Value |
|-------|-------|
| **What it does** | A server settings template for the Auggie code-search server: command `auggie` with two arguments. |
| **Nature** | config |
| **References** | Only the file list at `tests/unit/test_cli_install.py:132`. Same grep as above: no code opens it. |
| **CI/CD usage** | The package-content test requires it to ship. No runtime, build or CI system loads it. |
| **Superseded by / duplicates** | The live definition is the `auggie` entry of `MCP_SERVERS` (`install_mcp.py:76-93`). Not in the plugin mirror. |
| **Risk notes** | Removal needs one test-list edit. If it stays, it can drift from the registry without any test noticing (only `morphllm.json` is compared to the registry, `test_install_mcp_registry.py:45-50`). |
| **Recommendation** | FLAG — STALE — an unloaded second copy of settings that live in `install_mcp.py`. Action: delete it with its list entry, or add it to the registry comparison test if the templates are meant to be user-facing. What settles it: whether any doc tells users to copy files from `mcp/configs/` (I found none in `src/`). |
| **Verification notes** | Read the whole file (9 lines). Compared its arguments with `MCP_Auggie.md:57`. Grepped for loaders. |

## Broken References Found
- [ ] `src/superclaude/commands/validate-tests.md:22` -> `tests/sc-task/` — the command's default target folder does not exist
- [ ] `src/superclaude/commands/validate-tests.md:45` -> `tests/sc-task/test_compound_phrases.yaml` — example file does not exist
- [ ] `src/superclaude/cli/vocabulary.py:4` -> `obligation_scanner.py` — the named consumer module does not exist
- [ ] `src/superclaude/commands/spec-panel.md:220` -> `src/superclaude/examples/release-spec-template.md` — exists in this checkout only; `examples/` is not installed, so the path is missing in any other project
- [ ] `src/superclaude/commands/spec-panel-stoprule.md:229` -> `src/superclaude/examples/release-spec-template.md` — same as above
- [ ] `src/superclaude/hooks/README.md:15` -> `plugins/superclaude/hooks/` as the place to edit — the folder exists but is the mirror, not the source

## Remaining / Not Audited
- (none)

Limits of this audit: I had no shell, so nothing was run (no pytest, no git log, no byte diff). The two template pairs were compared on their first 60 lines or on version and line-number markers only. `.github/` workflows were not searched for each Python module.

## Summary
- KEEP: 7 | MOVE: 0 | DELETE: 0 | FLAG: 18 | Broken references: 6
