# Round 1: advocate for variant 2

Files meant by the short names below (all under `/home/coder/workspaces/worktrees/IronClaude/issue-1766`):

- "plan": `.dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md`
- "source": `source.md` in the same folder
- "installer": `src/superclaude/cli/install_user_setup.py`
- "test file": `tests/cli/test_install_user_setup.py`
- "defaults": `src/superclaude/cli/user_settings_defaults.json`

## Strengths of variant 2 and weaknesses of variant 1

Strengths of variant 2:

- It grades by consequence: it separates the one blocker from a real but non-blocking weakness (Medium) and from wording matters (Note).
- On the shared blocker it gives the second half of the cause (the removed constant the kept test still reads), not only the first.
- It says what it checked.

Weaknesses of variant 1:

- It labels four findings of very different weight all "MINOR", so a reader cannot tell a real gap (the guide sentence, the missing searches) from a harmless note.
- It has no short write-up per finding and no record of what it did check, only what it did not.

Weakness of variant 2 that I concede up front: it missed a second blocker that variant 1 found (C-002, the wrong read count in Task 2's acceptance check). It also raised no finding for C-004, C-005 and C-006. On coverage of real defects, variant 1 is the better card.

## S-001

Steelman of variant 1: three opening lines and a findings block are all a merging step needs. Prose per finding repeats the block, and variant 1's opening lines carry something variant 2 lacks: how its findings relate to the first-pass card.

Verdict: a matter of form. Variant 2 is a little easier to audit because it states what was checked and puts the grade word on each claim. Both cards say what was not checked.

Grade: not a defect of the plan.

## C-001

Steelman of variant 1: the shortest proof of the failure is one line. With the plugin gone from the defaults the advice still prints, so test file line 944 fails. Nothing more is needed to block.

Verdict: both cards are right, and variant 2 is more complete.

- Without the default entry the new id is never in `wanted` (installer line 460), so it is never in `stale` (installer lines 478 to 485). The condition at installer lines 492 to 496 is then true even when the pinned copy is recorded at the wrong commit. Test file line 944 asserts that no advice is printed there, so it fails.
- Task 1 also removes the constant at test file line 173 (plan line 41), and the kept test reads it at test file line 956. That is a second failure waiting behind the first.
- Plan line 45 says Task 1 does not touch the test, and plan line 53 requires every test to pass. Both cannot hold.

One thing neither card says about the repair: plan line 65 saves a search for the removed test name in Task 2, and plan lines 71 and 76 remove and check it there. Moving the removal into Task 1 must move that search too (plan line 23 requires it before the removal) and adjust lines 71 and 76.

Grade: Blocking. Rests on plan lines 45 and 53 (a named decision and an acceptance check).

## C-002

Steelman of variant 2 (it raised nothing): "the two places" could be read loosely as the two lines that together do the carry-over, installer lines 274 and 276, and an implementer would see the carry-over still works.

Verdict: variant 1 is right. The loose reading does not survive the check as written.

- Installer line 274 is the only read of `_RENAMED_PLUGINS` inside `apply_settings_defaults`. Line 276 reads `current.get(old_id)`, not the map.
- My search of all Python files finds the map at installer lines 51 (definition), 274 and 490, and test file line 168. Line 490 is removed by this task.
- So the saved search of plan line 76 can show one read in `apply_settings_defaults`, never two. Plan line 69 ("lines 274 and 276 that read the map stay") is false in the same way.
- The plan's own grounding file says the map is read at lines 274 and 490 (`artifacts/codegraph-grounding.md` line 30).

Grade: Blocking. Rests on plan line 76 (an acceptance check with a wrong quoted number), with line 69.

<!-- C-001 -->

<!-- C-002 -->

## C-003

Steelman of variant 1: this is a fixture detail. The implementer finds it at once, because the plan's third test (no key, plan line 95) cannot pass after the edit unless the catalog is rewritten, and plan line 100 catches keep tests that pass too early. So "MINOR" is fair, and the quiet second run also needs install records.

Verdict: the defect is real and both describe it correctly. Variant 2's label (Medium) is the right one under the grading rule; variant 1 adds a detail that variant 2 missed.

- The catalog is written only when a shipped pinned plugin is wanted (installer line 509). With only `legacy-tool@ironclaude` on, nothing is written, so both keep tests (plan lines 93 and 94) pass before the edit and test nothing.
- Variant 1's addition is correct: once a shipped pinned plugin is on, the fake `claude` writes no records, so a second run repeats the marketplace add and the install (installer lines 525 to 528 and 545 to 549). Plan line 93 ("a second run runs no command") then needs `known_marketplaces.json` and `installed_plugins.json` in the fixture, as the helper at test file lines 968 to 986 does.
- The plan text does not forbid a good fixture, and plan line 100 stays the same after the fix.

Grade: Medium. Rests on plan lines 91 to 95 (test description); no acceptance check changes.

## C-004

Steelman of variant 2 (it raised nothing): the sentence is true on the default setup, where Ponytail and TypeSafe are on and `claude` is present. Turning both off is unusual, and without `claude` nothing loads any plugin.

Verdict: variant 1 is right. The sentence is stated without condition and is not always true.

- Installer lines 451 and 452 return early when `claude` is not found.
- Installer line 509 skips the catalog write when no shipped pinned plugin is on.
- In both cases the next install does not drop the kept entry, against plan line 115 ("makes the next install drop the kept catalog entry").

The harm is small (a leftover catalog entry that no settings key names), and no acceptance check reads the sentence (plan lines 122 to 125).

Grade: Medium. Rests on plan line 115.

## C-005

Steelman of variant 2 (it raised nothing): the hyphen search finds every place the plugin id is used. The underscore names are private to one test file, and a leftover would fail the tests or be seen in review.

Verdict: variant 1 is right.

- Plan line 23 requires a saved search for each name before a function or test is removed.
- Task 1 removes `UNDERSTAND_ANYTHING_SHA` and three tests, and saves only the search of plan line 37, which is fixed-text `understand-anything`. It cannot match any of those underscore names.
- This has a real cost here: a search for the constant would have shown test file line 956 and so exposed C-001's second half.

One correction to variant 1's fix: the pattern `understand[-_]anything` needs `git grep -E`, not the `-F` that plan lines 23 and 37 use. The closing search of plan line 140 has the same blind spot.

Grade: Medium. Rests on plan line 37 against line 23; line 50 (the saved output exists) is still met.

## C-006

Steelman of variant 2 (it raised nothing): after Task 2 no message can name a held entry. `install_plugins` builds its messages only from wanted and failed names (installer lines 533 and 588 to 593), and a held entry is never wanted. The one line that did name it is the advice block being removed. Plan line 78 pins the three messages with nothing appended.

Verdict: variant 1 is right that no new test reads the message (plan lines 43 and 93 to 97 check values, files and commands). The risk is small for the reason in the steelman, but source line 22 is an acceptance check with two halves and only one half gets a test. Plan line 144 will ask for evidence of the second half and there is only code reading.

Grade: Medium (close to Note). Rests on plan line 43; source line 22 itself does not change.

## C-007

Steelman of variant 1 (it raised nothing): a missing row in the review's own coverage table is not a fault of the plan.

Verdict: the fact is right. The matrix's last row cites source line 29 (`artifacts/reflect-1/artifacts/coverage-matrix.json` lines 161 and 162) and has none for source lines 31 to 33. But variant 1 is right in effect: the ban on parallel work is about scheduling, and no text of the plan would change. I withdraw it as a plan finding.

Grade: not a defect of the plan (it is a gap in the review record).

## C-008

Steelman of variant 1: the source's own deliverable (source line 16) demands an entry that names the change, so any sensible reading of source line 23 allows it. Plan line 140 already lists the new entry as an allowed hit. Nothing needs doing.

Verdict: the two cards agree on substance. The plan handles it correctly (plan lines 136, 137 and 140). What is missing is one sentence saying that the plan widens the source's "released changelog lines" on purpose.

Grade: Note. Rests on plan line 140.

## X-001

Steelman of variant 1: two blockers, the rest minor. For the verdict and the fix pass only the split between blocking and not blocking matters.

Verdict: variant 1 is right on the count: there are two blockers (C-001 and C-002), not one. Variant 2 is right on the labels: the fixture finding is a real weakness (Medium), not wording, and variant 1's "MINOR" hides the difference between Medium and Note.

Grade: not a separate defect.

<!-- C-004 -->

<!-- C-005 -->

<!-- C-006 -->

<!-- C-007 -->

<!-- C-008 -->

<!-- X-001 -->

## A-001

Answer: QUALIFY.

Reason: auditing Task 3 is right, because it is in the plan under review, but it is an open point awaiting approval (plan line 21). The Task 3 findings (C-003, and C-004 about its guide sentence) and E-1 and E-3 apply only if it is approved. The two blockers do not depend on it.

Dropping Task 3 is not a clean cut: plan lines 115, 119, 137 and 144 rely on the kept entry or on the open point, and the source's demand that a user's copy is not deleted and its entry is left as it is (source lines 9 and 22) would need checking again. A revised plan would have to be reviewed for that.

## A-002

Answer: ACCEPT.

Reason: I checked both halves.

- The constant of test file line 173 is read only at lines 193 (in the test Task 1 replaces), 896 (in the test Task 1 removes) and 956 (in the both-copies test). Once that test goes too, nothing else reads it.
- Between the tasks the advice block still runs without error, because the second entry of `_RENAMED_PLUGINS` is only removed in Task 2 (installer lines 489 and 490). It is untested for that short span and Task 2 removes it (plan line 70).
- The other Task 1 edits do not break other tests: with the plugin's opt-out line removed, `test_settings_defaults_carry_old_ponytail_opt_out` still sees commands from the official plugins and no catalog folder (test file lines 351 to 354).

This rests on reading the code; no test was run.

<!-- A-002 -->

## E-1

Verdict: real.

- Plan line 89 keeps an on-disk entry when the shipped catalog lacks its name and the settings hold its key with any value.
- `apply_settings_defaults` writes the key of every shipped default into the user's settings (installer lines 271 to 277).
- So when a later release drops a pin, for example because the pinned commit turns out bad, every user who ran the earlier release keeps the old entry. Dropping the pin no longer retires the plugin; that release would have to add code for it.

Plan line 21, the text the coordinator approves, explains why the entry is kept and not what this gives up. The behaviour is defensible for this part (plan line 20: never switch off a user's copy), and I know of no release that plans to drop another pin, so it is not a safety break by this plan.

Grade: Medium. Rests on plan line 21 (and line 89). It would become Blocking only if the coordinator's approval changed once told.

## E-2

Verdict: not a defect. The installer says nothing, on purpose: the advice code exists only for this plugin, so source deliverable 2 (source line 14) removes it. The user is told in the guide's removal paragraph (plan line 115, which keeps the removal commands) and in the changelog entry, which says the printed line is gone and that the guide names the commands (plan line 137). The old advice to run the command only after the installer printed its line (`docs/getting-started/installation.md` lines 488 to 490) rightly goes with the line.

## E-3

Verdict: not a defect. It is on purpose (plan line 89 "whatever its value", plan line 94). A user who switched the plugin off can switch it on again, which would fail if the entry were gone. The kept entry is never installed or updated (plan line 89) and the value stays `false` (plan line 20).

## E-4

Verdict: not a defect for files outside the five. I searched the repository without regard to case, outside `.dev` and `.claude-audit`, for the name with a hyphen, underscore, space, dot or nothing between the words, and for `Lum1104`. Hits are only in `CHANGELOG.md`, the installation guide, the release test records under `docs/testing/`, the installer, the defaults and the test file. A separate look at `.github/` and `.claude/settings.json` found nothing. The narrow closing search inside the five files is the matter of C-005.

## E-5

Verdict: not a defect. Test file line 774 asserts that no command mentions `Lum1104`. It stays true and still guards something: the installer never adds that marketplace. It does not write the plugin's name, so plan lines 26 and 140 hold, and source line 23 is about the plugin name.

## E-6

Verdict: real, wording only. Plan line 24 says changed tests must fail before the product edit. The `legacy-tool` test (plan line 43), the test removals (plan line 44) and Task 3's three guard tests (plan lines 95 to 97, with a shipped plugin on) pass before the edit by design. The acceptance checks are already exact about which tests must fail (plan lines 51 and 100), so nothing an implementer must show changes.

Grade: Note. Rests on plan line 24.

<!-- E-2 -->

<!-- E-3 -->

<!-- E-4 -->

<!-- E-5 -->

<!-- E-6 -->

## Count

- Blocking: 2 (C-001, C-002).
- Medium: 5 (C-003, C-004, C-005, C-006, E-1).
- Note: 2 (C-008, E-6).
- Not a defect of the plan: S-001, C-007, X-001, E-2, E-3, E-4, E-5.

Not checked: no test or installer was run, and the statement about how Claude Code treats a plugin its marketplace no longer lists (plan line 21) was not verified on a machine or against the documentation.
