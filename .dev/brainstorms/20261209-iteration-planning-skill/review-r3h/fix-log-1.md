# Fix log, cycle 1 of 2, for review-r3h-1 (revisions 3f and 3g)

Brief: review-r3h/fix-brief-1.md. Review: review-r3h/review-r3h-1.md (FAIL, 6 blocking: H-1 to H-6; 6 medium; 6 notes).
Editor: single editor, 11 Dec 2026.
Files edited: design-spec.md, design-checks/added-by-design.json (and the check script only if a check needs it).
Backup: review-r3h/design-spec-before-fix1.md (cmp identical to design-spec.md before any edit; 1241 lines). Name check before any edit: Result: PASS.

## Sources verified by Read

- `src/superclaude/cli/review/ledger.py` lines 1 to 4 (module docstring: "a reviewer's own prior lines are recorded as notes and never change one"), 289 to 307 (`merge_round`: a `resolved_check` row that no finding of the round re-finds becomes `resolved`, "cleared"; prior lines only append a `prior_note` to the row's history), 385 to 395 (`defer`: the row becomes `deferred`, leaves the last round's `brief_ids`, and when none remain the stored verdict and decision become PASS).
- `src/superclaude/commands/pr-submit.md` line 28 (the target repository is the checkout's `origin`; STOP if the checkout is not the PR's head branch at `--monitor >= 1`) and line 51 (`--base` defaults to the repository's default branch).
- `merged-requirements.md` 5.4 rules 4 ("board value is another iteration that is not the ending one | out `other-iteration`") and 5 ("board value is the ending iteration and the issue is open | in `carried-over`"), lines 328 and 329.
- `result-r3g.md` (the owner-facing summary of 3g: `move` and ruled `assignee-remove` are the only exceptions; the carried-over Iteration consequence).

## Blocking findings

### H-1 (a ruled `assignee-remove` can never lead to `Approved`): applied as given

- Section 7.1 "Values already set": the assignee is judged on the set that remains after the story's approved `assignee-remove` rulings (exactly the owner: `already-correct`; empty: the owner's `assignee-add` planned after the ruled removals, plan-time value "nobody assigned after the ruled removals"; only a login no ruling names makes a `left-alone` row); the table's assignee row reads "a login that no approved `assignee-remove` ruling names stays assigned"; the approver's answer says the owner is then added if nobody remains.
- D27: "the assignee only if nobody is assigned once the approver's `assignee-remove` rulings are applied, and nobody removed without one".
- Section 7 "The leaving person": after the ruling and a rebuild, `plan-writes` plans the removal and then the owner's add, so the brief line is gone and the story can get its `Approved`.
- Section 8 `plan-writes` row: the assignee piece judged after ruled removals; the add planned after them.
- Section 11.1 order table row 3: "each `assignee-remove` an approver's ruling made, then `assignee-add`, only when nobody is assigned after them (D27)"; Requires column: "the removals nothing; the add (or the assignee's re-read row) the ruled removals". Change from the minimal fix: the Requires cell also names the assignee's re-read row, because for an `[owner, X]` story with a ruling on X the remaining set is exactly the owner, so the piece is a re-read row (H-2), not an add, and it must be read after the removal.
- Section 11 "Board writes" table, `assignee-add` row: "only when nobody is assigned once the story's ruled `assignee-remove` rows are made". Shared rule: the plan-time "not set" list gains the exception "the owner's `assignee-add` planned after the story's ruled removals, whose plan-time value is 'nobody assigned after the ruled removals'".
- Section 11.1 condition (g): the add is "found nobody assigned (from the start or after the ruled removals)"; "a login seen at planning that no approved `assignee-remove` ruling names is a `left-alone` row that blocks `Approved`".
- Section 11 brief text: the "ruling `assignee-remove` would clear it" line is printed only while no approved ruling names that login; after the ruling and a rebuild the removal (and the owner's add when nobody remains) are planned writes.
- Line 17 (what it does) and DV13: the assignee only when nobody is assigned once the ruled removals are made.
- Section 14 `test_never_overwrite.py`: the two cases of the finding (a leaving person's story with a ruling ends with exactly the owner and gets its `approved` row; an `[owner, X]` story with a ruling on X gets its `approved` row), each beside the same story with no ruling. `test_release_order.py`: "the assignee only when nobody is assigned after the story's ruled removals, which come first".
- Section 15: I-1's `plan-writes` item names "the assignee judged after the ruled removals".

### H-2 (a piece already at the planned value gets no row): applied as given, named "re-read row"

- Section 7.1 "Values already set": a current value equal to the plan gets a re-read row with `observed before` equal to `desired`; `apply` reads it again in its order and journals it `already-correct`, or `drift` when it changed; no call writes it; the table's board-add and trigger-label rows say "gets a re-read row (`already-correct`)". D27 and DV13 say the same.
- Section 8: `plan-writes` row plans the re-read rows ("which `apply` reads again and never writes"); `apply` row "reads each re-read row again and journals it `already-correct` or `drift`".
- Section 11 shared rule: a re-read row is never written; `apply` reads it in its order; a `drift` re-read row holds back the later rows that require it and the story's `approved` row as any `drift` does.
- Section 11.1: the "Order per story" paragraph says a re-read row keeps its place, so every action a `requires` list names is a row of the plan; condition (a) names the re-read rows and says a re-read row journaled `drift` fails it; the partial-failure row "A Pipeline already at the wanted value" now reads "`already-correct`, by a re-read row read again at `apply`; a Pipeline changed since planning is `drift` and holds `approved` back".
- "What yes writes" counts (section 11 brief text) and the watcher paragraph's "number of rows of each write kind" leave re-read rows out, as they leave `left-alone` rows out. The apply plan keeps its fourteen columns; the design states no row count for it, so no count changed. No new journal state (re-read rows use `already-correct` and `drift`) and no new column, so nothing was added to added-by-design.json.
- Section 14: `test_release_order.py` gains "a Pipeline or Status that was `already-correct` at planning and changed before `apply` is journaled `drift` on its re-read row and holds `approved` back, beside the unchanged case"; `test_never_overwrite.py` says a piece at the planned value gets a re-read row journaled `already-correct`, and its counts case leaves re-read rows out.
- Section 15: I-1 (`plan-writes` re-read rows) and I-2 (`apply`'s re-read rows, `already-correct` or `drift`).

### H-3 (publish call without `--base`): applied as given, with the test in the protocol test

- D26 and section 5's publication wait (done before this log section): the call and the printed command pass `--base` with the handoff repository's `pr_role` branch resolved as D10 resolves roles; the session calls only from a checkout of the `handoff_home` repository on the named head branch.
- Section 11 "The published handoff": the same, with the reason (`/sc:pr-submit` defaults `--base` to the repository's default branch, `src/superclaude/commands/pr-submit.md` line 51, which D10 says never resolves a role); the printed command carries the same `--base`.
- Section 10 G14: "with `--base` equal to the handoff repository's `pr_role` branch resolved as D10 resolves roles".
- Section 9 `publish-brief.md` row: the command carries that `--base` and is run from a `handoff_home` checkout on the head branch.
- Section 14: the case went into `tests/skills/test_iteration_plan_protocol.py` (the brief allows the protocol test or `test_handoffs.py`; the protocol test already checks the wave 12 `Skill` call): "a wave 12 publish call or printed publish command without `--base <the resolved pr_role branch>` fails", beside the clean folder.
- Section 15: I-3's publish call item names the `--base` and the protocol test case.

### H-4 (a `prior` line changes nothing in the engine): applied as given

- Section 10 "The reviewer": a `prior` line is a note and changes no status (`ledger.py` lines 1 to 4 and 294 to 307), so a row judged still open or regressed must be filed again as a finding anchored on its current text.
- Section 10 "A fix": "a clean re-review (its `prior` line `resolved`) clears it" replaced by "a `resolved_check` row that no finding of the next round re-finds is cleared, whatever its `prior` line says; a `prior` line is a note and changes no status (`ledger.py` lines 289 to 307)". "What blocks later steps": "until a round that does not re-find it clears it".
- Section 10 `check qa`: refuses a `prior` line `open` or `regressed` when the block holds no finding whose `anchor` or `anchor2` lies in that row's text in the candidate. Section 8 `check qa` row says the same in short.
- Section 9 `prompt-qa.md` row: the prompt states that rule.
- Section 18 trials: a new paragraph after the trials table gives both engine facts (H-4 and H-5) with the `ledger.py` lines, and says case 10 cleared its row because the block was empty, not because of the `prior` line (checked against `review-r3f/trials.md` line 22).
- Section 14 `test_review_loop.py`: `check qa` refuses a `prior` `open` with no finding anchored in that row's text, beside one with its finding; a round that does not re-find a `resolved_check` row clears it whatever its `prior` line says, and a round that files it again keeps it open.
- Section 15 I-1: "the `prior`-line rule of `check qa`".

### H-5 (`ledger defer` stores PASS): applied as given

- Verified by Read: `ledger.py` lines 391 to 395 set `last["verdict"], last["decision"] = "PASS", "PASS"` when no brief id remains; trial case 9 kept L1 open (`trials.md` line 21), so it did not show this.
- Section 10 "Merge and verdict": the end checks and G5 and G10 read the ledger's rows as well as its stored verdict; a last-round PASS with any `deferred` row is recorded "accepted at the cap", never PASS, in `status`, the gate log and `record.md`, with the `ledger.py` citation. "Accepting at the cap" adds "though the engine then stores PASS".
- Section 10 G5 and G10 rows: "holds the verdict PASS and no `deferred` row ...; a PASS with a `deferred` row is recorded 'accepted at the cap', never PASS".
- Section 5: the wave 4 and wave 9 end checks (done before this log section) and the wave R end check ("the refresh review's ledger holds PASS with no `deferred` row, or the cap wait is answered (accepted at the cap, never PASS)").
- The result block has no verdict key (section 12), so nothing there changed; the record line is the `record.md` text above.
- Section 14 `test_review_loop.py`: every open `other` row deferred by `accept-findings` leaves a stored PASS and is recorded "accepted at the cap", never PASS. Section 15 I-1 names that record.

### H-6 (carried-over story left on the old Iteration): applied as given, with the durable option as Q22

- Section 7.1 (done before this log section): the escalation "move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`", repeated in the owner's message, with a pointer to Q22.
- Section 9 `message.md` row: the owner's message holds that line for each carried-over story whose Iteration is left alone.
- Section 14 `test_never_overwrite.py`: a carried-over story with a left-alone Iteration yields exactly that escalation and the message line, beside a carried-over story whose Iteration was empty.
- Section 17: new Q22 (Research, Overview, Recommendation) after Q21; new decision 12 with its Yes and No lines; the count sentence now says Q22 comes from the first review of 3f and 3g (H-6) and its fix cycle; the decisions intro says 12 was added by this fix cycle; the ClickUp line now says the ClickUp question "was the list's twelfth item until revision 3e, a number decision 12 now has for Q22". The recommendation is the durable rule (needs no write, keeps D27, changes REQ 5.4 rule 4, so it is the owner's choice).
- Section 15: I-1 (`plan-writes` names the carried-over Iteration escalation) and I-3 (the owners' carried-over Iteration line in `message.md`).

### Line 3 (review state)

- Added: the first review of 3f and 3g (`review-r3h/review-r3h-1.md`) failed on 6 blocking findings, one fix cycle applied them with six small medium and note items (`review-r3h/fix-log-1.md`; before-text `review-r3h/design-spec-before-fix1.md`), and a second review follows. The 3f sentence "It has had no independent review of its own" and the 3g sentence "it has had no independent review of its own yet, and one is recommended" were reworded so they no longer contradict the new sentence.

## Cheap items applied

- N-1: section 12 `E-ITER-WATCH-NOT-READY`: "A story held back before its `approved` row (condition (f) or (g)), or by a `left-alone` value that blocks `Approved`, is never this code."
- N-2: order table row 2: "`iteration`, only when empty (a `move` ruling's row excepted)".
- N-4: `test_never_overwrite.py`: "for the `Approved` piece, an issue already approved instead gets none of the four watcher pieces and is `drift` at `apply`, section 11.1".
- N-5: `issue_prepare.py` range "lines 36 to 54" in D24 and section 11.1 (checked: `STATUS_WORDS` at line 36, `LEVEL_WORDS` from line 49, `ITEM_ORDER` at line 57).
- M-2: section 11.1 intro: "Its row 2's removal of a configured non-owner by an approved row is replaced by D27: no row removes an assignee without the approver's `assignee-remove` ruling." `release-pieces.md` itself is not edited (outside the edit list, and the design does not say it edits that file).
- M-6: the approval line's ids are `<target>:<ledger id>` in section 5's approval wait, section 10 "Accepting at the cap" (the target names the ledger of its current loop; both the category check and the defer use that ledger; `ledger defer --ledger <that target's ledger> --lid <ledger id>`) and the approval-line paragraph; section 8 `ruling approve` row; section 5 review cap wait (each open row listed with its id `<target>:<ledger id>`). Section 15 I-1: "`accept-findings` by category in its target's ledger".

## Not applied (follow-up candidates)

As the brief says, recorded here only:

- M-1: a story held back by a blocking left-alone value still gets the trigger label, the Pipeline and an acting Status (`requires` counts a blocking `left-alone` row like `already-correct`).
- M-3: the `assignee-remove` ruling can name a login from outside the team, which REQ 6.9 forbade; DV13 does not say so.
- M-4: a fixed row the fix map does not name, or whose anchor the rebuild did not touch, stays `open` (`named_not_touched`); section 18's unverified row understates this.
- M-5: `check qa`'s plain substring test is stricter than the engine's whitespace-flattened anchor search, and `check qa` misses the engine's "a MINOR finding cannot be blocking" refusal.
- N-3: `fixcheck` also exits 2 on unusable input; a non-zero exit should also fail `check handoffs`.
- N-6: the ledger name keeps round 1's input hash, so where the current ledger's path is recorded (for example `state.json`) is not said.

## New names and ids

- No new code, verb, template, config field, data file, ruling kind, journal state, apply-plan column or HND id. "Re-read row" is a description of an apply-plan row whose `observed before` equals `desired`, journaled with the existing states `already-correct` and `drift`. added-by-design.json is unchanged. The check script is unchanged.
- New open question Q22 and person's decision 12 (section 17); the check script does not count them.

## Final check output

`cd BS && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"`: every row PASS (sections 1 to 19; 15 waves; 33 verbs; 26 templates with `fixmap.md` and `owner.md` added and `epic.md` removed; G1 to G14; 37 codes, none unknown; 48 config fields; HND max 17; added data files and every name of added-by-design.json present; every [REQ n.n] pointer a REQ heading; every epic line allowed; no em or en dash; no placeholder; grounding line present). Last line: `Result: PASS`.

`grep -n -i epic design-spec.md`: only lines 3, 54, 73, 91, 288, 407, 482, 568, 897, 976, 995 and 1111, each naming D22, DV9, superseded, published, Iteration 3 or 4, or REQ (the check's epic row passes).

No em or en dash in design-spec.md or this log; no TODO or TBD in design-spec.md. design-spec.md is 1252 lines (1241 before this cycle).
