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
