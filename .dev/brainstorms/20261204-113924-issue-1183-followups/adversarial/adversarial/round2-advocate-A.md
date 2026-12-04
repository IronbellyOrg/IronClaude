# Round 2 rebuttal: advocate for variant A (architect persona)

## Responses to criticism

Paths below are relative to the repository root; `SK` is `src/superclaude/skills/sc-issue-protocol`.

**From B**

1. *A breaks the header schema of design 3.2 without a `schema_version` bump (X-001, C-007).* **Conceded**, and new evidence makes the concession stronger than Round 1's. My Round 1 claim was that the shipped `range_quantiles: ["p25","p50","p75"]` records a true fact (the stored set). It records that set only by accident: `estimate_table.py:124` copies `policy["range_quantiles"]["illustration"]`, and `table.py:324` refuses any build where that illustration differs from the tool's own `QUANTILES` (`table.py:42`, p25, p50, p75). The stored set is therefore fixed by code and already visible as the keys of every `families` record; it is not a header fact anywhere in design 3.2. `.dev/estimation/policy.json:37-40` marks `range_quantiles` as owner value `O-6` with `p25,p50,p75` as an illustration, and `design-spec.md:87` says every null or empty value in the header policies "is a value Clay sets". So the header key means the owner range, not the stored set, and A's rename to `stored_quantiles` solved a problem that does not exist.
2. *`spec_route` has no named consumer (C-005).* **Conceded.** I searched for a reader of `apply`'s whole output beyond the tests and found none; the raised summary line itself (first word `brainstorm`, followed by the raise wording) is the record, and the end-to-end test can assert it directly.
3. *FR-012 adds code to a path that handles non-public names for an item decided "leave as is".* **Conceded.** It was owner-optional in A; drop it. Item 6 keeps only the decision record in the evidence file.
4. *A misses the watcher design-doc sentence.* Conceded in Round 1; the inventory below now settles the whole list.

**From C**

1. *A's malformed-route fallback depends on the consumer.* **Conceded for an unknown word**: `brief.py:174-175` raises `bad-route` for anything outside `ROUTES`, so B's guard (raise any first word that is not `brainstorm` when this call wrote `complex`) is adopted. **Rebutted for duplicate lines**: the template has exactly one route line at line 10 (`tests/skills/test_issue_estimate_claim_wiring.py:207`, `:212`), so two lines mean the worker broke its template. Refusing them goes through the same path as `_refusal` (`estimate_lookup.py:1347-1355`) and drops the whole estimate block for that claim, a larger loss than the ambiguity. Leaving them byte-equal with no raise is the smaller, honest failure; I name it as a residual instead of adding a refusal.
2. *A and B leave the failure path unresolved (X-002).* **Rebutted.** On an unusable estimate `_apply` returns at `estimate_lookup.py:1544-1548` before `_headline`, so `Complexity:` is still the worker's own word and nothing has gone stale. A pair of `complex` with `design` there is a breach of `SK/refs/claim.md:61` ("every Complex issue, is `brainstorm`"), not the defect item 2 names. Rule f (`SK/refs/claim.md:82`) and its pins (`test_issue_estimate_claim_wiring.py:123`, `:595-596`) stay true. C itself conceded this needs an owner decision; it is not part of the fix.
3. *A changes the header contract instead of repairing its values.* **Conceded** (see B-1).
4. *A's null assertion alone is insufficient because the record test can skip.* **Partly conceded.** The registry is tracked, so the line runs in CI; but a hermetic thin-class fixture costs a few lines and survives a clean checkout, so add it next to A's one-line invariant.
5. *Tests should reach the consumers.* **Conceded**: add C's apply-then-`brief.build` check with a hostile reason string. The rendered launch-prompt test is not needed while `templates/launch-prompt.md` does not change.

## Route-rule inventory

Searched `src/`, `docs/`, `tests/`, `.dev/estimation/` and `plugins/` with Grep for `spec-route`, `spec_route`, `spec route`, `stays as the`, `worker wrote`, `No code judges`, `judges it`, `no step derives`, `derives it`, `leaves ... spec-route ... alone`. Hits about unrelated subjects (sweep, observe, watcher setup, ledger, proposal) were read and dropped. `plugins/superclaude/skills/` has no `sc-issue-protocol` copy (Grep, no file), so no mirror edit exists. Verdict key: **CHANGE** (states the old rule or fails at run time after the raise), **STAY** (reads the first route word or states the worker's own writing rule, which does not change), **PIN** (a test).

| # | File:line | Quoted text (shortened) | Verdict | Listed by |
|---|---|---|---|---|
| 1 | `SK/refs/estimate.md:33` | "no step of the claim derives it again after the switch yet, so it stays as the accuracy worker wrote it" | CHANGE | A, B, C |
| 2 | `SK/refs/estimate.md:40` | ownership row: "accuracy worker (no step derives it from the two lines above yet)" | CHANGE | A, B, C |
| 3 | `SK/refs/estimate.md:63` (end of Phases paragraph) | "The `spec-route:` line stays as the accuracy worker wrote it." | CHANGE | A, B, C |
| 4 | `SK/refs/claim.md:64` (Step 4b) | "`spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value" | CHANGE | A, B, C |
| 5 | `SK/SKILL.md:104` (Wave 4) | "(`spec-route:` stays as the worker wrote it)"; failure "never ... changes ... `spec-route:`" | CHANGE first clause; failure clause STAY | A, B (C missed) |
| 6 | `docs/designs/issue-watcher-status-pipelines.md:77` | "The claim worker that writes `issue-summary.md` judges it ... No code judges it and no issue text reaches the brief." | CHANGE (last sentence; the worker still judges first) | B only |
| 7 | `.dev/estimation/evidence/estimator-status.md:7` | "and `spec-route:` stays as the accuracy worker wrote it (`refs/estimate.md`, Phases)" | CHANGE (not installed, not hashed) | C only |
| 8 | `SK/scripts/estimate_lookup.py:247-262` (apply docstring, Phases) | names only `Complexity:` and `Effort estimate:`; silent on the route | CHANGE by addition (one sentence on the raise) | A, B |
| 9 | `SK/refs/claim.md:61` | worker writes the one route line; "every Complex issue, is `brainstorm`" | STAY: the worker's rule is unchanged and is the rule the raise enforces | all keep |
| 10 | `SK/refs/claim.md:82` (rule f) | failure "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone" | STAY under A/B (C would change it) | A, B |
| 11 | `SK/refs/claim.md:86` | "The summary template, the worker's job, the `spec-route` rule and the hours rubric below do not change." | STAY: scoped to the criteria handoff; the worker's rule does not change | none listed; checked here |
| 12 | `SK/refs/claim.md:96` | "the rubric stays as the fallback" for `Complexity:` and `Effort estimate:` | STAY: not about the route | none |
| 13 | `SK/refs/claim.md:103` | `spec` runs design "or `/sc:brainstorm` then `/sc:design`, by the `spec-route:` line the summary carries" | STAY: reader | none |
| 14 | `SK/templates/issue-summary.md:10` | `- spec-route: <design \| brainstorm> — <one-line reason> (... always for Complex ...)` | STAY under A/B (C would change it) | A, B |
| 15 | `SK/templates/launch-prompt.md:59` | "`/sc:design` when ... `spec-route: design`, otherwise `/sc:brainstorm`, followed by `/sc:design` for an issue of high complexity or scope" | STAY: a raised line never contains `spec-route: design` | A, B (C would change it) |
| 16 | `src/superclaude/core/WORKER-CONTRACT.md:421` | Spec runs design when the summary "has `spec-route: design`" and brainstorm when "`spec-route: brainstorm`" | STAY: the raised line starts `- spec-route: brainstorm` | A names it as a reader |
| 17 | `src/superclaude/cli/issue_pipeline/brief.py:11`, `:174-175` | route read from the line; anything outside `ROUTES` raises `bad-route` | STAY: reader; motivates B's guard | all |
| 18 | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:3` | "chosen from the `spec-route:` line of issue-summary.md" | STAY: reader | none |
| 19 | `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | comment "spec-route stays with the worker"; needle ends "`spec-route:` stays" | PIN, CHANGE with edit 4 | A, B |
| 20 | `tests/skills/test_issue_estimate_claim_wiring.py:521-528` (in `test_end_to_end_filter_agent_output_lookup_and_apply`) | `outside_after == expected` (only two lines change) and `for label in ("spec-route", "Type"): ... == before` | PIN, **fails at run time** after the raise: fixture `:296` is `design — ...` and apply writes `complex` (`:525`) | A (T-11), B, C |
| 21 | `tests/skills/test_issue_estimate_claim_wiring.py:123`, `:595-596` | failure leaves the three lines | PIN, STAY (rule f regression guard) | A, B |
| 22 | `tests/skills/test_issue_estimate_claim_wiring.py:202`, `:207`, `:212` | route line above the block; exactly one; at line 10 of the template | PIN, STAY | A, B |
| 23 | `tests/skills/test_issue_estimate_apply.py:1242` | `text.count("- spec-route:") == 1  # never the lookup script's line` | PIN, comment CHANGE; count stays (raise is in place); fixture `:92` uses a hyphen separator `design - a reason`, so the first-word match must not depend on the em dash | A, B, C |
| 24 | `tests/issue_pipeline/test_brief.py:103-112` | name "..._not_decided_by_code"; docstring "the claim worker writes ...; the brief only reads it" | PIN, rename and docstring CHANGE; assertions STAY | A, B, C |
| 25 | `tests/skills/test_issue_protocol.py:2842` | "`spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`" | PIN, STAY (pins row 13) | none |

Negative evidence: no test pins rows 6, 7 or the "no step derives it" wording (Grep on `tests/` for `No code judges`, `judges it`, `no step derives`, `stays as the`: only rows 19 to 21 hit). The three tests that read the watcher design doc (`test_brief.py`, `test_worker_contract.py`, `test_issue_protocol.py`) do not grep line 77.

## Updated assessment

A's lasting contribution is structure, not the header idea: a separate route function called right after `_headline` (accepted by B), numbered tests with a regression assertion per row, quoted replacement text for every edit, the Wave 8 hash-order check, and the named residual gap. Its two content positions that lost (header rename, `spec_route` key) both fall on evidence, and I withdraw them. The merged spec should be A's skeleton carrying B's route guard, B's shared block finder, C's explicit-null preservation and consumer test, and the eight CHANGE rows of the inventory.

Shared assumption A-002 is now settled: **REJECT as stated, closed by this inventory.** Every variant missed at least one CHANGE row (A: 6, 7; B: 7; C: 5, 6). The full CHANGE set is rows 1 to 8 plus test rows 19, 20, 23, 24. Row 20 is the one that matters most for the implementer: it is not a stale sentence but a test that goes red the moment the raise works, so the merged spec must list its new `expected` value.

## New evidence

1. `src/superclaude/cli/estimate/table.py:42` and `:324`: the stored quantile set is fixed by the tool, and the build refuses a `policy.json` illustration that differs from it. The shipped header value p25, p50, p75 is that illustration copied at `estimate_table.py:124`, not a deliberate record of what is stored. This removes A's only argument for `stored_quantiles`.
2. `.dev/estimation/policy.json:37-40`: `range_quantiles` is owner value `O-6`, `owner_value: true`; the design header (`design-spec.md:77`, `:87`) lists it among the values "Clay sets". The owner value today is `["p25","p75"]` (`SK/refs/estimate.md`, constants block). So the header key, filled correctly, holds `["p25","p75"]`.
3. `estimate_table.py:50-69`: `definitions_hash` already locates the one block holding `estimate_constants` and refuses zero or two; it does not parse the JSON. A shared finder therefore adds one `json.loads` on bytes the build already isolates, and the existing zero-or-two refusal comes for free.
4. `estimate_lookup.py:862-901`: the claim-time reader already checks `primary_idle_s` against the table's thresholds, `clock_end` against merge or close, and `range_quantiles`, and names each failure. The lookup never reads these three keys from the header (`:930-933`, `:1414` read only `idle_thresholds_s`). A second membership validator at build time guards a value no program reads.
5. The inventory itself (row 20, row 23's hyphen fixture, row 11's out-of-scope "do not change" sentence that must stay).

### What the new evidence decides for the open points

- **X-001 / C-007**: hybrid of B and C. Keep the three keys and `schema_version` "1". Fill `primary_idle_s`, `clock_end` and `range_quantiles` from the constants block at build time through B's shared finder, so the header holds 900, `merge`, `["p25","p75"]`. Copy an explicit null as null (C). Label them in `estimate_table.py`'s docstring and the ownership text as "the owner values at build time; claims read the live block". No header-match test against the shipped JSON in CI (it couples every owner edit to a rebuild, against `SK/refs/estimate.md:71`); instead one unit test that builds from a fixture block and checks the three values. If the owner wants the coupling, that is B's Q3 for the owner.
- **C-008**: B's level of strictness plus C's no-partial-output rule. Refuse a missing, duplicated or unparseable block, or a missing key, with `EstimateTableError` before anything is written; do not re-validate value membership (point 4).
- **C-005**: drop `spec_route`.
- **X-003**: B's guard (any first word other than `brainstorm`, after this call wrote `complex`, becomes `brainstorm`); zero or two route lines are left byte-equal, never inserted, never refused; the two-line case is a named residual.
- **X-004**: no template change in this pull request; `launch-prompt.md:59`'s vague "for an issue of high complexity or scope" is a separate follow-up.

## Final positions

| Point | My final position | Concession |
|---|---|---|
| X-001 | Hybrid B/C: keep the three header keys and schema 1; fill from the constants block at build time (900, `merge`, `["p25","p75"]`), nulls kept as null, labelled as build-time copies; unit test on a fixture block, no CI match against the shipped file | Yes |
| X-001 `range_quantiles` shape | The owner range `["p25","p75"]`; the stored set p25, p50, p75 stays implied by `QUANTILES` (`table.py:42`) and the `families` keys, not a header key | Yes |
| C-005 | No `spec_route` output key; the raised summary line is the record | Yes |
| C-008 | Shared block finder; refuse missing, duplicated or unparseable block or a missing key before writing; no second membership validator | Partial (adopt C's no-partial-output rule) |
| X-003 | B's guard for any non-`brainstorm` word after this call wrote `complex`; zero or two lines left byte-equal, no insert, no refusal, two-line case named as residual | Partial (unknown word yes, duplicates no) |
| X-004 | No template change; launch-prompt wording is a follow-up | No |
| X-002 | No route repair on a failed estimate job; rule f stays; Q-2 residual | No |
| C-001 | A's separate function after `_headline` | No |
| A-002 | Rejected as stated; inventory above is the complete CHANGE list (rows 1 to 8, 19, 20, 23, 24) | n/a |
| FR-012 (`RebuildError` message) | Dropped | Yes |
