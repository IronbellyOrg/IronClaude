# Round 1 statement: advocate for variant 2 (reviewer-2-card, qa)

## Position summary
Variant 2 found two things the other card missed: a pass condition that no build can literally meet, and test homes that are not set up per test. It also missed the more serious faults: a gap in the scaffold safety check and three checks that a wrong build would pass, so variant 1 is the stronger card and variant 2's verdict of FAIL stands for partly the wrong reasons.

## Steelman of the other variant
- Variant 1 compared the check with the write. The check follows the final link (`init_lite.py:206`), but the write replaces the link itself (`:233`).
- It asked of each test whether a wrong build could still pass it, and found three where it could.
- These faults could let a broken product ship. None of variant 2's findings could.

## Strengths claimed
1. The pass condition "no test reads or writes outside `tmp_path`" (plan:52) cannot be met. The required tests run the real installer, which reads and copies the shipped files (`install_agents.py:31`, `:71`; `test_install_keep.py:384-388`). Only variant 2 saw this.
2. The plan says "Every test uses a home under pytest's `tmp_path`" (plan:22), then supplies one shared `mktemp` home. `test_install_keep.py` sets no home, and `tests/conftest.py:175-210` redirects only a memory folder. The source asks for a per-test home (source.md:61).
3. Variant 2 saw that the by-hand home lacks the seeded files (source.md:69-74) and that the coverage matrix records only the introductory sentence.

## Weaknesses identified in the other variant
1. It missed the impossible pass condition (plan:52).
2. It counted the safety rules as met and raised nothing on per-test homes.
3. It graded the dropped seeding step as form only. A named setup step is substance, though minor.
4. It graded the early deletion of the old codegraph version Medium, although fixing it changes a decision the plan states outright (plan:86).
5. It overstates the window for that deletion. After the first link change (`install_codegraph.py:351`), discovery normally finds the new copy and the reuse path is not reached. The full span to line 353 applies only when the user owns that link.
6. Its proposed parent-folder check leaves the linked `.claude/skills` layout open, as it admits itself.

## Concessions
- Variant 2 missed the scaffold gap, both weak note and reuse tests, the missing report-file check and the early deletion.
- Its sentence that the scaffold, reuse and note work "have explicit delivery instructions" was too generous.
- Its by-hand home finding is overgraded. `init_lite.py` never reads the home folder, so the seeded files cannot change the result.
- Its per-test home finding is overgraded, and it applies only to the scaffold and kept-file tests. The codegraph tests already get a per-test home (`test_install_codegraph.py:64-70`).
- Its card says "Blocking" in the text and "MEDIUM" in the severity column of the same rows.
- I ran nothing. All pass and fail predictions come from reading the code.

## Position per diff point
- S-001 (card shape): no finding.
- C-001 (scaffold link gap): variant 1 is right. Blocking (Safety): the command can still write inside `.claude/`, against source.md:15.
- C-002 (reuse test): variant 1 is right. Blocking (Decision): the first install already set `current` and "complete", so those assertions cannot fail.
- C-003 (names in the new note): variant 1 is right. Blocking (Decision): plan:110 cites a test that edits nothing as proof that unchanged files are not named.
- C-004 (no report file when refused): variant 1 is right. Blocking (Decision): a build that writes the report and then refuses passes plan:38.
- C-005 (old version deleted a run early): variant 1 is right on substance. Blocking (Decision), not Medium: plan:86 names the choice. The window is narrow.
- C-006 (unseeded by-hand home): neither grade is right. Medium.
- C-007 (line numbers): variant 1 is right. Note: the block is `install_templates.py:100-105`.
- C-008 (per-test home): variant 2 is right that it is real. Medium, not Blocking: the real home is still protected.
- C-009 (impossible pass condition): variant 2 is right. Blocking (Decision): a literal per-task check would fail Task 1. The fix is one sentence.
- X-001 (grade of the unseeded home): Medium.
- X-002 (are the test-home rules delivered): variant 2 is right that they are not fully delivered. Medium.
- X-003 (are the changes and checks delivered): variant 1 is right.

## Shared assumptions
- A-001 (a recorded folder that prints the pinned version is trustworthy): QUALIFY. It is whole when created, because a checksum-verified unpack is moved into place in one rename (`install_codegraph.py:328-350`). Later damage that still prints the version is not detected, which the source accepts (source.md:26).
- A-002 (a check that cannot fail or pass is blocking): QUALIFY. It blocks when the plan offers it as acceptance or proof of a stated behaviour, and a wrong build would pass or a right build would fail. A wish for extra coverage does not block.

## Extra points
- E-1 (grade of the report-file check): real, same defect as C-004, Blocking (Decision). Count it once.
- E-2 (reuse skips the checksum): not a plan defect. The source asks for the version check, and unlisted folders are already trusted the same way (`:296-301`).
- E-3 (receipt after reuse): no separate defect. The missed flag is C-005 and the weak test is C-002.
- E-4 (report file through a link): real but narrow. It needs a link inside `.claude/` pointing out that is also broken or carries the report marker. Medium, follow-up: the behavior predates this plan.
- E-5 (other link shapes): no further defect beyond C-001. Links into `.claude/` are refused, and plan:64 checks all targets before writing. The home `.claude` is out of scope.
- E-6 (new notes break exact output): no defect found. Notes appear only for differing files, and I saw no exact-message assertion in the installer tests I searched.
- E-7 (dry run unchecked): not a plan defect. A dry run writes nothing.
- E-8 (link swapped between check and write): not a plan defect. The source asks only for a check before writing.

Files are under `/home/coder/workspaces/worktrees/IronClaude/issue-1766`; the plan is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md`.
