# T5: reference search before deleting the build script and VERSION

## git grep -n -F build_superclaude_plugin.py (outside .dev, .claude-audit)
Makefile:86:	@uv run python scripts/build_superclaude_plugin.py
docs/designs/sc-release-testing.md:232:| P1 | Plugin copy: the plugin is already stale (a `cmp` of every plugin file against its src twin on 10 Dec: 143 twins, 
docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1125:- `make build-plugin` runs `scripts/build_superclaude_plugin.py`. It copies the 
docs/developer-guide/plugin-mirror.md:11:- `make build-plugin` runs `scripts/build_superclaude_plugin.py` (`Makefile:68-71`). It copies `agents`, `commands`, `h
docs/developer-guide/plugin-mirror.md:13:Defect at the tag, read from source and not run: the build script opens `plugins/superclaude/manifest/metadata.json` an
docs/testing/master-51f0c9a1/audit.log:20:gap_list: [{"workstream":"A","gap":"PROJECT_INDEX.md and PROJECT_INDEX.json are a 4.3.5-era snapshot (counts 43/43/36 
docs/testing/master-51f0c9a1/post-release-report.md:9:gap_list: [{"workstream":"A","gap":"PROJECT_INDEX.md and PROJECT_INDEX.json are a 4.3.5-era snapshot (coun
docs/testing/master-51f0c9a1/post-release-report.md:135:| 5 | B | Root `VERSION` file reads `3.7`; the package says 6.1.0 (carried from the v6.0.0 report). | `c
docs/testing/v6.0.0/audit.log:20:gap_list: [{"workstream":"A","gap":"observe, review and issue-pipeline have a listing only","evidence":"docs/user-guide/cli-gro
docs/testing/v6.0.0/post-release-manifest.json:1792:        "root VERSION file says 3.7 while pyproject.toml says 6.0.0; read only by scripts/build_superclaude_
docs/testing/v6.0.0/post-release-report.md:9:gap_list: [{"workstream":"A","gap":"observe, review and issue-pipeline have a listing only","evidence":"docs/user-g
docs/testing/v6.0.0/post-release-report.md:39:3. **Root `VERSION` file says `3.7` (finding).** Last changed 2026-03-23; it disagrees with `pyproject.toml`. Only
docs/testing/v6.0.0/post-release-report.md:177:| 10 | B | Root `VERSION` file says `3.7`; `pyproject.toml` says 6.0.0 | `VERSION`; `scripts/build_superclaude_pl
docs/testing/v6.4.0/audit.log:20:gap_list: [{"workstream":"all","gap":"The installed skill copy that ran predates 6.4.0. It runs five workstreams and writes han
docs/testing/v6.4.0/post-release-manifest.json:2919:        "make build-plugin is expected to fail at the tag: scripts/build_superclaude_plugin.py opens plugins
docs/testing/v6.4.0/post-release-report.md:9:gap_list: [{"workstream":"all","gap":"The installed skill copy that ran predates 6.4.0. It runs five workstreams an
docs/testing/v6.4.0/post-release-report.md:137:| 17 | B | make build-plugin is expected to fail at the tag: scripts/build_superclaude_plugin.py opens plugins/su
docs/testing/v6.4.1/post-release-manifest.json:2690:        "make build-plugin is expected to fail at the tag: scripts/build_superclaude_plugin.py:18 sets MANIF
docs/testing/v6.4.1/post-release-report.md:11:gap_list: [{"workstream":"A","gap":"CHANGELOG [6.4.1] and docs/releases/v6.4.1.md list only issue 1387","evidence"
docs/testing/v6.4.1/post-release-report.md:107:| 7 | B | `make build-plugin` expected to fail: `build_superclaude_plugin.py:18` opens `plugins/superclaude/manif
scripts/build_superclaude_plugin.py:6:    python scripts/build_superclaude_plugin.py

## git grep -n -F VERSION: files with a hit (counts)
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:5
docs/designs/issue-watcher-status-pipelines.md:1
docs/designs/orchestrator-mode.md:8
docs/developer-guide/codegraph-integration.md:4
docs/reference/review-panel-callers.md:1
docs/testing/master-51f0c9a1/audit.log:1
docs/testing/master-51f0c9a1/post-release-report.md:3
docs/testing/release/XC-cross-cutting.md:2
docs/testing/v6.0.0/audit.log:1
docs/testing/v6.0.0/post-release-manifest.json:1
docs/testing/v6.0.0/post-release-report.md:3
docs/testing/v6.4.0/audit.log:1
docs/testing/v6.4.0/c-e2e-run.sh:4
docs/testing/v6.4.0/post-release-manifest.json:2
docs/testing/v6.4.0/post-release-report.md:3
docs/testing/v6.4.0/sysop/E06-launch-level-guard.md:1
docs/testing/v6.4.1/c-e2e-run.sh:4
docs/testing/v6.4.1/post-release-manifest.json:2
docs/testing/v6.4.1/post-release-report.md:3
plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py:2
plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:2
scripts/build_superclaude_plugin.py:1
scripts/reflect_consumer_inventory.py:1
scripts/reflect_verdict_replay.py:2
scripts/release_prep.py:13
scripts/release_prep_write.py:1
src/superclaude/cli/asks/decision_ingest.py:9
src/superclaude/cli/asks/decision_record.py:5
src/superclaude/cli/asks/decision_shadow.py:2
src/superclaude/cli/asks/decision_store.py:5
src/superclaude/cli/asks/decision_view.py:3
src/superclaude/cli/asks/store.py:5
src/superclaude/cli/coord_watch/observation.py:3
src/superclaude/cli/coord_watch/pending.py:4
src/superclaude/cli/coord_watch/state.py:3
src/superclaude/cli/doctor.py:2
src/superclaude/cli/engine/cli.py:5
src/superclaude/cli/engine/state.py:3
src/superclaude/cli/estimate/build_dataset.py:3
src/superclaude/cli/estimate/estimate_table.py:2
src/superclaude/cli/estimate/record_time.py:4
src/superclaude/cli/estimate/records.py:3
src/superclaude/cli/eval/commands.py:4
src/superclaude/cli/eval/config.py:4
src/superclaude/cli/install_codegraph.py:17
src/superclaude/cli/install_mcp.py:7
src/superclaude/cli/install_user_setup.py:3
src/superclaude/cli/issue_watch/cycle.py:2
src/superclaude/cli/issue_watch/generate.py:1
src/superclaude/cli/issue_watch/record.py:13
src/superclaude/cli/observe/export.py:2
src/superclaude/cli/recommend/cache.py:3
src/superclaude/cli/reflect/ensemble.py:2
src/superclaude/cli/reflect/panel_lint.py:3
src/superclaude/cli/review/decide/contract.py:4
src/superclaude/cli/review/decide/invoke/shadow.py:2
src/superclaude/cli/review/decide/pipeline/run.py:5
src/superclaude/cli/review/telemetry.py:3
src/superclaude/cli/swarm/commands.py:2
src/superclaude/cli/swarm/schema.py:26
src/superclaude/cli/sweep/ledger.py:3
src/superclaude/cli/sweep/models.py:1
src/superclaude/cli/sweep/probes.py:2
src/superclaude/cli/sweep/report.py:6
src/superclaude/contracts/progress.py:4
src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh:5
src/superclaude/skills/sc-git-protocol/scripts/vcs.py:2
src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:2
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:7
src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:3
src/superclaude/skills/sc-post-release-protocol/SKILL.md:5
src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:3
src/superclaude/skills/sc-release-protocol/scripts/release.sh:49
src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh:2
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:6
src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:9
src/superclaude/skills/sc-release-testing-protocol/templates/record.md:1
tests/asks/test_decision_classified.py:3
tests/asks/test_decision_decide_record.py:1
tests/asks/test_decision_store.py:1
tests/cli/eval/test_doctor_version.py:5
tests/cli/reflect/test_panel_contract_lint.py:4
tests/cli/test_install_codegraph.py:3
tests/cli/test_install_hooks.py:3
tests/cli/test_install_mcp_tavily.py:3
tests/cli/test_install_user_setup.py:1
tests/coord_watch/test_module.py:2
tests/coord_watch/test_observation.py:3
tests/core/test_codegraph_guide.py:3
tests/docs/test_tavily_doc_alignment.py:2
tests/engine/fake_modules.py:2
tests/estimate/test_build_dataset.py:1
tests/hooks/test_launch_level_pre_push.py:1
tests/issue_pipeline/test_discover.py:1
tests/issue_watch/test_cycle.py:1
tests/issue_watch/test_record.py:2
tests/issue_watch/test_slo_helper.py:1
tests/observe/release1_surface.py:2
tests/review/decide/eval/test_calls.py:1
tests/review/decide/test_contract.py:1
tests/review/decide/test_intake.py:1
tests/review/decide/test_run.py:2
tests/skills/release_testing_fakes.py:3
tests/skills/test_decide_v0_primitive.py:2
tests/skills/test_issue_l2_install.py:3
tests/skills/test_post_release_anchor.py:3
tests/skills/test_post_release_contract.py:4
tests/skills/test_post_release_manifest.py:1
tests/skills/test_release_protocol.py:131
tests/skills/test_release_testing_build_template.py:8
tests/skills/test_release_testing_promote.py:2
tests/skills/test_worker_contract.py:1
tests/swarm/test_caller_metadata.py:2
tests/swarm/test_commands_run.py:2
tests/swarm/test_crash_recovery_e2e.py:2
tests/swarm/test_custom_prompt_dir.py:2
tests/swarm/test_imm4_empty_target.py:2
tests/swarm/test_injection_guard_all_paths.py:2
tests/swarm/test_inv005_pool_guard.py:2
tests/swarm/test_inv007_empty_pool.py:2
tests/swarm/test_preflight.py:2
tests/swarm/test_prompt_injection_neutralization.py:2
tests/swarm/test_scaffold_cmd.py:2
tests/swarm/test_schema.py:17
tests/swarm/test_schema_forward_compat.py:29
tests/swarm/test_schema_injection_substring.py:2
tests/swarm/test_swarm_run_inputs.py:2
tests/swarm/test_tmux_fallback.py:2
tests/swarm/test_validate_cmd.py:6
tests/sweep/test_report.py:1
tests/test_progress.py:2

## After deletion: remaining hits and why
build_superclaude_plugin.py: plugin-drift and developer documents (Task 6 and 7), dated records under docs/testing (history, unchanged).
VERSION: the file had one reader, the deleted build script. Every other hit is a different name that contains the text VERSION (constants such as CONTRACT_VERSION, L2_VERSION_LINE, ledger VERSION values) or history.
make build-plugin does not exist any more, so the regenerate check of REQ-1786012 does not apply to the retire answer.
