# SuperClaude Scripts

Maintenance and development scripts. They are run from a checkout and are not installed with the package.

This fork is not published to PyPI, so there is no publishing script or workflow. It is installed from git: `pipx install git+https://github.com/IronbellyOrg/IronClaude`, then `superclaude install`. To build locally without uploading, run `uv build`.

## Release

| File | What it does |
|------|--------------|
| `dev_submodule_probe.py` | Shows how git and pre-commit behave with `.dev` as a submodule, in throwaway repositories |
| `pinned_eval.py` | Starts an evaluation run of Claude Code on pinned Claude models, with an environment and settings folder built from nothing |
| `release_prep.py` | Read-only checks for `/sc:release-prep`: where a release prep stands and whether it is done |
| `release_prep_write.py` | The fixed edits and the two commits of a release prep |
| `gen_retired_install_data.py` | Generates the list of files an earlier release shipped that the installer now removes |

## Checks and hooks

| File | What it does |
|------|--------------|
| `ci_selection.py` | Test selection, completeness and timing tools for the Python 3.10 CI job |
| `verify_deps.py` | Checks the installed Python packages against the allow-list |
| `dependency_baseline.txt` | The allow-list that `verify_deps.py` reads |
| `ruff.sh` | Runs ruff at the version named in `.ruff-version` |
| `precommit_block_claude_mirrors.sh` | Pre-commit hook: refuses staged `.claude/` copies |
| `precommit_dev_evidence_guard.sh` | Pre-commit hook: refuses bulky evidence among the staged files |
| `precommit_verify_bare_review_sync.sh` | Pre-commit hook: checks the bare-review mirror matches its source |

## Repository upkeep

| File | What it does |
|------|--------------|
| `dev_repo_migrate.py` | Prepares the move of a project's `.dev` into its own repository, with a dry run |
| `apply_org_rulesets.py` | Applies the three branch rulesets to one repository of an organisation |
| `staging_parity.py` | Compares the staging branch with the development and release branches |
| `merged_pr_log.py` | Daily log of merged pull requests, per day and per person |
| `merged_pr_log_orca_automation.md` | Definition of the Orca automation for that log |
| `worktree_cleanup.py` | Removes finished worktrees after keeping what is needed |
| `worktree_cleanup_PROVENANCE.md` | Source and licence of the adapted cleanup rules |
| `worktree_cleanup_orca_automation.md` | Definition of the Orca automation for the cleanup |

## Measurement and evaluation

| File | What it does |
|------|--------------|
| `archive_format_bench.py` | Measures archive formats for packed `.dev` data |
| `complexity_facts.py` | Facts about closed issues and their pull requests, for the complexity framework |
| `complexity_manifest_check.py` | Checks the private manifest of the complexity test set |
| `reflect_cluster_pairs.py` | The cluster check sheet for the reflect review panel and its scorer |
| `reflect_consumer_inventory.py` | Lists the consumers of the reflect return-contract fields |
| `reflect_shadow_exit.py` | Summarizes the shadow runs of the reflect review panel |
| `reflect_stage0a_replay.py` | Replays recorded reflect reviewer cards and reports how they cluster |
| `reflect_verdict_replay.py` | Replays the verdicts of recorded reflect contracts |

## Swarm

| File | What it does |
|------|--------------|
| `swarm_env_readiness.sh` | Preflight checks before the first swarm run |
| `run_swarm_real_e2e.sh` | The real swarm end-to-end suite (spends real tokens) |
