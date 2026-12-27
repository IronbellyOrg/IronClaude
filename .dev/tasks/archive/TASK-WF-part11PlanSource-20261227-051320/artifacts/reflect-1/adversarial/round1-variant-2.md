# Round 1: advocate for variant-2 (qa card)

## Steelman of variant-1
Variant-1 finds the same one real blocker, adds two concrete gaps my card missed (a test file left out of the Task 2 run, and the missing-list case), and grades the source omissions by their effect. It gives the plan author one thing that must change and three cheap things to consider, with nothing inflated.

## Critique of variant-1
- Its pre-commit test point is buried as half of a "minor" row about pull request wording. These are separate requirements (source.md line 48) with separate fixes.
- Its missing-list point has no effect today: both `_copy_tree` callers pass a list (install_user_setup.py lines 189 and 233).
- It also did not look at where the existing-file check ends up inside the new function (see A-002).

## Concessions on my card
- It was cut off, has no minor findings, and missed the test_install_failures.py gap.
- Its two extra "blocking" grades are too high under the stated rule.

## The five points
- **S-001: concede.** Variant-1 is more complete. The shared blocker survived the cut-off intact: install_hooks.py line 307 calls `backup_if_differs`, so plan line 56 cannot pass.
- **C-001: concede, Medium, not blocking.** tests/cli/test_install_failures.py makes every `shutil.copy2` raise for four of the changed installers. Add it to the Task 2 run. It covers only a plain install into an empty folder, and the shared test table already covers failed replacements.
- **C-002: Note.** One sentence fixes it: the caller passes a throwaway list when `backups` is None.
- **X-001: partly concede. Medium, not blocking.** The gap is real: the plan only forbids an early full run (line 24), and Task 3 runs lint and sync checks but never says `make test` must pass before the commit. The coordinator controls both the run and the commit, so no decision changes and no data is at risk. It should still be one sentence in the constraints, separate from the pull request wording.
- **X-002: concede, Note.** The plan drops the wording, but the launch order already fixes it and no task opens the pull request.

## A-001: every other check can pass. QUALIFY (accept, with what I checked)
- **The new commands test row passes on today's code.** I ran a scratch copy of the test table in /tmp with that row and a `/` report prefix: 14 commands tests passed. The prefix is needed in two assertions (the installed list and the kept-file list), not in failure lines. Plan line 37 allows this.
- **The guard can go red.** If the saved path is recorded after the replacement, a failed replacement raises before recording it, so the saved-copy line disappears and the test fails.
- **The line-count check should pass.** This is an estimate from reading the code, not a build: each of five sites loses about 10 lines and the new function and error class add about 30.
- The four other named test files exist. I did not run them, or ruff, or make.

## A-002: keeping folder creation in the caller preserves behaviour. QUALIFY
**Folder creation: accept.** For a kept or to-be-saved file the parent folder already exists, so `mkdir(exist_ok=True)` does nothing. For a new file there is nothing to save, so the order is the same as today.

**The same restructure has a different catch neither card raised.** Today `target.exists()` sits outside every `try` (install_commands.py, the skip test; same in the other four). Under the plan the function does the existence check, and also lets copy errors propagate to the caller's `except`. So the caller must wrap the whole call, and an error from the existence check is now caught there.

Reproduced on Python 3.11.15: install commands, set the target folder to mode 600, install again. Today `install_commands` raises `PermissionError`. Under the planned structure it would record a failure for each file instead. That breaks plan line 22 ("every ... exception type caught ... stays"). It needs an unusual folder mode, the new result is arguably kinder, and no file is lost. **Grade: Medium.** The plan should either accept this in one sentence or keep the existence check in the caller, outside its `try`.

## Verdict
Both cards agree on the only blocking item: narrow plan line 56 to the five installer files (install_hooks.py stays as it is). Take variant-1's grades and coverage items, keep the pre-commit test sentence as its own Medium item, and add the existence-check point.
