# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe)
- Convergence achieved: 11 of 12 diff points with the same answer from both advocates (92%), and the same two blocking findings from both; status CONVERGED (no HIGH unaddressed probe item)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). The model each helper really ran on was not checked.
- Note: Round 2 used a fresh advocate session per side that read the earlier round files (a follow-up message to a helper session is refused by the launch-level guard). The variant copies keep the header lines that name persona and model, so the comparison was not strictly blind.
- Nobody ran a test or the installer; every pass and fail prediction comes from reading the code. Both Round 2 advocates ran the style checker `ruff` in its check-only mode, which the brief had not allowed; it changes no file.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1-card, sonnet)

### Round 1: advocate for variant 1

Short names used below (all paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1766):
- "plan": .dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md
- "source": .dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/source.md
- "installer": src/superclaude/cli/install_user_setup.py
- "tests": tests/cli/test_install_user_setup.py
- "guide": docs/getting-started/installation.md

Nothing was run. Every line number below was read from the files.

**Variant 1's strengths.** It finds both acceptance checks that cannot pass as written (C-001 and C-002). It also raises the guide sentence that is not always true, the search that misses the underscore names, and the untested installer message. It says what it did not check.

**Variant 2's weaknesses.** It misses the wrong read count in Task 2, so it reports one blocker where there are two. It also misses C-004, C-005 and C-006, and one of its four findings (the coverage matrix row) is about the review's own record, not the plan.

**Where variant 1 is weaker.** It labels every non-blocking finding "MINOR", so it does not separate real gaps from wording. Variant 2 does separate them.

#### S-001

**Other card at its strongest.** Variant 2 states its scope up front (all five deliverables, the five source checks, task order, catalog handling, coverage matrix), and each claim starts with its grade word, so a merger can sort findings without re-reading.

**Which is right.** Both are usable: each has the same machine-readable findings block. Variant 2's grade words and scope line are a small gain. Variant 1 is shorter and says what it did not check.

**Plan defect:** no. No grade.

#### C-001

**Other card at its strongest.** Variant 2 is more complete: the test cannot survive Task 1 for two reasons, the advice assertion and the removed constant. A repair that fixed only the first would still crash on the second.

**Which is right.** Both. The trace holds:
- The test stays in Task 1 (plan:45), yet every test must pass after it (plan:53).
- After the defaults edit, the list of plugins to install is built only from the shipped defaults (installer:460), so the plugin drops out of it, and the "installed at another commit" list stays empty (installer:478-485).
- The advice condition (installer:492-497) is then true once the test records the pinned copy at another commit (tests:942), so the assertion at tests:944 fails. This is the first failure variant 1 names.
- The constant removed by plan:41 is also read at tests:956 (variant 2's point).

**Grade: Blocking.** The acceptance check at plan:53 cannot pass; correcting it changes plan:45 and the order of the removals.

#### C-002

**Other card at its strongest.** Variant 2 is silent, so the best case is the plan's own wording: the rename takes two lines, line 274 looks up the old id and line 276 applies it. A builder would see that the rename still works and tick the check. plan:77 already proves the behaviour with a test.

**Which is right.** Variant 1. The name `_RENAMED_PLUGINS` appears in the installer at lines 51 (definition), 274 and 490 only. Line 490 is removed by Task 2. Line 276 reads `current.get(old_id)`, the user's settings, not the map. The saved search the check names can show one read in `apply_settings_defaults` (installer:274) plus the test (tests:168), never two. The plan's own grounding file has it right: "read at lines 274 and 490" (artifacts/codegraph-grounding.md:30). The plan's error is in plan:76 and, in looser words, plan:69.

**Grade: Blocking.** A quoted number inside an acceptance check is wrong (plan:76). The repair is one word.

#### C-003

**Other card at its strongest.** Variant 2 calls this Medium and not blocking, and that is the better label: the required failing run (plan:100) cannot happen if the fixture holds only the legacy key, yet the plan does not forbid turning on a shipped plugin.

**Which is right.** Both on substance. The catalog is written only when a shipped pinned plugin is on (installer:509-513). With only `legacy-tool@ironclaude` on, the two keep tests of plan:93-94 pass before the edit. Variant 1 adds one true detail that variant 2 lacks: with a shipped plugin on, a quiet second run (plan:93) also needs install records and a registered marketplace (installer:525-548), as `_pinned_home` sets up (tests:968-986).

One thing neither card says: with that bare fixture the tests of plan:95 to 97 ("the file equals the shipped catalog") would fail even after the edit, because nothing rewrites the file. So the builder cannot finish Task 3 without noticing and fixing the fixture (plan:101).

**Grade: Medium.** The fixture is under-specified (plan:91-97), but the checks at plan:100-101 catch it and stay as they are.

#### C-004

**Other card at its strongest.** Variant 2 is silent. The defence would be: nearly every user has Ponytail or TypeSafe on, and a left-over entry in a catalog harms nothing.

**Which is right.** Variant 1. plan:115 requires the guide to say that deleting the key "makes the next install drop the kept catalog entry". The catalog is not rewritten when both shipped pinned plugins are off (installer:509), and the whole step returns early when the `claude` program is absent (installer:450-452). In both cases the sentence is false.

**Grade: Medium.** A required guide statement (plan:115) is untrue in a narrow case. No check or decision rests on it, and the left-over entry causes no install.

#### C-005

**Other card at its strongest.** Variant 2 is silent, and the omission costs little: the plan names every removed test and the constant explicitly (plan:41-44), a leftover use of the constant fails the test run (plan:53), and plan:102 later searches the installer and test file for `understand`.

**Which is right.** Variant 1. plan:23 requires a search for the name of each removed line, function or test. plan:37 searches only the hyphen spelling, which does not match `UNDERSTAND_ANYTHING_SHA` (tests:173, 193, 896, 956) or the underscore test names (tests:178, 357, 870). That search would have shown the use at tests:956 that variant 2 found by another route.

**Grade: Medium.** The saved evidence breaks the plan's own rule (plan:23 against plan:37). The check at plan:50 only asks that the output be saved.

#### C-006

**Other card at its strongest.** Variant 2 is silent, and reasonably so: after Task 2 the installer holds no text about the plugin, and plan:78 pins the three return texts with nothing appended, so nothing false can be said.

**Which is right.** Variant 1's observation is true: the new tests of plan:43 and plan:93 check commands, not the returned message, while source:22 asks that an install "says nothing false about it". The behaviour is correct by construction, so the gap is only that no test would catch a later message.

**Grade: Medium.** Half of a source acceptance check rests on reading the code (plan:78), and plan:144 asks for an evidence file for each check. Adding one assertion at plan:43 closes it.

#### C-007

**Other card at its strongest.** The source's "No" to parallel work (source:31-33) carries a requirement, and a coverage record that omits it is incomplete.

**Which is right.** Variant 2 is correct that the matrix has no row for it (its last row, artifacts/reflect-1/artifacts/coverage-matrix.json:159-162, cites source:29). That is a gap in the review record. It is an order to whoever schedules the work, not something the plan builds, and the first-pass card said so (artifacts/reflect-1/reflection-card.yaml:17).

**Plan defect:** no. No grade.

#### C-008

**Other card at its strongest.** Read literally, source:23 allows only released changelog lines, while source:16 requires a new Unreleased entry. A final check could be failed on the literal text unless someone says the new entry is allowed.

**Which is right.** Both see the same clash, and variant 1 is right that it is harmless. The plan already resolves it: plan:140 names the new part 13 entry as an allowed hit. Variant 2's wording "literal source compliance is impossible" is true of source:23, which the plan cannot edit.

**Grade: Note.** Nothing in the build changes. At most the pull request text could say the two readings differ.

#### X-001

**Other card at its strongest.** Variant 2's three levels (one blocker, one "Medium", two "Note") carry more information than variant 1's "2 blocking, 4 MINOR", and its handling of the Task 3 fixture finding is the right one.

**Which is right.** On the number of blockers, variant 1: there are two (C-001 and C-002). On labelling, variant 2's split is better. Its "MAJOR, not blocking" for the fixture finding matches my Medium grade; variant 1's "MINOR" understates the label but agrees it does not block.

**Plan defect:** no (a difference between the cards). No grade. Both verdicts are FAIL.

#### A-001

**QUALIFY.** Auditing Task 3 is right, but its findings are conditional.
- It is not one of the five deliverables (source:13-17). It is derived from the risk line "the installer must not delete a plugin a user may want" (source:9) and from source:22.
- Without it, the next run with Ponytail or TypeSafe on rewrites the catalog without the entry (installer:509-513, 529-531). Whether Claude Code then stops loading the pinned copy rests on documentation not checked on a machine (plan:21).
- If the coordinator drops Task 3, C-003, C-004, E-1 and E-3 fall away, and plan:15 ("keeps loading"), plan:115, plan:119 and plan:137 must change too.

#### A-002

**QUALIFY.** The repair is safe, but it is more than moving one test.
- The constant at tests:173 is read only at tests:193, 896 and 956. All three sit in tests that Task 1 replaces or removes once the test at tests:905 goes too. So no other test breaks because the constant is gone.
- The advice block (installer:486-504) then sits untested until Task 2 deletes it. That is harmless inside one change.
- The repair must also update plan:45 and plan:71, move the test-name search of plan:65 into Task 1 (plan:23 requires it before removal), and adjust plan:76. Otherwise Task 2's "before" search for that name finds nothing.

#### E-1

**Real defect: yes.** plan:89 keeps any on-disk entry whose id is a key of `enabledPlugins`, and the installer adds that key for every shipped default (installer:271-277). So after this change, dropping a catalog entry in a later release no longer removes it for anyone who has the key. That applies to every future pin, but plan:21 presents Task 3 only as protection for this one plugin. The approver should be told. The same rule also keeps a hand-added entry, which is wider than the guide sentence planned at plan:119 ("an entry of a plugin that an earlier version shipped").

It is not a safety blocker: a release can still replace a bad pin by shipping the same name at a new commit (the shipped entry wins, plan:89), and the user can delete the key. A narrower rule (a short list of retired names) would avoid it, at the price of the "names no plugin" check (plan:102).

**Grade: Medium** (plan:21 and plan:89).

#### E-2

**Real defect: no.** At run time the user is told nothing; the guide holds both removal commands (plan:115). That is what the source asks: code that exists only for this plugin is removed (source:14) and the guide keeps the commands (source:15). The new changelog entry says the line is gone (plan:137).

#### E-3

**Real defect: no.** Keeping the entry for `false` is deliberate (plan:89, plan:94). A plugin the user switched off is still a copy the user has, and they may switch it on again (source:9, source:22). It causes no install or update command (installer:460 builds the wanted list from shipped defaults only). The guide tells the user that deleting the key drops the entry (plan:115, subject to C-004).

#### E-4

**Real defect: no.** A case-insensitive search for the hyphen, underscore, space and joined spellings and for `Lum1104`, outside `.dev` and `.claude-audit`, found hits only in the files the plan already names (defaults file, installer, tests, guide, CHANGELOG.md) and in release test records under docs/testing/. The search respects gitignore, so the local `.claude/` copies were not searched; the plan never stages them (plan:29). The closing search (plan:140) is weak for underscore names, but plan:52 and plan:102 search `understand` in the three code files.

#### E-5

**Real defect: no.** tests:774 asserts that no command holds `Lum1104`. After the change it still passes and still guards something the source wants: no install of the plugin (source:21). It does not write the plugin's name, so plan:26 and plan:140 are not broken.

#### E-6

**Real defect: yes, wording only.** plan:24 says changed tests must fail before the product edit, but the `legacy-tool` test of plan:43 passes on today's code, because nothing ships that id. A test that protects behaviour to be kept is expected to pass both times. The check that matters, plan:51, correctly asks for only the two new tests to fail.

**Grade: Note** (plan:24).

#### Count

Blocking: 2 (C-001, C-002). Medium: 5 (C-003, C-004, C-005, C-006, E-1). Note: 2 (C-008, E-6).

### Variant 2 Advocate (reviewer-2-card, sonnet)

### Round 1: advocate for variant 2

Files meant by the short names below (all under `/home/coder/workspaces/worktrees/IronClaude/issue-1766`):

- "plan": `.dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md`
- "source": `source.md` in the same folder
- "installer": `src/superclaude/cli/install_user_setup.py`
- "test file": `tests/cli/test_install_user_setup.py`
- "defaults": `src/superclaude/cli/user_settings_defaults.json`

#### Strengths of variant 2 and weaknesses of variant 1

Strengths of variant 2:

- It grades by consequence: it separates the one blocker from a real but non-blocking weakness (Medium) and from wording matters (Note).
- On the shared blocker it gives the second half of the cause (the removed constant the kept test still reads), not only the first.
- It says what it checked.

Weaknesses of variant 1:

- It labels four findings of very different weight all "MINOR", so a reader cannot tell a real gap (the guide sentence, the missing searches) from a harmless note.
- It has no short write-up per finding and no record of what it did check, only what it did not.

Weakness of variant 2 that I concede up front: it missed a second blocker that variant 1 found (C-002, the wrong read count in Task 2's acceptance check). It also raised no finding for C-004, C-005 and C-006. On coverage of real defects, variant 1 is the better card.

#### S-001

Steelman of variant 1: three opening lines and a findings block are all a merging step needs. Prose per finding repeats the block, and variant 1's opening lines carry something variant 2 lacks: how its findings relate to the first-pass card.

Verdict: a matter of form. Variant 2 is a little easier to audit because it states what was checked and puts the grade word on each claim. Both cards say what was not checked.

Grade: not a defect of the plan.

#### C-001

Steelman of variant 1: the shortest proof of the failure is one line. With the plugin gone from the defaults the advice still prints, so test file line 944 fails. Nothing more is needed to block.

Verdict: both cards are right, and variant 2 is more complete.

- Without the default entry the new id is never in `wanted` (installer line 460), so it is never in `stale` (installer lines 478 to 485). The condition at installer lines 492 to 496 is then true even when the pinned copy is recorded at the wrong commit. Test file line 944 asserts that no advice is printed there, so it fails.
- Task 1 also removes the constant at test file line 173 (plan line 41), and the kept test reads it at test file line 956. That is a second failure waiting behind the first.
- Plan line 45 says Task 1 does not touch the test, and plan line 53 requires every test to pass. Both cannot hold.

One thing neither card says about the repair: plan line 65 saves a search for the removed test name in Task 2, and plan lines 71 and 76 remove and check it there. Moving the removal into Task 1 must move that search too (plan line 23 requires it before the removal) and adjust lines 71 and 76.

Grade: Blocking. Rests on plan lines 45 and 53 (a named decision and an acceptance check).

#### C-002

Steelman of variant 2 (it raised nothing): "the two places" could be read loosely as the two lines that together do the carry-over, installer lines 274 and 276, and an implementer would see the carry-over still works.

Verdict: variant 1 is right. The loose reading does not survive the check as written.

- Installer line 274 is the only read of `_RENAMED_PLUGINS` inside `apply_settings_defaults`. Line 276 reads `current.get(old_id)`, not the map.
- My search of all Python files finds the map at installer lines 51 (definition), 274 and 490, and test file line 168. Line 490 is removed by this task.
- So the saved search of plan line 76 can show one read in `apply_settings_defaults`, never two. Plan line 69 ("lines 274 and 276 that read the map stay") is false in the same way.
- The plan's own grounding file says the map is read at lines 274 and 490 (`artifacts/codegraph-grounding.md` line 30).

Grade: Blocking. Rests on plan line 76 (an acceptance check with a wrong quoted number), with line 69.

<!-- C-001 -->

<!-- C-002 -->

#### C-003

Steelman of variant 1: this is a fixture detail. The implementer finds it at once, because the plan's third test (no key, plan line 95) cannot pass after the edit unless the catalog is rewritten, and plan line 100 catches keep tests that pass too early. So "MINOR" is fair, and the quiet second run also needs install records.

Verdict: the defect is real and both describe it correctly. Variant 2's label (Medium) is the right one under the grading rule; variant 1 adds a detail that variant 2 missed.

- The catalog is written only when a shipped pinned plugin is wanted (installer line 509). With only `legacy-tool@ironclaude` on, nothing is written, so both keep tests (plan lines 93 and 94) pass before the edit and test nothing.
- Variant 1's addition is correct: once a shipped pinned plugin is on, the fake `claude` writes no records, so a second run repeats the marketplace add and the install (installer lines 525 to 528 and 545 to 549). Plan line 93 ("a second run runs no command") then needs `known_marketplaces.json` and `installed_plugins.json` in the fixture, as the helper at test file lines 968 to 986 does.
- The plan text does not forbid a good fixture, and plan line 100 stays the same after the fix.

Grade: Medium. Rests on plan lines 91 to 95 (test description); no acceptance check changes.

#### C-004

Steelman of variant 2 (it raised nothing): the sentence is true on the default setup, where Ponytail and TypeSafe are on and `claude` is present. Turning both off is unusual, and without `claude` nothing loads any plugin.

Verdict: variant 1 is right. The sentence is stated without condition and is not always true.

- Installer lines 451 and 452 return early when `claude` is not found.
- Installer line 509 skips the catalog write when no shipped pinned plugin is on.
- In both cases the next install does not drop the kept entry, against plan line 115 ("makes the next install drop the kept catalog entry").

The harm is small (a leftover catalog entry that no settings key names), and no acceptance check reads the sentence (plan lines 122 to 125).

Grade: Medium. Rests on plan line 115.

#### C-005

Steelman of variant 2 (it raised nothing): the hyphen search finds every place the plugin id is used. The underscore names are private to one test file, and a leftover would fail the tests or be seen in review.

Verdict: variant 1 is right.

- Plan line 23 requires a saved search for each name before a function or test is removed.
- Task 1 removes `UNDERSTAND_ANYTHING_SHA` and three tests, and saves only the search of plan line 37, which is fixed-text `understand-anything`. It cannot match any of those underscore names.
- This has a real cost here: a search for the constant would have shown test file line 956 and so exposed C-001's second half.

One correction to variant 1's fix: the pattern `understand[-_]anything` needs `git grep -E`, not the `-F` that plan lines 23 and 37 use. The closing search of plan line 140 has the same blind spot.

Grade: Medium. Rests on plan line 37 against line 23; line 50 (the saved output exists) is still met.

#### C-006

Steelman of variant 2 (it raised nothing): after Task 2 no message can name a held entry. `install_plugins` builds its messages only from wanted and failed names (installer lines 533 and 588 to 593), and a held entry is never wanted. The one line that did name it is the advice block being removed. Plan line 78 pins the three messages with nothing appended.

Verdict: variant 1 is right that no new test reads the message (plan lines 43 and 93 to 97 check values, files and commands). The risk is small for the reason in the steelman, but source line 22 is an acceptance check with two halves and only one half gets a test. Plan line 144 will ask for evidence of the second half and there is only code reading.

Grade: Medium (close to Note). Rests on plan line 43; source line 22 itself does not change.

#### C-007

Steelman of variant 1 (it raised nothing): a missing row in the review's own coverage table is not a fault of the plan.

Verdict: the fact is right. The matrix's last row cites source line 29 (`artifacts/reflect-1/artifacts/coverage-matrix.json` lines 161 and 162) and has none for source lines 31 to 33. But variant 1 is right in effect: the ban on parallel work is about scheduling, and no text of the plan would change. I withdraw it as a plan finding.

Grade: not a defect of the plan (it is a gap in the review record).

#### C-008

Steelman of variant 1: the source's own deliverable (source line 16) demands an entry that names the change, so any sensible reading of source line 23 allows it. Plan line 140 already lists the new entry as an allowed hit. Nothing needs doing.

Verdict: the two cards agree on substance. The plan handles it correctly (plan lines 136, 137 and 140). What is missing is one sentence saying that the plan widens the source's "released changelog lines" on purpose.

Grade: Note. Rests on plan line 140.

#### X-001

Steelman of variant 1: two blockers, the rest minor. For the verdict and the fix pass only the split between blocking and not blocking matters.

Verdict: variant 1 is right on the count: there are two blockers (C-001 and C-002), not one. Variant 2 is right on the labels: the fixture finding is a real weakness (Medium), not wording, and variant 1's "MINOR" hides the difference between Medium and Note.

Grade: not a separate defect.

<!-- C-004 -->

<!-- C-005 -->

<!-- C-006 -->

<!-- C-007 -->

<!-- C-008 -->

<!-- X-001 -->

#### A-001

Answer: QUALIFY.

Reason: auditing Task 3 is right, because it is in the plan under review, but it is an open point awaiting approval (plan line 21). The Task 3 findings (C-003, and C-004 about its guide sentence) and E-1 and E-3 apply only if it is approved. The two blockers do not depend on it.

Dropping Task 3 is not a clean cut: plan lines 115, 119, 137 and 144 rely on the kept entry or on the open point, and the source's demand that a user's copy is not deleted and its entry is left as it is (source lines 9 and 22) would need checking again. A revised plan would have to be reviewed for that.

#### A-002

Answer: ACCEPT.

Reason: I checked both halves.

- The constant of test file line 173 is read only at lines 193 (in the test Task 1 replaces), 896 (in the test Task 1 removes) and 956 (in the both-copies test). Once that test goes too, nothing else reads it.
- Between the tasks the advice block still runs without error, because the second entry of `_RENAMED_PLUGINS` is only removed in Task 2 (installer lines 489 and 490). It is untested for that short span and Task 2 removes it (plan line 70).
- The other Task 1 edits do not break other tests: with the plugin's opt-out line removed, `test_settings_defaults_carry_old_ponytail_opt_out` still sees commands from the official plugins and no catalog folder (test file lines 351 to 354).

This rests on reading the code; no test was run.

<!-- A-002 -->

#### E-1

Verdict: real.

- Plan line 89 keeps an on-disk entry when the shipped catalog lacks its name and the settings hold its key with any value.
- `apply_settings_defaults` writes the key of every shipped default into the user's settings (installer lines 271 to 277).
- So when a later release drops a pin, for example because the pinned commit turns out bad, every user who ran the earlier release keeps the old entry. Dropping the pin no longer retires the plugin; that release would have to add code for it.

Plan line 21, the text the coordinator approves, explains why the entry is kept and not what this gives up. The behaviour is defensible for this part (plan line 20: never switch off a user's copy), and I know of no release that plans to drop another pin, so it is not a safety break by this plan.

Grade: Medium. Rests on plan line 21 (and line 89). It would become Blocking only if the coordinator's approval changed once told.

#### E-2

Verdict: not a defect. The installer says nothing, on purpose: the advice code exists only for this plugin, so source deliverable 2 (source line 14) removes it. The user is told in the guide's removal paragraph (plan line 115, which keeps the removal commands) and in the changelog entry, which says the printed line is gone and that the guide names the commands (plan line 137). The old advice to run the command only after the installer printed its line (`docs/getting-started/installation.md` lines 488 to 490) rightly goes with the line.

#### E-3

Verdict: not a defect. It is on purpose (plan line 89 "whatever its value", plan line 94). A user who switched the plugin off can switch it on again, which would fail if the entry were gone. The kept entry is never installed or updated (plan line 89) and the value stays `false` (plan line 20).

#### E-4

Verdict: not a defect for files outside the five. I searched the repository without regard to case, outside `.dev` and `.claude-audit`, for the name with a hyphen, underscore, space, dot or nothing between the words, and for `Lum1104`. Hits are only in `CHANGELOG.md`, the installation guide, the release test records under `docs/testing/`, the installer, the defaults and the test file. A separate look at `.github/` and `.claude/settings.json` found nothing. The narrow closing search inside the five files is the matter of C-005.

#### E-5

Verdict: not a defect. Test file line 774 asserts that no command mentions `Lum1104`. It stays true and still guards something: the installer never adds that marketplace. It does not write the plugin's name, so plan lines 26 and 140 hold, and source line 23 is about the plugin name.

#### E-6

Verdict: real, wording only. Plan line 24 says changed tests must fail before the product edit. The `legacy-tool` test (plan line 43), the test removals (plan line 44) and Task 3's three guard tests (plan lines 95 to 97, with a shipped plugin on) pass before the edit by design. The acceptance checks are already exact about which tests must fail (plan lines 51 and 100), so nothing an implementer must show changes.

Grade: Note. Rests on plan line 24.

<!-- E-2 -->

<!-- E-3 -->

<!-- E-4 -->

<!-- E-5 -->

<!-- E-6 -->

#### Count

- Blocking: 2 (C-001, C-002).
- Medium: 5 (C-003, C-004, C-005, C-006, E-1).
- Note: 2 (C-008, E-6).
- Not a defect of the plan: S-001, C-007, X-001, E-2, E-3, E-4, E-5.

Not checked: no test or installer was run, and the statement about how Claude Code treats a plugin its marketplace no longer lists (plan line 21) was not verified on a machine or against the documentation.

## Round 2: Rebuttals

### Variant 1 Rebuttal (fresh advocate, sonnet)

### Round 2: advocate for variant 1

Short names used below (all under /home/coder/workspaces/worktrees/IronClaude/issue-1766):
- "plan": .dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md
- "installer": src/superclaude/cli/install_user_setup.py
- "tests": tests/cli/test_install_user_setup.py
- "defaults": src/superclaude/cli/user_settings_defaults.json
- "guide": docs/getting-started/installation.md

No test and no installer was run. The only program run on the code was `ruff` (the code style checker) in its read-only mode.

#### Positions

**S-001 (card layout).** HOLD. No plan defect. The other advocate agrees variant 2's write-up is slightly easier to audit; nothing in the plan depends on it.

**C-001 (the kept two-copies test cannot pass after Task 1).** HOLD, Blocking. The other advocate's added step is right and matches my Round 1: moving the test removal into Task 1 also moves the name search of plan line 65 there, and changes plan lines 45, 71 and 76.

**C-002 (wrong read count in Task 2's check).** HOLD, Blocking. The other advocate conceded that variant 2 missed it and reached the same grade from its own search. Tested again below.

**C-003 (the two "keep" tests can pass before the edit).** HOLD, Medium. Tested below.

**C-004 (the guide sentence about dropping the kept entry is not always true).** HOLD, Medium. Installer lines 451-452 and 509 confirm both cases. The other advocate added nothing against it.

**C-005 (Task 1 saves no search for the underscore names it removes).** CONCEDE the correction to variant 1's repair: the pattern `understand[-_]anything` does nothing with the fixed-text option `-F` that plan lines 23 and 37 use. The defect and the Medium grade stand. The better repair is what plan line 23 already asks: one saved search per removed name (`UNDERSTAND_ANYTHING_SHA` and the three removed tests), as Task 2 does at plan line 65. I do not agree that the closing search of plan line 140 has an equally serious blind spot: plan lines 52 and 102 search the shorter word `understand` in the three code files.

**C-006 (no test reads the installer's message).** HOLD, Medium, as the weakest of the Mediums. Tested below.

**C-007 (the review's own coverage table lacks a row).** HOLD. Not a plan defect. The other advocate withdrew it.

**C-008 (changelog check against the required new entry).** HOLD, Note. Plan line 140 already allows the new entry.

**X-001 (number of blockers and labels).** HOLD. Two blockers; variant 2's split of the rest into Medium and Note is the better labelling. The other advocate's criticism of variant 1's flat "MINOR" labels is fair and I accept it.

**A-001 (Task 3 findings assume Task 3 is approved).** HOLD (qualify). I accept the other advocate's extra plan lines: dropping Task 3 would touch plan lines 15, 115, 119, 137 and 144, not one task only.

**A-002 (the repair of C-001 is safe).** CHANGE from "qualify" to plain agreement that it is safe, with the same follow-on edits listed under C-001. I checked again: the constant at tests line 173 is read only at lines 193, 896 and 956, all inside tests that are replaced or removed.

#### Grade tests

##### a. C-003: should it be Blocking?

**Strongest case for Blocking.** Plan line 100 is an acceptance check: the saved run must show "the two keep tests failing". Plan lines 93-94 describe the settings only as holding `legacy-tool@ironclaude`. Built literally, no shipped pinned plugin is on, installer line 509 skips the catalog write, the on-disk file is left alone, and both keep tests pass on today's code. The required red run does not exist.

**Why it stays Medium.** The check can be met without changing any plan text. Lines 93-95 list what the fixture holds; they do not say the settings hold nothing else. Turning `ponytail@ironclaude` on (with its install records) fits the description, and then both keep tests fail on today's code, because installer line 513 overwrites the file with the shipped catalog. The plan also forces the builder to notice: with the bare fixture, the test of plan line 95 ("the file equals the shipped catalog") fails even after the edit, so plan line 101 ("every test passes") cannot be met until a shipped plugin is turned on. Adding one sentence about the fixture changes no decision, behaviour, check or number.

**Decision: Medium** (plan lines 91-95; checked by lines 100-101). The sentence worth adding: every Task 3 fixture turns on a shipped pinned plugin and has its install record and the registered marketplace.

##### b. C-002: a check that cannot pass, or wording a builder reads through?

**Strongest case against Blocking.** The intent of plan line 76 is "the rename list is still used", and plan line 77 proves that by behaviour. "Two places" points at the two lines of the rename (274 and 276). A sensible builder ticks it.

**Why it stays Blocking.** Line 76 says what the saved search output must show: `_RENAMED_PLUGINS` "still read at the two places in `apply_settings_defaults`". A search for that name after the edit shows installer line 51 (the definition, outside the function), line 274 (the one read inside it) and tests line 168. Line 276 does not contain the name. Whoever compares the output with the check must either record it as not met or pretend a second read exists. The grading rule says a wrong number used in an acceptance check blocks even when nothing else changes. The repair is small ("at its one read in `apply_settings_defaults`", and line 69 with it), but the size of the repair does not set the grade.

**Decision: Blocking** (plan line 76, with line 69).

##### c. E-1: does the unstated consequence change a named decision?

The consequence: after Task 3, a later release can no longer withdraw a pinned plugin by dropping its catalog entry, because every user's settings hold the key.

**Strongest case for Blocking.** Plan line 21 is the whole text the coordinator approves. It gives the reason for keeping the entry and not the price. These plugins run code with the user's permissions (guide line 509 says this of Ponytail), so losing one way to withdraw a bad pin is more than a detail, and the coordinator might decide differently.

**Why it stays Medium.** Writing the consequence into line 21 changes no decision, behaviour, check or number in the plan. Whether the coordinator's answer would change is not known and nothing suggests it would. No withdrawal of another pin is planned. A release can still replace a bad pin by shipping the same name at a new commit, since the shipped entry wins (plan line 89). Nothing is lost or exposed by following the plan.

**Decision: Medium** (plan lines 21 and 89). The consequence should still be put in front of the coordinator with the approval request.

##### d. C-006: Medium or Note?

**Strongest case for Note or less.** After Task 2 no code path can name a held entry: the install messages are built from wanted and failed plugins only, a held entry is never wanted, and `apply_settings_defaults` lists only keys it added. Plan line 78 is a check that pins all three install messages with nothing appended, and the existing test at tests line 866 already asserts one of them word for word.

**Why Medium.** A Note is a fault of form only. A missing assertion for half of a source acceptance check ("says nothing false about it", source.md line 22) is a gap in substance, however small. It never blocks.

**Decision: Medium, low end** (plan lines 43 and 78).

#### Missed by both

Two small faults that neither Round 1 text raised:

1. **Plan line 124 says what to count in a way that does not give the plan's own total.** It asks for "top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces". The defaults file has 14 top-level keys besides the catalog (10 plain settings plus `env`, `modelSettings`, `enabledPlugins` and `extraKnownMarketplaces`; defaults lines 2-52). Added up literally that is 14 + 3 + 5 + 8 + 1 = 31, not 27. Guide line 666 counts only the 10 plain settings. The number the guide must say is right, so this is a **Note**: line 124 should say "plain top-level keys".
2. **The installer's own description at the top of the file goes stale.** Installer lines 17-20 say the written catalog is the defaults' catalog and "each entry pins a commit, so a plugin changes only when a release changes the pin". After Task 3 the file can also hold kept entries that are not in the defaults, including hand-added ones that need not be pinned. No task says to update these lines, although the file is in scope (plan line 19). **Note.**

Checked and found sound (so no finding):

- **Plan Task 2 line numbers.** Installer 53, 274, 276, 486-504, 555, 591 and 593 are exactly what the plan says.
- **Plan Task 1 line numbers.** Tests 157-159, 173, 178, 341, 357, 778, 793-802, 870 and 905 are exact. Defaults line 41 and lines 80-90 are exact.
- **Other quoted lines.** Guide 451-490, 509-523, 666, 690 and 695; CHANGELOG.md 42-48 and 44-46; installer 513, 529-531 and 714.
- **Plan line 117, "27 entries, of them 8 plugins".** Correct and checkable: 10 plain settings, 3 `env` names, 5 `modelSettings` models, 8 plugins after Task 1, 1 marketplace. Guide line 666 says 28 and 9, which matches the file today.
- **Plan line 76, "no hit left".** `both_on`, `pinned_ua` and `old_ua` occur only in installer lines 489-593 (searched the repository without `.dev`, `.claude-audit`, `.git`, `.venv` and caches; the only other match is the code-index database file).
- **Plan line 140, the closing search.** The hyphen spelling in CHANGELOG.md is only on lines 42 and 44-46, all retitled or removed by plan line 136. In the guide it is only on lines 451-487, 690 and 695, all covered by Task 4. The other hits are release test records under docs/testing/ and the three code files the tasks change.
- **Files the plan does not name.** PROJECT_INDEX.md and tests/unit/test_cli_install.py name the defaults file only, not the plugin. No other file under src, scripts, docker or .github reads the default plugin list.
- **Tests that could break.** I read tests lines 989-1301: none depends on the third pinned plugin. With Task 3, the existing test where the catalog folder is a plain file (tests line 1239) still works as long as an unreadable catalog gives no kept entry, which plan line 89 requires. Three other test files read CHANGELOG.md (tests/docs/test_post_release_docs.py, tests/commands/test_worktrees_command.py, tests/pr_submit/test_conflict_sync_protocol.py) and look for other entries.
- **Plan line 104, format check.** Both Python files pass `ruff format --check` and `ruff check` today (ruff 0.17.7 from the system path; the repository's wrapper script was not used).

Not checked: whether `make lint` (required by plan line 143; it also runs an architecture check) and `make verify-sync` pass today; how Claude Code treats a plugin its marketplace no longer lists (plan line 21).

#### Final grades

**Blocking (2)**

1. C-001: Task 1 keeps a test that must fail once the plugin leaves the defaults, yet requires every test to pass. Plan lines 45 and 53.
2. C-002: Task 2's check expects two reads of the rename list inside `apply_settings_defaults`; there is one. Plan line 76 (and line 69).

**Medium (5)**

3. C-003: the Task 3 fixtures do not say a shipped pinned plugin must be on. Plan lines 91-95.
4. C-004: "deleting the key makes the next install drop the kept entry" is untrue when Ponytail and TypeSafe are both off or `claude` is missing. Plan line 115.
5. C-005: Task 1 saves no search for the underscore names it removes. Plan line 37 against line 23.
6. C-006: no test reads the installer's message for a held entry. Plan lines 43 and 78.
7. E-1: the coordinator is not told that a release can no longer withdraw a pin by dropping it. Plan lines 21 and 89.

**Note (4)**

8. C-008: the plan widens the source's "released changelog lines" without saying so. Plan line 140.
9. E-6: "changed tests must fail first" is not true of the guard tests, which pass before the edit by design. Plan line 24.
10. The list of things to count does not add up to 27 as worded. Plan line 124.
11. The installer's top description of the catalog goes stale after Task 3 and no task updates it. Plan line 89.

**Not plan defects:** S-001, C-007, X-001, and the extra points E-2 (no message about two copies), E-3 (entry kept for `false`), E-4 (other spellings in other files) and E-5 (the `Lum1104` assertion that stays).

### Variant 2 Rebuttal (fresh advocate, sonnet)

### Round 2: advocate for variant 2

Short names (all under `/home/coder/workspaces/worktrees/IronClaude/issue-1766`): "plan" and "source" are the plan file and `source.md` in `.dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/`; "installer" is `src/superclaude/cli/install_user_setup.py`; "tests" is `tests/cli/test_install_user_setup.py`; "defaults" is `src/superclaude/cli/user_settings_defaults.json`; "guide" is `docs/getting-started/installation.md`. No test or installer was run and git was not used. The only programs run on the code were `ruff check --no-cache` and `ruff format --check --no-cache` (the style checker, read-only).

#### Positions

**S-001 (card layout).** HOLD. A matter of form, not a plan defect. The other advocate and I agree.

**C-001 (the kept two-copies test cannot pass after Task 1).** HOLD, Blocking (plan lines 45 and 53). The moved removal also moves the name search of plan line 65 and changes lines 71 and 76, as both texts now say.

**C-002 (wrong read count in Task 2's check).** CONCEDE that my card missed it. HOLD, Blocking (plan line 76, with line 69).

**C-003 (the two "keep" tests can pass before the edit).** HOLD, Medium.

**C-004 (the guide sentence about dropping the kept entry is not always true).** CONCEDE that my card missed it. HOLD, Medium (installer lines 451-452 and 509).

**C-005 (Task 1 saves no search for the underscore names it removes).** CONCEDE both the miss and the other advocate's correction of my Round 1 claim about plan line 140: lines 52 and 102 search the shorter word `understand` in the three code files, so no comparable blind spot remains there. One saved search per removed name (plan line 23) is the better repair. Medium stands.

**C-006 (no test reads the installer's message).** CONCEDE that my card missed it. HOLD, Medium, but my Round 1 reason "there is only code reading" was wrong: see grade test d.

**C-007 (the review's own coverage table lacks a row).** CONCEDE, as in Round 1. The criticism that my card's finding is about the review record and not the plan is right.

**C-008 (changelog check against the required new entry).** CHANGE from Note to no plan defect. Source line 16 demands the entry and plan line 140 names it as an allowed hit, so there is no plan text to correct. My card's "literal source compliance is impossible" is about the source's wording, not the plan.

**X-001 (number of blockers and labels).** CONCEDE the count: two blockers, not the one my card reported. HOLD that splitting the rest into Medium and Note is the better labelling.

**A-001 (Task 3 findings assume Task 3 is approved).** CHANGE: still qualified, and I accept that plan line 15 ("keeps loading") must be added to the lines I listed (115, 119, 137, 144).

**A-002 (the repair of C-001 is safe).** HOLD. The other advocate now agrees. The constant at tests line 173 is read only at lines 193, 896 and 956.

#### Grade tests

##### a. C-003: keep-test fixtures

**Strongest argument against "Medium".** The other advocate's way out needs the builder to add something the plan never says. Plan lines 91-95 spell out the fixture (the made-up id, the on-disk catalog, the settings value), and built from that, both keep tests pass on today's code, so the check of plan line 100 ("shows the two keep tests failing") fails.

**Decision: Medium** (plan lines 91-95). The plan lists what the fixture holds, not that it holds nothing else, so line 100 can be met with no change to the plan. A bare fixture cannot slip through: the tests of lines 95 and 96 then fail even after the edit (nothing is wanted, so installer line 509 skips the write), which breaks line 101. Correcting the text adds setup detail and changes no decision, behaviour, check or number.

##### b. C-002: "two places"

**Strongest argument against "Blocking".** Nothing a builder does depends on the count. Plan line 77 proves the rename still works, and changing "two" to "one" changes no line of code.

**Decision: Blocking** (plan line 76, with line 69). The rule names acceptance checks and quoted numbers. This check says what a saved search must show, and it cannot show it: inside `apply_settings_defaults` the name `_RENAMED_PLUGINS` stands only on installer line 274. Line 276 reads `current.get(old_id)`. A reviewer comparing output with the check must mark it unmet. The one-word repair does not lower the grade.

##### c. E-1: a release can no longer withdraw a pin by dropping it

**Strongest argument against "Medium".** Plan line 21 is the named decision put up for approval, and it leaves out what is given up. The loss is also larger than the other advocate says. Their fallback, "A release can still replace a bad pin by shipping the same name at a new commit", works only while the plugin stays a default. The installer updates only names in `wanted`, which comes from the defaults' `enabledPlugins` (installer line 460; `stale` at lines 478-485; update commands at lines 550-553). For a plugin dropped from the defaults, a replacement catalog entry is written but the installer never updates the installed copy. The second fallback, deleting the key, is subject to C-004.

**Decision: Medium** (plan lines 21 and 89). Writing the consequence into line 21 changes no decision, behaviour, check or number. Following this plan loses and exposes nothing: the one entry it keeps today is the same pinned commit, and a user can still set the key to `false`. A later release that must retire a bad pin can keep it as a default at a safe commit or ship removal code. The approval request should say so. Related fact: line 89 has no "is it installed" condition, so the entry is kept even where the key is set and no copy exists.

##### d. C-006: no test reads the message for a held entry

**Strongest argument against "Medium".** Both Round 1 texts said half of source check 2 rests on reading code. That overstates it. Plan line 78 is an acceptance check that fixes all three `install_plugins` messages with nothing appended, plan line 76 saves a search showing the advice code is gone, and `apply_settings_defaults` names only keys it added (installer lines 277 and 304), so a held key cannot be named. What is left is an optional extra assertion, which points to Note.

**Decision: Medium, the weakest one** (plan lines 43 and 78). Source line 22 is covered for this release, but no test would catch a message about a held entry added later. A missing test assertion is not wording or form, so it is not a Note.

#### Missed by both

##### The other advocate's items

1. **Plan line 124 counting recipe does not add to 27: CONFIRMED.** Defaults has 14 top-level keys besides the catalog (10 plain ones on lines 2-11, then `env` line 12, `modelSettings` line 17, `enabledPlugins` line 34, `extraKnownMarketplaces` line 45), so 14+3+5+8+1 = 31. It stays a Note and not a literal-reading blocker like C-002: no number is quoted, and "top-level keys" is the guide's own term for the 10 plain ones (guide line 666).
2. **Installer description goes stale after Task 3: CONFIRMED.** Installer lines 17-20 say the written catalog is the defaults' catalog and every entry pins a commit. Plan lines 89 and 119 add kept entries; no task edits these lines. Note.
3. **Task 2 line numbers: CONFIRMED.** Installer line 53 (the map entry), 274, 276, 486-504 (comment and block), 555, 591, 593.
4. **Task 1 line numbers: CONFIRMED.** Tests lines 157-159, 173, 178, 341, 357, 778, 793-802, 870, 905; defaults line 41 and lines 80-90.
5. **Other quoted lines: CONFIRMED.** Guide 451-490, 509-523, 666, 690, 695; CHANGELOG.md 42-48 with the plugin bullets on 44-46; installer 513, 529-531, 714.
6. **"27 entries, of them 8 plugins": CONFIRMED.** 10+3+5+8+1 = 27. Guide line 666 says 28 and 9 today, matching defaults lines 35-43 (nine plugins).
7. **`both_on`, `pinned_ua`, `old_ua` only in installer lines 489-593: CONFIRMED** by a search outside `.dev` and `.claude-audit`. The removed test name appears only at tests line 905.
8. **Closing search of plan line 140: CONFIRMED.** Hyphen hits in CHANGELOG.md are lines 42 and 44-46; in the guide, lines 451-487, 690 and 695.
9. **Files the plan does not name: CONFIRMED.** PROJECT_INDEX.md line 83 and tests/unit/test_cli_install.py line 92 name the defaults file only.
10. **Tests that could break: CONFIRMED.** Tests lines 989-1301 use Ponytail, TypeSafe and Playwright only. In the test at line 1239 the catalog folder is a plain file, so reading under it fails and yields no kept entry. CHANGELOG.md is read by tests/docs/test_post_release_docs.py line 20, tests/commands/test_worktrees_command.py line 282 and tests/pr_submit/test_conflict_sync_protocol.py line 115, each for other entries.
11. **Format check: CONFIRMED.** ruff 0.17.7: "All checks passed!" and "2 files already formatted".

##### Still missed

**N-1. The part 03 pin test is left out of the evidence for the pin.** Source line 24 says the browser download pin is unchanged, "shown by their tests". Plan line 142 runs `-k "odd_orca_output or playwright_browser"`. That does not match `test_playwright_installer_is_version_pinned` (tests line 1418), the test that asserts the download names one fixed version. Part 03 added it for that purpose (`.dev/tasks/done/TASK-WF-plan03PinnedPlug-20261225-195735/TASK-WF-plan03PinnedPlug-20261225-195735.md` line 73). Plan line 22 also omits it. The selected test `test_playwright_browser_installs_chromium_when_none` builds its expected value from `_PLAYWRIGHT_VERSION` (tests line 1407), so it would pass even if the value were `latest`. Medium, not Blocking: plan line 141 runs the whole file, so the pin test must still pass, and line 142's diff check shows the pin line unchanged. Repair: add `or version_pinned` to the filter and name the test on line 22.

Also checked, no finding: no file under `tests/` reads the installation guide, and no other file outside `.dev`, `.claude-audit` and `.claude` states the old plugin counts.

Not checked: `make lint` and `make verify-sync`; how Claude Code treats a plugin its marketplace no longer lists (plan line 21); whether the Coder project's upstream monitor (named in the comment at tests line 157) watches this plugin.

#### Final grades

**Blocking (2)**

1. C-001: Task 1 keeps a test that must fail once the plugin leaves the defaults, and requires every test to pass. Plan lines 45 and 53.
2. C-002: Task 2's check expects two reads of the rename list inside `apply_settings_defaults`; there is one. Plan line 76 (and line 69).

**Medium (6)**

3. C-003: the Task 3 fixtures do not say a shipped pinned plugin must be on, with its install record. Plan lines 91-95.
4. C-004: the planned guide sentence is untrue when Ponytail and TypeSafe are both off or `claude` is missing. Plan line 115.
5. C-005: Task 1 saves no search for the underscore names it removes. Plan line 37 against line 23.
6. C-006: no test reads the installer's message for a held entry. Plan lines 43 and 78.
7. E-1: the approver is not told that dropping a catalog entry no longer withdraws a pin. Plan lines 21 and 89.
8. N-1: the evidence run for the browser download pin leaves out the version pin test. Plan line 142 (and line 22).

**Note (3)**

9. E-6: "changed tests must fail first" is not true of the guard tests, which pass before the edit by design. Plan line 24.
10. The counting recipe is loose and literally adds to 31, not 27. Plan line 124.
11. The installer's description of the catalog goes stale and no task updates it. Plan line 89.

**Not plan defects:** S-001, C-007, C-008, X-001, E-2 (no message about two copies), E-3 (entry kept for `false`), E-4 (other spellings in other files), E-5 (the `Lum1104` assertion that stays).

## Round 2.5: Invariant Probe

16 items probed: 10 ADDRESSED and 6 UNADDRESSED (0 HIGH, 0 MEDIUM, 6 LOW). Table in invariant-probe.md.

No HIGH-severity UNADDRESSED invariant: convergence is not blocked.

## Scoring Matrix

"Plan" means `.dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md`; "source" means `source.md` beside it; "installer" means `src/superclaude/cli/install_user_setup.py`; "test file" means `tests/cli/test_install_user_setup.py`.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 2 (layout), no finding | 75% | Variant 2 says what it checked and puts the grade word on each claim. Both advocates: about the cards only, no finding on the plan. |
| C-001 | L2 | Both (same finding), Variant 2 more complete | 97% | Blocking (Decision). Plan line 45 keeps `test_both_copies_on_prints_how_to_remove_the_unpinned_one` in Task 1 and plan line 53 requires every test to pass. With the plugin out of the defaults the advice prints, so test file line 944 fails; the constant removed by plan line 41 is also read at test file line 956. Blind calibration 0.97 for both cards. Repair: Task 1 removes that test; the name search of plan line 65 moves to Task 1; plan lines 45, 71 and 76 change with it. |
| C-002 | L3 | Variant 1 | 95% | Blocking (Decision). Plan line 76 requires a saved search to show `_RENAMED_PLUGINS` "still read at the two places in `apply_settings_defaults`"; only installer line 274 reads it there (line 276 reads `current.get(old_id)`). Plan line 69 has the same error. Only Variant 1; conceded by the Variant 2 advocate; blind calibration 0.90; the fault-finder recounted (INV-007). |
| C-003 | L3 | Both (same finding), label of Variant 2 | 90% | Medium. Plan lines 91 to 97 do not say that the Task 3 test setup turns on a shipped pinned plugin with its install record and registered marketplace. Without it the two keep tests pass before the edit (installer line 509), against plan line 100. Tested for Blocking in Round 2 by both sides and by the fault-finder (INV-013): the check of plan line 100 can be met without a change to any check, and plan line 101 catches a bare setup. |
| C-004 | L3 | Variant 1 | 90% | Medium. Plan line 115 has the guide say that deleting the key "makes the next install drop the kept catalog entry". Not true when no shipped pinned plugin is on (installer line 509) or `claude` is absent (installer lines 451-452). Only Variant 1; conceded by the Variant 2 advocate. |
| C-005 | L2 | Variant 1, repair changed | 90% | Medium. Plan line 23 requires a saved search per removed name; Task 1 saves only the hyphen search of plan line 37, which cannot match `UNDERSTAND_ANYTHING_SHA` or the removed test names. Variant 1's repair pattern does not work with the fixed-text option (conceded); the repair is one saved search per removed name. |
| C-006 | L2 | Variant 1 | 80% | Medium, the weakest. Source line 22 asks that an install over a held entry "says nothing false about it"; no new test reads the returned message (plan lines 43, 93). Plan line 78 fixes the three messages, so the behaviour is right for this change. Repair: one assertion on the message in the test of plan line 43. |
| C-007 | L1 | No finding | 92% | Variant 2's F3 is true of this review's own coverage record and changes no text of the plan. Withdrawn by the Variant 2 advocate. Blind calibration 0.55. |
| C-008 | L1 | No finding on the plan | 85% | Source line 23 ("released changelog lines") and source line 16 (a new Unreleased entry) clash in the source; plan line 140 already names the new entry as an allowed hit. Variant 1 advocate: Note. Variant 2 advocate in Round 2: no plan defect. The judge records it as a Note for the pull request text, with no change to the plan. |
| X-001 | L1 | Variant 1 on the count, Variant 2 on the labels | 95% | Two blocking findings (C-001, C-002), not one. Splitting the rest into Medium and Note is the better labelling. Both FAIL verdicts stand. |
| A-001 | L2 | QUALIFY (both) | 88% | Task 3 is an open point that waits for the coordinator (plan line 21). C-003, C-004 and the pin-withdrawal point apply only if it is approved; the two blocking findings do not depend on it. Dropping Task 3 would touch plan lines 15, 115, 119, 137 and 144. |
| A-002 | L3 | ACCEPT (both, after Round 2) | 92% | The constant at test file line 173 is read only at lines 193, 896 and 956, all in tests that Task 1 replaces or removes once the both-copies test goes too. The advice block (installer lines 486-504) is untested until Task 2 removes it, with no error (INV-002, INV-011). |

Points outside the diff list, raised in the debate:

| Point | Level | Grade | Evidence Summary |
|-------|-------|-------|------------------|
| E-1, a pin can no longer be withdrawn by dropping it | L3 | Medium | Plan line 89 keeps an on-disk entry while the settings hold its key, and the installer adds the key of every shipped default (installer lines 271-277). A later release that drops a pin leaves the old entry with every user who has the key. Plan line 21, the text the coordinator approves, does not say so. Both advocates: Medium. The fault-finder (INV-004): the fallback "ship the same name at a new commit" does not work for a plugin dropped from the defaults, because plan line 41 requires catalog entries and default ids to match and the installer updates only wanted plugins (installer lines 460, 478-485). The approval text states the consequence without that fallback. |
| N-1, the version pin test is outside the evidence filter | L2 | Medium | Plan line 142 runs `-k "odd_orca_output or playwright_browser"`, which does not select `test_playwright_installer_is_version_pinned` (test file line 1418), and plan line 22 does not name it. Raised by the Variant 2 advocate in Round 2, confirmed by the judge against the test names and by the fault-finder (INV-014). The whole-file run of plan line 141 still runs it. Repair: add `or version_pinned` to the filter and name the test at plan lines 22 and 53. |
| Limits of the kept entry (INV-001, INV-005, INV-010) | L3 | Note | A deleted or damaged catalog file loses the kept entry; a copy switched on only in a project's settings is not protected; entries copied forward are not checked beyond a text name. All LOW in the fault-finder's own grading; they go into the wording of the open point at plan line 21. |
| Odd inputs in the Task 3 tests (INV-009) | L3 | Note | Plan line 89 covers a missing, unreadable or non-object catalog file; the tests of plan lines 93-97 exercise none of them. Folded into the repair of C-003 as one more test case. |
| E-6, "changed tests must fail first" | L1 | Note | Plan line 24 is not true of the guard tests, which pass before the edit by design (plan line 43); plan lines 51 and 100 already say which tests must fail. |
| Counting recipe | L1 | Note | Plan line 124 lists "top-level keys without the catalog", which read literally adds to 31; the 27 of plan line 117 is right (10 plain settings, 3, 5, 8, 1). |
| Installer description | L1 | Note | Installer lines 17-20 say every catalog entry comes from the defaults and pins a commit; after Task 3 that is no longer the whole truth and no task updates the lines. |
| E-2, E-3, E-4, E-5, INV-012 | L2 | No finding | No message about two copies is what the source asks (source line 14); keeping the entry for `false` is deliberate (plan lines 89, 94); no other file holds the name in another spelling; the `Lum1104` assertion at test file line 774 still guards something; turning on a shipped plugin in the Task 3 setup clashes with no rule. |

## Convergence Assessment

- Points resolved: 12 of 12 diff points. On 11 both advocates give the same answer; on C-008 they differ between Note and no finding, which changes no text of the plan, and the judge records a Note
- Alignment: 92% on grades (11 of 12), 100% on which findings block
- Threshold: 80%
- Taxonomy coverage: L1 4 points, L2 4 points, L3 4 points, all covered
- Status: CONVERGED (12 of 12 diff points resolved, no HIGH unaddressed probe item)
- Unresolved points: none
