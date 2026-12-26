review: final, outside the 4-review cap

## In plain words

Background: This reviews the changed lines of the work plan for sub-issue 1800 (rewrite Claude Code's settings file, and save a linked hook script before updating it, without losing or exposing a user's files) before any code is written.
What each answer does: No answer needed.
Risks: One small weakness in a planned test is recorded below. It does not block building the plan.

| Status | Result |
|---|---|
| DONE | Reviewed every changed line against the requirements and the code. No blocking finding. |
| NEXT | Record the one test weakness as a follow-up. The plan can be built as written. |

## Blocking findings

None.

## Follow-up candidates

**F1. Medium (label MAJOR, not blocking), origin=changed: the backup privacy test never says it must have seen the settings copy happen.**

- The test is `test_backup_is_private_during_the_copy` (plan line 52). It wraps the file-copy function `shutil.copy2`, and the changed wording makes the wrapper act only when the thing being copied is the settings file.
- If that match never happens, for example because a later build passes the path as plain text while the test compares it with a path object, the wrapper checks nothing and the test can pass.
- Two sibling tests guard against this. The linked-script save test requires "raised exactly once" (line 65), and the temporary-file test fails when its watched call was not seen (line 57).
- This is Medium because the plan tells the builder to use `shutil.copy2`, and the first run on today's code should show the test failing. Going wrong needs an extra assumption about how someone writes the code or the test.
- The fix would be to require that the wrapper saw the settings copy exactly once.

## Verdict

verdict: PASS

## What I covered

**Changed lines checked, all consistent with the requirements and the code:**

- **Installer ban and order of work:** the ban on running the installer commands by hand, and the rule that this work goes before deliverables 3, 10 and 11, both match `source.md` lines 175 and 198-202.
- **List of places still saying hook scripts get no copy:** the 18 listed places are all real, and each states that rule. My searches of the English docs and source found no other current statement of it outside the two upgrade-guide lines the plan edits. Old test reports and the changelog are history.
- **Test count:** the source table has 16 tests, plus 2 added ones, which gives the 18 listed.
- **Four stand-in functions:** all four exist, and the existing test setup at `tests/cli/test_install_hooks.py:123-138` replaces exactly those four.
- **Old permission test:** the corrected statement is true. Creating the hooks folder fails first at `install_hooks.py:195-198`, before any backup.
- **New linked-script save-failure test:** it can be built, fails on today's code and can pass after Task 6. The expected message `freshness-pre-edit.sh: disk full` matches how the code formats failures.
- **New browser-step warning test:** the described setup reaches the settings write in `configure_playwright_browser` without installing anything. It fails today and can pass after Task 2.
- **Taken-backup-name test with its third (retention script) case:** Task 2 claims the two installer cases and Task 3 claims the script case. Each task's change is enough to make its cases pass.
- **Acceptance lists for Tasks 2, 3 and 6:** every newly named test is claimed by a task whose change makes it pass.
- **Other changed text:** the script's `main` does report the file error at `retention.py:252-258`. The folder-name line changed only because the plan moved.

**Not checked:** I ran no commands, so I did not verify the two file fingerprints (sha256), run any test or re-run the diff. I used the diff you supplied. I did not search the translated README files for the hook-script rule.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "and when it starts the backup file already exists with mode 600.", "refs": ["source.md:159"], "claim": "Medium, origin=changed: the backup privacy test does not require that the filtered copy wrapper saw the settings copy, so it can pass without checking anything if the filter never matches."}
```
