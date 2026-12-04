b8744b727ac5d62f0d43653daa9421dd7233a601
family: owner-form-claim
defect form: a text claims the owner chose the ruleset form, or that the live test has not been run, without evidence on disk.
command: grep -n -i -E "form chosen|chosen by the owner|has not been run|not been tested|untested" .dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/t11-owner-commands.md docs/developer-guide/branch-protection.md docs/developer-guide/branch-protection-multi-repo.md
before-output: t11-owner-commands.md:5 "Form chosen by the owner ... has not been run" (flagged line); branch-protection.md:20 "has not been tested on a scratch repository yet (issue 900, plan Task 1)".
coupled sites: t11-owner-commands.md:9 (says the code owner is needed for list changes); branch-protection.md:16 (says a list change cannot merge without the code owner's review).
after: t11-owner-commands.md:5 now cites the chat relay and artifacts/t1-ruleset-test.md; :9 and branch-protection.md:16 and :20 now say what the test did and did not show. The grep finds no "has not been run" or "not been tested" text.
