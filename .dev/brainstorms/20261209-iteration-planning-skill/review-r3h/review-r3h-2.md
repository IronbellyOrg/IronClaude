# Review r3h-2: the planning skill design after fix cycle 1 (3f and 3g changes)

Verdict: FAIL (1 blocking)

In short:

- **H-1 to H-6 are all fixed.** Each fix is in every place that states the same rule, and none created a contradiction. The engine facts behind H-4 and H-5 match `ledger.py` as it is.
- **The six small items (N-1, N-2, N-4, N-5, M-2, M-6) are applied correctly.**
- **One new blocking finding, H-7.** The H-6 escalation is keyed to the selection reason `carried-over`. A story brought in by the approver's `include` ruling (reason `owner-added`) whose Iteration is left alone drops out of the next plan the same way, and gets no escalation, no message line and no durable rule.

## What I checked

Scope: the design after fix cycle 1 (`design-spec.md`, 1,252 lines), read against `review-r3h/review-r3h-1.md`, `review-r3h/fix-brief-1.md`, `review-r3h/fix-log-1.md` and the full `diff review-r3h/design-spec-before-fix1.md design-spec.md` (every hunk read). Design only: nothing was written outside this file, and nothing was written to GitHub or ClickUp.

**Design check script.** `cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` prints PASS on every row and ends `Result: PASS`. The rows are: sections 1 to 19 in order; waves REQ 15 = design 15; 33 verbs, missing []; templates expected 26 (added `fixmap.md`, `owner.md`, removed `epic.md`), missing []; gates 14 = 14; codes REQ 35 plus 2 added = 37, only expected [], only design []; unknown codes []; 48 config fields, missing []; HND max 17 = 17; added data files missing []; `added-by-design.json` names missing []; every `[REQ n.n]` pointer a heading; epic lines offending []; no em or en dash; no placeholder; Grounding line present. The script checks names and counts only. H-7 is not a name or count defect, so it could not catch it.

**Design text read in full with a fresh Read:** lines 5 to 99 (sections 1 and 2, D1 to D27, DV1 to DV13, the errata table), 150 to 199 (waves, the four waits), 286 to 370 (section 7: selection, the leaving person, 7.1 with "Values already set", its table and the four ruling kinds), 425 to 459 (section 8 verbs), 540 to 564 (section 9 templates), 584 to 625 (section 10: gates, the review loop, the plan hash), 626 to 799 (section 11 with 11.1 to 11.3, section 12 and the result block), 868 to 897 (section 14 tests), 985 to 1009 and 1119 to 1178 (section 17: Q21, Q22, the person's decisions 1 to 12), 1196 to 1252 (section 18 trials and the engine-facts paragraph, section 19). Section 15 (lines 924 to 926) was read in the diff.

**Real code read (fresh Read or grep), with what each settled:**

- Review engine:
  - `src/superclaude/cli/review/ledger.py`, whole file. Docstring lines 3 to 4: prior lines are notes. `merge_round` 133 to 333. A refound row in `resolved_check` or `resolved` becomes `regressed`, with `blocking` taken from the current report (lines 245 to 273). Clearing is at 289 to 293, and prior lines only add a `prior_note` (294 to 307). `_brief_ids` counts open or regressed blocking rows (125 to 130). `apply_revision` maps every row's span (378 to 381). `defer` 385 to 395 stores PASS once no brief id remains.
  - `ledger_cmd.py`: `EXIT_BY_DECISION` is 0, 10 and 11 (line 13); `verdict` exits on the stored decision (line 109).
  - `findings.py`: `_check_finding` 217 to 248; `parse_block` priors 302 to 314; `locate` and `flat` 399 to 431 (whitespace-flattened, line ranges); `annotate` 473 to 490; `same_defect` 497 to 509 (same fingerprint with refs, or a span overlap within 3 lines when the refs intersect or both are empty); `map_span` 560 to 569; `hunks_touch` 572 to 587.
  - `review-r3f/trials.md` lines 21 and 22 (case 9 left L1 open; case 10 had an empty block).
- Watcher:
  - `predicates.py` 282 to 298, 301 to 313, 366 to 407 (with 371 to 375 and 395 to 396), 410 to 432 and 435 to 442.
  - `cycle.py` 35, 36, 47 and 1514 to 1516.
  - `github.py` 82 to 87, 331 to 333, 747 and 1416 to 1417.
- `/sc:issue`: `issue_prepare.py` 36 to 57 (`ITEM_ORDER` at 57, so 36 to 54 is the right copied range), 72 to 74, and 750 to 837 (`sync_project`: Pipeline written first, then Status, and the Pipeline written over another value at 809 to 834); `refs/prepare.md` 56 to 69 and 73; `refs/claim.md` 46 and 113; `commands/issue.md` 46, 52, 70 and 117; `refs/labels.md` 43; `refs/create.md` 116.
- Other files:
  - `src/superclaude/commands/pr-submit.md` lines 8, 26, 28 and 51: `--base` defaults to the repository's default branch, and the target repository is the checkout's `origin`.
  - `docs/designs/issue-watcher-setup.md` 350, 356 and 358 to 362.
  - `merged-requirements.md` 5.4 rules 1 to 16 (lines 323 to 342: rule 3 `include` makes `owner-added` and fires before rule 4) and 9.5 and 9.5a (lines 724 and 730).
  - `release-pieces.md` row 2 (line 25).

**Citations spot-checked with a fresh Read (22 groups, all true):**

- Design line 325: predicates 435 to 442; issue_prepare 36 to 47.
- Line 337: cycle 1514 to 1516; claim.md 113; issue.md 52.
- Line 323: issue.md 70.
- Lines 56 and 682: issue_prepare 36 to 54 and 72 to 74.
- Line 678: issue_prepare 753 to 754.
- Lines 682 and 689: prepare.md 56 to 69; `sync_project` writes the Pipeline over another value.
- Line 701: github 331 to 333; predicates 371 to 375 and 395 to 396.
- Line 706: predicates 301 to 313.
- Line 708: predicates 410 to 432.
- Line 710: prepare.md 73; predicates 395.
- Line 712: github 747 and 1416 to 1417; cycle 47.
- Line 716: labels.md 43; github 82 to 87.
- Line 653: create.md 116.
- Lines 651 and 705: claim.md 46.
- Line 634: cycle 35 and 36; issue-watcher-setup 356.
- Line 675: issue-watcher-setup 358 to 362.
- Line 785: issue-watcher-setup 350.
- Lines 657 and 180: pr-submit.md 51 and 28.
- Lines 608, 611, 613 and 1220: ledger.py 1 to 4, 289 to 293, 294 to 307 and 391 to 395.
- Line 736: issue.md 46 and 117.
- Line 747: predicates 282 to 298.
- Line 1220: trials.md lines 21 and 22. Line 1129: merged-requirements 328 and 329.

**Rules checked one by one against the four points of extra weight:**

- **No `Approved` while a value the watcher needs differs from the plan.** I traced the assignee, label, Pipeline, Status, board item and approval-event order for each case:
  - a piece not set;
  - a piece already at the planned value (now a re-read row, read again in order seconds before row 8);
  - a piece set to another value (a blocking `left-alone` row, so no `approved` row is planned);
  - a value that changes after planning (`drift`, which holds `approved` back through `requires` and condition (a)).

  No path writes `Approved` with a differing assignee, Pipeline or Status. H-7 is about the Iteration, which the watcher does not read.
- **Nothing written over a set value outside the two ruled exceptions.**
  - Every write row's plan-time value is "not set", or "nobody assigned after the ruled removals" for the owner's add, and every apply-time read of another value is `drift`.
  - A re-read row's plan-time value equals its desired value, so the shared rule can only journal it `already-correct` or `drift`, never write it.
  - Every write row's `observed before` differs from its `desired` (write, ruled removal, ruled add, `move`), so a builder can always tell a re-read row from a write.
- **Re-read rows against `requires`, the order, the one-second gap and `Approved` last.**
  - Every `requires` target is now a row of the plan (rows 2, 3, 5, 6, 7 and 8 of the order table).
  - A `drift` re-read row is not in the `verified`, `already-correct` or `left-alone` set, so its dependants are journaled `failed` and `approved` is not written.
  - Condition (b) reads the label event fresh whether this run wrote the label or found it.
  - A re-read row has no call, so no `intent` row and no write.
  - The re-read rows count as `unchanged` in the result block (line 797) and in G13 (line 602), and are left out of "what yes writes" (lines 632 and 634).
- **The review loop against the engine as it really behaves.**
  - With the H-4 rule, a reviewer that judges a fixed row still open must file a finding. A blocking finding that clusters with the row makes it `regressed` and keeps the verdict FAIL. One that does not cluster (different requirement refs) opens a new blocking row. Either way the gate stays shut, and a `safety` or `missing-requirement` row that is not `resolved` still blocks the later verbs (line 616).
  - With the H-5 rule, every accepted cap leaves a `deferred` row, and every place that reads the verdict now also reads the rows.
  - Three things fail closed (they stop the loop or a call, never pass a gate wrongly), so they are not reported:
    - `check qa`'s "lies in that row's text" test has no 3-line tolerance, unlike `same_defect`, so a valid re-filing anchored a few lines below a replaced span is refused. It is a sibling of M-5.
    - The test sentence "a round that files the finding again keeps the row open" means not cleared; the engine's status word is `regressed`.
    - G14 checks `--base` but not the `handoff_home` checkout rule, and `/sc:pr-submit` itself stops on a head mismatch at `--monitor` 1 or higher.

**Confidence:** Verified: 12/12 | Unverifiable: 0 | Unchecked: 0 | Confidence: 100.0%. The 12 items: the check script; the full diff; H-1; H-2; H-3; H-4 against the engine; H-5 against the engine; H-6; the six small items; the fresh read of sections 7.1, 8 to 12, 14 and 15 including the order table, conditions (a) to (g), `ready-check` and the partial-failure table; the four points of extra weight; and 22 citation groups.
**Tool engagement:** Read: 37 | Grep: 10 | Glob: 0 | Bash: 9. No web research.

## Status of H-1 to H-6

### H-1 (an `assignee-remove` ruling could never lead to `Approved`): fixed

- **The rule.** Line 339: "The assignee is judged on the set that remains after the story's approved `assignee-remove` rulings: when that set is exactly the owner, the piece is `already-correct`; when it is empty, an `assignee-add` of the owner is planned after the ruled removals, with the plan-time value "nobody assigned after the ruled removals"; only a login that no ruling names makes a `left-alone` row." The table row (line 345) reads "a login that no approved `assignee-remove` ruling names stays assigned".
- **The other places that state it agree.** These are line 17, D27 (line 59), DV13 (line 77), the `plan-writes` row (line 453), the write-kind table's `assignee-add` row (line 642), the shared rule's exception list (line 651) and the leaving-person rule (line 315: "After that ruling and a rebuild, `plan-writes` plans the ruled removal and then the new owner's `assignee-add` ... the story can get its `Approved`").
- **Order row 3.** Line 675: "each `assignee-remove` an approver's ruling made, then `assignee-add`, only when nobody is assigned after them (D27) | the removals nothing; the add (or the assignee's re-read row) the ruled removals". The Requires cell rightly covers both the `[X]` case (an add) and the `[owner, X]` case (a re-read row read after the removal).
- **Condition (g).** Line 706 names "one where the add found nobody assigned (from the start or after the ruled removals)", and limits the blocking `left-alone` row to "a login seen at planning that no approved `assignee-remove` ruling names".
- **The brief's remedy line.** Line 632 prints it "only while no approved `assignee-remove` ruling names that login".
- **The end state.** I traced it on the shared rule:
  - The `[X]` leaving case: the removal reads X, writes and verifies; the add reads an empty set, which is its plan-time value, so it writes the owner and verifies.
  - Condition (g) then holds and `approved` is planned. The story ends with exactly the owner assigned and gets `Approved`.
  - The `[owner, X]` case: the removal runs, then the re-read row reads exactly the owner (`already-correct`), and (g) holds.
  - A removal that is `restricted` or `failed` holds the add or the re-read row back through `requires`, so `approved` is held back.
- **Tests.** Line 882 has both cases beside the same story with no ruling. Line 883 says "the assignee only when nobody is assigned after the story's ruled removals, which come first".
- **Contradictions.** None found: a grep of "nobody is assigned", "nobody assigned" and "removes nobody" shows every hit qualified or consistent.

### H-2 (a piece already at the planned value got no row): fixed

- **The rule.** Line 339: "A current value equal to the plan gets a re-read row, with `observed before` equal to `desired`: `apply` reads that piece again in its order and journals it `already-correct`, or `drift` when it changed since planning, and no call writes it, so `requires` and condition (a) of section 11.1 cover every piece."
- **The other places that state it agree.** These are D27 (line 59), DV13 (line 77), the table rows for board add and trigger label (lines 343 and 346), the `plan-writes` and `apply` rows (lines 453 and 456), and the shared rule (line 651: "a `drift` re-read row holds back the later rows that require it and the story's `approved` row as any `drift` does").
- **Section 11.1.** The order paragraph (line 669: "every action a `requires` list names is a row of the plan") and condition (a) (line 700: "the re-read row of each piece already at the planned value included ... a re-read row journaled `drift` fails it") agree. So does the partial-failure row (line 694: "a Pipeline changed since planning is `drift` and holds `approved` back").
- **Counts.** "What yes writes" leaves the re-read rows out (line 632). So does the watcher paragraph ("re-read and `left-alone` rows not counted", line 634). G13 counts them as "unchanged" (line 602).
- **Never written.** A re-read row has `observed before` equal to `desired`. Under the shared rule ("`apply` reads first; the desired value is `already-correct`; the plan-time value gets the write ... any other value is `drift`") it therefore can only be `already-correct` or `drift`, never a write.
- **Test.** The new `test_release_order.py` case is at line 883.
- **Owning increments.** I-1 owns the re-read rows in `plan-writes` and I-2 owns them in `apply` (lines 924 and 925).

### H-3 (publish call without `--base`): fixed

- **The places that state it.** D26 (line 58) says: "The call, and the command printed for a person, also pass `--base` with the handoff repository's `pr_role` branch, resolved as D10 resolves roles, and the session calls the skill only from a checkout of the `handoff_home` repository on the head branch the person names". The same text is in the publication wait (line 180), the published handoff (line 657, with the reason and `pr-submit.md` line 51, which I re-read: "defaults to the repo's actual default"), the `publish-brief.md` row (line 561) and G14 (line 603: "with `--base` equal to the handoff repository's `pr_role` branch resolved as D10 resolves roles").
- **The printed command** carries "the same `--base`" (lines 180 and 657).
- **Test.** `test_iteration_plan_protocol.py` (line 863) fails "a wave 12 publish call or printed publish command without `--base <the resolved pr_role branch>`".
- **Owning increment.** I-3 owns it (line 926).
- **The checkout rule.** It matches `pr-submit.md` line 28, which takes the target repository from the checkout's `origin`.

### H-4 (a `prior` line changes nothing in the engine): fixed, and true against the engine

- **The reviewer paragraph.** Line 608: "A `prior` line is a note and changes no status in the engine (`ledger.py` lines 1 to 4 and 294 to 307), so a row the reviewer judges still open or regressed must be filed again as a finding anchored on its current text."
- **The clearing sentence.** Line 613: "a `resolved_check` row that no finding of the next round re-finds is cleared, whatever its `prior` line says". This matches `ledger.py` lines 289 to 293: every `resolved_check` row not in `members_by_lid` becomes `resolved`. Lines 294 to 307 only append a `prior_note`.
- **`check qa`.** Line 610 adds: "a `prior` line `open` or `regressed` is refused when the block holds no finding whose `anchor` or `anchor2` lies in that row's text in the candidate". The verb row (line 439) and the `prompt-qa.md` row (line 547) say the same.
- **The engine path.** A re-filed blocking finding that clusters with the row turns it `regressed`, with `blocking` from the current report (lines 245 to 273), and `_brief_ids` keeps it in the brief, so the verdict is FAIL. A finding that does not cluster opens a new blocking row, so the verdict is FAIL as well.
- **Line 616** now reads "until a round that does not re-find it clears it".
- **Section 18.** The new paragraph (line 1220) is correct against `trials.md` line 22: case 10 had "an empty set of new findings".
- **Test.** `test_review_loop.py` (line 890) has the `check qa` refusal beside the passing case, and the clearing rule "whatever their `prior` lines say".

### H-5 (`ledger defer` stores PASS): fixed, and true against the engine

- **The engine.** `ledger.py` lines 391 to 395 set `last["verdict"], last["decision"] = "PASS", "PASS"` when no brief id remains, and `ledger_cmd.py` line 109 then exits 0.
- **The design.** Line 611 now says the end checks and G5 and G10 "read the ledger's rows as well as that stored verdict", and that "A ledger whose last round is PASS while any row is `deferred` is recorded "accepted at the cap", never PASS, in `status`, the gate log and `record.md`".
- **Every place agrees:**
  - `ends_4` (line 161: "holds PASS with no `deferred` row, or the cap wait is answered (accepted at the cap, never PASS")).
  - `ends_9` (line 166).
  - The wave R end check (line 171).
  - G5 (line 594) and G10 (line 599), each "and no `deferred` row ...; a PASS with a `deferred` row is recorded "accepted at the cap", never PASS".
  - "Accepting at the cap" (line 615: "never PASS, though the engine then stores PASS").
  - D16 (line 48).
- **The result block** has no verdict key (lines 791 to 799), so nothing there contradicts it.
- **Test.** The `test_review_loop.py` case is at line 890.
- **The accepted path.** `accept-findings` must name every open Decision row (line 615), so an accepted cap always leaves at least one `deferred` row. The rows check therefore always tells an accepted cap from a PASS.

### H-6 (a carried-over story left on the old Iteration): fixed as the finding scoped it

- **Line 351:** "a carried-over story whose Iteration is left alone is also named in the result block's `escalations` with its one next step, "move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`", and the owner's message repeats it (Q22 holds the owner's choice of a rule that would need no person)".
- **The owner's message.** The `message.md` row (line 558) holds the line.
- **Test.** `test_never_overwrite.py` (line 882) has the case beside "a carried-over story whose Iteration was empty".
- **Q22 and decision 12.** Q22 (lines 1127 to 1131) has Research, Overview and Recommendation; its facts match REQ 5.4 rules 4 and 5 (`merged-requirements.md` lines 328 and 329). Decision 12 (lines 1170 to 1172) has its Yes and No lines.
- **Count sentences.** The question-source sentence (line 999), the decisions intro (line 1135) and the ClickUp sentence (line 1174) are all updated.
- **Owning increments.** I-1 and I-3 (lines 924 and 926).
- **Contradictions.** The fix created none. Its scope is narrower than the defect's cause, though: see H-7.

## Cheap items the fix applied (N-1, N-2, N-4, N-5, M-2, M-6)

All six are applied correctly, and none contradicts another place:

- **N-1.** Line 785 now reads "A story held back before its `approved` row (condition (f) or (g)), or by a `left-alone` value that blocks `Approved`, is never this code". That matches `ready-check` (lines 457 and 732).
- **N-2.** Line 674 now reads "`iteration`, only when empty (a `move` ruling's row excepted)". That matches lines 23, 651 and 661.
- **N-4.** Line 882 now reads "for the `Approved` piece, an issue already approved instead gets none of the four watcher pieces and is `drift` at `apply`, section 11.1". That matches the table row at line 349 and line 710.
- **N-5.** Lines 56 and 682 now read "lines 36 to 54". I re-read the file: `STATUS_WORDS` is at line 36, `LEVEL_WORDS` ends at line 54 and `ITEM_ORDER` is at line 57. Line 325's "36 to 47" (the two Status lists) is also correct.
- **M-2.** Line 667 adds "Its row 2's removal of a configured non-owner by an approved row is replaced by D27: no row removes an assignee without the approver's `assignee-remove` ruling". `release-pieces.md` line 25 still holds the old rule, as expected: the design does not edit that file.
- **M-6.** `accept-findings <target>:<ledger id>` is consistent everywhere the grammar appears:
  - the review cap wait (line 178);
  - the approval wait (line 179);
  - the `ruling approve` row (line 455);
  - "Accepting at the cap" (line 615: "the target names the ledger of its current loop, and both the category check and the defer use that ledger");
  - the plan-hash paragraph (line 620);
  - I-1 (line 924).

  A grep of `accept-findings` shows no bare `<id>` form left.

## Blocking findings

### H-7. The carry-over escalation covers only stories selected as `carried-over`. A story brought in by an `include` ruling whose Iteration is left alone drops out of the next plan with no escalation, message line or durable rule

**Grade: Decision.** H-6's grade (blocking: carry-over, gap M10, gives the wrong outcome) applies to the same mechanism here. Correcting the text changes the required behaviour of the section 7.1 escalation (which stories get it), the `message.md` line, the acceptance case in `test_never_overwrite.py`, and the "Yes" answer of the person's decision 12 (Q22). This is not a defect the fix introduced. The fix applied H-6's minimal fix exactly; the defect's cause is wider than the scope that fix named.

**Quotes (fresh Read):**

- Line 351: "a carried-over story whose Iteration is left alone is also named in the result block's `escalations` with its one next step, "move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`", and the owner's message repeats it".
- Line 558 (`message.md`): "for each of the owner's carried-over stories whose Iteration is left alone it holds the line ...".
- Line 882 (`test_never_overwrite.py`): "a carried-over story with a left-alone Iteration yields exactly the escalation ...".
- Line 294 (selection): "owner rulings and carry-over (`owner-excluded`, `moved`, `owner-added`, `carried-over`), which outrank any card; then `other-iteration`".
- `merged-requirements.md` line 327 (rule 3): "owner ruling `include` | in `owner-added`". Line 328 (rule 4): "board value is another iteration that is not the ending one | out `other-iteration`".
- Line 344: "Iteration | it is set to another Iteration | no".
- Line 433 (`carryover`): "open issues of the ending iteration and what each still needs".
- Line 1130 (Q22's durable rule): "`carryover` also reads the open issues whose board Iteration is earlier than the ending one and which an earlier run's `carryover.tsv` carried".
- Line 1171 (decision 12, Yes): "`carryover` also reads the open issues on an earlier Iteration that an earlier run carried".

**What goes wrong.** Rule 3 (`include`, reason `owner-added`) fires before rule 4, so an approver can bring in an open issue whatever its board Iteration. Typical cases:

- an issue of an older iteration that dropped out;
- the very story the H-6 escalation named, when the person answers the next plan with an `include` ruling instead of moving it on the board;
- an issue on the ending iteration that the approver also included (rule 3 then wins over rule 5, so its reason is `owner-added`, not `carried-over`).

What happens next:

1. Its Iteration is set and differs from the planned one, so D27 leaves it alone with `blocks Approved: no` (line 344).
2. Its reason is not `carried-over`, so the escalation of line 351 and the message line of line 558 do not fire.
3. If it is still open when the next iteration is planned, its board value is neither the ending iteration nor the planned one. `carryover` (line 433) does not read it, and rule 4 puts it out as `other-iteration`.

Before revision 3g its Iteration row wrote the planned iteration, so it was carried over like any other story. Now it leaves the next plan as silently as a carried-over story did before the H-6 fix: listed only in the brief's "Left alone" section with `blocks Approved: no`, which H-6 already judged not enough. The owner's Yes to decision 12 would not help either. The durable rule reads only what an earlier `carryover.tsv` carried, and an `owner-added` story is not a `carryover.tsv` row unless it was once carried. So an owner who re-includes a dropped story, because the escalation was missed, loses it again one iteration later.

**Minimal fix:**

- **Line 351.** Replace "a carried-over story whose Iteration is left alone" with "a selected story whose Iteration is left alone (one in as `carried-over`, or one in as `owner-added` whose board value is another iteration)". The rest of the sentence stands, since the next step and the consequence are the same.
- **Line 558** (`message.md`). Replace "each of the owner's carried-over stories whose Iteration is left alone" with "each of the owner's stories whose Iteration is left alone".
- **Line 882** (`test_never_overwrite.py`). Add "an `owner-added` story whose board Iteration is an older iteration yields the same escalation and message line", beside the existing carried-over case.
- **Q22 and decision 12** (lines 1129 to 1131 and 1171). The durable rule reads "the open issues whose board Iteration is earlier than the ending one and which an earlier run selected in (its `plan/selection.tsv` in rows, `carried-over` or `owner-added`)", instead of only those `carryover.tsv` carried. Name the `owner-added` case in Q22's Research.
- **I-1 and I-3** (lines 924 and 926). Rename "the carried-over Iteration escalation" and "the owners' carried-over Iteration line" to "the left-alone Iteration escalation" and "the owners' left-alone Iteration line".

## Medium findings

None reported. The brief asks for a new finding only when it is blocking, and the medium findings M-1, M-3, M-4 and M-5 of review 1 are recorded follow-up candidates, so they are not repeated here. The three observations at the end of "What I checked" all fail closed (none can pass a gate wrongly or write a value). They are listed there only to show why they are not blocking.

## Notes

None reported, for the same reason; notes N-3 and N-6 of review 1 stay recorded follow-up candidates.
