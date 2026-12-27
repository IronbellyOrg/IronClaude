# T6: reference search before deleting the plugin tree and plugin-drift.md

## Files that name plugins/superclaude (before deletion; counts)
.secrets.baseline:2
CHANGELOG.md:3
CLAUDE.md:2
PROJECT_INDEX.md:1
README.md:1
agents/sc-README.md:2
commands/sc-README.md:2
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:14
docs/designs/issue-closeout-coordinator-route.md:1
docs/designs/issue-pipeline-guard-g2-no-to.md:1
docs/designs/issue-pipeline-guard-g2.md:1
docs/designs/issue-watcher-status-pipelines.md:3
docs/designs/issue-watcher.md:1
docs/designs/orchestrator-mode.md:1
docs/designs/peer-coordinator-checks.md:10
docs/designs/peer-coordinator-hook-feasibility-check.md:2
docs/designs/sc-closeout.md:1
docs/designs/sc-issue-claim-pipeline-flag.md:2
docs/designs/sc-issue-command.md:3
docs/designs/sc-issue-launch-level-hook.md:1
docs/designs/sc-release-testing.md:2
docs/designs/spec-panel-review-loop.md:10
docs/designs/surgical-remediation.md:1
docs/developer-guide/README.md:1
docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:15
docs/developer-guide/agent-dispositions.md:30
docs/developer-guide/codegraph-integration.md:1
docs/developer-guide/documentation-index.md:1
docs/developer-guide/plugin-mirror.md:9
docs/developer-guide/review-severity-rule.md:1
docs/developer-guide/technical-architecture.md:1
docs/generated/contributor-knowledge-base/contributor-workflow.md:1
docs/generated/contributor-knowledge-base/visual-architecture-summary.md:4
docs/memory/WORKFLOW_METRICS_SCHEMA.md:1
docs/memory/pm_context.md:2
docs/memory/reflect/deviation-patterns-brainstorm-reflect-panel.md:2
docs/memory/reflect/deviation-patterns-issue-326-git-pm-workflows.md:1
docs/memory/token_efficiency_validation.md:4
docs/reference/model-aliases.md:1
docs/reference/pm-agent-autonomous-reflection.md:4
docs/testing/master-51f0c9a1/audit.log:1
docs/testing/master-51f0c9a1/post-release-report.md:2
docs/testing/release/XC-cross-cutting.md:2
docs/testing/release/plugin-drift.md:57
docs/testing/v6.4.0/audit.log:1
docs/testing/v6.4.0/post-release-manifest.json:3
docs/testing/v6.4.0/post-release-report.md:3
docs/testing/v6.4.1/post-release-manifest.json:3
docs/testing/v6.4.1/post-release-report.md:2
docs/testing/v6.5.0/post-release-manifest.json:1
src/superclaude/agents/README.md:1
src/superclaude/commands/README.md:2
src/superclaude/hooks/README.md:2
src/superclaude/scripts/README.md:2
tests/cli/test_how_we_work_install.py:1
tests/complexity_facts/test_complexity_facts.py:1
tests/estimate/test_classify_paths.py:4
tests/release_prep/test_docs_sync.py:1
tests/skills/fixtures/issue_create/issue-771.json:1
tests/skills/fixtures/issue_create/issue-848.json:1
tests/skills/fixtures/issue_create/issue-899.json:1
tests/skills/fixtures/review_severity_cap_edits.yaml:1
tests/skills/fixtures/review_severity_sweep_edits.yaml:1
tests/skills/fixtures/stoprule/ctl-r1/spec-v2.md:2
tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md:2
tests/skills/test_issue_estimate_lookup.py:1
tests/skills/test_release_testing_baselines.py:4
tests/sweep/fixtures/captured-task-list.json:2
tests/unit/test_cli_install.py:1

## git grep -n -F plugin-drift
docs/designs/sc-release-testing.md:232:| P1 | Plugin copy: the plugin is already stale (a `cmp` of every plugin file against its src twin on 10 Dec: 143 twins, 48 differ,
docs/designs/sc-release-testing.md:235:**D5.7 Where the step text lives.** `docs/testing/release/` (new, in the repo, not in the skill): a `README.md` that says how a row
docs/designs/sc-release-testing.md:398:12. `docs/testing/release/e2e-install.sh` (D5.6 U1), `plugin-drift.md`, `a6-baseline.md`, and the two pytest files they feed (the p
docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1081:| `tests/skills/test_release_testing_baselines.py` | The plugin files that differ from the
docs/developer-guide/plugin-mirror.md:19:| Commands | 22 | 41 | `docs/testing/release/plugin-drift.md:78` (`commands=22 skills=7 agents=20 hook_scripts=15`); counts re-ta
docs/developer-guide/plugin-mirror.md:26:The plugin also carries `core/` (six files: `BUSINESS_PANEL_EXAMPLES.md`, `BUSINESS_SYMBOLS.md`, `CODEGRAPH.md`, `PRINCIPLES.md`,
docs/developer-guide/plugin-mirror.md:30:A twin is a plugin file whose same relative path exists under `src/superclaude/`. At the tag there are 145 twins and 48 of them d
docs/developer-guide/plugin-mirror.md:50:5. For anything else the plugin copy already holds, a copy is optional; if you make or fix a copy, remove it from the drift list 
docs/developer-guide/test-suite-and-ci.md:40:| The plugin drift list and the plugin counts; the repo name on every `gh` call | `tests/skills/test_release_testing_baseline
docs/testing/release/README.md:15:| `plugin-drift.md`, `a6-baseline.md` | the baselines of rows P1 and A6 |
docs/testing/release/XC-cross-cutting.md:403:Plugin copy: the plugin in `plugins/superclaude/` is already stale (on 10 Dec, 48 of its 143 twins in the source tree differe
docs/testing/release/XC-cross-cutting.md:414:**Expected result:** `checkout at head exit=0`, `exit=0`, and the last line equals the four counts written in `docs/testing/r
docs/testing/v6.4.0/post-release-manifest.json:318:      "source": "plugins/superclaude/; docs/testing/release/plugin-drift.md",
docs/testing/v6.4.1/post-release-manifest.json:430:      "source": "plugins/superclaude/; docs/testing/release/plugin-drift.md",
tests/skills/test_release_testing_baselines.py:5:and the four counts of the plugin copy with `docs/testing/release/plugin-drift.md`.
tests/skills/test_release_testing_baselines.py:34:PLUGIN_BASELINE = REPO_ROOT / "docs" / "testing" / "release" / "plugin-drift.md"

Test files and pyproject, .secrets.baseline, the release row and catalogue are updated in this task; current documents in Task 7; dated records and design notes stay as history.
