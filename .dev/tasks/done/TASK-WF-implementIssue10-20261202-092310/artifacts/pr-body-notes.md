# Notes for the pull request body (issue 1007, RP-10)

## What changed

- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: `--t2-engine panel` is accepted (section 3.1), the engine audit keys list `panel` (sections 5.4 and 9.2), and section 4.3a gains the "Panel-mode steps" block. Contract 1.9.0 and every stable field are unchanged; every panel field goes under `telemetry:`.
- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`: the findings-block brief line also applies to a `panel` run.
- `tests/cli/reflect/test_panel_engine.py` (new, 11 tests): flag and default, legacy never calls the panel, the panel block, the manifest recipe, panel lint, the `@wonsol` resolution.
- `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`: the G-Q1 rule, written and committed before any run.
- `.dev/research/review-panel-unify/rp-10-gq1-results/`: `RESULT.md`, `ledger-regrade.json`, `key.json`, `NO-FLIP.md`.
- The workflow package, archived at `.dev/tasks/done/TASK-WF-implementIssue10-20261202-092310/`, with its ledger and evidence (the plan's own files, `return-contract.yaml` included, keep the `to-do/` paths they were written with; the reflect pre-review report is now at `artifacts/reflect-1/REPORT.md` in that folder).

## Decisions in the owner's words (2026-12-02, relayed by the coordinator)

- Decision 2, "yes run live run": the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b).
- Decision d5, "wonsol": the panel template that reflect's panel engine and spec-panel both resolve is `wonsol`. The reflect shadow engine keeps `@reflect-pre`; the panel engine does not use it. In the anthropic-only environment `@wonsol` keeps 2 reviewers where `@reflect-pre` keeps 3.
- Plan decision P1, confirmed by the coordinator: under `panel` the panel owns reviewer selection and findings capture; the verdict stays the legacy Wave 4 debate, so contract 1.9.0 and the verdict tests are unchanged.

## G-Q1

G-Q1: INVALID (rule: `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, result: `.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md`); default engine: legacy

No live run was made: 0 of 42. The session that ran this plan could not start headless Claude processes (its launch guard refused, and it was not worked around), and its `opus`, `sonnet` and `haiku` aliases resolved to gateway ids (`claude-gw-tier1a[1m]`, `claude-gw-tier1b[1m]`), not the ids the tier file pins, so the ledger re-grade it did run is not counted. This is not evidence for or against `panel`. The default stays `legacy`. A valid result needs the 42 runs of section 4 of the rule, from a session that may start headless processes and whose aliases resolve to the pinned ids; the rule needs no change for that.

## Gate

G-A on `6458cd615` (`origin/integration` at `213dea054` is an ancestor): `make sync-dev` and `make verify-sync` exit 0; `make lint` clean; pytest 1337 passed, 1 skipped (RP-1's record at `ef96fe409` was 1326 passed, 1 skipped; the 11 extra are the new tests); `grep -c "def test_"` of `test_verdict_mapping.py` prints 38. G-contract: `contract.py` and `panel_lint.py` show no diff. Logs: `./artifacts/g-a.log`, `./artifacts/g-contract.log`.

## Effects to know about

- If the default ever flips, every `/sc:workflow` run changes behaviour, because workflow calls reflect with defaults (card D2-b). Nothing flipped here.
- Files outside the issue's own list: `refs/reviewer-spec.md`, the G-Q1 rule file and the G-Q1 results folder.
- The reflect pre-review of the plan (`artifacts/reflect-1/`) predates the owner decisions and was an abbreviated pass by the planning session.
- One minor review note was recorded and not edited: shadow step 3 still says the findings-block line is added only when the engine is `shadow`; the panel block says `shadow` or `panel` and governs in panel mode.
- Not run: the panel engine prose has not been exercised by a live reflect run.
