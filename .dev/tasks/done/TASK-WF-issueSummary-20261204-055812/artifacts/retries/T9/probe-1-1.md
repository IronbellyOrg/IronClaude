5b72742cb3f29b42663037792b504bce7f844c18
## family missing-test-evidence (review r1-1)
defect form: an AC that needs a test run to be met, whose saved passing run (`artifacts/t<id>-test.log`) is not part of the package the reviewer receives, so the reviewer cannot cite it
command: ls .dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t*-test.log
sites in this plan still to run: Tasks 10 to 17 (each has a pytest or make acceptance line)
fix for the family: from Task 9 on, the saved log of the task is added to the files list of the review prompt, so its full text arrives as an untracked touched file in the diff slot
before: prompt-1-1.md for T9 carries only the template diff, no run result
after: see prompt-2-1.md (log included in the diff slot)
