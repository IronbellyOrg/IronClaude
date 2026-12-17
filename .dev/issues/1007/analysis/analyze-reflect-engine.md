# Analyze: reflect `panel` engine (issue #1007, RP-10), deep

Target: `src/superclaude/cli/reflect/`, `src/superclaude/skills/sc-reflect-protocol/` (SKILL.md, refs/reviewer-spec.md), `src/superclaude/cli/review/`, `tests/cli/reflect/`.
Focus: architecture and quality. Depth: deep. Read-only. Compared against `origin/integration` at ef96fe409 through `git show` and `git grep` (this checkout is older, so the codegraph index of the working tree was not used).
Codegraph: index_state=not used (checkout older than origin/integration), checked_at=2026-12-02; degraded: graph:stale-checkout.

## 1. How reflect and the panel connect today

- Reflect is a skill (an agent-executed protocol), not a Python state machine. `--t2-engine` is parsed by the agent from SKILL.md:87; the CLI `superclaude reflect run` (`cli/reflect/commands.py`, `run` at line 336, about 17 options) has no engine option, and `git grep -i "t2-engine\|t2_engine"` over `src/superclaude/cli/reflect` returns nothing.
- The rejection of `panel` (SKILL.md:87, "ships in Stage 3") is therefore prose the agent obeys; no code raises it.
- Reflect reaches the shared kernel by calling `superclaude review ...` subcommands from the skill text (SKILL.md:340 `review panel resolve`, then `manifest init/advance`, `cluster`, `verify-citations`; see `docs/reference/review-panel-callers.md:26`). No Python module in `cli/reflect/` imports `cli/review/`.
- The manifest layer is ready: `cli/review/manifest.py:51` `ENGINES = ("legacy", "shadow", "panel")`, and `tests/review/test_review_manifest.py:538` runs `init` with `--t2-engine-requested panel --t2-engine-effective panel`. The skill's own text (87, 313, 328, 453-454, 952-954) is what still says `legacy | shadow`.

## 2. What shadow does that panel must decide about

Shadow (SKILL.md:338-349) runs the panel next to legacy: resolve and freeze, parity check, legacy briefs plus one findings-block line, normalize, legacy calibration, cluster and pre-check, the legacy debate, evidence validator, identity, publish. The legacy debate, calibration, evidence gate and contract builder stay authoritative; shadow changes no verdict, no stable field and no `merge_method`.

An opt-in `panel` engine must say which of these become authoritative: reviewer selection (today the legacy rotation of section 7.1), findings parsing (shadow only records `findings_block_compliance_rate`), clustering (telemetry only today), and the verdict (legacy debate today). The issue does not say; RP-4 (open PR #1067) records the cutover order (section 5.1) but not those choices in the parts read. This is the main design gap and the reason this is a design-level task.

## 3. Findings

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| A1 | High | The issue's allowed-file list centres on `runner.py`, `commands.py` and `config.py`, but the engine lives in SKILL.md prose. Following the list literally would add dead Python and leave the rejection in place. | SKILL.md:87; empty `git grep` on `cli/reflect` |
| A2 | High | `refs/reviewer-spec.md:39` ties the findings-block brief line to the effective engine being `shadow`; a `panel` engine that needs structured findings must change it, and it is not an allowed file. Any other file needs the owner's go. | reviewer-spec.md:39 |
| A3 | Medium | SKILL.md edits are confined by `test_skill_changes_are_confined_to_the_allowed_sections` to sections 3.1, 4.3a, 5.4, 9.1, 9.2, 17.6 (`git diff HEAD`). Lines 87, 309-349, 453-454 and the telemetry lines 952-954 fit. Wave 3 text in other sections (for example section 7.1 reviewer rotation) cannot change without editing that test (not an allowed file). | `tests/cli/reflect/test_shadow_skill_contract.py` (test around lines 52-77) |
| A4 | Medium | `_REFLECT_MAX_REVIEWERS = 3` caps the reflect panel; designs wider than 3 (the best-measured tasklist shapes were 7 wide) cannot run in reflect. RP-4 records this and leaves the cap alone. | `cli/review/panel.py:73`; RP-4 section 5.1 |
| A5 | Medium | After a default flip, "with `--t2-engine legacy` the panel code is never called" is still testable only with an explicit `legacy` flag; the default-path text at SKILL.md:87, 311, 313, 328 and the pinned `test_shadow_skill_contract` expectations all say "default legacy" and must move together. | SKILL.md:87, 311; contract test |
| A6 | Medium | A flip moves workflow too: workflow's Wave 4 calls `/sc:reflect` with defaults (RP-2 doc, `sc-workflow-protocol/SKILL.md:91`), so the flip is the only way workflow reaches the panel (D2-b). The flip therefore changes behavior for every `/sc:workflow` run, not just for reflect users. | `docs/reference/review-panel-callers.md:27`; parent D2-b |
| A7 | Low | `panel_lint` is hard-wired to the shadow layout (`panel/manifest.json`, `adversarial/merged-verdict.yaml`, interactive layout only; unattended `nested/adversarial-<n>/` not covered). A `panel` run must produce the same layout or the lint needs an extension (`panel_lint.py` is in `cli/reflect/` but not on the allowed list). | `panel_lint.py:1-12` |
| A8 | Low | Contract risk is low if the panel engine writes only into `telemetry:` and keeps `merge_method` values: contract 1.9.0 is pinned by the fixture and `panel_lint` L2 and L3. | SKILL.md:706; `panel_lint.py:323,338` |

## 4. G-Q1 and the default flip (what the coordinator asked to be stated)

**Does G-Q1 need live model runs, and what does it cost?** Yes. G-Q1 is the blind-scored comparison of reflect `legacy` against `panel`. Reflect runs at Tier 2 launch real model reviewers (three, plus the debate and calibration waves), so each scored run is a live model run; concurrent baselines mean the same inputs run through both engines in the same period. The sources do not give a dollar figure or a run count: the cost is Not known yet. The shape of the work, from parent #992 and RP-4:

1. No model needed first: re-grade the 44-defect ledger under the post-#582 consequence rule, then write the decision rule (before any run).
2. Live runs: legacy and panel on the same inputs, concurrently; a run on an unserved, substituted or unknown model is INVALID; a result under the minimum detectable effect is "inconclusive".
3. Blind scoring, hosted on the hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` (D7-a); reflect live runs are allowed (D8-a covers #487 only). Scoring is by judges who do not know which engine produced which result.

**What the default flip under D3-b requires** (all must hold; none is a merge gate, the flip is a separate owner-visible change):

- The opt-in `panel` engine merged first (this issue's engine work, with `panel_lint` clean, `legacy` never calling the panel, verdict tests unchanged, G-contract, G-A).
- G-Q1 run to the pre-written rule and PASS (not "inconclusive", not INVALID).
- Then the flip itself: change the default in SKILL.md:87 and the mirrors at 311, 313, 328, 453-455 and 952-954 (and `test_shadow_skill_contract` expectations), keep contract 1.9.0 stable fields, keep `legacy` selectable.
- If G-Q1 cannot run or does not pass: the default stays `legacy`, no flip, RP-10 closes with the engine opt-in only. (Under the parent's close rule the not-planned wording applies when D7 is b or c or D8 is unanswered or b; neither holds now.)
- Coordinator instruction: do not start any live model evaluation run and do not flip the default unless the coordinator gives a go. Everything else (plan, opt-in engine code and prose, tests, G-A, writing the decision rule, ledger re-grade design) needs no live model run.

## 5. Recommendations

1. At plan stage, settle what is authoritative under `panel` (section 2 above) and name the final allowed files, adding `refs/reviewer-spec.md` and possibly `panel_lint.py` and `test_shadow_skill_contract.py` as owner-go items.
2. Split deliverables: (a) opt-in engine, (b) G-Q1 plan with decision rule and ledger re-grade (no model), (c) G-Q1 live runs and flip, each behind the coordinator's go.
3. Do not edit Python in `runner.py`, `commands.py` or `config.py` unless the plan shows the CLI must take the flag (it takes none today).
4. Keep the diff under 900 changed lines (the body's estimate, INFERRED).
