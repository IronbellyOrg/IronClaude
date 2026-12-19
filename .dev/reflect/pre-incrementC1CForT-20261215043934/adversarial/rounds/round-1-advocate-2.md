# Round 1: Variant 2 Advocate (haiku:qa)

## Position

Variant 2 (the qa card) is the better review of the plan against the brief: it is the only card that checks the brief's process rules (push the branch, what the result file must hold, the stop rule) and it grades the Task 10 git contradiction correctly as Blocking. Its line citations hold up on re-Read, and the one contested line reference (X-005) goes its way. Variant 1 (the analyzer card) is the better review of the tests the plan asks the builder to write. Three of its findings (F3, F4, F5) are real defects that Variant 2 missed. Its deviation classification is also cleaner. The merged review should take Variant 2's brief-coverage findings and its Task 10 grade, plus Variant 1's test-soundness findings and its taxonomy. Two of Variant 2's grades are too high, and I lower them below: F3 (the stop rule) and F6 (final acceptance coverage) are Medium.

## Steelman of Variant 1

The strongest version of Variant 1: a plan review is only worth something if the checks the plan prescribes can tell right from wrong, and Variant 1 is the card that tested that. Each of these holds on re-Read:

- F3: Task 5's acceptance (plan line 89) says each of tests A, B and C fails when `note_in_s9` comes back. The driver turns a stop into its kind with `kind = _CODES[stop.code]["kind"]` (`iterclick.py:854`) and reads no other field of a code. A search of the skill folder for `note_in_s9` finds it only in `data/error-codes.json` (lines 3, 147, 156, 165), never in `scripts/`. So tests A and B cannot fail on that change, and the acceptance cannot be shown.
- F4: `EXPECTED_CODES` is a dict literal (`test_data_files.py:23-56`), so the "no duplicate name" assert Task 3 asks for (plan line 58) can never fail.
- F5: `plan_hash` is flagged `False` under `state.json` (`inputs.py:61`) and `True` under `approvals.tsv` (`inputs.py:73`). Task 7's "a key flagged `False` named as read" check (plan line 107) cannot be a plain name search without flagging the real ref.
- Its census is mostly accurate: `_as_stop` at `iterclick.py:785`, the page-cap note in `_duplicate_scan` docstring at `:3334-3335`, and `SKILL.md:111` ("At S9 only the page cap is a note ... a rate limit or a failed read there is a stop") all match the driver.
- It uses one grading scale and applies a deviation label only where the plan departs from the brief. It correctly spots that Task 8 rewords the page row at line 255 (plan line 120), which brief line 9 does not order (it orders the ref paragraph), and backs the reword with page line 957.
- Its silence on the stop rule (X-002) is defensible: the design is not one standard for S9 (see A-004), so "the driver is wrong against the design" is not a clean trigger.
- Its F6 adds a gap Variant 2 missed: Task 10's acceptance compares with a "before the copy" state (plan line 145) that no step records.

## Strengths claimed

1. **It checks the plan against the brief, not only against the code.** The brief lists "push the branch; no pull request" (brief line 3), "record it in your result file only" for F-6 and the stop rule (brief line 14), and the result file's contents: "what changed per finding, test and lint output, deviations, what is not verified" (brief line 17). Variant 1 cites none of brief lines 3 or 17. Variant 2 raises all three areas (F3, F4, F6).
2. **F4 (no push) is a real omission.** The plan mentions pushing only as an exception to a ban (plan line 26: "never write to ClickUp or GitHub except pushing the branch"). Task 11 stages `.dev/tasks` and stops (plan line 151). No task commits, and an unflagged `/sc:implement` never commits ("An unflagged run uses part one only and never commits", `~/.claude/skills/sc-implement-protocol/refs/commit-step.md:117`). So following the plan leaves nothing new to push. Under the grading rule, a required deliverable named by the brief is omitted.
3. **The Task 10 grade (F5) is right, and the evidence is stronger than either card said.** Plan line 141 says "do not run any git command there"; line 145's acceptance runs `git -C .../iteration-planning-skill status --short`. The builder cannot obey both, so an acceptance check the plan rests on must change: Blocking. In addition, the git manual says "git status will automatically refresh the index ... and writing out the result" (`/usr/share/man/man1/git-status.1.gz`, section BACKGROUND REFRESH, line 775 of the unpacked page). So running the acceptance command can write that worktree's index, a write outside the one-file boundary of plan line 141. That is a second Blocking ground (acting outside the declared scope).
4. **Its citations are accurate.** I re-Read each: `data/error-codes.json:209` and `:217` hold "so nothing was written" (F1); `test_data_files.py:266-271` is the second-fields test and `:328` is the `"second field missing"` break that pops `note_in_s9` from `E-CLK-READ` (F2); brief lines 3, 14 and 17 say what F3, F4 and F6 quote.
5. **It is right on the contested line reference (X-005).** The plan's "about line 168" for the `KIND_COUNTS` loop (plan line 58) is correct: `test_data_files.py:168` is `for kind, number in KIND_COUNTS.items():`. Variant 2's statement that it verified the cited edit locations holds; I also confirmed lines 69, 131, 342-344, 63-65 and 328-331.
6. **Its task-by-task table is a checkable coverage map.** Each of the 11 tasks is mapped to its source finding (F-1 to F-6, N-1, N-2), and the mapping agrees with Variant 1's own "Findings coverage" list.
7. **Every finding carries a concrete fix** (restrict the phrase check to the one message; reorder Tasks 3 and 4; make Task 10's check fit its boundary), which a reviser can apply directly.

## Weaknesses identified in Variant 1

1. **F7's lead claim is false.** It says the `KIND_COUNTS` loop is at `test_data_files.py:188-190` and line 168 is the `KINDS` check. On re-Read, line 168 is the `KIND_COUNTS` loop, line 147 is the `KINDS` check, and lines 186-190 sit inside `check_vocabulary` (`for name in sorted(LIST_NAMES)`). Under the grading rule that part is rejected. Its other two F7 items (Task 4's "two failing cases" when only `"second field missing"` breaks; the docstring at line 5 saying "all 32 codes") are true but only Notes.
2. **Several cited lines are wrong.** F5 cites `inputs.py:240` and `:252`; `plan_hash` sits at `:61` and `:73` (a search of the file finds it nowhere near 240). F2 cites `test_data_files.py:186-187`, which is `check_vocabulary`, not the second-field check at `:164-167`. The substance survives, but a reader following the citations lands on the wrong code.
3. **Its grades are inconsistent with its own reasoning.** F1 is Blocking because an unpassable check burns the three-attempt review cap and stops the run (plan line 27). F3 (tests A and B cannot fail as plan line 89 requires) and F6 (Task 10's check cannot be run without breaking line 141) have the same consequence, yet both are Medium. Under the grading rule, correcting either changes an acceptance check the plan rests on.
4. **It does not examine the brief's process rules.** It never checks the push (brief line 3), the result-file contents (brief line 17) or the stop rule (brief line 14), and still closes with "Everything else I checked held up". The missing push and the partial final acceptance (plan lines 153-156) go unreported.
5. **Its "Checked and found true" list answers a different question on the stop rule.** "`SKILL.md:111` already matches the driver" is true (re-Read), but brief line 14 asks about the driver against the design, and plan line 24 itself says the design rows at page 865-866 "say what the driver does not do". Variant 1 neither raises nor rules on that.

## Concessions

1. **Mixed grading labels.** Each row carries "Drift" (Category), "Blocking (Decision/Missing)" (text) and "MEDIUM" (Severity), and the findings block says `"severity":"MAJOR","blocking":true`. A reader cannot tell the intended grade from the row. This is a real presentation defect.
2. **"Drift" is misused and the deviation count is wrong.** F1, F2 and F5 are internal plan defects (checks that cannot pass), not departures from the brief. And "Necessary deviation: 0" misses Task 8's reword of page row 255 (plan line 120), which brief line 9 does not order. Variant 1 is right on C-004 and X-003.
3. **It missed the test-soundness defects (C-006).** As the qa persona this was its own ground. V1 F3, F4 and F5 are true on re-Read (see the steelman). Its claim that the read-contract units are "fully adherent" (X-004) falls to V1 F5.
4. **F3 (stop rule) rests on an interpretation and is not Blocking.** Brief line 14 sits in the "Do not touch" list next to "the driver's behaviour", so "stop" can fairly be read as "stop short of changing the driver", and the plan does write the question in the result file (plan lines 24 and 151). The design itself disagrees with itself (A-004), and brief line 7 orders the data corrected "from the driver". The defect that remains is that the plan reinterprets brief line 14 without saying so: Medium.
5. **F6 is Medium, not Blocking.** Task 11's body (plan line 151) instructs every item brief line 17 requires (per-finding changes, test and lint output, deviations, F-6 recorded, the open question, what is not verified). Only the acceptance at lines 153-156 checks a subset. No deliverable is omitted.
6. **F4 depends on where the push belongs.** Brief line 3 lists "push the branch" among process rules next to "/sc:workflow ... then /sc:implement", so a reader can place the push after `/sc:implement`, outside the plan. I still hold it is a gap, because no step commits (commit-step.md:117) and the plan is the only place the builder's sequence is written, but Medium is a defensible grade.
7. **F1 is thinner than V1's version.** It cites only the data lines, not `refs/errors.md:31` and `:32`, which are what make Task 2's folder-wide check (plan line 52) fail too.
8. **Identity unverified.** The card's self-report names another vendor; its findings must stand on their citations alone.

## Shared assumptions

| ID | Response | Evidence |
|---|---|---|
| A-001 (Task 11's test list covers every reader of the ClickUp data file) | ACCEPT | The grounding file's line 20 is wrong on one point: `tests/skills/test_iteration_plan_protocol.py` reads the planning skill's own file (`SKILL_DIR` is `sc-iteration-plan-protocol` at `:23`; `check_error_codes(SKILL_DIR)` at `:498`; it expects 37 codes at `:259`, the ClickUp file has 32). A search of `tests/` for "error-codes" finds 14 files: 12 under `tests/skills/iteration_clickup/` (run whole by Task 11), `test_iteration_clickup_protocol.py` (in the list) and that planning test. A search for `sc-iteration-clickup-protocol` finds only files Task 11 runs. |
| A-002 (Task 5's temporary edit is safe to undo) | QUALIFY | An unflagged `/sc:implement` never commits (`commit-step.md:117`), so Tasks 1 to 4 are uncommitted when Task 5's temporary edit of `data/error-codes.json` or `test_finish.py` happens. Plan line 89 says only "a temporary edit that is undone". A `git checkout` or `git restore` of either file would wipe Task 1's edits. The plan does not direct that, so it is not a data-loss Blocking, but the plan should say "undo by a reverse edit, never by restoring from git". Medium, raised by neither card. Also, per V1 F3, the `note_in_s9` half of that edit cannot make tests A or B fail. |
| A-003 (`git status` in the planning worktree writes nothing) | REJECT | The git manual, section BACKGROUND REFRESH (line 775 of `/usr/share/man/man1/git-status.1.gz`, unpacked): "git status will automatically refresh the index, updating the cached stat information from the working tree and writing out the result", unless `--no-optional-locks` is used. Plan line 145 does not pass it, so the acceptance can write the planning worktree's index, outside the one-file boundary of line 141. This raises X-001 to Blocking on scope grounds. |
| A-004 (the design states one S9 behaviour for a rate limit and a failed read) | REJECT | Page rows 865 and 866 say "stop (in S9 a note only)", and 866 adds "in S9 the duplicate scan is marked incomplete instead". But the failure table gives no S9 exception: row 817 (rate limit) ends in "the stop", row 821 (read failure) is "the stop; no write follows a failed read". Only the page-cap row 819 and the S9 step row 493 ("a page cap during the scan marks the scan incomplete") carry an S9 note, and both name the page cap only. The design contradicts itself, so V2 F3's trigger is not clean; I lower F3 to Medium. |

## Per-point positions

| Point | Superior | Reason |
|---|---|---|
| S-001 Document skeleton | Equal | Both are complete; V1's evidence list and V2's task table each give something the other lacks. |
| S-002 Positive coverage | V1 | V1's census is file:line and holds on re-Read; V2's "3 of 14 fully adherent" is undercut by V1 F5. |
| S-003 Grading scheme | V1 | One scale per finding; V2 puts three conflicting labels on one row. |
| S-004 Citation form | V2 | V2's cited lines hold; V1 cites `inputs.py:240`/`:252` (really `:61`/`:73`) and `test_data_files.py:186-187` (inside `check_vocabulary`). |
| S-005 Reviewer identity | V1 | V1's self-report matches its observed model; V2's is unverified. |
| C-001 Phrase check in Tasks 1 and 2 | V1 | Same defect, but V1 also cites `refs/errors.md:31-32`, which Task 2's folder-wide check needs. |
| C-002 Task 3 passes before Task 4 fixes | V2 | Same substance, both name the KeyError; V2's lines (`:266-271`, `:328`) are right, V1's `:186-187` is not. |
| C-003 Task 10 git contradiction (content) | V1 | V1 adds the unrecorded "before the copy" state (plan line 145), a real second gap. |
| C-004 Deviation classification | V1 | V1 labels only real departures and finds Task 8's row reword; V2 tags internal defects "Drift". |
| C-005 Brief process rules | V2 | Only V2 checks push, result-file contents and F-6 against brief lines 3, 14 and 17. |
| C-006 Soundness of prescribed checks | V1 | V1 F3, F4, F5 are true on re-Read (`iterclick.py:854`, `test_data_files.py:23-56`, `inputs.py:61`/`:73`); V2 missed all three. |
| C-007 Stop rule on driver versus design | V2 | V2 surfaces a real silent reinterpretation of brief line 14; but A-004 makes it Medium, not Blocking. |
| C-008 Line references in the plan | V2 | The plan's "about line 168" is right (`test_data_files.py:168`); V1's lead F7 claim is false and its true items are Notes. |
| X-001 Grade of Task 10 contradiction | V2 | Blocking: the builder cannot obey lines 141 and 145, and per the git manual line 145 can write outside the declared one-file scope. |
| X-002 Does the plan meet brief line 14 | V2 | Not fully: it reinterprets "stop" without saying so; graded Medium because the design is self-contradictory (A-004). |
| X-003 Task 8 row reword | V1 | It is a deviation (brief line 9 orders the ref paragraph, not the page row), and page line 957 backs it. |
| X-004 Tasks 6 and 7 fully adherent | V1 | No: `plan_hash` is `False` at `inputs.py:61` and `True` at `:73`, so Task 7's check needs per-file scoping the plan does not state. |
| X-005 "about line 168" | V2 | `test_data_files.py:168` is the `KIND_COUNTS` loop; V1's 188-190 is inside `check_vocabulary`. |
