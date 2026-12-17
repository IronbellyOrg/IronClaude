# Codebase context: issue 1183 follow-ups

Tier: fallback_1 (the Augment search returned HTTP 503 on both queries; codegraph search plus direct Grep/Read were used). Every line below was read from the working tree on 2026-12-04 (branch ironbelly/issue-1183, based on origin/integration).

## Item 2: spec-route

- `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md:10`: the line is `- spec-route: <design | brainstorm> — <one-line reason> (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to /sc:design)`.
- `refs/claim.md:61` (Wave 4): the accuracy worker writes it; `design` only when complexity is Simple or Medium and the issue states an acceptance criterion; every Complex issue is `brainstorm`.
- `refs/claim.md:64` (Step 4b): "`spec-route:` stays as the worker wrote it". `refs/claim.md:82` (failure rule f): a failed estimate job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone".
- `refs/estimate.md:33` and `:40`: the line-ownership table gives `spec-route:` to the accuracy worker in all three phases, with the note "no step derives it from the two lines above yet". `refs/estimate.md:63` repeats "The `spec-route:` line stays as the accuracy worker wrote it."
- `refs/claim.md:103` (Wave 5 step 2): the `spec` stage runs `/sc:design` or `/sc:brainstorm` then `/sc:design` "by the `spec-route:` line the summary carries". `templates/launch-prompt.md:59` repeats it for a launched agent.
- `src/superclaude/cli/issue_pipeline/brief.py:11` and `:101`: the worker brief reads the route (`design` or `brainstorm`) from the summary for the spec stage; `brief.build(..., route)` refuses a route in other stages (`bad-route`).
- `src/superclaude/cli/issue_pipeline/route_floor.py:90`, `:185-203`: `route-floor check` already reads `- Type:` and `- Complexity:` from the summary (regex `^- Complexity: (simple|medium|complex)`). The floor applies to a feature of medium, complex or unreadable complexity, and is skipped for a `--stage` claim (`refs/claim.md:103` step 2a). The `spec` stage launched by the watcher (`--stage spec`) therefore has no floor and relies on `spec-route:` alone.
- Complexity line is rewritten by `estimate_lookup.py` `_headline` (`:1488-1495`): `complex` for a complex change; `simple` or `medium` by `band_simple_medium_h` (4 h) on the breakdown `Total:` when the band is set. A line the estimate cannot set keeps the worker's rubric value.
- Tests that pin today's behaviour (a change must update them deliberately):
  - `tests/issue_pipeline/test_brief.py:103-112` `test_the_spec_judgment_is_recorded_in_issue_summary_not_decided_by_code`: asserts the template line and the claim.md sentences "only when the complexity is Simple or Medium" and "every Complex issue, is `brainstorm`". Its name states the principle that code does not decide the route; a code-side derivation contradicts the name, not the assertions.
  - `tests/skills/test_issue_estimate_claim_wiring.py:111-123` asserts the claim.md Step 4b text "`spec-route:` stays" and the failure text; `:527-530` and `:595-596` assert the `spec-route` line is byte-equal before and after `apply`; `:207` and `:212` assert one `spec-route:` line and its template position.
  - `tests/skills/test_issue_estimate_apply.py:1242` asserts exactly one `- spec-route:` line "never the lookup script's line"; its fixture (`:89-92`) is a medium summary with `spec-route: design`.

## Items 3 and 4: header and headline

- `src/superclaude/cli/estimate/estimate_table.py:119-125`: the header `policies` block hardcodes `"primary_idle_s": None`, `"clock_end": None` and `"range_quantiles": list(policy["range_quantiles"]["illustration"])`. `idle_thresholds_s` comes from `built["idle_thresholds_seconds"]`. The table build has no access to the constants block of `refs/estimate.md` (the owner values: `primary_idle_s` 900, `clock_end` merge, `range_quantiles` p25 and p75).
- `estimate_lookup.py:1477` and `:1484`: `hours = format_decimal(total)`; in phase 3 with a non-thin class and a non-null `adopted_arm` the headline hours are `format_decimal(_dec(evaluated["active"]["p50"]))` (exact class median, e.g. 5.079722), while the basis line shows `p50 5.08`. `format_decimal` is at line 317; the docstring around lines 240-262 is where the item 7 fallback-case note applies.

## Items 5 and 6: working hours and rebuild

- `refs/estimate.md:21-29` defines the time basis as working time (active time under min(gap, T), T = 900 s), "never elapsed time", and sets the allowance to `total_share` 0 (so nothing is added at projection).
- `.dev/estimation/evidence/dataset-rebuild-20261203.md`: refusal text `RebuildError: the inputs read for the rebuild differ from the hashes of the first snapshot` (`rebuild.py:163-166`); the one differing input is the git-ignored `survey-local.json` (manifest records `1ae0fc77fb53`, disk now `118de318d600`); probable cause: commit `6e3cad939` (1 Dec 2026) moved non-public rows into the local file and rewrote the manifests; the old content is not stored, so it cannot be inspected. The same file at line 47 names `./artifacts/fresh-build.py` under `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/`, which moved to `.dev/tasks/done/`. `launch-before-after.md:148-154` quotes the same paragraph.
- A fresh build gave snapshot `941292874988` (55 public records unchanged in coverage classes and active hours versus `4ee616f7a807`).

## Item 7: minor notes (location facts)

- `tests/skills/test_issue_estimate_record.py` asserts the three overhead components at lines 88-98 and lists `"overhead"` among record keys at line 40; the `overhead is None` assertion the note says was lost is not present (grep for `overhead` shows only those lines).
- `src/superclaude/cli/estimate/rebuild.py`: module docstring does not mention the rescan (to be read in full at design time).

## Integration points a design must name

`refs/claim.md` (Step 4b), `refs/estimate.md` (ownership table, Phases), `scripts/estimate_lookup.py` (`apply`, `_headline`, `format_decimal`), `templates/issue-summary.md`, `templates/launch-prompt.md`, `cli/issue_pipeline/{brief,route_floor}.py`, `cli/estimate/{estimate_table,rebuild}.py`, `data/estimate-table.json`, the three test files above, `.dev/estimation/evidence/*`, and `make sync-dev` / `make verify-sync` for the `.claude/` copies.
