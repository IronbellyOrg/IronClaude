# Re-review 3 after fix cycle 2: merged-output.md (issue 1420, faster Python 3.10 CI checks)

Reviewed: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/merged-output.md` (read completely, 540 lines as the reader reports it; the merge-log says 539), against `plan-review-2.md` section 3, `merge-log.md` section "Review Corrections (fix cycle 2)" (lines 342-359), `.github/workflows/test.yml` (lines 36-50, 70-100, 186-200, plus a grep of every `pytest` line), `pyproject.toml` lines 104-115 and `tests/swarm/` marker lines.

## Verdict: PASS

BLOCKING: 0. MINOR: 5 (none changes what a developer would build in a wrong or unsatisfiable way; all are gaps in wording that a developer would close with a reasonable reading).

N1 is resolved. M-N1, M-N2 and M-N3 are applied and consistent between FR-013 and FR-014.

---

## 1. N1: is it truly resolved? RESOLVED

Facts I re-verified in the repository before the walk-through:
- `test.yml` line 47: the big job runs `pytest -v --tb=short --color=yes -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py` with no marker filter and `testpaths = ["tests"]` (`pyproject.toml` line 109 area), so it collects all of `tests/swarm/`.
- `test.yml` line 80: each swarm lane runs `pytest tests/swarm/ -m <imm|inv>`, no `-n`, no report option.
- `tests/swarm/` has 7 files with module-level `pytestmark = pytest.mark.imm` and 8 with `pytestmark = pytest.mark.inv`; no file carries both (I looped over the imm files looking for an inv mark; none). So today's overlap is a set of whole files, each collected by exactly two per-push lanes (the big job and one swarm lane), which fits the two-lane wording of the `keep` row.
- `test.yml` lines 191-200: `test-summary` has `needs: [test, swarm-marker-matrix, lint, doctor-check]`, `if: always()`, and no checkout step.

The text a developer follows: FR-013 (line 135, last sentence of the first paragraph, and the Check at line 139), FR-014 (line 141), section 7 (lines 417-425), S-05 (line 298), NFR-015 (line 219).

### Case (a): today's tree, swarm tests in both lanes, rows `keep`
- Line 135: "The check lands in the same change as one ledger row, action `keep` ..., for every node id that the big job and a swarm lane both collect today ...; baseline runs record ids but do not evaluate the check." Line 139 repeats it as a Check: "the change that lands the check carries one `keep` row ... and its first run passes; baseline runs carry the recording but report no check verdict".
- Walk-through of the clauses on the first push: (i) "a test file is in no lane or in two": the 15 swarm files sit in the big job and a swarm lane, and the parenthesis allows this "only when ledger rows account for the overlap at node level"; the `keep` rows do. (ii) "a node id runs in two per-push lanes without a ledger row": every such id has a `keep` row. (iii) "deselected id that the lane's own marker expression, listed in the lane table, does not account for": the swarm lanes deselect the other swarm ids by their marker expression, which the lane table lists, so no unledgered deselection; the big job deselects nothing. (iv) "ledger row names a destination lane that runs on the current event and that lane did not collect the id": the `keep` row's Destination cell (line 424) is "the lanes that both run it", both collected it. GREEN.
- Still catches later defects: a new test in two lanes without a row fails (ii); a new `--deselect` without a row fails (iii, FR-014 Check line 142); a file added to no lane fails (i); a withheld report fails (dry run, line 139). A deleted test function in a later ordinary pull request is not caught, but FR-014 (line 141) says so openly and names D14 (line 493).

### Case (b): after S-05 moved those ids (rows `move`)
- Line 135 and line 418: after S-05 removes the ids from the big job "their rows then being `move`"; line 418 says the `keep` end condition is exactly "S-05 removing the id from the big job, which turns the row into `move`".
- The removal must be by explicit id or path deselection, because FR-009 (line 123) forbids a global `imm`/`inv` marker exclusion. Each such deselected id needs a row (line 135, FR-014): the `move` rows supply it. The destination lane (a swarm lane, runs on the current event) collected the id, so the destination clause does not fire. No node id is now in two per-push lanes. GREEN, and a later accidental re-addition to the big job is caught by (ii) only if the row is not reused (see M-O3).

### Case (c): S-05 rejected after its trial
- Line 298: "If S-05 is rejected after its trial, the overlapping node ids keep their `keep` ledger rows (section 7, FR-013)." Rows stay `keep`, the check stays green, and the `keep` rows keep documenting the accepted overlap. GREEN. Line 225 (a strategy may be rejected after a trial) is consistent.

### Does the ledger table stay consistent for `keep`?
Partly. Done: five actions named (line 418), the Action cell lists `keep` (line 423), the Destination cell defines it for keep (line 424), a new row "Keep reason and end" exists (line 425), and line 418 says Protection lost, Why ROI is too low and Revert path "do not apply to `keep` and read 'not applicable (keep)'". Not done: Time saved (line 426, "never an estimate alone"), Still covered by (line 429), Strategy (line 430, "S-01 to S-10") and Trigger conditions affected (line 432) are not said to apply or not apply (finding M-O1), and the approver of a `keep` row is not placed in the approval split (M-O2). A developer can still write "0 / not applicable" without changing anything built, so this stays MINOR.

Conclusion: N1 resolved; no BLOCKING.

---

## 2. Consistency of the action count and names

Grep of "four", "five", "drop, merge", "keep" over `merged-output.md`:
- Line 417 (provenance comment): "four actions ... review fix N1 (fifth action `keep`)": history inside a comment, acceptable.
- Line 418: "Ledger actions are five: drop, merge, move, reduce and keep", each defined. OK.
- Line 423 (table Action cell): "drop, merge, move, reduce, keep". OK.
- Other "four" hits are unrelated: line 123 (four `tests/pr_submit/` files), 204 ("none of the four needed jobs"), 236, 272, 275 (four speed cases or runs), 87 ("Three small, named components"). No text says four ledger actions.
- Lines naming loss actions only: G2 (line 26, "dropped, merged, moved or reduced"), FR-005 (line 111, "dropped, merged, moved, newly skipped or newly deselected"), section 7 intro (line 414, "dropped, merged or moved") and the REQ-1420003 row. These are correct as written because `keep` removes nothing; they are not defects. FR-014 (line 141) names no action list. FR-013 (lines 135, 139) and S-05 (line 298) name `keep` and `move` consistently.
- No place still says four actions or omits `keep` where an action list is given. The merge-log history entry (line 346) is history.

---

## 3. M-N1, M-N2, M-N3

| Id | Status | Where |
|---|---|---|
| M-N1 | applied | Line 135: "the per-push comparison checks the ledger rows against the approved assignment (the lane table's list for that lane) only"; line 139 dry run: "one ledger row for a later-trigger lane that differs from the approved assignment (the lane table's list for that lane)". |
| M-N2 | applied | Line 135: "when a deselected id that the lane's own marker expression, listed in the lane table, does not account for has no ledger row"; line 139: "one unledgered explicit `--deselect`"; and the orchestrator's change at line 141 (FR-014): "any deselected id that the lane's own marker expression (listed in the lane table) does not account for, or unassigned file, without a matching row fails the check". The FR-013 and FR-014 wording is now the same rule, and the FR-014 Check (line 142, "adding one `--deselect` with no ledger row fails; the same with a row passes") agrees with both. |
| M-N3 | applied | (a) Line 136: part (3) runs in "Test Summary", or in a "Test on Python 3.10" gate job that also needs the swarm lanes. (b) Line 138: "The transfer (upload and download of the records) and the checkout the reading job needs are measured too and charged to their actual jobs and to W"; line 139 Check: "the transfer and checkout times are recorded per job and included in W". |

---

## 4. New problems introduced by fix cycle 2 (all MINOR)

### M-O1. MINOR: the other ledger fields are not said to apply or not apply to `keep`
Line 418 names three fields as not applicable. Time saved (line 426, "measured worker-seconds from the baseline timers ... each with run links; never an estimate alone"), Still covered by (429), Strategy (430) and Trigger conditions affected (432) are silent. A `keep` row saves no time and lands in the same change as the check, which may precede the timers. Suggested fix: extend line 418 to "Time saved, Trigger conditions affected and Revert path read 'not applicable (keep)'; Strategy is S-05 or 'none'; Still covered by names the other lane".

### M-O2. MINOR: nobody is named as the approver of a `keep` row
Line 418 requires "the approver", but the approval split (D4, line 442) covers moves, reductions and drops, and line 440 names the owner only for coverage reduction, deletion, weakened sampling and later cadence. A `keep` reduces nothing. Add one clause to line 442, for example "a `keep` row is approved by the reviewer of the change that lands it".

### M-O3. MINOR: staleness of rows is only implied
- A `keep` row names two lanes as its Destination, so the destination clause (line 135) implicitly fails it when a named lane stops collecting the id; and after S-05 a developer must convert `keep` to `move` in the S-05 change, which S-05 itself does not say (line 298 covers only the rejected case; NFR-015, line 219, does not place the check or the row conversion).
- A `move` row whose source lane still collects the id is not stated to fail; read literally, any row satisfies "a node id runs in two per-push lanes without a ledger row".
Suggested fix: one sentence in FR-013: "a `keep` row fails when a lane it names did not collect the id, and a `move` row fails when the source lane still collects the id", plus "S-05's change converts its `keep` rows to `move`" in S-05.

### M-O4. MINOR: the gate job that needs the swarm lanes changes what "Test on Python 3.10" means
Line 136 now lets the gate job named "Test on Python 3.10" also need the swarm lanes. FR-019 (line 159) and D8 (line 487) describe that gate as aggregating the shards only, and NFR-010 (line 204) lists the needs of "Test Summary" but leaves the gate's needs open. A swarm-lane failure would then turn the required "Test on Python 3.10" red, which it does not do today. Say so in FR-019, or choose "Test Summary" as the default placement.

### M-O5. MINOR: one `keep` row per node id can be a large number of rows
FR-013 asks for a row "for every node id" the lanes share today, and FR-014 allows "one row per node id or file"; the overlap is 15 whole files. Line 414 already permits a range "only if its full item list is attached". A file-level `keep` row with the attached id list should be allowed explicitly so a developer does not hand-write hundreds of rows. Not blocking because line 414 and FR-014 already allow it.

None of these is BLOCKING: in each case a developer can build a check that is green on the first push and still catches a lost or duplicated test, and no requirement is unsatisfiable.

---

## 5. Hard constraints, quick re-check

- Both readings open: pass. D1 (line 480) asks the owner; the section 2 proposal (line 70) is marked "Until the owner rules, this is a proposal, not an acceptance rule"; NFR-014 (line 216) leaves W as an acceptance target to D1; line 517 forbids turning an unanswered decision into a rule; FR-013, FR-018, FR-023 and NFR-010 give both readings' placements. The fix-cycle-2 text (lines 135-139, 418) does not mention or decide the reading.
- Exactly 10 strategies: pass. Ten `### S-` headings, S-01 to S-10 (count by search: 10); lines 224 and 230 ("exactly ten ... never gains an eleventh"); FR-003 (line 105) "exactly 10".
- REQ-1420001 to REQ-1420004: pass, one row each at lines 526-529 (one match each by search), with the maintainability line (532) covering the rest.
- Check line on every requirement: pass. 23 FR bullets plus 15 NFR bullets = 38; 38 two-space-indented `Check:` lines (by count).
- Placeholders: none found (TODO, TBD, FIXME, `{{`, `<placeholder` all zero).
- Debate codes outside provenance comments and the Assumptions subsection: none. The only non-comment line with a code (line 514) holds its INV-012 and round3-A.md references inside an HTML comment and sits in the Assumptions and debate accounting subsection.

---

## What was checked

The whole merged document (lines 1-540); `plan-review-2.md` (section 3 findings N1, M-N1, M-N2, M-N3); the fix-cycle-2 section and re-run validation of `merge-log.md` (lines 342-359) against the document; `.github/workflows/test.yml` for the big job, the swarm lanes, the summary job and every `pytest` call; `pyproject.toml` `testpaths` and `python_files`; the `tests/swarm/` marker lines (7 imm files, 8 inv files, none with both); the three concrete cases (a), (b), (c) against FR-013, FR-014, section 7, S-05 and NFR-015; every occurrence of "four", "five", "drop, merge" and "keep"; counts of FR and NFR bullets and Check lines; strategy headings; REQ mapping; placeholders; debate codes outside comments.

Not checked: the pytest version CI resolves, how in-process recording behaves under xdist workers (raised in earlier reviews, not re-opened), the live ruleset, hosted-run timings (all marked UNVERIFIED in the document).
