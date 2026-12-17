# Summary: #1007 [Review Panel RP-10] Reflect `panel` engine, opt-in

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1007
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`): over 16 hours and more than one subsystem (reflect skill prose, the shared review kernel, tests, plus a quality gate and a default-behavior change)
- Effort estimate: 24 hours (about 16 hours for the opt-in engine, prose, tests and G-A; about 8 hours for the G-Q1 decision rule, ledger re-grade, runs and scoring; the live runs themselves add model cost that no source quantifies, Not known yet)
- spec-route: brainstorm: Complex always goes to brainstorm and then hands off to `/sc:design`; also the body leaves open what is authoritative under `panel` (reviewer selection, findings parsing, verdict)

## What the issue asks for

Make `--t2-engine panel` work as an opt-in Tier 2 engine in the reflect skill, leaving `legacy` as the default. Today `panel` is rejected with "ships in Stage 3" (SKILL.md line 87). The owner answered D3-b on parent #992: the default may flip to `panel` inside this issue, but only after the blind-scored comparison G-Q1 passes. D7-a (hand-run rig hosts the quality evals) and D8-a (the headless-Claude rule covers #487 only) are answered, so the not-planned close in the body's N2 does not apply.

Facts for the coordinator. No tasklist exists for 1007, so the claim is made at stage plan (plan, then implement). PRs 1072 (issue 1006), 1071 (1004), 1070 (1003), 1068 (1002), 1067 (1001) and 1064 (1000) are open with files only on their branches, and #1006 is still open; the owner lifted the rule that a step waits for the one before it to close. RP-4's plan (PR 1067 branch) is not on integration.

G-Q1 needs live model runs (reflect Tier 2 reviewers for legacy and panel on the same inputs, concurrently, then blind scoring); its cost is Not known yet. The default flip needs the opt-in engine merged, G-Q1 passing to a decision rule written first, and then the default edited at SKILL.md lines 87, 311, 313, 328, 453-455 and 952-954 with the pinned skill tests moved. Per the coordinator, no live model run starts and the default does not flip without the coordinator's go; the engine work, tests, G-A and the G-Q1 decision rule need no live run.

Main findings of the accuracy check: the rejection is skill prose, not Python (`cli/reflect/` has no `--t2-engine` code), so the body's allowed-file list (`runner.py`, `commands.py`, `config.py`) is probably wrong and `refs/reviewer-spec.md` is missing from it.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-reflect-protocol/SKILL.md` | Line 87 (flag, `panel` rejected), 309-328 (section 4.3a rules D1 to D5), 338-349 (ten shadow steps), 453-455 (tier decision fields), 706 (contract 1.9.0), 952-954 (telemetry engine fields). The real place of the change. |
| `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` | Line 39: findings-block brief line only for `shadow`; not on the allowed list. |
| `src/superclaude/cli/reflect/` | `runner.py`, `commands.py`, `config.py`, `contract.py`, `panel_lint.py`; no engine code today; no import of `cli/review/`. |
| `src/superclaude/cli/review/` | Shared kernel; `manifest.py:51` already allows `panel`; `panel.py:73` `_REFLECT_MAX_REVIEWERS = 3`. |
| `tests/cli/reflect/test_shadow_skill_contract.py` | Confines SKILL.md edits to sections 3.1, 4.3a, 5.4, 9.1, 9.2, 17.6 and pins the 1.9.0 block. |
| `tests/cli/reflect/test_panel_contract_lint.py`, `test_verdict_mapping.py` | Exists; verdict file must keep its 38 tests and expectations. `test_panel_engine.py` is new. |
| `scripts/reflect_shadow_exit.py` | Stage 2 shadow aggregator; unaffected, but shows the manifest-based run layout. |
| `.dev/eval-workspaces/tasklist-review-panel/` | The hand-run rig that hosts G-Q1 (D7-a). |
| Parent #992, cards D2-b, D3-b, D7-a, D8-a (settled row S13) | D3-b: flip only after G-Q1. D2-b: workflow reaches the panel only via the flip; RP-11 closes as not planned. G-Q1 never blocks a merge. |
| `origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md` | RP-4 plan: cutover order (5.1), gate split (5.2), reviewer cap note. |
| `docs/reference/review-panel-callers.md` | RP-2 caller map: how shadow reaches the kernel. |

## Analysis

- [analyze-reflect-engine.md](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1007/analysis/analyze-reflect-engine.md)
- [accuracy-check.md](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1007/accuracy-check.md)
