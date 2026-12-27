# Reference search before removal (start tree 937d30405cd7)

Live hits are the three installed-file-list entries of tests/unit/test_cli_install.py for the removed files (lines 183, 192 and 252); all other `__init__.py` hits refer to other files. The 8 Pass 2 fields of finding-profile.md are in rules/pass2-structural-audit.md and agents/audit-analyzer.md, the 7 Pass 3 fields in rules/pass3-cross-cutting.md and agents/audit-comparator.md.

## git grep -n -F '__init__.py' -- . ':!.dev' ':!.claude-audit'

    Makefile:103:			find "$$skill_dir" -type f ! -name '__init__.py' ! -path '*/__pycache__/*' -exec sh -c ' \
    Makefile:120:		case "$$name" in README.md|__init__.py) continue;; esac; \
    Makefile:173:			changes=$$(diff -rq --exclude='__init__.py' --exclude='__pycache__' "$$skill_dir" ".claude/skills/$$name" 2>/dev/null); \
    Makefile:492:		--check-contracts src/superclaude/contracts/__init__.py \
    docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:441:Evidence: every file path above was checked for existence on 2026-11-12 (batched read-only existence script, no path missing; `plugins/superclaude/core/` exists and holds `BUSINESS_PANEL_EXAMPLES.md`, `BUSINESS_SYMBOLS.md`, `CODEGRAPH.md`, `PRINCIPLES.md`, `RESEARCH_CONFIG.md`, `RULES.md`, `__init__.py`, with no `CLAUDE.md` and no `WORKER-CONTRACT.md`; the plugin tree has no `ccsession-tag` README; Orca skill folders `orchestration`, `orca-cli`, `computer-use` are absent from `src/superclaude/skills/`). The plugin build carries `## Unattended mode` in only two commands, `recommend.md` and `workflow.md` (Grep of `plugins/superclaude`). `core/CLAUDE.md:3` is the only `@` import (`@BASH_INSPECTION_POLICY.md`), so the worker contract is never auto-loaded. [CODE-VERIFIED]
    docs/designs/issue-watcher.md:27:| Package `src/superclaude/cli/issue_watch/` (8 modules plus `__init__.py`) | Anything live: no deployment, no cron entry, no real run |
    docs/designs/issue-watcher.md:96:| C9 | The architecture lint checks import layers | `src/superclaude/tools/arch_lint.py` has three rules only: rebinding a `contracts.__all__` name (lines 164-186), a string literal equal to an `ID_PATTERNS` body (188-209, docstrings skipped), and redefining a canonical class (211-228). `Makefile:467-476` (Check 11) scans `src/superclaude/cli/`. | The NFR-014 dependency rules need a new AST test, `tests/issue_watch/test_module_boundaries.py`. The package must not rebind `ID_PATTERNS`, `THRESHOLDS` or any other `contracts.__all__` name and must not contain an `ID_PATTERNS` body literal such as `FR-\d+(?:\.\d+)?` (`contracts/__init__.py:64-77`). None of the poller's regexes collides. |
    docs/designs/issue-watcher.md:101:| C14 | `tests/issue_watch/test_cli.py` can sit in a package-less folder | `tests/cli_portify/test_cli.py` already exists; same basenames in two rootless folders collide under pytest's default import mode. | `tests/issue_watch/__init__.py` is required (as `tests/pr_submit/__init__.py`). |
    docs/designs/issue-watcher.md:105:| C18 | Importing `write_prepared_bytes` is free of side effects | `import superclaude.cli.swarm.atomic` first runs `swarm/__init__.py`, which loads click and the `swarm.commands` tree. | Accepted (both are already loaded by `main.py`); `record` imports it lazily inside `save` so `status` and the unit tests of pure functions stay light. |
    docs/designs/issue-watcher.md:260:Import cost note (verified): `superclaude.cli.swarm.atomic` itself imports only `os`, `tempfile` and `pathlib` (`swarm/atomic.py:7-11`), but importing it executes `swarm/__init__.py`, which imports `click` (line 90) and the whole `swarm.commands` tree (line 164). `install_user_setup` imports `install_hooks` (line 31), which uses only the standard library. Both costs are paid once per `once` process and are acceptable for a 5-minute batch job; the alternative (copying 25 lines of `write_prepared_bytes`) would contradict NFR-014's "reuses". `cli.py` imports the package lazily from `main.py`, so `superclaude --help` is unaffected beyond today's eager imports.
    docs/designs/issue-watcher.md:262:Arch lint: `src/superclaude/tools/arch_lint.py` has three rules only, constant rebinding (lines 164-186), ID-pattern literal duplication (188-209) and class shadowing (211-228), all keyed to `superclaude.contracts.__all__`. No proposed name (`CLAIM_MARKER`, `ORCA_AGENT`, `REASONS`, `Store`, `Entry`, `Lock`) is in that `__all__` (`contracts/__init__.py:302-313`), and no proposed regex literal equals an `ID_PATTERNS` body (`contracts/__init__.py:64-77`). The lint therefore passes without an `# arch-lint: allow-duplicate` marker. It enforces no import layering, which is why the boundary test above exists.
    docs/designs/issue-watcher.md:803:| `src/superclaude/cli/issue_watch/__init__.py` | Package marker; exports nothing |
    docs/designs/issue-watcher.md:813:| `tests/issue_watch/__init__.py`, `conftest.py` | Package marker (C14); `FakeRunner`, `FakeClock`, `FakeLauncher`, `tmp_state` fixtures |
    docs/designs/orchestrator-mode-review-1.md:156:| `recommend/__init__.py:12-20` lazy `__getattr__` (23) | VERIFIED | `def __getattr__` at 12, raise at 18, `__all__` at 21 |
    docs/designs/orchestrator-mode.md:31:- `src/superclaude/cli/recommend/__init__.py:12-20` is the lazy `__getattr__` export pattern.
    docs/designs/orchestrator-mode.md:173: |  __init__.py   lazy __getattr__ -> sweep_group      (registered in cli/main.py)   |
    docs/designs/orchestrator-mode.md:210:| `__init__.py` | `commands` (inside `__getattr__` only) | anything at import time |
    docs/designs/orchestrator-mode.md:361:`__init__.py`
    docs/designs/orchestrator-mode.md:816:| NFR-006 | Lazy `__getattr__` in `__init__.py` (7.1) | `sweep/test_cli_registration.py` |
    docs/designs/orchestrator-mode.md:939:| 1.1 | | `src/superclaude/cli/sweep/__init__.py` with lazy `__getattr__` | 7.1 | none |
    docs/designs/sc-release-testing.md:70:4. on X, pyproject.toml, src/superclaude/__init__.py and the newest versioned
    docs/dev/lens-contribution-policy.md:3:**Scope:** governance for new entries in `cli/swarm/lenses/__init__.py::LENSES`
    docs/dev/lens-contribution-policy.md:49:      `cli/swarm/recipes/__init__.py` and matches the prompt's
    docs/dev/lens-contribution-policy.md:65:that touches `cli/swarm/lenses/<name>.py`, `cli/swarm/lenses/__init__.py`,
    docs/dev/lens-contribution-policy.md:75:Every entry in `cli/swarm/lenses/__init__.py::LENSES` (other than the
    docs/dev/lens-contribution-policy.md:108:  `cli/swarm/recipes/__init__.py::STRATEGIES` or carried as the
    docs/dev/lens-contribution-policy.md:110:  `cli/swarm/recipes/__init__.py::REGISTRY`.
    docs/dev/lens-contribution-policy.md:146:`cli/swarm/lenses/__init__.py`, or `cli/swarm/recipes/`:
    docs/dev/migration-skill.md:85:  `__init__.py`) and exits non-zero on drift, prompting the contributor
    docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1578:- `make sync-dev` copies every file of a skill folder that has a `SKILL.md`, except `__init__.py` and `__pycache__` files. The installer applies its own rule to skill folders ([section 5.1](#51-anatomy-and-naming-of-a-skill)).
    docs/developer-guide/pr-submit-merge-guard.md:17:The guard adds no state, transition or counter to the state machine. Its phases (`engage_pending`, `held`, `release_pending`, `released`, `disabled`) are values of the fold, not `MonitorState` members (`merge_guard.py:82-89`; `merge-guard.md:17-19`). Everything the module exposes is exported from `superclaude.pr_submit` (`src/superclaude/pr_submit/__init__.py:74-103`).
    docs/developer-guide/release-pipeline.md:96:- Nine legs in `check`, in this order: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes`, `scope` (`release_prep.py:824-834`). `scope` allows only the prep paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `src/superclaude/cli/install_retired_data.py` and the notes page of that version, plus task files under `.dev/tasks/` (`release_prep.py:69-74,805-821`). With `--docs` it reads the staged docs paths instead and fails a staged prep path or a path in a protected folder; after the merge it also accepts the paths a commit of the pull request changed (the docs commit or a review fix), except in a protected folder.
    docs/developer-guide/release-procedure.md:56:   - `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py`
    docs/developer-guide/release-procedure.md:79:   git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py
    docs/developer-guide/release-procedure.md:83:   The skill runs the check once more after the stage line, so that the scope leg reads what is staged. When task files are staged, the commit line above would take them into the prep commit (it commits the whole index). By hand, run `git diff --cached --name-only` first: when it lists anything besides the five prep paths, commit with the same message and the five paths named after a double dash, `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`, which leaves the task files staged and out of the commit. The skill does the same.
    docs/developer-guide/test-suite-and-ci.md:9:`tests/` holds three top-level files (`__init__.py`, `conftest.py`, `test_precommit_evidence_exclusions.py`) and 37 folders (`ls -d tests/*/`, `__pycache__` not counted). The baseline commit `51f0c9a1` had 31 (`git ls-tree -d`). The six folders added since are:
    docs/eval/validation-commands.md:158:**Symptom:** `eval doctor` reports `vendored.ptytest (SOFT-SKIP) — /config/workspace/IronClaude/src/superclaude/cli/eval/pty/__init__.py not found (vendored at M2)`.
    docs/eval/validation-commands.md:160:**Root cause:** The ptytest vendoring (D-1 / R5 ADR) was scheduled for M2 but the `cli/eval/pty/` package has not been populated yet. The directory `src/superclaude/cli/eval/pty/` exists but lacks `__init__.py`.
    docs/generated/contributor-knowledge-base/architecture-guide.md:255:- `__init__.py`
    docs/generated/contributor-knowledge-base/cli-api-inventory.md:16:| Root package export | `src/superclaude/cli/__init__.py` exports `main` | Importing `superclaude.cli` exposes the top-level Click entry point. |
    docs/generated/contributor-knowledge-base/cli-api-inventory.md:24:├── __init__.py
    docs/generated/contributor-knowledge-base/cli-api-inventory.md:60:| `src/superclaude/cli/__init__.py` | `main` | Minimal re-export of the root CLI entry point. |
    docs/generated/contributor-knowledge-base/cli-api-inventory.md:78:### Exported/public surface from `pipeline/__init__.py`
    docs/generated/contributor-knowledge-base/cli-api-inventory.md:96:| `__init__.py` | Broad `__all__` export list | Best starting point for shared workflow primitives. |
    docs/generated/contributor-knowledge-base/cli-api-inventory.md:166:- `pipeline/__init__.py` exports a larger shared API surface than older high-level docs usually summarize
    docs/generated/contributor-knowledge-base/cli-api-inventory.md:174:5. `src/superclaude/cli/pipeline/__init__.py` and `pipeline/models.py`
    docs/generated/contributor-knowledge-base/components-guide.md:171:- `__init__.py`
    docs/memory/last_session.md:46:- `__init__.py`: テストスイートメタデータ
    docs/reference/complexity-consumer-inventory.md:312:6. G6: Count of command files, scope the commands folder at the evidence commit: `git ls-tree -r --name-only 64258630bdf82e1471287e451b379d141ffb5f04 -- src/superclaude/commands | wc -l` prints 48 tracked files; piped to `grep -c "\.md$"` it prints 47 Markdown files (the 48th is `__init__.py`); piped to `grep "\.md$" | grep -vc "/README\.md$"` it prints 46 command files. Count of labelled files: `git grep -l -E "^complexity:" 64258630bdf82e1471287e451b379d141ffb5f04 -- "src/superclaude/commands/*.md" | wc -l` prints 44, every match on line 5 or 6 (the front matter). The two files without a label are `agent.md` and `business-panel.md`. The earlier count was 42; `decide.md` and `release-pipeline.md` are the two additions (`src/superclaude/commands/decide.md:5`, `src/superclaude/commands/release-pipeline.md:5`). Skill files: the same command over `"src/superclaude/skills/*/SKILL.md"` prints 22, and over `"src/superclaude/agents/*.md"` prints 0. Search for a reader, scope `src` and `scripts`: `git grep -n -E "(get|\[)\(?['\"]complexity['\"]" 64258630bdf82e1471287e451b379d141ffb5f04 -- src scripts`. Result: 23 hits in six files (the metrics script, the ask ingest, the ask view, the estimate table, the estimate lookup and the iteration planner), and each reads a record, an ask field, an event, a class row or a live row, never a command or skill header.
    docs/reference/complexity-consumer-inventory.md:431:- The caller map is stale in two small ways, both listed under Unknowns and neither edited here: it counts four callers and has no Decide entry (`docs/reference/review-panel-callers.md:5`; the search `git grep -n -w -i "decide" 64258630bdf82e1471287e451b379d141ffb5f04 -- docs/reference/review-panel-callers.md` prints nothing), and its cites of the review package's start file give the module tuple as lines 19-31 and the registration as lines 32-38 (`docs/reference/review-panel-callers.md:11`), while the tuple is now lines 19-32 because `decide_cmd` was added (`src/superclaude/cli/review/__init__.py:19-32`) and the registration is lines 33-39 (`src/superclaude/cli/review/__init__.py:33-39`).
    docs/reference/review-panel-callers.md:13:| `__init__.py` | Creates the `review` Click group (`review_group`, lines 14-16), then imports each name in the tuple at lines 19-33 and registers its `command` (lines 34-40). Modules are optional: an absent one is skipped. |
    docs/reference/review-panel-callers.md:110:`src/superclaude/cli/review/__init__.py` names `lint_cmd` and `estimate_cmd` in its module tuple (lines 24-25). No `lint_cmd.py` or `estimate_cmd.py` exists in `src/superclaude/cli/review/` at the checked commit, so neither command is registered. The loader (line 33 onward) skips a module that is absent (`ModuleNotFoundError` for that exact module name, lines 34-37) and re-raises a missing dependency inside a module that does exist. Who owns these placeholders is Not known yet. This page documents them; it neither implements nor removes them.
    docs/testing/master-51f0c9a1/c-e2e-transcript.txt:909:6.1.0 /tmp/ic61-e2e.<random>/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
    docs/testing/master-51f0c9a1/c-e2e-transcript.txt:1949:5.0.0 /tmp/ic61-e2e.<random>/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
    docs/testing/master-51f0c9a1/post-release-manifest.json:8:  "version_metadata_in_code": "6.1.0 (pyproject.toml, src/superclaude/__init__.py); the anchor is 1005 commits after tag v6.1.0 (release-integrity note, not a blocker)",
    docs/testing/master-51f0c9a1/post-release-report.md:30:1. **Untagged, version metadata does not match the code.** There is no tag for this commit. `pyproject.toml` and `src/superclaude/__init__.py` say `6.1.0`, but the anchor is 1005 commits after tag `v6.1.0`, so `superclaude --version` prints 6.1.0 for both the tag and master. Per the brief this is a note, not a blocker. The guides use `Commands: 38 available` as the cross-check and say whether a count is for the tag or for master.
    docs/testing/master-51f0c9a1/user/D03-codegraph-graph-impact.md:85:touch pkg/__init__.py
    docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md:80:: > src/calc/__init__.py
    docs/testing/master-51f0c9a1/user/D06-pr-submit.md:200:: > src/sandbox/__init__.py
    docs/testing/master-51f0c9a1/user/D10-swarm.md:8:- **Source of truth (all paths at the anchor, `src/superclaude/cli/swarm/...`):** `commands.py` (`validate_cmd` `:289`, `validate_lenses_cmd` `:460`, lens shortcut checks `:1164-1224`, detached launcher `:1268-1390`, `run_cmd` `:1610-2293`, resume `:2569-3040`, `status_cmd` `:3250`, `logs_cmd` `:3721`, `attach_cmd` `:3846`, `kill_cmd` `:4052`, `scaffold_cmd` `:4243`); `tmux.py:93-210`; `tui.py:74-94,241-280`; `preflight.py:117,142,1184-1240`; `models.py:65,331`; `lenses/__init__.py:108`; `transports/openai_compat.py:149-165`; `superclaude swarm --help` and the `--help` of each of its eight subcommands
    docs/testing/master-51f0c9a1/user/D11-eval-harness.md:251:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every install: its detail says `<install path>/superclaude/cli/eval/pty/__init__.py not found (vendored at M2)`. A missing HARD row prints `eval doctor: HARD failures` on stderr and exits 2 (edge cases). (source: real run at the anchor; `commands.py:821-921`; `eval doctor --help`)
    docs/testing/release/G18-installer-doctor.md:112:- `ls` shows `confidence-check` and, inside it, `SKILL.md`, `__init__.py` and `confidence.ts`.
    docs/testing/release/guides/D03-codegraph-graph-impact.md:76:touch pkg/__init__.py
    docs/testing/release/guides/D06-plan-implement-review-cap.md:73:: > src/calc/__init__.py
    docs/testing/release/guides/D07-pr-submit.md:122:mkdir -p tests/d07_sandbox && : > tests/d07_sandbox/__init__.py
    docs/testing/release/guides/D14-swarm.md:5:- **Source of truth:** `src/superclaude/cli/swarm/commands.py:261-300,393-432,510-609,799-940,984-1081,1084-1178,1218-1336,1339-1353,1558-2178,2314-2598,2634-2740,2811-2870,3282-3330,3407-3473,3518-3560,3613-3689,3802-3870`; `src/superclaude/cli/swarm/tmux.py:95-218`; `src/superclaude/cli/swarm/tui.py:74-93,238-303`; `src/superclaude/cli/swarm/preflight.py:111,1821-1823,1871-1873`; `src/superclaude/cli/swarm/lenses/__init__.py:75-85,108-117`; `src/superclaude/cli/swarm/config.py:53-59`; `src/superclaude/cli/swarm/transports/openai_compat.py:149-165,237-264`; `src/superclaude/cli/swarm/reduce.py:383-430,536,702`; `src/superclaude/commands/swarm-wizard.md:7,45-55,65-68`; `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:7,67-198`; `superclaude swarm --help` and the `--help` of each of its eight subcommands
    docs/testing/release/guides/D14-swarm.md:21:- `validate-lenses` reports `registry OK (9 entries inspected, 8 validated)`: eight bundled lenses plus the `custom` entry, which it skips (`commands.py:409-415`; `lenses/__init__.py:75-85`).
    docs/testing/release/guides/D14-swarm.md:100:Nine registry entries (`bare-review`, `refactor-find`, `edge-case-hunt`, `spec-completeness`, `feasibility-probe`, `troubleshoot-hypothesis`, `doc-completeness`, `reflect-review`, `custom`); `custom` is not validated. `--warning-mode` changes only the failure branch (exit 0 instead of 1). (source: `commands.py:409-417`; `lenses/__init__.py:75-85`; `swarm validate-lenses --help`)
    docs/testing/release/rehearsal.md:77:The seed is a small stub on purpose, enough for the promotion path and not a product (the next paragraph says what that leaves unproven). It holds the version files the promotion check reads (`pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md` with an empty `## [Unreleased]`), the roles file, the step files the rows read, a CODEOWNERS file, and a workflow named `Tests` (the script waits for a check run of that workflow on the pull request).
    docs/testing/release/rehearsal.md:89:printf '__version__ = "0.0.1"\n' > src/superclaude/__init__.py
    docs/testing/v5.0.0/user/D03-codegraph-graph-impact.md:76:touch pkg/__init__.py
    docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md:73:: > src/calc/__init__.py
    docs/testing/v5.0.0/user/D07-pr-submit.md:122:mkdir -p tests/d07_sandbox && : > tests/d07_sandbox/__init__.py
    docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5:- **Source of truth:** `src/superclaude/cli/prd/commands.py:32-145,148-234`; `src/superclaude/cli/prd/config.py:22-33,91-159`; `src/superclaude/cli/prd/executor.py:185-213,468-483,511-624,718-730,900-1040,1041-1080,1305-1318`; `src/superclaude/cli/prd/models.py:38-63`; `src/superclaude/cli/prd/inventory.py:193-199`; `src/superclaude/cli/cli_portify/commands.py:30-227`; `src/superclaude/cli/cli_portify/config.py:24-35,78-175,268-306`; `src/superclaude/cli/cli_portify/models.py:595-610,718-746`; `src/superclaude/cli/cli_portify/executor.py:66-73,107-183,265-372,507-534,554-743,767-840`; `src/superclaude/cli/cli_portify/steps/__init__.py:43-55`; `src/superclaude/cli/cli_portify/steps/panel_review.py:276-299,352,375-391`; `src/superclaude/cli/cli_portify/resume.py:88-94,168-198`; `src/superclaude/cli/cli_portify/review.py:76-86`; `src/superclaude/cli/cli_portify/workdir.py:15-32,64-80`; `src/superclaude/cli/cleanup_audit/commands.py:24-120`; `src/superclaude/cli/cleanup_audit/config.py:33-48`; `src/superclaude/cli/cleanup_audit/models.py:80-84`; `src/superclaude/cli/cleanup_audit/executor.py:52-184,187-287`; `src/superclaude/cli/cleanup_audit/prompts.py:18-36`; `src/superclaude/cli/pipeline/process.py:134-166,178-183,185-218,286-304`; `docs/releases/v5.0.0.md:229` (Known Issue); `superclaude prd|cli-portify|cleanup-audit <cmd> --help`
    docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:307:`validate-config` and `discover-components` run in Python; `protocol-mapping` and `analysis-synthesis` each start one Claude session (calls 2 and 3); `user-review-p1` has no step function, so it returns an error and the run ends with `outcome: FAILURE`. `user-review-p2`, the specification steps, `release-spec-synthesis` and `panel-review` are never reached in any run without `--resume`. The command discards the outcome and **exits 0**. `--max-convergence` is not even written to `portify-config.yaml`. Note also that the printed `resume_command` has no TARGET and fails as written (edge case table). Record these as observed-as-coded. (source: work folder `workdir.py:15-32,64-80`; steps `executor.py:107-183`; missing step function `steps/__init__.py:43-55`, `executor.py:578-581`; loop and outcomes `executor.py:656-743`; contract `executor.py:265-267,283-372`; outcome ignored `cli_portify/commands.py:204`; config file `workdir.py:35-61`)
    docs/testing/v5.0.0/user/D14-swarm.md:5:- **Source of truth:** `src/superclaude/cli/swarm/commands.py:261-300,393-432,510-609,799-940,984-1081,1084-1178,1218-1336,1339-1353,1558-2178,2314-2598,2634-2740,2811-2870,3282-3330,3407-3473,3518-3560,3613-3689,3802-3870`; `src/superclaude/cli/swarm/tmux.py:95-218`; `src/superclaude/cli/swarm/tui.py:74-93,238-303`; `src/superclaude/cli/swarm/preflight.py:111,1821-1823,1871-1873`; `src/superclaude/cli/swarm/lenses/__init__.py:75-85,108-117`; `src/superclaude/cli/swarm/config.py:53-59`; `src/superclaude/cli/swarm/transports/openai_compat.py:149-165,237-264`; `src/superclaude/cli/swarm/reduce.py:383-430,536,702`; `src/superclaude/commands/swarm-wizard.md:7,45-55,65-68`; `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:7,67-198`; `superclaude swarm --help` and the `--help` of each of its eight subcommands
    docs/testing/v5.0.0/user/D14-swarm.md:21:- `validate-lenses` reports `registry OK (9 entries inspected, 8 validated)`: eight bundled lenses plus the `custom` entry, which it skips (`commands.py:409-415`; `lenses/__init__.py:75-85`).
    docs/testing/v5.0.0/user/D14-swarm.md:100:Nine registry entries (`bare-review`, `refactor-find`, `edge-case-hunt`, `spec-completeness`, `feasibility-probe`, `troubleshoot-hypothesis`, `doc-completeness`, `reflect-review`, `custom`); `custom` is not validated. `--warning-mode` changes only the failure branch (exit 0 instead of 1). (source: `commands.py:409-417`; `lenses/__init__.py:75-85`; `swarm validate-lenses --help`)
    docs/testing/v5.0.0/user/D15-eval-harness.md:216:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every 5.0.0 install: its detail says `<install path>/superclaude/cli/eval/pty/__init__.py not found (vendored at M2)`. A missing HARD row prints `eval doctor: HARD failures` on stderr and exits 2 (edge-case table). (source: `commands.py:821-921`; rows `commands.py:159-200,427`, `src/superclaude/cli/eval/capabilities.py:186-234`; `eval doctor --help`)
    docs/testing/v6.0.0/c-e2e-transcript.txt:924:5.0.0 /tmp/ic6-e2e.<random>/upgrade/v500/src/superclaude/__init__.py
    docs/testing/v6.4.0/c-e2e-transcript.txt:928:6.1.0 /tmp/ic64-e2e.thRjUEV6/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
    docs/testing/v6.4.0/c-e2e-transcript.txt:2001:5.0.0 /tmp/ic64-e2e.thRjUEV6/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
    docs/testing/v6.4.0/post-release-report.md:34:4. **Version metadata carried forward:** `VERSION` reads `3.7`; `package.json` (npm wrapper) says `4.1.7`; `.claude-plugin/plugin.json` says `4.3.0`; `PROJECT_INDEX.*` is a 4.3.5-era snapshot. `pyproject.toml` and `src/superclaude/__init__.py` say `6.4.0` (correct).
    docs/testing/v6.4.0/sysop/E12-org-rulesets-script.md:57:- A plain Python 3.13 with `PYTHONPATH=<checkout>/src` did not help either: importing `superclaude.cli.branch_roles` first runs `superclaude/cli/__init__.py`, which imports the whole command-line program, and that stopped at `ModuleNotFoundError: No module named 'yaml'` (`src/superclaude/cli/eval/commands.py:42`). With `-I`, `PYTHONPATH` is ignored altogether (`ModuleNotFoundError: No module named 'superclaude'`).
    docs/testing/v6.4.0/sysop/E15-release-prep.md:231:CHECK version_files pass pyproject.toml 6.4.0, __init__.py 6.4.0, newest changelog section 6.4.0
    docs/testing/v6.4.0/sysop/E15-release-prep.md:242:`check 6.5.0 --base origin/integration`: `version_files` fails (`pyproject.toml 6.4.0, __init__.py 6.4.0, newest changelog section 6.4.0`), `section_ok` fails (`0 heading(s), 0 line(s) of text`), `source_tags` fails (same text as above), `notes` fails (`docs/releases/v6.5.0.md is missing`); the others pass; the last line is `RELEASE_PREP CHECK_FAILED version=6.5.0 base=integration leg=version_files next: repair the version_files leg and run check again`.
    docs/testing/v6.4.0/sysop/E15-release-prep.md:307:3. Wave 2 runs the release page's prep items in order and skips one whose result is already on disk (it says `already_final`). It edits exactly five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md`, `src/superclaude/cli/install_retired_data.py`. It runs `release_prep.py check X.Y.Z --base origin/<base>` before staging; on `CHECK_FAILED` it repairs the leg and reruns, at most 2 repairs, then stops `E-CHECK` naming the leg. Only after a pass does it `git add` those five paths and commit `chore(release): prepare X.Y.Z`. Staged task files under `.dev/tasks/` are kept out of that commit by a path-limited commit.
    docs/testing/v6.4.0/sysop/E16-release-testing.md:227:| 4 | `version_not_ready` | `pyproject.toml` has no version; `__init__.py` or the changelog disagree with it; the tag `v<version>` already exists; or `[Unreleased]` still holds entries. The advice names the `/sc:release-prep` command to run | `promote.sh:205-246` |
    docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md:367:2. `✅ Skill 'confidence-check' installed successfully to <T>/skill-target/confidence-check`, exit 0. The folder holds `SKILL.md`, `__init__.py` and `confidence.ts`.
    docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md:92:touch pkg/__init__.py
    docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md:83:: > src/calc/__init__.py
    docs/testing/v6.4.0/user/D06-pr-submit.md:264:: > src/sandbox/__init__.py
    docs/testing/v6.4.0/user/D10-swarm.md:8:- **Source of truth (all paths at the tag, `src/superclaude/cli/swarm/...`):** `commands.py` (`validate_cmd` `:289`, `validate_lenses_cmd` `:460`, lens shortcut checks `:1164-1224`, detached launcher `:1268-1390`, `run_cmd` `:1610-2293`, resume `:2569-3040`, `status_cmd` `:3250`, `logs_cmd` `:3721`, `attach_cmd` `:3846`, `kill_cmd` `:4052`, `scaffold_cmd` `:4243`); `tmux.py:93-210`; `tui.py:74-94,241-280`; `preflight.py:117,142,1184-1240`; `models.py:65,331`; `lenses/__init__.py:108`; `transports/openai_compat.py:149-165`; `superclaude swarm --help` and the `--help` of each of its eight subcommands
    docs/testing/v6.4.0/user/D11-eval-harness.md:257:The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every install: its detail says `<install path>/superclaude/cli/eval/pty/__init__.py not found (vendored at M2)`. A missing HARD row prints `eval doctor: HARD failures` on stderr and exits 2 (edge cases). (source: real run at the tag; `commands.py:821-921`; `eval doctor --help`)
    docs/testing/v6.4.0/user/D14-review-cli.md:7:- **Source of truth (all paths at the tag, `src/superclaude/cli/review/`):** `__init__.py:19-38` (one loop over eleven module names, `lint_cmd` and `estimate_cmd` among them, that skips any module that is absent; nine are present, so nine leaves are registered); `panel_cmd.py` and `panel.py` (`resolve`, `validate`; unknown template `panel.py:443`; unknown environment `panel.py:606`); `data/review-tiers.default.json` (version `1.4.0`) and `data/review-panel.live7.json`; `merge_cmd.py:36-42,64-70` (`--round` "1 to 4", `--cap` default 4); `ledger.py:63,119-122,140-153` (cap 4, decision rule, round-order and cap errors); `ledger_cmd.py:13,74-109,112-137` (`revise`, `defer`, `verdict`, `capture`); `fixcheck.py:86-169` and `fixcheck_cmd.py`; `safety_cmd.py:24-44` and `safety_route.py`; `manifest_cmd.py:89-289`; `telemetry_cmd.py`, `telemetry.py:339-346`; `cluster_cmd.py:140`, `verify_cmd.py:80`; `superclaude review --help` and the `--help` of each leaf.
    docs/testing/v6.4.0/user/D14-review-cli.md:67:(source: real run at the tag; registration `__init__.py:19-38`)
    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:933:6.1.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:2009:5.0.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
    docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:3487:6.4.0 /tmp/ic641-e2e.N4NbzJ27/upgrade-640/seed-v6.4.0/src/superclaude/__init__.py
    docs/testing/v6.4.1/c-e2e-transcript.txt:933:6.1.0 /tmp/ic641-e2e.jTak7KfS/upgrade-610/seed-v6.1.0/src/superclaude/__init__.py
    docs/testing/v6.4.1/c-e2e-transcript.txt:2009:5.0.0 /tmp/ic641-e2e.jTak7KfS/upgrade-500/seed-v5.0.0/src/superclaude/__init__.py
    docs/testing/v6.4.1/c-e2e-transcript.txt:3487:6.4.0 /tmp/ic641-e2e.jTak7KfS/upgrade-640/seed-v6.4.0/src/superclaude/__init__.py
    docs/testing/v6.4.1/post-release-manifest.json:71:      "paths": "pyproject.toml, src/superclaude/__init__.py, CHANGELOG.md, docs/releases/v6.4.1.md",
    docs/testing/v6.4.1/post-release-report.md:34:2. **Tree equals tag, apart from this run's edits.** The worktree was cut from `origin/integration` at the tag commit, so every scan read the tag. `git show v6.4.1:pyproject.toml` and `__init__.py` both say 6.4.1.
    docs/testing/v6.5.0/post-release-manifest.json:21:  "protected_paths": "pyproject.toml,src/superclaude/__init__.py,CHANGELOG.md,src/superclaude/cli/install_retired_data.py,docs/releases/v6.5.0.md,src/,tests/,.github/,plugins/,scripts/,docs/testing/release/,.dev/",
    docs/testing/v6.5.0/post-release-manifest.json:64:      "paths": "pyproject.toml, src/superclaude/__init__.py, CHANGELOG.md, docs/releases/v6.5.0.md",
    scripts/gen_retired_install_data.py:47:AGENT_EXCLUDE = {"README.md", "__init__.py"}
    scripts/precommit_verify_bare_review_sync.sh:32:  --exclude='__init__.py' \
    scripts/release_prep.py:101:    "src/superclaude/__init__.py",
    scripts/release_prep.py:884:        r'^__version__\s*=\s*"([^"]+)"', get("src/superclaude/__init__.py") or "", re.M
    scripts/release_prep.py:893:        f"pyproject.toml {found[0]}, __init__.py {found[1]}, newest changelog section {found[2]}"
    src/superclaude/agents/rf-qa-qualitative.md:659:12. **Ambient dependency completeness** — For each new function or modified module, verify the task addresses ALL necessary touchpoints — not just the obvious ones. This includes: import statements, `__init__.py` exports, CLI argument parsers, configuration defaults, documentation references, and any registry/dispatch table the module participates in. A function that exists but isn't importable or callable from the entry point is dead code.
    src/superclaude/cli/audit/dead_code.py:30:    "__init__.py",
    src/superclaude/cli/audit/dependency_graph.py:133:            f"{module}/__init__.py",
    src/superclaude/cli/audit/dependency_graph.py:135:            f"src/{module}/__init__.py",
    src/superclaude/cli/audit/reachability.py:344:    Tries both ``module/path.py`` and ``module/path/__init__.py``.
    src/superclaude/cli/audit/reachability.py:352:    # Try as a package __init__.py
    src/superclaude/cli/audit/reachability.py:353:    candidate = source_root / Path(*parts) / "__init__.py"
    src/superclaude/cli/audit/reachability.py:362:    if rel.name == "__init__.py":
    src/superclaude/cli/audit/wiring_config.py:67:        default_factory=lambda: ["test_*.py", "conftest.py", "__init__.py"]
    src/superclaude/cli/eval/commands.py:14:  ``src/superclaude/cli/eval/pty/__init__.py``. The full vendoring
    src/superclaude/cli/eval/commands.py:382:    materialises ``cli/eval/pty/__init__.py``.
    src/superclaude/cli/eval/commands.py:385:    init_file = target / "__init__.py"
    src/superclaude/cli/eval/commands.py:680:only ships ``suite.schema.json`` and an ``__init__.py``; built-in
    src/superclaude/cli/eval/suites/README.md:26:| `__init__.py`         | Exports `SCHEMA_PATH`. Not a manifest.                                                   | Ignored by the glob. |
    src/superclaude/cli/eval/suites/README.md:67:   (would shadow the `__init__.py` convention). Neither is loader-
    src/superclaude/cli/eval/suites/audit_wiring_guard.yaml:57:        - path: workspace/fixture/handlers/__init__.py
    src/superclaude/cli/eval/suites/audit_wiring_guard.yaml:124:        - path: workspace/fixture/handlers/__init__.py
    src/superclaude/cli/install_agents.py:13:_EXCLUDE_FILES = {"README.md", "__init__.py"}
    src/superclaude/cli/install_retired_data.py:66:        "__init__.py": ("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",),
    src/superclaude/cli/install_retired_data.py:77:        "__init__.py": ("ddf24d4b8d613798d7c9b4a618052cc8a2eaa817d6ee81d7bd104ede9c9df811",),
    src/superclaude/cli/install_retired_data.py:86:        "__init__.py": ("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",),
    src/superclaude/cli/review/decide/eval/freeze.py:28:`__init__.py` stubs for the packages, so `import superclaude...` there never reaches the
    src/superclaude/cli/review/decide/eval/freeze.py:462:        text = (pkg / "__init__.py").read_text(encoding="utf-8")
    src/superclaude/cli/review/decide/eval/freeze.py:568:        stub = root / sub / "__init__.py"
    src/superclaude/cli/review/decide/eval/runner.py:185:            and path.name != "__init__.py"
    src/superclaude/cli/review/grader_eval_cmd.py:176:    "src/superclaude/cli/review/grader_eval/__init__.py",
    src/superclaude/cli/swarm/__init__.py:135:# ``commands.py`` does not import from ``__init__.py``, so this is acyclic.
    src/superclaude/cli/swarm/commands.py:4:``__init__.py`` placeholders one at a time as the Phase 2 / Phase 3
    src/superclaude/cli/swarm/commands.py:6:``cli/swarm/__init__.py``;
    src/superclaude/cli/swarm/commands.py:8:``__init__.py`` register them with ``swarm_group.add_command(...)`` so
    src/superclaude/cli/swarm/commands.py:11:    ``__init__.py`` -> ``commands.py`` (one-way).
    src/superclaude/cli/swarm/lenses/__init__.py:5:``cli/swarm/recipes/__init__.py`` in role -- the registry surface is the
    src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:20:| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/config.py`, `scripts/lib/plan.py`, `scripts/lib/rollover.py`, `scripts/lib/items.py`, `scripts/lib/preview.py`, `scripts/lib/__init__.py` | imported by the driver |
    src/superclaude/skills/sc-release-prep-protocol/SKILL.md:32:- Edit and stage only these five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`. A prep may change fewer than five of them and never more. The one other edit is the docs update of Wave 2, which leaves these five untouched.
    src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:17:Made by the writer's `edit` call, which sets the line `version = "X.Y.Z"` in `pyproject.toml` and the line `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py` and leaves a file that already holds `X.Y.Z` as it is.
    src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:41:Proves: `pyproject.toml`, `src/superclaude/__init__.py` and the newest section heading of `CHANGELOG.md` all hold `X.Y.Z`. The detail names the three values it found. Repair: run the writer's `edit` call again, which sets the version in the two files; set the one that differs by hand only when it is the changelog heading.
    src/superclaude/tools/arch_lint.py:29:        --check-contracts src/superclaude/contracts/__init__.py \\
    src/superclaude/tools/arch_lint.py:40:      (canonical in src/superclaude/contracts/__init__.py)
    src/superclaude/tools/arch_lint.py:57:_CANONICAL_RELPATH = Path("src/superclaude/contracts/__init__.py")
    tests/asks/test_failclosed_sentinels.py:189:    (pkg / "__init__.py").write_text("")
    tests/audit/test_benchmark.py:88:            "src/__init__.py",
    tests/audit/test_benchmark.py:252:            if any(f.endswith(p) for p in ("__init__.py", "setup.py", "conftest.py"))
    tests/audit/test_eval_wiring_multifile.py:39:    "src/__init__.py": "",
    tests/audit/test_eval_wiring_multifile.py:63:    "src/handlers/__init__.py": "",
    tests/audit/test_eval_wiring_multifile.py:83:    "src/__init__.py": "",
    tests/audit/test_eval_wiring_multifile.py:113:    "src/steps/__init__.py": "",
    tests/audit/test_eval_wiring_multifile.py:140:    "src/__init__.py": "",
    tests/audit/test_eval_wiring_multifile.py:148:    "src/plugins/__init__.py": """\
    tests/audit/test_monotonicity_halt_F_5_5_5.py:46:# composes sys.path for tests/audit/ (the package has __init__.py
    tests/audit/test_wiring_analyzer.py:215:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_analyzer.py:245:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_analyzer.py:269:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_analyzer.py:287:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_gate.py:68:        assert "__init__.py" in config.exclude_patterns
    tests/audit/test_wiring_gate.py:344:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_gate.py:355:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_integration.py:34:            __init__.py
    tests/audit/test_wiring_integration.py:41:    (pkg / "__init__.py").write_text("")
    tests/audit/test_wiring_integration.py:85:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_integration.py:107:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_integration.py:130:            exclude_patterns=["__init__.py"],
    tests/audit/test_wiring_integration.py:149:        (pkg / "__init__.py").write_text("")
    tests/audit/test_wiring_integration.py:181:            exclude_patterns=["__init__.py"],
    tests/cli/eval/test_ban_import_rule.py:109:    (PROBE_DIR / "__init__.py").write_text("", encoding="utf-8")
    tests/cli/eval/test_ban_import_rule.py:151:    (PROBE_DIR / "__init__.py").write_text("", encoding="utf-8")
    tests/cli/eval/test_doctor.py:138:    (pty / "__init__.py").write_text("")
    tests/cli/reflect/test_cli_smoke.py:232:    (shadow / "__init__.py").write_text("raise SystemExit(7)\n", encoding="utf-8")
    tests/cli/reflect/test_no_nesting_guard.py:29:_REFLECT_PY = sorted(p for p in _REFLECT_PKG.glob("*.py") if p.name != "__init__.py")
    tests/cli/test_coordinator_standing_branch.py:299:    "superclaude/__init__.py": "",
    tests/cli/test_coordinator_standing_branch.py:300:    "superclaude/cli/__init__.py": "",
    tests/cli/test_coordinator_standing_branch.py:303:    "superclaude/cli/engine/__init__.py": "",
    tests/cli/test_install_retired_files.py:383:SKILL_FILES = {"SKILL.md": b"skill\n", "refs/a.md": b"ref a\n", "__init__.py": b""}
    tests/cli/test_install_retired_files.py:650:        if path.name not in {"README.md", "__init__.py"}:
    tests/complexity_facts/test_complexity_facts.py:40:        ("src/superclaude/__init__.py", "superclaude"),
    tests/contracts/test_arch_lint.py:173:        canonical_file=Path("src/superclaude/contracts/__init__.py"),
    tests/docs/test_release_procedure.py:30:    "git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md"
    tests/engine/test_import_boundaries.py:57:    return base.with_suffix(".py").is_file() or (base / "__init__.py").is_file()
    tests/engine/test_worker.py:378:    (where.root / "superclaude" / "__init__.py").write_text(code)
    tests/engine/test_worker.py:398:    (shadow / "__init__.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")
    tests/engine/test_worker.py:434:        (stdlib / "__init__.py").write_text(f"open({str(ran)!r}, 'a').write('x')\n")
    tests/estimate/test_gh_calls.py:20:SKIP = {"__init__.py", "conftest.py"}
    tests/issue_watch/test_module_boundaries.py:280:    (tmp_path / "sub" / "__init__.py").write_text("", encoding="utf-8")
    tests/issue_watch/test_module_boundaries.py:460:    bad = [PurePath("select.py"), PurePath("select/__init__.py")]
    tests/issue_watch/test_no_shell.py:174:            "sub/__init__.py": "",
    tests/recommend/conftest.py:3:Mirrors the ``tests/roadmap/`` CLI-submodule precedent (own ``__init__.py`` +
    tests/release_prep/conftest.py:215:    put("src/superclaude/__init__.py", '__version__ = "6.1.0"\n')
    tests/release_prep/test_check.py:9:    "src/superclaude/__init__.py": '__version__ = "6.2.0"\n',
    tests/release_prep/test_check.py:31:    "src/superclaude/__init__.py",
    tests/release_prep/test_check.py:809:        ("src/superclaude/__init__.py", "# no version here\n"),
    tests/release_prep/test_docs_sync.py:25:    "protect: pyproject.toml,src/superclaude/__init__.py,CHANGELOG.md,"
    tests/review/decide/eval/test_freeze.py:119:    put(pkg / "__init__.py", '__version__ = "9.9.9"\n')
    tests/review/decide/eval/test_freeze.py:259:    assert (f / "superclaude/__init__.py").read_text() != (
    tests/review/decide/eval/test_freeze.py:260:        REAL / "__init__.py"
    tests/review/grader_eval/freeze.json:21:    "src/superclaude/cli/review/grader_eval/__init__.py": "80a55b22866a0d57730969a90de6d083b6ec6d3d58e8800df38fd50a6b7ee499",
    tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json:21:    "src/superclaude/cli/review/grader_eval/__init__.py": "80a55b22866a0d57730969a90de6d083b6ec6d3d58e8800df38fd50a6b7ee499",
    tests/review/test_review_handoff_layers.py:98:        ("decide/__init__.py", "from superclaude.cli.review import handoff"),
    tests/skills/iteration_plan/test_shared_code_import.py:29:    (other / "lib" / "__init__.py").write_text(
    tests/skills/release_testing_fakes.py:421:        "src/superclaude/__init__.py": f'__version__ = "{version}"\n',
    tests/skills/test_release_prep_protocol.py:14:    "src/superclaude/__init__.py",
    tests/skills/test_release_prep_protocol.py:104:        "src/superclaude/__init__.py",
    tests/skills/test_release_prep_recovery.py:357:    paths = "pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py"
    tests/skills/test_release_testing_e2e_install.py:71:        "src/superclaude/skills/__init__.py",
    tests/skills/test_release_testing_protocol.py:64:ALLOWED_SRC_PATH = "src/superclaude/__init__.py"
    tests/swarm/test_bundled_lenses.py:18:    5. The aggregator (``cli/swarm/lenses/__init__.py``) wires each
    tests/swarm/test_bundled_lenses.py:26:to ``recipes/__init__.py``) breaks here in lockstep with the lens
    tests/swarm/test_concurrency_python_only.py:137:    "transports/__init__.py",
    tests/swarm/test_contract_surface.py:92:    ("__init__.py", "CLI"),
    tests/swarm/test_module_shape.py:5:in ``src/superclaude/cli/swarm/__init__.py``.
    tests/swarm/test_module_shape.py:9:    __init__.py, commands.py, config.py, models.py, logging_.py, tmux.py,
    tests/swarm/test_module_shape.py:42:    "__init__.py",
    tests/swarm/test_module_shape.py:76:        "-- restore it or update the role table + cli/swarm/__init__.py docstring."
    tests/swarm/test_module_shape.py:94:    init = target / "__init__.py"
    tests/swarm/test_module_shape.py:97:        "-- subpackage requires __init__.py to be a Python package."
    tests/swarm/test_module_shape.py:110:        f"{undocumented}. Document them in cli/swarm/__init__.py + "
    tests/swarm/test_module_shape.py:121:        if p.is_dir() and p.name != "__pycache__" and (p / "__init__.py").exists()
    tests/swarm/test_module_shape.py:126:        "Document it in cli/swarm/__init__.py + SWARM_ONLY_PACKAGES."
    tests/swarm/test_no_claude_isms.py:44:    ("__init__.py", "CLI"),
    tests/swarm/test_no_external_frameworks.py:185:    ``swarm/__init__.py``.  Replace each triple-quoted span with
    tests/swarm/test_normalizer_strategy.py:301:    dict in ``recipes/__init__.py`` for the bundled lenses; this test
    tests/swarm/test_recipe_custom_py.py:4:surface that T04.09 lands on top of the T04.02 ``__init__.py`` re-export
    tests/swarm/test_recipe_custom_py.py:322:    (decoy_dir / "__init__.py").write_text("", encoding="utf-8")
    tests/swarm/test_recipe_registry.py:115:    # __init__.py docstring).
    tests/swarm/test_t2_env_contract.py:372:    (broken / "__init__.py").write_text('raise ImportError("stand-in: no package")\n')
    tests/swarm/test_transport_protocol.py:5:``src/superclaude/cli/swarm/transports/__init__.py`` is the strategy
    tests/swarm/test_validate_all_lenses.py:17:(see ``cli/swarm/lenses/__init__.py``); T02.23 replaces those with
    tests/swarm/test_validate_all_lenses.py:586:    (``cli/swarm/lenses/__init__.py``); T02.23 replaces the placeholders
    tests/sweep/test_classify.py:3132:    contracts = _class_names(root / "src/superclaude/contracts/__init__.py")
    tests/sweep/test_cli_registration.py:8:because ``superclaude/cli/__init__.py`` imports ``main`` and ``main`` reads ``sweep_group`` at
    tests/troubleshoot/backtest/schemas/__init__.py:7:filesystem-relative path tricks (mirrors ``src/superclaude/cli/eval/schemas/__init__.py``).
    tests/unit/test_cli_install.py:63:README.md __init__.py audit-analyzer.md audit-comparator.md audit-consolidator.md
    tests/unit/test_cli_install.py:103:README.md __init__.py adversarial.md agent.md analyze.md auggie-review.md
    tests/unit/test_cli_install.py:114:CODEGRAPH.md HOW-WE-WORK.md PRINCIPLES.md RESEARCH_CONFIG.md RULES.md __init__.py
    tests/unit/test_cli_install.py:119:__init__.py deep_research_workflows.md release-spec-template.md tdd_template.md
    tests/unit/test_cli_install.py:124:README.md __init__.py auggie-projects.txt.example hooks.json
    tests/unit/test_cli_install.py:156:README.md __init__.py clean_command_names.py ic session-init.sh
    tests/unit/test_cli_install.py:161:__init__.py ccsession-tag/MODEL-TIERS.md ccsession-tag/README.md
    tests/unit/test_cli_install.py:167:confidence-check/__init__.py confidence-check/confidence.ts
    tests/unit/test_cli_install.py:169:sc-adversarial-protocol/__init__.py sc-adversarial-protocol/refs/agent-specs.md
    tests/unit/test_cli_install.py:183:sc-cleanup-audit-protocol/SKILL.md sc-cleanup-audit-protocol/__init__.py
    tests/unit/test_cli_install.py:194:sc-cli-eval-protocol/SKILL.md sc-cli-eval-protocol/__init__.py
    tests/unit/test_cli_install.py:240:sc-reflect-protocol/__init__.py sc-reflect-protocol/refs/cost-profile.yaml
    tests/unit/test_cli_install.py:252:sc-release-split-protocol/__init__.py
    tests/unit/test_cli_install.py:260:sc-task-protocol/__init__.py sc-troubleshoot-protocol/SKILL.md
    tests/unit/test_cli_install.py:279:sc-validate-tests-protocol/SKILL.md sc-validate-tests-protocol/__init__.py
    tests/unit/test_cli_install.py:360:    located = Path(dist.locate_file("superclaude/__init__.py")).resolve()
    tests/unit/test_cli_install.py:361:    assert located == PKG / "__init__.py", (located, PKG)
    tests/unit/test_cli_install.py:742:        assert (PKG / "__init__.py").is_file()

## git grep -n -F 'finding-profile.md' -- . ':!.dev' ':!.claude-audit'

    tests/unit/test_cli_install.py:192:sc-cleanup-audit-protocol/templates/finding-profile.md
