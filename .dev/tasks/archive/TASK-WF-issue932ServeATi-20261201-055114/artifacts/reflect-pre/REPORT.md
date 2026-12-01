# Pre-execution review of TASK-WF-issue932ServeATi-20261201-055114

Mode: pre (UC-1), advisory. Scope actually run: Tier 1 equivalent. One independent `reflect-reviewer` agent (read-only) audited the plan against `./source.md`. Not run: the blind calibrator, the evidence-validator agent, the Tier 2 ensemble. This report is the reviewer's result transcribed by the coordinator; every file:line below was read by the reviewer.

Verdict: FAIL (2 blocking findings).

finding_counts: {blocking: 2, label_high: 0, medium: 5, note: 6}

## Findings

### B1 Blocking (Decision): `curation(agent=...)` raises when tier mode is off or the rules are broken

Plan location: Task 1, bullet `curation(agent=False)`: "keep the `every` dict ... return `"tiers": every`".
Evidence: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:228-235`. `every` is assigned only inside `if on:` and inside the `try`. With tier mode off, or when `tier_access` raises (the `tier_problem` case, `models.py:628-632`), `every` is never bound, so returning it raises `UnboundLocalError`. That breaks Task 1's own acceptance check (a broken rules entry still gives the same 400) and every request when tier mode is off.
Change: say to initialise `every = {}` next to `tiers, problem, access = {}, "", None`, and build `tiers` from it.

### B2 Blocking (Decision): the named-model test passes without the feature

Plan location: Task 2, bullet 3 (named-model test), and the acceptance criterion "each new test fails when Task 1's `agent` handling in `_post` is removed".
Evidence: `local-gateway-alias-proxy.py:706-711` and `tests/unit/test_ccsession_tiers.py:827-832`. Today a model outside every allowed tier gets `named_fallback` returning None and the request is forwarded unchanged. The stand-in gateway answers any model with 200, so an agent request for `claude-opus-5-5` returns 200 with `models_called() == ["claude-opus-5-5"]` with or without the feature.
Change: make the test tell the two paths apart. Script the gateway (`gateway.script`, test file line 809) so the first model of that tier fails with a switch error, assert the agent request fails over to the next model of that tier's list, and assert the same request without the header does not. State which assertion is the discriminator.

### M1 Medium: tie-break can route an agent that names an in-role model through an out-of-role tier

`named_fallback` (`local-gateway-alias-proxy.py:447-452`) picks the best `(position, tier number, letter)`. With every tier visible, `gpt-6.1-sol` (position 1 in tier 1b, position 5 in tier 2) would be served through tier 1b for a Member agent. Goes beyond the request. Decide the tie-break (prefer allowed tiers whenever the model is in one) and pin it with a test and a doc sentence.

### M2 Medium: two acceptance checks have no test

The agent-header variant of the broken-entry test (`tests/unit/test_ccsession_tiers.py:3589-3597`) and "`/__ccsession_shim` unchanged".

### M3 Medium: "base integration" and the pull request are not in the plan

`source.md` says base integration. No task opens the pull request.

### M4 Medium: the claim that the Member list omits tier 2b is not evidenced in the source

It contradicts `README.md:694` (`*=tier2:tier2,tier3,tier4`) and the test comment at `tests/unit/test_ccsession_tiers.py:3406-3407`. The issue text says MODEL-TIERS.md omits 2b and the live env rule has `tier2,tier2b,tier3,tier4`.

### M5 Medium: README lines 710-711 and 729-735 go stale or circular

"the shim refuses requests for other tiers" needs "for the person's own requests"; the no-added-exposure argument should cite the advisory-limit paragraph.

### Notes (form only)

N1 Constraints bullet 2 says "Edit `src/superclaude/` only" but Tasks 2 and 3 edit tests, docs and the changelog. N2 "Every agent request has it" rests on 3 requests of one agent type. N3 Say the audit line goes after the tier is found. N4 `make verify-sync` can fail while the Task 4 probe agent file exists. N5 The MODEL-TIERS.md quote is split across two lines. N6 The Orca command spelling and an existing isolated-shim recipe (`docs/testing/v5.0.0/sysop/E01-ccsession-tier-policy.md:313-317`).

## Checked and correct

All files, symbols, line numbers and caller claims in the plan (curation callers: `pretty`, `transform_models`, `named_fallback`, `Handler._handle_health`, `Handler._forward_tier`; `named_fallback` and `_forward_tier` only from `_post`); the capture claim (header on the 3 agent requests only, lines 89, 160, 196 of the capture); requirement mapping R1 to R8 (R8 "base integration" is M3).

## Not checked

Other repo docs or tests that say the shim "refuses" tiers (the reviewer's search tool failed late). The text of issue 932 was not available to the reviewer.
