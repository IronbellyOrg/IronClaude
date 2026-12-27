# Round 1: advocate for variant 1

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

## S-001

**Other card at its strongest.** Variant 2 states its scope up front (all five deliverables, the five source checks, task order, catalog handling, coverage matrix), and each claim starts with its grade word, so a merger can sort findings without re-reading.

**Which is right.** Both are usable: each has the same machine-readable findings block. Variant 2's grade words and scope line are a small gain. Variant 1 is shorter and says what it did not check.

**Plan defect:** no. No grade.

## C-001

**Other card at its strongest.** Variant 2 is more complete: the test cannot survive Task 1 for two reasons, the advice assertion and the removed constant. A repair that fixed only the first would still crash on the second.

**Which is right.** Both. The trace holds:
- The test stays in Task 1 (plan:45), yet every test must pass after it (plan:53).
- After the defaults edit, the list of plugins to install is built only from the shipped defaults (installer:460), so the plugin drops out of it, and the "installed at another commit" list stays empty (installer:478-485).
- The advice condition (installer:492-497) is then true once the test records the pinned copy at another commit (tests:942), so the assertion at tests:944 fails. This is the first failure variant 1 names.
- The constant removed by plan:41 is also read at tests:956 (variant 2's point).

**Grade: Blocking.** The acceptance check at plan:53 cannot pass; correcting it changes plan:45 and the order of the removals.

## C-002

**Other card at its strongest.** Variant 2 is silent, so the best case is the plan's own wording: the rename takes two lines, line 274 looks up the old id and line 276 applies it. A builder would see that the rename still works and tick the check. plan:77 already proves the behaviour with a test.

**Which is right.** Variant 1. The name `_RENAMED_PLUGINS` appears in the installer at lines 51 (definition), 274 and 490 only. Line 490 is removed by Task 2. Line 276 reads `current.get(old_id)`, the user's settings, not the map. The saved search the check names can show one read in `apply_settings_defaults` (installer:274) plus the test (tests:168), never two. The plan's own grounding file has it right: "read at lines 274 and 490" (artifacts/codegraph-grounding.md:30). The plan's error is in plan:76 and, in looser words, plan:69.

**Grade: Blocking.** A quoted number inside an acceptance check is wrong (plan:76). The repair is one word.

## C-003

**Other card at its strongest.** Variant 2 calls this Medium and not blocking, and that is the better label: the required failing run (plan:100) cannot happen if the fixture holds only the legacy key, yet the plan does not forbid turning on a shipped plugin.

**Which is right.** Both on substance. The catalog is written only when a shipped pinned plugin is on (installer:509-513). With only `legacy-tool@ironclaude` on, the two keep tests of plan:93-94 pass before the edit. Variant 1 adds one true detail that variant 2 lacks: with a shipped plugin on, a quiet second run (plan:93) also needs install records and a registered marketplace (installer:525-548), as `_pinned_home` sets up (tests:968-986).

One thing neither card says: with that bare fixture the tests of plan:95 to 97 ("the file equals the shipped catalog") would fail even after the edit, because nothing rewrites the file. So the builder cannot finish Task 3 without noticing and fixing the fixture (plan:101).

**Grade: Medium.** The fixture is under-specified (plan:91-97), but the checks at plan:100-101 catch it and stay as they are.

## C-004

**Other card at its strongest.** Variant 2 is silent. The defence would be: nearly every user has Ponytail or TypeSafe on, and a left-over entry in a catalog harms nothing.

**Which is right.** Variant 1. plan:115 requires the guide to say that deleting the key "makes the next install drop the kept catalog entry". The catalog is not rewritten when both shipped pinned plugins are off (installer:509), and the whole step returns early when the `claude` program is absent (installer:450-452). In both cases the sentence is false.

**Grade: Medium.** A required guide statement (plan:115) is untrue in a narrow case. No check or decision rests on it, and the left-over entry causes no install.

## C-005

**Other card at its strongest.** Variant 2 is silent, and the omission costs little: the plan names every removed test and the constant explicitly (plan:41-44), a leftover use of the constant fails the test run (plan:53), and plan:102 later searches the installer and test file for `understand`.

**Which is right.** Variant 1. plan:23 requires a search for the name of each removed line, function or test. plan:37 searches only the hyphen spelling, which does not match `UNDERSTAND_ANYTHING_SHA` (tests:173, 193, 896, 956) or the underscore test names (tests:178, 357, 870). That search would have shown the use at tests:956 that variant 2 found by another route.

**Grade: Medium.** The saved evidence breaks the plan's own rule (plan:23 against plan:37). The check at plan:50 only asks that the output be saved.

## C-006

**Other card at its strongest.** Variant 2 is silent, and reasonably so: after Task 2 the installer holds no text about the plugin, and plan:78 pins the three return texts with nothing appended, so nothing false can be said.

**Which is right.** Variant 1's observation is true: the new tests of plan:43 and plan:93 check commands, not the returned message, while source:22 asks that an install "says nothing false about it". The behaviour is correct by construction, so the gap is only that no test would catch a later message.

**Grade: Medium.** Half of a source acceptance check rests on reading the code (plan:78), and plan:144 asks for an evidence file for each check. Adding one assertion at plan:43 closes it.

## C-007

**Other card at its strongest.** The source's "No" to parallel work (source:31-33) carries a requirement, and a coverage record that omits it is incomplete.

**Which is right.** Variant 2 is correct that the matrix has no row for it (its last row, artifacts/reflect-1/artifacts/coverage-matrix.json:159-162, cites source:29). That is a gap in the review record. It is an order to whoever schedules the work, not something the plan builds, and the first-pass card said so (artifacts/reflect-1/reflection-card.yaml:17).

**Plan defect:** no. No grade.

## C-008

**Other card at its strongest.** Read literally, source:23 allows only released changelog lines, while source:16 requires a new Unreleased entry. A final check could be failed on the literal text unless someone says the new entry is allowed.

**Which is right.** Both see the same clash, and variant 1 is right that it is harmless. The plan already resolves it: plan:140 names the new part 13 entry as an allowed hit. Variant 2's wording "literal source compliance is impossible" is true of source:23, which the plan cannot edit.

**Grade: Note.** Nothing in the build changes. At most the pull request text could say the two readings differ.

## X-001

**Other card at its strongest.** Variant 2's three levels (one blocker, one "Medium", two "Note") carry more information than variant 1's "2 blocking, 4 MINOR", and its handling of the Task 3 fixture finding is the right one.

**Which is right.** On the number of blockers, variant 1: there are two (C-001 and C-002). On labelling, variant 2's split is better. Its "MAJOR, not blocking" for the fixture finding matches my Medium grade; variant 1's "MINOR" understates the label but agrees it does not block.

**Plan defect:** no (a difference between the cards). No grade. Both verdicts are FAIL.

## A-001

**QUALIFY.** Auditing Task 3 is right, but its findings are conditional.
- It is not one of the five deliverables (source:13-17). It is derived from the risk line "the installer must not delete a plugin a user may want" (source:9) and from source:22.
- Without it, the next run with Ponytail or TypeSafe on rewrites the catalog without the entry (installer:509-513, 529-531). Whether Claude Code then stops loading the pinned copy rests on documentation not checked on a machine (plan:21).
- If the coordinator drops Task 3, C-003, C-004, E-1 and E-3 fall away, and plan:15 ("keeps loading"), plan:115, plan:119 and plan:137 must change too.

## A-002

**QUALIFY.** The repair is safe, but it is more than moving one test.
- The constant at tests:173 is read only at tests:193, 896 and 956. All three sit in tests that Task 1 replaces or removes once the test at tests:905 goes too. So no other test breaks because the constant is gone.
- The advice block (installer:486-504) then sits untested until Task 2 deletes it. That is harmless inside one change.
- The repair must also update plan:45 and plan:71, move the test-name search of plan:65 into Task 1 (plan:23 requires it before removal), and adjust plan:76. Otherwise Task 2's "before" search for that name finds nothing.

## E-1

**Real defect: yes.** plan:89 keeps any on-disk entry whose id is a key of `enabledPlugins`, and the installer adds that key for every shipped default (installer:271-277). So after this change, dropping a catalog entry in a later release no longer removes it for anyone who has the key. That applies to every future pin, but plan:21 presents Task 3 only as protection for this one plugin. The approver should be told. The same rule also keeps a hand-added entry, which is wider than the guide sentence planned at plan:119 ("an entry of a plugin that an earlier version shipped").

It is not a safety blocker: a release can still replace a bad pin by shipping the same name at a new commit (the shipped entry wins, plan:89), and the user can delete the key. A narrower rule (a short list of retired names) would avoid it, at the price of the "names no plugin" check (plan:102).

**Grade: Medium** (plan:21 and plan:89).

## E-2

**Real defect: no.** At run time the user is told nothing; the guide holds both removal commands (plan:115). That is what the source asks: code that exists only for this plugin is removed (source:14) and the guide keeps the commands (source:15). The new changelog entry says the line is gone (plan:137).

## E-3

**Real defect: no.** Keeping the entry for `false` is deliberate (plan:89, plan:94). A plugin the user switched off is still a copy the user has, and they may switch it on again (source:9, source:22). It causes no install or update command (installer:460 builds the wanted list from shipped defaults only). The guide tells the user that deleting the key drops the entry (plan:115, subject to C-004).

## E-4

**Real defect: no.** A case-insensitive search for the hyphen, underscore, space and joined spellings and for `Lum1104`, outside `.dev` and `.claude-audit`, found hits only in the files the plan already names (defaults file, installer, tests, guide, CHANGELOG.md) and in release test records under docs/testing/. The search respects gitignore, so the local `.claude/` copies were not searched; the plan never stages them (plan:29). The closing search (plan:140) is weak for underscore names, but plan:52 and plan:102 search `understand` in the three code files.

## E-5

**Real defect: no.** tests:774 asserts that no command holds `Lum1104`. After the change it still passes and still guards something the source wants: no install of the plugin (source:21). It does not write the plugin's name, so plan:26 and plan:140 are not broken.

## E-6

**Real defect: yes, wording only.** plan:24 says changed tests must fail before the product edit, but the `legacy-tool` test of plan:43 passes on today's code, because nothing ships that id. A test that protects behaviour to be kept is expected to pass both times. The check that matters, plan:51, correctly asks for only the two new tests to fail.

**Grade: Note** (plan:24).

## Count

Blocking: 2 (C-001, C-002). Medium: 5 (C-003, C-004, C-005, C-006, E-1). Note: 2 (C-008, E-6).
