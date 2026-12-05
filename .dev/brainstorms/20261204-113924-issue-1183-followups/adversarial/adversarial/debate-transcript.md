# Adversarial Debate Transcript

## Metadata

- Depth: deep
- Rounds completed: 3 (Round 1 parallel statements; Round 2 sequential rebuttals A, B, C; Round 2.5 invariant probe by an independent fault-finder; Round 3 sequential final arguments A, B, C, run because the probe's 2 HIGH unaddressed findings blocked declaring convergence)
- Convergence achieved: 100% (29 of 29 diff points; see the Convergence Assessment at the end)
- Convergence threshold: 75% (`--convergence 0.75`)
- Focus areas: All
- Advocate count: 3 (labels A, B, C; blind mode on: the debated copies are `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, which hold no model names)
- Taxonomy: `debate-taxonomy.md` (L1 6 points, L2 16, L3 7); every round covered all three levels
- Source of the debate: `diff-analysis.md` (29 convergence points: S 5, C 14, X 6, A 4; 11 unique contributions debated as needed)

## Process notes (what happened, in order)

1. Round 1: three advocates wrote statements in parallel. After Round 1, 25 of 29 points had a majority winner by the protocol's rule (at least 2 of 3 advocates favoring the same approach); four points had only one scoring advocate or no common approach (S-001, S-002, S-005, C-008).
2. Round 2: advocate A rebutted first and built an inventory of 25 places that state or pin the old route rule; advocate B rebutted second and gave the exact design of the route raise; advocate C went last. Advocate C's agent did not write its file and returned its text inline, truncated; the orchestrator saved that text with a provenance note (`round2-advocate-C.md`). After Round 2 all 29 points had a common winner.
3. Round 2.5: an independent fault-finder probed the consensus (`consensus-after-round2.md`) in six categories: 40 findings, 22 ADDRESSED and 18 UNADDRESSED (2 HIGH, 7 MEDIUM, 9 LOW). The 2 HIGH findings were verified by the orchestrator against the real files (two existing tests go red after items 3 and 4 and were listed by none of the variants).
4. Round 3: advocate A ruled on all 18 findings with ten amendments; B replaced or tightened six of them; C agreed with A as amended by B and verified the test snippets. C's agent again returned its text inline, truncated, saved with a provenance note (`round3-advocate-C.md`).
5. Two operational notes: (a) in the variant-generation step two agents were first thought to have stopped early because the file watcher showed only headings; they were in fact still working, and two redundant retry agents were stopped before they could collide (no content was lost); (b) the launch-level guard blocked messaging other agents, so no agent was messaged and no restriction was bypassed.

Full statements follow in order, unchanged, one file per section.


## Round 1: Advocate Statements

### Variant A advocate (file round1-advocate-A.md, unchanged)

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


### Variant B advocate (file round1-advocate-B.md, unchanged)

# Round 1 advocate: variant B (refactorer persona)

## Position summary

B is the smallest change that closes every item: the route is raised by the same code, in the same call, that writes `Complexity:`; the header is filled from the one constants block the lookup already reads; no output key, no new refusal, no widening of the failure path, and no new figures in a hashed file. It is also the only variant that finds the stale "No code judges it" sentence in the watcher design doc.

## Steelman

### Variant A

Strongest form: keep `_headline` doing one job, because a caller outside the skill uses it (`launch_before_after.py:132`, verified), and put the route rule in a pure, unit-testable `_raise_route`. On item 3, `refs/estimate.md:71` (verified) promises the owner changes a value "by editing the block, with no code change", and `definitions_hash` ignores that block, so any header copy is stale after the next owner edit. A also sees that today's `range_quantiles` value `["p25","p50","p75"]` (`test_estimate_table.py:121`) is really the stored quantile set, not the owner's `["p25","p75"]`, so `stored_quantiles` labels a true value honestly. A names its residual gap (Q-2).

Critique: dropping and renaming keys breaks the header schema of design 3.2 (`design-spec.md:76-77, 87`, verified) and `POLICY_FIELDS` without a `schema_version` bump. The `spec_route` key has no named consumer. FR-012 adds code to `rebuild.py` for an item whose answer is "leave as is". A misses the stale design-doc sentence.

### Variant C

Strongest form: on a `--stage spec` claim the route floor does not run (`refs/claim.md:104`, verified), so the route line is the only guard, and C treats it as a safety boundary: it closes the failure-path case, refuses ambiguous duplicates, and proves with consumer tests that the worker's reason never reaches the brief. C is also right that `templates/launch-prompt.md:59` (verified) is ambiguous: "followed by `/sc:design` for an issue of high complexity or scope" reads as if design might not follow brainstorm.

Critique: C narrows failure rule f (`refs/claim.md:82`, verified) to cover a pair, `complex` plus `design`, that exists only when the worker broke its own rule (`refs/claim.md:61`). It adds line insertion and a refusal that drops the whole estimate block, touches 20 files including two installed templates, puts figures into the hashed `refs/estimate.md`, and lets the source commit change. Its tests are prose, and the rebuild command and archived path are left for the implementer to find.

## Strengths claimed

1. One writer at the exact point the source changes. `_headline` writes `- Complexity:` at `estimate_lookup.py:1493-1495` and reports `complexity` only when `word_done` (`:1499`, verified). B keys the raise on that same `word_done and new_word == "complex"`, so it can fire only when this call wrote `complex`; every phase-1, failure, null-band and refusal path is excluded by construction, with no new function boundary or flag.
2. Header from the block the lookup actually uses. The three values are hardcoded at `estimate_table.py:122-124` (verified); the owner values sit in the block at `refs/estimate.md:73-87`. B splits the block finder out of `definitions_hash` (`estimate_table.py:50-69`) so the hash and the header read the same block with one parser. This is a refactor that removes a duplicate-parser risk rather than adding one.
3. A header-match test that runs without the snapshot (U-008) turns A's "stale copy" worry into a CI failure instead of a silent lie.
4. Basis lines stay byte-equal. `_class_basis` prints `header['source_commit'][:7]` (`estimate_lookup.py:1265`, verified); the shipped value is `bc5a7a435d86...` (verified). B pins it.
5. A runnable rebuild command: the snapshot folder is tracked, `build-table` has all three flags (`cli.py:125-150`), the shipped `adopted_arm` is `class-median` (all verified), and the acceptance check is one `jq -S .families` diff.
6. The only variant that fixes `docs/designs/issue-watcher-status-pipelines.md:77` ("No code judges it", verified), false the day the raise ships.
7. Exact replacement wording for every edited sentence, so every `refs/estimate.md` edit is fixed before the single regeneration.

## Weaknesses identified in A and C

1. A, `spec_route` output key (C-005). No reader is named ("a later step ... a coordinator check"). It changes `RESULT_KEYS`, the docstring output list and whole-output tests, and is a second place stating the route: new surface to keep in sync, the debt this issue pays down.
2. A, header schema change (X-001, C-007). Breaks design 3.2's schema with no `schema_version` change; B's fill keeps the schema and makes the values true.
3. A, FR-012. New logic on a path that handles non-public names (`estimate_table.py:38-43`) for an item decided "leave as is".
4. C, failure path widened (C-003). The early return at `estimate_lookup.py:1544-1548` (verified) runs before any lookup; C adds a route rewrite there, so a crashed estimate job still edits worker lines, reversing the invariant rule f and `test_issue_estimate_claim_wiring.py:595-596` pin.
5. C, new refusal and insertion (U-009). `_refusal` refuses only two `Effort estimate` or two `Complexity` lines (`estimate_lookup.py:1347-1355`, verified). Two-route refusal drops the whole estimate block, a bigger loss than the ambiguity; inserting a line writes worker-owned content from the script.
6. C, header validation (C-008). A separate validator for null, missing and malformed values duplicates checks the lookup already makes on the same block at claim time; the build only needs to fail loudly.
7. C, hashed file content and provenance (X-005, X-006): see Contradictions.

## Concessions

- Placement (C-001). Inside `_headline` the function does two jobs, and it has an outside caller (`launch_before_after.py:132`). That caller's summary has no route line (verified), so B's rule is inert there, but A's separate helper called right after `_headline` is equally small and cleaner. I accept the hybrid: A's placement, B's rule, no output key.
- Residual gap. B leaves unstated the case A names in Q-2 (worker `complex` plus `design`, then the job fails); it belongs in the open questions.
- Launch prompt. C is right that `launch-prompt.md:59` is ambiguous; a one-phrase edit is cheap, at the cost of one installed template and one rendering test.
- Owner coupling. B's header-match test means an owner edit also needs a `build-table` rerun or CI fails (B R2), qualifying the "no code change" promise of `refs/estimate.md:71`. A real cost, flagged as B Q3.
- C-013. A's one-line equality covers both branches in a test that runs in CI (registry tracked, verified); smaller than B's two-case test.
- Item 1 carrier. B's `.dev/issues/` file is never staged, so less durable than A's PR-description copy. B's FR-010 also leaves a slot for the owner's answer in committed evidence.

## Contradictions

**X-001, header owner values.** Position: fill them (B, C). Resolution: B's fill plus the shared block finder plus the header-match test; take A's correct observation that the stored quantile set (p25, p50, p75) is a different fact from the owner range (p25, p75) and leave the stored set implied by `families`, not a header key. Evidence: `estimate_table.py:122-124` hardcodes null, null and the illustration; `design-spec.md:76-77, 87` defines these as owner-set header fields. The owner decides whether the coupling test stays (B Q3).

**X-002, failure path (L3, state transition).** Position: no repair on failure (A, B). The state today: on an unusable estimate, `_apply` builds the block with the failure basis and returns via `_finish` at `:1548`, never reaching `_headline` (verified). The only pair that leaves a stale route on this path is worker `complex` plus `design`, which already violates `refs/claim.md:61`. Repairing it inside `apply` makes a crashed job edit worker lines and rewrites rule f (`refs/claim.md:82`) and its test. Resolution: keep rule f; adopt A's Q-2 wording as a named open question, and if ever seen, enforce it where the worker writes the line, not in the estimate's failure path.

**X-003, unreadable or missing route word (L3, guard).** Position: B. Guard: raise when this call wrote `complex` and the first word, matched as `brainstorm(?![A-Za-z0-9_-])`, is not `brainstorm`; zero or two `- spec-route:` lines are left byte-equal, using the same count rule `_set_line` already uses. A leaves `complex` plus an unreadable word alone, relying on the prompt's "otherwise brainstorm" (`launch-prompt.md:59`); but the coordinator also passes the word to the brief at level `none`, so an explicit `brainstorm` removes each reader's dependence on its own fallback. C's insertion and refusal are rejected (Weakness 5). Resolution: B's guard.

**X-004, templates.** Position: no template change for item 2. Resolution: leave `issue-summary.md` alone; accept, as an optional hybrid, C's one-phrase clarification of `launch-prompt.md:59` only if the merge accepts the extra installed file and rendering test. Evidence: the readers take the first route word, which B's line starts with.

**X-005, what goes in `refs/estimate.md`.** Position: definitions and the rule only; no figures, no dataset event. Resolution: A and B agree; reject C's figures and rebuild paragraph. Evidence: every prose edit changes the definitions hash and forces regeneration (`estimate_lookup.py:973-976`); the figures already live in `launch-before-after.md`.

**X-006, source commit.** Position: keep `bc5a7a435d86c50389796119ee8adba282dd540e`. Resolution: A and B. Evidence: `_class_basis` prints `source_commit[:7]` (`estimate_lookup.py:1265`) and the shipped header holds that commit (verified), so keeping it keeps every basis line byte-equal; families are unchanged, so the data provenance is unchanged too.

## Shared assumptions

- **A-001: QUALIFY.** The snapshot folder is tracked and the three flags exist (verified), but `build` also refuses unless `policy.json` and `subsystems.json` still match the manifest (`estimate_table.py:87-100`); the implementer must run the command and diff `families`, not assume it works.
- **A-002: QUALIFY.** B already found one unlisted pin (the design doc at `:77`); the implementer must grep for "stays as the worker wrote it", "No code judges it" and "no step derives it" across `src/`, `docs/` and `tests/` before editing.
- **A-003: QUALIFY (L3, summary state after Step 4b).** Two consumers are known and both are safe under B: the outside caller `launch_before_after.py:132` passes a summary with no route line, so the raise is inert there; and the Wave 8 sha256 of the summary is taken after Step 4b (A's U-005), so the coordinator hashes the raised file. Any other reader is unverified.
- **A-004: QUALIFY.** The rule text says "every Complex issue" with no regard to how complexity was judged (`refs/claim.md:61`), and the structural `complex` (two or more subsystems, or a security or migration flag) is a stronger reason to brainstorm, not a weaker one; the owner still confirms it under B's Q1.

## Evidence I checked

Paths are relative to the package folder under `src/` unless they start with `.dev/`, `docs/` or `tests/`; skill files are under `skills/sc-issue-protocol/`.

1. `scripts/estimate_lookup.py:1470-1565`: `Complexity:` written at `:1493-1495`, reported only when `word_done`; failure return at `:1544-1548` precedes `_headline` (X-002, C-001).
2. `cli/estimate/estimate_table.py:1-129`: values hardcoded at `:122-124`; block finder `:50-69`; policy and registry checks `:87-100` (X-001, C-008, A-001).
3. `refs/estimate.md:30-88`: stale sentences `:33`, `:40`, `:63`; owner-edit promise `:71`; block values.
4. `.dev/brainstorms/20261128-211731-claim-estimate-evidence/design-spec.md:74-87`: header schema with the three keys as owner-set (X-001).
5. `refs/claim.md:61`, `:82`, `:104` (X-002, X-003).
6. `templates/launch-prompt.md:59`; `docs/designs/issue-watcher-status-pipelines.md:77` (X-004, U-006).
7. `estimate_lookup.py:1262-1266` and the shipped table header: `source_commit[:7]`; `bc5a7a4...`; `class-median`; nulls (X-006).
8. `.dev/estimation/tools/launch_before_after.py:130-134`: no route line in its summary (A-003).
9. `cli/estimate/cli.py:125-150`, `git ls-files`: flags exist; snapshot and registry tracked (A-001).
10. `tests/estimate/test_estimate_table.py:36-42, 112-121`; `tests/skills/test_issue_estimate_record.py:486-502` (C-013).

## Point scoring

| Diff point | Level | Superior approach | Confidence | Reason |
|---|---|---|---|---|
| C-002 | L3 | B | 75 | Raise exactly when this call wrote `complex`; explicit `brainstorm` for unreadable words; no insertion |
| C-003 | L3 | A/B | 80 | Keeps rule f; the only stale pair needs a worker rule breach |
| C-008 | L3 | B | 70 | One shared block finder for hash and header; no second validator |
| C-013 | L3 | A | 60 | One-line equality covers both branches in a test that runs in CI |
| X-002 | L3 | A/B | 80 | A crashed job must not edit worker lines; name the gap (A Q-2) |
| X-003 | L3 | B | 70 | Explicit route for every reader; no new refusal that drops the block |
| A-003 | L3 | B | 65 | Both known post-4b consumers verified safe; others unverified |
| C-001 | L2 | A (placement) | 60 | Separate helper after `_headline` keeps the outside caller's contract clean |
| C-005 | L2 | B | 80 | No consumer for `spec_route`; the summary line is the one record |
| C-006 | L2 | B | 75 | Fewest files, and it catches the design-doc sentence |
| C-007 | L2 | B | 75 | Fill from the block, schema of design 3.2 kept |
| C-009 | L2 | B | 75 | Exact command, `families` diff, source commit pinned |
| C-010 | L2 | B | 70 | One figure-free paragraph; nothing goes stale |
| C-011 | L2 | B | 70 | Decision record only; no code, no installed-file change |
| X-001 | L2 | B | 70 | Header states values claims use; coupling test is the owner's call |
| X-004 | L2 | B, optional C phrase | 60 | Templates read the first word; the prompt phrase is ambiguous but separate |
| X-005 | L2 | A/B | 80 | No figures or dataset events in the hashed installed file |
| X-006 | L2 | A/B | 85 | `source_commit[:7]` is in every basis line |
| A-001 | L2 | A/B | 75 | Both give the command; verified flags and tracked folder |
| S-003 | L2 | A | 65 | Table rows with "fails on regression" are the most traceable |
| C-004 | L1 | B | 55 | `(the worker wrote: <old value>)` keeps the whole old value with no reason parsing; A's equally fine |
| C-014 | L1 | A/B | 65 | Both give the verified `done` path; C leaves the path unnamed |


### Variant C advocate (file round1-advocate-C.md, unchanged)

# Round 1 advocate C

## Position summary
C supplies the strongest acceptance boundary: normalize the final stored route on successful and failed estimates, validate header inputs before publishing, and test the actual consumers. Adopt those mechanics, but borrow A's traceability and B's documentation inventory, and remove C's repository-specific material from installed definitions.

## Steelman
### A

A's strongest argument is compatibility: repair precisely the transition that introduced the defect, preserve failure semantics, leave the headline function's outside caller untouched, and expose a machine-readable repair result. Its numbered regression assertions and honest residual-gap disclosure are excellent (A, FR-002 to FR-006, Tests T-01 to T-15, Q-2).

### B

B correctly treats a second route writer and extra output fields as avoidable debt. It reuses the formatter and constants-block discovery, identifies a missed design-document sentence, and retains the requested header schema rather than replacing it (B, FR-004, FR-006, FR-008). Its small diff is a genuine regression-risk advantage, not merely aesthetic.

## Strengths claimed
1. **Final-state routing, not merely event handling (L3: C-002/C-003).** C's table covers surviving complex values, unknown complexity, invalid tokens, missing lines and duplicate lines. A/B trigger only when this invocation writes complexity, although downstream consumers see the finished summary, not that event. C's phase-2/3 failure repair preserves hours, complexity, failure basis and unrelated bytes while preventing the same unsafe complex/design pair (C, FR-002 to FR-004, Routing behavior).
2. **One write boundary with rollback acceptance (L3).** C keeps normalization in memory before the existing final write, and requires duplicate refusal, marker refusal, failed-write preservation, second-apply byte equality and immutable-record restoration. These are necessary checks for stored state, not reasons to introduce another command (C, Write boundary and reason text; Failures and phases).
3. **Header validation is substantive (L3: C-008).** C requires one definitions read, explicit-null preservation, rejection of absent/malformed/invalid selections, threshold membership, and unchanged output on refusal. Merely copying three values, as B does, leaves the builder's rejection contract underdefined (C, FR-006, Header values).
4. **Tests reach the consumers.** C checks apply-to-brief command order, exclusion of hostile historical reasons, and rendered spec instructions at both governed levels. A/B mostly rename the brief ownership test without exercising the repaired route through that consumer (C, Consumer and stage regression checks).
5. **Coverage survives missing local evidence.** C adds hermetic thin-class null-overhead and local-survey mutation checks, retains positive component assertions, and requires named skips. A's shipped-record check can skip; C does not mistake that for executable regression protection (C, Record nullness; Rebuild refusal without private evidence).

## Weaknesses identified in A and B
1. **A's malformed-route fallback is consumer-dependent.** A says an unreadable route needs no repair because the launch prompt defaults to brainstorm (A, Mapping). That does not establish the brief consumer's behavior: its closed route set refuses bad values. Duplicate design/brainstorm lines also leave conflicting stored state. C's refuse-or-normalize contract is stronger.
2. **A/B leave the failure-path disagreement unresolved.** Both preserve the old rule rather than the intended complex-to-brainstorm outcome; A acknowledges the gap but postpones it until observed (A, Q-2; B, Mapping). The required fix should not depend on whether usable estimate data happened to arrive.
3. **A changes the header contract instead of repairing its values.** Dropping keys avoids staleness but changes the requested representation. B/C's build-time provenance interpretation preserves the schema; C additionally distinguishes null from absent (A FR-007; B FR-006; C FR-006).
4. **B's malformed-route guard lacks C's boundary cases.** Preserving arbitrary route text for simple/medium and leaving duplicates writable does not establish a usable final route. Its header-match check also silently makes every live owner edit require regeneration unless explicitly scoped to release acceptance (B, Mapping; Risks R2).
5. **A's null assertion alone is insufficient.** The selected shipped-table record requires a local registry. C and B provide hermetic fixtures, so clean-environment runs retain meaningful protection (A T-28; B FR-012; C FR-011).

## Concessions
C misses the parent skill's two old ownership promises and B's design-document correction: its 20-file inventory is incomplete. C should adopt A's numbered requirement-to-test mapping (S-003), B's shared block finder where compatible with validation, and A's explicit durable comment carrier. At L1, C's larger absolute-path inventory is not a quality advantage by itself (S-005).

C's failed-estimate repair changes an existing contract, so it requires the marked owner decision and deliberate test updates, not implied permission. Its unknown-complexity and duplicate guards broaden the minimal fix. Repository-specific rebuild history and hardcoded sample counts belong in evidence, not installed definitions. A new output key or diagnostic feature is unnecessary here.

## Contradictions
**X-001, header ownership:** Choose B/C's existing fields populated from build inputs. Resolve A's legitimate stale-copy concern by explicitly labeling these as build-time selections, while lookup reads live constants; regeneration refreshes description, not authorization (C FR-006; B FR-006; evidence check 2).

**X-002, failed estimates:** Choose C, subject to owner acceptance. Repair only routing from surviving complexity before the final write; retain failed-estimate basis, no breakdown, and unchanged hours/complexity. Test phase 1 separately and include immutable-record rollback (C FR-004; evidence check 1).

**X-003, invalid/missing/duplicate routes:** Choose C's conservative normalization and duplicate refusal. Require exact token boundaries and both supported separators; never recover a token from arbitrary reason prose. The brief refuses unknown routes, so the launch prompt's fallback alone is insufficient evidence of safety (C mapping; evidence check 3).

**X-004, templates:** Choose C's explicit brainstorm-then-design instruction and initial-worker-reason labeling. Add the missing parent-skill and design-document updates from A/B. The launch sentence currently qualifies the design handoff by complexity/scope, unlike C's unconditional chain (C FR-005; evidence check 4).

**X-005, installed content:** Choose A/B's boundary. Put general working-time interpretation in installed definitions, but keep current counts, medians and historical rebuild disposition in repository evidence. Retain C's hermetic refusal tests without requiring repository incident history in every installed copy (B FR-010; C FR-008/009).

**X-006, source commit:** Use a hybrid: preserve existing provenance by default, but never preserve a demonstrably false value for cosmetic basis equality. Freeze the chosen input and allowed header differences before regeneration. The builder merely records its argument; the inspected implementation does not establish that it must identify the newest builder commit (C regeneration acceptance; evidence check 2).

## Shared assumptions
- **A-001: QUALIFY.** The builder exists, but I did not run regeneration or verify snapshot availability. C correctly makes missing build inputs blocking rather than treating regeneration as a skippable check.
- **A-002: REJECT.** C's list already omits two contrary instruction statements in the parent skill; B also names an omitted design-document sentence. Search the ownership promises before freezing the inventory.
- **A-003: QUALIFY.** Preserve the current output shape and put route repair before final publication and later hashes. No inspected evidence establishes that the named consumer list is exhaustive; test direct outside callers rather than assuming it.
- **A-004: ACCEPT.** The current worker rule explicitly requires brainstorm for every complex issue. Retaining that rule after structural classification is the conservative repair, not authorization to introduce a new criteria classifier.

## Evidence I checked
1. `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1544`: failed estimates return before headline processing. Lines 1552-1565 show the normal path; lines 1568-1582 show scratch replacement. This verifies the disputed failure behavior and C's proposed shared boundary.
2. `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/cli/estimate/estimate_table.py:112`: provenance is an input copied into the header; lines 122-124 hardcode the disputed values. Lines 140-147 build and validate before writing, supporting C's refusal-without-output requirement.
3. `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/cli/issue_pipeline/brief.py:173`: an unknown spec route raises a refusal, not a brainstorm default. This limits A's consumer-safety argument; it does not imply invalid routes execute design.
4. `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:59`: design after brainstorm is qualified by complexity/scope. C's rendering test therefore addresses real instruction ambiguity.
5. `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/SKILL.md:104`: both unconditional worker ownership and failed-estimate route preservation remain stated. C must update both; its inventory currently misses this file.

These are direct source checks, not variant citations. No tests, regeneration, live launch or private-data inspection ran.

## Point scoring
| Diff point | Level | Superior approach | Confidence | Reason |
|---|---|---|---:|---|
| S-001 | L1 | A | 85 | Explicit identifiers aid audit. |
| S-002 | L1 | A | 85 | Item grouping is clearer. |
| S-003 | L2 | A | 95 | Numbered assertions improve traceability. |
| S-004 | L2 | A | 90 | Exact replacements reduce interpretation. |
| S-005 | L1 | B | 80 | Concise categorized inventory. |
| C-001 | L2 | C | 93 | Shared normal/failure boundary. |
| C-002 | L3 | C | 91 | Complete final-state guards. |
| C-003 | L3 | C | 91 | Failure cannot preserve unsafe pair. |
| C-004 | L1 | C | 84 | Historical reason explicitly marked. |
| C-005 | L2 | B/C | 94 | No unnecessary output change. |
| C-006 | L2 | B/C hybrid | 96 | Consumers plus omitted parent instructions. |
| C-007 | L2 | B/C | 90 | Preserve requested schema. |
| C-008 | L3 | C | 95 | Null, invalidity and refusal covered. |
| C-009 | L2 | B/C hybrid | 85 | Concrete input plus preservation checks. |
| C-010 | L2 | B | 91 | General explanation without stale figures. |
| C-011 | L2 | B/C hybrid | 93 | Evidence disposition plus hermetic regression. |
| C-012 | L1 | A | 89 | Durable coordinator carrier. |
| C-013 | L3 | C | 96 | Hermetic nullness plus positive case. |
| C-014 | L1 | C | 82 | Inline reproduction avoids scratch file. |
| X-001 | L2 | B/C | 90 | Build-time provenance resolves copies. |
| X-002 | L3 | C | 91 | Explicit bounded contract change. |
| X-003 | L3 | C | 92 | Closed-set consumer needs usable state. |
| X-004 | L2 | C | 94 | Rendered instruction ambiguity is real. |
| X-005 | L2 | A/B | 94 | Keep incident history repository-local. |
| X-006 | L2 | A/C hybrid | 77 | Preserve provenance unless disproven. |
| A-001 | L2 | C | 88 | Missing regeneration inputs block acceptance. |
| A-002 | L2 | B | 97 | Broader text inventory finds omissions. |
| A-003 | L3 | C | 88 | Test downstream state, preserve output shape. |
| A-004 | L2 | A/B/C | 90 | Existing complex rule remains explicit. |


## Round 2: Rebuttals

### Variant A advocate (file round2-advocate-A.md, unchanged)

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


### Variant B advocate (file round2-advocate-B.md, unchanged)

# Round 2 rebuttal: advocate for variant B (refactorer persona)

## Responses to criticism

Paths are relative to the repository root; `SK` is `src/superclaude/skills/sc-issue-protocol`, `LK` is `SK/scripts/estimate_lookup.py`, `ET` is `src/superclaude/cli/estimate/estimate_table.py`.

**From A, Round 1**

1. *B's header-match test couples every owner edit to a table rebuild, against `SK/refs/estimate.md:71` ("Clay changes one by editing the block, with no code change").* **Conceded.** The header can honestly claim only "the owner values at build time", which needs no CI test against the shipped file. Replaced by B's build-from-fixture test (`test_header_policies_follow_the_constants_block_of_the_definitions_file`: 300 and `close` in a copied block give 300 and `close` in the header, hash unchanged) and a one-time acceptance line in the pull request (C-009). No existing test compares shipped header policies (`tests/estimate/test_estimate_table.py:225` and `tests/skills/test_issue_estimate_apply.py:593` compare only `definitions_sha256`), so no coupling remains. B's Q3 is withdrawn.
2. *B and C would write the owner range `["p25","p75"]` over the stored set p25, p50, p75.* **Rebutted, and A has withdrawn it** (A Round 2, B-1): `.dev/estimation/policy.json` marks `range_quantiles` as owner value O-6 with p25, p50, p75 only as an illustration, and the stored set is visible in every `families` record. The header key is the owner range.
3. *The raise inside `_headline` changes the output of `.dev/estimation/tools/launch_before_after.py:132`.* Conceded in Round 1; A's separate function is the placement (part d below).

**From C, Round 1**

1. *B's guard keeps arbitrary route text for `simple`/`medium` and leaves duplicates writable.* **Rebutted for `simple`/`medium`; duplicates stay a named residual.** A non-complex result cannot make a `design` route stale, and the script cannot choose `design` (it needs the acceptance-criterion judgment of `SK/refs/claim.md:61`). An unknown word on a non-complex issue is a broken worker line that `brief.py:174-175` refuses with `bad-route`: it fails closed. Refusing two route lines would go through the only refusal path (`LK:1347-1355`) and drop the whole estimate block, a bigger loss.
2. *The header-match check forces regeneration on every owner edit unless scoped to release acceptance.* **Conceded**; it is now one acceptance line in the pull request.
3. *A and B leave the failure path unresolved (X-002).* **Rebutted**, with A: on an unusable estimate `_apply` returns at `LK:1544-1548`, before `_headline`, so `Complexity:` is still the worker's word and nothing went stale. A worker `complex` with `design` there breaches `SK/refs/claim.md:61`. Rule f (`SK/refs/claim.md:82`) and its pin (`tests/skills/test_issue_estimate_claim_wiring.py:595-596`) stay. C itself marks this as an owner decision.
4. *Copying three values leaves the build's refusal rule underdefined (C-008).* **Partly conceded.** The rule is now exact (Final positions, C-008): refuse, before anything is written, a missing or duplicated block (existing behaviour), JSON that does not parse, a missing `estimate_constants` object, or a missing one of the three keys; copy an explicit `null` as `null`; no value-membership check, because the lookup already checks the same block at claim time (`LK:862-901`) and the build only copies.

**From A, Round 2, aimed at B**

A adopts B's unknown-word guard, B's shared block finder and `schema_version` "1", and rejects a second membership validator: agreed on all four. A's "zero or two lines left byte-equal, never refused" is B's mapping unchanged. A's only open ask of B was the header-match test; it is dropped (A-1 above).

## Inventory check

Read-only `rg` over `src/`, `docs/`, `tests/`, `plugins/`, `.dev/estimation/` with phrasings A did not use: `spec-route|spec_route|spec route` (case-insensitive), literal `design|brainstorm`, `complex` and `brainstorm` on one line, `route` with `worker|derive|estimate|stays|judg`, `stays as|as the (accuracy )?worker wrote`, `derives it|no step deriv|judges it|stays with the worker`. Off-subject hits (review-loop notes, sweep, observe, dataset rows, fixtures) were read and dropped.

**Result: A's CHANGE list (rows 1 to 8, plus test rows 19, 20, 23, 24) is complete.** No further line states the old rule. Hits A's table lacks, all STAY:

| File:line | Text (shortened) | Verdict | Why |
|---|---|---|---|
| `docs/designs/issue-watcher-status-pipelines.md:20` | Spec row: "`/sc:design` when the issue is well defined, else `/sc:brainstorm` with a handoff to `/sc:design` for high complexity or scope" | STAY | describes the command choice, not who writes the line |
| `src/superclaude/cli/issue_pipeline/brief.py:101` | comment "the spec route is already inside launch-prompt.md" | STAY | reader, governed levels |
| `tests/issue_pipeline/test_brief.py:108`, `:111` | asserts `SK/refs/claim.md` contains "`spec-route: design\|brainstorm — <reason>`" and "every Complex issue, is `brainstorm`" | PIN, STAY | inside A's row 24 range, but worth naming: they pin row 9 byte-wise, so `SK/refs/claim.md:61` must not be reworded |
| `SK/refs/claim.md:106` | route-floor guarantee for a medium or complex feature without `--stage` | STAY | about `next-steps.md`, not the route line |
| `.dev/estimation/evidence/estimator-plan-source.md:40`, `.dev/estimation/evidence/proposal.md:245` | "every restated copy of the rule changes together" | STAY | historical plan text about the 16-hour cutoff |

Negative evidence: `plugins/` has no hit for any phrasing; `.dev/estimation/tools/` has no hit (so `launch_before_after.py` builds no route line, confirming the raise is inert there); no test greps `docs/designs/issue-watcher-status-pipelines.md:77` or `.dev/estimation/evidence/estimator-status.md:7`. Not searched: the copies that `make sync-dev` regenerates, which are never staged.

One correction to A's row 20 and to B's own Round 1 claim: the idempotence test `tests/skills/test_issue_estimate_claim_wiring.py:551` calls `_claim(tmp_path)`, whose default is `phase: int = 1` (`:325`). At phase 1 `_headline` returns before any rewrite (`LK:1474-1475`), so that test never exercises the raise. B's T-06 (two `apply` runs at phase 3) is therefore required, not optional.

**The end-to-end test after the raise** (`tests/skills/test_issue_estimate_claim_wiring.py:520-531`). The fixture route is `- spec-route: design — it states an acceptance criterion` (`:296`); this run is phase 3 and writes `complex` (`:490-494`). Replace lines 520 to 528 with:

```python
    # FR-26, FR-46: outside the block only the two headline lines and the raised route changed
    raised = (
        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
        " every Complex issue goes to brainstorm (the worker wrote: design — it states"
        " an acceptance criterion)"
    )
    expected = (
        outside_before.replace(
            _line(before, "Effort estimate"), "- Effort estimate: 6 hours"
        )
        .replace(_line(before, "Complexity"), "- Complexity: complex")
        .replace(_line(before, "spec-route"), raised)
    )
    assert outside_after == expected
    assert _others(c.d) == others
    # FR-15, FR-16: the headline lines, once each; Type untouched, the route raised in place
    assert _line(after, "Type") == _line(before, "Type")
    assert _line(after, "spec-route") == raised
```

`_line` already asserts exactly one match, so the count check comes free. Lines 529 to 548 (headline and record) stay: the record holds no route field (`_headline_lines`, `LK:1586`).

## The raise, exactly

### (a) The regex

One module-level constant in `LK`, beside `_COMPLEXITY_LINE` (`LK:706`) and in the style of `_TYPE_LINE` (`LK:707`):

```python
_ROUTE_LINE = re.compile(
    r"^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t]*$",
    re.MULTILINE,
)
```

- The line count uses `len(_ROUTE_LINE.findall(text))`, the same count rule as `_set_line` (`LK:1317`); `- spec-routeX:` never matches because the colon must follow `spec-route` directly.
- `word` is the first token (letters, digits, underscores, inner hyphens without spaces); the test is `word == "brainstorm"` on the whole token, so `designer` and `brainstormer` never pass as a route word.
- Run on sample values (in memory): `design — it states ...` and `design - a reason` (fixture `tests/skills/test_issue_estimate_apply.py:92`) give `design`; `designer — x` gives `designer`; `brainstorm — r`, `brainstorm - r`, `brainstorm—r` give `brainstorm`; `brainstorm-ish - r` gives `brainstorm-ish`; `Brainstorm — r` gives `Brainstorm`; `— no word` and an empty value give no word.
- Case-sensitive on purpose: `brief.py:25` (`ROUTES = ("design", "brainstorm")`) and `:174-175` refuse any other spelling, so raising `Brainstorm` writes the one spelling every reader accepts.

### (b) The raised line: B's form, with A's verb

```text
- spec-route: brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <value>)
```

`<value>` is the `value` group: the worker's whole old text after `- spec-route:`, spaces and tabs at both ends removed, copied verbatim; an empty value gives `(the worker wrote: )`. B's tail wins over A's `the accuracy worker wrote design: <reason>`: A's form must split the value into word and reason, which depends on the separator (em dash, hyphen, or none in `brainstorm—r`) and is undefined for `— no word` or an empty value; copying the whole value needs no parsing. One word comes from A: "raised" instead of "set", since the script only raises.

A second `apply` sees `brainstorm` as the first word and leaves the line byte-equal, so the worker text is never nested; B's T-06 (two phase 3 runs, equal bytes, one `(the worker wrote:`) pins it. `_set_line` replaces through a lambda (`LK:1319`), so a backslash in the reason is copied literally.

### (c) When it fires

`W` is the Complexity word this `apply` call wrote (`headline["complexity"]`, non-null only when the line was actually written, `LK:1496-1500`).

| Case | Phase | `W` | Route lines | First word | Result |
|---|---|---|---|---|---|
| 1 | 2 or 3 | `complex` | one | `design` | raised |
| 2 | 2 or 3 | `complex` | one | anything other than `brainstorm` (`designer`, `Brainstorm`, `brainstorm-ish`) or no word | raised |
| 3 | 2 or 3 | `complex` | one | `brainstorm` | byte-equal |
| 4 | 2 or 3 | `complex` | none | n/a | byte-equal, no line inserted |
| 5 | 2 or 3 | `complex` | two or more | n/a | byte-equal (residual R-dup) |
| 6 | 2 or 3 | `simple` or `medium` | any | any | byte-equal (never lowered) |
| 7 | 2 or 3 | none: null word, band null with not-complex, or no `- Complexity:` line | any | any | byte-equal |
| 8 | 1 | none (`_headline` returns at `LK:1474-1475`) | any | any | byte-equal |
| 9 | any | estimate job failed or breakdown unusable (`LK:1544-1548`) | any | any | byte-equal (rule f) |
| 10 | any | summary refused for two `Complexity:` or two `Effort estimate:` lines (`LK:1536-1538`) | any | any | byte-equal, nothing written |
| 11 | any | summary unreadable (`LK:1528-1535`) | n/a | n/a | nothing written |

It fires in cases 1 and 2 only. Named residuals: R-dup (case 5) and A's Q-2 (worker `complex` plus `design` with a failed job, case 9).

### (d) Where it is called from

A's placement, confirmed: a pure function `_raise_route(text: str, written: str | None) -> str`, called in `_apply` on the line right after `text, headline = _headline(phase, text, total, word, state)` (`LK:1552`):

```python
    text = _raise_route(text, headline["complexity"])
```

`headline["complexity"]` carries the written word, so the raise fires only on the event that makes the route stale, with no second parse and no flag; `_headline` and its outside caller stay untouched. Body: return `text` unless `written == "complex"`; unless `_ROUTE_LINE` has exactly one hit; or if that hit's `word` is `brainstorm`; else return `_set_line(text, _ROUTE_LINE, raised)[0]`. No output key; `RESULT_KEYS`, the `headline` dict and the record are unchanged. The existing `_finish` (`LK:1568-1583`) writes the raised text with the block in one scratch-and-replace write.

## Updated assessment

The merged spec is A's skeleton carrying B's rule, line and block finder, C's explicit-null copy and consumer test, and A's inventory. B gives up the CI header-match test and the `.dev/issues/` carrier. B keeps one writer per fact, no output key, no new refusal, rule f unchanged, no figures in the hashed `SK/refs/estimate.md`, the source commit, and an exact regeneration command with a stricter acceptance check. The only open disagreement with C (X-002, duplicate lines) concerns worker breaches, not the staleness item 2 names; both are named residuals.

## New evidence

1. **The regeneration command reproduces the shipped table byte for byte today.** Read-only, in memory (no file written): `estimate_table.build(".dev/estimation/dataset/941292874988", "bc5a7a435d86c50389796119ee8adba282dd540e", adopted_arm="class-median")`, serialized with `build_dataset.dumps(..., order=("header", "families")) + "\n"` exactly as `ET:141` does, equals the bytes of `SK/data/estimate-table.json`. So A-001 holds for the state before any edit: policy, registry and snapshot `table.json` all still match. After the edits, the only header bytes that may change are `definitions_sha256` and the three policy values.
2. **Compare serialized output, never the in-memory dict.** In the same run, `build(...)["families"] == shipped["families"]` was `False` while the serialized bytes were equal: the dict holds number types that `dumps` normalizes. An acceptance check written in Python against `build()` would report a false difference; the check must compare the written JSON (with `jq`, below).
3. **The idempotence test does not cover the raise** (Inventory check, last paragraph).
4. **The block finder has a twin.** The lookup script keeps its own copy of the hash rule (it cannot import the package); `tests/skills/test_issue_estimate_apply.py:585-590` asserts both copies give the same hash on good texts and both refuse bad ones. B's finder split stays inside `ET`, and that cross-check, plus `tests/estimate/test_estimate_table.py:182` and `:196`, pins that the split leaves `definitions_hash` byte-equal.
5. **The readers accept only two exact spellings** (`brief.py:25`, `:174-175`), which decides truth-table case 2.
6. **`SK/refs/claim.md:61` is pinned by `tests/issue_pipeline/test_brief.py:108` and `:111`**, so A's row 9 STAY is enforced by tests.

## Final positions

**C-009, regeneration.** After the last edit to `SK/refs/estimate.md`, from the repository root:

```bash
uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/941292874988 --source-commit bc5a7a435d86c50389796119ee8adba282dd540e --adopted-arm class-median
```

Acceptance, pasted into the pull request (it compares with the previous commit, so it is not a CI test):

```bash
T=src/superclaude/skills/sc-issue-protocol/data/estimate-table.json
F='del(.header.definitions_sha256, .header.policies.primary_idle_s, .header.policies.clock_end, .header.policies.range_quantiles)'
diff <(jq -S "$F" "$T") <(git show HEAD:"$T" | jq -S "$F")   # prints nothing
jq -c .header.policies "$T"   # shows 900, "merge", ["p25","p75"], the block's values at build time
```

Stricter than B's Round 1 `families`-only diff: every other header field must match too. **If the build refuses** (`ET:89-107`, `:142-144`): stop; never hand-edit the JSON, never rebuild the snapshot or rerun `estimate table`/`estimate rebuild` (item 6 stays refused), never commit `SK/refs/estimate.md` edits without a matching table (every claim would fall back, `LK:973-976`). Report the exact refusal text to the coordinator as a blocker; the likeliest cause is an input changed on `integration` since evidence 1.

**C-012, carrier of the issue 721 comment.** A's carrier: the text goes into the pull request description under the fixed heading `## Comment for issue 721 (posted by the coordinator)`, so it survives merge; B's text content (section "Item 1 text" of B) is the body. The coordinator posts it with `gh issue comment 721 --repo IronbellyOrg/IronClaude --body-file <file>`. No `.dev/issues/` file is needed.

| Point | My final position | Concession |
|---|---|---|
| X-001 | Keep the three header keys and `schema_version` "1"; fill `primary_idle_s`, `clock_end`, `range_quantiles` from the constants block at build time (900, `merge`, `["p25","p75"]` today), `null` copied as `null`; docstring and ownership text say "owner values at build time; claims read the live block". Drop B's CI header-match test; keep the fixture build test (300 and `close`, hash unchanged) and the one-time `jq` acceptance line | Yes (header-match test dropped) |
| C-008 | One private block finder in `ET` used by `definitions_hash` and `build`; `build` refuses, before writing, a missing or duplicated block, unparseable JSON, a missing `estimate_constants` object or a missing one of the three keys (`EstimateTableError`); no membership validator. `run` writes only after `build` returns (`ET:140-147`), so no partial output exists by construction | Partial (C's no-partial-output rule and exact refusal list adopted) |
| C-013 | A's one-line invariant `(record["overhead"] is None) == record["thin"]` in the shipped-table test, plus one hermetic thin-class case (B's case A); B's case B (invalid breakdown) dropped, since that path returns before any lookup (`LK:1544-1548`) | Yes |
| C-009 | Command and acceptance above; refusal means stop and report, never hand-edit | No (strengthened) |
| C-012 | Pull request description under a fixed heading; coordinator posts with `--repo IronbellyOrg/IronClaude` | Yes |
| C-001 | A's `_raise_route(text, written)` after `_headline` at `LK:1552` | Yes (Round 1) |
| C-002 / X-003 | Truth table above: raise any non-`brainstorm` first word, or no word, when this call wrote `complex`; none or two lines byte-equal; no insertion, no refusal | No |
| C-004 | `brainstorm — raised by the estimate: ... (the worker wrote: <value>)`, value verbatim | Partial (A's verb) |
| C-005 | No `spec_route` output key | n/a (A conceded) |
| X-002 / C-003 | No route repair on a failed job; rule f stays; A's Q-2 named residual | No |
| X-004 | No template change; `launch-prompt.md:59` wording is a follow-up | No |
| X-005 / X-006 | No figures in `SK/refs/estimate.md`; keep `source_commit` bc5a7a4 | No |
| A-002 | A's CHANGE list verified complete; extra hits all STAY | n/a |
| S-001 | A's identifiers (FR-NNN, T-NN, R-N, Q-N) for the merged spec | Yes |
| S-002 | A's grouping of decisions by item | Yes |
| S-005 | B's categorized files list (source, evidence, tests, not staged, not touched) with repository-relative paths, plus A's FR and test IDs on each file | Partial |


### Variant C advocate (file round2-advocate-C.md, unchanged)

# Round 2 rebuttal: advocate for variant C (qa persona)

Provenance note (written by the orchestrator, not by the advocate): the advocate agent did not create this file. It reported that its instructions prohibited writing report files and returned its findings inline in its final message. That message was truncated by the transport in the middle of the existence-check table. The text below is the returned text, copied unchanged except for three edits by the orchestrator: the added heading, this note, and the shortening of absolute test paths in the first column of the existence table to repository-relative paths (the advocate wrote them with the full `/home/coder/workspaces/worktrees/IronClaude/issue-1183/` prefix). The sections the advocate had not yet reached when the message was cut (the remainder of the existence check, `## Edge cases`, `## Acceptance matrix`, `## Updated assessment`, `## Final positions`) are not available; their tasks are handed to the Round 2.5 invariant probe (`invariant-probe.md`), and the advocate's final positions can be read from the numbered responses below, which state a position on every point it was asked about.

## Responses to criticism

1. **Failed estimates:** Concede. The failure path returns before headline rewriting, so it does not introduce the stale pair. Changing that path would widen the existing contract. Keep failure preservation, and name worker-written complex/design after failure as an unresolved worker breach.
2. **Missing, duplicate and unreadable routes:** Take the hybrid. Raise unreadable words only when this call writes `complex`. Do not insert missing lines or refuse duplicate routes. Those additions exceed the staleness repair and can discard otherwise usable estimate output.
3. **Simple/medium normalization:** Concede. The estimate cannot determine whether acceptance criteria justify design. An invalid route remains invalid; the brief refuses it rather than executing design.
4. **Header quantiles:** Rebut A's original criticism, now withdrawn. The header represents owner selections, not the complete stored quantile set.
5. **Header validation:** Partly concede. Keep structural validation, explicit-null preservation and refusal before output. Drop duplicate checks of allowed value selections.
6. **Installed figures and rebuild history:** Concede. Keep changing counts and incident history in repository evidence, not installed definitions.
7. **Regeneration and provenance:** Concede. C omitted an executable command and verified archive destination. Adopt B's regeneration command, preserved source commit and comparison of serialized output.
8. **Documentation inventory:** Concede. C missed the parent skill and watcher-design statements. Adopt A's complete inventory.
9. **Templates:** Concede for this change. The raised complex route satisfies the existing launch sentence. Its broader ambiguity is real but separate.
10. **Test traceability:** Concede. Adopt numbered acceptance rows with explicit failing assertions.
11. **Comment carrier:** Concede. A fixed pull-request-description heading is more durable than an unstructured handoff.
12. **Extra rebuild test:** Withdraw it from the mandatory diff. No rebuild behavior changes; retain the existing refusal suite.
13. **Consumer coverage and hermetic null coverage:** Retain. Neither a static ownership-test rename nor a registry-dependent record test proves these behaviors.

## Existence check

**No named existing test file, existing named test function, fixture helper or maintained source file was missing.**

**Citation correction:** A Round 2 inventory row 20 attributes the complex headline to line 525 of the claim-wiring test. That line checks unrelated files. The headline assertions are at lines 490-494 and 531.

Proposed new tests, renamed tests, `_raise_route` and `_ROUTE_LINE` are proposals, not existing implementation.

### Tests and helpers

| Name | Exists | Cited line right | Note |
|---|---|---|---|
| `tests/skills/test_issue_estimate_apply.py` | Yes | Yes | Existing functions: `test_phase_2_sets_the_total_and_a_complex_word` 1226; `test_phase_3_with_a_non_integer_p50_prints_a_plain_decimal` 1342; `test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants` 739; `test_shipped_table_hashes_match_the_shipped_definitions` 593. Relevant assertions at 806-809, 1232-1242, 1306-1310, 1351-1354, 1537 and 1559-1563 exist. |
| Same file, helpers and fixtures | Yes | Yes | `_fig` 107; `_entry` 115; `_write_env` 190; `_apply` 253; `_line` 270; `_summary_with_type` 286; `RESULT_KEYS` 48; `OWNERS` 66; `SUMMARY` 86, route at 92. |
| `tests/skills/test_issue_estimate_claim_wiring.py` | Yes | **No, one citation** | `test_end_to_end_filter_agent_output_lookup_and_apply` 452; `test_failure_rule_a_not_valid_validated_file_giv` |

[Returned message truncated here by the transport; the rest of the existence check and the later sections were not received.]


## Round 3: Final Arguments

### Variant A advocate (file round3-advocate-A.md, unchanged)

# Round 3 final arguments: advocate A (architect persona)

Paths: `SK` = `src/superclaude/skills/sc-issue-protocol`, `LK` = `SK/scripts/estimate_lookup.py`, `ET` = `src/superclaude/cli/estimate/estimate_table.py`. Verified read-only against the working tree before ruling: `tests/estimate/test_estimate_table.py:111-121`, `tests/skills/test_issue_estimate_apply.py:1342-1354`, `src/superclaude/cli/issue_pipeline/stage_steps.py` (whole file), `cli.py:298-316`, `brief.py:139-176`, `.dev/estimation/tools/launch_before_after.py:116-149`, `.dev/estimation/evidence/launch-before-after.md:1-25`, `SK/refs/claim.md:107`, `SK/refs/estimate.md:61-100`, the shipped table header (`jq`), and the amended `_ROUTE_LINE` on CRLF and LF inputs in memory.

## Final positions on the invariant findings

1. **INV-025 (HIGH): MODIFY.** Confirmed: `test_header_has_exactly_the_listed_fields` (`tests/estimate/test_estimate_table.py:112`) builds from the real definitions file and pins `None`, `None`, `["p25","p50","p75"]` at `:119-121`; it goes red under item 3. Replace the three lines with a comparison against the constants block parsed by the test itself (amendment 1), not with literal 900 / `merge` / `["p25","p75"]`: a literal would make every owner edit of the block break this test, the coupling the consensus already refused for the shipped file. The fixture-build test (300, `close`) stays as the second check.
2. **INV-040 (HIGH): MODIFY.** Confirmed at `tests/skills/test_issue_estimate_apply.py:1342-1354`. Rename and re-expect it (amendment 2).
3. **INV-009: REJECT as a fix, ACCEPT as named residual R-unmatched.** The template fixes the line form, and two claim-wiring tests pin it (`test_issue_estimate_claim_wiring.py:207`, `:212`). Widening the regex to accept indented, spaced or bold forms makes the raise rewrite lines the template never produces, and that widens the write surface for a worker breach. Name it instead (amendment 9).
4. **INV-017: ACCEPT.** The sentence is false and states a dataset fact. Exact replacement in amendment 3.
5. **INV-026: ACCEPT.** Compare with the merge base, not `HEAD` (amendment 4).
6. **INV-029: MODIFY.** Keep the evidence file as a dated record, add one note, do not rerun, and fix the false sentence (amendment 5). Reason: item 3 regenerates the table, so the table sha256 named at `launch-before-after.md:3` goes stale whatever item 4 does; a rerun would mix two changes into one record and needs a write path the tool does not have (it prints, and `per_claim.generate` overwrites another file, `:17`). Its test uses integer fixtures and stays green.
7. **INV-032: document as a scoped guarantee plus named residual R-step1; no new `steps-check` rule.** The issue's "Done when" for item 2 asks that "a step of the claim derives `spec-route:` from the new complexity word"; `_raise_route` is that step, so the issue is met. A step-1 rule cannot live in `check_next_steps` as it stands: it is pure over one text plus stage and level (`stage_steps.py:121`), and `steps-check` reads one file (`cli.py:298-312`). Tying step 1 to the route needs a new `--summary` option, a second read, a new closed reason in `REASONS`, a summary-route parser in `issue_pipeline` (none exists today), new pins and an edit of the Wave 5 step 4b text in `SK/refs/claim.md`. That is a second feature in another package, against the one-pull-request, bounded-diff rule of the seed brief (`seed-brief.md:44`). Exact scope text in amendment 6; follow-up candidate filed in the residuals.
8. **INV-033: ACCEPT.** Same scope sentence (amendment 6).
9. **INV-034: MODIFY.** Keep the test, call it a format test, and state what it does not prove (amendment 7).
10. **INV-001: ACCEPT (wording).** Replace "the raised line is the record" with amendment 8, first sentence.
11. **INV-005: REJECT as a fix; named residual R-reclaim-window.** The window exists before this change and comes from `discover.py:172-175`, not from the raise.
12. **INV-006: ACCEPT.** End the pattern with `[ \t\r]*$`; checked in memory: `"- spec-route: design — r\r\n"` gives value `design — r`, word `design`, one match; LF inputs unchanged. Test in amendment 10.
13. **INV-013: REJECT as a fix; named residual R-u2028.** Worker text only, and no code reads the route line by `splitlines()`.
14. **INV-016: REJECT as a fix; named residual R-zero.** Unreachable with the shipped table (smallest p50 0.400556). It fails closed: a `0 hours` line is unreadable to the launch rule, which gives `worktree` (`SK/refs/claim.md:107`).
15. **INV-021: ACCEPT as named residual R-no-complexity-line.** It fails closed (level `worktree`; the route floor treats the complexity as unreadable).
16. **INV-023: ACCEPT.** One spec sentence (amendment 8, second sentence).
17. **INV-036: REJECT as a fix; named residual.** The raised line starts with the fixed text `- spec-route: brainstorm — raised by the estimate:`, and every reader reads the line start.
18. **INV-037: REJECT as a fix; named residual R-stale-copy.** Pre-existing behaviour of `copy_issue_dir` (`orca_worktree.py:501-518`); changing what Wave 7 overwrites is out of scope.

## Amendments to the merged design

1. **Item 3 tests (INV-025).** In `tests/estimate/test_estimate_table.py`, `test_header_has_exactly_the_listed_fields`, replace `:119-121` with (add `import re` if absent):
   ```python
   text = DEFINITIONS.read_text(encoding="utf-8")
   blocks = [b for b in re.findall(r"```json\n(.*?)\n```", text, re.S) if '"estimate_constants"' in b]
   assert len(blocks) == 1
   owner = json.loads(blocks[0])["estimate_constants"]
   for key in ("primary_idle_s", "clock_end", "range_quantiles"):
       assert header["policies"][key] == owner[key]
   ```
   The test parses the block on its own and never calls the new `ET` helper, so it is not circular. Add this test to the item 3 test list of the spec.
2. **Item 4 tests (INV-040).** Rename `test_phase_3_with_a_non_integer_p50_prints_a_plain_decimal` to `test_phase_3_with_a_non_integer_p50_prints_two_decimals` and change `:1351-1354` to `assert _line(env.summary.read_text(), "Effort estimate") == "- Effort estimate: 4.28 hours"`. Add it to the item 4 test list beside `:806-809`.
3. **Item 5 paragraph (INV-017).** The paragraph at the end of the Phases section of `SK/refs/estimate.md` is exactly: "The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. The launch level rule of `refs/claim.md` reads them only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16, so these hours change a launch level only in that case." The sentence "today only complex classes reach the floor, so the 16-hour launch check changes no level" is dropped from the spec.
4. **Item 3 acceptance (INV-026).** Replace the `jq` acceptance with, pasted in the pull request:
   ```bash
   T=src/superclaude/skills/sc-issue-protocol/data/estimate-table.json
   BASE=$(git merge-base HEAD origin/integration)
   F='del(.header.definitions_sha256, .header.policies.primary_idle_s, .header.policies.clock_end, .header.policies.range_quantiles)'
   diff <(git show "$BASE:$T" | jq -S "$F") <(jq -S "$F" "$T") && echo NO_OTHER_CHANGE
   jq -c '.header.policies | {primary_idle_s, clock_end, range_quantiles}' "$T"
   ```
   Pass: `NO_OTHER_CHANGE`, then `{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}`.
5. **Item 2 and item 4 text (INV-029).** In the item 2 section replace "`_headline` and its outside caller (`.dev/estimation/tools/launch_before_after.py:132`) untouched" with: "Item 2 does not touch `_headline`. Item 4 changes only its class-p50 branch (`LK:1484`), which also changes the hours its outside caller `.dev/estimation/tools/launch_before_after.py:132` prints (at most two decimals); that tool and its test do not change and are not rerun." Add to the item 4 file list `.dev/estimation/evidence/launch-before-after.md`, with this note inserted as a new paragraph after its first paragraph: "Dated record: these rows were computed before issue 1183, with the table whose sha256 is named above and with unrounded class p50 hours. After issue 1183 the table has a new sha256 (its header holds the owner policy values) and the lookup prints a class p50 with at most two decimals, rounded half up. No launch level or chain row in this file changes, because the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun."
6. **Item 2 scope (INV-032, INV-033).** Add to the item 2 section: "Scope of the guarantee: the raise fixes the input that a `--stage spec` claim (at any level) and the level-`none` Spec brief read. Two links stay model readings with no code check: the Wave 5 step that writes step 1 of `next-steps.md` from the route line (`refs/claim.md`, Wave 5 step 2; `steps-check` accepts `/sc:design` alone for `spec`), and the coordinator's choice of the Spec brief row. A claim without `--stage` does not read the route line: a complex feature reaches brainstorm through the existing route floor, and a complex bug is covered by neither."
7. **Item 2 last new test (INV-034).** Replace "a consumer test that feeds a raised summary with a hostile reason into `brief.build`" with: "A format test of the raised line, not consumer coverage: `apply` in phase 3 on a summary whose route line is `- spec-route: design — has spec-route: design, a \1 and \g<word>`; assert the route line starts with `- spec-route: brainstorm — raised by the estimate: ` and appears once; read the first word after `- spec-route:` with the test's own rule; assert it is `brainstorm`, is in `brief.ROUTES`, and that `brief.build(1183, "spec", route=word)` returns without `BriefRefused`. It proves the line's form and that its word is one the brief accepts; it does not prove that the coordinator, a model, reads it."
8. **Records and strictness (INV-001, INV-023).** Replace "the raised summary line itself is the record" with: "The raised line is the only mark of the raise, in this run's summary; it is not durable: `result.json` does not record it, and a re-claim rewrites the summary and raises again." Add to item 3: "The build is stricter than the claim on purpose: a constants block missing one of the three keys refuses the build, while a claim reads a missing key as not set."
9. **Residual list (INV-005, -009, -013, -016, -021, -032, -033, -034, -036, -037).** Append the ten added residuals of the next section to the spec's residual list, each with its one-line text as written there.
10. **Regex and CRLF test (INV-006).** `_ROUTE_LINE` becomes `^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t\r]*$` (MULTILINE). Pure-function test: `out = _raise_route("- spec-route: design — r\r\n", "complex")`; assert `out.endswith("(the worker wrote: design — r)\n")` and `"\r" not in out`.

## Residuals I accept

The four of the consensus stay (R-failed-job, R-dup, R-16h, R-templates). Added:

- **R-step1 (INV-032):** no code checks that step 1 of a `--stage spec` `next-steps.md` is `/sc:brainstorm` when the summary is raised; a model writes it. Follow-up candidate: an optional `--summary` input to `steps-check` that refuses `/sc:design` first on a raised or `brainstorm` route. Accepted because the issue's "Done when" is met by the raise, and the check is a second feature in another package.
- **R-bug-no-stage (INV-033):** a complex bug claimed without `--stage` reads no route line and gets no route floor; its chain comes from `/sc:recommend` and the `Bug, complex` row, which starts at `/sc:troubleshoot`.
- **R-unmatched (INV-009):** an indented, spaced or bold route line is not raised, though a model may read `design` from it. The template and its two pins fix the form.
- **R-u2028 (INV-013):** a worker line holding U+2028 is one line to the regex and two to `splitlines()`; no code reader exists.
- **R-zero (INV-016):** a class p50 under 0.005 hours would print `0 hours`; not reachable with the shipped table, and the launch rule then fails closed to `worktree`.
- **R-no-complexity-line (INV-021):** with no `- Complexity:` line, a complex estimate does not raise the route; the launch rule and the route floor fail closed.
- **R-reclaim-window (INV-005):** on a re-claim in the same checkout, an old `next-steps.md` can mark the claim ready before Step 4b raises the route; pre-existing.
- **R-quoted-route (INV-036):** the copied old value can contain the text `spec-route: design`; the raised line still starts with `- spec-route: brainstorm`.
- **R-stale-copy (INV-037):** Wave 7 can keep an older, unraised `issue-summary.md` in a reused worktree; pre-existing.
- **R-coordinator-read (INV-034):** the level-`none` coordinator's reading of the route word is a model step; the format test does not cover it.


### Variant B advocate (file round3-advocate-B.md, unchanged)

# Round 3 final arguments: advocate B (refactorer persona)

Paths as in A: `SK`, `LK`, `ET`. Verified read-only: `tests/estimate/test_estimate_table.py:1-126`, `ET:1-110`, `LK:795-835` (`load_constants`), `SK/refs/estimate.md:70-88`, `src/superclaude/cli/issue_pipeline/stage_steps.py` (whole), `brief.py:139-185`, `SK/refs/claim.md:98-112`, `SK/templates/launch-prompt.md:55-62`, `.dev/estimation/evidence/launch-before-after.md:1-40`, `:150-156`, the shipped table's sha256 at every commit that touched it (`git log` plus `git show | sha256sum`), and the "Done when" of issue 1183 (`gh issue view`, read only). In memory: `LK.load_constants` on the real definitions file, and A's amendment 1 regex on a copy whose fence reads `JSON`.

## Final positions on the invariant findings

1. **INV-025 (HIGH): MODIFY A's amendment 1.** Agree that `:119-121` must compare with the owner block, not with literals. But reuse the reader that already exists instead of a new regex in the test: `LK.load_constants` (`LK:820-835`) applies the same fence rule as the hash (a line whose first non-blank characters are three backticks, `LK:795-801`, `ET:52-62`). A's pattern `` ```json\n(.*?)\n``` `` depends on the info string `json`, on LF and on no indent: in memory, a copy whose fence reads `` ```JSON `` gives 0 blocks under A's regex while `_constants_span` still finds the block, so an owner edit the build accepts turns this test red. Not circular: `LK` is the standalone claim-side copy, not the new `ET` helper; the test then pins the real invariant, "the build header equals what a claim reads". Loading `LK` by path is already the pattern of three test files (`tests/skills/test_issue_estimate_apply.py:29-33`, `test_issue_estimate_lookup.py:27-32`, `test_issue_estimate_agent.py:29-30`). In memory `load_constants` returns 900, `merge`, `["p25","p75"]`. Text in amendment B1.
2. **INV-040 (HIGH):** agree with A (amendment 2).
3. **INV-009:** agree (no regex widening; residual).
4. **INV-017: MODIFY A's amendment 3.** A's sentence "reads them only for a feature whose complexity is `simple` or `medium`" is false: `SK/refs/claim.md:107` reads the hours of every claim first, and unreadable hours give `worktree` for a bug too; the rule also runs only when `--pipeline` is omitted. Text in amendment B2.
5. **INV-026:** agree (amendment 4).
6. **INV-029: MODIFY A's amendment 5 (note wording).** The note is worth keeping and stays inside the bounded diff: item 7e already edits this file (`launch-before-after.md:154`). But A's "After issue 1183 the table has a new sha256" implies the named sha256 is current today. It is not: `:3` names `3ab2b665...` (the table of commit `1f9c5aac7`), and the shipped table is already `be1c0e68...` (commit `39780276f`, 10 minutes after the evidence file's last commit `4dfc073d9`); a `jq -S` diff of the two shows only `header.source_commit` changed. The rest of A's note is true: the 44 decimal hours are 26 × `5.079722` and 18 × `6.736667`, all under 7. Shorter, accurate note in amendment B3. A's item 2 sentence change stands.
7. **INV-032:** agree, no `steps-check` rule. Confirmed: the issue's "Done when" reads "Item 2: a step of the claim derives `spec-route:` from the new complexity word, or the owner says it should stay as is" (`gh issue view 1183`); `_raise_route` is that step. `check_next_steps(text, stage, level)` is pure over one text (`stage_steps.py:121`), `_DESIGN` accepts `("/sc:design",)` for `spec` (`:38`, `:46-47`), and `REASONS` is a closed tuple (`:25-33`): a summary-aware rule is a new input, a new reason and a new parser, a second feature.
8. **INV-033: MODIFY A's amendment 6 wording.** Two clauses are not true as written; text in amendment B4.
9. **INV-034:** agree with A's amendment 7, one trim: drop "is in `brief.ROUTES`"; at level `none` and stage `spec`, `brief.build` raises `bad-route` exactly when the word is outside `ROUTES` (`brief.py:173-175`), so the build call already proves it.
10. **INV-001:** agree with A's amendment 8, first sentence, with "raises again" made conditional (amendment B5).
11. **INV-005:** agree (residual).
12. **INV-006:** agree (amendment 10).
13. **INV-013:** agree (residual).
14. **INV-016:** agree (residual), merged with R-16h below.
15. **INV-021:** agree (residual).
16. **INV-023:** agree (amendment 8, second sentence).
17. **INV-036:** agree (residual).
18. **INV-037:** agree (residual).

## Amendments where I differ from A

**B1 (replaces A's amendment 1, INV-025).** In `tests/estimate/test_estimate_table.py` add `import importlib.util` and, after the constants at the top:
```python
_LOOKUP_SPEC = importlib.util.spec_from_file_location(
    "estimate_lookup_table_test", SKILL / "scripts" / "estimate_lookup.py"
)
lookup = importlib.util.module_from_spec(_LOOKUP_SPEC)
_LOOKUP_SPEC.loader.exec_module(lookup)
```
In `test_header_has_exactly_the_listed_fields` replace `:119-121` with:
```python
_, owner = lookup.load_constants(str(DEFINITIONS))
for key in ("primary_idle_s", "clock_end", "range_quantiles"):
    assert header["policies"][key] == owner[key]  # KeyError if the block lacks it
```
The fixture-build test (300, `close`) stays as the second check. Add this test to the item 3 test list.

**B2 (replaces A's amendment 3 paragraph, INV-017).** "The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. When `--pipeline` is not given, the launch level rule of `refs/claim.md` uses their value only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16; for every other claim the hours change the level only when they cannot be read, which gives `worktree`." The sentence "today only complex classes reach the floor ..." is dropped, as A says.

**B3 (replaces the note in A's amendment 5, INV-029).** Note, as a new paragraph after the first paragraph of `.dev/estimation/evidence/launch-before-after.md`: "Dated record: the rows were computed with the table whose sha256 is named above and with the class p50 printed unrounded. The shipped table has been rebuilt since (first a new `source_commit`, then, in issue 1183, the owner policy values in its header; its figures did not change), and the lookup now prints a class p50 with at most two decimals, rounded half up. No level or chain row here changes: the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun." The rest of A's amendment 5 stands.

**B4 (replaces A's amendment 6, INV-032, INV-033).** "Scope of the guarantee: the raise fixes the route line that a `--stage spec` claim reads, at every level. What reads it afterwards is a model, with no code check: the Wave 5 step that writes step 1 of `next-steps.md` (`refs/claim.md`, Wave 5 step 2; `steps-check` accepts `/sc:design` alone for `spec`), the coordinator's choice of the Spec brief row at level `none`, and the launched agent reading the `spec` block of `templates/launch-prompt.md`. In a claim without `--stage` no step chooses by the route line (`/sc:recommend` gets the summary path and may read it): a complex feature reaches brainstorm through the existing route floor, within the limits that `refs/claim.md` (Wave 5 step 2a) states for it, and a complex bug is covered by neither." Changes against A: "Two links" undercounts (the launched agent is a third model reader, the one INV-036 is about); "does not read the route line" is not provable, since `/sc:recommend` is handed the summary path (`SK/refs/claim.md:102`); the floor holds only within its own stated limits (for example only the model-run check at `--pipeline none`).

**B5 (A's amendment 8, first sentence, INV-001).** "... and a re-claim rewrites the summary and raises it again only when the new estimate also says complex."

**B6 (A's amendment 7, INV-034).** Delete "is in `brief.ROUTES`, and that"; keep the `brief.build(1183, "spec", route=word)` call.

## Residuals

Twelve, after merging A's fourteen (R-16h with R-zero; R-step1 with R-coordinator-read, plus the launched agent):

1. **R-failed-job:** worker-written `complex` plus `design` with a failed estimate job keeps the pair.
2. **R-dup:** two route lines are left byte-equal and unraised.
3. **R-rounding (INV-016, R-16h):** two-decimal rounding prints `16` for a value in (16, 16.005) and `0` under 0.005; neither is reachable with the shipped table (class p50 0.40 to 6.74), and `0` fails closed to `worktree`.
4. **R-templates:** "followed by `/sc:design` for an issue of high complexity or scope" (`templates/launch-prompt.md:59`) stays vague; follow-up.
5. **R-model-read (INV-032, INV-034):** step 1 of a `--stage spec` `next-steps.md`, the level-`none` Spec brief row and the launched agent's start are model readings of the raised line with no code check; follow-up candidate: an optional `--summary` input to `steps-check`.
6. **R-bug-no-stage (INV-033):** a complex bug claimed without `--stage` gets no route floor and its chain comes from `/sc:recommend` and the `Bug, complex` row.
7. **R-unmatched (INV-009):** an indented, spaced or bold route line is not raised, though a model may read `design` from it.
8. **R-u2028 (INV-013):** a worker line holding U+2028 is one line to the regex and two to `splitlines()`; no code reader exists.
9. **R-no-complexity-line (INV-021):** with no `- Complexity:` line a complex estimate does not raise the route; level and floor fail closed.
10. **R-reclaim-window (INV-005):** on a re-claim in the same checkout an old `next-steps.md` can mark the claim ready before Step 4b raises; pre-existing.
11. **R-quoted-route (INV-036):** the copied old value can contain `spec-route: design`; the raised line still starts with `- spec-route: brainstorm`.
12. **R-stale-copy (INV-037):** Wave 7 can keep an older, unraised `issue-summary.md` in a reused worktree; pre-existing.


### Variant C advocate (file round3-advocate-C.md, unchanged)

# Round 3 final arguments: advocate for variant C (qa persona)

Provenance note (written by the orchestrator, not by the advocate): the advocate agent did not create this file; it returned its statement inline in its final message, and the message was truncated by the transport inside the snippet-verification table. The text below is the returned text, copied unchanged except for the added heading and this note. Not received: the end of the snippet table (the last row is cut after "actual apply integration remains unbuilt"), the item 4 rounding-test row if any, `## Acceptance matrix` and `## Resolution statement`. The advocate's verdict line and its numbered positions on all 18 findings were received in full. The acceptance-matrix content is carried by the probe's list "Acceptance checks the consensus lacks" (`invariant-probe.md`) and by the amendments of A and B, and is assembled into the merged document by the merge step.

## Final positions on the invariant findings

**Verdict: PASS for the amended design, not for implementation or launch behavior.** Accept A’s rulings as replaced by B’s amendments, with the test corrections below.

| Finding | Final position |
|---|---|
| INV-025, HIGH | Agree with B1. Compare the newly built header with the claim-side constants reader; retain the separate changed-constants fixture test. |
| INV-040, HIGH | Agree. Rename the decimal test and expect `4.28 hours`. |
| INV-009, MEDIUM | Agree. Keep the narrow template grammar; explicitly retain unmatched-but-readable lines as a residual. |
| INV-017, MEDIUM | Agree with B2. Its wording correctly includes omitted-pipeline and unreadable-hours behavior. |
| INV-026, MEDIUM | Agree. Compare against the branch merge base, not its committed `HEAD`. |
| INV-029, MEDIUM | Agree with B3. Keep the evidence dated, disclose changed output, and correct the claim that the headline function stays untouched. |
| INV-032, MEDIUM | Agree with B4’s narrowed guarantee. Fixing the route input does not mechanically enforce the first command. |
| INV-033, MEDIUM | Agree with B4. No-stage features rely on the existing route floor; complex bugs do not gain that protection. |
| INV-034, MEDIUM | Agree with B6. This is a format test, not coverage of the real reader. Correct its imports and escaping below. |
| INV-001, LOW | Agree with B5. The summary is a temporary mark, not a durable raise record. |
| INV-005, LOW | Agree. Retain the pre-existing re-claim readiness window as a residual. |
| INV-006, LOW | Agree. The amended regex removes the embedded carriage return; correct the test’s function qualification below. |
| INV-013, LOW | Agree. Retain unusual Unicode line boundaries as a residual. |
| INV-016, LOW | Agree. Combine zero and threshold-rounding limits in one residual; neither occurs with current shipped figures. |
| INV-021, LOW | Agree. Name the missing-complexity-line limitation explicitly. |
| INV-023, LOW | Agree. State deliberately different build-time and claim-time missing-key behavior. |
| INV-036, LOW | Agree. Preserve the fixed raised prefix; acknowledge that copied text can contain another route phrase. |
| INV-037, LOW | Agree. Retain the pre-existing stale destination-copy limitation. |

## Snippet verification

Read-only execution used `uv run --no-sync python -I -B -c`. No pytest, fixture-writing helper, regeneration, or synchronization command ran.

| Proposed test | Result |
|---|---|
| B1, replacing A1 | **RUNS.** The header test module defines `SKILL`, `DEFINITIONS`, `json`, and `re`. B1 correctly adds missing `importlib.util`. Loading the real script succeeded; `load_constants` returned a pair whose second member contains `900`, `"merge"`, and `["p25","p75"]`. |
| A2, renamed decimal test | **RUNS.** Its helpers resolve. An in-memory replacement of the class-p50 formatter produced the specified `4.28` headline. The actual changed test was not executed. |
| A7 with B6, hostile reason | **NEEDS FIX.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`, add `from superclaude.cli.issue_pipeline import brief`; `brief` is currently absent. Use a raw string for the hostile reason so `\\1` remains literal. The actual builder accepts `brief.build(1183, "spec", route="brainstorm")`; its default level is `"none"`. |
| A10, CRLF | **NEEDS FIX.** At the same test location call `el._raise_route`, not unbound `_raise_route`. The proposed function does not exist yet. Its reconstructed in-memory body passed the exact CRLF assertions. |
| Phase-3 raise idempotence | **UNVERIFIED integration.** Required helpers exist: `_write_env(tmp_path, owners=None, hours=(4, 3), word="complex", hint=None, **kw)`, `_apply(env, phase=None, repo=...)`, `_line(text, label)`. Explicitly call `_apply(env, 3)` twice. The reconstructed headline-plus-raise sequence was stable, including already-complex input; actual apply integration remains unbuilt |

[Returned message truncated here by the transport; the rest was not received.]


# Invariant probe and consensus (Round 2.5)

The consensus the fault-finder probed is `consensus-after-round2.md`; its findings, the gate trace for the sufficiency challenge and the existence check of named tests are in `invariant-probe.md` (40 findings; summary: 22 ADDRESSED, 18 UNADDRESSED: HIGH 2, MEDIUM 7, LOW 9). All of Round 3 above responds to it.

# Scoring Matrix

Winner = the approach a majority of advocates ended on after Round 3 (a point counts as agreed when at least 2 of 3 advocates end on the same approach; "A/B" means the approaches of A and B coincide). Confidence follows the protocol's ranges: 90-100 unanimous with strong evidence, 70-89 clear majority with evidence, 50-69 contested with a slight edge. "Conceded" names the advocate that gave the point up.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L1 | A (identifier scheme FR/T/R/Q) | 80% | B adopted A's identifiers in Round 2; C scored A in Round 1 |
| S-002 | L1 | A (decisions grouped by item) | 75% | B adopted it in Round 2; C scored A in Round 1 |
| S-003 | L2 | A (numbered tests, assertion that fails) | 95% | all three adopted it (C conceded traceability) |
| S-004 | L2 | A (exact replacement wording) | 90% | all three; B's Round 2 gives exact text for every edit |
| S-005 | L1 | B (categorized list, relative paths) with A's FR and test IDs | 70% | B and C scored B; B's Round 2 position adds A's IDs |
| C-001 | L2 | A (separate `_raise_route` after `_headline`) | 90% | B conceded in Round 1 (outside caller `launch_before_after.py:132`); C conceded |
| C-002 | L3 | B (raise any first word that is not exactly `brainstorm` when this call wrote `complex`) | 90% | A adopted in Round 2 after `brief.py:173-175` refuses other words; C took the hybrid |
| C-003 | L3 | A and B (no route repair on a failed estimate job) | 85% | early return `LK:1544-1548` precedes `_headline`; C conceded; residual R-failed-job named |
| C-004 | L1 | B's tail `(the worker wrote: <value>)` with A's verb "raised" | 75% | no separator parsing needed; B's Round 2 chose it |
| C-005 | L2 | B and C (no `spec_route` output key) | 90% | A conceded: no named consumer |
| C-006 | L2 | Hybrid: A's inventory rows 1-8 plus B's docs/designs sentence plus C's estimator-status sentence; templates untouched | 90% | A's inventory verified complete by B; C conceded the missed rows |
| C-007 | L2 | B and C (fill the three header keys at build time) | 90% | A conceded: stored set is fixed by `table.py:42, 324`; owner range is the header meaning (`policy.json` O-6, design 3.2) |
| C-008 | L3 | B (one shared block finder, refuse before writing) with C's no-partial-output rule | 80% | A and B converged in Round 2; C kept explicit-null preservation; no membership validator |
| C-009 | L2 | B (exact command, kept source commit, serialized comparison) | 90% | B showed the command reproduces the shipped file byte for byte today; acceptance made base-relative by INV-026 |
| C-010 | L2 | B (figure-free paragraph), wording corrected by B2 | 90% | probe INV-017 showed the "only complex classes" sentence false |
| C-011 | L2 | B (decision record only, nothing in `refs/estimate.md`, no code change) | 85% | A dropped its `RebuildError` change; C withdrew the extra rebuild test |
| C-012 | L1 | A (pull request description under a fixed heading) | 85% | B and C conceded durability |
| C-013 | L3 | A with C (one-line invariant plus a hermetic thin-class case) | 80% | probe INV-024 confirmed the invariant holds where asserted |
| C-014 | L1 | A and B (verified `done` path in both copies; literal band command) | 85% | C conceded it left the path unnamed |
| X-001 | L2 | B and C (fill; schema_version unchanged; header test via the claim-side reader, amendment B1) | 90% | A conceded in Round 2; B1 replaces A's regex test because the fence rule differs |
| X-002 | L3 | A and B (rule f stays) | 90% | C conceded; named residual |
| X-003 | L3 | B (zero or two route lines byte-equal; no insert; no refusal) | 90% | A and C converged on it |
| X-004 | L2 | A and B (no template change) | 85% | C conceded for this change; vague phrase kept as follow-up |
| X-005 | L2 | A and B (no figures or dataset history in the installed ref) | 95% | all three |
| X-006 | L2 | A and B (keep `bc5a7a4`) | 95% | adoption rebuild kept the switch commit; all three |
| A-001 | L2 | QUALIFY (all three) | 85% | command reproduces the shipped table today; refusal means stop and report |
| A-002 | L2 | REJECT as stated, closed by A's inventory | 90% | B verified the inventory complete |
| A-003 | L3 | QUALIFY (all three) | 85% | known consumers safe; others unverified (probe INV-001 to INV-005) |
| A-004 | L2 | ACCEPT (A and C), QUALIFY (B: owner confirms) | 85% | structural complex is a stronger reason to brainstorm |

# Convergence Assessment

- Points resolved: 29 of 29 (S 5, C 14, X 6, A 4)
- Alignment: 100% (Round 1: 25 of 29 = 86%; Round 2: 29 of 29; Round 3 kept 29 of 29 and resolved the invariant findings)
- Threshold: 75%
- Taxonomy coverage: L1, L2 and L3 each debated in every round; no forced round was needed
- Invariant gate: Round 2.5 found 2 HIGH UNADDRESSED findings (INV-025, INV-040), which blocked convergence; both were verified by the orchestrator against `tests/estimate/test_estimate_table.py:119-121` and `tests/skills/test_issue_estimate_apply.py:1342-1354` and resolved in Round 3 by amendments all three advocates accepted. 7 MEDIUM findings were resolved by amendment or named residual; 9 LOW findings were accepted as named residuals or small amendments.
- Status: CONVERGED
- Unresolved points: none. Open items that need the owner (not debate): the direction of the route rule (raise only; Q1), item 5 documentation only, item 6 left refused, the header test coupling (dropped), and the optional follow-up to tie step 1 of a `--stage spec` file to the route.
- Residuals accepted in Round 3 (12, merged list in `round3-advocate-B.md`): R-failed-job, R-dup, R-rounding, R-templates, R-model-read, R-bug-no-stage, R-unmatched, R-u2028, R-no-complexity-line, R-reclaim-window, R-quoted-route, R-stale-copy.
