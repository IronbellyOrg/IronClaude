# Review 3 (last) of the planning skill design after fix cycles 1 and 2 (revisions 3f and 3g)

Verdict: FAIL (1 blocking)

In short:

- **H-7 is fixed.**
  - Section 7.1, the `message.md` row, `test_never_overwrite.py`, Q22, decision 12, the count sentence and I-1 and I-3 now cover a story brought in by an `include` ruling as well as a carried-over one.
  - They agree with each other.
  - REQ 5.4 and the `carryover` verb are unchanged.
- **The board-write rules hold.** Nothing found on: no `Approved` while a value the watcher needs differs; no write over a set value outside `move` and the ruled `assignee-remove`; re-read rows with `requires`, the order, the one-second gap and `Approved` last; a ruled `assignee-remove` reaching `Approved`; the publish call with `--base`.
- **One new blocking finding, H-8 (review loop, revision 3f).**
  - The rule that a Safety or Missing finding can never be accepted at the cap reads the engine row's `category` field.
  - The engine sets that field from the first finding of the row and never updates it (`ledger.py` line 221).
  - So a `safety` finding that joins a Decision row can be accepted, and `apply` then writes. A trial on the real engine code reproduced it.
- **This is the third and last review.** By the house cap H-8 goes to the user, with its minimal fix text below.

Reviewer: independent reviewer (rf-qa), third and last review at the house cap. Date: 2026-12-12. Subject: `BS/design-spec.md` (1,252 lines). Design only; no other file edited.

## What I checked

Scope: `design-spec.md` as it stands after fix cycle 2 (1,252 lines), against `review-r3h/review-r3h-2.md`, `review-r3h/fix-brief-2.md`, `review-r3h/fix-log-2.md`, `review-r3h/fix-log-1.md` (its "Not applied" list is accepted follow-up and not re-reported) and `review-r3g/revise-brief-3g.md` (Clay's ruling). Design only: this report is the only file written in the brainstorm folder; nothing was written to GitHub or ClickUp. One engine trial ran under a private `/tmp` folder that was removed afterwards (below).

**Design check script.** `cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` printed PASS on every row and ended `Result: PASS` (exit 0). Rows: sections 1 to 19 in order; waves REQ 15 = design 15; 33 verbs, missing []; templates REQ 25, added `fixmap.md` and `owner.md`, removed `epic.md`, expected 26, missing []; gates 14 = 14; codes REQ 35 + 2 = 37, only expected [], only design []; unknown codes []; 48 config fields, missing []; HND max 17 = 17; added data files missing []; `added-by-design.json` names missing []; every `[REQ n.n]` pointer a heading; epic lines offending []; no em or en dash; no placeholder; Grounding line present. The script checks names and counts only, so it cannot see H-8.

**Diffs read in full.**

- `diff review-r3h/design-spec-before-fix2.md design-spec.md`: 10 hunks (lines 3, 351, 558, 882, 924, 926, 999, 1127, 1129 to 1131, 1170 to 1171). Every hunk read; all belong to H-7 or the review-state line.
- `diff review-r3f/design-spec-before-r3f.md design-spec.md`: the hunk list (about 110 hunks) was used to pick the passages for the fresh read below.

**Design text read in full with a fresh Read:** lines 5 to 99 (sections 1 and 2, D1 to D27, DV1 to DV13, errata table), 151 to 181 (waves, the four waits), 286 to 318 (section 7: levels, selection, assignment, the leaving person), 319 to 363 (7.1 with "Values already set", its table and the four ruling kinds), 413 to 529 (section 8), 530 to 583 (section 9), 584 to 625 (section 10 with the review loop), 626 to 754 (section 11, 11.1 with the order table, the partial-failure table, conditions (a) to (g), `ready-check`, and 11.2), 773 to 818 (section 12), 858 to 935 (sections 14 and 15), 997 to 999 and 1121 to 1181 (section 17: count sentence, Q21, Q22, decisions 1 to 12 and the lines after them), 1182 to 1252 (sections 18 and 19).

**Real code read (fresh Read or grep), with what each settled:**

- Review engine, `src/superclaude/cli/review/`:
  - `ledger.py` lines 1 to 140 (docstring: prior lines are notes; `new_ledger` cap 3; `_decision`; `_brief_ids` counts open or regressed blocking rows), 140 to 404 (`merge_round`: round must be the next one, a round with no valid block is refused, a new row takes `"category": first["category"]` at line 221, a re-found row's `category` is never touched in lines 242 to 273, clearing at 289 to 293, prior notes at 294 to 307; `apply_revision` checks `--old` against the last round's sha at 343 to 349; `defer` 385 to 395 stores PASS once no brief id remains), 635 to 700 (`render_merged_report`: per member it prints the claim and anchor, never the category).
  - `ledger_cmd.py` whole file (exit 0, 10, 11 at line 13 and 109; `revise`, `defer`, `verdict` flags), `merge_cmd.py` whole file (`--ledger`, `--doc`, `--round`, `--report ID=PATH`, `--out`, `--cap` default 3; round 1 creates the ledger), `findings.py` lines 14 to 63 (six categories; MINOR cannot block), 140 to 320 (`_check_finding`, anchors 12 to 200 characters, `parse_block` and prior lines), `fingerprint`, `annotate`, `same_defect` and `cluster` (the category is not part of the fingerprint, and findings within 3 lines with empty or shared refs join one cluster in input order), `parse_fixmap`, `fixcheck.py` lines 1 to 12, `fixcheck_cmd.py` whole file, `__init__.py` (merge, ledger and fixcheck are registered).
- Watcher, `src/superclaude/cli/issue_watch/`: `predicates.py` 280 to 444; `cycle.py` 33 to 48 and 1510 to 1517; `github.py` 80 to 88, 329 to 334, 745 to 748, 1413 to 1418; `audit.py` `REASON_TABLE` (the nine skip words are rows of kind `skip`, lines 69 to 95).
- `/sc:issue`: `scripts/issue_prepare.py` 34 to 75 and 748 to 759; `refs/prepare.md` 54 to 74; `refs/claim.md` 44 to 47; `commands/issue.md` 44 to 71.
- `src/superclaude/commands/pr-submit.md` 26 to 52; `src/superclaude/hooks/scripts/estimate-agent-guard.sh` 242 to 269.
- `merged-requirements.md` 315 to 342 (REQ 5.4), 503 to 505 (`select` writes `plan/selection.tsv`), 724 and 730 (REQ 9.5, 9.5a).

**Engine trial (the real `ledger.py` and `findings.py` of this worktree, loaded by file path with `uv run --no-project python -I`, private `mktemp -d /tmp/ironclaude-batch.*` folder, removed by a trap).** Case 1: one round whose report lists an `other` blocking finding on a TSV row and then a `safety` blocking finding on the next row gave one row, `('L1', 'other', True, 'open', ['F1', 'F2'])`; `ledger defer` on L1 then gave `{'verdict': 'PASS', 'decision': 'PASS', 'brief_ids': []}` and L1 `deferred`. Case 2: an `other` row from round 1 re-filed in round 2 as `safety` on the same text stayed `('L1', 'other', True, 'open', [(1, 'F1'), (2, 'F9')])`. This is the evidence for H-8.

**Citations spot-checked with a fresh Read (all true):**

1. Line 325: `predicates.py` 435 to 442 (`ALLOWED_STATUSES`); `issue_prepare.py` 36 to 47 (the two Status lists).
2. Line 337: `cycle.py` 1514 to 1516 (`ready_level_none`); `commands/issue.md` line 52.
3. Line 323: `commands/issue.md` line 70 (`E-PREPARE-PIPELINE-CLASH`).
4. Lines 56 and 682: `issue_prepare.py` 36 to 54 and 72 to 74.
5. Line 678: `issue_prepare.py` 753 to 754 (Pipeline first, Status last).
6. Lines 56 and 682 to 696: `refs/prepare.md` 56 to 69 (the partial-failure rows, row by row), and line 710: `refs/prepare.md` line 73.
7. Line 701: `github.py` 331 to 333; `predicates.py` 371 to 375 and 395 to 396.
8. Line 706: `predicates.py` 301 to 313 (`assigned_other`).
9. Line 708: `predicates.py` 410 to 432 (`edited_after_approval`).
10. Line 712: `github.py` 747 and 1416 to 1417; `cycle.py` line 47.
11. Line 716: `github.py` 82 to 87 (`issue_field_values` read).
12. Lines 651 and 705: `refs/claim.md` line 46 (the blocker check).
13. Line 634: `cycle.py` lines 35 and 36.
14. Line 747: `predicates.py` 282 to 298.
15. Line 657: `pr-submit.md` line 51 (`--base` defaults to the default branch); line 180: line 28 (target repository is the checkout's origin; head-branch stop).
16. Lines 608, 611 and 613: `ledger.py` 1 to 4, 289 to 307, 391 to 395; line 611: `ledger_cmd.py` exit codes.
17. Line 483: `fixcheck.py` lines 4 to 11.
18. Line 505: `estimate-agent-guard.sh` 244 to 267.
19. Line 885: the nine skip words are `skip` rows of `audit.py` `REASON_TABLE`.
20. Lines 351, 1129 and 1171: `merged-requirements.md` lines 327 to 329; `plan/selection.tsv` at line 504.

**The points of extra weight, traced one by one:**

- **No `Approved` while a value the watcher needs differs.** Traced for the assignee, Pipeline (`None` included), Status, trigger label, board item and an already-approved issue, in four states (not set; already at the planned value, a re-read row; set to another value, a blocking `left-alone` row; changed after planning, `drift`). Each differing watcher value gives no `approved` row (line 351, line 651 last sentence, condition (a) line 700, (g) line 706), and `set_approved()` re-checks (a) to (g) (line 743). The Iteration is the only non-blocking left-alone piece, and the watcher does not read it. No defect found on the board side.
- **Nothing written over a set value outside `move` and `assignee-remove`.** Every write row's plan-time value is "not set" (`Backlog` counts as not set for the Status, per Clay's ruling "Status: only if empty or Backlog (as now)", `revise-brief-3g.md` line 12), or "nobody assigned after the ruled removals" for the owner's add (line 651). Any other value at `apply` is `drift`. A re-read row has `observed before` equal to `desired`, so it can only be `already-correct` or `drift`. The only other exceptions named are the two ruled ones (lines 23, 651, 661). No defect found.
- **Re-read rows with `requires`, the order, the one-second gap and `Approved` last.** Every `requires` target is a row of the plan (line 669). A `drift` re-read row is not in the accepted set (line 651), so its dependants are `failed` and `approved` is not written. Condition (b) reads the label's event fresh against GitHub's `Date` header whether this run wrote the label or found it (line 701). Row 8 requires every other row (line 680). No defect found.
- **A ruled `assignee-remove` leading to `Approved`.** `[X]`: the removal writes, the add reads its plan-time "nobody assigned" and writes, then (g) holds. `[owner, X]`: the removal, then the assignee's re-read row reads exactly the owner (row 3's Requires cell, line 675). `[X, Y]` with a ruling on X only: Y stays a blocking `left-alone` row. A dropped or restricted removal holds the add back through `requires`. No defect found.
- **The review loop against the engine.** Matches the engine on: prior lines as notes; clearing; the stored PASS after `defer` recorded "accepted at the cap"; exit codes; merge and revise flags; `--old` sha check; cap 3; refusal of a round with no valid block. One defect: the category gate reads the engine row's `category`, which keeps the first member's category, so a `safety` or `missing-requirement` finding can sit in an `other` row (H-8).
- **The publish call with `--base`.** D26 (line 58), the publication wait (line 180), the published handoff (line 657), `publish-brief.md` (line 561), G14 (line 603), the protocol test (line 863) and I-3 (line 926) all carry `--base <the handoff repository's pr_role branch>`, and `pr-submit.md` has the flag (line 51). No defect found.

## Status of H-7

**Fixed.** Every place that states the escalation now covers a story brought in by an `include` ruling, the places agree with each other, and the selection rules and the `carryover` verb are unchanged.

- **Section 7.1, line 351 (the rule).** "a story brought in by an approver's `include` ruling (reason `owner-added`, select rule 3, which comes before rule 4) still holds whatever other iteration it was on, so each is listed as left alone with `blocks Approved: no` ... a selected story whose Iteration is left alone (one in as `carried-over`, or one in as `owner-added` whose board value is another iteration) is also named in the result block's `escalations` with its one next step, "move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`", and the owner's message repeats it". The next step's text is unchanged.
- **The two kinds cover every case.** By REQ 5.4 (`merged-requirements.md` lines 325 to 342) an in row has one of five reasons: `owner-added` (rule 3), `carried-over` (rule 5), or `ready`, `after-dependency`, `answered-in-work` (rule 14). A rule 14 row cannot hold another iteration, because rule 4 (any other iteration but the ending one) and rule 5 (the ending one) fire first. So the only selected stories whose Iteration can be left alone are the two kinds the fix names, including an `owner-added` story on the ending iteration (rule 3 wins over rule 5), which "another iteration" covers.
- **Section 9, line 558 (`message.md`).** "for each of the owner's stories whose Iteration is left alone it holds the line ...". By the point above this set equals the escalation's set, so the message and the escalation agree.
- **Section 14, line 882 (`test_never_overwrite.py`).** The carried-over case stays, and "an `owner-added` story whose board Iteration is an older iteration yields the same escalation and message line, beside the carried-over case" is added.
- **Section 17.** Q22 (lines 1127 to 1131) is retitled "selected in once", names the `owner-added` case and cites `review-r3h-2.md` H-7 and REQ line 327 (which I re-read: rule 3 is "owner ruling `include` | in `owner-added`"). The Overview's "as designed now" names both kinds. The durable option reads `plan/selection.tsv` in rows, `carried-over` or `owner-added`. That is REQ's real file name: the `select` row at `merged-requirements.md` line 504 writes `plan/selection.tsv`. Decision 12 (lines 1170 to 1172) matches, and its No line is unchanged. The count sentence (line 999) adds "widened by the second review ... H-7". The decisions intro (line 1135, "12 was added by the first fix cycle") stays true, and so does the ClickUp sentence (line 1174).
- **Section 15.** I-1 (line 924) reads "the left-alone Iteration escalation", and I-3 (line 926) reads "the owners' left-alone Iteration line in `message.md`".
- **Nothing else changed.**
  - The diff has no hunk in the selection paragraph (line 294), the factor table's carry-over row (line 307), the `carryover` verb (line 433), `test_pull_and_refresh.py` (line 874) or the waves table (line 158).
  - A grep of `carryover|carried-over|carry-over|owner-added` lists only those lines plus the H-7 lines, D25, DV12, the DV12 errata row (lines 57, 76, 94) and the risk row (line 1243).
  - The REQ 5.4 rules and the `carryover` verb are not changed. The rule 4 change exists only as the owner's option in Q22 and decision 12, as before.
- **No contradiction found.** Line 344 ("Iteration | it is set to another Iteration | no") still holds for both kinds. The escalation makes the outcome `partial` through `escalations` (line 804), the same as the carried-over case before.

Two small wording points in the H-7 text are recorded below as one Medium finding and one Note. Neither changes the escalation, the message or the test.

## Blocking findings

### H-8. The category gate reads the engine row's `category`, which keeps the first finding's category, so a Safety or Missing finding that joins a Decision row can be accepted at the cap and `apply` then writes

**Grade: Safety, and Decision.**

- **Safety.** Following the text lets the session run `ledger defer` on a finding the reviewer graded `safety`, `data-loss` or `missing-requirement`. `brief`, `ruling approve`, `apply` and `publish-prep` then do not refuse, so the board write goes ahead with an open Safety or Missing finding. That breaks the review gate's rule that keeps the release write shut while such a finding is open.
- **Decision.** D16's rule ("only Decision-graded findings ... can be accepted at the cap") is not achieved by the mechanism the text specifies. The acceptance checks in `test_rulings.py` and `test_review_loop.py` would pass with the defect in place.

This passage was changed by revision 3f (the loop moved onto the engine), and earlier reviews did not report this; it is not in `fix-log-1.md`'s "Not applied" list.

**Quotes (fresh Read):**

- Line 48 (D16): "only Decision-graded findings (engine category `other`) can be accepted at the cap, by the approver's `accept-findings`".
- Line 609: "Safety is `safety` or `data-loss`, Missing is `missing-requirement`, Decision is `other`; a finding of the first three categories is always blocking".
- Line 455 (`ruling approve`): "refuses an `accept-findings` that names a ledger row, `<target>:<ledger id>`, whose category in that target's ledger is not `other` (section 10)".
- Line 615: "The engine does not refuse a defer by category, so `ruling approve` refuses an `accept-findings` that names a row of any other category in its target's ledger (`E-ITER-APPROVAL-REFUSED`), and only for the rows it accepted does the session run `superclaude review ledger defer`".
- Line 616: "A ledger row of category `missing-requirement`, `safety` or `data-loss` that is not `resolved` ... makes `brief`, `ruling approve`, `apply` and `publish-prep` refuse".
- Line 872 (`test_rulings.py`) and line 890 (`test_review_loop.py`): "an `accept-findings` naming a `safety`, `data-loss` or `missing-requirement` row is refused before any `ledger defer`". This tests the row's field only.

**The engine as it is (fresh Read and the trial in "What I checked"):**

- `ledger.py` line 221: a new row takes `"category": first["category"]`, the first member of its cluster.
- Lines 242 to 273: a re-found row gets new members, `blocking`, severity, anchor and status, but its `category` is never touched.
- The members store only `round`, `reviewer_id`, `fid` and `blocking` (lines 202 to 210).
- `findings.py` `same_defect` and `cluster`: the category is not part of the fingerprint. Two findings anchored within 3 lines of each other with empty or shared refs join one cluster, in the order the report lists them.
- `render_merged_report` (lines 659 to 697) prints each member's claim and anchor but no category.

So two ordinary cases put a Safety finding inside a row whose category is `other`:

1. **One round.** The reviewer lists a Decision finding on one `apply-plan.tsv` row, then a `safety` finding on the next row. Adjacent TSV rows are within 3 lines, and reviewers rarely give refs.
2. **A later round.** Under the H-4 rule a reviewer re-files a still-open `other` row "anchored on its current text" and now grades it `safety`.

The trial reproduced both:

- Case 1 gave `('L1', 'other', True, 'open', ['F1', 'F2'])`.
- `ledger defer` on L1 then gave `{'verdict': 'PASS', 'decision': 'PASS', 'brief_ids': []}`.
- Case 2 stayed `('L1', 'other', ...)` after the `safety` re-filing.

**What goes wrong.**

1. The row is blocking, so the loop runs to the cap.
2. The cap brief lists it as a Decision row (category `other`, line 178), and the merged report shows no category.
3. The approver names it in `accept-findings`.
4. `ruling approve`'s check (lines 455 and 615) sees `other` and lets it through.
5. The session runs `ledger defer`, and the engine stores PASS.
6. "What blocks later steps" (line 616) finds no row of a Safety or Missing category, so `apply --approved` writes to the board and `publish-prep` publishes, with a Safety-graded finding open.

The same happens at a wave 4 cap, whose Decision rows "go forward" to wave 10 (REQ 9.5). `check qa` (line 610) checks each finding's category before the merge, but nothing carries that grade into the row.

**Minimal fix text.**

- **Section 10.** After "Grades and categories" (line 609), add: "**A row is graded by its strictest member.** The engine keeps a ledger row's `category` from the first finding that opened it and never changes it when another finding joins the row, in the same round or a later one (`ledger.py` line 221; lines 242 to 273). So wherever this design reads a row's category, the driver reads every member's category instead: the row's `members` give each round and finding id, and the round's `reviewers[].report` gives the report holding that finding. A row with any `safety`, `data-loss` or `missing-requirement` member counts as that category for `ruling approve`'s `accept-findings` check, for "What blocks later steps" and in the cap brief, whatever its `category` field says."
- **Lines 455, 615 and 616.** Replace "whose category in that target's ledger" and "a row of any other category" and "A ledger row of category" with "a row whose strictest member's category (section 10)" in each place.
- **Lines 872 and 890 (tests).** Add, beside the existing cases: "a row whose first member is `other` and whose other member (in the same round, or re-filed in a later round on the same text) is `safety` is refused by `accept-findings` before any `ledger defer` and makes `brief` and `apply` refuse, beside a row whose members are all `other`".

## Medium findings (follow-up candidates)

Not blocking: no named decision, acceptance check or safety boundary rests on these as the design stands. M-1, M-3, M-4 and M-5 of review 1 stay recorded follow-up candidates and are not repeated.

- **M-7. The durable option of Q22 and decision 12 changes rule 5 as well as rule 4, but says only rule 4.** It covers only earlier iterations.
  - **Where.** Line 1130: "select rule 4 leaves those to rule 5, so they stay in as `carried-over`". Line 1171: "select rule 4 leaves them to rule 5 (rule 4 of [REQ 5.4] changes)".
  - **Rule 5.** Rule 5 takes only "board value is the ending iteration and the issue is open" (`merged-requirements.md` line 329). With only rule 4 changed, such a story falls through to rules 6 to 14. It comes in as `ready`, `after-dependency` or `answered-in-work`, or goes out by rules 7 to 13. It loses the `carried-over` reason and with it the status note and route line (line 307).
  - **Later iterations.** The option reads only issues "whose board Iteration is earlier than the ending one". An `owner-added` story on a later iteration, which line 351 also escalates, is not covered.
  - **Why it is not blocking.** It is the owner's option, not built, and the intended outcome ("stay in as `carried-over`") is stated. The text predates fix cycle 2 (fix cycle 1 wrote it), and fix cycle 2 kept it.
  - **One-line fix.** "rules 4 and 5 of [REQ 5.4] change: rule 4 no longer matches those issues and rule 5 also takes them in as `carried-over`", and "whose board Iteration is not the ending or the planned one" for "earlier than the ending one".

## Notes

- **N-7. Line 351 overstates one clause.** "a story brought in by an approver's `include` ruling ... still holds whatever other iteration it was on" reads as if every `owner-added` story holds another iteration. One whose Iteration is empty gets it written; one already on the planned iteration gets a re-read row. The escalation clause in the next sentence is correctly limited ("one in as `owner-added` whose board value is another iteration"), and so is the test (line 882), so no value changes. Fix: "a story brought in by an approver's `include` ruling from another iteration".
- **Checked and found to fail closed, so not reported as findings:**
  - `check qa`'s test "a finding whose `anchor` or `anchor2` lies in that row's text in the candidate" has no text to test when `ledger revise` mapped a row's span to nothing (`ledger.py` lines 378 to 381; `map_span`). `check qa` then refuses the round, the worker is replaced, then `E-ITER-WORKER-STALLED`. That stops the loop and never passes a gate. It is a sibling of M-4 and M-5.
  - A `safety` row re-found by a non-blocking finding becomes non-blocking in the engine (`ledger.py` lines 248 to 253), so its stored verdict can turn PASS. It keeps its `safety` category, though, and stays not `resolved`, so line 616 still makes `brief`, `ruling approve`, `apply` and `publish-prep` refuse. Only the H-8 case, where the row's category is `other`, gets through.

## Confidence

- **Confidence:** Verified: 12/12 | Unverifiable: 0 | Unchecked: 0 | Confidence: 100.0%.
- **The 12 items:**
  1. the check script;
  2. the fix cycle 2 diff, every hunk;
  3. the 7.1 escalation;
  4. the `message.md` row;
  5. the `test_never_overwrite.py` case;
  6. Q22, decision 12 and the count sentences;
  7. I-1 and I-3;
  8. REQ 5.4 and `carryover` unchanged;
  9. the fresh read of sections 7.1, 8 to 12, 14, 15, 17 and 18, with the order table, conditions (a) to (g), `ready-check` and the partial-failure table;
  10. the six points of extra weight;
  11. the engine's real behaviour (code read plus the trial);
  12. 20 citation groups.
- **Tool engagement:** Read: 41 | Grep: 7 | Glob: 0 | Bash: 14. No web research (`tavily_search: 0 | tavily_extract: 0 | web_search_fallback: 0 | web_fetch_fallback: 0`).
- **Limits:** not re-read this round were sections 3, 4, 6, 7.2, 7.3, 13 and 16, which 3f, 3g and the two fix cycles did not change in substance; sections 7.2 and 7.3 come only from revision 3. `release-pieces.md` was not re-read; review 2 read its row 2.
