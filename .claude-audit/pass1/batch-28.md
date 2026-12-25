# Batch 28 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` — [wiring] Live driver of the iteration planning skill (named in its SKILL.md:15, 17), but has `add_args: Callable | None = None` at lines 128 and 139; the wiring path needs checking.
- [ ] `src/superclaude/skills/sc-reflect-protocol/__init__.py` — Empty file in a hyphen-named skill folder that cannot be imported as a Python package; Makefile:133 and Makefile:203 skip `__init__.py` on sync; grep `sc_reflect_protocol` in src, tests, scripts: 0. Likely a leftover, no loader found.
- [ ] `src/superclaude/skills/sc-release-split-protocol/__init__.py` — Empty file in a hyphen-named skill folder; never copied by sync (Makefile:133); grep `sc_release_split_protocol` in src, tests, scripts: 0. Likely a leftover, no loader found.
- [ ] `src/superclaude/skills/sc-task-protocol/__init__.py` — One comment line (`# sc-task skill package`) in a hyphen-named skill folder; never copied by sync (Makefile:133); grep `sc_task_protocol` in src, tests, scripts: 0. Likely a leftover, no loader found.
- [ ] `src/superclaude/skills/sc-validate-tests-protocol/__init__.py` — One comment line in a hyphen-named skill folder; never copied by sync (Makefile:133); grep `sc_validate_tests_protocol` in src, tests, scripts: 0. Likely a leftover, no loader found.
- [ ] `tests/__init__.py` — Needed as the package marker (tests/asks/test_asks.py:22 does `from tests.sweep.conftest import`), but its text is stale: it names `unit/`, `integration/`, `fixtures/` folders and `__version__ = "0.4.0"`, which nothing reads (grep `tests.__version__`: 0).

## Keep (verified legitimate)

- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` — the one ClickUp HTTP helper (referenced by: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:31)
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py` — team file loader and validator (referenced by: sc-iteration-clickup-protocol/scripts/iterclick.py:35)
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py` — read-only GitHub issue reader (referenced by: sc-iteration-clickup-protocol/scripts/iterclick.py:32)
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/items.py` — builds the wanted ClickUp items (referenced by: sc-iteration-clickup-protocol/scripts/iterclick.py:36)
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py` — reads the planning run's files (referenced by: sc-iteration-clickup-protocol/scripts/iterclick.py:37)
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py` — preview text and plan code (referenced by: sc-iteration-clickup-protocol/scripts/iterclick.py:38)
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py` — review of the previous iteration (referenced by: sc-iteration-clickup-protocol/scripts/iterclick.py:33)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/__init__.py` — empty package marker that makes `from lib import` work (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:30)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py` — wave 11 board writes (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:30)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py` — wave 6 owner assignment (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:32)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py` — approval brief builder (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:33)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py` — wave 2 issue cards (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:34)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py` — wave 13 close and status block (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:35)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py` — team file loader and validator (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:36)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py` — every GitHub call of the skill (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:55)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py` — wave 8 handoff files (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:37)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py` — wave 0 intake reads (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:38)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/keys.py` — display keys and issue identities (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:56)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py` — wave 4 cross-issue links (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:39)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py` — wave 10 read-only live check (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:40)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py` — wave 7 plan self-check (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:41)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py` — PLAN.md and overview text (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:42)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py` — wave 9 plan review (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:43)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py` — live reads before the plan review (referenced by: sc-iteration-plan-protocol/scripts/lib/qa.py:12)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py` — owner-facing names and times (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:44)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py` — append-only rulings table (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:45)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py` — wave 5 in/out selection (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:46)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py` — wave 1 GitHub snapshot (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:47)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py` — run folder log and state file (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:48)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py` — the only TSV reader and writer (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:49)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py` — wave 3 themes (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:50)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py` — worker stub fill check (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:51)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py` — wave 7 work map (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:52)
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py` — wave 10 planned writes table (referenced by: sc-iteration-plan-protocol/scripts/iterplan.py:53)
- `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` — git and manifest helper of the post-release skill (referenced by: src/superclaude/skills/sc-post-release-protocol/SKILL.md:71; tests/docs/test_post_release_docs.py:64)
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` — computed stop rule of the review loop (referenced by: tests/review/test_review_stoprule_roundtrip.py:40; 16 mentions in its own SKILL.md)
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` — plan repair and gate helper of /sc:workflow (referenced by: tests/skills/test_plan_gate.py:19; 3 mentions in its own SKILL.md)
- `src/superclaude/tools/__init__.py` — package marker for internal tooling (referenced by: Makefile:520 via `python -m superclaude.tools.arch_lint`)
- `src/superclaude/tools/arch_lint.py` — duplicate-constant checker (referenced by: Makefile:520; tests/contracts/test_arch_lint.py:18)
- `tests/adversarial/test_scoring_contract_376.py` — pytest-discovered test; its target `src/superclaude/skills/sc-adversarial-protocol/scripts/validate_scoring.py` exists (pytest `test_*.py` convention)
- `tests/agents/test_agent_frontmatter_policy.py` — pytest-discovered test pinning agent frontmatter; targets `src/superclaude/agents` and `plugins/superclaude/agents` (pytest `test_*.py` convention)
- `tests/agents/test_codegraph_rosters.py` — pytest-discovered test; its four target agent files exist under `src/superclaude/agents/` (pytest `test_*.py` convention)
- `tests/agents/test_tavily_tool_parity.py` — pytest-discovered test over `src/superclaude/agents/**/*.md` and `skills/**/*.md` by rglob (pytest `test_*.py` convention)
- `tests/agents/test_workflow_reviser_readonly.py` — pytest-discovered test; targets `src/superclaude/agents/workflow-reviser.md` and `sc-workflow-protocol/refs/remediation.md` both exist (pytest `test_*.py` convention)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

Method note: the first lines of all 50 files were read. `.dev/` was not searched. The four skill-folder `__init__.py` files were not checked against the wheel build (`pyproject.toml:74` packages the whole `src/superclaude` tree), and the existence of `plugins/superclaude/agents` was not verified.

## Summary

- DELETE: 0 | REVIEW: 6 | KEEP: 44 | .gitignore: 0
