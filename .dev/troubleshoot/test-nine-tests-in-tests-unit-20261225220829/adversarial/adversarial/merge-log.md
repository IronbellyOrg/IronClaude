# Merge log

Base: variant-2-original (fixture plus guard test). Non-base: variant-1-original (fixture only). Plan: refactor-plan.md, Changes 1 to 5. Output: `../merged-output.md` (one level above this folder).

## Changes

| Change | Status | Target section | Note |
|---|---|---|---|
| 1 | applied | Proposed change, item 2 | Guard test code replaced with the plan's code, word for word; it reads the path with `getattr(leaked, "__file__", None)`. |
| 2 | applied | Risks, first bullet | The sentence about never failing falsely was replaced with the plan's sentence on when the guard passes and fails. |
| 3 | applied | Risks, first bullet | The plan's two sentences on the run-order limit were added at the end of the bullet. |
| 4 | applied | Risks, new third bullet | The plan's sentence on a new runner test file that forgets to import the fixture was added (from variant-1-original, Risks). |
| 5 | applied | Test plan, third step | The step now names the log file `guard-fails-without-restore.log` in the troubleshoot output folder. |

Other edits: the first-level title was replaced as instructed, and one provenance comment per source was added under each second-level heading (three in Risks, one for each of Changes 2, 3 and 4). Nothing from "Changes Not Being Made" was applied.

## Checks

| Check | Result | How it was checked |
|---|---|---|
| Six second-level sections, same headings and order as the base | PASS | Search for lines starting with `## `: Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints to honor. |
| No sentence "It cannot fail falsely" | PASS | Search for "cannot fail falsely" in the merged file: no match. |
| Guard test uses `getattr(leaked, "__file__", None)` | PASS | Search found it once, on line 37 of the merged file. |
| No statement contradicts another | PASS | Read through by hand. The Evidence line (the guard fails when the file runs in order without the restore) agrees with the new Risks sentences (the guard only proves something as the last test of its file in the same process). |
| Every file path cited in the base is still cited | PASS | The only base text removed is the old guard code and the replaced Risks sentence. The old guard code's path, `src/superclaude/skills/ccsession-tag/models.py`, is in the new guard code; the replaced sentence cited no path. All other base lines are unchanged. |
| Fixture code of the base kept as is | PASS by reading | Copied from the base unchanged. Not compared byte for byte with a tool, because no commands were run. |

## Notes for the orchestrator

- The first Risks bullet now says the same run-order limit twice: once in the base's own opening sentence and once in the sentences Change 3 adds. This is repetition, not a contradiction. It was left in because the plan says to add, not to replace.
- The "Documented constraints to honor" section of the base contains six long dashes between the source reference and the quoted text. They were kept because the instruction was to change nothing outside Changes 1 to 5.
- The three inputs were found in this inner folder, not in the outer one.
