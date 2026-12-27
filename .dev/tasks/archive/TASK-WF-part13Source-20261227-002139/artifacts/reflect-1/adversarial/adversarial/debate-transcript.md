# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe)
- Convergence achieved: 7 of 7 diff points with the same grade from both advocates (100%); status CONVERGED (every taxonomy level covered, no HIGH unaddressed probe item)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). The model each helper really ran on was not checked.
- Note: Round 2 used a fresh advocate session per side that read the earlier round files (a follow-up message to a helper session is refused by the launch-level guard). The variant copies keep the header lines that name persona and model, so the comparison was not strictly blind.
- Nobody ran a test or the installer; every pass and fail prediction comes from reading the code.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1-card, sonnet)

### Round 1 statement: advocate for variant 1 (reviewer card, analyzer persona)

Paths used below: PLAN = the plan file in the task folder; SOURCE = `source.md` beside it; INSTALLER = `src/superclaude/cli/install_user_setup.py`; TESTS = `tests/cli/test_install_user_setup.py`; GUIDE = `docs/getting-started/installation.md`; DEFAULTS = `src/superclaude/cli/user_settings_defaults.json`; V1 = `variant-1-original.md`; V2 = `variant-2-original.md`. All checks were made by reading and searching; nothing was run.

#### Position summary

Both cards find no blocker, and I agree. Variant 1 is the better card because it found the one real defect in the plan: the plan orders a guide sentence kept that stops being true after this change (PLAN:111 against GUIDE:483-487). Variant 2's one finding is about a table the review made itself, not about the plan.

#### Steelman of variant 2

Strongest version of variant 2: every product requirement has a task and a check that can fail, so the plan passes. PLAN:111 orders a rewrite and names what survives it, so anything it does not name is dropped, and a builder who has just written "no longer adds the pinned copy beside it" would not keep a sentence telling the user to wait for the pinned copy. What is left is bookkeeping: the review's own table should not count coverage while leaving out two conditions the source states.

What it gets right:
- It gives an explicit PASS word (V2:5) and says plainly that nothing was run (V2:9).
- The omission is real. The table's rows cite SOURCE lines 9 to 40 only (`coverage-matrix.json`, last row cites `source.md:40`); SOURCE:42-48 has no row.
- Calling both conditions coordinator checks and not product tasks is the correct handling.
- The "dropped because not named" reading is fair for the sentence at GUIDE:488-490 (see Concessions).

#### Strengths claimed

1. The guide defect holds on the files. PLAN:111 says to keep "the existing sentences on what it removes and what it does not touch". One of them says the update-check file is one "which the pinned copy goes on using" (GUIDE:486). The same plan line says the installer "no longer adds the pinned copy beside it". So the common reader, who has only the unpinned copy, has no pinned copy to use anything. The builder is told to ship a false clause.
2. The second finding holds on the files. DEFAULTS:58 reads "Third-party plugins IronClaude installs by default". The third entry (DEFAULTS:80-90) stops being a default. The text is not internal: INSTALLER:473 and 513 write the whole catalog to the user's `~/.claude/ironclaude-marketplace/`. PLAN:84 rewords the module description for the same reason and says nothing about this claim in the data file. The closing search (PLAN:136) looks for the plugin name, so it cannot find this line.
3. Its stated checks are specific and true. After deleting the default and before changing the work list, the both-copies test fails because the advice still prints at an old commit: `stale` is built from `wanted` (INSTALLER:478-485), so it is empty, INSTALLER:492-497 is then true, and TESTS:942-944 fails. The rename map is read only at INSTALLER:274 and 490 and TESTS:168, so removing the entry breaks no reader the plan does not replace.
4. It says what it did not check, including that the uninstall command's effect was not verified (V1:10).

#### Weaknesses identified in variant 2

1. It says the guide changes were checked (V2:7) and misses the clause at GUIDE:486 that PLAN:111 orders kept.
2. Its finding is not a defect of the plan. Correcting it changes no plan text, task or acceptance check.
3. Half of it is already met: the session's git status snapshot shows "Merge pull request #1951 from IronbellyOrg/ironbelly/issue-1766-p10", so part 10 (the prerequisite at SOURCE:44) is merged. The first-pass card had already noted that the parallel-work ban is an order to the coordinator (`reflection-card.yaml:20`).
4. It labels that bookkeeping point MAJOR and "Medium" (V2:13), the same label variant 1 gives a sentence users would read.
5. "Meaningful checks" (V2:8) comes with no plan, test or code line, so a reader cannot retest it.

#### Concessions

- The "Run it only after" half of my first finding is weaker than the card states. PLAN:111 does not name that sentence (GUIDE:488-490) among those to keep, so a rewrite may well drop it. It is worth one explicit word in the plan, but the defect rests on GUIDE:486.
- My first finding's citation list gives only PLAN:111 and SOURCE:15. The guide lines appear in the claim text alone (V1:14), which is a weaker form of evidence than it should be.
- My second finding is a wording point, and the plan could not fix it: SOURCE:33 allows only line 41 of DEFAULTS to change. It is a Note. The only useful action is one line telling the approver.
- Variant 1 missed the two absent table rows.
- Variant 1 never writes the word PASS; variant 2 does.
- "The `wanted` change does what Step C says" (V1:7) does not show the switched-off or duplicate cases. I supply them under Shared assumptions.

#### Per-point positions

| Point | Better variant | Grade of the underlying finding | One-line reason |
|---|---|---|---|
| S-001 (card layout) | Variant 1, narrowly | Note | It states what holds and what was not checked in testable terms; variant 2's clearer PASS word is a fair point. Form only. |
| C-001 (guide removal paragraph) | Variant 1 | Medium | A real false clause the plan orders kept; no named decision, acceptance check (PLAN:117-121) or removal command changes, so not Blocking. |
| C-002 (catalog description "installs by default") | Variant 1 | Note | True and visible to users, but it is one descriptive string that the source forbids changing (SOURCE:33). |
| C-003 (two rows missing from the review's table) | Variant 2 on the fact | Note | The omission is real, but it is not a defect of the plan, and the prerequisite is already met. |
| X-001 (what deserves the grade Medium) | Variant 1 | C-001 Medium, C-003 Note | Medium is for a defect of substance in the plan; only C-001 is one. |

#### Shared assumptions

**A-001 (the new work list changes nothing for the other plugins or for anyone who switched one off): ACCEPT.**
- PLAN:55 keeps an id only when `enabled.get(p) is True`, the same test as INSTALLER:460 today, so `false` and absent never enter.
- PLAN:55 adds catalog ids "not already listed". `ponytail@ironclaude` and `typesafe@ironclaude` are in both DEFAULTS:42-43 and the catalog (DEFAULTS:61, 71), so each appears once.
- `pinned` (INSTALLER:473-477) depends only on the catalog, and nothing reads `wanted` before INSTALLER:478, so building it there is safe.
- Later uses (INSTALLER:478-485, 509, 534, 536-553) treat the list as before. The one visible difference is order: the plugin of this part now comes after the two others in install commands and in the success line. No test I read pins that order (TESTS:785-803 pins "add before install" only).
- The forward effect (any later catalog entry is installed once switched on) is declared at PLAN:23. PLAN:46-47 test `false` and absent for this plugin; TESTS:351-353 covers a switched-off Ponytail.

**A-002 (uninstall plus key `false` or deleted removes a pinned copy and it stays removed): QUALIFY.**
- The installer half holds. After the deletion, the defaults loop (INSTALLER:262-277) cannot add the key back, and the planned list installs only a `true` value (PLAN:55).
- The command half is not shown by any file I read. The guide only shows that uninstall alone is not enough while a plugin is still a default (GUIDE:624-626), and uses `--scope local` for a local copy (GUIDE:439). The installer installs at user scope (INSTALLER:546); that the plain command acts on user scope is unverified by me.
- The first-pass card says the wording came from a documentation lookup and was not run (`reflection-card.yaml:80`).

#### Extra points

- **E-1 (is the work-list change the approver's decision):** not a plan defect. SOURCE:40 says the list "must also hold" the switched-on catalog ids, and PLAN:23 and 140 name the change and require the coordinator's answer. SOURCE:40 is not inside the coordinator's quoted words, so keeping it visible for approval is right. Grade Note.
- **E-2 (rerun for unpinned only, pinned only, both):** covered. PLAN:46 covers the settings values, PLAN:47 the pinned copy with `true` and `false`, TESTS:870-902 the move to the pin, TESTS:905-965 both copies and that the unpinned one is never acted on. The list at PLAN:46 lacks "both true", but TESTS:917 has it and the defaults can no longer touch either id. No defect.
- **E-3 (other spellings in the closing search):** capitals are caught by `-i`. My search found underscore spellings only in TESTS, where PLAN:90 names the kept ones and PLAN:39 searches the replaced test by name. Note.
- **E-4 (guide says every install writes the catalog):** inexact (INSTALLER:450-452 and 509-513) but older than this part and outside it (PLAN:120). Note.
- **E-5 (anything still following the replaced deliverable 1 or acceptance check 3):** I found nothing. PLAN:19-20 and 44 keep the catalog entry and PLAN:136 uses the amended list of allowed hits. The replaced wording itself is not in SOURCE, so it cannot be compared line by line. No defect.

### Variant 2 Advocate (reviewer-2-card, sonnet)

### Round 1 statement: advocate for variant 2 (the reviewer card with persona "qa")

Short names used below: "plan" is the plan file of part 13; "source" is `source.md` beside it; "installer" is `src/superclaude/cli/install_user_setup.py`; "test file" is `tests/cli/test_install_user_setup.py`; "guide" is `docs/getting-started/installation.md`; "defaults file" is `src/superclaude/cli/user_settings_defaults.json`; "coverage table" is `artifacts/coverage-matrix.json`, the review's list of requirement lines and the plan task that covers each.

#### Position summary
Both cards reach the same verdict, PASS, and that verdict holds. On the one question of substance, variant 1 is stronger than mine: it found a real gap in the guide task and I did not. My card's one finding is factually true but is about the review's own coverage table, not the plan, so it should be a Note, not the Medium I gave it.

#### Steelman of variant 1
The strongest version of variant 1: this part stops installing the pinned plugin by default, so an existing user who never switched it on may well have only the unpinned copy. The guide's removal paragraph was written for a user who has both. The plan tells the builder to keep the sentences on what the removal command "removes and what it does not touch" (plan line 111), and one of those says the update-check file is one "which the pinned copy goes on using" (guide lines 485 to 487). The same paragraph ends "Run it only after the installer has printed that line" (guide lines 488 to 490), and that line prints only when both copies are on and the pinned one is installed (installer lines 492 to 497). No acceptance check (plan lines 117 to 121) would catch either sentence surviving. It also notices that the catalog's description still says "installs by default" (defaults file line 58), which no search or kept list in the plan would surface.

What it gets right: these code facts are correct as I read them, and it says plainly what it did not check, including what `claude plugin uninstall` really does.

#### Strengths claimed
- The PASS verdict is stated as a verdict word, and the finding is marked not blocking.
- The expected failing tests hold when traced by reading. After the default line is deleted and before the installer change, the work list no longer holds the plugin (installer line 460). The move-to-pin test then gets no commands (test file lines 889 to 894), and the both-copies test sees the advice printed for a copy at an old commit (test file lines 942 to 944). This matches plan line 60.
- The coverage fact is true: the table's 16 rows cite source lines 9 to 40 only. Source lines 42 to 48 ("Part 10 merged", not in parallel) have no row.

#### Weaknesses identified in variant 1
- Its guide finding is partly overstated. The plan says "Rewrite the paragraph" and then lists what to keep (plan line 111). "Run it only after ..." is on no keep list, so a normal rewrite drops it. The calibrator (the second agent that re-graded the first-pass card) said the same: line 111 "may already mean that only the quoted sentences stay" (`artifacts/calibrator-reply.md`). The solid half is the "pinned copy goes on using" clause, which the plan does tell the builder to keep. Its harm is small: it stays true that the command does not touch the file; only the side clause assumes a pinned copy exists.
- Its catalog description finding does not say why leaving the line is reasonable. Source line 33 says "delete only line 41". Also, any edit to the catalog makes the installer rewrite the catalog file on each machine that has a catalog plugin on, and run `plugin marketplace update` where the marketplace is already registered (installer lines 420 to 423 and 529 to 531).

#### Concessions
- I missed the guide gap. My card says the guide changes were checked and that the product requirements have "meaningful checks". For the removal paragraph that is not so: no check in plan lines 117 to 121 would fail on a sentence written for a user who has both copies.
- My finding's labels (severity MAJOR, "Medium") are too high. Nothing in the plan is wrong because of it.
- The condition it asks to record is already met: part 10 is merged (commit `2d641bf40d`, "Merge pull request #1951 ... issue-1766-p10", is the latest commit in this worktree). The ban on parallel work is an order to the coordinator, not a plan task.

#### Per-point positions
| Point | Better variant | Grade | One-line reason |
|---|---|---|---|
| S-001 (card layout) | Variant 1, narrowly | Note | Its list of what was and was not checked is more specific; mine has the clearer PASS word. Form only. |
| C-001 (removal paragraph of the guide) | Variant 1 | Medium | A clause the plan keeps assumes a pinned copy that an unpinned-only user does not have; no named decision or check rests on it, so not Blocking. |
| C-002 (catalog description) | Variant 1 | Note | The words become inexact for one plugin, but the source allows only line 41 to change; worth telling the approver, nothing more. |
| C-003 (coverage table) | Variant 1 (by not raising it) | Note | True, but a gap in the review record, not a defect of the plan, and the merge condition is already met. |
| X-001 (what deserves Medium) | Variant 1 | C-001 Medium, C-003 Note | Medium is for a real defect in substance; only C-001 is one. |

#### Shared assumptions
**A-001 (the change to the install work list, called `wanted`, alters nothing for Ponytail, TypeSafe, or a user who switched a plugin off): ACCEPT.**
- Today the list is the default ids whose setting is `true` (installer line 460). The new list adds catalog ids, skips ones already listed, and keeps only `is True` (plan line 55).
- Ponytail and TypeSafe are defaults already (defaults file lines 42 and 43), so whether they are on the list cannot change. A `false` or missing value never enters.
- One side effect, not a defect: Understand-Anything moves from before those two (defaults file line 41) to the end of the list. The commands share a 30-second budget (installer lines 47 and 557 to 562), so a user who switched it on now has it cut before those two when time runs out. It is reported by name and retried on a later run.

**A-002 (uninstall, then set the key to `false` or delete it, and the installer leaves it alone): QUALIFY.**
- The installer half is true after this change. The settings merge only adds ids that are in the defaults (installer lines 262 to 277), so a deleted key is not added back once line 41 is gone. A missing or `false` key is not in the work list, so no install or update command names it (installer lines 478 to 485 and 545 to 553).
- The `claude` program half is unverified: neither card nor I ran `claude plugin uninstall`. The first-pass card says its wording came from a documentation lookup, not a run (`reflection-card.yaml` line 80).

#### Extra points
- **E-1 (is the work-list change a defect?): no, Note.** Source line 40 says the list "must also hold" the catalog ids the user switched on. The plan states the change (line 23) and requires the coordinator's answer to be recorded (line 140). Approval should come before the build, which is a coordinator step.
- **E-2 (rerun for unpinned, pinned, or both): covered, one small omission, Note.** Unpinned only: plan line 46. Pinned only: plan line 47 and the move-to-pin test (test file lines 870 to 902). Both: the kept both-copies test (lines 905 to 965) covers the install step. The plan's list of starting values (line 46) has no "both `true`" case for the settings merge. With the id gone from the defaults the merge cannot touch either entry, so adding `{old: True, new: True}` is a cheap completeness fix, not a defect that matters.
- **E-3 (underscore or capital spellings): nothing unrecorded, Note.** The closing search ignores case (plan line 136). A search outside `.dev`, `.claude` and `.claude-audit` found underscore spellings only in the test file (a constant and test names), which plan line 90 keeps.
- **E-4 (guide says every install writes the catalog): Note, outside this part.** The sentence is older, and a user who switches the plugin on still gets the catalog written (installer lines 509 to 513).
- **E-5 (anything still following the replaced text?): no.** Plan line 140 lists deliverables 2 to 5, acceptance checks 1, 2, 4 and 5 and the four amendment points; plan line 20 keeps the catalog entry byte for byte.

Not done: no test, lint or installer was run. Every claim about test results comes from reading the code.

## Round 2: Rebuttals

### Variant 1 Rebuttal (fresh advocate, sonnet)

### Round 2 rebuttal: advocate for variant 1 (reviewer card, analyzer persona)

Paths: PLAN = `TASK-WF-part13Source-20261227-002139.md` in the task folder; SOURCE = `source.md` beside it; INSTALLER = `src/superclaude/cli/install_user_setup.py`; TESTS = `tests/cli/test_install_user_setup.py`; GUIDE = `docs/getting-started/installation.md`; V1 = `variant-1-original.md`. All checks by reading and searching; nothing was run.

#### Response to criticisms

**1. "The 'Run it only after' half of the first finding (F1) is overstated." Accepted.**
- PLAN:111 says "Rewrite the paragraph" and then lists what survives. The sentence at GUIDE:488-490 is not on that list.
- "Is silent on" (V1:14) is accurate. "So both mislead" is not, because silence orders nothing kept.
- What is left is small. The builder may keep the sentence, which reads wrongly for a user with only the unpinned copy, or drop it, which loses the order warning for a user with both. The second harm is short-lived: a pinned id set to `true` is installed by the next run (PLAN:55, INSTALLER:545-549).
- The Medium grade rests on GUIDE:486 alone.

**2. "The second finding (F2) does not say why leaving the line is reasonable." Partly accepted.**
- It does give one reason: "Only line 41 may change", with a citation to SOURCE:33 (V1:15).
- It misses the second reason, and the other side is right about it. An edit to the catalog makes the installer rewrite the catalog file on a machine with a catalog plugin on, and run a marketplace update where the marketplace is registered (INSTALLER:420-424, 509-513, 529-531).
- The grade stays Note.

**Correction to my own side's Round 1.** It said the "both ids `true`" case is covered at TESTS:917. That test runs the install step only, not the settings merge. See N-2.

#### Updated assessment of variant 2

- Its verdict (no blocker) is right, and I have found nothing that overturns it.
- Its one finding (the review's own coverage table lacks two rows) is true and is a Note. The other side now says the same. It changes no plan text.
- The card missed the guide clause and the catalog description line. Its advocate concedes the first and accepts the second as a Note.
- Its advocate added useful material that the card does not hold: the catalog rewrite cost, the change of list order (N-1) and the missing "both `true`" start value (N-2). That credits the debate, not the card.
- Variant 1 remains the better card.

#### Final positions

| Point | Better variant | Grade | Reason |
|---|---|---|---|
| S-001 (card layout) | Variant 1, narrowly | Note | Says more exactly what was and was not checked; variant 2 has the clearer PASS word. |
| C-001 (guide removal paragraph) | Variant 1 | Medium | PLAN:111 orders a clause kept (GUIDE:486) that assumes a pinned copy. No named decision, acceptance check or command changes. |
| C-002 (catalog says "installs by default") | Variant 1 | Note | True and visible, but SOURCE:33 allows only line 41 of that file to change. |
| C-003 (two rows missing from the review table) | Variant 2 on the fact | Note | True, but not a defect of the plan. |
| X-001 (what deserves Medium) | Variant 1 | C-001 Medium, C-003 Note | Only C-001 is a defect of substance in the plan. |
| A-001 (new work list harms no other plugin or opt-out) | Variant 1: it at least states no extra install today | No finding | PLAN:55 keeps only `is True` and skips listed ids; see N-1 for order. |
| A-002 (uninstall plus `false` or deleted key removes for good) | Variant 1: it says the command was not verified | Note | The installer half holds (INSTALLER:262-277, PLAN:55). The `claude` command itself stays unverified. |

#### New points N-1 to N-4

**N-1: the new list order (this plugin moves to the end). No finding.**
- The fact holds: PLAN:55 appends catalog ids, so a hand-switched copy now installs after Ponytail and TypeSafe and is the first of the three cut when the shared time budget runs out (INSTALLER:47, 558-562).
- No existing test breaks. The order checks across commands are "marketplace add before install" (TESTS:787, 791, 802; the plan removes 802). The exact command lists (TESTS:856, 891, 1104, 1160, 1222) each concern one plugin's commands. A search for `Plugins: installed` in TESTS finds no check of the joined success line (INSTALLER:593).
- No requirement in SOURCE or PLAN states an order. The effect favours the plugins that are still defaults, and a cut plugin is reported by name and retried.

**N-2: no start value with both ids `true` in PLAN:46. Note.**
- The state is real: it is what the part 03 default produced for a user with the unpinned copy (GUIDE:470-472, TESTS:366).
- It runs no separate code path. The merge only walks ids in the defaults (INSTALLER:262-277), and after line 41 is deleted neither id is there. TESTS:917-927 covers the install step for this state and checks that no command names the old id.
- Adding `{old: True, new: True}` to the list is a cheap completeness fix.

**N-3: the plan records the coordinator's answer but nothing waits for it. Note.**
- SOURCE:40 already requires the change: "the work list must also hold every id of the shipped catalog that the user's settings switch on". The builder is not choosing it.
- PLAN:23 says the change is "named to the coordinator with this plan", so it reaches the coordinator before anyone runs the plan. I did not verify that it was sent.
- PLAN:30 bars commit and push without the coordinator's word, so a "no" is still reversible.
- Leftover wrinkle: if no answer exists when PLAN:140 is written, the builder should write "no answer yet", not supply one.

**N-4: replacement wording for PLAN:111.** Add after "what it removes and what it does not touch":

> In those sentences leave out the words "which the pinned copy goes on using" (guide line 486). Write the last sentence (guide lines 488 to 490) as: "If the pinned copy is also switched on and you want to keep it, run the command only after the installer has printed that line, so that the pinned copy is in place first; otherwise you can run it at any time."

The builder keeps that last sentence after the sentence about the printed advice line, so "that line" still has something to point to. No decision, check or command changes.

#### New evidence

- **C-001 reaches the paragraph's main reader, not an edge case.** A case-tolerant search of `CHANGELOG.md` finds Understand-Anything only at lines 42-46, under `[Unreleased]`. So the pinned default is in no released section, and a user coming from a release has no pinned copy from the installer. Users who ran an unreleased build with part 03 can have both.
- The disputed clause would also sit in the same paragraph where PLAN:111 says the installer "no longer adds the pinned copy beside it".
- **A-002:** I found no repository evidence for which scope a bare `claude plugin uninstall` acts on. GUIDE:439 passes `--scope local`; GUIDE:624 names the command with no scope and says nothing about which level it acts on. The command was not run.

Not checked: no test, linter, installer or git command was run. That part 10 is merged comes from the session-start git snapshot, not from a command of mine.

### Variant 2 Rebuttal (fresh advocate, sonnet)

### Round 2 rebuttal: advocate for variant 2 (reviewer card, qa persona)

Short names: PLAN = the part 13 plan file in the task folder; SOURCE = `source.md` beside it; INSTALLER = `src/superclaude/cli/install_user_setup.py`; TESTS = `tests/cli/test_install_user_setup.py`; GUIDE = `docs/getting-started/installation.md`; DEFAULTS = `src/superclaude/cli/user_settings_defaults.json`; V1/V2 = the two original cards. All checks were made by reading and searching; nothing was run.

#### Response to criticisms

1. **"The card says the guide changes were checked and misses the clause at GUIDE:486." Accepted.** PLAN:111 orders the "does not touch" sentences kept, and GUIDE:484-487 is one of them.
2. **"Its one finding is not a defect of the plan." Accepted.** Adding rows to the review's own requirement table changes no plan text, task or check.
3. **"Half of it is already met." Accepted.** The session's git snapshot shows part 10 merged. I ran no git command.
4. **"MAJOR / Medium is the wrong label." Accepted.** It is a Note.
5. **"'Meaningful checks' cites no plan, test or code line." Accepted for the card as written.** I have now traced the predicted test failures, and they hold (see New evidence). The one check I would not pass as worded is PLAN:119.
6. **One criticism of mine was wrong.** My Round 1 said V1's catalog-description finding gives no reason for leaving the line. It does: "Only line 41 may change" (V1:15). Withdrawn. The catalog rewrite cost is an extra reason, not a missing one.

#### Updated assessment of variant 1

- Variant 1 is still the better card. Its solid find is the guide clause "which the pinned copy goes on using" (GUIDE:486).
- The other half of that finding (the "Run it only after" sentence) is weak, as its advocate now says. The card's "so both mislead" (V1:14) goes too far for a sentence PLAN:111 never orders kept.
- Its advocate's Round 2 is wrong in two places:
  - It says SOURCE:40 "already requires the change". SOURCE:40 is headed "Fact found by the worker in the code", not the coordinator's words, and their own Round 1 said exactly that (round1-variant-1.md:69). The requirement really follows from the coordinator's point 3 (SOURCE:35: true stays true and is installed at the pin), which cannot be met without the change.
  - Its replacement guide wording fails for one settings state (see N-4).

#### Final positions

| Point | Better variant | Grade | Reason |
|---|---|---|---|
| S-001 (card layout) | Variant 1, narrowly | Note | More exact on what was and was not checked; variant 2 has the clearer PASS word. |
| C-001 (guide removal paragraph) | Variant 1 | Medium | PLAN:111 keeps a clause that assumes a pinned copy (GUIDE:486). Not Blocking: no decision, command or check in PLAN:117-121 changes, and SOURCE:22 ("says nothing false about it") is about what an install does and says, not the guide. |
| C-002 (catalog says "installs by default", DEFAULTS:58) | Variant 1 | Note | True, but SOURCE:33 allows only line 41 to change. Tell the approver. |
| C-003 (two rows missing from the review table) | Variant 1, by not raising it | Note | True, but a gap in the review record, not in the plan. |
| X-001 (what deserves Medium) | Variant 1 | C-001 Medium, C-003 Note | Only C-001 is a defect of substance in the plan. |
| A-001 (the new install list harms no other plugin or opt-out) | Variant 1 | Note (holds, no defect) | PLAN:55 keeps only `is True` and skips ids already listed; Ponytail and TypeSafe are defaults already (DEFAULTS:42-43). |
| A-002 (uninstall, then key `false` or deleted, removes for good) | Variant 1, it says the command was not verified | Note | The installer half holds (INSTALLER:262-277, PLAN:55). What a bare `claude plugin uninstall` does stays unverified. |

#### New points N-1 to N-4

**N-1, this plugin moves to the end of the install list: no finding.**
- The fact holds: today it sits before Ponytail and TypeSafe (DEFAULTS:41-43); under PLAN:55 it is appended after them, so it is cut first of the three when the shared 30 seconds run out (INSTALLER:47, 558-562).
- No existing test breaks. Every exact command list concerns one plugin (TESTS:856-859, 891-894, 1005-1008, 1042-1045, 1104, 1160-1163, 1222). The only cross-command order checks are "add the marketplace before install" (TESTS:787, 791, 802). No test reads the joined success line (no match for `Plugins: installed` under `tests/`).
- No line of SOURCE or PLAN requires an order. The other side's answer holds.

**N-2, no starting case with both ids `true` in PLAN:46: Note.**
- The merge only walks ids in the defaults (INSTALLER:262-277). After line 41 is deleted neither id is there, so no separate code path exists for this state.
- The install step for it is tested (TESTS:917-927 and 955-961). Adding the case is cheap. The other side's answer and correction hold.

**N-3, PLAN:140 records an answer that no task waits for: Note.**
- The change is forced by SOURCE:35, so it is not the builder's free choice; SOURCE:34 ("No new mechanism") is why it is still put to the coordinator (PLAN:23).
- Commit and push wait for the coordinator (PLAN:30), so a "no" can still be reversed.
- The other side's fallback, writing "no answer yet", would not meet PLAN:140 as worded ("with the coordinator's answer to it"). A checker would have to fail that clause. In practice the answer should arrive with the go to build; I cannot verify that it has.

**N-4, the proposed replacement wording for PLAN:111: Note (not a plan defect; fix one phrase before using it).**
- Dropping "which the pinned copy goes on using" is correct and the sentence still reads.
- The new last sentence is wrong for one state. It says: if the pinned copy is switched on and you want to keep it, wait for the printed line. The line prints only when BOTH ids are `true` (INSTALLER:492-497). With the old id `false` and the new one `true` (a listed case, PLAN:46 and TESTS:368), it never prints, so that user is told to wait for ever.
- Correct wording: "If both copies are switched on and you want to keep the pinned one, run it only after the installer has printed that line."
- Today's guide sentence (GUIDE:488-490) has the same limit, so this is not made worse, only not fixed.
- It changes no decision of the source: the removal commands stay (SOURCE:15, 36).

#### New evidence

**One small defect neither card found: PLAN:119 gives the wrong counting rule (Note).**
- It says to count "top-level keys without the catalog". DEFAULTS has 14 such keys: 10 single values and the 4 groups `env`, `modelSettings`, `enabledPlugins`, `extraKnownMarketplaces`.
- Followed literally, the sum is 14 + 3 + 5 + 8 + 1 = 31, but PLAN:113 requires 27. The right rule is "top-level keys without the catalog and the four groups" (10).
- The numbers 27 and 8 are correct, and the loose phrase is copied from GUIDE:666, so a builder will most likely read it right. Wording, not a wrong target.

**Predicted failing tests, traced against the code (not run): all hold.**
- Before the default is deleted: the six tests named at PLAN:59 fail, each on the old default. For the Ponytail opt-out test, without TESTS:341 the plugin stays on, so the catalog folder is written and TESTS:354 fails.
- After the deletion, before the list change: the list at INSTALLER:460 no longer holds the plugin, so the new switched-on test runs no command, TESTS:891 gets an empty list, and TESTS:944 sees the advice (INSTALLER:492-497) because `stale` is empty.
- The new switched-on test passes before the deletion, as PLAN:59 says.

**Other checks that looked doubtful and are fine.**
- "The diff of this task" (PLAN:99, 121) is checkable without commits: the build skill diffs each task against its own starting snapshot (`~/.claude/skills/sc-implement-protocol/SKILL.md:146`).
- The minimum kept list (PLAN:88-90) leaves out the changed assertion in `test_plugins_install_missing_enabled_defaults`, but PLAN:97 requires every hit to be covered, so it cannot slip through.
- The closing test run omits `tests/cli/test_settings_write_safety.py`; a search of it finds no plugin list, plugin name or added-entry count.
- The changelog lines PLAN:132 names are where it says (CHANGELOG.md:42-48).

Not checked: no test, linter, installer or git command was run, and no outside documentation was read.

## Round 2.5: Invariant Probe

15 items probed: 9 ADDRESSED and 6 UNADDRESSED (0 HIGH, 1 MEDIUM, 5 LOW). Table in invariant-probe.md.

No HIGH-severity UNADDRESSED invariant: convergence is not blocked.

## Scoring Matrix

"Plan" means `.dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md`; "source" means `source.md` beside it; "installer" means `src/superclaude/cli/install_user_setup.py`; "test file" means `tests/cli/test_install_user_setup.py`; "guide" means `docs/getting-started/installation.md`; "defaults file" means `src/superclaude/cli/user_settings_defaults.json`.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | Variant 1, narrowly; no finding | 75% | Variant 1 says more exactly what was and was not checked; Variant 2 has the clearer verdict word. Both advocates in both rounds: form only, no finding on the plan. |
| C-001 | L2 | Variant 1, narrowed | 92% | Medium. Plan line 111 keeps "the existing sentences on what it removes and what it does not touch"; one of them calls the update-check file one "which the pinned copy goes on using" (guide line 486), while the same plan line says the installer no longer adds the pinned copy. The second half of the card's finding (guide lines 488 to 490) is overstated: plan line 111 does not order that sentence kept (conceded by the Variant 1 advocate in Round 2). Blind calibration 0.82. Not Blocking: no decision, command or check of plan lines 117 to 121 changes. Repair wording from round2-variant-1, corrected by round2-variant-2 for the state old id `false`, new id `true`. |
| C-002 | L1 | Variant 1 | 90% | Note. Defaults file line 58 reads "Third-party plugins IronClaude installs by default"; source line 33 allows only line 41 of that file to change, and an edit to the catalog makes the installer rewrite the catalog file and update the marketplace on machines with a catalog plugin on (installer lines 509 to 513 and 529 to 531). Blind calibration 0.92. The approver is told; the plan is not changed. |
| C-003 | L1 | No finding on the plan | 92% | Note on the review record. The review's coverage table has no row for source lines 42 to 48; true, but it changes no text of the plan, part 10 is merged, and the ban on parallel work is an order to the coordinator. Conceded by the Variant 2 advocate in Round 1. Blind calibration 0.20. |
| X-001 | L1 | Variant 1 | 95% | Only C-001 is a defect of substance in the plan; C-003 is not Medium. Both advocates in both rounds. |
| A-001 | L3 | ACCEPT (both) | 90% | Plan line 55 keeps an id only when the user's value `is True` and skips ids already listed, so a `false` or absent value never enters and Ponytail and TypeSafe are listed once. The one visible effect is order: this plugin moves to the end of the list (see N-1). The fault-finder recounted the guards and the empty cases (INV-004, INV-008). |
| A-002 | L3 | QUALIFY (both) | 85% | The installer half holds: the settings merge adds only ids of the defaults (installer lines 262 to 277) and the work list takes only a `true` value. What a bare `claude plugin uninstall` does was read in the Claude Code documentation and not run. |

Convergence:

- Points resolved: 7 of 7
- Alignment: 100% (both advocates give the same grade on every diff point after Round 2; they differ only on which card "wins" C-003, where both grade it a Note)
- Threshold: 80%
- Taxonomy coverage: L1 (S-001, C-002, C-003, X-001), L2 (C-001), L3 (A-001, A-002): every level has a point.

Points outside the diff list, raised in the debate:

| Point | Level | Grade | Evidence Summary |
|-------|-------|-------|------------------|
| Counting recipe of the guide task | L3 | Medium | Plan line 119 has the count file hold "top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces". The defaults file has 14 top-level keys without the catalog, so the recipe read literally gives 14 + 3 + 5 + 8 + 1 = 31, against the 27 that plan line 113 requires (10 single values, 3, 5, 8, 1). The numbers 27 and 8 are right; the recipe of the acceptance check is not. Found by the Variant 2 advocate in Round 2, recounted by the fault-finder (INV-007) and by the judge with a key count of the defaults file. |
| The replaced settings test loses an assertion (INV-009) and has no start value with both ids on (N-2) | L3 | Medium | The test that plan line 46 replaces asserts that the command list is not empty before it asserts that no command names the new id (test file lines 383 and 384). Plan line 46 does not carry that over, so a skipped plugin step would pass the check. The list of start values has no case with both ids `true`, the state part 03 produced for a user with the unpinned copy. Both advocates: the missing value alone is a Note; the fault-finder adds the lost assertion. |
| N-1, the plugin moves to the end of the install list | L2 | Note | Plan line 55 appends catalog ids, so this plugin is the first of the three cut when the shared time budget runs out (installer lines 558 to 562); it is reported by name and retried. No test and no requirement states an order. Both advocates: no finding. The guide promise of plan line 110 can need a second run (INV-011). |
| N-3, the coordinator's answer | L1 | Note | Plan line 140 records "the coordinator's answer" to the work-list change; no task waits for it. Plan line 23 names the change to the coordinator with the plan and plan line 30 bars commit and push without the coordinator's word. |
| INV-014, the real program honouring the pin | L3 | Note | That Claude Code installs the catalog entry at its pinned commit rests on its documentation; tests use a fake `claude`. The pin and the install commands are unchanged by this part, and the real-install check of part 03 lapses by source line 17. Goes to the coordinator as an open point. |
| INV-012, the module description | L1 | Note | Installer lines 15 and 16 say "Plugins listed in the defaults are installed"; plan line 84 rewords lines 17 to 20 only. Wording. |
| INV-015, no run of the untouched test file | L2 | Note | Plan lines 59 and 60 name the tests that must fail; no saved run shows the file green before the first edit, so an older failure could not be told apart. |
| INV-002 and INV-005, older installer behaviour | L3 | Note | A marketplace update that failed is not repeated on the next run, and the advice line prints only when Claude Code records the pinned commit. Neither is changed by this part. |
| E-1 to E-5 | L1 | No finding | Both advocates in both rounds: the work-list change is stated for approval (plan lines 23 and 140); the three rerun cases are covered; no other spelling is unrecorded; the Ponytail sentence is older and outside this part; nothing still follows the replaced source text. |

## Convergence Assessment

- Points resolved: 7 of 7
- Alignment: 100%
- Threshold: 80%
- Status: CONVERGED
- Unresolved points: none
