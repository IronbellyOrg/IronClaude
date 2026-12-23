# Batch 27 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/asks/test_decision_authority.py` — [wiring] live pytest file (`pyproject.toml:103`); flagged only for module-level `BUILDERS` dictionaries at lines 303, 874.

## Keep (verified legitimate)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:41`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:42`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:43`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:12`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:44`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:45`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:46`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:47`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:48`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:49`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:50`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:51`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:52`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py` — `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:53`
- `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` — `src/superclaude/skills/sc-post-release-protocol/SKILL.md:71`
- `src/superclaude/skills/sc-reflect-protocol/__init__.py` — `tests/unit/test_cli_install.py:247`; empty package marker.
- `src/superclaude/skills/sc-release-split-protocol/__init__.py` — `tests/unit/test_cli_install.py:259`; empty package marker.
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` — `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:19`; identical plugin copy exists.
- `src/superclaude/skills/sc-task-protocol/__init__.py` — `tests/unit/test_cli_install.py:267`
- `src/superclaude/skills/sc-validate-tests-protocol/__init__.py` — `tests/unit/test_cli_install.py:286`
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` — `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:5`; identical plugin copy exists.
- `src/superclaude/tools/__init__.py` — `Makefile:520` runs `superclaude.tools.arch_lint`, which needs this package.
- `src/superclaude/tools/arch_lint.py` — `Makefile:520`
- `tests/__init__.py` — `tests/asks/test_decision_decide_commands.py:20` imports through the `tests` package.
- `tests/adversarial/test_scoring_contract_376.py` — `pyproject.toml:103` (pytest discovery)
- `tests/agents/test_agent_frontmatter_policy.py` — `pyproject.toml:103`
- `tests/agents/test_codegraph_rosters.py` — `pyproject.toml:103`
- `tests/agents/test_tavily_tool_parity.py` — `pyproject.toml:103`
- `tests/agents/test_workflow_reviser_readonly.py` — `pyproject.toml:103`
- `tests/asks/__init__.py` — `tests/asks/test_decision_decide_commands.py:20`
- `tests/asks/conftest.py` — `pyproject.toml:103`; pytest loads it automatically.
- `tests/asks/test_asks.py` — `pyproject.toml:103`
- `tests/asks/test_decision_append.py` — `pyproject.toml:103`
- `tests/asks/test_decision_classified.py` — `pyproject.toml:103`
- `tests/asks/test_decision_consumers.py` — `tests/asks/test_decision_decide_commands.py:20`
- `tests/asks/test_decision_cursor.py` — `pyproject.toml:103`
- `tests/asks/test_decision_decide_build.py` — `pyproject.toml:103`
- `tests/asks/test_decision_decide_commands.py` — `pyproject.toml:103`
- `tests/asks/test_decision_decide_docs.py` — `pyproject.toml:103`
- `tests/asks/test_decision_decide_record.py` — `pyproject.toml:103`
- `tests/asks/test_decision_decide_reply.py` — `pyproject.toml:103`
- `tests/asks/test_decision_decide_route.py` — `pyproject.toml:103`
- `tests/asks/test_decision_limits.py` — `pyproject.toml:103`
- `tests/asks/test_decision_matching.py` — `tests/asks/test_decision_decide_record.py:17`
- `tests/asks/test_decision_rollup.py` — `pyproject.toml:103`
- `tests/asks/test_decision_store.py` — `pyproject.toml:103`
- `tests/asks/test_decision_view.py` — `pyproject.toml:103`
- `tests/asks/test_failclosed_sentinels.py` — `pyproject.toml:103`
- `tests/asks/test_module_check.py` — `pyproject.toml:103`

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
