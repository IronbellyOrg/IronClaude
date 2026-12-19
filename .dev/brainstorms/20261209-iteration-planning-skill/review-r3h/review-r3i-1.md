# Review r3i-1: the H-8 fix to the review-loop passages of design-spec.md

**Topic:** planning skill design, review loop after the H-8 fix (a ledger row graded by its strictest member)
**Date:** 2026-12-11
**Phase:** fix-cycle (one extra review past the house cap, allowed by Clay)
**Reviewer:** independent; did not write the work and has not seen an earlier review of this fix

Verdict: PASS

In short:

- **H-8 is fixed.**
  - The new rule (section 10, line 610) makes the driver grade a ledger row by its strictest member: every member's category is read from that member's own report.
  - `ruling approve` (line 455), "Accepting at the cap" (line 616), "What blocks later steps" (line 617), the cap brief (line 178), D16, DV10, I-1, section 18 and the two test files now all use that rule, and they agree with each other.
- **The mechanism works on the real engine.**
  - A trial reproduced both H-8 cases: a `safety` finding joining an `other` row in the same round, and an `other` row re-filed as `safety` after `ledger revise`. In both, the row's `category` field stayed `other`.
  - Reading each member's category from its round's report gave `safety` in both, so `accept-findings` refuses.
- **No other blocking defect.** Every other path by which a Safety, Data loss or Missing finding could be accepted or lose its blocking effect either holds or fails closed (the run stops, nothing is written). Six non-blocking observations are recorded as notes N-8 to N-13.

## What I checked

Scope: `design-spec.md` as it stands after fix cycle 3 (1,253 lines), against `review-r3h/review-r3h-3.md` (H-8), `review-r3h/h8-fix-text-prepared.md`, `review-r3h/fix-log-3.md` and the earlier recorded follow-ups (`review-r3h/fix-log-1.md` "Not applied": M-1, M-3, M-4, M-5, N-3, N-6; `review-r3h-3.md` M-7, N-7), which are not re-reported. Design only: this report is the only file written in the brainstorm folder; nothing was written to GitHub or ClickUp; the trial ran under `/tmp/r3i` and wrote nothing in the repository (`git status --short` before and after shows only the two untracked brainstorm folders).

**Design check script.** `cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` printed PASS on all 16 rows and ended `Result: PASS` (exit 0): sections 1 to 19 in order; waves REQ 15 = design 15; 33 verbs, missing []; templates REQ 25, added `fixmap.md` and `owner.md`, removed `epic.md`, expected 26, missing []; gates 14 = 14; codes REQ 35 + 2 = 37, only expected [], only design []; unknown codes []; 48 config fields, missing []; HND max 17 = 17; added data files missing []; `added-by-design.json` names missing []; every `[REQ n.n]` pointer a heading; epic lines offending []; no em or en dash; no placeholder; Grounding line present. The script checks names and counts only, so it cannot judge the strictest-member rule.

**Engine trial** (the real `superclaude review merge`, `ledger revise`, `ledger verdict` and `ledger defer` of this worktree, run with `uv run superclaude ...` from the worktree; inputs and ledgers under `/tmp/r3i`; the strictest-member reader `/tmp/r3i/strictest.py` is a standard-library script that reads the ledger and the reports only):

- **Case 1, one round.** One report lists an `other` blocking finding (F1) on `apply-plan.tsv` row a2 and then a `safety` blocking finding (F2) on row a3, the next line, no refs. `review merge` (exit 0) made one row: `L1 other True open [(1, 'qa', 'F1'), (1, 'qa', 'F2')]`; the round's `reviewers` entry holds `report: /tmp/r3i/case1/plan-r1.md`. The strictest-member reader gave `"members": [[1, "F1", "other"], [1, "F2", "safety"]], "strictest": "safety"`: the gate by the row's field would accept, the gate by the strictest member refuses. `ledger defer` on a copy of that ledger printed `{"brief_ids": [], "decision": "PASS", "round": 1, "verdict": "PASS"}` (exit 0), which is what the fix must stop.
- **Case 2, a later round, through `ledger revise`.** Round 1 filed F1 `other` on row a2 (`L1 other True open [9, 10] [(1, 'F1')]`). A fix changed row a2 and the fix map named L1 `applied`; `ledger revise` moved L1 to `resolved_check` and left its members unchanged (`[(1, 'F1')]`). Round 2 re-filed the row on its current text as F1 `safety` (the same finding id as round 1) with `prior L1 open`; `review merge` reported L1 `refound` and `regressed`, and the row became `L1 other True regressed [9, 10] [(1, 'F1'), (2, 'F1')]`. The category field stayed `other`; the reader, keying each member by round and finding id, gave `[[1, "F1", "other"], [2, "F1", "safety"]], "strictest": "safety"`, so the gate refuses. The merged report `plan-r2-merged.md` holds no category at all (grep for `safety|categor` found nothing).
- **Case 4, a Safety row re-found by a non-blocking finding.** Round 1 filed F1 `safety` on row a2; round 2 re-filed the same text as F1 `other`, MINOR, `blocking: false`. The row became `L1 safety False open [(1, 'F1', True), (2, 'F1', False)]`, the last round stored `PASS PASS []`, and `ledger verdict` exited 0. The strictest member is `safety` and the row is not `resolved`, so "What blocks later steps" still makes `brief`, `ruling approve`, `apply` and `publish-prep` refuse: it fails closed (see Notes).

There is no case 3: a planned case with a missing report was dropped, because the reader's behaviour there would show only how the trial script was written, not what the design says (see Notes, N-9).

**The fix-3 diff, read in full.** `git diff --no-index --word-diff` of `review-r3h/design-spec-before-fix3.md` against `design-spec.md` has 11 hunks: lines 3 (review state), 48 (D16), 74 (DV10), 178 (the review cap wait), 455 (`ruling approve`), 610 (the new bullet), 616 and 617 ("Accepting at the cap", "What blocks later steps"), 873 (`test_rulings.py`), 891 (`test_review_loop.py`), 925 (I-1) and 1221 (section 18, third engine fact). Every hunk belongs to H-8 or to the review-state line, and they match `fix-log-3.md` edits 1 to 8 and its propagation list. Nothing else changed.

**Design text read with a fresh Read:** lines 1 to 100 (review state, D1 to D27, DV1 to DV13, the errata table), 148 to 187 (waves table, the four waits), 413 to 532 (section 8: verbs, `check qa`, `prepare qa`, `ruling approve`, the guard), 533 to 583 (section 9: `qa-report.md`, `prompt-qa.md`, `fixmap.md`), 584 to 627 (section 10 whole), 773 to 820 (section 12), 858 to 937 (sections 14 and 15), 1183 to 1253 (sections 18 and 19). Greps over the whole design for `categor`, `strictest`, `accept-findings`, `What blocks`, `deferred`, `accepted at the cap`, `ledger defer`, `E-ITER-REVIEW-CAP`, `E-ITER-APPROVAL-REFUSED`, `resolved_check`, `missing-requirement`, `data-loss`, `Decision row`, `Decision-graded`, `category .other.`, `Missing or Safety`, `new ledger`, `current loop`, `capped`, `open findings`. Each hit outside section 10 was judged: lines 54, 55 and 286 use "category" for a theme or for D23's four finding categories; lines 323, 635, 713 and 884 use "deferred" for the trigger-label cap; line 633 (the approval brief lists "open findings at the cap") needs no category, since `brief` refuses while any Safety or Missing row is open; line 782 (`E-ITER-REVIEW-CAP` at waves 10 to 12 "while a Missing or Safety ledger row is not `resolved`") is covered by line 610's "wherever this design reads a row's category"; line 963 (gap M19) and line 1216 (trial case 9) state no row rule.

**Requirements read:** `merged-requirements.md` lines 712 (REQ 9.3), 722 to 730 (REQ 9.5 and 9.5a, including the wave 4 and wave R "continue" answer: open Decision ids go forward to wave 10, an open Missing or Safety id makes `brief` refuse). Also `review-r3f/revise-brief-3f.md` lines 10 to 14 (Clay's brief: "a new input hash starts a new ledger") and `review-r3f/revise-log.md` lines 62 to 68 (one ledger per loop).

**Engine code read with a fresh Read** (`src/superclaude/cli/review/`, unmodified in this worktree, last commit `401f789cb`):

- `ledger.py` lines 1 to 420: `merge_round` (lines 133 to 333): the round's `reviewers` entry stores `report` exactly as passed on the command line (lines 171 to 179); a member record holds `round`, `reviewer_id`, `fid` and `blocking` only (lines 202 to 210); a new row takes `"category": first["category"]` (line 221); a re-found row extends `members`, recomputes `blocking` from the current round, `severity_max` and `confidence`, re-anchors, turns `resolved_check` or `resolved` into `regressed`, and never touches `category` (lines 242 to 273); clearing (289 to 293); prior notes (294 to 307). `apply_revision` (336 to 382) changes only `status`, `history`, `span` and `span2`, so the member list survives a revision. `defer` (385 to 395) sets the stored verdict PASS once no brief id remains, whatever the category. Lines 635 to 704: `render_merged_report` prints no category in the ledger table (656 to 664), the blocking part or the other findings.
- `ledger_cmd.py` whole file (exit codes at line 13 and line 109; `revise`, `defer`, `verdict`); `merge_cmd.py` whole file (`--report ID=PATH` stored as `report_path` at line 95; round 1 creates the ledger; `--cap` default 3); `findings.py` whole file (`_check_finding` 217 to 248, `parse_block` 251 to 323, `same_defect` 497 to 509 with no category in the test, `cluster` 512 to 537 in input order, `map_span` and `hunks_touch`).

So the strictest-member lookup is implementable against the engine as it is: for each member, `rounds[round].reviewers[reviewer_id].report` names the report, and that report's `findings-v1` block holds the finding with id `fid` and its `category`. Finding ids repeat across rounds (case 2 has F1 in rounds 1 and 2), so the key must be the round and the finding id together, which is what line 610 says.

**Citations spot-checked with a fresh Read (all true):**

1. Line 610: `ledger.py` line 221 (`"category": first["category"]`).
2. Line 610: `ledger.py` lines 242 to 273 (re-found path, no `category` write).
3. Line 1221: `ledger.py` lines 656 to 664 (ledger table columns lid, status, blocking, confidence, severity, refs, reviewers; no category).
4. Lines 608 and 1221: `ledger.py` lines 1 to 4 (prior lines are notes) and 294 to 307 (`prior_note`).
5. Lines 614 and 1221: `ledger.py` lines 289 to 293 (clearing of `resolved_check`).
6. Lines 612 and 1221: `ledger.py` lines 391 to 395 (`defer` stores PASS).
7. Line 612: `ledger_cmd.py` line 13 (`EXIT_BY_DECISION` 0, 10, 11) and line 109.
8. Line 483: `fixcheck.py` lines 4 to 11 (pipe, range, quote, count, link).
9. Line 505: `estimate-agent-guard.sh` lines 244 to 267 (`SECRET_GLOBS`, `EXCLUDED_DIRS`, `SECRET_DIRS`, the `credentials` and `secrets` loop).
10. Line 501: `issue-estimator.md` lines 7 to 12 (the `PreToolUse` hook block).
11. Line 486: `tests/skills/test_model_alias_policy.py` lines 187 to 199 (every agent file states one `model:`).
12. Lines 56 and 682: `issue_prepare.py` lines 36 to 54 (`STATUS_WORDS`, `REFUSED_STATUS_WORDS`, `LEVEL_WORDS`) and 72 to 74 (`APPROVAL_FIELD_NAME`, `APPROVAL_FIELD_VALUE`, `BUILTIN_TRIGGER_LABEL`).
13. `fix-log-3.md`'s engine facts: `ledger.py` lines 202 to 210 (member records) and 171 to 176 (the `reviewers` entry with `report`).
14. Section 5 and 10's `[REQ 9.5, 9.5a]`: `merged-requirements.md` lines 724 and 730.

## Status of H-8

**Fixed.** Every place that reads, states or tests a ledger row's category for the cap rule now uses the strictest member, the places agree, and the mechanism works against the engine as it really behaves (trial cases 1 and 2).

- **The rule (line 610, fresh Read).** "**A row is graded by its strictest member.** The engine keeps a ledger row's `category` from the first finding that opened it and never changes it when another finding joins the row, in the same round or a later one (`ledger.py` line 221; lines 242 to 273). So wherever this design reads a row's category, the driver reads every member's category instead: the row's `members` give each round and finding id, and the round's `reviewers[].report` gives the report holding that finding. A row with any `safety`, `data-loss` or `missing-requirement` member counts as that category for `ruling approve`'s `accept-findings` check, for "What blocks later steps" and in the cap brief, whatever its `category` field says." Both engine facts are true (citations 1 and 2), and the lookup works (trial).
- **The three gates use it.**
  - `ruling approve` (line 455): "refuses an `accept-findings` that names a ledger row, `<target>:<ledger id>`, whose strictest member's category (section 10) is not `other`".
  - "Accepting at the cap" (line 616): "Only Decision rows (rows whose strictest member's category is `other`, above) can be accepted ... `ruling approve` refuses an `accept-findings` that names a row whose strictest member's category (section 10) is not `other` (`E-ITER-APPROVAL-REFUSED`), and only for the rows it accepted does the session run `superclaude review ledger defer`".
  - "What blocks later steps" (line 617): "A ledger row whose strictest member's category (section 10) is `missing-requirement`, `safety` or `data-loss` that is not `resolved` ... makes `brief`, `ruling approve`, `apply` and `publish-prep` refuse".
- **The cap brief (line 178)** lists each still-blocking row "with its strictest member's category, the category it counts at", and the accept answer is for "the Decision rows (strictest member's category `other`)". So the approver is no longer shown `other` for a row that holds a Safety finding, which was step 2 of H-8's failure chain (the merged report prints no category, citation 3).
- **The statements agree.** D16 (line 48) "so a ledger row counts at the category of its strictest member (section 10)"; DV10 (line 74) "for Decision rows only (a row counts at the category of its strictest member, section 10)"; I-1 (line 925) "`accept-findings` by the strictest member's category in its target's ledger (the strictest-member rule of section 10, with its cases in `test_rulings.py` and `test_review_loop.py`)"; section 18 (line 1221) adds the engine fact with the right lines. Section 12 (line 782, `E-ITER-REVIEW-CAP` at waves 10 to 12 "while a Missing or Safety ledger row is not `resolved`") was not reworded but is covered by line 610's "wherever this design reads a row's category". G5, G10 and the end checks read the stored verdict and `deferred` rows, not a category, so they need no change, as `fix-log-3.md` says.
- **The tests catch the H-8 defect.** `test_rulings.py` (line 873) and `test_review_loop.py` (line 891) both add: "a row whose first member is `other` and whose other member (in the same round, or re-filed in a later round on the same text) is `safety` is refused by `accept-findings` before any `ledger defer` and makes `brief` and `apply` refuse, beside a row whose members are all `other`". Those are exactly trial cases 1 and 2. Run on the real engine, a build that read the `category` field would fail both, because the field is `other` in both.
- **The engine questions asked in the brief, answered.**
  - How the driver finds each member's category: through the member's round and reviewer id to the round's `reviewers` entry, whose `report` is the path given to `--report` (`merge_cmd.py` line 95, `ledger.py` line 175), then the finding with that `fid` in the report's `findings-v1` block. The key has to be the round and the finding id together, because ids repeat across rounds (case 2), and line 610 says exactly that.
  - A row re-found in a later round by a finding of another category keeps its `category` field and gains the new member (case 2, `other` to `safety`; case 4, `safety` to a non-blocking `other`). The strictest-member read sees the new member in case 2 and keeps the Safety grade in case 4.
  - `ledger revise` keeps the member list: `apply_revision` writes only `status`, `history`, `span` and `span2` (lines 357 to 381), and in case 2 the members were `[(1, 'F1')]` before and after the revision.
- **No Safety, Data loss or Missing finding can now be accepted at the cap through a mixed row.** Every finding that passes `check qa` and the merge is a member of exactly one row: `cluster` puts every annotated finding into one group, and each group opens a row or joins the first matching row (lines 195 to 274). A report with any invalid line makes the single reviewer's block not ok, and the engine then refuses the whole round (lines 180 to 187), so no Safety finding is silently dropped before it becomes a member. With one reviewer per round, a Safety member therefore always reaches the strictest-member read.

## Blocking findings

None.

I looked for any other blocking defect in the review-loop passages: section 5 (waves 4, 9 and R, the cap and approval waits), section 8 (`check qa`, `prepare qa`, `ruling approve`), section 9 (`qa-report.md`, `prompt-qa.md`, `fixmap.md`), section 10 (the loop, G5, G10), section 12 (codes), section 14 (tests) and section 15 (owning increments). I gave extra weight to every path by which a Safety, Data loss or Missing finding could be accepted or lose its blocking effect. Each path below either holds or fails closed, which means the run stops and nothing is written:

- **A row re-found by a non-blocking finding** (trial case 4). The row keeps its Safety member, so "What blocks later steps" still refuses. It fails closed (N-8).
- **A Safety member that joins a row in the same round or a later one.** Fixed by the rule (trial cases 1 and 2).
- **A defer by id across targets.** `accept-findings <target>:<ledger id>`: the category check and the defer both use that target's ledger of the current loop (line 616). The strictest-member read uses that same ledger's rounds and reports.
- **A `prior` line.** It is only a note (lines 608 and 614; `ledger.py` lines 294 to 307). A `prior` line `open` or `regressed` with no finding filed again is refused by `check qa` (line 611). A `prior` line `resolved` cannot clear an `open` row: only a `resolved_check` row that the next round does not re-find is cleared, and only a fix that touched the row's text makes it `resolved_check`.
- **The "accepted at the cap, never PASS" record.** G5, G10 and the end checks read the ledger's rows as well as the stored verdict (lines 594, 599 and 612). A Safety or Missing row can never be accepted (line 616). If a session error ever deferred one, `deferred` is not `resolved`, so line 617 would still refuse.
- **Whether `brief`, `ruling approve`, `apply` and `publish-prep` really refuse.** Line 617 states it for all four, and section 12 (line 782) gives the code. The approval brief lists only "open findings at the cap" (line 633), and `brief` refuses while any Safety or Missing row is open. So no approval line can be recorded while one is open, and with no approval `apply` and `publish-prep` cannot run either.
- **A missing report** (N-9) and **a new ledger after a change from outside the loop** (N-10). Neither can take a Safety finding through to a write by a path the design text describes (reasons in the notes).

## Medium findings

None reported. The brief says to report a new finding only if it is blocking. The weaker points I found are listed under Notes as checks, each with the reason it does not block. None of them is a follow-up already recorded (M-1, M-3, M-4, M-5, N-3, N-6 of `fix-log-1.md`; M-7, N-7 of `review-r3h-3.md`), though N-8 and N-13 sit beside M-4 and N-6.

## Notes

These are checks with their conclusions, not findings for a fix pass. Each one either fails closed (the run stops and nothing is written) or has no consumer that the design names.

- **N-8. A row keeps a Safety grade for its whole life, even after the Safety part is fixed.**
  - Line 610 counts "any" member, past rounds included. Trial case 4 shows the engine side: a Safety row re-filed in round 2 as a non-blocking minor `other` finding becomes non-blocking, and the engine stores PASS (`ledger verdict` exit 0). G10 therefore records PASS, yet line 617 makes `brief` refuse, because the row is not `resolved`.
  - The same holds for an `other` row that once had a Safety member which was later fixed.
  - The ways out: a ruling naming the row, plus a round that does not re-find it, if rounds remain; or, at the cap, a refresh or amended config, which starts a new ledger.
  - Line 782's wait text describes the cap ("the ledger holds 3 rounds, or its verdict is ESCALATE"), although here the ledger is neither.
  - This fails closed, as review-r3h-3 noted for the row whose field is `safety`, and it sits beside M-4.
- **N-9. The design does not say what the driver does when a member's category cannot be read.**
  - Cases: the report path in `reviewers[].report` does not open, the `fid` is not in its block, or the report changed after the merge. The engine stores `report_sha256` per round (`ledger.py` line 176), but the design does not use it.
  - The stored path is whatever the session passed to `--report`, and section 10's command passes it relative to the run folder (`qa=qa/<target>-r<n>.md`), so the driver has to resolve it from the run folder.
  - Why it does not block: no path the design describes produces an unreadable member for a ledger of the current loop. Within one ledger every round writes a new `qa/<target>-r<n>.md`; `check qa` flips the stub's first line before the merge, so the guard refuses any later `Edit`; the run folder has one writer per file, keeps every file, and the wave checks restore a foreign change.
  - One-line hardening: "a member whose report or finding cannot be read, or whose report's SHA-256 differs from the round's `report_sha256`, counts as `safety`".
- **N-10. A new ledger does not carry the previous ledger's open Safety or Missing rows.**
  - Line 613 starts a new ledger on a refresh, an amended config or live drift. G5, G10 and `accept-findings` read the ledger of the current loop, and round 1 has no `prior` lines (line 608). So a Safety row still open in the old ledger is checked again only if the new round 1 reviewer files it again.
  - Why it does not block:
    - This is REQ 9.5's answer (b) and REQ 9.5a's only way out for a Missing or Safety finding ("a changed input and a rebuild", `merged-requirements.md` lines 724 and 730).
    - It is Clay's brief ("a new input hash starts a new ledger", `review-r3f/revise-brief-3f.md` line 12).
    - The new reviewer reviews the whole candidate fresh, and no reviewer judgment is thrown away. That differs from H-4, where a reviewer's "still open" was discarded.
  - Possible hardening: round 1 of a new ledger lists the previous ledger's unresolved Safety and Missing rows in its prompt, and `check qa` requires each to be filed again or its anchor text to be gone from the candidate.
- **N-11. The new test cases name only `brief` and `apply`.** Lines 873 and 891 say the mixed row "makes `brief` and `apply` refuse", while line 617 names four verbs. This is harmless: `brief` refusing means no approval line can be recorded, so `ruling approve`, `apply` and `publish-prep` cannot proceed. The existing case in line 891, for a row whose field is Safety, names all four.
- **N-12. The `apply` refusal belongs to no increment's build list.** `test_review_loop.py` and `test_rulings.py` belong to I-1 (line 925), but their "`apply` refuse" cases need `apply`, which is built in I-2 (line 926). I-2's row names neither the refusal of line 617 nor those cases. This predates fix 3, which only adds one more such case. It is harmless for the same reason as N-11: an approval cannot be recorded while the row is open.
- **N-13. Only the ledger file name carries the input hash.**
  - The per-round files (`qa/<target>-r<n>.md`, `qa/candidate-<target>-r<n>.md`, the merged report, the fix map) do not.
  - So round 1 of a new ledger meets the old loop's filled `qa/<target>-r1.md`. Line 423 refuses that with `E-ITER-OVERWRITE-REFUSED` unless `--rebuild` backs the old file up, and afterwards the old ledger's `reviewers[].report` points at the new loop's report.
  - Consequence for H-8: only ledgers of the current loop may be graded by the strictest member, which line 616 says for `accept-findings`. Line 617 does not say "of the current loop", but under either reading no Safety row is released that the current-loop reading would keep.
  - This sits beside N-6 and fails closed.

## Confidence

- **Confidence:** Verified: 12/12 | Unverifiable: 0 | Unchecked: 0 | Confidence: 100.0%.
- **The 12 items:**
  1. the check script;
  2. the fix-3 diff, every hunk;
  3. the new rule (line 610), true against the engine;
  4. `ruling approve` (line 455);
  5. "Accepting at the cap" (line 616);
  6. "What blocks later steps" (line 617);
  7. the cap brief (line 178);
  8. D16, DV10, I-1, section 12 and section 18 agreeing with the rule;
  9. the two test files' cases (lines 873 and 891);
  10. the engine mechanism (members, report paths, revise, re-found rows), by code read and trial cases 1, 2 and 4;
  11. the sweep for other blocking defects in sections 5, 8, 9, 10, 12, 14 and 15, with the Safety paths listed under "Blocking findings";
  12. 14 citation groups re-read.
- **Tool engagement:** Read: 26 | Grep: 4 | Glob: 0 | Bash: 18 (the trial's merges, revise, verdict and defer, the check script, the diffs and context greps). No web research (`tavily_search: 0 | tavily_extract: 0 | web_search_fallback: 0 | web_fetch_fallback: 0`).
- **Limits:**
  - Sections 3, 4, 6, 7, 11 (apart from the brief sentence at line 633), 13, 16 and 17 were not re-read: fix 3 did not touch them, and the brief limits this review to the review-loop passages.
  - The trial used one reviewer per round, as the design does. It did not exercise a panel of several reviewers, which the design never uses.
  - The trial files stay under `/tmp/r3i` (inputs, ledgers and the read-only reader `strictest.py`) for anyone who wants to re-run them; nothing was written in the repository.
