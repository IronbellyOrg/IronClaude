# Round 1 statement: advocate for variant 1 (reviewer-1-card, analyzer)

Short names: "plan" and "source" are the two files in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/`. Code files are in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/`, test files in `.../issue-1766/tests/cli/`.

## Position summary
Variant 1 found the defects that change what gets built or what gets accepted: one hole in the scaffold guard and three checks that pass a wrong build. Variant 2 missed all four, but it is right on one criterion that cannot pass and on two setup gaps.

## Steelman of the other variant
An executor follows the plan's steps and is judged on its criteria. A criterion that cannot pass, or a setup step the source names and the plan drops, is a defect even when the product code is right. Variant 2 checked the source's safety rules literally and caught gaps that my card counted as met.

## Strengths claimed
1. **The guard has a real hole.** The check follows the last link (`init_lite.py:206`). The write replaces that entry instead (`:233`). If `refs` links into `.claude/skills/x` and `README.md` there links outside, the check passes. With `--force`, or with a broken link, the file inside `.claude/` is replaced.
2. **A second layout also gets through.** If `.claude/skills` is itself a link to a shared folder, the target resolves outside `.claude/` and is allowed (`:213-218`). So plan line 124 and source line 15 would claim more than is true.
3. **The reuse test cannot fail on two required steps.** The first install already sets `current` and `complete` (`install_codegraph.py:351-353`). A reuse path that only returns success passes every assertion on plan line 42. Source line 26 requires both steps.
4. **The note's file names are untested.** `test_install_keep.py:432` looks only for the header words. A build that names nothing, or every skipped file once one differs, passes. So the proof given on plan line 110 is false.
5. **"No report file" is unchecked.** Plan line 73 requires it. Neither the test (line 38) nor the by-hand listing looks. Writing the report and then refusing passes everything.

## Weaknesses identified in the other variant
1. It says the scaffold checks have "explicit delivery instructions". That shows a task exists, not that the check is correct.
2. It says every source test has a task. It never asks whether those tests can fail.
3. It misses the early deletion of the old codegraph version.
4. Its two "Blocking (Missing)" findings overgrade. The real home is protected by the command prefix (plan line 22) and explicit targets (`test_install_keep.py:302-322`). `init_lite.py` never reads the home folder (searched).

## Concessions
- Variant 2 is right that "no test reads outside `tmp_path`" (plan line 52) cannot pass. My card missed it. An existing test also reads `.dev/` files in the repo (`test_install_codegraph.py:132-138`).
- My Note for the empty by-hand home was too low. A dropped step is more than a form defect.
- My card counted all safety rules as met. The per-test home rule (source line 61) is not met to the letter.
- My early-deletion scenario was too wide. If `~/.local/bin/codegraph` already points at the new folder, the code returns early (`install_codegraph.py:273-278`). It holds only if the run stopped before that link moved, or the user owns the link.
- The path check I proposed (`path.parent`) fixes only the first layout.
- My card said the review rule names a missing "no output written" check as blocking. I found no such wording in the rule or brief. The grade stands on the acceptance-check clause.
- Nobody ran a test.

## Position per diff point
- S-001 (card shape): variant 1 is clearer; no finding about the plan.
- C-001 (guard hole): variant 1; Blocking (Safety).
- C-002 (reuse test): variant 1; Blocking (Decision).
- C-003 (names in the note): variant 1; Blocking (Decision).
- C-004 (report file check): variant 1; Blocking (Decision).
- C-005 (early deletion): variant 1; Medium. A strict reading of "changes a named decision" (plan line 86) would block. I hold Medium: no source rule rests on it and the loss is one re-downloadable folder, one run early.
- C-006 (by-hand home): neither; Medium.
- C-007 (line numbers, really 100-105): variant 1; Note.
- C-008 (per-test home): variant 2 finds it; Medium, not Blocking.
- C-009 (criterion cannot pass): variant 2; Blocking (Decision).
- X-001 (grade of by-hand home): neither; Medium.
- X-002 (safety rules delivered): variant 2 is right that two are not met to the letter; both Medium.
- X-003 (changes and checks delivered): variant 1; the findings above stand.

## Shared assumptions
- A-001: QUALIFY. A folder the installer renamed into place after the version check (`install_codegraph.py:328-350`) was whole at install time. This does not cover later damage. Source line 26 chooses the version check as the test.
- A-002: QUALIFY. A weak or impossible check blocks when the plan relies on it for a required behaviour, and a wrong build would pass or a right build would fail. Checks of wording or of unrequired behaviour do not block.

## Extra points
- E-1 (grade of report check): real, same as C-004; Blocking (Decision), count once.
- E-2 (no checksum on reuse): no finding. The checksum covers the archive, which is deleted (`:357`). The source asks for the version check.
- E-3 (receipt after reuse): no separate finding; covered by C-002 and C-005.
- E-4 (report path into `.claude/`): real, older limit; Medium. Linked folders are already refused; only the linked-file case of C-001 remains.
- E-5 (other link shapes): no new project `.claude/` defect beyond C-001. Both targets are checked first (plan line 64). The home `.claude` is outside the source's scope.
- E-6 (exact-output tests): no finding. A search of the tests found none that the new note would break.
- E-7 (dry run): Note at most. It writes nothing (`init_lite.py:348-352`) and the plan says it is unchecked.
- E-8 (link added between check and write): no finding. Source line 25 asks only for a check before writing.
