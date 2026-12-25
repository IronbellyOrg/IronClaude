# Group 02: Scripts (Pass 3)

**Status**: Complete
**Files in group**: 47   **Profiled**: 31   **Sampled / directory-assessed**: 0 (16 more carried over from Pass 2 as auto-KEEP lines)
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Deep

Search scope used for every reference count below: `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `skills/`, `agents/`, `commands/`, `.github/`, plus `Makefile`, `.pre-commit-config.yaml`, `pyproject.toml`, `package.json`, `update.sh`, the root `*.md` files and `.claude/settings.json`. `.dev/` was not searched.

## Profiles

### A. `scripts/` files not profiled in Pass 2 (25)

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `scripts/README.md` | Folder note. Lines 3-11 say this fork is not published to PyPI; lines 13-36 are generic build, import and token advice. | Doc | `docs/developer-guide/release-procedure.md:22`, `:277` (both cite lines 3-11) | `src/superclaude/scripts/README.md` (overlap 10% by the `same-name-pairs.md` table versus root README; the two script READMEs describe different folders) | No | Yes, as the cited source for "no PyPI" | **FLAG**: it names none of the 31 other files in the folder, and lines 20-36 are leftovers of the retired publishing flow. Action: keep lines 3-11 (cited by line number), replace the rest with a one-line-per-script index. Settles it: owner says whether a folder index is wanted. |
| `scripts/apply_org_rulesets.py` | Renders the three rule files in `.github/rulesets/` for one repo, dry-runs, and creates them only with `--apply --confirm <digest>`. | Python CLI tool | `scripts/staging_parity.py:142` (loaded by file path), `tests/org_rulesets/conftest.py`, `docs/developer-guide/branch-protection.md` (8 mentions) | `staging_parity.py` reuses it, no copy. Imports `superclaude.cli.branch_roles.roles` (line 27) instead of copying branch names | No | Yes (tests, docs, sibling script) | **KEEP** |
| `scripts/ci_selection.py` | Picks, shards and checks the CI test files (8 subcommands). | Python CLI tool | `.github/workflows/test.yml:48,53,97,102,136,215,294,421`, `Makefile:21-23,28` | None | No | Yes, CI and Makefile | **KEEP** |
| `scripts/complexity_facts.py` | Read-only facts about closed issues and their pull requests for the complexity framework. | Python CLI tool | `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-*.md` (6 files) | Imports `branch_roles.roles` (line 28), no copy | No | Yes (tests, docs); no Makefile or CI caller | **KEEP** |
| `scripts/complexity_manifest_check.py` | Read-only check of the private complexity test-set manifest. | Python CLI tool | `tests/complexity_facts/test_complexity_manifest_check.py`, `docs/reference/complexity-*.md` | None | No | Yes (tests, docs); hand-run only | **KEEP** |
| `scripts/dependency_baseline.txt` | Allow-list of package names for `make verify-deps`. | Data | `scripts/verify_deps.py:25`, `.github/workflows/test.yml:80,254` | None | No | Yes: `test.yml:258` runs `make verify-deps` | **KEEP** |
| `scripts/gen_retired_install_data.py` | Generates `src/superclaude/cli/install_retired_data.py` from release tags; `--check` compares only. | Python generator | `scripts/release_prep.py:58`, `src/superclaude/cli/install_retired_data.py:3`, `src/superclaude/cli/install_retired_files.py:10`, `tests/cli/test_install_retired_files.py` | None | No | Yes | **KEEP** |
| `scripts/githubhttps.sh` | Rewrites the user's global git config to use HTTPS for GitHub, then probes an unrelated third-party repo. | Shell, one-off | Pattern `githubhttps`: 0 hits in the scope above | None | n/a | No | **DELETE**: already tracked in Pass 1 (DELETE). Re-confirmed here: 0 references; not importable; no entry point; `Makefile`, CI and `.pre-commit-config.yaml` name scripts one by one and none names this; it is a personal one-off, so no successor is needed. Not verified: whether `pyproject.toml` packages root `scripts/` (the package lives under `src/`). |
| `scripts/merged_pr_log_orca_automation.md` | Written definition of a scheduled job that runs `merged_pr_log.py`; "not switched on". | Doc (job definition) | `tests/merged_pr_log/test_merged_pr_log.py:778` | `worktree_cleanup_orca_automation.md`: about 40% (estimated by reading), same template | No | Pinned by a test | **KEEP** |
| `scripts/precommit_block_claude_mirrors.sh` | Refuses a commit that stages `.claude/{skills,agents,commands,hooks,templates}`. | Shell, pre-commit hook | `.pre-commit-config.yaml:144`, `docs/dev/sync-discipline.md:95`, `docs/dev/migration-skill.md:44` | None | No | Yes | **KEEP** (it is the on-disk detector for repo rule 1) |
| `scripts/precommit_dev_evidence_guard.sh` | Runs `superclaude evidence check --staged` from the checkout's own `.venv`. | Shell, pre-commit hook | `.pre-commit-config.yaml:154`, `tests/evidence/test_precommit_hook.py:15` | CI runs the same command over a range (`test.yml:384`); the script is a thin wrapper, not a copy | No | Yes | **KEEP** |
| `scripts/precommit_verify_bare_review_sync.sh` | Diffs `src/superclaude/skills/sc-bare-review/` against the local `.claude/` copy when that skill is staged. | Shell, pre-commit hook | `.pre-commit-config.yaml:169`, `docs/dev/migration-skill.md:80` | `make verify-sync` (`Makefile:191`, run by `test.yml:266`) does this for every skill; this script is the same check for one skill, by its own header (lines 9-12) | Functionally yes, by `make verify-sync` | Yes | **FLAG**: one-skill special case written for a migration ("MIG-001 / T08.04", line 2); the skill folder now holds one file (`SKILL.md`). Action: if that migration is closed, drop the hook entry, the script and the doc line together. Settles it: owner confirms the migration status. |
| `scripts/reflect_cluster_pairs.py` | Writes and scores a 50-pair check sheet for the reflect clustering ("Stage 0 exit"). | Python one-stage tool | `tests/review/test_reflect_cluster_pairs.py:14` only | Loads `reflect_stage0a_replay.py` by path (line 78), reuses `superclaude.cli.review` | Unknown | Tests only | **FLAG** (family, see findings) |
| `scripts/reflect_shadow_exit.py` | Aggregates 20 "shadow" reflect runs for the "Stage 2 exit". | Python one-stage tool | `tests/cli/reflect/test_shadow_exit_script.py:19`, `tests/skills/test_decide_pipeline_suite.py:718` (a constants list) | Loads `reflect_verdict_replay.py` by path (line 64) | Unknown | Tests only | **FLAG** (family) |
| `scripts/reflect_stage0a_replay.py` | Replays recorded reviewer cards under `.dev/reflect` and writes a report ("Stage 0a"). | Python one-stage tool | `scripts/reflect_cluster_pairs.py:78`, `tests/review/test_reflect_stage0a_replay.py:13` | See above | Unknown | Tests and one sibling | **FLAG** (family) |
| `scripts/reflect_verdict_replay.py` | Replays recorded reflect contracts through `derive_verdict` ("Stage 2 entry check"). | Python one-stage tool | `scripts/reflect_shadow_exit.py:64`, `tests/cli/reflect/test_verdict_replay_script.py:13` | See above | Unknown | Tests and one sibling | **FLAG** (family) |
| `scripts/release_prep.py` | Read-only release-prep checks (`propose`, `check`). | Python CLI tool | `src/superclaude/skills/sc-release-protocol/scripts/release.sh:443`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:235`, `promote.sh:118`, `src/superclaude/commands/release-prep.md:44` | Holds its own copy of the branch-name rules; `tests/release_prep/test_parity.py` (exists) keeps the copies equal (`docs/developer-guide/release-pipeline.md:40`) | No | Yes | **KEEP** (guarded duplicate, intended) |
| `scripts/release_prep_write.py` | Writer for the fixed release-prep edits and the two commits. | Python CLI tool | `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:25,58`, `refs/prep-items.md:3` | Imports `release_prep.py` by name, no copy | No | Yes | **KEEP** |
| `scripts/ruff.sh` | Runs ruff at the version in `.ruff-version`. | Shell launcher | `Makefile:3`, `.pre-commit-config.yaml:131`, `test.yml:237,241`, `CONTRIBUTING.md:39-40` | None | No | Yes | **KEEP** |
| `scripts/run_swarm_real_e2e.sh` | Loads the proxy settings file, probes the proxy, then runs the paid real swarm test. | Shell runner | `tests/swarm/test_e2e_real_proxy.py:19` (docstring only) | `swarm_env_readiness.sh`: about 5% (estimated by reading), both loop over model slots 1 to 9 | No | Hand-run only | **FLAG**: line 20 hard-codes `/config/.aienv`, while its own test says `~/.aienv` (`tests/swarm/test_e2e_real_proxy.py:6`), as do `docs/swarm/wizard-guide.md:141` and `src/superclaude/scripts/ic:38`. On a host whose home is not `/config` the script stops at line 26. Action: use `${AIENV:-$HOME/.aienv}` as `ic` does. Settles it: owner confirms which path is right. |
| `scripts/staging_parity.py` | Read-only comparison of the staging branch with development and release. | Python CLI tool | `tests/identity/conftest.py`, `docs/testing/v6.4.0/sysop/E18-staging-parity.md` | Reuses `apply_org_rulesets.py` and `branch_roles.roles` | No | Yes (tests, docs) | **KEEP** |
| `scripts/swarm_env_readiness.sh` | Checks Python, uv, three packages, tmux and the proxy variables before a swarm run. | Shell preflight | `docs/swarm/env-readiness.md:10,25,155,171`, `docs/designs/sc-release-testing.md:645`; 0 hits in `tests/` | Restates the CLI's variable rules by hand: line 39 `T2_MODEL_MAX_SLOTS=9` and line 40 mirror `src/superclaude/cli/swarm/config.py:64` and `:58` | No | Doc-named, hand-run | **FLAG**: a hand-kept copy of the CLI's environment rules with no test tying the two. Action: add one test that compares the script's two constants with `config.py`, or have the script ask the CLI. Not verified: the `read_env()` function the script says it mirrors (line 104). |
| `scripts/verify_deps.py` | Compares installed package names with the allow-list. | Python check | `Makefile:410`; CI through `test.yml:258` | None | No | Yes | **KEEP** |
| `scripts/worktree_cleanup_PROVENANCE.md` | Licence and source record for the cleanup script. | Doc (legal record) | `scripts/worktree_cleanup.py:6`, `tests/worktree_cleanup/test_runner.py:1198` | None | No | Yes | **KEEP** |
| `scripts/worktree_cleanup_orca_automation.md` | Written definition of the daily cleanup job; "not switched on". | Doc (job definition) | `tests/worktree_cleanup/test_automation_definition.py:12`, `docs/user-guide/commands.md:972`, `docs/designs/issue-closeout-coordinator-route.md:113` | `merged_pr_log_orca_automation.md`: about 40% (estimated by reading) | No | Pinned by a test | **KEEP** |

### B. `src/superclaude/scripts/`, `plugins/superclaude/scripts/`, docs shell scripts (6)

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `src/superclaude/scripts/__init__.py` | Empty package marker. | Python marker | Needed by `src/superclaude/cli/ic.py:13` and `tests/cli/test_ic_launcher.py:22` (resource lookup of `superclaude.scripts`) | Plugin copy IDENTICAL (0 lines) | No | Yes | **KEEP** |
| `src/superclaude/scripts/ic` | Bash launcher that starts `claude` with model aliases read from `~/.aienv`. | Shell, shipped | `pyproject.toml:67` (entry `ic`), `src/superclaude/cli/ic.py:13`, `tests/cli/test_ic_launcher.py`, `tests/unit/test_cli_install.py:165,915-916` | No plugin copy | No | Yes | **KEEP** |
| `src/superclaude/scripts/session-init.sh` | Session-start banner: git status count and three fixed lines. | Shell hook | `src/superclaude/hooks/hooks.json:8`, `src/superclaude/cli/install_hooks.py:32,104,185,276,600`, `Makefile:160-161`, `tests/unit/test_cli_install.py:165,987,992`, `tests/cli/test_install_hooks.py:114` | Plugin copy IDENTICAL (30 lines, computed) | No | Yes | **MOVE** to `src/superclaude/hooks/scripts/`: it is the only hook script outside that folder, and that costs a separate list (`install_hooks.py:104`), a separate locate function (`:600`) and a separate Makefile copy step (`:160-161`). References to update: those lines, the four test lines above, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1596`, `docs/developer-guide/technical-architecture.md:70`. |
| `plugins/superclaude/scripts/session-init.sh` | Plugin copy of the banner script. | Shell, mirror | `tests/unit/test_cli_install.py:407` (file list) | IDENTICAL to the `src` file | No | Not run: the plugin's own `plugins/superclaude/hooks/hooks.json:8` calls `~/.claude/hooks/session-init.sh`, the installed copy, not this file | **KEEP** until the plugin-mirror decision (Group 03). New relation: Pass 1's reference (`hooks.json:8`) does not point at this file. |
| `docs/testing/release/e2e-install.sh` | The shared install and upgrade test (scenarios U1-U3, A1-A4, INSTALL), with candidate and baseline as arguments. | Shell test script (546 lines) | `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh:187`, `tests/skills/test_release_testing_e2e_install.py:23`, `docs/testing/release/XC-cross-cutting.md:76-217`, `docs/testing/release/README.md:14,108` | Successor of the five `c-e2e-run.sh` files (see matrix) | No, it is the successor | Yes | **KEEP**. Note: header lines 3-4 name `v6.0.0/c-e2e-run.sh` as its origin; the archive fallback it carries first appears in the later versions. Wording only. |
| `docs/designs/issue-881-run-evidence-handover/archive-workspace.sh` | Prints "replaced, use `/sc:worktrees archive`" and exits 1. | Shell notice stub (6 lines) | `tests/commands/test_worktrees_command.py:339` (runs it) | Real work is in `scripts/worktree_cleanup.py` | It is the pointer to the successor | Pinned by a test | **KEEP** |

### C. Already profiled in Pass 2 (16, not re-audited)

- `scripts/ab_test_workflows.py`: auto-KEEP: profiled in Pass 2 (FLAG).
- `scripts/analyze_workflow_metrics.py`: auto-KEEP: profiled in Pass 2 (FLAG).
- `scripts/build_superclaude_plugin.py`: auto-KEEP: profiled in Pass 2 (FLAG, broken refs). New relation: it is the only thing that would copy `src/superclaude/scripts/` into the plugin (line 76), and it cannot run, so the plugin `scripts/` folder is hand-kept: it lacks `ic` and `README.md` (3 files versus 5).
- `scripts/cleanup.sh`: auto-KEEP: profiled in Pass 2 (DELETE). New relation: `Makefile:73-78` (`make clean`, 4 commands) is a strict subset of what this script removes; the script also deletes every `*.bak` and `*.backup` file in the tree (lines 69-70), which `make clean` does not.
- `scripts/merged_pr_log.py`: auto-KEEP: profiled in Pass 2 (KEEP).
- `scripts/reflect_consumer_inventory.py`: auto-KEEP: profiled in Pass 2 (FLAG). New relation: it belongs with the four reflect scripts flagged above; decide all five together.
- `scripts/worktree_cleanup.py`: auto-KEEP: profiled in Pass 2 (KEEP). New relation: `src/superclaude/cli/evidence/secrets.py:38` holds a declared copy of its `SECRET_CONTENT_RES` list (`scripts/worktree_cleanup.py:2759`); `tests/evidence/test_redaction.py:53` compares the two, so the duplicate is guarded.
- `src/superclaude/scripts/README.md`: auto-KEEP: profiled in Pass 2 (FLAG).
- `src/superclaude/scripts/clean_command_names.py`: auto-KEEP: profiled in Pass 2 (FLAG).
- `plugins/superclaude/scripts/__init__.py`: auto-KEEP: profiled in Pass 2 (KEEP).
- `plugins/superclaude/scripts/clean_command_names.py`: auto-KEEP: profiled in Pass 2 (FLAG).
- `docs/testing/v5.0.0/c-e2e-run.sh`, `v6.0.0`, `master-51f0c9a1`, `v6.4.0`, `v6.4.1` (5 files): auto-KEEP: profiled in Pass 2 (KEEP, frozen run records). New relation: see the matrix. No file under `src/` names `c-e2e-run.sh` (count 0), so no skill will copy it for the next release; the lineage is closed.

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| `docs/testing/v6.4.0/c-e2e-run.sh` | `docs/testing/v6.4.1/c-e2e-run.sh` | 92% (computed, 45 lines differ) | v6.4.1 changes the tag, adds scenario 5 (upgrade from 6.4.0) and a guard on the printed `rm` lines | KEEP both as frozen records (Pass 2); no further copies |
| `docs/testing/master-51f0c9a1/c-e2e-run.sh` | `docs/testing/v6.4.0/c-e2e-run.sh` | 81% (computed) | Commit anchor versus tag; same four scenarios | KEEP both (Pass 2) |
| `docs/testing/master-51f0c9a1/c-e2e-run.sh` | `docs/testing/v6.4.1/c-e2e-run.sh` | 78% (computed) | As above plus scenario 5 | KEEP both |
| `docs/testing/v6.0.0/c-e2e-run.sh` | `docs/testing/master-51f0c9a1/c-e2e-run.sh` | 48% (computed) | Master adds the archive fallback, a second upgrade scenario and shared `seed_release` / `upgrade_to_tag` functions | KEEP both |
| `docs/testing/v6.0.0/c-e2e-run.sh` | `v6.4.0` / `v6.4.1` | 45% / 43% (computed) | Same as the row above | KEEP |
| `docs/testing/v5.0.0/c-e2e-run.sh` | each of the other four | 19%, 13%, 12%, 12% (computed) | A different, 71-line script: hard-coded `/home/coder` paths, two scenarios, deletes its root on exit | KEEP (Pass 2) |
| `docs/testing/v6.4.1/c-e2e-run.sh` | `docs/testing/release/e2e-install.sh` | about 15 to 20% (estimated by reading) | Shared: the claude-binary pin loop, `run` under `env -i`, `wait_claude`, `mkenv`, the before/after home check. `e2e-install.sh` takes the versions as arguments, asserts results, adds four adversity scenarios | KEEP: `e2e-install.sh` is canonical and the only one wired to code |
| `plugins/superclaude/scripts/session-init.sh` | `src/superclaude/scripts/session-init.sh` | 100% (computed) | None | `src` is canonical; plugin copy follows the Group 03 decision |
| `plugins/superclaude/scripts/clean_command_names.py` | `src/superclaude/scripts/clean_command_names.py` | 100% (computed) | None | Already tracked in Pass 2 (retire both) |
| `plugins/superclaude/scripts/__init__.py` | `src/superclaude/scripts/__init__.py` | 100% (computed, both empty) | None | KEEP |
| `scripts/merged_pr_log_orca_automation.md` | `scripts/worktree_cleanup_orca_automation.md` | about 40% (estimated by reading) | Same headings and the same "precheck shape" paragraph and command frame; different job, variables and rollout steps | KEEP both: each is pinned by its own test |
| `scripts/cleanup.sh` | `Makefile:73-78` (`clean`) | `make clean` is a subset | See section C | Already tracked in Pass 2 |
| `scripts/precommit_verify_bare_review_sync.sh` | `Makefile:191` (`verify-sync`) | Same check, one skill versus all | Pre-commit speed versus full sweep | FLAG (above) |
| `scripts/swarm_env_readiness.sh` | `src/superclaude/cli/swarm/config.py:58,64` | Two constants and the variable rules restated | Shell versus Python, no parity test | FLAG (above) |
| `scripts/worktree_cleanup.py:2759` | `src/superclaude/cli/evidence/secrets.py:38` | One list copied | Guarded by `tests/evidence/test_redaction.py:53` | KEEP |
| `scripts/release_prep.py` (name rules) | `src/superclaude/cli/branch_roles.py`, `release.sh` | Rule copy | Guarded by `tests/release_prep/test_parity.py` | KEEP |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- `scripts/githubhttps.sh`: DELETE. Already tracked in Pass 1; 0 references re-confirmed.
- `src/superclaude/scripts/session-init.sh`: MOVE to `src/superclaude/hooks/scripts/`; removes three special cases (`install_hooks.py:104`, `:600`, `Makefile:160-161`).
- `scripts/run_swarm_real_e2e.sh`: FLAG. Settings file path `/config/.aienv` (line 20) disagrees with `~/.aienv` in its own test, the swarm guide and `ic`.
- `scripts/swarm_env_readiness.sh`: FLAG. Untested hand copy of the CLI's environment rules.
- `scripts/precommit_verify_bare_review_sync.sh`: FLAG. One-skill duplicate of `make verify-sync`, written for a migration.
- `scripts/reflect_cluster_pairs.py`, `reflect_shadow_exit.py`, `reflect_stage0a_replay.py`, `reflect_verdict_replay.py`: FLAG as one family with `reflect_consumer_inventory.py` (Pass 2). Each serves one named rollout stage of the reflect panel, reads recorded runs under `.dev/reflect`, and is named by its own test and a sibling only: patterns `stage0a|shadow[_-]exit|cluster[_ -]pairs|verdict[_ -]replay` (case-insensitive) give 0 hits in `docs/`, `src/` and `Makefile`. Action: owner says which stages are closed; delete each closed stage's script with its test. They reuse `superclaude.cli.review` and `superclaude.cli.reflect` code and copy nothing.
- `scripts/README.md`: FLAG. Indexes none of the folder's scripts; lines 20-36 are publishing-era leftovers.
- No CONSOLIDATE: no pair in this group is a live duplicate that should be merged. The `c-e2e-run.sh` copies are frozen records already replaced by one script.

Answers to the group questions, in short:
- Scripts with no caller in Makefile, CI, pre-commit, commands, skills or tests: `githubhttps.sh` and `cleanup.sh` (tracked), `swarm_env_readiness.sh` (docs only), `run_swarm_real_e2e.sh` (a docstring only), `ab_test_workflows.py` and `analyze_workflow_metrics.py` (tracked).
- Scripts called only by their own tests: the five `reflect_*.py`, `complexity_facts.py`, `complexity_manifest_check.py`, `merged_pr_log.py`, `staging_parity.py`, `apply_org_rulesets.py` (the last four are also described in docs).
- Shipped commands and skills that need a repo-root script the installer does not ship: `/sc:worktrees` (`src/superclaude/commands/worktrees.md:49,56`), `/sc:release-prep` (`release-prep.md:44`, `sc-release-prep-protocol/SKILL.md:25,58`), `release.sh:443`, `common.sh:235`, and `run-test.sh:187` for `docs/testing/release/e2e-install.sh`. Each one checks for the file and stops with a clear message, so this is a stated limit ("runs only inside an IronClaude checkout"), not a defect. None uses a `src/superclaude/...` path, so repo rule 3 is not broken.
- No repo-rule violation found in the group's files.

## Broken References Found

New in this pass: none.

Already tracked in Pass 2, seen again:
- `scripts/build_superclaude_plugin.py:18` -> `plugins/superclaude/manifest/` (Glob `plugins/superclaude/manifest/*`: 0 files).
- `scripts/cleanup.sh:99` -> `scripts/validate_pypi_ready.py` (not in the `scripts/**` listing).

## Remaining / Not Audited

- The 13 Python scripts in table A were read for their header and imports only (first 20 to 30 lines), not their full bodies. Their "what it does" lines come from their own docstrings.
- `.dev/` was not searched, so whether the reflect rollout stages are finished is not known from this pass.
- `pyproject.toml` packaging rules were not read; "root `scripts/` is not shipped" rests on the package living under `src/` and on the commands' own "checkout only" guards.
- The `read_env()` function that `swarm_env_readiness.sh` says it mirrors was not opened; only the two constants were checked.
- The overlap figures marked "estimated by reading" were not measured with a diff tool (no shell available).
- `master-51f0c9a1/c-e2e-run.sh` and `v6.4.0/c-e2e-run.sh` were read for their first 60 and 40 lines; the rest relies on the computed table.

## Summary
- DELETE: 1 | CONSOLIDATE: 0 | MOVE: 1 | FLAG: 8 | KEEP: 21 | Broken references: 0
- Plus 16 files carried from Pass 2 unchanged (auto-KEEP lines in section C). The DELETE is a re-confirmation of a Pass 1 finding, not a new one.

## Notes

- Three places name the proxy settings file and they do not agree: `/config/.aienv` (`scripts/run_swarm_real_e2e.sh:20`), `$HOME/.aienv` (`src/superclaude/scripts/ic:38`) and `~/.aienv` (both automation definitions, line 22).
- The two guarded duplicates (`SECRET_CONTENT_RES`, the release-prep name rules) are the pattern to follow: a script that must run without the project environment keeps a copy, and a test compares the copies. `swarm_env_readiness.sh` is the one copy in this group without such a test.
