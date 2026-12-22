# Re-review after fix cycle 1: merged-output.md (issue 1420, faster Python 3.10 CI checks)

Reviewed: `.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/merged-output.md` (538 lines, read completely), against `plan-review.md`, `merge-log.md` section "Review Corrections (fix cycle 1)", `debate/round3-A.md`, `round3-B.md`, `round3-C.md` (INV-019, INV-027 sections), `invariant-probe.md`, `seed-brief.md` and `.github/workflows/test.yml` (lines 1-200, re-read).

## Verdict: FAIL

BLOCKING: 1. MINOR: 3 new (the 11 original minors are all applied).

B1 and B2 are resolved. The one remaining blocker is new: the node-level duplicate clause of FR-013 is red from the day it is introduced and the text gives no way or order to make it green (section "New problems", N1).

---

## 1. B1 and B2

### B2 (cross-lane inputs): RESOLVED
Line 135, part (3): "the collected node ids recorded under (2) by every per-push test job (the one big job or each shard, and the swarm lanes), read together in one comparison so that a node id collected by two per-push lanes is visible; the swarm lanes write no such record today (`test.yml` line 80 has no report option), so each gets the same recording step, and its cost counts in that lane's time".
Line 139 dry run: "one identifier collected by two per-push lanes without a ledger row, for example the big job and a swarm lane".

Which job holds which input (evaluated against `test.yml` as read: `test`, `swarm-marker-matrix`, `lint`, `doctor-check`, `test-summary` with `needs` of the four and `if: always()`):

| Input | Reading A (shards plus gate) | Reading B (one job plus Test Summary) |
|---|---|---|
| (1) lane table, `testpaths` file listing, exclusion source | the job that builds the shard lists, before any shard starts (line 136) | the last step of the one job (line 137); lane table lists the swarm lanes |
| (2) own collected and deselected ids | last step of each shard; each swarm lane gets the same recording step | last step of the one job; same for each swarm lane |
| (3) every per-push job's recorded ids, one comparison | "Test on Python 3.10" gate or "Test Summary" (line 136) | "Test Summary" (line 137) |
| (4) ledger | needed in (1) and (3) | needed in (1) and (3) |

The comparison can be evaluated as specified, apart from three small transport gaps (M-N2, M-N3 below). The earlier hole (no step holds the big job's ids and the swarm lanes' ids together) is closed: under Reading B Test Summary reads both, under Reading A the gate or Test Summary reads every shard plus the swarm lanes.

### B1 (later-trigger lanes): RESOLVED
Line 135: "or when a ledger row names a destination lane that runs on the current event and that lane did not collect the id. For a destination on a later trigger (merge-only or scheduled lane), the per-push comparison checks the ledger rows against the approved assignment only; the lane's actual execution is proved by its destination run evidence (FR-017) at acceptance and on the lane's own trigger, not by an invented destination run for every pull request."
Line 139 dry runs: "one ledger destination that runs on the current event and does not collect its id, one ledger row for a later-trigger lane that differs from the approved assignment ... each later-trigger lane's destination run evidence (FR-017) exists at acceptance and for each run on its own trigger."
Consistent with line 150 (FR-017: merge-only lane never in the `needs` of a per-push aggregator) and line 204 (NFR-010: event policy instead of a skipped-result exemption), and with the round3-C.md INV-019 sentence ("Later-trigger destinations use approved assignments in a per-push comparison and actual destination execution evidence at acceptance and on their defined trigger, not an invented destination run for every pull request").

Does a pull request run still pass when a ledger row moves a test to a merge-only or scheduled lane? Yes. The row is compared to the approved assignment only; no destination report is required on a pull request run; no job for that lane is in any per-push `needs`. The moved id is a ledgered absence in the big job (row exists), so neither "deselected id with no ledger row" nor "ledger destination that did not collect" fires. Residual wording gap: "approved assignment" is not tied to a named file (M-N1).

## 2. M1 to M11

| Id | Status | Merged-output.md line |
|---|---|---|
| M1 | applied | 135: swarm lanes write no record today (`test.yml` line 80), each gets the recording step, cost counts in that lane. Confirmed against `test.yml` line 80 (no report option). |
| M2 | applied | 114: FR-006 cites NFR-010 and the empty-shard mechanics, no longer FR-013; NFR-010 (line 204) does reject an empty expected list. |
| M3 | applied | 141: "any new ignore not in the exclusion source (FR-015)". |
| M4 | applied | 135: lane table lists the swarm lanes; a file may sit in the big job and a swarm lane only when ledger rows account for the overlap at node level. |
| M5 | applied | 144: "for a parallel or shared selection (shard lists under Reading A; tier or lane lists under either reading)"; serial step (`test.yml` line 142) named as the one exception. |
| M6 | applied | 124: "equal outcomes per node id are shown, not assumed, before any duplicate is removed". |
| M7 | applied | 369: "evidence file" defined in section 6. |
| M8 | applied | 152 (provenance comment "Variant B's R10, not merged R10"); the merged text has no colliding R-ids; R10 and R11 at lines 464 and 465 are the merged rows. |
| M9 | applied | 13 (H1 "Requirements specification: faster Python 3.10 CI checks (issue 1420)"); front matter lines 1-6 have no "base: Variant C". Line 9 keeps the provenance comment `<!-- Base: Variant C -->`; a grep of non-comment lines finds no "Variant A/B/C" and no INV/C/X/U/A debate code outside comments (the single hit, line 513, is inside an HTML comment). Acceptable. |
| M10 | applied | 513: tie sentence names the four elements (per-case timers, warm-up counted, `1MB-big` alone, slow control as fixed cost) and points to S-03 Measure (line 278, which carries them). |
| M11 | applied | 407: "Report W and its verdict under NFR-014." now after the last verdict line (405), so it follows both readings. |

Observations i to iii also applied: D8 sentence restored (486), R14 now 282 s, 1,130 worker-seconds, 412 s (468, matches 156 and 246), S-08 Basis states the 90 s single-file value and 425 for the batch (330).

## 3. New problems introduced by the fixes

### N1. BLOCKING: FR-013's node-level duplicate clause fails from the day it lands, and the text gives no order and no way to make it pass
Evidence. `test.yml` line 47: the big job runs `pytest ... -n auto --ignore=tests/cli/test_verify_sync_hooks.py` over the whole tree, with no marker filter, so every `imm` or `inv` marked test under `tests/swarm/` runs there. Lines 78-80: the two swarm lanes run `pytest tests/swarm/ -m imm|inv`. Those marked ids are therefore collected by two per-push lanes today (the merge-log itself says so: "until S-05 or ledger rows exist, today's swarm duplicates fail FR-013's node-level clause").
In merged-output.md:
- Line 135 fails the run "when a node id runs in two per-push lanes without a ledger row", and "a test file is in no lane or in two" unless "ledger rows account for the overlap at node level".
- Nothing says when FR-013 is introduced relative to S-05 (duplicate removal). NFR-015 (line 219) gives a landing order for strategies but does not place the completeness check. FR-009 (line 123) and S-05 (lines 292-301) make removal conditional on verification, and S-05 "Fair alternative" and section 5 intro (line 225) allow S-05 to be rejected after a trial, in which case the duplicates stay for good.
- The ledger (section 7, line 418) has four actions: drop, merge, move, reduce. None describes "deliberately kept in two per-push lanes", and the table requires fields (Protection lost, Why ROI is too low, Revert path) that do not fit a kept duplicate. So the only legitimate way to make FR-013 pass while S-05 is rejected is an action the document does not define.
- Also unstated: whether baseline runs (which must carry the recording hook, line 138) evaluate the check. If they do, "Test Summary" is red on the unchanged baseline.
A developer following the text would build a required check that is red on the first push, or would have to invent ledger semantics.
Exact one-sentence fix (add at the end of the first paragraph of FR-013, and add the action to line 418): "The check lands in the same change as one ledger row, action `keep` (a deliberately retained overlap, with the reason and approver), for every node id that the big job and a swarm lane both collect today, or after S-05 has removed those ids from the big job (their rows then being `move`); baseline runs record ids but do not evaluate the check."

### M-N1. MINOR: "approved assignment" has no named source
Line 135 and line 139 compare a later-trigger lane's ledger rows with "the approved assignment", but the text never says where that is kept. The lane table (part 1) is the natural place. Fix: "the approved assignment (the lane table's list for that lane)". Needed so the dry run "one ledger row for a later-trigger lane that differs from the approved assignment" can be run.

### M-N2. MINOR: marker deselection by the swarm lanes reads as "deselected ids without a ledger row"
Part (2) records every deselected id (line 135, `pytest_deselected` hook), and the check fails "when a deselected id has no ledger row". The swarm lanes run `-m imm` or `-m inv` over `tests/swarm/`, which deselects every other test in that directory (thousands of ids, all run elsewhere). Read literally, each is an unledgered deselection. The dry run says "one unledgered `--deselect`", which shows the intent is explicit deselection, but the requirement sentence does not say so. Fix: "a deselected id that the lane's own marker expression, listed in the lane table, does not account for". The wording comes from the agreed round 3 text (round3-B.md, round3-A.md), so it predates the fix cycle; it is raised here because the swarm lanes are now explicitly inside the check.

### M-N3. MINOR: transport and placement details the "gate or Test Summary" choice leaves open
(a) Line 136 allows part (3) in "the 'Test on Python 3.10' gate job or in 'Test Summary'". Under NFR-010 (line 204) the gate needs the shards only; the swarm lanes' records are readable there only if the gate also needs the swarm lanes. State "Test Summary, or a gate that also needs the swarm lanes". (b) In `test.yml` the `test-summary` job (lines 191-200) has no checkout and no download step, yet part (3) and (4) read the committed lane table, the ledger and every job's records. The round 3 C text required "all recording, transfer and checking costs shall be measured, charged to their actual jobs and W"; the merged text says recording cost counts in the lane but does not mention transfer (upload and download of the records) or the checkout. Add "transfer" to the cost sentence in line 138.

## 4. The four invariant-closing texts

- FR-013 (line 135-139): present and complete: no second collection; recorded in-process; placement per reading; 10 s budget fixed before candidate results and marked as the specification's own number (D13); baseline instrumented the same; dry runs. Consistent with C's later-trigger sentence, B's Test Summary placement, A and C's pre-launch list check and C's explicit-recording amendment. Carries the N1 gap.
- FR-015 (line 144): present; filtered lists (A, C) with the import-refusal guard keyed on `PYTEST_XDIST_WORKER`, B's ignore hook as a conditional alternative with C's equivalence condition, lines 584-586 flagged as local-cache only and CI behaviour UNVERIFIED. Matches round3-C.md and the plan. Check line present.
- FR-018 (line 153-157): present; formula and ranking per round3-B.md (line 66); route (a) to (c) per B, with C's collection-strategy replacement and no-credit-for-moved-work clause; non-double-counting from C; arithmetic 3,130 - 460 = 2,670, 2,670 - 2,000 = 670, 282 + 130 = 412, 1,219 / 412 = 2.96 correct; route (a) "not an eleventh strategy" consistent with the exactly-ten rule (lines 224, 230).
- NFR-010 (line 204-205): present; `if: always()`, exactly `success`, event policy for merge-only lanes, expected-report and empty-list rejection, static assertion in `tests/identity/test_github_files_and_floors.py` (loads `test.yml` at line 62 per FR-019's cited range), the current hole at `test.yml` line 199 (re-read: rejects only `failure` and `cancelled`; confirmed). Reading A and Reading B induced cases listed.
Mutual consistency: FR-013 and FR-017 and NFR-010 agree that merge-only lanes are outside per-push `needs`; FR-006 and NFR-010 agree on empty shards; FR-014 and FR-013 agree on the exclusion source; FR-018's evidence file and NFR-010's run links point at the one definition (line 369). The only inconsistency is N1 (FR-013 against the current workflow, S-05 and the ledger action list).

## 5. Hard constraints

- Both readings open: pass. D1 (line 479) asks the owner; the proposal at line 70 is marked "Until the owner rules, this is a proposal"; FR-018 leaves the route to the owner; NFR-014 leaves W as a target to D1; line 516 says no unanswered decision becomes an assumed rule; FR-013, FR-018, FR-023 and NFR-010 give both readings' placement or cases. No text answers the question.
- Exactly 10 strategies: pass. Lines 224 and 230 ("exactly ten real trials ... never gains an eleventh"), ten `### S-` headings (S-01 to S-10), FR-003 line 105 "exactly 10", FR-018 route (a) "not an eleventh strategy". Table arithmetic re-checked: 228 + 107 + 90 = 425; 402 + 142 + 264 + 238 + 425 + 176 + 157 + 105 + 91 = 2,000.
- REQ-1420001 to 004: pass, lines 525-528, each with requirements and evidence; maintainability list line 531 covers the rest; the 38 FR and NFR ids (23 FR, 15 NFR) all appear.
- Check line on every requirement: pass. 38 requirement bullets and 38 two-space-indented `Check:` lines (counted by search); no `Acceptance check:` left.

## 6. Eight numbers spot-checked against seed-brief.md

- Run 50974996309, 20m19s, 19m38s test step: seed lines 17 and 57; merged line 41. Match.
- About 39 s setup and about 90 s collection and worker start, 130 s fixed, about 115 s left against about 1,085 s: seed line 21; merged line 72. Match.
- 45,032 collected and 44,876 passed: seed lines 17 and 49; merged lines 42 and 391. Match.
- 244 s one fifth of 20m19s: seed line 40; merged line 60 (1,219 s, 243.8 s). Match.
- Ten files hold about 2,000 of 3,130 matched worker-seconds: seed line 22; merged lines 46 and 245. Match.
- `test_launch_level_guard.py` about 544 s and 4,420 items: seed line 22; merged lines 77 and 286, and 402 + 142 = 544. Match.
- About 282 s ideal time (1,130 worker-seconds on 4 workers) against the seed's "about 280 s": seed line 23; merged lines 246, 156, 468. Consistent rounding; the same value is used everywhere (observation ii is closed).
- 20m19s / 19m07s / 16m32s as 244 / 229 / 198 s: line 483 (D5), line 373 (runs) and line 60; arithmetic correct (1,219 / 5; 1,147 / 5; 992 / 5).
Not independently re-derived: 36 `imm`/`inv` marks in four `tests/pr_submit/` files (line 123) and 404 timed runs (line 275), both taken from the probe and round files, which `plan-review.md` already re-checked.

## What was checked

Whole merged document (lines 1-538); each of the two original blockers and eleven minors against the quoted lines; the merge-log correction section (all claims matched the document); three advocates' INV-019 and INV-027 texts and the convergence record; `test.yml` lines 1-200 (job names, `needs`, big-job command, swarm-lane command, summary condition, absence of checkout in the summary job) to test whether FR-013 can be evaluated and whether it passes today; pull request behaviour for a move to a merge-only lane; Reading A and Reading B input placement for each part of FR-013; the four invariant texts for presence, completeness and cross-consistency; owner-question openness; ten strategies; REQ mapping; Check lines; stray provenance labels in prose; eight numbers.

Not checked: the pytest version CI resolves, the live ruleset, hosted-run timings (all flagged UNVERIFIED in the document), and the refactor plan file itself (only the merged output was reviewed in this pass).
