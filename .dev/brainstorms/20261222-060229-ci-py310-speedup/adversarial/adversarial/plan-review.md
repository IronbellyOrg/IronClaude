# Plan review: refactor-plan.md (Step 4, independent analytical review)

Reviewed file: `.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/refactor-plan.md` (509 lines, 39 changes, 30 not-made rows).
Method: read the plan, the base (`blind/variant-C.md`), variants A and B, `base-selection.md`, `debate/convergence-round3.md`, `debate/scoring-matrix-round3.md`, `debate/round3-A.md`, `round3-B.md`, `round3-C.md` and `invariant-probe.md`. Repository lines the plan cites were re-read in `.github/workflows/test.yml`, `pyproject.toml`, `Makefile` and `tests/hooks/test_launch_level_guard.py`.

## Verdict: FAIL

BLOCKING: 2. MINOR: 11.

Both blocking findings sit in Change 13 (FR-013, the INV-019 text) and have one small joint fix. Everything else is wording or form.

---

## BLOCKING findings

### B1. FR-013 fails on every push and pull request for ledger rows whose destination is a later-trigger lane (Change 13 vs Changes 12 and 28)
- Evidence, Change 13, part (3): "the collected node ids of the lanes the ledger names as destinations (swarm lanes, moved tiers), from reports those lanes already write". Failure clause: "...or when a ledger row's destination lane did not collect the id". Check: "one ledger destination that does not collect its id ... fail[s] the required result".
- Change 12 (FR-017) and Change 28 (NFR-010) say a merge-only lane runs only on push to `integration` and is never in the `needs` of a per-push aggregator. On a pull request run that lane has no report, so the clause fires for every ledger row that moves a test to it. A merge following the plan produces a completeness check that goes red on every PR as soon as one move to a merge-only or scheduled lane is ledgered.
- The fix was written in the round: `debate/round3-C.md`, INV-019 section, "Later-trigger destinations use approved assignments in a per-push comparison and actual destination execution evidence at acceptance and on their defined trigger, not an invented destination run for every pull request." B's own narrative (round3-B.md, INV-019 reaction 2) says "Merge-only lanes are proved by C FR-010 destination run evidence, not per push", but B's pasteable text omits it. The plan's rationale for Change 13 lists C's explicit-recording amendment and the 10 s wording, but not this one, and "Changes NOT Being Made" does not list it.
- Required correction: in FR-013 part (3) and the failure clause, limit the per-run destination-collected test to lanes that run on the current event; for a later-trigger lane compare ledger rows to the approved assignment per push, and prove execution by FR-017's run evidence at acceptance and on the lane's trigger.

### B2. FR-013's "node id runs in two per-push lanes" clause and its "one duplicated identifier" dry run have no step that can evaluate them (Change 13)
- Evidence: the failure list includes "when a node id runs in two per-push lanes without a ledger row" and the Check includes "one duplicated identifier". This is A's wording (round3-A.md FR-006a: "neither run in exactly one per-push lane...") blended with B's placement. B's text (round3-B.md) deliberately dropped the node-level duplicate comparison and kept only file-level duplicates.
- In the plan's placements: parts (1) and (2) run inside one job, so they see only that job's ids. Part (3) reads only the ledger's destination lanes, not the big job's recorded ids. So under Reading B no step holds both the big job's collected ids and the swarm lanes' ids (the exact duplicate case S-05 targets), and under Reading A the gate or Test Summary is not told to read every shard's recorded ids. The dry run cannot be executed as specified.
- Required correction: add to part (3) "the collected node ids recorded by every per-push test job" as an input of the Test Summary or gate comparison, or delete the node-level duplicate clause and its dry run and keep B's file-level rule. Fix together with B1.

---

## MINOR findings

M1. Change 13 part (3), "from reports those lanes already write", is false for the current workflow. `test.yml` line 80 runs `pytest tests/swarm/ -m ${{ matrix.marker }} -v --tb=short --color=yes`; a search of `test.yml` and `pyproject.toml` finds no junit, artifact upload or report option. Say the lanes get a recording step and that its cost counts in that lane (also needed for Change 28's "one complete current-run report"). Origin: B's text, copied unchanged.

M2. Change 9 appends "FR-013 enforces this on every run" to FR-006 (empty shard or lane). FR-013's failure conditions (Change 13) do not include an empty shard or lane. An empty shard exits with code 5 and fails its own job (turned red by NFR-010), and NFR-010 rejects an empty expected list, but FR-013 itself does not enforce it. Reword to cite NFR-010 or add the condition.

M3. FR-014 (Change 14) says "any ignored file, deselected id or unassigned file without a matching row fails the check", while FR-013 part (1) subtracts the exclusion source (FR-015), which holds the serial file and the `collect_ignore` entry. Read literally, existing exclusions need ledger rows. C's note that existing optional exclusions are baseline policy (round3-C.md, INV-019 after the requirement text) was not carried. Say "a new ignore not in the exclusion source".

M4. FR-013's file-level rule "a test file is in no lane or in two" would fire today on `tests/swarm/` files, which are collected by the big job and by the swarm lanes, and still would after S-05 (unmarked tests stay in the big job). State that the lane table lists the swarm lanes and that overlap is allowed only with ledger rows at node level.

M5. FR-015 (Change 15): "Every command that passes explicit files or node ids to pytest ... builds its list with those paths removed". The legitimate serial step (`test.yml` line 142) names the serial file explicitly. The check recognises that step, but the requirement sentence should be scoped to parallel or shared selections (shard, tier and lane lists).

M6. Change 11 replaces FR-009 and drops the base wording "only after verifying the marker lanes cover the actual candidate node identifiers and outcomes". The plan's own "Base content to preserve" list names "FR-009 outcome comparison before duplicate removal". The new check says outcomes are "shown, not assumed" but never says "before removal". Restore "after" or "before" in the requirement or check.

M7. "evidence file" is used six times in inserted text (FR-017, FR-018, FR-023, NFR-010, Change 6 table) and is defined nowhere (the base says only "Store GitHub run and individual job links with all raw timing and outcome evidence"). Add one defining sentence in section 6.

M8. Ids in commentary collide with the merged ids. Rationales and not-made rows cite Variant B's R10 and R11 (Change 17 rationale, "INV-015" row), while Change 37 makes R10 "Wrong aggregate status" and R11 "Stale duration assignments". The Overview line "five restructure a section (3, 7, 8, 9, 10)" can be read as change numbers, not section numbers. Prefix B's ids ("B's R10") and write "sections 3, 7, 8, 9, 10".

M9. The base H1 reads "Requirements specification: faster Python 3.10 checks, variant C", and Change 1's front matter says "base: Variant C". Change 39 fixes only "This variant supplies". The blind label leaks into the merged spec. Retitle the H1 and drop the label from the front matter.

M10. Change 38's tie sentence says "the benchmark cost is settled by fresh per-case timers (S-03)". The agreed X-006 text (round3-A.md INV-012, accepted in round3-B.md) is "fresh per-case timers, warm-up counted, `1MB-big` alone, control as fixed cost". The full text is in Change 10's S-03 Measure, so nothing is lost; add "(text in S-03 Measure)" or the four elements.

M11. Change 31 puts "Report W and its verdict under NFR-014." after base line 242, inside the Reading A paragraph, but the sentence applies to both readings. Place it after line 246 (end of "Final timing verdicts") or at the end of the subsection.

---

## Check 1: Coverage of the 54 points (A or B winners)

Winners in `scoring-matrix-round3.md`: 12 A, 14 B, 19 C, 2 TIE, 7 QUALIFY or REJECT = 54 (matches the "19 of 54" in `base-selection.md`). Every A or B winner is integrated by a change; none is in neither place.

| Winner | Points and the change that integrates them |
|---|---|
| A (12) | C-005 Ch 5; C-007 Ch 13; C-012 Ch 18; C-013 Ch 11; C-015 Ch 34, 15; C-021 Ch 6 (refresh part rejected, see below); C-025 Ch 20; S-002 Ch 6; S-004 Ch 2; S-008 Ch 17, 33; S-012 Ch 39; X-001 Ch 11 |
| B (14) | C-002 Ch 32; C-006 Ch 36; C-008 Ch 22; C-010 Ch 23; C-014 Ch 8; C-017 Ch 17; C-019 Ch 30; C-020 Ch 22 (frozen flag) plus the not-made row for `-v` trimming; S-001 Ch 1; S-009 Ch 36; S-010 Ch 37; S-011 Ch 38; X-003 Ch 36; X-008 Ch 36 |
| QUALIFY or REJECT | A-001 Ch 22, 38; A-002 Ch 4, 38; A-003 not-made row (A-003, C-009) and Ch 38; A-004 Ch 38 assumptions row; A-005 Ch 22 and Ch 38; A-006 Ch 18; A-007 Ch 24 |
| TIE | S-003 Ch 7; X-006 Ch 10 |

Notes: C-021's A part "automatic timing refresh route" is not integrated; the not-made row "INV-022, C-021" gives the reason (all three advocates dropped it in round 3, INV-001 and INV-022), so it is accounted. Unique contributions U-001 to U-009 map to changes, U-010 to a not-made row; U-011 to U-017 are in the Overview preserve list. Percent values quoted in the plan rationales match the matrix for the 25 I compared.

## Check 2: The 15 closing requirements (4 HIGH, 9 MEDIUM, 2 LOW)

Each is present. "Source" is the Round 3 text the plan follows. No text decides Reading A against Reading B (see Check 4). Where the plan chose a majority or a minority wording, its rationale says so, with the exceptions listed in the last column.

| Id | Plan location | Matches the agreed text | Issue |
|---|---|---|---|
| INV-006 HIGH | Ch 28, NFR-010 | B's text (A's NFR-010a, static assertion, empty list) plus C's expected-shard report and Reading B check; 2-1 on the static assertion stated | none |
| INV-015 HIGH | Ch 15, FR-015 | Filtered lists (A, C) with import refusal; B's hook as a conditional alternative (C's condition); C's check; line numbers 584-586 (B, C), A's 581-583 explained | M5 |
| INV-019 HIGH | Ch 13, FR-013 | B's text with C's explicit recording, A and C's list check before shard launch, 10 s (A, B) "fixed before candidate timing results" (C) | B1, B2, M1, M4 |
| INV-027 HIGH | Ch 17, FR-018 | B's text with C's non-double-counting, collection-replacement route and no-credit clause; arithmetic re-checked (3,130 - 460 = 2,670; 2,670 - 2,000 = 670; 282 + 130 = 412 s; 1,219 / 412 = 2.96) | none |
| INV-004 MED | Ch 29, NFR-011 | B's text with C's rule that a correctness run is not a timing sample; 0.9^5 about 59 percent correct | none |
| INV-007 MED | Ch 12, FR-017 | A's text, B's simplest form, C's "no particular layout"; stated | none |
| INV-010 MED | Ch 14, FR-014 | A and B (2-1), C's durable manifest to D14; stated | M3 |
| INV-012 MED | Ch 38 | A's six-assumption mapping verified: A-008 to D3, D4 (A's D6 is merged D3); A-009 to FR-019, NFR-010, D8; A-010 to NFR-005, NFR-014; A-011 to FR-016; A-012 to NFR-011; A-013 to NFR-013; C's separate denominator (54 voted, 6 unvoted) | M10 |
| INV-016 MED | Ch 16, FR-016 | C's text verbatim (superset of A and B); lines 2573, 3025, 3357 | none |
| INV-022 MED | Ch 27, NFR-013 | A's revised NFR-006 with C's fingerprint list and arm rule | none |
| INV-024 MED | Ch 21, FR-023 | A's rule with B's measured collection and C's no-infeasibility clause; 0.9 kept (2-1) and stated | none |
| INV-025 MED | Ch 22, NFR-002 | A's text with C's NOT DEMONSTRATED fallback and J; C's scaled spread rejected (2-1) and stated | none |
| INV-026 MED | Ch 31, NFR-014 | A's text with B's same-baseline-runs clause and C's measures; W not made a target (D1) | M11 |
| INV-001 LOW | Ch 27 | closed by the committed frozen file, "no cross-run token or fork access is needed" | none |
| INV-017 LOW | Ch 9 | A's cap and removal text and dry run present | M2 |

No misquotation of an advocate's pasteable text was found beyond the points in the last column. Plan changes that merge two advocates' wordings say which one they follow.

## Check 3: Id mapping

- New ids FR-013 to FR-023 and NFR-011 to NFR-015 are each defined once (FR-013 Ch 13, FR-014 Ch 14, FR-015 Ch 15, FR-016 Ch 16, FR-017 Ch 12, FR-018 Ch 17, FR-019 Ch 18, FR-020 Ch 19, FR-021 Ch 20, FR-022 Ch 6, FR-023 Ch 21; NFR-011 Ch 29, NFR-012 Ch 30, NFR-013 Ch 27, NFR-014 Ch 31, NFR-015 Ch 32). No duplicate, no gap. NFR-010 is replaced in place (Ch 28).
- The instruction-2 translation table matches the change texts: A's FR-006a, FR-006b, FR-007a, FR-004a, FR-010a, FR-016, NFR-010a, NFR-004a and revised NFR-006 map to FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, NFR-010, NFR-011, NFR-013, each used consistently. A's D6 to D3, A's D8 to D9 and the NFR-003 to NFR-005 note are correct against `blind/variant-A.md` lines 232-239. A scan of the plan finds the old ids (FR-006a and the others) only in "Source" lines and in the instructions, never in a pasteable `>` text.
- Every D1 to D15 and every FR, NFR and G id referenced is defined; D7 and D10 are defined and referenced once or not at all, which is harmless. Risk Summary lists all 39 changes exactly once.
- REQ mapping (Ch 39): every FR-001 to FR-023 and NFR-001 to NFR-015 appears in a requirement cell or in the maintainability list.
- Open items: M8 (R-id collisions in commentary), M7 (term "evidence file").

## Check 4: Hard constraints

- Both readings open: no text answers D1. Statements that look closest are conditional or proposals: Ch 5 ("Proposal for the owner ... Until the owner rules, this is a proposal"), Ch 36 ("Proposed approval split (decision D4)"), FR-018 (owner picks the route), NFR-014 (W as target left to D1), D8 ("proposed"), FR-023 ("Reading B receives no target credit", which equals base S-02), FR-022 and Components ("Reading A only"). No "Reading A:" or "Reading B:" line of the base is deleted or weakened by any change.
- Exactly 10 strategies: Ch 33 keeps "exactly ten real trials" and an untried strategy is not counted; Ch 34 and 35 change batches only, and the sums are correct (402 + 142 = 544; 544 + 264 + 238 + 425 + 176 + 157 + 105 + 91 = 2,000; 228 + 107 + 90 = 425). FR-018 route (a) is stated as "not an eleventh strategy".
- REQ-1420001 to 004 mapped (Ch 39); base quote and evidence lines 302, 304, 307, 309, 312, 314, 317, 319 and 321-322 exist as cited.
- Check lines: every new or replaced requirement (FR-013 to FR-023, NFR-002, 003, 010 to 015, FR-002, FR-009, NFR-006) carries a `Check:` line; Ch 7 renames all 22 base labels (12 FR plus 10 NFR) and leaves "Acceptance evidence:" alone.
- UNVERIFIED: no change deletes a base UNVERIFIED marker; inserted text adds UNVERIFIED for the CI pytest version, the default branch, the ruleset, runner specs and the seed estimates.
- Numbers spot-checked (all sourced or flagged as the specification's own): 1,166 ms against 3.5 s and lines 1033-1045 (variant B, guard file); 404 runs and lines 1089-1096 (probe); 0.5 to 0.9 s and "about 4 minutes" at guard lines 1030-1031, `LARGE_RUNS = SPD_RUNS` at line 1032 (re-read); 36 marks in four `pr_submit` files (probe, 12 + 13 + 4 + 7); 89 test files (variant A); run ids and times 16m32s, 19m07s, 20m19s and "about 3.8 minutes" (227 s); 198, 229, 244 s one-fifths; 10 s and 0.9 (flagged as the spec's own, D13); 5 green runs (flagged, D9); 59 percent (0.9^5 = 0.59); `test.yml` lines 4-5, 8, 29, 30, 47, 72, 80, 137-142, 199 and `pyproject.toml` lines 108-109, 113 and `Makefile` line 15 (re-read, correct). No invented number found.

## Check 5: Order and conflicts

- All base targets exist as cited: lines 8, 15, 32, 41, 53, 106, 217, 242, 254, 261, 267, 295; the 14 section-8 bullets (R9 = Queue-bound shards, R11 = Stale duration assignments, R14 = Unattainable Reading B budget); FR/NFR/S line positions used by Changes 8 to 12, 21, 25 to 28, 34, 35.
- No two changes edit the same line. Same-section pairs touch different lines (Ch 9 and 13 on FR-006 and FR-005; Ch 10 and 11 on S-03 and S-05; Ch 17 and 37 on the last risk, ordered 17 then 37 as written; Ch 22 and 31 on section 6 at lines 217 and 242; Ch 16, 21 and 34 on different S-04 and S-02 lines).
- Remaining conflicts are content ones: B1, B2, M3, M4 (inside the completeness text).

## What was checked

Coverage of all 54 matrix rows against the 39 changes and the not-made table; all 15 closing requirements against the three Round 3 files (text, amendments, majority or minority choice); id definitions and references across the plan (scripted scan of FR, NFR, D, R, G ids); the translation table against variant A's D-list; the Reading A and Reading B neutrality of each inserted text; the exactly-ten and disjointness arithmetic; check lines on all new and replaced requirements; UNVERIFIED retention; 12 numbers and 20 repository line citations against the repository and the round files; every base line cited as a target; overlapping edits; the stale-id scan of pasteable text; the claim that the swarm lanes already write reports (false, M1).

Not checked: whether a pytest version other than the local cache behaves as lines 584-586 describe (the plan marks it UNVERIFIED), the live ruleset, and any hosted-run timing.
