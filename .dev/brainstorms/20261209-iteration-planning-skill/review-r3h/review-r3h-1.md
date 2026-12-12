# Review r3h-1: independent review of revisions 3f and 3g of the planning skill design

Verdict: FAIL (6 blocking)

In short:

- **3g:** a ruled `assignee-remove` never leads to `Approved` and can leave a story with no assignee (H-1). Pieces already at their planned value are no longer re-read before `Approved` (H-2). Leaving the Iteration alone drops carried-over stories from the next plan (H-6).
- **3f:** the session's publish call opens the pull request against the default branch (H-3). The review loop trusts `prior` lines the engine ignores, so a failed fix can pass G10 (H-4). An accepted cap is stored by the engine as PASS, against D16 (H-5).
- **Also recorded:** 6 medium findings and 6 notes.

## What I checked

Scope: the passages revisions 3f and 3g changed in `design-spec.md` (1,241 lines), found with `diff review-r3f/design-spec-before-r3f.md review-r3g/design-spec-before-r3g.md` (3f: 77 hunks) and `diff review-r3g/design-spec-before-r3g.md design-spec.md` (3g: 41 hunks), read against both revision briefs, both edit logs, `review-r3f/trials.md`, `release-pieces.md` and the real code. Design only; nothing was written outside this file and nothing was written to GitHub or ClickUp.

**Design check script.** `cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` prints PASS on all 16 rows and ends `Result: PASS` (sections 1 to 19 in order; waves 15 = 15; 33 verbs, missing []; templates expected 26, missing []; gates 14 = 14; codes REQ 35 plus 2 added = 37, only expected [] and only design []; no unknown code; 48 config fields, missing []; HND max 17 = 17; added data files listed; every `added-by-design.json` name present; every `[REQ n.n]` pointer a REQ heading; epic lines all allowed; no em or en dash; no placeholder; Grounding line present). The script checks names and counts only; none of the findings below is a name or count defect it could catch.

**Sections read in full (fresh Read):** lines 1 to 98 (review state, section 1, decisions D1 to D27, departures DV1 to DV13 and the errata table), 99 to 318 (sections 3 to 7, the leaving-person rule), 319 to 364 (7.1, "Values already set", the four ruling kinds), 413 to 625 (sections 8, 9, 10: verbs, `check handoffs`, templates, gates, the review loop, the approval hash), 626 to 772 (11, 11.1 order table, copied partial-failure table, conditions (a) to (g), `ready-check`, 11.2), 773 to 937 (12 codes and result block, 13, 14 tests, 15 increments), 936 to 995 (16), Q7, Q9, Q17, Q21 and the person's decision list of 17, and 1,173 to 1,241 (18 and 19).

**Code and files read (fresh Read or grep), with what each settled:**

- Review engine: `src/superclaude/cli/review/ledger.py` (whole file: `merge_round` lines 133 to 333, the clearing of `resolved_check` rows at 289 to 293, prior lines kept as notes only at 294 to 307 and in the module docstring line 3, `apply_revision` 336 to 382 with `named_not_touched` at 372 to 374, `defer` 385 to 395, which sets the stored verdict and decision to PASS once no brief id remains), `ledger_cmd.py` (exit codes 0, 10, 11 at line 13; `defer` labelled "Human command" at line 84 but not guarded), `merge_cmd.py` (flags `--ledger --doc --round --report --resolution --out --cap`, ledger created by round 1, cap default 3), `findings.py` (categories 20 to 27, prior statuses 48, headings 56 and 57, `_check_finding` 217 to 248 including "a MINOR finding cannot be blocking", whitespace-flattened `flat` and `locate` from line 399, `opcodes`, `map_span`, `hunks_touch`), `fixcheck.py` lines 4 to 11 and `fixcheck_cmd.py` (exit 0 whatever the results, exit 2 on unusable input).
- Watcher: `cli/issue_watch/predicates.py` lines 282 to 298 (`verdict`), 301 to 313 (`is_intended_owner`), 350 to 407 (`approval_of`; same-second rule 371 to 375; `approval_before_trigger` 395 to 396), 410 to 432 (`unchanged_since`), 435 to 442 (`ALLOWED_STATUSES`), 447 to 457 (`project_check`), 460 to 480 (`implement_source_check`), 563 to 566 (`live_item`); `audit.py` `REASON_TABLE` lines 28 to 102 (the nine skip words of the design are `("skip", 0)` rows); `cycle.py` lines 35, 36, 47, 55 and 1514 to 1516; `github.py` lines 82 to 87, 331 to 333, 747, 1416 to 1417; `cli.py` lines 126 to 133 (`once --dry-run` exists).
- `/sc:issue`: `scripts/issue_prepare.py` lines 36 to 57 and 72 to 74 (the copied constants) and 749 to 840 (`sync_project`: the wanted Pipeline is written over any other value; Status only from empty or `Backlog`); `refs/prepare.md` lines 56 to 69 and 73; `refs/create.md` line 116 (step 6a); `refs/claim.md` lines 44 to 46 and 113; `refs/labels.md` line 43; `commands/issue.md` lines 46, 52, 69, 70, 117; `tests/skills/test_issue_prepare.py` lines 257 to 260.
- Others: `hooks/scripts/estimate-agent-guard.sh` lines 244 to 267 (the three lists and the `credentials`/`secrets` loop); `sc-closeout-protocol/templates/not-done-note.md` (marker, "What remains:", "Why:"); `commands/pr-submit.md` lines 18 to 28 and 44 to 58 (`--base` defaults to the repository's default branch; programmatic call through the Skill tool; head-branch STOP at `--monitor >= 1`); `docs/designs/issue-watcher-setup.md` lines 350 and 356 to 362; `merged-requirements.md` 5.4 rule 4 (line 328), 6.7, 6.9, the 7.5 `carryover` row (line 493), 7.9 ruling kinds and the 9.3 to 9.5a text; `release-pieces.md` rows 1 to 24 and section 3.

**Citations spot-checked with a fresh Read (31, all true):** design lines 323 (issue.md 70; claim.md 113), 325 (predicates 435 to 442; issue_prepare 36 to 47), 337 (cycle 1514 to 1516; claim.md 113; issue.md 52), 433 (not-done-note marker), 483 (fixcheck 4 to 11), 505 (guard 244 to 267), 611 (merge flags; verdict exits 0, 10, 11), 634 (cycle 35 and 36), 651 (claim.md 46), 653 (create.md 116), 675 (issue-watcher-setup 358 to 362), 678 (issue_prepare 753 to 754), 682 (issue_prepare 36 to 57 and 72 to 74; prepare.md 56 to 69), 688 and 689 (prepare.md 62; `sync_project` writes the Pipeline over another value), 701 (github 331 to 333; predicates 371 to 375 and 395 to 396), 706 (predicates 301 to 313), 708 (predicates 410 to 432), 710 (prepare.md 73), 712 (github 747 and 1416 to 1417; cycle 47), 716 (labels.md 43; github 82 to 87), 736 (test_issue_prepare 257 to 260; issue.md 46 and 117), 747 (predicates 282 to 298), 885 (`REASON_TABLE` skip rows) and D24's line ranges. One range remark is under Notes (N-5).

**Rules checked one by one:** conditions (a) to (g) against every left-alone and already-set case; `ready-check` for a left-alone story (listed, never a failure: correct as written); every sentence that writes, removes or replaces (grep of `overwrit`, `exactly the owner`, `set exactly`, `replace`, `reassign`, `removes`: no remaining sentence makes the skill overwrite a set value or remove an assignee by itself; the `move` and ruled `assignee-remove` exceptions are stated in sections 1, 11 and the shared rule); the order table, `requires`, the one-second gap and `Approved` last with `left-alone` rows; the leaving-person rule; the brief's counts and its "Left alone" section; the plan hash; every review-loop step against the engine's code and the ten trials; the publish call against `pr-submit.md`; the counts (ten write kinds, fourteen columns, eight journal states, four 7.1 ruling kinds, 37 codes, 33 verbs, 26 templates, 31 template files, thirteen departures); each new test against an owning increment (all owned).

**Confidence:** Verified: 12/12 | Unverifiable: 0 | Unchecked: 0 | Confidence: 100.0%. (The 12 items: check script; both diffs; conditions (a) to (g); `ready-check`; never-overwrite in every place; left-alone rows against order, `requires`, gap and `Approved` last; leaving-person rule; review-engine steps; publish step; counts and cross-references; tests against increments; 31 citations.)
**Tool engagement:** Read: 61 | Grep: 3 | Glob: 0 | Bash: 19. No web research.

## Blocking findings

### H-1. An approver's `assignee-remove` ruling can never lead to `Approved`, and for a reassigned or leaving person's story the new owner is never assigned

**Grade: Decision.** Condition (g), the leaving-person rule and the brief's promised remedy rest on it, and correcting it changes the order table's row 3 and what `plan-writes` plans.

**Quotes (fresh Read):**

- Line 339: "`plan-writes` reads each piece's current value and plans a write only for a piece that is not set yet: ... the assignee when nobody is assigned (and it removes nobody)".
- Line 345 (Values already set table): "assignee | anyone but the owner is assigned, alone or beside the owner | yes".
- Line 675 (order table row 3): "`assignee-add`, only when nobody is assigned, then each `assignee-remove` an approver's ruling made (D27)".
- Line 706, condition (g): "(g) holds only for an issue that already had exactly the owner, one where the add found nobody assigned, or one whose every other login a ruled row removed. ... a login seen at planning is a `left-alone` row that blocks `Approved`, so `plan-writes` plans no `approved` row".
- Line 315 (leaving person): "Their stories get a new owner by the planning rules as before ... the old assignee stays on the issue until the approver's `assignee-remove` ruling ... and the brief lists it: "story <key> still has <login> assigned; ruling `assignee-remove` would clear it"".
- Line 351: "The approver answers with a ruling and a rebuild shows it: an `assignee-remove` ruling removes another login".

**What goes wrong.** `plan-writes` compares the assignee piece with the live set, and a ruled removal is applied only later, at `apply`. So:

1. **Owner plus another login** (`[owner, X]`, the approver rules `assignee-remove X`). At the rebuild the live set still holds X, so line 345 makes the assignee a blocking `left-alone` row and line 706 says "a login seen at planning is a `left-alone` row that blocks `Approved`, so `plan-writes` plans no `approved` row". `apply` removes X, but no `approved` row exists. The third case of (g), "one whose every other login a ruled row removed", can never be reached. The brief still prints "ruling `assignee-remove` would clear it" after the ruling exists.
2. **Only another login** (a leaving person's story, a story an owner `person` ruling gives to someone else, or a story whose assignee X is not a candidate, for example X has no write access). No `assignee-add` is planned, because somebody is assigned at plan time. The ruled removal runs, and the issue ends with nobody assigned. The planned owner is never assigned by this run: the watcher skips it as `unassigned` (predicates.py lines 311 to 312), and there is no `Approved`. Even if `plan-writes` did plan the add, order row 3 puts the add before the removal. At `apply`, the add would then find X still assigned, and the shared rule (line 651, "any other value is `drift`, listed, never overwritten") would journal it `drift`.

The approver is told one ruling clears the story, but after the ruling the story is no nearer to starting. In case 2 it ends up with no assignee at all. Bringing it back takes a refresh and a second approval. `test_never_overwrite.py` (line 882) checks only that the removal is "planned and written with one", so this would pass the tests.

**Minimal fix.** Three changes:

- **Section 7.1, "Values already set", and the `plan-writes` row (line 453):** "`plan-writes` judges the assignee piece on the set that remains after the approved `assignee-remove` rulings of the story: if that set is exactly the owner, the piece is `already-correct`; if it is empty, an `assignee-add` of the owner is planned, with plan-time value 'nobody assigned after the ruled removals'; only a login no ruling names makes the `left-alone` row."
- **Order table row 3:** "each `assignee-remove` an approver's ruling made, then `assignee-add`, only when nobody is assigned after them; the add `requires` the ruled removals."
- **Line 882, `test_never_overwrite.py`:** add "a leaving person's story with an `assignee-remove` ruling ends with exactly the owner assigned and gets its `approved` row; an `[owner, X]` story with a ruling on X gets its `approved` row", each beside the case with no ruling.

### H-2. A piece already set to the planned value gets no row, so `apply` never reads it again before `Approved`, and `requires` points at rows that do not exist

**Grade: Safety.** Following the text can write `Approved` on a story whose Pipeline or Status changed after the wave 11 `live` read, and the watcher would then start it at a level or stage the approver never approved. It is also a Decision finding: condition (a) and the `requires` rule rest on it.

**Quotes (fresh Read):**

- Line 453, `plan-writes`: "one row per write intent ... planned only for a piece that is not set yet, plus one `left-alone` row for each piece already set to another value".
- Line 651: "a write row is planned only for a piece not set yet, so its plan-time value is "not set" (no item, an empty field, `Backlog` for the Status, no assignee, no label)".
- Line 339: "A current value equal to the plan is `already-correct` and writes nothing."
- Line 700, condition (a): "every other row of the story is `verified`, `already-correct` or a `left-alone` row whose `blocks approved` is `no`, and was read back".

**What goes wrong.** Before 3g, `plan-writes` planned "one row per write intent ... with the value seen now" (`review-r3g/design-spec-before-r3g.md` line 435). The shared rule's "`apply` reads first; the desired value is `already-correct`" therefore re-read every piece in its order, seconds before the `approved` row. After 3g, a piece that equals the plan at wave 10 (board item, Iteration, assignee exactly the owner, label present, Pipeline at the planned level, Status at the planned word) has no row at all. That has two effects:

1. **Nothing re-reads it at `apply`.** Condition (a) speaks only of "every other row", so it is empty for such a piece. `set_approved()` re-reads only the account, the approval (c), the assignee (g), the blockers (f) and the label events (b) (lines 701 to 706). The last read of the Pipeline and the Status before the `Approved` write is the whole-plan `live` read at the start of wave 11 (G11). Stories are written one after another, with at least one second's wait after each label, so the gap can be minutes for later stories. A Pipeline changed in that gap (for example by `/sc:issue --prepare`, which writes the wanted Pipeline over another value: `issue_prepare.py` `sync_project`, lines 809 to 834) is not seen. `Approved` is written, and the watcher starts at the new level, `Full Submit` included. D27 says exactly that difference must hold `Approved` back (line 59: "a left-alone value the watcher needs (..., a Pipeline level other than the planned one) gives the story no `Approved` row"). `ready-check` cannot catch it afterwards: its table (lines 720 to 730) compares no Pipeline with the plan, only `ready_level_none`.
2. **`requires` is undefined.** Order rows 2, 5, 7 and 8 require `board-add`, "the assignee rows", `pipeline` and "every other row". When those pieces were already in place, those rows do not exist. Line 651 says a row whose `requires` names an action "that is neither `verified`, `already-correct` nor `left-alone` is not attempted". One builder will read a missing action that way and refuse every Iteration, Status and `Approved` on a story already on the board or already at its planned level. Another will drop the reference and lose the order guarantee.

The asymmetry is the defect: a piece that was empty at wave 10 and changes before `apply` is caught as `drift`, but a piece that was already correct at wave 10 and changes before `apply` is not.

**Minimal fix (lines 339, 453 and 651).** "`plan-writes` also plans one row for each piece already set to the planned value, with `observed before` equal to `desired`. `apply` reads it in its order and journals it `already-correct`, or `drift` when it changed, so `requires` and condition (a) cover it. No call writes it." Add to `test_release_order.py` (line 883): "a Pipeline or Status that was `already-correct` at planning and changed before `apply` holds `approved` back", beside the unchanged case.

### H-3. The session's publish call passes no `--base`, so the handoff pull request goes to the repository's default branch, not the `pr_role` branch

**Grade: Decision.** It breaks D10's rule that "the live default branch never resolves a role" and section 11's stated target, and correcting it changes the publish call's required arguments and G14. It is also Safety: an outward pull request opened against a branch outside the declared target.

**Quotes (fresh Read):**

- Line 657: "The pull request to the handoff repository's `pr_role` branch is opened with the skill `publish_skill` names ... the session calls it with the `Skill` tool, passing `--monitor <publish_monitor>`, `--head <branch>` and the publish brief's title and body".
- Line 180: "the session calls that skill with the `Skill` tool; otherwise it prints the command for the person".
- Line 42, D10: "the live default branch never resolves a role".

**What goes wrong.** `/sc:pr-submit` takes `--base <branch>` with the default "repo default branch; defaults to the repo's actual default (`gh repo view "$REPO" --json defaultBranchRef`)" (`src/superclaude/commands/pr-submit.md` line 51). It also resolves the repository from the checkout's `origin` (line 28 of that file). The call revision 3f added passes no `--base`. For the example config (`"pr_role": "daily"`, line 272), and for IronClaude, whose default branch is `master` while its daily branch is `integration`, the session would open the handoff pull request against the production branch. That is the live default branch that D10 says never resolves a role. G14 (line 603) checks only the publisher, the tree hash and the skill name, so nothing stops it. The design also never says the session must run the call from a checkout of the `handoff_home` repository, though `pr-submit` takes its target repository from that checkout's `origin`. (REQ's `publish-brief.md` row names "the target branch role and resolved name" for a person; the session's own call, added by 3f, dropped it.)

**Minimal fix (lines 180 and 657, D26 and G14).** "The session passes `--base <the handoff repository's pr_role branch, resolved as D10 resolves roles>` as well, and calls the skill only from a checkout of the `handoff_home` repository on the named head branch; the printed command carries the same `--base`. G14 also checks that the base equals the resolved `pr_role` branch." Add a `test_handoffs.py` or protocol-test case: a publish call without `--base` fails.

### H-4. A reviewer's `prior` line changes nothing in the engine, so a fix that did not work is cleared unless the reviewer files the finding again; G10 can pass with an open Safety or Missing finding

**Grade: Safety.** The independent-review gate that guards approval and the board write can pass with a still-open `safety` or `missing-requirement` row. It is also a Decision finding: the stated clearing mechanism is false.

**Quotes (fresh Read):**

- Line 608: "from round 2, one `prior` line per ledger row (`resolved`, `open` or `regressed`)".
- Line 613: "`ledger revise` ... moves each applied row whose text the rebuild touched to `resolved_check`; a clean re-review (its `prior` line `resolved`) clears it."
- Line 610: `check qa` checks only that "every `prior` line names a row of the ledger".

**What the engine does.** `ledger.py` line 3: "a reviewer's own prior lines are recorded as notes and never change one". `merge_round` (lines 289 to 293) moves every `resolved_check` row that no finding of the round re-finds to `resolved` ("cleared"). The prior lines (lines 294 to 307) only append a `prior_note` to the row's history. So the status a reviewer writes on its `prior` line has no effect. Clearing depends only on whether the round files a finding that clusters with the row.

**What goes wrong.** After a fix, the fixed row is `resolved_check`. The round-2 or round-3 reviewer finds the defect still there and, as the prompt asks (section 9, `prompt-qa.md`: "one `prior` line per row of the ledger"), writes `{"prior": "L3", "status": "open"}` without filing a new finding for it. Nothing in the prompt, in section 10 or in `check qa` tells it to file again. The engine clears L3 to `resolved`, the round's verdict is PASS, and G10 (line 599) passes. If L3 was `safety` or `missing-requirement`, then "What blocks later steps" (line 616) no longer blocks `brief`, `ruling approve`, `apply` and `publish-prep`, and the approved plan is written to the board with that defect open. The trials did not test this: case 10 used a `prior` line `resolved` with an empty block (`review-r3f/trials.md` line 22).

**Minimal fix.** Three changes:

- **Line 613:** replace "a clean re-review (its `prior` line `resolved`) clears it" with "a `resolved_check` row that no finding of the next round re-finds is cleared, whatever its `prior` line says; a `prior` line is a note and changes no status".
- **Line 608 and the `prompt-qa.md` row (line 547):** "a row the reviewer judges still open or regressed must be filed again as a finding anchored on its current text".
- **Line 610, `check qa`:** "refuses a `prior` line `open` or `regressed` for which the block holds no finding whose `anchor` or `anchor2` lies in that row's text in the candidate".

Add the case to `test_review_loop.py` (line 890): a `prior` `open` with no finding is refused by `check qa`, beside a `prior` `open` with its finding.

### H-5. `review ledger defer` turns the stored verdict into PASS, so G5 and G10 record an accepted cap as PASS, which D16 forbids

**Grade: Decision.** It contradicts the named decision D16 ("an accepted cap is never PASS"), the stated reason is false about the engine, and correcting it changes the pass checks of G5, G10 and the wave 4, 9 and R end checks.

**Quotes (fresh Read):**

- Line 615: "only for the rows it accepted does the session run `superclaude review ledger defer --ledger <ledger> --lid <id> --reason "<the approval line>"`. A loop that ends this way is accepted at the cap, never PASS."
- Line 611: "the end checks (`ends_4`, `ends_9` and the wave R end check) read that stored verdict from the ledger".
- Line 594, G5: "the `links` ledger of the current loop holds the verdict PASS (`superclaude review ledger verdict` exits 0)".
- Line 599: G10 holds "the verdict PASS" in the same way.
- Line 48, D16: "an accepted cap is never PASS".

**What the engine does.** `ledger.py` `defer`, lines 391 to 395, removes the row from the last round's `brief_ids`, and "if not last["brief_ids"]: last["verdict"], last["decision"] = "PASS", "PASS"". `ledger_cmd.py` line 109 then exits 0 for that stored decision. `ruling approve` accepts a cap only when `accept-findings` names every open row and all of them are `other` (line 615). Every accepted cap therefore ends with every blocking id deferred, so the stored verdict is PASS and `ledger verdict` exits 0. Trial case 9 did not show this, because one blocking row (L1) stayed open (`trials.md` line 21).

**Consequence.** By the design's own text, the end checks and G5 and G10, which read `ledger verdict`, record an independent-review PASS for a plan whose Decision findings were accepted open. That is the "not independently reviewed" record D16 and REQ 9.5a exist to prevent (REQ: "The review gate is not passed and is never recorded as PASS"). `status`, the record and the gate log cannot tell the two apart from the verdict.

**Minimal fix (lines 594, 599, 611 and 615).** "The end checks and G5 and G10 read the ledger's rows as well as its verdict. A ledger whose last round is PASS while any row is `deferred` is recorded 'accepted at the cap', never PASS, because `review ledger defer` sets the stored verdict to PASS once no blocking id remains (`ledger.py` lines 391 to 395)." Add the case to `test_review_loop.py`: every open `other` row deferred gives a recorded "accepted at the cap", not PASS.

### H-6. "Iteration only when empty" breaks carry-over in the next run: a story carried over once is left on the old iteration and is then selected out as `other-iteration`

**Grade: Decision.** The changed rule (D27, Iteration only when empty) breaks two unchanged named rules, `carryover` and select rule 4 (REQ 5.4), so carry-over (gap M10, "designed in") gives the wrong outcome from the second iteration on. Correcting it changes the required behaviour of those verbs.

**Quotes (fresh Read):**

- Line 351: "One visible result: a carried-over story still holds the ending iteration's Iteration value, so it is listed as left alone with `blocks Approved: no` and stays on the old iteration on the board until a person moves it."
- Line 433, `carryover`: "open issues of the ending iteration and what each still needs".
- Line 294: "`closed`; owner rulings and carry-over (`owner-excluded`, `moved`, `owner-added`, `carried-over`), which outrank any card; then `other-iteration`, ...".
- REQ 5.4 (`merged-requirements.md` lines 328 and 329): rule 4, "board value is another iteration that is not the ending one | out `other-iteration`"; rule 5, "board value is the ending iteration and the issue is open | in `carried-over`".

**What goes wrong.** A story still open at the end of Iteration N is carried into N+1. Its board value stays N: D27 writes the Iteration only when it is empty, and the left-alone row is non-blocking, so it raises no escalation. If it is still open when N+2 is planned, the ending iteration is N+1. `carryover` reads only "open issues of the ending iteration", so it does not see the story, and select rule 4 puts it out as `other-iteration` (a value that is "another iteration that is not the ending one"). Unfinished work silently leaves every later plan unless a person happened to move it by hand. Nothing in the design asks anyone to: the row does not block, so it is in no escalation and no message. A `move` ruling cannot help either, because `move` takes the issue out of this plan (`moved`). The 3g log noted only the board-view effect ("Consequence to note for the owner", `review-r3g/revise-log.md` line 51), not this one.

**Minimal fix, within Clay's ruling (it needs no write).** Change line 351 to: "A carried-over story whose Iteration is left alone is also named in `escalations` with its one next step, 'move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`', and the owner's message repeats it." Add a `test_never_overwrite.py` case: a carried-over story with a left-alone Iteration yields exactly that escalation.

A more durable option, which needs no person: `carryover` also reads open issues whose board Iteration is earlier than the ending one and which an earlier run's `carryover.tsv` carried, and select rule 4 leaves those to rule 5. Making the Iteration move instead would be an exception to D27 and needs the owner's word.

## Medium findings (follow-up candidates)

None of these blocks. Each is a real weakness that no named decision, acceptance check or safety boundary rests on, as the design stands.

- **M-1. A story held back by a blocking left-alone value still gets the trigger label, the Pipeline and an acting Status.** Line 669 says a `left-alone` row "for `requires` ... counts like `already-correct`". Row 6's reason (line 678) accepts "a Status this run writes ... whether this run wrote the level or left a set one alone". So a story whose assignee is another login, or whose Pipeline is a level the approver did not accept, is left one `Approved` away from starting under that value. Any later approval by someone on that watcher's list then starts it: the other assignee's watcher (assigned exactly that login), or the unaccepted level, `Full Submit` included. This also departs from the purpose of the Pipeline-first order the design copies ("so the issue is never left at an acting Status with a wrong level", `issue_prepare.py` lines 753 to 754). Nothing starts by this skill's own act, which is why it is not blocking. One-line fix: for `requires`, a `left-alone` row whose `blocks approved` is `yes` counts as not done, so the label, Pipeline and Status of that story are held back and listed.
- **M-2. `release-pieces.md` row 2 still describes the old automatic removal, and the design names that file as the specification of 11.1.** Line 667: "`release-pieces.md` is the specification of this subsection". `release-pieces.md` line 25, row 2: "a configured person on the issue who is not the owner is removed by an exact approved row, never by a blanket removal". That is the pre-3g rule, a removal planned without the approver's `assignee-remove` ruling. The 3g log knew of it (`review-r3g/revise-log.md` line 84: "the design wins"), but the design never says so, and its "design wins" sentence (line 79) covers only REQ. Every build-facing sentence of the design states the new rule, so a builder is unlikely to follow row 2. One-line fix in 11.1: "Row 2's removal of a configured non-owner by an approved row is replaced by D27: no row removes an assignee without the approver's `assignee-remove` ruling."
- **M-3. The `assignee-remove` ruling can remove a login from outside the team, which REQ 6.9 forbade, and DV13 does not say so.** Line 360 gives the value as "a login assigned to the issue its key names". REQ 6.9 says "An assignee outside the config gets that start check and never a removal row". DV13 (line 77) lists 6.9 only as "no removal row without a ruling", so the widening to people outside the config is undeclared, and a builder holding both texts cannot tell which applies. One-line fix: either add "a configured person's login" to the ruling's value (REQ's limit kept) or name the widening in DV13.
- **M-4. A fixed row that the fix map does not name, or whose anchor the rebuild did not touch, stays `open` for the life of the ledger; section 18 understates this.**
  - Line 613 says "Fixes are rulings or worker-file corrections plus a rebuild", but the fix map holds only rows "such a ruling names". A worker-file correction (a re-run with `--rebuild`) therefore has no fix-map line.
  - `apply_revision` marks an applied row that no hunk touches `named_not_touched` and leaves it `open` (`ledger.py` lines 365 to 374). That is likely for a missing item, which section 10 anchors "on the text that promised it", and the fix usually adds text elsewhere.
  - `merge_round` clears only `resolved_check` rows (lines 289 to 293). An `open` row is never cleared by a clean re-review, so it blocks every later round until the cap (ESCALATE). If it is `missing-requirement` or `safety` it can never be deferred, and it blocks `brief`, `ruling approve`, `apply` and `publish-prep` until a refresh starts a new ledger.
  - Line 1195's unverified row is now answered by the code, and its stated effect ("could use up a round of the cap") is too mild.

  This fails closed, so it is Medium. One-line fix: the fix map also names each row a worker-file correction answers (the rebuild records it), and after `ledger revise` the driver lists every `named_not_touched` row in the cap brief; move line 1195 to the settled table with the code's answer.
- **M-5. `check qa`'s "plain substring test" is stricter than the engine, and `check qa` misses one engine refusal.** The engine finds anchors after whitespace flattening (`findings.py` line 399, `flat`; `locate`; `annotate`). An anchor that the reviewer copied with a space where the candidate has a tab (the TSV rows of `apply-plan.tsv`) or a line break passes the engine but fails `check qa`, so a valid review is refused, the worker replaced, then `E-ITER-WORKER-STALLED`. Separately, `_check_finding` refuses "a MINOR finding cannot be blocking" (line 227 to 228), which `check qa` does not check. A single-reviewer round with that error makes `review merge` refuse the round ("no reviewer produced a valid findings block"), and the design gives no path for a merge refusal after `check qa` passed. One-line fix: `check qa` compares whitespace-flattened text, as the engine does, and refuses a `MINOR` finding marked blocking.
- **M-6. `accept-findings <id>` does not say which ledger an id belongs to.** Ledger ids are `L1`, `L2` and so on in every ledger (`ledger.py` line 215), and at wave 10 open rows can come from the `links`, `plan` and `handoffs` ledgers at once. Line 615 gives the grammar as `accept-findings <id>[,<id>]`, while rulings use `<target>:<ledger id>` (line 613). If `ruling approve` checks the category in one ledger while the session runs `ledger defer` in another, a `safety` row could be deferred. One-line fix: the approval line's ids are `<target>:<ledger id>`, and both the category check and the defer use that ledger.

## Notes

Defects of form only; none changes a value a reader or a program uses.

- **N-1.** Line 785, section 12: "A story held back before its `approved` row (condition (f) or (g)) is never this code" leaves out a story held back by a blocking left-alone Pipeline or Status, which sections 8 (line 457) and 11.1 (line 732) do name. Add "or by a `left-alone` value that blocks `Approved`".
- **N-2.** Line 674, order table row 2: "`iteration`, only when empty" does not mention the `move` exception, which lines 23, 651 and 661 state. Add "(a `move` ruling's row excepted)".
- **N-3.** Line 483 says `fixcheck` "exits 0 whatever it finds". It also exits 2 on unusable input (`fixcheck_cmd.py` lines 3 to 5). Say that a non-zero exit also fails `check handoffs`.
- **N-4.** Line 882 lists `Approved` among the pieces for which "a piece set to the planned value is `already-correct` and nothing is written". Section 7.1's table (line 349) and 11.1 (line 710) treat an already-approved issue differently: it gets none of the four watcher pieces and is `drift` at `apply`. The test sentence should say that for the `Approved` piece.
- **N-5.** D24 (line 56) and line 682 give the copied range as `issue_prepare.py` "lines 36 to 57". Line 57 is `ITEM_ORDER`, which is a print order and is neither copied nor compared by `test_names_match_watcher.py` (line 885). The range should read 36 to 54.
- **N-6.** Line 612: the ledger's name keeps round 1's input hash while later rounds have new hashes, so `prepare qa` cannot find the current loop's ledger from the current hash. Say where the current ledger's path is recorded (for example in `state.json`).
- **Checked and found sound:** `ready-check` with a left-alone story (lines 457 and 732: no `approved` row, listed as "start left to a person", never a failure); the one-second gap and `Approved` last with `left-alone` rows (a `left-alone` row is never written and the label's event is read fresh, condition (b)); no sentence makes the skill overwrite, replace or set "exactly" a value, or remove an assignee by itself, outside the two stated ruling exceptions; the brief's "what yes writes" counts and its "Left alone" section (line 632) and template check (line 560); the copied partial-failure table against `prepare.md` lines 56 to 69, including the new row that the helper writes a Pipeline over another value (true, `sync_project`); the copied constants, the guard lists, the `blocked-by` call, the closeout note, `issue-watch once --dry-run`, `fixcheck`'s five checks and the nine skip words against the code; every count and every new test's owning increment.
