# Batch 07 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 07

## Checks shared by every profile (cited below by name)

- **LIVE grep**: pattern `testing/v6\.4\.0|testing/v5\.0\.0|testing/v6\.0\.0` over `src/ tests/ scripts/ plugins/ skills/ agents/ .github/`. Result: 7 hits, all in `tests/`, none naming a file of this batch (`tests/pr_submit/fixtures/cosmos-pr377-late-comment.json:31,44,55,75`, `tests/skills/test_model_alias_policy.py:378`, `tests/skills/test_release_testing_run_test.py:76,84`).
- **DOCS grep**: the same pattern plus `v5\.0\.0/user/` over `docs/`, manifests excluded. Hits are cited per file.
- **GUIDE grep**: pattern `v6\.4\.0/(user|sysop)|(user|sysop)/[DE]\d\d-[a-z-]+\.md` over `src tests docs scripts plugins .github`. 361 hits in 58 files. For the v6.4.0 guides, every hit outside `docs/testing/v6.4.0/` names a `master-51f0c9a1` or `v5.0.0` guide. The same guide names grepped over `docs/testing/v6.4.1/**` and `docs/testing/v6.5.0/**`: 0.
- **CI grep**: pattern `v6\.4\.0|v5\.0\.0|v6\.0\.0|c-e2e-run|docs/testing` over `Makefile`, `package.json`, `.pre-commit-config.yaml`, `.github/**`, `scripts/**`, `Dockerfile*`, `docker-compose*`. Result: 3 hits, none for this batch (`scripts/gen_retired_install_data.py:13-14` is a tag name in a usage line; `scripts/release_prep.py:115` names `docs/testing/release/`).
- **Retention policy** (the written decision to keep these folders):
  - `docs/testing/v6.4.0/README.md:5`: "a deliberate, one-time output of the older skill; the older guide folders stay as history".
  - `docs/testing/release/README.md:90`: "The old guides are history and are never edited."
  - `docs/testing/release/e2e-install.sh:4`: the v6.0.0 script "is the record of a finished run and stays as it is".
  - `CHANGELOG.md:227`: "Breaking: /sc:post-release no longer writes hand-test guides".
- **Current version**: `pyproject.toml:7` reads `version = "6.5.0"`.
- **`.dev/`** was not used as evidence. My first grep accidentally included it; those hits were discarded.

## Profiles

### `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-test guide for release 5.0.0 covering three command groups: `superclaude prd`, `superclaude cli-portify` and `superclaude cleanup-audit` (15 steps, three cost tiers). |
| **Nature** | doc (version-pinned test record) |
| **References** | Pattern `v5\.0\.0/user/D1[35]\|D13-prd-portify` over `src tests docs scripts plugins .github`: `docs/testing/v5.0.0/README.md:47`; `docs/testing/v5.0.0/post-release-manifest.json:767,809,823,1263`; `docs/testing/master-51f0c9a1/user/D13-cleanup-audit-swarm-wizard.md:5`; `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md:7`. No `reuse:` line in `docs/testing/release/` names it. |
| **CI/CD usage** | None (CI grep: 0 hits for this file). |
| **Superseded by / duplicates** | The cleanup-audit part is superseded by `docs/testing/master-51f0c9a1/user/D13-cleanup-audit-swarm-wizard.md` and then `docs/testing/v6.4.0/user/D13-cleanup-audit-swarm-wizard.md`. The `prd` and `cli-portify` parts have no successor because the commands were removed. |
| **Risk notes** | Removing it breaks the "supersedes" pointers in the two later D13 guides, four entries of the v5.0.0 manifest and the README table row. No runtime, CI or test impact. |
| **Recommendation** | KEEP — STALE — it describes commands that no longer exist, but it is labelled 5.0.0 throughout and the retention policy keeps old guides unedited as history. |
| **Verification notes** | Read the whole file (538 lines). Claims checked against the current tree: (1) `src/superclaude/cli/prd/`, `cli_portify/` and `cleanup_audit/` do not exist (Glob `src/superclaude/cli/{prd,cli_portify,cleanup_audit,pipeline,roadmap,sprint}/**` returns only `pipeline/`): FALSE today. (2) No `prd`, `cli-portify` or `cleanup-audit` group is registered in `src/superclaude/cli/main.py` (the 16 `main.add_command` lines, 570-631): FALSE today. (3) `docs/getting-started/upgrading.md:533` confirms the three groups are "Removed". (4) `src/superclaude/cli/pipeline/process.py` exists: TRUE. (5) `docs/releases/v5.0.0.md` exists: TRUE. `docs/testing/v6.0.0/audit.log:20` already records that the v5.0.0 guides D10, D11 and D13 "describe removed commands". The Pass 1 note holds. |

### `docs/testing/v5.0.0/user/D15-eval-harness.md`

| Field | Value |
|-------|-------|
| **What it does** | Hand-test guide for release 5.0.0 covering `superclaude eval` (list, describe, doctor, run) and the `/sc:cli-eval` command. |
| **Nature** | doc (version-pinned test record) |
| **References** | Same pattern as D13: `docs/testing/v5.0.0/README.md:49`; `docs/testing/v5.0.0/post-release-manifest.json:781,1265`; `docs/testing/v6.0.0/post-release-manifest.json:1028`; `docs/testing/master-51f0c9a1/post-release-manifest.json:1756`; `docs/testing/v6.4.0/post-release-manifest.json:2131`; `docs/testing/master-51f0c9a1/user/D11-eval-harness.md:5`; `docs/testing/v6.4.0/user/D11-eval-harness.md:5`. No `reuse:` line names it. |
| **CI/CD usage** | None (CI grep: 0 hits). |
| **Superseded by / duplicates** | `docs/testing/master-51f0c9a1/user/D11-eval-harness.md`, then `docs/testing/v6.4.0/user/D11-eval-harness.md` (line 5 of each says it supersedes this file). |
| **Risk notes** | Removing it breaks the "supersedes" lines of two later guides and entries in four manifests. No runtime, CI or test impact. |
| **Recommendation** | KEEP — STALE — the commands still exist but the suite list and line numbers are those of 5.0.0; it is kept as history under the retention policy. |
| **Verification notes** | Read the whole file (563 lines). Claims checked: (1) `superclaude eval` is still registered (`src/superclaude/cli/main.py:570`): TRUE. (2) The stand-in executor `_NullLifecycleExecutor` still exists, now at `src/superclaude/cli/eval/commands.py:1363` (guide says 1357-1405): TRUE in substance. (3) The 17-suite list: FALSE today. `src/superclaude/cli/eval/suites/*.yaml` still holds 17 files, but `tasklist_deterministic_shape` and `workflow_vs_task_builder` are gone and `workflow_after_merge_rule` and `workflow_simple_plan_grading` are new. (4) `docs/eval/scratch-roots.md` exists: TRUE. The Pass 1 note is slightly incomplete: besides the master manifest, it is cited by two later guides and three more manifests. |

### `docs/testing/v6.0.0/c-e2e-run.sh`

| Field | Value |
|-------|-------|
| **What it does** | The install test script that was run for tag v6.0.0: new-user install, upgrade from a genuine 5.0.0, and `./update.sh` from a clone, each in a throwaway home under `/tmp`. It ends `RESULT: GREEN` or `RESULT: RED`. |
| **Nature** | script (one-time artifact kept as the record of a finished run) |
| **References** | Pattern `testing/v6\.0\.0/c-e2e\|c-e2e-run` over `docs/`: `docs/testing/release/e2e-install.sh:4`; `docs/designs/sc-release-testing.md:202,223`; `docs/testing/v6.0.0/README.md:12,18`; `docs/testing/v6.0.0/post-release-report.md:127,189`; its own usage line 14. |
| **CI/CD usage** | None (CI grep: 0 hits for `c-e2e-run`). |
| **Superseded by / duplicates** | `docs/testing/release/e2e-install.sh`, which says at lines 3-6 that it is "one parametrised copy" of this file. Later per-release copies: `docs/testing/v6.4.0/c-e2e-run.sh` and `docs/testing/v6.4.1/c-e2e-run.sh`. |
| **Risk notes** | Removing it leaves `e2e-install.sh:4`, the design doc row at line 202 and the v6.0.0 README repeat command pointing at nothing. It is not part of any automated run. |
| **Recommendation** | KEEP — VERIFIED OK — a frozen run record with live citations, and the successor script states in writing that this file "stays as it is". |
| **Verification notes** | Read the whole file (214 lines). Checked: (1) it writes only under `mktemp -d /tmp/ic6-e2e.XXXXXXXX` and reads the real home (lines 19, 57-62). (2) It is pinned to `v6.0.0` (line 23), so it is a record and not a current test. (3) The successor file and its header exist. (4) Not run: running it needs tags, a virtualenv and network. |

### `docs/testing/v6.4.0/c-e2e-run.sh`

| Field | Value |
|-------|-------|
| **What it does** | The install test script that was run for tag v6.4.0: new user, upgrade from 6.1.0, upgrade from 5.0.0, and `./update.sh` from a clone, each in a throwaway home. |
| **Nature** | script (one-time artifact kept as the record of a finished run) |
| **References** | `docs/testing/v6.4.0/README.md:12,22`; `docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md:8`; `docs/testing/v6.4.1/c-e2e-run.sh:3` ("Adapted from docs/testing/v6.4.0/c-e2e-run.sh"). Its transcript, not the script, is cited by `docs/getting-started/upgrading.md:41,393,486` and `docs/getting-started/installation.md:657`. |
| **CI/CD usage** | None (CI grep: 0 hits). |
| **Superseded by / duplicates** | `docs/testing/v6.4.1/c-e2e-run.sh` (adapted from it, adds a fifth scenario) and the parametrised `docs/testing/release/e2e-install.sh`. |
| **Risk notes** | Removing it breaks the repeat command in the v6.4.0 README, the source line of guide D01 and the provenance line of the v6.4.1 script. The user docs cite its transcript as evidence, so the script is the proof of how that transcript was made. |
| **Recommendation** | KEEP — VERIFIED OK — a frozen run record whose output is cited as evidence by the current install and upgrade docs. |
| **Verification notes** | Read the whole file (267 lines). Checked: (1) pinned to `TAG=v6.4.0` (line 25), throwaway root `/tmp/ic64-e2e.*` (line 27). (2) The Pass 1 note "cited only by its own folder" is wrong: `docs/testing/v6.4.1/c-e2e-run.sh:3` cites it. (3) CI grep. (4) Not run. |

### `docs/testing/v6.4.0/sysop/E11-worktree-cleanup.md`

| Field | Value |
|-------|-------|
| **What it does** | A ten-line pointer: it says the worktree cleanup guide is unchanged at v6.4.0 and tells the reader to run `docs/testing/master-51f0c9a1/sysop/E11-worktree-cleanup.md` with the v6.4.0 script. |
| **Nature** | doc (pointer stub, version-pinned) |
| **References** | `docs/testing/v6.4.0/README.md:15` ("E11 is a pointer to the unchanged master-51f0c9a1 guide"); `docs/testing/v6.4.0/post-release-manifest.json` (Pass 1 gives line 2997; not re-read). GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. It defers to `docs/testing/master-51f0c9a1/sysop/E11-worktree-cleanup.md`, which exists. |
| **Risk notes** | Removing it leaves a gap in the E01 to E20 numbering that the README and manifest describe. No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — the pointer target and every file it names exist. |
| **Verification notes** | Read the whole file. Checked: (1) the target guide exists. (2) `scripts/worktree_cleanup.py`, `src/superclaude/commands/worktrees.md`, `src/superclaude/commands/coordinator.md` and `src/superclaude/core/WORKER-CONTRACT.md` exist. (3) `WORKER-CONTRACT.md:20` names the "never-as-worker list"; line 24 itself is too long for the search output and was not read. (4) The "no diff between 51f0c9a1 and v6.4.0" claim was not checked (needs git). |

### `docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `superclaude engine` (`tick`, `status`) and its three modules (`sweep`, `asks`, `coord_watch`) at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:15` (range E13 to E20) and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. The release catalogue row `cli: engine` in `docs/testing/release/G08-coordination.md` covers only `--help` and `engine status` (per the guide's line 7; not re-read). |
| **Risk notes** | Removal loses the only written test of the engine refusals and state records. No runtime, CI or test impact. |
| **Recommendation** | KEEP — VERIFIED OK — the paths and facts checked still hold apart from line drift; kept as history under the retention policy. |
| **Verification notes** | Read lines 1-30 only (header, gate, preconditions); the step bodies were not read. Checked: (1) the named modules under `src/superclaude/cli/engine/` and `src/superclaude/cli/coord_watch/` all exist (Glob). (2) `WORKER_CWD = "/"` is at `src/superclaude/cli/engine/worker.py:63`: TRUE. (3) The root refusal cited at `worker.py:517-526` is now at 522-534: drift. (4) `coord_watch` is registered at `src/superclaude/cli/engine/registry.py:16`: TRUE. |

### `docs/testing/v6.4.0/sysop/E14-estimate.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for the `superclaude estimate` command group at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:15` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. `docs/testing/release/G07-issue-pipeline.md` has a `cli: estimate` row (per the guide's line 7; not re-read). |
| **Risk notes** | A reader who runs it against the current tree will see one more subcommand than the guide expects. No runtime impact. |
| **Recommendation** | KEEP — STALE — "exactly seven subcommands" is false for the current tree; kept as a 6.4.0 record under the retention policy. |
| **Verification notes** | Read lines 1-30 only. Checked: (1) `src/superclaude/cli/estimate/cli.py` now registers eight subcommands; `record-time` at line 186 is new: the guide's count of seven is FALSE today. (2) `survey.py`, `acquire.py`, `collect.py`, `visibility.py`, `table.py`, `build_dataset.py` and `rebuild.py` exist: TRUE. (3) `estimate` is registered at `src/superclaude/cli/main.py:627`: TRUE. |

### `docs/testing/v6.4.0/sysop/E15-release-prep.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `/sc:release-prep` and the read-only script `scripts/release_prep.py` at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:15` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. `docs/testing/release/G06-pr-git-closeout.md` has two thinner rows for the command (per the guide's lines 27-30; not re-read). |
| **Risk notes** | Removal loses the only detailed test of the script's refusals. No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — the files and the two script subcommands it names exist; kept as history under the retention policy. |
| **Verification notes** | Read lines 1-30 only. Checked: (1) `scripts/release_prep.py` exists and has `propose` and `check` (`cmd_propose` at line 783, `cmd_check` at 1233, parsers at 1350 and 1357): TRUE. (2) `src/superclaude/commands/release-prep.md` and `src/superclaude/skills/sc-release-prep-protocol/` exist: TRUE. (3) The cited line ranges `release_prep.py:166-172,217-241` were not checked. |

### `docs/testing/v6.4.0/sysop/E16-release-testing.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `/sc:release-testing` and its scripts `promote.sh`, `file-tests.sh` and `record.sh` at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:15` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. `docs/testing/release/G01-routing-help.md` has two thinner rows (per the guide's lines 29-30; not re-read). |
| **Risk notes** | No runtime impact. A reader would miss the five scripts added since the tag. |
| **Recommendation** | KEEP — STALE — "three scripts do every write" describes 6.4.0; the scripts folder now holds eight. |
| **Verification notes** | Read lines 1-30 only. Checked: (1) `promote.sh`, `file-tests.sh` and `record.sh` exist: TRUE. (2) The folder `src/superclaude/skills/sc-release-testing-protocol/scripts/` now also holds `build-template.sh`, `common.sh`, `live-session.sh`, `preflight.sh` and `run-test.sh`, so the "three scripts" picture is out of date. (3) `templates/catalogue.md` exists: TRUE; its count of 31 tests was not checked. |

### `docs/testing/v6.4.0/sysop/E17-release.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `/sc:release` and the script `release.sh` (state, open, before, merge, tag) at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:15` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No runtime impact. Its line citations into `release.sh` are off by roughly 15 to 150 lines today. |
| **Recommendation** | KEEP — VERIFIED OK — the safety facts it states still hold in the current script; only line numbers drifted. |
| **Verification notes** | Read lines 1-30 only. Checked in `src/superclaude/skills/sc-release-protocol/scripts/release.sh`: (1) the repository is hardcoded as `IronbellyOrg/IronClaude`, now at line 37 (guide says 22-24): TRUE, drift. (2) The upstream refusal string `superclaude-org` is at line 39: TRUE. (3) The pinned merge command `gh pr merge ... --merge --match-head-commit` is at line 735 (guide says 581-584): TRUE, drift. |

### `docs/testing/v6.4.0/sysop/E18-staging-parity.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `scripts/staging_parity.py`, the read-only check that the staging branch matches the development and release branches on GitHub. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:15` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. The operator run sheet is `docs/developer-guide/branch-protection.md` (exists). |
| **Risk notes** | No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — the item count and the output lines it expects match the current script. |
| **Verification notes** | Read lines 1-30 only. Checked: (1) `scripts/staging_parity.py` exists. (2) `ITEMS` at lines 712-733 holds 21 entries: the guide's "21 items" is TRUE. (3) `PARITY_OK items=` is printed at line 764 and `PARITY_FAIL` at 767: TRUE. (4) The citation `staging_parity.py:1-720` is out of date: the file is longer now. |

### `docs/testing/v6.4.0/sysop/E19-implement-unattended.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `/sc:implement --unattended` and its helper script `unattended_report.py` (parse, check-dir, gate, write). |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:15` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — the helper, its four subcommands and the reference file it names exist. |
| **Verification notes** | Read lines 1-30 only. Checked: (1) `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` exists and its usage text lists `parse` (line 10), `check-dir` (18), `gate` (22) and `write` (29): TRUE. (2) `src/superclaude/skills/sc-implement-protocol/refs/unattended.md` exists: TRUE. (3) `src/superclaude/commands/implement.md` exists; its cited lines 103 and 109 were not checked. |

### `docs/testing/v6.4.0/sysop/E20-post-release-resolve.md`

| Field | Value |
|-------|-------|
| **What it does** | Operator hand-test guide for `resolve.py`, the helper script of the `/sc:post-release` skill, at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:15` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No runtime impact. A reader would miss three subcommands added since the tag. |
| **Recommendation** | KEEP — STALE — "five subcommands" and "665 lines" are false for the current script. |
| **Verification notes** | Read lines 1-30 only. Checked in `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`: (1) it now has eight subcommand functions: `cmd_tag` (174), `cmd_lineage` (221), `cmd_anchor` (342), `cmd_baseline` (499), `cmd_stub` (720), `cmd_finish` (785), `cmd_drift` (927), `cmd_outdir` (1013). "Five subcommands" is FALSE today. (2) The file runs past line 1013, so "665 lines" is FALSE today. (3) The five subcommands the guide tests still exist: TRUE. |

### `docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for installing IronClaude, upgrading from 6.1.0 to 6.4.0 and checking with `superclaude doctor`; its expected results cite line numbers of the saved install transcript. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` (range D01 to D13) and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D01-install-upgrade-doctor.md` (its line 7). The current install checks live in `docs/testing/release/G18-installer-doctor.md` and `docs/testing/release/e2e-install.sh`. |
| **Risk notes** | No runtime impact. Its counts are those of 6.4.0. |
| **Recommendation** | KEEP — STALE — pinned to 6.4.0 while the tree is 6.5.0, and the command count it expects no longer matches; kept as history under the retention policy. |
| **Verification notes** | Read lines 1-24 only. Checked: (1) `docs/testing/v6.4.0/c-e2e-run.sh` and `c-e2e-transcript.txt` exist: TRUE. (2) `update.sh` and `src/superclaude/skills/ccsession-tag/retention.py` exist: TRUE. (3) Other guides of this folder expect `Commands: 41 available`; `src/superclaude/commands/` now holds 46 command files besides `README.md`, so that count is out of date. I did not run `install --list`. |

### `docs/testing/v6.4.0/user/D02-mcp-servers.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for `superclaude mcp` (list, preview and register the optional helper servers) at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D02-mcp-servers.md` (its line 7). No newer copy found. |
| **Risk notes** | No runtime impact. |
| **Recommendation** | KEEP — STALE — the build cross-check it relies on (`Commands: 41 available`, line 19) no longer matches the tree; kept as history. |
| **Verification notes** | Read lines 1-22 only. Checked: (1) `src/superclaude/cli/install_mcp.py` exists: TRUE. (2) The `engine` group registration cited at `main.py:597-599` is now at `main.py:614`: drift. (3) Command count 41 against 46 files today: out of date. The cited line ranges in `install_mcp.py` were not checked. |

### `docs/testing/v6.4.0/user/D03-codegraph-graph-impact.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for the code-graph session-start hook, `/sc:graph` and `/sc:impact` at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D03-codegraph-graph-impact.md`. The current catalogue file is `docs/testing/release/G12-graph-context.md`. |
| **Risk notes** | No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — the pinned codegraph version and the files it names match the current tree; only the 41-command cross-check is out of date. |
| **Verification notes** | Read lines 1-22 only. Checked: (1) the codegraph pin is `VERSION = "1.6.2"` at `src/superclaude/cli/install_codegraph.py:26`, exactly as cited: TRUE. (2) `src/superclaude/hooks/scripts/codegraph-session-start.sh` exists: TRUE. (3) `src/superclaude/commands/graph.md` and `impact.md` exist: TRUE. |

### `docs/testing/v6.4.0/user/D04-routing-help-recommend.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for the routing guide, `/sc:help`, `/sc:recommend`, the core files and the `superclaude recommend` helper commands at v6.4.0. It also records a known product-text defect: `/sc:help` says "six process levels" while the routing guide has three. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D04-routing-help-recommend.md`. The current catalogue file is `docs/testing/release/G01-routing-help.md`. |
| **Risk notes** | No runtime impact. The defect it records is still live in the product text (see the summary note). |
| **Recommendation** | KEEP — VERIFIED OK — its "known defect" section is accurate against the current tree line for line; the 41-command and 33-skill counts are out of date. |
| **Verification notes** | Read lines 1-22 only. Checked with pattern `six process levels\|six-level\|six levels`: (1) `src/superclaude/commands/help.md:3,65,73,103` all match, exactly the four lines the guide names: TRUE. (2) `src/superclaude/commands/recommend.md:74` matches: TRUE. (3) `src/superclaude/skills/sc-recommend/SKILL.md:52` matches; the template line the guide puts at 226 is now at 229: drift. |

### `docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for the plan-then-implement chain (`/sc:workflow`, `/sc:implement`), `/sc:troubleshoot --fix` and the unattended implement mode at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md`. The current catalogue file is `docs/testing/release/G02-plan-implement.md`. |
| **Risk notes** | No runtime impact. |
| **Recommendation** | KEEP — STALE — pinned to 6.4.0 and its build cross-check (41 commands, 33 skills) no longer matches; kept as history. |
| **Verification notes** | Read lines 1-22 only. Checked: (1) `src/superclaude/output-styles/pragmatic-helper.md` exists: TRUE. (2) `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` and `refs/unattended.md` exist: TRUE. (3) Command count 41 against 46 files today: out of date. The citation `pragmatic.md:318-323` was not checked. |

### `docs/testing/v6.4.0/user/D06-pr-submit.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for `/sc:pr-submit` (open or attach to a pull request, watch the reviews, fix and push) at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D06-pr-submit.md`. The current catalogue file is `docs/testing/release/G06-pr-git-closeout.md`. |
| **Risk notes** | No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — all five functions it cites exist; four line numbers drifted. |
| **Verification notes** | Read lines 1-22 only. Checked in `src/superclaude/pr_submit/fsm.py`: (1) `parse_args` at 141: TRUE, exact. (2) `plan_gate_ok` at 614 (guide: 613) and `pr_head_ok` at 666 (guide: 665): drift of one line. (3) `worktree_same_repo` at 722 (guide: 692) and `push_parent_ok` at 741 (guide: 711): drift of 30 lines. |

### `docs/testing/v6.4.0/user/D07-ccsession.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for `ccsession` (naming, listing, marking and pruning Claude Code sessions) at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D07-ccsession.md`. The current catalogue file is `docs/testing/release/G17-session-ccsession.md`. |
| **Risk notes** | No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — the files and the one constant checked match; the many line numbers into the `ccsession` script were not checked. |
| **Verification notes** | Read lines 1-16 only. Checked: (1) `MIN_DAYS = 90` at `src/superclaude/skills/ccsession-tag/retention.py:63`, exactly as cited: TRUE. (2) `src/superclaude/skills/ccsession-tag/session_keep.py` exists: TRUE. (3) Not checked: the roughly 20 line citations into `src/superclaude/skills/ccsession-tag/ccsession`. |

### `docs/testing/v6.4.0/user/D08-hooks-freshness-pragmatic.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for the hooks that `superclaude install` registers (freshness gate, session-context block, Pragmatic style for subagents, UV-only gate, Stop hook) at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md`. The current catalogue files are `docs/testing/release/G15-freshness-hooks.md` and `G16-guard-hooks.md`. |
| **Risk notes** | No runtime impact. A reader checking the hook count against the current tree gets a different number. |
| **Recommendation** | KEEP — STALE — "`hooks.json` still registers 19 commands" is false for the current tree. |
| **Verification notes** | Read lines 1-16 only. Checked: (1) `src/superclaude/hooks/hooks.json` now holds 24 `"command":` entries (count grep): the guide's 19 is FALSE today. (2) `src/superclaude/hooks/scripts/worker-stop-guard.sh` exists: TRUE. (3) `docs/user-guide/freshness-hooks.md` exists: TRUE. |

### `docs/testing/v6.4.0/user/D09-reflect.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for `superclaude reflect` (contract-status, run) and `/sc:reflect` at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D09-reflect.md` and `docs/testing/v5.0.0/user/D12-reflect.md` (its lines 3 and 5). The current catalogue file is `docs/testing/release/G03-review-reflect.md`. |
| **Risk notes** | No runtime impact. A test reads the v5.0.0 guide it supersedes (`tests/skills/test_model_alias_policy.py:378`), not this file. |
| **Recommendation** | KEEP — VERIFIED OK — the command group and the source files it names exist; line citations were not checked. |
| **Verification notes** | Read lines 1-16 only. Checked: (1) `reflect` is registered at `src/superclaude/cli/main.py:586`: TRUE. (2) `src/superclaude/cli/reflect/runner.py` and `commands.py` exist: TRUE. (3) Not checked: the line ranges into `cli/reflect/*.py`. |

### `docs/testing/v6.4.0/user/D10-swarm.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for `superclaude swarm` (send one review prompt to several model workers and merge the answers) at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D10-swarm.md` and `docs/testing/v5.0.0/user/D14-swarm.md`. The current catalogue file is `docs/testing/release/G09-swarm.md`. |
| **Risk notes** | No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — the eight subcommands it lists are the eight in the current code. |
| **Verification notes** | Read lines 1-16 only. Checked in `src/superclaude/cli/swarm/commands.py`: (1) eight commands: `validate` (270), `validate-lenses` (448), `run` (1421), `status` (3197), `logs` (3633), `attach` (3845), `kill` (4037), `scaffold` (4213): the guide's "eight subcommands" is TRUE. (2) `src/superclaude/cli/swarm/tmux.py` exists: TRUE. (3) The guide's function line numbers are 20 to 60 lines off from the decorators today: drift. |

### `docs/testing/v6.4.0/user/D11-eval-harness.md`

| Field | Value |
|-------|-------|
| **What it does** | Maintainer hand-test guide for `superclaude eval` and `/sc:cli-eval` at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D11-eval-harness.md` and `docs/testing/v5.0.0/user/D15-eval-harness.md` (also in this batch). The current catalogue file is `docs/testing/release/G10-eval.md`. |
| **Risk notes** | No runtime impact. A reader running `eval list` on the current tree sees 17 suites, not 15. |
| **Recommendation** | KEEP — STALE — "`suites/` (15 manifests)" is false for the current tree. |
| **Verification notes** | Read lines 1-16 only. Checked: (1) `src/superclaude/cli/eval/suites/*.yaml` holds 17 files today: the guide's 15 is FALSE today. (2) The stand-in executor cited at `commands.py:1357-1405` now starts at 1363: TRUE in substance, drift. (3) `eval_list` cited at 941-966 is now defined at 947: drift. |

### `docs/testing/v6.4.0/user/D12-init-lite-ic.md`

| Field | Value |
|-------|-------|
| **What it does** | User hand-test guide for `superclaude init-lite` (audit a project's context files) and the separate `ic` launcher at v6.4.0. |
| **Nature** | doc (version-pinned test record) |
| **References** | `docs/testing/v6.4.0/README.md:14` and the same-folder manifest. GUIDE grep outside the folder: 0. |
| **CI/CD usage** | None (CI grep). |
| **Superseded by / duplicates** | It supersedes `docs/testing/master-51f0c9a1/user/D12-init-lite-ic.md` and, for these two commands, `docs/testing/v5.0.0/user/D16-init-lite-recommend-ic.md`. No newer copy found. |
| **Risk notes** | No runtime impact. One citation now points at the wrong line. |
| **Recommendation** | KEEP — STALE — the console-script citation `pyproject.toml:71-72` now lands on the pytest plugin entry; the facts themselves still hold. |
| **Verification notes** | Read lines 1-16 only. Checked: (1) `pyproject.toml:66-67` hold `superclaude = "superclaude.cli.main:main"` and `ic = "superclaude.cli.ic:main"`; line 71 is the pytest plugin. The fact is TRUE, the cited lines 71-72 are wrong today. (2) `src/superclaude/cli/init_lite.py`, `src/superclaude/cli/ic.py` and `src/superclaude/scripts/ic` exist: TRUE. (3) `init-lite` is registered at `src/superclaude/cli/main.py:582`: TRUE. The "20 top-level commands" count was not checked. |

## Broken References Found

- [ ] `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5` -> `src/superclaude/cli/prd/` (commands.py, config.py, executor.py, models.py, inventory.py) — the folder was removed in 6.0.0.
- [ ] `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5` -> `src/superclaude/cli/cli_portify/` (commands.py, config.py, models.py, executor.py, steps/, resume.py, review.py, workdir.py) — the folder was removed in 6.0.0.
- [ ] `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5` -> `src/superclaude/cli/cleanup_audit/` (commands.py, config.py, models.py, executor.py, prompts.py) — the folder was removed in 6.0.0.

These three are expected in a frozen 5.0.0 record and need no fix while the retention policy stands. I did not count line-number drift in the v6.4.0 guides as broken references, because every cited file exists.

## Remaining / Not Audited

- (none) All 25 files have a profile.
- Limit on depth: five files were read in full (the two v5.0.0 guides, the two scripts and the E11 pointer). For the other 20 v6.4.0 guides I read only the header block (the first 16 to 30 lines: capability, gate, source of truth, preconditions) and checked claims from it. The step bodies were not read.

## Summary

- KEEP: 25 | MOVE: 0 | DELETE: 0 | FLAG: 0 | Broken references: 3
- Of the 25 KEEPs, 11 are marked STALE (a stated count or path is false against the current 6.5.0 tree) and 14 VERIFIED OK.
- Why nothing is DELETE or FLAG: the repository says in four places that these folders are kept unedited as history (see "Retention policy" above). No file of this batch is used by code, tests or CI.
- If the owner later wants to prune old release records, it should be done per whole folder (`docs/testing/v5.0.0/`, `v6.0.0/`, `v6.4.0/`), not per file. Three things would have to change first:
  - the `reuse:` lines in `docs/testing/release/G*.md` that point at other v5.0.0 guides;
  - `tests/skills/test_model_alias_policy.py:378`, which reads a v5.0.0 guide;
  - the transcript citations in `docs/getting-started/upgrading.md` and `docs/getting-started/installation.md`.
- Pass 1 correction: `docs/testing/v6.4.0/c-e2e-run.sh` is not "cited only by its own folder"; `docs/testing/v6.4.1/c-e2e-run.sh:3` cites it.
- One live product defect seen along the way, outside this batch: `src/superclaude/commands/help.md:3,65,73,103` still say "six" process levels while the routing guide has three. Guide D04 records it; it is not fixed in the current tree.
