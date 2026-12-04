# Round 1 advocate for variant A (architect persona)

## Position summary

Variant A gives the best skeleton: one writer for each derived value, a pure and separately testable route function, a header that holds no copy of an owner value, and a test row for every requirement. Its route mapping is too narrow for an unknown route word, and it misses two stale sentences; both are fixed by small grafts from B and C without changing A's structure.

## Steelman

### Variant B

B's strongest case: the smallest change that closes every item. It puts the raise inside `_headline`, the function that already writes `Complexity:`, adds no output key and no new module, and keeps the header schema that the design and the plan asked for (`design-spec.md:77-87`; `estimator-plan-source.md:74`, "the table header carries ... `primary_idle_s`, `clock_end`, range quantiles"). It is also the only variant that found the stale sentence "No code judges it" in `docs/designs/issue-watcher-status-pipelines.md:77`, and its rule for a complex result (any first word that is not `brainstorm` becomes `brainstorm`) is safer than A's at level `none`, where `brief.py:174-175` refuses any route that is not `design` or `brainstorm`.

### Variant C

C's strongest case: it treats the route line as a safety value and makes every path end in a safe state, including a failed estimate job, a missing line and two lines. It is the only variant that tests the consumers (apply output into `brief.build`, rendered spec prompt), the only one with a hermetic refusal test for item 6, and the only one that saw that `.dev/estimation/evidence/estimator-status.md:7` also says "`spec-route:` stays as the accuracy worker wrote it".

## Strengths claimed

1. **The header keeps a true fact instead of a copy that can go stale (C-007, X-001).** The definitions hash removes the constants block on purpose: "Changing an owner value inside the block therefore never changes the hash" (`estimate_table.py:21-22`, code `:50-69`), and the owner changes a value "by editing the block, with no code change" (`refs/estimate.md:71`). The lookup reads only `idle_thresholds_s` from `policies` (`estimate_lookup.py:930-933`, `:1414`), and `parse_table` checks the header key set but not the key set inside `policies` (`:936`). So A's drop and rename change no claim result. A also keeps a truth B and C would lose: the shipped header today says `range_quantiles: ["p25","p50","p75"]` (read from the shipped JSON), which is what the table stores, while the owner value is `["p25","p75"]` (`refs/estimate.md:83`). B and C would overwrite the stored set with the owner range, so the header would no longer say what the table holds. A's `stored_quantiles` keeps that fact and names it.
2. **A pure seam for the route (C-001).** `_raise_route(text, written_complexity)` takes text and returns text; it needs no table, registry or run folder to test (A T-08). B's edit inside `_headline` puts a second concern into a function that `.dev/estimation/tools/launch_before_after.py:132` calls directly, so B changes that tool's output too; A keeps `_headline`'s contract and called the side effect out.
3. **The raise reuses the complexity that this call actually wrote.** `_headline` returns `complexity` non-null only when `word_done` is true (`estimate_lookup.py:1496-1500`), so A keys the raise on the exact event that makes the route stale. No re-parse of the summary, no second reading of `Complexity:`.
4. **A machine-readable record of the raise (C-005, U-001).** The `spec_route` key lets a coordinator check or a watcher report see a raise without parsing prose, at top level so the `headline` equality tests stay unchanged.
5. **Ordering with the handoff hash (A-003, U-005).** Wave 8 stores the sha256 of `issue-summary.md` (`refs/claim.md:165-167`, "The command reads the three input files and stores their path and sha256 itself"). The raise happens in Wave 4 Step 4b, so the stored hash covers the raised file. Only A checked this.
6. **Traceability (S-003, S-004).** Every requirement maps to a numbered test with the assertion that fails on regression, and all six doc edits are quoted in full. C's prose tests cannot be counted or checked off.
7. **Honest residual (U-002).** A names the one gap it leaves (worker-written `complex` plus `design` with a failed job, Q-2) instead of widening rule f.

## Weaknesses identified in B and C

1. **B couples the table to owner edits.** B's new test fails CI whenever an owner value changes without a table rebuild (B R2, Q3). That undoes the decoupling the hash rule was built for (`estimate_table.py:21-22`) and contradicts "no code change" in `refs/estimate.md:71` in practice: an owner edit now needs a regenerated JSON in the same commit.
2. **B and C misstate the stored quantiles** (strength 1): writing `["p25","p75"]` into a header of a table that stores p25, p50 and p75.
3. **C widens failure rule f without a defect to fix.** In the failure path `_apply` returns at `estimate_lookup.py:1544-1548` before `_headline`, so `Complexity:` is still the worker's own word. The stale pair the issue names arises only when `apply` rewrites `Complexity:`. A complex-plus-design pair on the failure path is a breach of the worker's own rule (`refs/claim.md:61`, "every Complex issue, is `brainstorm`"), not staleness.
4. **C adds a second write rule (insert a missing line, refuse two route lines).** Refusing two route lines drops the whole estimate block for that claim (B Q6 notes the same cost). Inserting a line adds a new placement rule next to the block placer. Both are new behaviour beyond item 2.
5. **C writes figures into `refs/estimate.md` (X-005).** Every claim loads that file, every prose edit changes the definitions hash, and the figures (n=3, 6.74; n=5, 5.08) go stale at the next table build.
6. **C gives no regeneration command and lets `source_commit` move (X-006)**, which changes the short hash in every `Estimate basis:` line (`estimate_lookup.py:1267`).

## Concessions

- A missed two stale sentences that state the old rule: `docs/designs/issue-watcher-status-pipelines.md:77` ("No code judges it", found by B) and `.dev/estimation/evidence/estimator-status.md:7` ("`spec-route:` stays as the accuracy worker wrote it", found by C; A lists that file as "not touched"). Both must be edited.
- A's "leave an unknown route word alone" row is weaker than B's at level `none`: `brief.py:174-175` raises `bad-route` for any word that is not `design` or `brainstorm`, so a complex issue with a garbled route word fails the brief instead of getting `brainstorm`. B's rule is better there.
- A drops header keys that `design-spec.md:77-87` and plan M4 (`estimator-plan-source.md:74`) list; the change needs one sentence of record in the pull request saying the design is superseded on this point.
- A's item 7b assertion lives in a test that skips when the registry is absent (`test_issue_estimate_record.py:487-488`). The registry is tracked (checked with `git ls-files`), so it runs here, but B's and C's hermetic thin-class case is a cheap, stronger guard.
- C's consumer test (raised summary into `brief.build`) is worth adding to A's list.

## Contradictions

**X-001 (owner values in the header).** Position: A. Resolution: drop `primary_idle_s` and `clock_end`, rename to `stored_quantiles`, add A's T-18 guard, and record in the pull request that design section 3.2 is superseded. Evidence: the hash deliberately ignores the block (`estimate_table.py:21-22`); the lookup never reads those keys (`estimate_lookup.py:930-936`, `:1414`); the shipped header's quantile list is the stored set, not the owner range. A build-time copy is correct on the day it is built and wrong after the next owner edit.

**X-002 (route repair on a failed job).** Position: A and B. Resolution: keep failure rule f (`refs/claim.md:82`) unchanged; keep A's Q-2 as a named residual, with a follow-up only if a real claim shows the pair. Evidence: the early return at `estimate_lookup.py:1544-1548` precedes any rewrite of `Complexity:`, so no staleness can arise there; the pair would be a worker breach of `refs/claim.md:61`.

**X-003 (unknown route word, missing line, two lines).** Position: hybrid, B's rule plus A's seam. Resolution: when this call wrote `complex`, any single route line whose first word is not `brainstorm` is raised (B), with A's `spec_route` output recording `from: <old word>`; zero or two route lines are left alone with a cause (A and B), not refused or inserted (C). Evidence: `brief.py:174-175` refuses an unknown word, so raising it fixes level `none`; refusing two lines would drop the estimate block.

**X-004 (templates change?).** Position: A. Resolution: leave `templates/launch-prompt.md` and `templates/issue-summary.md` untouched in this pull request. Evidence: `launch-prompt.md:59` sends every route that is not `spec-route: design` to `/sc:brainstorm`, and a raised route is by construction a complex issue, so the clause "followed by `/sc:design` for an issue of high complexity" applies. C's point that the clause is vague is real but predates item 2; log it as a follow-up.

**X-005 (what goes in `refs/estimate.md`).** Position: A and B. Resolution: the route rule and the item 5 explanation without figures; no rebuild disposition. Evidence: the file is loaded by every claim (`refs/estimate.md:3`) and every prose edit forces a table rebuild (`estimate_lookup.py:973-976`); figures and dataset events belong in `.dev/estimation/evidence/`.

**X-006 (source commit of the regenerated table).** Position: A and B, now verified. Resolution: keep `bc5a7a435d86c50389796119ee8adba282dd540e`. Evidence: the phase 3 adoption rebuild (commit `1f9c5aac7`, then `39780276f` "record the rebased switch commit in the table header") left `source_commit` at the switch commit while setting `adopted_arm` to `class-median` (read from the shipped JSON). The convention is "the switch commit", which closes A's Q-6.

## Shared assumptions

- **A-001: QUALIFY.** Verified: `build-table` with `--snapshot`, `--source-commit` and `--adopted-arm` exists (`cli/estimate/cli.py:125-150`) and the snapshot and registry are tracked. The build still refuses when `policy.json`, the registry or `table.json` no longer match the snapshot (`estimate_table.py:87-107`), so the implementer must run it and check `families` equality, as A and B require.
- **A-002: REJECT.** Verified false: `docs/designs/issue-watcher-status-pipelines.md:77` and `.dev/estimation/evidence/estimator-status.md:7` state the old rule and are missing from A's list (and each is missing from one of B or C).
- **A-003: QUALIFY.** The Wave 8 hash is taken after Step 4b (`refs/claim.md:165-167`), so it is consistent; `launch_before_after.py:132` calls `_headline` and is affected only by B's placement and by item 4's rounding.
- **A-004: ACCEPT.** The structural `complex` (two or more subsystems, or a security or migration flag, `refs/estimate.md:17`) still signals the broad scope that brainstorm exists for, and `refs/claim.md:61` and the rubric (`:94`) already count "more than one subsystem" as complex.

## Evidence I checked

1. `estimate_table.py`: hash ignores the block (`:21-22`); policies hardcoded (`:119-125`). Decides X-001.
2. `estimate_lookup.py`: `parse_table` checks only the header key set and `idle_thresholds_s` (`:930-943`); early failure return before `_headline` (`:1544-1548`); `overhead` set only when not thin (`:1425`, `:1447-1449`). Decides X-001, X-002, C-013.
3. Shipped table header plus `git log` of it: `source_commit` stays bc5a7a4 after the phase 3 rebuild. Decides X-006.
4. `brief.py:174-175` refuses an unknown route. Decides X-003 (against A).
5. Grep for the old-rule sentences: hits in `docs/designs/issue-watcher-status-pipelines.md:77` and `estimator-status.md:7`. Decides A-002 (against A).
6. `refs/claim.md:61`, `:82`, `:165-167`; `refs/estimate.md:33`, `:40`, `:63`, `:71`; `launch-prompt.md:59`; `design-spec.md:77-87`; `estimator-plan-source.md:74`.

## Point scoring

| Point | Level | Superior | Conf. | Reason |
|---|---|---|---|---|
| C-002 | L3 | B (with A's output key) | 75 | raising any non-brainstorm word fixes the `bad-route` refusal at level `none` |
| X-003 | L3 | B/A hybrid | 70 | same guard; leave zero or two lines alone rather than refuse |
| C-003 | L3 | A | 75 | no rewrite on the failure path, so no staleness to repair |
| X-002 | L3 | A | 75 | rule f stays true; residual named as Q-2 |
| C-008 | L3 | A | 65 | no block read needed once owner keys leave the header |
| C-013 | L3 | C | 60 | hermetic thin case plus A's invariant; A's line alone covers one fixture |
| A-003 | L3 | A | 80 | only A checked the Wave 8 hash order |
| C-001 | L2 | A | 75 | pure seam; `_headline` caller outside the skill stays unaffected |
| C-005 | L2 | A | 65 | machine-readable raise record at low cost |
| C-006 | L2 | hybrid (A + B's doc + C's status file) | 80 | both stale sentences must change |
| C-007 | L2 | A | 65 | header states what is stored, not a copy of owner values |
| X-001 | L2 | A | 65 | hash rule decoupled the table from owner edits |
| C-009 | L2 | A/B | 85 | exact command, families byte-equal |
| X-006 | L2 | A/B | 85 | adoption rebuild kept the switch commit |
| C-010 | L2 | A/B | 75 | no figures in an installed ref |
| X-005 | L2 | A/B | 75 | hash churn and staleness |
| C-011 | L2 | C (test) + B (scope) | 55 | refusal test is cheap; A's FR-012 is optional |
| X-004 | L2 | A | 60 | raised route reads correctly; template wording is a separate fix |
| S-003 | L2 | A | 85 | numbered test per requirement |
| S-004 | L2 | A | 80 | every doc edit quoted |
| A-002 | L2 | none | 80 | all three miss a pin; the union is needed |
| C-004 | L1 | A or B | 55 | both keep the worker reason once; C's history suffix is longer |
| C-012 | L1 | A | 60 | PR description is durable; `.dev/issues/` is never staged |
| C-014 | L1 | A/B | 70 | exact `done` path given and checked |
