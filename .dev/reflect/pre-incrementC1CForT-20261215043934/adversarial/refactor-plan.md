# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (reviewer card 1, sonnet:analyzer), `variant-1-original.md`
- Incorporating strengths from: Variant 2 (reviewer card 2, haiku:qa), the Round 2 debate, the Round 2.5 invariant probe and its forced round
- Output: `merged-review.md`, ONE de-duplicated list of findings about the plan `TASK-WF-incrementC1CForT-20261215-043640.md`, each with an id (M1 upward), the claim, the card(s) that raised it, a verified verdict with the file:line the orchestrator re-read, a grade, and the fix wording
- Planned changes: 8 (below), feeding the 19 merged findings of the specification section
- Risk level: Medium overall (the merged list restates and regrades the base; it adds findings that neither card raised)

### Grading rule applied to every merged finding
The rule given by the caller: Blocking only if correcting it would change a named decision, recommendation, required behaviour or acceptance check that the plan rests on, or the plan omits a required deliverable named by the brief or the spec, or following the plan would lose or expose data or break a safety boundary or act outside the declared scope; Medium = a real defect in substance with none of those consequences; Note = wording, formatting, a wrong line number on a true statement. Applied operationally, as both advocates agreed in Round 2: an acceptance check is one "the plan rests on" when the task's review gate depends on it (plan line 27: three attempts, then the run stops), so a check is Blocking when no edit inside the plan's scope can meet it; a check that the builder can meet as written, even awkwardly, is Medium. The cards' own labels (MAJOR, MEDIUM, Blocking, Drift) are information only.

## Planned Changes

### Change 1: Keep the base's two shared Blocking findings, with the fuller evidence and a fix (from Variant 2)
- **Source**: Variant 1 F1, F2 (base); Variant 2 F1, F2 (fix wording)
- **Target**: merged findings M1, M2 (replace the base rows)
- **Rationale**: C-001 won by Variant 1 (90%), C-002 won by Variant 2 (85%); both advocates graded K1 and K2 Blocking; INV-019 narrowed K2's fix in the forced round
- **Integration point**: correct the base's wrong cite `test_data_files.py:186-187` to `:164-167`; add the fix wording of the specification
- **Risk**: Low

### Change 2: Regrade the Task 10 finding to Blocking and replace its fix (Variant 2 grade, Variant 1 snapshot gap, probe fix)
- **Source**: Variant 1 F6 (contradiction plus missing "before" state), Variant 2 F5 (grade), INV-020
- **Target**: merged finding M3
- **Rationale**: X-001 won by Variant 2 (95%, Variant 1 conceded); A-003 rejected by both (git status writes the index by default); INV-020 accepted (status cannot see an untracked file's content)
- **Integration point**: replace the base row
- **Risk**: Medium (changes the base's grade)

### Change 3: Add Task 8's unpassable grep (K14)
- **Source**: Variant 2 advocate, Round 2 new evidence 1; orchestrator re-read of page `:163` and copy `:165`
- **Target**: merged finding M4 (new)
- **Rationale**: raised by neither card; confirmed by re-read
- **Risk**: Low (additive)

### Change 4: Add the brief-process findings of Variant 2 at Medium
- **Source**: Variant 2 F4 (push), F6 (final acceptance); INV-004
- **Target**: merged findings M10, M11 (new)
- **Rationale**: C-005 won by Variant 2 (95%); both advocates graded K10 and K11 Medium in Round 2 (Variant 2's advocate lowered its own Blocking labels)
- **Risk**: Low (additive)

### Change 5: Keep the base's test-soundness findings at Medium, with corrected lines, and fold the probe's refinements into them
- **Source**: Variant 1 F3, F4, F5; INV-012 (into F4), INV-013, INV-014, INV-016 (into F5)
- **Target**: merged findings M5, M6, M7
- **Rationale**: C-006 won by Variant 1 (95%); K3, K4, K5 graded Medium by both advocates; the forced round folded the probe items in
- **Integration point**: correct the base's wrong cites `inputs.py:240`, `:252`, `:274-278` to `:61`, `:73` (and `:71`, `:97`, `:99`, `:105`)
- **Risk**: Low

### Change 6: Add the findings neither card raised (debate and probe)
- **Source**: A-002 and INV-001 (K12), INV-005, INV-006, INV-007, plan line 33 (K13, Variant 1 advocate Round 1), INV-008, INV-011
- **Target**: merged findings M8, M9, M12, M13 (Medium) and M17, M18, M19 (Note)
- **Rationale**: each confirmed by the orchestrator's re-read; the Medium ones accepted or qualified by both advocates in the forced round
- **Risk**: Medium (additive, but the list grows beyond the two cards; each row says it came from neither card)

### Change 7: Correct the deviation label of the base's F8 and narrow Variant 2's F3 to a Note
- **Source**: Variant 1 F8 ("Necessary deviation"), Variant 2 F3 (stop rule, Blocking)
- **Target**: merged findings M14 (Drift, Note) and M15 (Note); Variant 2 F3's Blocking claim goes to "Rejected claims"
- **Rationale**: X-003 won by Variant 1 on "it is a deviation" with the label moved to Drift by both advocates (`deviation-taxonomy.md:42`, `:58`, `:95`); X-002 won by Variant 1 (90%); both advocates grade the stop-rule residual a Note
- **Risk**: Medium (relabels the base)

### Change 8: Split the base's F7 into a Note and a rejected claim
- **Source**: Variant 1 F7
- **Target**: merged finding M16 (Note) and "Rejected claims" (the line-168 claim)
- **Rationale**: X-005 and C-008 won by Variant 2 (95%); Variant 1 conceded
- **Risk**: Low

## Merged finding specification (the content the merge must carry)

Every verdict below rests on the orchestrator's own re-read in this run (paths are repository-relative to `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1`; "plan" is `.dev/tasks/to-do/TASK-WF-incrementC1CForT-20261215-043640/TASK-WF-incrementC1CForT-20261215-043640.md`; "brief" is `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; "page" is `docs/designs/sc-iteration-clickup.md`; "copy" is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md`; "skill" is `src/superclaude/skills/sc-iteration-clickup-protocol/`).

### Blocking

**M1. Tasks 1 and 2 ban a phrase that two untouched codes must keep.**
- Claim: Task 1's acceptance says "nothing was written" appears nowhere in `data/error-codes.json`, and Task 2's says it appears nowhere in the skill folder, while Task 1 freezes the other 31 told sentences byte for byte. Two of those sentences contain the phrase, so neither check can pass.
- Raised by: card 1 F1; card 2 F1.
- Verdict: confirmed. Re-read: plan:37, :41, :52; skill `data/error-codes.json:209` (`E-CLK-APPROVAL-STALE`) and `:217` (`E-CLK-NOT-APPROVED`); skill `refs/errors.md:31`, `:32`.
- Grade: Blocking (no permitted edit meets plan:41 or :52; the review gate of plan:27 stops the run).
- Fix: plan:41, replace "the text \"nothing was written\" appears nowhere in the file" with "the `told` of `E-CLK-STATE-INVALID` no longer contains \"nothing was written\" (`E-CLK-APPROVAL-STALE` and `E-CLK-NOT-APPROVED` keep it)". Plan:52, replace the folder-wide check with "the `E-CLK-STATE-INVALID` row of `refs/errors.md` no longer contains \"nothing was written\"".

**M2. Task 3 must pass the data tests before Task 4 repairs what Task 1 broke.**
- Claim: after Task 1 removes `note_in_s9` from `E-CLK-RATE-LIMITED` and `E-CLK-READ`, `SECOND_FIELDS` still expects it on both, so the clean-file test, the second-fields test and Task 3's own new "no problem" test fail, and the "second field missing" case raises `KeyError`. Task 3 requires a pass; only Task 4, which depends on Task 3, repairs it.
- Raised by: card 1 F2 (its cite `test_data_files.py:186-187` is wrong; the comparison is at `:164-167`); card 2 F2.
- Verdict: confirmed. Re-read: plan:56, :62, :64, :68, :70; `tests/skills/iteration_clickup/test_data_files.py:64-65`, `:164-167`, `:262-263`, `:266-271`, `:328`.
- Grade: Blocking.
- Fix: "The `SECOND_FIELDS` edit and the repair of 'second field missing' (pop `note_in_s9` from `E-CLK-PAGE-CAP`) land before any Task 3 check runs: move them from Task 4 into Task 3, or make Task 4 depend on Task 1 and Task 3 depend on Task 4 (Task 1 changes no `kind`, so the count checks still pass at Task 4)." Moving only Task 3's pytest line to Task 4 is not enough, because plan:62's new test also needs an empty problem list on the real data (invariant probe INV-019, accepted by both advocates).

**M3. Task 10 forbids the command its own acceptance runs, and that command can write in the other worktree.**
- Claim: plan:141 says to run no git command in the planning worktree; plan:145 runs `git -C ... status --short` there and compares with a "before the copy" state that no step records. `git status` refreshes and writes the index by default, a write outside the one file Task 10 may touch, and it lists an untracked file by path only, so it cannot show whether the other files of that folder were touched.
- Raised by: card 1 F6 (contradiction and missing "before" state); card 2 F5 (contradiction).
- Verdict: confirmed. Re-read: plan:141, :145; git-status manual, section BACKGROUND REFRESH ("git status will automatically refresh the index, updating the cached stat information from the working tree and writing out the result"), and `git --no-optional-locks` in the git manual.
- Grade: Blocking (the check cannot be run without breaking plan:141, cannot be evaluated without a baseline, and running it acts outside the declared scope).
- Fix: replace plan:145 with "Before the `cp`, save `sha256sum` of every file in `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/` to `./artifacts/t10-before.sha256`; after it, save the same to `./artifacts/t10-after.sha256`; the two lists differ only in the `design-spec.md` line." Keep plan:141's ban on git commands there.

**M4. Task 8's phrase grep also matches a true sentence that Task 8 may not edit.**
- Claim: plan:124 requires the grep for "what the planning skill reads" over the page and the copy to print nothing, but page:163 and copy:165 ("Section 12 gives the whole call and what the planning skill reads back") also match; plan:120 edits only row 255 (copy 257), and plan:125 allows only this task's lines in each diff.
- Raised by: neither card (the Variant 2 advocate in Round 2).
- Verdict: confirmed. Re-read: page:163, :255; copy:165, :257; plan:120, :124, :125.
- Grade: Blocking.
- Fix: in plan:124, replace the grep for "what the planning skill reads" with a grep for the row text, `rg -n 'its outcome table, what the planning skill reads' docs/designs/sc-iteration-clickup.md .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` prints nothing.

### Medium

**M5. Task 5 says each S9 test fails when `note_in_s9` returns, but the driver never reads that flag.**
- Claim: plan:89 says each of tests A, B and C fails when `E-CLK-RATE-LIMITED` or `E-CLK-READ` gets `note_in_s9: true` back. Tests A and B drive the driver, which loads the data file but uses only a code's `kind`; only test C can fail on that change.
- Raised by: card 1 F3.
- Verdict: confirmed. Re-read: skill `scripts/iterclick.py:635-640` (loads the data), `:852-855` (uses `kind` only); a search of the skill folder finds `note_in_s9` only in `data/error-codes.json`.
- Grade: Medium (the builder can meet plan:89 by having A and B also assert the data fields; both advocates agree).
- Fix: plan:89, "Test C fails when `E-CLK-RATE-LIMITED` or `E-CLK-READ` gets `note_in_s9: true` back; tests A and B fail when the expected stop code or its exit is changed in the test (shown once by the builder ...)."

**M6. Task 3 asks for a duplicate-name assert that can never fail.**
- Claim: plan:58 asks the rewritten test to assert that `EXPECTED_CODES` has no duplicate name; `EXPECTED_CODES` is a dict literal, so its keys are unique at run time. After the change the test's name (`..._named_once_with_its_exit_and_kind`) promises "once" and "exit" but checks neither.
- Raised by: card 1 F4; the name point is invariant probe INV-012.
- Verdict: confirmed. Re-read: `tests/skills/iteration_clickup/test_data_files.py:23-56`, `:341-344`; a repeated literal key is caught by ruff's Pyflakes rules (`pyproject.toml:186` selects `F`; Task 11 runs ruff), and a code lost that way shows as "not in the expected table" (`test_data_files.py:133-136`).
- Grade: Medium.
- Fix: plan:58, drop "that `EXPECTED_CODES` has no duplicate name and"; keep "every kind in it is in `KINDS`"; rename the test to what it checks (for example `test_every_expected_kind_is_a_known_kind`).

**M7. Task 7's read-section checker has no rule for telling "read" from "not read", and plain name matching fails on this contract.**
- Claim: plan:107 reports "a key flagged `False` named as read" with no scope or layout. `plan_hash` is `False` under `state.json` and `True` under `approvals.tsv`; `iteration.end` is `True` under `facts.json` and `iteration end` is `False` under `plan/map.json`; Task 6 must also write a sentence naming the `False` entries. Short `True` keys (`key`, `line`, `schema`, `iteration`) sit inside other names, so a missing one is never reported. `handoff/features/*.md` has one `False` key, yet `plan_hash` reads every file under `handoff/`, so "that file is not read" would be false.
- Raised by: card 1 F5 (its cites `inputs.py:240`, `:252`, `:274-278` are wrong; the entries are at `:61`, `:73`); refinements from invariant probe INV-013, INV-014, INV-016.
- Verdict: confirmed. Re-read: skill `scripts/lib/inputs.py:61`, `:64`, `:71`, `:73`, `:83`, `:85`, `:94`, `:97`, `:99`, `:105`, `:325-331`, `:354-356`; plan:96, :99, :107.
- Grade: Medium (the builder writes both the section and the checker, so it can be met).
- Fix: Task 6 (plan:96): "Write one block per file; list each key as a backticked token under 'read' and each `False` entry under 'not read' in that file's block; name `handoff/features/*.md` as hashed (its text between BUILT-START and BUILT-END enters the plan hash), with only its S3 text unread." Task 7 (plan:107): "Match whole backticked tokens inside each file's block; report a `False` key only when it is in that file's 'read' list; build the failing cases on distinctive keys."

**M8. Task 6 treats "flagged True" as "really read", which the code does not back for one key.**
- Claim: plan:96 says the keys really read are the entries flagged `True`. The flag means the planning skill's first increment writes the key; `plan/map.json` `iteration` is flagged `True` but no reader uses it by name (the title comes from `facts.json`); it enters only the plan hash through `plan/*`.
- Raised by: neither card (invariant probe INV-005; accepted by both advocates).
- Verdict: confirmed. Re-read: skill `scripts/lib/inputs.py:49-53`, `:94`, `:350-353`, `:410-422`, `:479-563` (`plan_projection` reads `schema`, `stories`, `features`, `tasks` of `plan/map.json`; title from `facts.json` at `:558`).
- Grade: Medium.
- Fix: plan:96, replace "the keys that are really read (the entries of `READ_CONTRACT` flagged `True`)" with "every key flagged `True`, saying for each whether a reader uses it by name or it enters only the plan hash (as `plan/map.json` `iteration` does)"; align plan:99 with it.

**M9. Task 1 keeps an unbacked "after its retries" in the `E-CLK-READ` meaning, and Task 5 assumes a failed read is retried.**
- Claim: brief:7 orders the meaning of `E-CLK-READ` corrected from the driver; plan:36 rewords only its S9 clause. The helper retries only a 429 on a read; a timeout or a 5xx fails at once, so "A read failed after its retries" is not what the driver does. Plan:80's "a read failure that survives its retries (a timeout or a 5xx on every try)" rests on the same mistake (harmless: one forced failure is enough).
- Raised by: neither card (invariant probe INV-006; both advocates qualified it to the meaning).
- Verdict: confirmed. Re-read: skill `scripts/lib/clickup_api.py:13`, `:172`, `:186-195`, `:216-223`; skill `scripts/iterclick.py:331-336`; skill `data/error-codes.json:167`, `:168`; plan:36, :37, :80.
- Grade: Medium.
- Fix: plan:36, "Reword the `meaning` of `E-CLK-READ` from the driver: drop both the S9 clause and 'after its retries' (for example 'A ClickUp read failed; the run stops, at S9 as at every other step.')." Plan:80, "a read failure (one forced timeout or 5xx is enough; the helper retries only a 429)". The same words in the `told` (`:168`) stay, because plan:37 freezes the other told sentences and F-4 covers only `E-CLK-STATE-INVALID`; Task 11 records them in the result file as an open item.

**M10. No step commits or pushes the branch.**
- Claim: brief:3 requires "push the branch; no pull request". Plan:26 only permits a push; Task 11 stages `.dev/tasks` and stops, and `/sc:implement` without `--commit-tasks` never commits, so following the plan alone leaves nothing new on the remote. The result file and the plan review reports sit outside `.dev/tasks` and would be left out.
- Raised by: card 2 F4; the files point is invariant probe INV-004.
- Verdict: confirmed as a gap. Re-read: brief:3; plan:26, :151; `~/.claude/skills/sc-implement-protocol/refs/commit-step.md:117`; the finished C-1b plan `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/TASK-WF-planIncrementC1B-20261215-024600.md` names "push" only at line 27 (as a word the skill text must avoid), yet its work is commit `1ba4ac196`, which the remote branch holds.
- Grade: Medium, not Blocking: the brief lists the push among the builder's rules beside steps that are not plan tasks ("read its review", "then `/sc:implement`"), and the C-1b plan, run under the same rules, left the push to the builder after `/sc:implement`. Nothing is lost; the plan only fails to say where the push happens.
- Fix: add to Task 11: "After `/sc:implement` ends, the builder commits the changed files, the result file, this plan's review folder under `.dev/reflect/` and `.dev/tasks` (never `.claude/`), and pushes the branch to `origin`; no pull request."

**M11. Task 11's final acceptance checks only part of what the brief requires of the result.**
- Claim: plan:151 orders every item of brief:17 (what changed per finding, test and lint output, deviations, what is not verified) plus F-6 and the open question, but the acceptance (plan:153-156) checks only exit codes, `.claude/` staging, no placeholder and three named changes. Nothing checks the protected files of plan:22 or the size-number rule of plan:20.
- Raised by: card 2 F6.
- Verdict: confirmed. Re-read: plan:20, :22, :151, :153-156; brief:17.
- Grade: Medium (no deliverable is omitted; the instructions carry it, the check is thin).
- Fix: add to plan:153-156: "The result file has a part for each of F-1 to F-5, N-1 and N-2 with its files, records F-6 as not fixed, lists the deviations (Task 8's row reword among them) and what is not verified." and "`git diff --name-only HEAD` lists no path under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, `src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`, or a package that was already under `.dev/tasks/done/` or `.dev/tasks/archive/`; the diff adds no line that sets a maximum count or length."

**M12. Task 5's "temporary edit that is undone" names no safe way to undo it.**
- Claim: plan:89 asks the builder to show a failing test by a temporary edit that is undone. Tasks 1 to 5 are uncommitted at that point, so undoing with `git checkout` or `git restore` of `data/error-codes.json` or `test_finish.py` would wipe Task 1's edits or Task 5's new tests, and `git stash` is shared with other worktrees. A reverse edit that is off by one byte would leave a stray change that breaks Task 1's diff check (plan:40).
- Raised by: neither card (shared assumption A-002 and invariant probe INV-001; the calibrator's question b; both advocates graded it Medium).
- Verdict: confirmed. Re-read: plan:40, :89; `~/.claude/skills/sc-implement-protocol/refs/commit-step.md:117`.
- Grade: Medium (the plan does not order a git undo, so following it does not by itself lose data).
- Fix: plan:89, add "Make the temporary edit and its undo with the Edit tool; save `sha256sum` of the file before the edit and show it equal after the undo; never undo with `git checkout`, `git restore` or `git stash`."

**M13. Task 11 excuses failures "that also occur on commit `1ba4ac196`" without naming a baseline.**
- Claim: plan:154 needs to know which failures occur on `1ba4ac196`, the branch head the plan starts from. Rerunning that commit with Tasks 1 to 10 uncommitted needs a checkout or a stash, which risks the uncommitted work. A recorded run of the same tests and more already exists.
- Raised by: neither card (invariant probe INV-007; both advocates graded it Medium).
- Verdict: confirmed. Re-read: plan:154; `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md:26` (3584 passed, 2 skipped; log `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/artifacts/t10-tests.log`, which exists).
- Grade: Medium.
- Fix: plan:154, "... except failures that also appear in the C-1b run recorded in `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/artifacts/t10-tests.log` (it ran these tests and more); never check out, stash or reset to rerun the base commit."

### Note

**M14. Task 8 rewords the page's `refs/return-contract.md` row without an order or a stated reason (a deviation: Drift, harmless).**
- Claim: plan:120 replaces "what the planning skill reads" in page row 255 (copy 257). Brief:9 orders only the ref paragraph; the verification offered "add the paragraph" or "remove the words from the page", not a reword. The new words agree with page:957, which says the read contract `iteration-plan-read/1` is stated in `refs/return-contract.md`.
- Raised by: card 1 F8 (labelled "Necessary deviation"); card 2 counted no deviation ("Necessary deviation: 0").
- Verdict: confirmed as a deviation; label corrected to Drift. A Necessary deviation is forced by a technical constraint and documented with a clear rationale (`~/.claude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md:42`); a change with no mapping, no rationale and no contradiction is Drift (`:58`, `:95`). Re-read: plan:120; page:255, :957; brief:9; `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md:144`.
- Grade: Note.
- Fix: authorize it. Add to Task 8 one line of reason ("page line 957 places the read contract in this ref, and the old words can be read as what wave 13 reads of the contract") and list the reword under deviations in the result file.

**M15. Plan line 24 handles the brief's stop clause without citing it, and calls the design one answer.**
- Claim: brief:14 says "if the driver is wrong against the design, stop and write the question in the result file". Plan:24 names the conflict, keeps the design rows and orders the question into the result file, but does not cite brief:14 or say why the run does not halt, and frames the question as "what the design says" although the design gives two answers for S9.
- Raised by: card 2 F3, narrowed in the debate (its Blocking claim is rejected; see "Rejected claims").
- Verdict: confirmed as narrowed. Re-read: brief:7, :14; plan:24, :85; page:493, :817, :819, :821 (agree with the driver: only the page cap is a note at S9) against page:864-866 ("stop (in S9 a note only)" for all three codes); `verification-clickup.md:143` (cites the data, the tests and `SKILL.md:111`, never page rows 864 to 866).
- Grade: Note.
- Fix: plan:24, add "Brief line 14 says to stop and write the question when the driver is wrong against the design. The design is split on S9 (page rows 493, 817, 819 and 821 agree with the driver; rows 864 to 866 do not), brief line 7 orders the data corrected from the driver, and this increment changes neither the driver nor the design rows, so its edits are the same whatever the owner answers: the run does not halt." Word the result-file question as "the design is split" with both row sets.

**M16. Task 4's "two failing cases" and the test file's "all 32 codes" docstring are loose.**
- Claim: plan:70 says "Fix the two failing cases" of the second-field block, but only "second field missing" changes; "second field on another code" stays on `E-CLK-AUTH` and still fails as it should. The module docstring says `EXPECTED_CODES` "names all 32 codes", a count that goes stale when a code is added.
- Raised by: card 1 F7 (its claim that the `KIND_COUNTS` loop is at `:188-190` is rejected; see "Rejected claims").
- Verdict: confirmed. Re-read: plan:70; `tests/skills/iteration_clickup/test_data_files.py:5`, `:328`, `:329-331`.
- Grade: Note.
- Fix: plan:70, "Fix the failing case 'second field missing' (pop `note_in_s9` from `E-CLK-PAGE-CAP`); 'second field on another code' needs no change." Task 3: reword the docstring at `test_data_files.py:5` so it names no count (for example "`EXPECTED_CODES` names every code literally with its exit and kind").

**M17. Plan line 33 gives wrong driver line numbers.**
- Claim: plan:33 places `_duplicate_scan` "about line 3318" and "its caller about lines 3328 to 3340"; line 3317 is `_duplicate_ids`, `_duplicate_scan` starts at 3328 and its caller is at 3611.
- Raised by: neither card (the Variant 1 advocate in Round 1).
- Verdict: confirmed. Re-read: skill `scripts/iterclick.py:3317`, `:3328`, `:3611`.
- Grade: Note (the function names still lead the builder to the code).
- Fix: plan:33, "`_duplicate_scan` about line 3328 and its caller about line 3611".

**M18. Task 8's test run is said to guard the design page, but neither test reads it.**
- Claim: plan:126 runs two test files "(the tests that read the design page keep passing)"; neither file refers to the page or the copy.
- Raised by: neither card (invariant probe INV-008).
- Verdict: confirmed. Re-read: plan:126; a search of `tests/skills/test_iteration_clickup_protocol.py` and `tests/commands/test_iteration_clickup_command.py` for `docs/designs`, `sc-iteration-clickup.md` or `design-spec` finds nothing.
- Grade: Note (the greps and the diff check are what verify Task 8).
- Fix: plan:126, drop the parenthesis, or say the run only shows that nothing else broke.

**M19. Two kept failing-case names still state counts.**
- Claim: once `KIND_COUNTS` is gone, the case names "33rd code" and "third wait" read as limits that nothing enforces, against plan:20 ("a count may appear only as a measured fact, never as a limit"); plan:63 keeps "33rd code" by name.
- Raised by: neither card (invariant probe INV-011).
- Verdict: confirmed. Re-read: `tests/skills/iteration_clickup/test_data_files.py:316`, `:324`; plan:20, :63.
- Grade: Note.
- Fix: Task 3, rename "33rd code" to "code not in the expected table" and "third wait" to "kind changed to wait", and update plan:63 to the new name.

### Rejected claims (must not appear as defects)
- Card 1 F7, first part: "the `KIND_COUNTS` loop is at `test_data_files.py:188-190`, not about line 168; line 168 is the `KINDS` check". False: `:168` is `for kind, number in KIND_COUNTS.items():`, `:147` is the `KINDS` check, and `:186-190` sit inside `check_vocabulary`. The plan's "about line 168" is right. Card 1's advocate withdrew it.
- Card 2 F3 as stated: "the plan replaces the required stop on a driver and design disagreement with continued work; Blocking". No required halt is established: the clause sits in the "Do not touch ... the driver's behaviour" list (brief:14), brief:7 orders the data corrected from the driver, the design is split (page:493, :817, :819, :821 against :864-866), and plan:24 records the question. The residual wording point is M15. Card 2's advocate lowered it to a Note.
- Card 2, adherence summary: "The complete units are the read-contract restoration, ...". False on re-read (M7, M8).
- Card 2, "Necessary deviation: 0" and "Drift" on all six findings: corrected. Findings 1, 2 and 5 of card 2 are defects inside the plan, not departures from the brief; the one deviation is M14.

### Settled questions (the caller's a to d)
- (a) Does Task 11's test list need `tests/skills/test_iteration_plan_protocol.py`? No. That module reads the planning skill's own data: `SKILL_DIR` is `sc-iteration-plan-protocol` (`tests/skills/test_iteration_plan_protocol.py:23`), `check_error_codes(skill)` reads `skill/data/error-codes.json` and expects 37 codes (`:254-259`), and it is called with `SKILL_DIR` (`:498`) and copies of it (`:666`, `:672`, `:682`, `:691`). Every test that reads the ClickUp skill's data file is under `tests/skills/iteration_clickup/` or is `tests/skills/test_iteration_clickup_protocol.py` (search of `tests/` for `error-codes.json`), and Task 11 runs both. The plan package's grounding file is wrong on this point (`.dev/tasks/to-do/TASK-WF-incrementC1CForT-20261215-043640/artifacts/codegraph-grounding.md:20`); the plan text itself (plan:42) does not list that module.
- (b) Is Task 5's temporary edit then undo safe? Not as written: see M12 (no undo method while Tasks 1 to 5 are uncommitted; a git undo would wipe them) and M5 (the `note_in_s9` half of the demonstration cannot make tests A and B fail).
- (c) Is Task 8's reword of the return-contract row a Necessary deviation? No. It is a deviation, but the taxonomy's Necessary needs a technical constraint and a stated rationale (`deviation-taxonomy.md:42`); the plan states none and the restored paragraph alone fixes F-3, so it is Drift (`:58`, `:95`). It is harmless (it agrees with page:957); recommended decision: authorize it (M14).
- (d) Does plan line 24 satisfy the brief's "if the driver is wrong against the design, stop and write the question in the result file"? Yes in substance: it writes the question, changes neither the driver nor the design rows, and follows brief:7; the design is split, so "the driver is wrong against the design" is not established. The residual is wording (M15). Caveat: brief:17 uses "stop" for halting the run, and the verification never looked at page rows 864 to 866, so the brief's author probably did not foresee this conflict; the owner may still read "stop" as a halt.

### Counts by grade
Blocking 4 (M1 to M4); Medium 9 (M5 to M13); Note 6 (M14 to M19). Total 19. From both cards: M1, M2, M3. From card 1 only: M5, M6, M7, M14, M16. From card 2 only: M10, M11, M15. From neither card (debate or probe, each re-read by the orchestrator): M4, M8, M9, M12, M13, M17, M18, M19.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-003 | Variant 2's three labels per row (Drift, Blocking, MEDIUM) | One grade per merged finding under the caller's rule; Variant 2's advocate conceded (95%) |
| C-004, X-003 | Variant 2's "Necessary deviation: 0" and "Drift" on every finding | Only M14 is a deviation; the other findings are defects inside the plan (95%) |
| C-006, X-004 | Variant 2's "Tasks 3, 5, 7 covered; read contract fully adherent" | Refuted by `inputs.py:61` against `:73` and `iterclick.py:854`; base findings kept (95%) |
| X-002, C-007 | Variant 2 F3 at Blocking (a required halt) | No required halt is established (brief:7, design split); kept only as the Note M15 (90%; C-007 unresolved on which card did better, not on the grade) |
| (grade of V2 F4) | Push omission at Blocking (Missing) | Medium: the push is a builder step after `/sc:implement`, as in the C-1b run under the same rules (both advocates, Round 2) |
| (grade of V2 F6) | Final acceptance at Blocking (Missing) | Medium: plan:151 carries every item; only the check is thin (both advocates) |
| (base F3 at Blocking) | Variant 2's advocate's Round 1 call to raise base F3 to Blocking | Withdrawn by that advocate in Round 2: the builder can meet plan:89 as written |
| (K2 option b) | Moving only Task 3's pytest line to Task 4 | Insufficient (INV-019, accepted by both advocates in the forced round) |
| S-001, S-002 | Variant 2's task-by-task table as the output's skeleton | The output is one list of findings, as the caller asked; the coverage map is not carried over |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Merged M1 or M2 cites a wrong line | Restore the base row's evidence |
| 2 | Medium | M3's grade or fix disputed by the plan's owner | The base row (Medium) and both advocates' Round 2 files are on disk |
| 3 | Low | M4 wrong if the page changes before the fix | Re-run the grep of M4 |
| 4 | Low | M10 or M11 graded differently by the caller | Grades and reasons are stated per row |
| 5 | Low | A corrected line is wrong | Each line was re-read in this run |
| 6 | Medium | The list holds findings neither reviewer raised | Each says "Raised by: neither card" and names its source; remove those rows to get the two-card list |
| 7 | Medium | Relabelling M14 or narrowing M15 disputed | Rejected-claims section keeps the original claims |
| 8 | Low | None beyond Change 1 | Restore the base F7 row |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-15T06:20:00Z
