# Reviewer 2 brief (persona: qa)

Review a PLAN (a tasklist) against its SPEC before execution. This is the SECOND plan of the increment: the first plan failed its review, and its merged findings M1 to M19 are in the grounding hunks. Check that each prior blocking finding (M1 to M4) is resolved, still open or regressed in this plan, and look for new defects. Audit the supplied hunks and tables; you are read-only. Plan: .dev/tasks/to-do/TASK-WF-incrementC1Cv2-20261215-055028/TASK-WF-incrementC1Cv2-20261215-055028.md. Spec: .dev/tasks/to-do/TASK-WF-incrementC1Cv2-20261215-055028/source.md. Also Read the plan fully.

## T1 card excerpt

### qa slice (coverage and acceptance)

- Every task has acceptance criteria; the task order is 1, 2, 3 (dep 1), 4 (dep 3), 5 (dep 1), 6, 7 (dep 6), 8, 9, 10 (dep 8), 11. The final acceptance lists the protected paths and a grep for an added size limit.
- Check that each requirement R-1 to R-10 and each rule of the brief is covered by an acceptance criterion that can be run.

### refactorer slice (structure)

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T04:37:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1

### .dev/tasks/to-do/TASK-WF-incrementC1Cv2-20261215-055028/TASK-WF-incrementC1Cv2-20261215-055028.md:1-31

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-incrementC1Cv2-20261215-055028
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Increment C-1c: fix what the independent verification of C-1b found in the ClickUp skill (second plan)

Source: ./source.md
Goal: The data file, the tests, the refs and the design text of the ClickUp skill `sc-iteration-clickup-protocol` agree with what the driver really does at S9 and with each other (R-1 to R-7): no exact code count fails a data test, the S9 flags, the `E-CLK-READ` meaning and the told sentence of `E-CLK-STATE-INVALID` say only what the skill can back, `refs/return-contract.md` states what this skill reads of a planning run, the design citations and wording are corrected in both design copies, and the second design copy in the planning worktree is identical to the tracked one; the result file records everything, including F-6 as not fixed (R-8 to R-10).

## Constraints

- The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md` (findings F-1 to F-5, N-1, N-2). The first plan of this increment failed its review; the report is `.dev/reflect/pre-incrementC1CForT-20261215043934/REPORT.md` and this plan fixes its findings. Verify each cited line before editing it; the lines in the brief were true at commit `1ba4ac196`.
- No replacement size number anywhere: a count may appear only as a measured fact, never as a limit, and a closed list is compared by name.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit: any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, the planning skill or its tests (`tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), anything under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (the driver's behaviour is fixed; the S9 tests only document it), the audit items 9 to 11, or the brainstorm history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md` and the result file.
- Finding F-6 (the C-1b plan review ran as Tier 1 with one reviewer) is not fixed here. It is recorded in the result file only.
- Open question on S9 (brief line 14 says to stop and write the question in the result file when the driver is wrong against the design). The design is split: page rows 493, 817, 819 and 821 of `docs/designs/sc-iteration-clickup.md` agree with the driver (only the page cap is a note at S9), and rows 864 to 866 say "stop (in S9 a note only)" for `E-CLK-RATE-LIMITED`, `E-CLK-READ` and the page cap. Brief line 7 orders the data corrected from the driver, and this increment changes neither the driver nor those design rows, so its edits are the same whatever the owner answers and the run does not halt. Task 11 writes the question into the result file with both row sets.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`). No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 11). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff pinned by the project (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 10 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`.

## Phase 1: The data file says what the driver does

```

### .dev/reflect/pre-incrementC1CForT-20261215043934/adversarial/merged-review.md:14-172

```markdown
## Findings (de-duplicated, verified)

### Blocking

<!-- Source: Base (original, modified): Variant 1 F1, with Variant 2 F1 and the fix wording of the specification, merged per Change #1 -->
**M1. Tasks 1 and 2 ban a phrase that two untouched codes must keep.**
- Claim: Task 1's acceptance says "nothing was written" appears nowhere in `data/error-codes.json`, and Task 2's says it appears nowhere in the skill folder, while Task 1 freezes the other 31 told sentences byte for byte. Two of those sentences contain the phrase, so neither check can pass.
- Raised by: card 1 F1; card 2 F1.
- Verdict: confirmed. Re-read: plan:37, :41, :52; skill `data/error-codes.json:209` (`E-CLK-APPROVAL-STALE`) and `:217` (`E-CLK-NOT-APPROVED`); skill `refs/errors.md:31`, `:32`.
- Grade: Blocking (no permitted edit meets plan:41 or :52; the review gate of plan:27 stops the run).
- Fix: plan:41, replace "the text \"nothing was written\" appears nowhere in the file" with "the `told` of `E-CLK-STATE-INVALID` no longer contains \"nothing was written\" (`E-CLK-APPROVAL-STALE` and `E-CLK-NOT-APPROVED` keep it)". Plan:52, replace the folder-wide check with "the `E-CLK-STATE-INVALID` row of `refs/errors.md` no longer contains \"nothing was written\"".

<!-- Source: Base (original, modified): Variant 1 F2 (cite corrected from :186-187 to :164-167), with Variant 2 F2 fix wording and invariant probe INV-019, merged per Change #1 -->
**M2. Task 3 must pass the data tests before Task 4 repairs what Task 1 broke.**
- Claim: after Task 1 removes `note_in_s9` from `E-CLK-RATE-LIMITED` and `E-CLK-READ`, `SECOND_FIELDS` still expects it on both, so the clean-file test, the second-fields test and Task 3's own new "no problem" test fail, and the "second field missing" case raises `KeyError`. Task 3 requires a pass; only Task 4, which depends on Task 3, repairs it.
- Raised by: card 1 F2 (its cite `test_data_files.py:186-187` is wrong; the comparison is at `:164-167`); card 2 F2.
- Verdict: confirmed. Re-read: plan:56, :62, :64, :68, :70; `tests/skills/iteration_clickup/test_data_files.py:64-65`, `:164-167`, `:262-263`, `:266-271`, `:328`.
- Grade: Blocking.
- Fix: "The `SECOND_FIELDS` edit and the repair of 'second field missing' (pop `note_in_s9` from `E-CLK-PAGE-CAP`) land before any Task 3 check runs: move them from Task 4 into Task 3, or make Task 4 depend on Task 1 and Task 3 depend on Task 4 (Task 1 changes no `kind`, so the count checks still pass at Task 4)." Moving only Task 3's pytest line to Task 4 is not enough, because plan:62's new test also needs an empty problem list on the real data (invariant probe INV-019, accepted by both advocates).

<!-- Source: Base (original, modified): Variant 1 F6 (contradiction and missing "before" state), with Variant 2 F5 (grade) and invariant probe INV-020 (fix), merged per Change #2 -->
**M3. Task 10 forbids the command its own acceptance runs, and that command can write in the other worktree.**
- Claim: plan:141 says to run no git command in the planning worktree; plan:145 runs `git -C ... status --short` there and compares with a "before the copy" state that no step records. `git status` refreshes and writes the index by default, a write outside the one file Task 10 may touch, and it lists an untracked file by path only, so it cannot show whether the other files of that folder were touched.
- Raised by: card 1 F6 (contradiction and missing "before" state); card 2 F5 (contradiction).
- Verdict: confirmed. Re-read: plan:141, :145; git-status manual, section BACKGROUND REFRESH ("git status will automatically refresh the index, updating the cached stat information from the working tree and writing out the result"), and `git --no-optional-locks` in the git manual.
- Grade: Blocking (the check cannot be run without breaking plan:141, cannot be evaluated without a baseline, and running it acts outside the declared scope).
- Fix: replace plan:145 with "Before the `cp`, save `sha256sum` of every file in `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/` to `./artifacts/t10-before.sha256`; after it, save the same to `./artifacts/t10-after.sha256`; the two lists differ only in the `design-spec.md` line." Keep plan:141's ban on git commands there.

<!-- Source: debate (Variant 2 advocate, Round 2 new evidence 1), re-read by the orchestrator, merged per Change #3 -->
**M4. Task 8's phrase grep also matches a true sentence that Task 8 may not edit.**
- Claim: plan:124 requires the grep for "what the planning skill reads" over the page and the copy to print nothing, but page:163 and copy:165 ("Section 12 gives the whole call and what the planning skill reads back") also match; plan:120 edits only row 255 (copy 257), and plan:125 allows only this task's lines in each diff.
- Raised by: neither card (the Variant 2 advocate in Round 2).
- Verdict: confirmed. Re-read: page:163, :255; copy:165, :257; plan:120, :124, :125.
- Grade: Blocking.
- Fix: in plan:124, replace the grep for "what the planning skill reads" with a grep for the row text, `rg -n 'its outcome table, what the planning skill reads' docs/designs/sc-iteration-clickup.md .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` prints nothing.

### Medium

<!-- Source: Base (original, modified): Variant 1 F3, merged per Change #5 -->
**M5. Task 5 says each S9 test fails when `note_in_s9` returns, but the driver never reads that flag.**
- Claim: plan:89 says each of tests A, B and C fails when `E-CLK-RATE-LIMITED` or `E-CLK-READ` gets `note_in_s9: true` back. Tests A and B drive the driver, which loads the data file but uses only a code's `kind`; only test C can fail on that change.
- Raised by: card 1 F3.
- Verdict: confirmed. Re-read: skill `scripts/iterclick.py:635-640` (loads the data), `:852-855` (uses `kind` only); a search of the skill folder finds `note_in_s9` only in `data/error-codes.json`.
- Grade: Medium (the builder can meet plan:89 by having A and B also assert the data fields; both advocates agree).
- Fix: plan:89, "Test C fails when `E-CLK-RATE-LIMITED` or `E-CLK-READ` gets `note_in_s9: true` back; tests A and B fail when the expected stop code or its exit is changed in the test (shown once by the builder ...)."

<!-- Source: Base (original, modified): Variant 1 F4, with invariant probe INV-012 (the test-name point), merged per Change #5 -->
**M6. Task 3 asks for a duplicate-name assert that can never fail.**
- Claim: plan:58 asks the rewritten test to assert that `EXPECTED_CODES` has no duplicate name; `EXPECTED_CODES` is a dict literal, so its keys are unique at run time. After the change the test's name (`..._named_once_with_its_exit_and_kind`) promises "once" and "exit" but checks neither.
- Raised by: card 1 F4; the name point is invariant probe INV-012.
- Verdict: confirmed. Re-read: `tests/skills/iteration_clickup/test_data_files.py:23-56`, `:341-344`; a repeated literal key is caught by ruff's Pyflakes rules (`pyproject.toml:186` selects `F`; Task 11 runs ruff), and a code lost that way shows as "not in the expected table" (`test_data_files.py:133-136`).
- Grade: Medium.
- Fix: plan:58, drop "that `EXPECTED_CODES` has no duplicate name and"; keep "every kind in it is in `KINDS`"; rename the test to what it checks (for example `test_every_expected_kind_is_a_known_kind`).

<!-- Source: Base (original, modified): Variant 1 F5 (cites corrected from inputs.py:240, :252, :274-278 to :61, :73), with invariant probe INV-013, INV-014, INV-016, merged per Change #5 -->
**M7. Task 7's read-section checker has no rule for telling "read" from "not read", and plain name matching fails on this contract.**
- Claim: plan:107 reports "a key flagged `False` named as read" with no scope or layout. `plan_hash` is `False` under `state.json` and `True` under `approvals.tsv`; `iteration.end` is `True` under `facts.json` and `iteration end` is `False` under `plan/map.json`; Task 6 must also write a sentence naming the `False` entries. Short `True` keys (`key`, `line`, `schema`, `iteration`) sit inside other names, so a missing one is never reported. `handoff/features/*.md` has one `False` key, yet `plan_hash` reads every file under `handoff/`, so "that file is not read" would be false.
- Raised by: card 1 F5 (its cites `inputs.py:240`, `:252`, `:274-278` are wrong; the entries are at `:61`, `:73`); refinements from invariant probe INV-013, INV-014, INV-016.
- Verdict: confirmed. Re-read: skill `scripts/lib/inputs.py:61`, `:64`, `:71`, `:73`, `:83`, `:85`, `:94`, `:97`, `:99`, `:105`, `:325-331`, `:354-356`; plan:96, :99, :107.
- Grade: Medium (the builder writes both the section and the checker, so it can be met).
- Fix: Task 6 (plan:96): "Write one block per file; list each key as a backticked token under 'read' and each `False` entry under 'not read' in that file's block; name `handoff/features/*.md` as hashed (its text between BUILT-START and BUILT-END enters the plan hash), with only its S3 text unread." Task 7 (plan:107): "Match whole backticked tokens inside each file's block; report a `False` key only when it is in that file's 'read' list; build the failing cases on distinctive keys."

<!-- Source: invariant probe (INV-005), neither card, merged per Change #6 -->
**M8. Task 6 treats "flagged True" as "really read", which the code does not back for one key.**
- Claim: plan:96 says the keys really read are the entries flagged `True`. The flag means the planning skill's first increment writes the key; `plan/map.json` `iteration` is flagged `True` but no reader uses it by name (the title comes from `facts.json`); it enters only the plan hash through `plan/*`.
- Raised by: neither card (invariant probe INV-005; accepted by both advocates).
- Verdict: confirmed. Re-read: skill `scripts/lib/inputs.py:49-53`, `:94`, `:350-353`, `:410-422`, `:479-563` (`plan_projection` reads `schema`, `stories`, `features`, `tasks` of `plan/map.json`; title from `facts.json` at `:558`).
- Grade: Medium.
- Fix: plan:96, replace "the keys that are really read (the entries of `READ_CONTRACT` flagged `True`)" with "every key flagged `True`, saying for each whether a reader uses it by name or it enters only the plan hash (as `plan/map.json` `iteration` does)"; align plan:99 with it.

<!-- Source: invariant probe (INV-006), neither card, merged per Change #6 -->
**M9. Task 1 keeps an unbacked "after its retries" in the `E-CLK-READ` meaning, and Task 5 assumes a failed read is retried.**
- Claim: brief:7 orders the meaning of `E-CLK-READ` corrected from the driver; plan:36 rewords only its S9 clause. The helper retries only a 429 on a read; a timeout or a 5xx fails at once, so "A read failed after its retries" is not what the driver does. Plan:80's "a read failure that survives its retries (a timeout or a 5xx on every try)" rests on the same mistake (harmless: one forced failure is enough).
- Raised by: neither card (invariant probe INV-006; both advocates qualified it to the meaning).
- Verdict: confirmed. Re-read: skill `scripts/lib/clickup_api.py:13`, `:172`, `:186-195`, `:216-223`; skill `scripts/iterclick.py:331-336`; skill `data/error-codes.json:167`, `:168`; plan:36, :37, :80.
- Grade: Medium.
- Fix: plan:36, "Reword the `meaning` of `E-CLK-READ` from the driver: drop both the S9 clause and 'after its retries' (for example 'A ClickUp read failed; the run stops, at S9 as at every other step.')." Plan:80, "a read failure (one forced timeout or 5xx is enough; the helper retries only a 429)". The same words in the `told` (`:168`) stay, because plan:37 freezes the other told sentences and F-4 covers only `E-CLK-STATE-INVALID`; Task 11 records them in the result file as an open item.

<!-- Source: Variant 2 F4, with invariant probe INV-004 (the files point), merged per Change #4 -->
**M10. No step commits or pushes the branch.**
- Claim: brief:3 requires "push the branch; no pull request". Plan:26 only permits a push; Task 11 stages `.dev/tasks` and stops, and `/sc:implement` without `--commit-tasks` never commits, so following the plan alone leaves nothing new on the remote. The result file and the plan review reports sit outside `.dev/tasks` and would be left out.
- Raised by: card 2 F4; the files point is invariant probe INV-004.
- Verdict: confirmed as a gap. Re-read: brief:3; plan:26, :151; `~/.claude/skills/sc-implement-protocol/refs/commit-step.md:117`; the finished C-1b plan `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/TASK-WF-planIncrementC1B-20261215-024600.md` names "push" only at line 27 (as a word the skill text must avoid), yet its work is commit `1ba4ac196`, which the remote branch holds.
- Grade: Medium, not Blocking: the brief lists the push among the builder's rules beside steps that are not plan tasks ("read its review", "then `/sc:implement`"), and the C-1b plan, run under the same rules, left the push to the builder after `/sc:implement`. Nothing is lost; the plan only fails to say where the push happens.
- Fix: add to Task 11: "After `/sc:implement` ends, the builder commits the changed files, the result file, this plan's review folder under `.dev/reflect/` and `.dev/tasks` (never `.claude/`), and pushes the branch to `origin`; no pull request."

<!-- Source: Variant 2 F6, merged per Change #4 -->
**M11. Task 11's final acceptance checks only part of what the brief requires of the result.**
- Claim: plan:151 orders every item of brief:17 (what changed per finding, test and lint output, deviations, what is not verified) plus F-6 and the open question, but the acceptance (plan:153-156) checks only exit codes, `.claude/` staging, no placeholder and three named changes. Nothing checks the protected files of plan:22 or the size-number rule of plan:20.
- Raised by: card 2 F6.
- Verdict: confirmed. Re-read: plan:20, :22, :151, :153-156; brief:17.
- Grade: Medium (no deliverable is omitted; the instructions carry it, the check is thin).
- Fix: add to plan:153-156: "The result file has a part for each of F-1 to F-5, N-1 and N-2 with its files, records F-6 as not fixed, lists the deviations (Task 8's row reword among them) and what is not verified." and "`git diff --name-only HEAD` lists no path under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, `src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`, or a package that was already under `.dev/tasks/done/` or `.dev/tasks/archive/`; the diff adds no line that sets a maximum count or length."

<!-- Source: debate/invariant probe (shared assumption A-002, INV-001), neither card, merged per Change #6 -->
**M12. Task 5's "temporary edit that is undone" names no safe way to undo it.**
- Claim: plan:89 asks the builder to show a failing test by a temporary edit that is undone. Tasks 1 to 5 are uncommitted at that point, so undoing with `git checkout` or `git restore` of `data/error-codes.json` or `test_finish.py` would wipe Task 1's edits or Task 5's new tests, and `git stash` is shared with other worktrees. A reverse edit that is off by one byte would leave a stray change that breaks Task 1's diff check (plan:40).
- Raised by: neither card (shared assumption A-002 and invariant probe INV-001; the calibrator's question b; both advocates graded it Medium).
- Verdict: confirmed. Re-read: plan:40, :89; `~/.claude/skills/sc-implement-protocol/refs/commit-step.md:117`.
- Grade: Medium (the plan does not order a git undo, so following it does not by itself lose data).
- Fix: plan:89, add "Make the temporary edit and its undo with the Edit tool; save `sha256sum` of the file before the edit and show it equal after the undo; never undo with `git checkout`, `git restore` or `git stash`."

<!-- Source: invariant probe (INV-007), neither card, merged per Change #6 -->
**M13. Task 11 excuses failures "that also occur on commit `1ba4ac196`" without naming a baseline.**
- Claim: plan:154 needs to know which failures occur on `1ba4ac196`, the branch head the plan starts from. Rerunning that commit with Tasks 1 to 10 uncommitted needs a checkout or a stash, which risks the uncommitted work. A recorded run of the same tests and more already exists.
- Raised by: neither card (invariant probe INV-007; both advocates graded it Medium).
- Verdict: confirmed. Re-read: plan:154; `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md:26` (3584 passed, 2 skipped; log `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/artifacts/t10-tests.log`, which exists).
- Grade: Medium.
- Fix: plan:154, "... except failures that also appear in the C-1b run recorded in `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/artifacts/t10-tests.log` (it ran these tests and more); never check out, stash or reset to rerun the base commit."

### Note

<!-- Source: Base (original, modified): Variant 1 F8, label corrected from Necessary deviation to Drift, merged per Change #7 -->
**M14. Task 8 rewords the page's `refs/return-contract.md` row without an order or a stated reason (a deviation: Drift, harmless).**
- Claim: plan:120 replaces "what the planning skill reads" in page row 255 (copy 257). Brief:9 orders only the ref paragraph; the verification offered "add the paragraph" or "remove the words from the page", not a reword. The new words agree with page:957, which says the read contract `iteration-plan-read/1` is stated in `refs/return-contract.md`.
- Raised by: card 1 F8 (labelled "Necessary deviation"); card 2 counted no deviation ("Necessary deviation: 0").
- Verdict: confirmed as a deviation; label corrected to Drift. A Necessary deviation is forced by a technical constraint and documented with a clear rationale (`~/.claude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md:42`); a change with no mapping, no rationale and no contradiction is Drift (`:58`, `:95`). Re-read: plan:120; page:255, :957; brief:9; `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md:144`.
- Grade: Note.
- Fix: authorize it. Add to Task 8 one line of reason ("page line 957 places the read contract in this ref, and the old words can be read as what wave 13 reads of the contract") and list the reword under deviations in the result file.

<!-- Source: Variant 2 F3, narrowed from Blocking to Note in the debate, merged per Change #7 -->
**M15. Plan line 24 handles the brief's stop clause without citing it, and calls the design one answer.**
- Claim: brief:14 says "if the driver is wrong against the design, stop and write the question in the result file". Plan:24 names the conflict, keeps the design rows and orders the question into the result file, but does not cite brief:14 or say why the run does not halt, and frames the question as "what the design says" although the design gives two answers for S9.
- Raised by: card 2 F3, narrowed in the debate (its Blocking claim is rejected; see "Rejected claims").
- Verdict: confirmed as narrowed. Re-read: brief:7, :14; plan:24, :85; page:493, :817, :819, :821 (agree with the driver: only the page cap is a note at S9) against page:864-866 ("stop (in S9 a note only)" for all three codes); `verification-clickup.md:143` (cites the data, the tests and `SKILL.md:111`, never page rows 864 to 866).
- Grade: Note.
- Fix: plan:24, add "Brief line 14 says to stop and write the question when the driver is wrong against the design. The design is split on S9 (page rows 493, 817, 819 and 821 agree with the driver; rows 864 to 866 do not), brief line 7 orders the data corrected from the driver, and this increment changes neither the driver nor the design rows, so its edits are the same whatever the owner answers: the run does not halt." Word the result-file question as "the design is split" with both row sets.

<!-- Source: Base (original, modified): Variant 1 F7 (the loop-line claim moved to Rejected claims), merged per Change #8 -->
**M16. Task 4's "two failing cases" and the test file's "all 32 codes" docstring are loose.**
- Claim: plan:70 says "Fix the two failing cases" of the second-field block, but only "second field missing" changes; "second field on another code" stays on `E-CLK-AUTH` and still fails as it should. The module docstring says `EXPECTED_CODES` "names all 32 codes", a count that goes stale when a code is added.
- Raised by: card 1 F7 (its claim that the `KIND_COUNTS` loop is at `:188-190` is rejected; see "Rejected claims").
- Verdict: confirmed. Re-read: plan:70; `tests/skills/iteration_clickup/test_data_files.py:5`, `:328`, `:329-331`.
- Grade: Note.
- Fix: plan:70, "Fix the failing case 'second field missing' (pop `note_in_s9` from `E-CLK-PAGE-CAP`); 'second field on another code' needs no change." Task 3: reword the docstring at `test_data_files.py:5` so it names no count (for example "`EXPECTED_CODES` names every code literally with its exit and kind").

<!-- Source: debate (Variant 1 advocate, Round 1, K13; plan line 33), neither card, merged per Change #6 -->
**M17. Plan line 33 gives wrong driver line numbers.**
- Claim: plan:33 places `_duplicate_scan` "about line 3318" and "its caller about lines 3328 to 3340"; line 3317 is `_duplicate_ids`, `_duplicate_scan` starts at 3328 and its caller is at 3611.
- Raised by: neither card (the Variant 1 advocate in Round 1).
- Verdict: confirmed. Re-read: skill `scripts/iterclick.py:3317`, `:3328`, `:3611`.
- Grade: Note (the function names still lead the builder to the code).
- Fix: plan:33, "`_duplicate_scan` about line 3328 and its caller about line 3611".

<!-- Source: invariant probe (INV-008), neither card, merged per Change #6 -->
**M18. Task 8's test run is said to guard the design page, but neither test reads it.**
- Claim: plan:126 runs two test files "(the tests that read the design page keep passing)"; neither file refers to the page or the copy.
- Raised by: neither card (invariant probe INV-008).
- Verdict: confirmed. Re-read: plan:126; a search of `tests/skills/test_iteration_clickup_protocol.py` and `tests/commands/test_iteration_clickup_command.py` for `docs/designs`, `sc-iteration-clickup.md` or `design-spec` finds nothing.
- Grade: Note (the greps and the diff check are what verify Task 8).
- Fix: plan:126, drop the parenthesis, or say the run only shows that nothing else broke.

<!-- Source: invariant probe (INV-011), neither card, merged per Change #6 -->
**M19. Two kept failing-case names still state counts.**
- Claim: once `KIND_COUNTS` is gone, the case names "33rd code" and "third wait" read as limits that nothing enforces, against plan:20 ("a count may appear only as a measured fact, never as a limit"); plan:63 keeps "33rd code" by name.
- Raised by: neither card (invariant probe INV-011).
- Verdict: confirmed. Re-read: `tests/skills/iteration_clickup/test_data_files.py:316`, `:324`; plan:20, :63.
- Grade: Note.
- Fix: Task 3, rename "33rd code" to "code not in the expected table" and "third wait" to "kind changed to wait", and update plan:63 to the new name.
```

### src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json:109-170

```json
      "told": "The token's account and the writer in the team file must be the same person."
    },
    {
      "code": "E-CLK-STATE-INVALID",
      "exit": 4,
      "kind": "stop",
      "steps": ["S0 to S9"],
      "meaning": "The state root is unusable, or one iteration's journal or mapping is unreadable or contradicts itself; the stop applies to that iteration.",
      "told": "The state folder or one iteration's records cannot be trusted at the path shown; nothing was written for that iteration."
    },
    {
      "code": "E-CLK-ITERATION-KEY",
      "exit": 5,
      "kind": "wait",
      "steps": ["S0 of a plan-run start"],
      "meaning": "The iteration key is bound to another iteration id, or another id has the same dates.",
      "told": "This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again."
    },
    {
      "code": "E-CLK-PREVIOUS-MISSING",
      "exit": 2,
      "kind": "stop",
      "steps": ["S0"],
      "meaning": "The previous iteration named or found has no mapping and no receipt import.",
      "told": "The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none."
    },
    {
      "code": "E-CLK-IMPORT-UNMATCHED",
      "exit": 4,
      "kind": "stop",
      "steps": ["S0", "S2"],
      "meaning": "A receipt item of this run's iteration matches no wanted item, so a push could create its twin.",
      "told": "A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan."
    },
    {
      "code": "E-CLK-PAGE-CAP",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S1", "S2", "S6", "S9"],
      "meaning": "A listing reached the page limit before ClickUp's last page flag or an empty page.",
      "told": "A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again."
    },
    {
      "code": "E-CLK-RATE-LIMITED",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S0", "S1", "S6 to S9"],
      "meaning": "HTTP 429 that the helper's rule does not absorb.",
      "told": "ClickUp asked us to slow down; run resume after the time shown."
    },
    {
      "code": "E-CLK-READ",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S0", "S1", "S6 to S9"],
      "meaning": "A read failed after its retries; in S9 the duplicate scan is marked incomplete instead.",
      "told": "A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again."
    },
    {
```

### tests/skills/iteration_clickup/test_data_files.py:60-70

```python
SECOND_FIELDS = {
    "E-CLK-AMBIGUOUS": ("kind_in_plan_run", "finding"),
    "E-CLK-UNMAPPED-MATCH": ("kind_in_derive", "finding"),
    "E-CLK-PAGE-CAP": ("note_in_s9", True),
    "E-CLK-RATE-LIMITED": ("note_in_s9", True),
    "E-CLK-READ": ("note_in_s9", True),
    "E-CLK-CONFIG-MISSING": ("contract_status", "skipped"),
    "E-CLK-NO-TOKEN": ("contract_status", "skipped"),
}
KIND_COUNTS = {"wait": 2, "finding": 3, "stop-no-block": 1, "stop": 26}

```

### tests/skills/iteration_clickup/test_data_files.py:123-170

```python
def check_error_codes(data):
    problems = []
    codes = data.get("codes")
    if not isinstance(codes, list):
        return ["codes is not a list"]
    names = [c.get("code") for c in codes]
    for name in {n for n in names if names.count(n) > 1}:
        problems.append(f"{name}: listed twice")
    if len(codes) != 32:
        problems.append(f"{len(codes)} codes, not 32")
    for name in set(EXPECTED_CODES) - set(names):
        problems.append(f"{name}: missing from the data file")
    for name in set(names) - set(EXPECTED_CODES):
        problems.append(f"{name}: not in the expected table")
    counts = {}
    for item in codes:
        name = item.get("code")
        if not isinstance(name, str) or not name.startswith("E-CLK-"):
            problems.append(f"{name!r}: does not start with E-CLK-")
        code_exit = item.get("exit")
        in_range = isinstance(code_exit, int) and not isinstance(code_exit, bool)
        if code_exit is not None and not (in_range and 0 <= code_exit <= 5):
            problems.append(f"{name}: exit {code_exit!r} is not null or 0 to 5")
        kind = item.get("kind")
        if kind not in KINDS:
            problems.append(f"{name}: kind {kind!r} is not one of {sorted(KINDS)}")
        counts[kind] = counts.get(kind, 0) + 1
        if name in EXPECTED_CODES and (code_exit, kind) != EXPECTED_CODES[name]:
            problems.append(
                f"{name}: exit and kind are {(code_exit, kind)}, expected {EXPECTED_CODES[name]}"
            )
        steps = item.get("steps")
        if not (
            isinstance(steps, list)
            and steps
            and all(isinstance(s, str) and s.strip() for s in steps)
        ):
            problems.append(f"{name}: steps is not a non-empty list of words")
        for field in ("meaning", "told"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                problems.append(f"{name}: {field} is empty")
        extras = {k: v for k, v in item.items() if k not in CODE_KEYS}
        wanted = SECOND_FIELDS.get(name)
        if extras != ({wanted[0]: wanted[1]} if wanted else {}):
            problems.append(f"{name}: second fields are {extras}, expected {wanted}")
    for kind, number in KIND_COUNTS.items():
        if counts.get(kind, 0) != number:
            problems.append(f"{counts.get(kind, 0)} codes of kind {kind}, not {number}")
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:785-803

```python
def _as_stop(error, verb):
    """The ``_Stop`` a typed error stands for, or None when the error is not one this skill names."""
    if isinstance(error, _Stop):
        return error
    if isinstance(error, state.StateError):
        stop = _Stop(
            error.code, **({"iteration": error.iteration} if error.iteration else {})
        )
        stop.detail, stop.message = error.detail, error.message
        return stop
    if isinstance(error, team_config.ConfigError):
        return _Stop(error.code, key=error.key_path)
    if isinstance(error, inputs.InputError):
        return _Stop(error.code, detail=error.detail)
    if isinstance(error, clickup_api.ClickUpError) and error.reason != "not_allowed":
        stop = _stop_for(clickup_api, error, verb)
        if error.retry_at:
            stop.fields["retry_after"] = _iso(error.retry_at)
        return stop
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py:41-107

```python
SCHEMA = "iteration-plan-read/1"
MAP_SCHEMAS = ("iteration-plan-map/1",)
RECORD_FIRST_LINES = ("Status: incomplete", "Status: complete")
UNBUILT_LINE = "wave {n} not built in this version"
WAVES = range(
    13
)  # waves 0 to 12; wave 13 is the wave that calls this skill and is never checked

# Every file this module may open in a planning run folder (a pattern relative to the run folder; ``*`` also crosses
# folders), with the keys of each and whether the planning skill's first increment (I-1) really writes the key.
# ``False`` is UNVERIFIED against a real run: the design's contract names the key, the built planning skill does not
# write it. The first block of ``plan/map.json`` and ``state.json`` are the shapes I-1 really has (a replay of I-1
# in ``test_inputs_contract.py`` checks them); the keys flagged ``False`` are not read by this module.
READ_CONTRACT = {
    "schema": SCHEMA,
    "files": {
        "state.json": {
            "waves.<n>.status": True,  # "ok" once the wave's last verb ended ok (waves 0 to 7 and 10 in a real run)
            "qa.plan": True,  # wave 9 has no waves.9 record in I-1: a plan review round was prepared
            "waves.<n>.ended": False,  # design 12.6: ends_<n>() held on the current input hashes
            "plan_hash": False,  # design 12.6: the current plan hash (recomputed here instead)
        },
        "record.md": {
            "first line": True,  # Status: incomplete or Status: complete
            "wave <n> not built in this version": True,  # waves 8, 11 and 12 in I-1
        },
        "facts.json": {
            "iteration.id": True,
            "iteration.title": True,
            "iteration.start": True,
            "iteration.end": True,  # always written by I-1; may be missing (E-CLK-NO-DUE-DATE is the intake verb's)
        },
        "approvals.tsv": {"plan_hash": True, "line": True},
        "config.lock.json": {
            "people[].id": True,
            "people[].name": True,
            "people[].role": True,
            "features[].id": True,
            "features[].name": True,
            "time_zone": True,
            "clickup_skill": True,  # only when the team file sets it
        },
        "keys.tsv": {"key": True, "repo": True, "number": True},
        "plan/map.json": {
            "schema": True,
            "features[].id": True,
            "features[].stories": True,
            "tasks[].id": True,
            "tasks[].feature": True,
            "tasks[].person": True,
            "tasks[].themes[].stories": True,
            "stories.<key>.title": True,
            "stories.<key>.task": True,
            "iteration": True,  # I-1: the iteration's title only
            "iteration id": False,
            "iteration start": False,
            "iteration end": False,
        },
        "handoff/features/*.md": {"the feature's text for the S3 worker": False},
        # read only to compute the plan hash
        "rulings.tsv": {"whole file": True},
        "apply-plan.tsv": {"whole file": True},
        "cards/*": {"whole file": True},
        "plan/*": {"whole file": True},
        "handoff/*": {"text between BUILT-START and BUILT-END": True},
    },
}
```

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-incrementC1Cv2-20261215-055028/source.md:1-38

```markdown
Increment C-1c for the ClickUp skill (src/superclaude/skills/sc-iteration-clickup-protocol). Fix what the independent verification found; spec is /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md (findings F-1 to F-5, N-1, N-2; F-6 is recorded in the result file only) with evidence in /home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md. No replacement size number anywhere; do not touch the planning skill, the driver's behaviour, or finished plan packages; result file .dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md.

## Requirements (added for the second plan; ids let the review map them)

- R-1: F-1 of the brief. `tests/skills/iteration_clickup/test_data_files.py` lines 69, 131, 168, 342, 344: the exact counts (`KIND_COUNTS`, `len(codes) != 32`, `len(EXPECTED_CODES) == 32`) become named-list set checks, with a failing case each; a code added later must not fail the data test by count alone.
- R-2: F-2 of the brief. In `data/error-codes.json` correct the two S9 flags (`note_in_s9` on `E-CLK-RATE-LIMITED` and `E-CLK-READ`) and the meaning of `E-CLK-READ` from the driver (`scripts/iterclick.py`), correct the test pin at `test_data_files.py:63-65`, and add a test that runs the S9 path against a stubbed 429 and a stubbed failed read (a fake transport, no live call) and asserts what the driver really does.
- R-3: F-4 of the brief. The told sentence of `E-CLK-STATE-INVALID` promises "nothing was written for that iteration"; reword it to what the skill can back, in the data and in `refs/errors.md:20`.
- R-4: F-3 of the brief. Restore, in `refs/return-contract.md`, the paragraph of what this skill reads of a planning run (schema `iteration-plan-read/1`), written from a census of `scripts/lib/inputs.py`: only what the code really reads.
- R-5: F-5 of the brief. Copy the corrected tracked design copy over the untracked second copy in the planning worktree (the one allowed write outside this worktree).
- R-6: N-1 of the brief. Correct the developer guide line citations in the design page and design copy (1250 to 1251, 1211 to 1212, and the size pair 1211 and 1212 to 1212 and 1213).
- R-7: N-2 of the brief. Replace the word "router" for the skill file with "protocol file" in the one test name and the one page row.
- R-8: F-6 is recorded in the result file only; the plan review of C-1b (Tier 1, one reviewer) is not fixed.
- R-9: Rules of the brief: no replacement size number anywhere; do not touch the planning skill or its tests, the driver's behaviour, finished plan packages, or audit items 9 to 11; `uv run`, ruff pinned 0.15.20; never stage `.claude/`; `make sync-dev` and `make verify-sync`; stub-first; no live ClickUp call; push the branch; no pull request.
- R-10: The result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`: what changed per finding, test and lint output, deviations, what is not verified; review cap three attempts per task.

## Revision 1: the first plan failed its review (route: regenerate)

The first plan (`TASK-WF-incrementC1CForT-20261215-043640`, now archived) was reviewed at Tier 2; the report is `.dev/reflect/pre-incrementC1CForT-20261215043934/REPORT.md` (merged findings in `adversarial/merged-review.md` beside it). It had 4 blocking findings. The new plan must fix these (text the new plan must not repeat is listed after them):

- M1 (blocking): the first plan's Tasks 1 and 2 banned the phrase "nothing was written" across the whole data file and the whole skill folder, but `E-CLK-APPROVAL-STALE` (`error-codes.json:209`, `refs/errors.md:31`) and `E-CLK-NOT-APPROVED` (`:217`, `refs/errors.md:32`) keep it. Fix: the acceptance names only the `E-CLK-STATE-INVALID` sentence and row.
- M2 (blocking): the first plan's Task 3 had to pass the data tests before its Task 4 repaired `SECOND_FIELDS` and the "second field missing" case, which Task 1 breaks. Fix: the pin repair (`SECOND_FIELDS`, the case that pops `note_in_s9`) comes before any task that needs a passing data test; the count change depends on it.
- M3 (blocking): the first plan's Task 10 forbade git in the planning worktree and then ran `git status` there (which also writes that worktree's index, and shows an untracked file by path only). Fix: save `sha256sum` of every file of that folder before and after the copy under `./artifacts/` of the package; the two lists differ only in the `design-spec.md` line; no git command there.
- M4 (blocking): the first plan's Task 8 grep for "what the planning skill reads" also matches a true sentence at page line 163 and copy line 165 that Task 8 may not edit. Fix: grep for the row text `its outcome table, what the planning skill reads`.

Text the new plan must not repeat (Medium findings that counted toward the route, and Notes):

- M5: do not claim that tests A and B of the S9 test fail when `note_in_s9` returns: the driver never reads that flag; only the data test can fail on it. Tests A and B fail when the expected stop code or exit is changed.
- M6: do not ask for a duplicate-name assert on the dict literal `EXPECTED_CODES` (its keys are unique by construction); keep "every kind is in `KINDS`" and rename the test to what it checks.
- M7 and M8: the read-contract checker needs a rule for read versus not read: one block per file in the ref, each key as a backticked token under "read" or "not read"; name `handoff/features/*.md` as hashed (its text between BUILT-START and BUILT-END enters the plan hash) with only its S3 text unread; say for every key flagged `True` whether a reader uses it by name or it only enters the plan hash (as `plan/map.json` `iteration` does); the checker matches whole backticked tokens inside each file's block and reports a `False` key only when it is in that file's "read" list.
- M9: the helper retries only a 429 on a read, so do not write "after its retries" for a failed read: reword the `E-CLK-READ` meaning without it ("A ClickUp read failed; the run stops, at S9 as at every other step"), use one forced timeout or 5xx for the failed-read stub, and leave the same words in the `told` sentence of `E-CLK-READ` (error-codes.json:168), recording them as an open item in the result file.
- M10: add the commit-and-push step: after `/sc:implement` ends, the builder commits the changed files, the result file, the plan review folders under `.dev/reflect/` and `.dev/tasks` (never `.claude/`) and pushes the branch to `origin`; no pull request.
- M11: the final acceptance names a part of the result file for each of F-1 to F-5, N-1 and N-2, F-6 as not fixed, the deviations and what is not verified; and checks that the diff touches none of the protected paths and adds no line that sets a maximum count or length.
- M12: the temporary edit that shows a test failing is made and undone with the Edit tool, with `sha256sum` of the file before the edit and equal after the undo; never undo with `git checkout`, `git restore` or `git stash`.
- M13: failures that "also occur on the base" are judged against the recorded C-1b run `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/artifacts/t10-tests.log`; never check out, stash or reset to rerun the base.
- M14: authorize the reword of the `refs/return-contract.md` row of the page: add the reason (page line 957 places the read contract in this ref, and the old words can be read as what wave 13 reads of the contract) and list it as a deviation in the result file.
- M15: the plan states, next to the open question, that brief line 14 says to stop when the driver is wrong against the design; that the design is split on S9 (page rows 493, 817, 819 and 821 agree with the driver, rows 864 to 866 do not); that brief line 7 orders the data corrected from the driver; and that this increment changes neither the driver nor those design rows, so its edits are the same whatever the owner answers and the run does not halt.
- M16 to M19: Task "fix the second-field case" names only the case that fails (`second field missing`, pop from `E-CLK-PAGE-CAP`); the docstring at `test_data_files.py:5` names no count; `_duplicate_scan` is at about line 3328 and its caller at about line 3611 of `iterclick.py`; the Task 8 test run proves only that nothing else broke (neither test reads the design page); the failing-case names "33rd code" and "third wait" are renamed ("code not in the expected table", "kind changed to wait") so no name states a count.
- Settled by the review: the planning skill's test module `tests/skills/test_iteration_plan_protocol.py` reads the planning skill's own error-codes file, so it is not a dependent of this skill's data file and does not belong in the test list.
```

### /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md:1-17

```markdown
# Brief: increment C-1c, fix what the independent verification of C-1b found (workflow, then implement)

From Clay, 15 Dec 2026: run both skill reworks through the proper pipeline end to end and make sure they are fixed correctly. The independent verification of C-1b (`/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md`) passed with no Blocking finding and six Medium findings. Clay's bar is "fixed correctly", so you fix the ones that are defects before any pull request opens. You are a supervised builder for the general IronFlow coordinator session. Work in `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1`, branch `clayphi/iteration-clickup-build-c1` (C-0, C-1 and C-1b are on it). Same rules as `iteration-clickup-skill-build-c1b.md` in this folder (new plan with `/sc:workflow ... --depth standard --handoff none`, read its review, then `/sc:implement`; do not edit finished plan packages; no replacement size number anywhere; `uv run`; ruff pinned `0.15.20`; never stage `.claude/`; `make sync-dev` and `make verify-sync`; stub-first; plain English, no em dashes; push the branch; no pull request).

## Fix these (finding ids are the verification's; verify each cited line first)
- **F-1**: `tests/skills/iteration_clickup/test_data_files.py` lines 69, 131, 168, 342, 344: exact counts (`KIND_COUNTS`, `len(codes) != 32`, `len(EXPECTED_CODES) == 32`) become named-list set checks, with a failing case each. A new error code added later must not fail the data test by count alone.
- **F-2**: `data/error-codes.json` says a rate limit and a failed read at S9 are notes (`note_in_s9`), and the meaning of `E-CLK-READ` says the S9 scan is marked incomplete. The driver (`scripts/iterclick.py` about lines 785 to 801, 847 and 3328 to 3340) stops on both. Correct the two flags and the meaning from the driver, and the test pin at `test_data_files.py:63-65`. Add a test that runs the S9 path against a stubbed 429 and a stubbed failed read (a fake transport, no live call) and asserts what the driver really does, so the data cannot drift again.
- **F-4**: the told sentence of `E-CLK-STATE-INVALID` promises "nothing was written for that iteration". Reword it to what the skill can back, in the data and in `refs/errors.md:20`, so the Told column stays equal to the data.
- **F-3**: the design page (`docs/designs/sc-iteration-clickup.md:255`) says `refs/return-contract.md` holds what the planning skill reads, and the ref holds only what the skill writes. Restore the paragraph, written from a census of `scripts/lib/inputs.py` (schema `iteration-plan-read/1`): only what the code really reads, nothing from memory.
- **F-5**: the second copy of the design in `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (untracked, another worktree) still has the old text. Copy the corrected tracked design copy over it (the two must be identical); this is the one write outside your worktree that is allowed.
- **N-1**: the developer guide lines cited by the design page and design copy are one too early (1250 should be 1251, 1211 should be 1212). Correct the citations.
- **N-2**: replace the word "router" for the skill file with "protocol file" in the one test name and the one page row (`tests/skills/test_iteration_clickup_protocol.py:585`, `docs/designs/sc-iteration-clickup.md:235`).

Do not touch: F-6 (record it in your result file only), the planning skill or its tests, the driver's behaviour (the S9 test documents it; if the driver is wrong against the design, stop and write the question in the result file), item 9 to 11 of the audit.

## Result file
`.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md` in this worktree (stub first, then fill): what changed per finding, test and lint output, deviations, what is not verified. Review cap: three attempts per task, then stop and write it down.
```

## Coverage slice

## Coverage (Step 1B.0 two-pass extraction)

Pass 1 (labelled ids): R-1 to R-10 of source.md, each matched by exact token in the tasklist: R-1 Task 4; R-2 Tasks 1, 3, 5; R-3 Tasks 1, 2; R-4 Tasks 6, 7, 8; R-5 Task 10; R-6 Task 8; R-7 Tasks 8, 9; R-8, R-9, R-10 Task 11. `parsed_count = 10`, `coverage_pct = 1.0000`.

Pass 2 (inferred rows, each a verbatim quote of source.md, all in the Revision 1 section): INF-001 to INF-015 cover the fixes of M1 to M15 and M17. Containment (content-word ratio of at least 0.6 against one task): INF-001 Task 2 (0.83), INF-002 Task 3 (0.71), INF-003 Task 5 (0.64), INF-004 Task 8 (0.89), INF-005 Task 5 (1.00), INF-006 Task 4 (0.75), INF-007 Task 6 (0.75), INF-008 Task 5 (0.71), INF-009 Task 11 (0.60), INF-011 Task 5 (1.00), INF-012 Task 11 (1.00), INF-015 Task 1 (1.00); none: INF-010 (0.50), INF-013 (0.50), INF-014 (0.50). `coverage_pct_union = 0.8800` (22 of 25), `unmapped_requirements_union = [INF-010, INF-013, INF-014]`, `S_dev_density = 0.12`. `inferred_count (15) > parsed_count (10)`: `coverage_degraded: parsed-sparse`, so the Tier 1 stop is forbidden; `S_domains = 3` (code, tests, docs) also escalates (rule 4).

The three unmapped rows are phrased differently in the plan: INF-010 is the final acceptance of Task 11 (no added line that sets a maximum count or length); INF-013 is in Task 8 ("Task 11 lists it under deviations") and Task 11; INF-014 is in the Constraints open-question bullet ("the run does not halt"). [INFERRED] they are covered; the matcher compares with one task only.

## Prior findings to check (from the first review)
