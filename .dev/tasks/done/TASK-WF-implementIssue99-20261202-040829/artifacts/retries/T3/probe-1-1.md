f3b547a1f1833f8f520e703796f91a2c63ad8ad5
## family fate-evidence
defect form: a fate row whose evidence cell names no integration commit or path list
command: grep -n "no file identical" .dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md
before-output: rows 2, 8, 9 (the evidence cell says "no file identical; every touched file is an older revision...")
coupled sites: the intro paragraph and the basis paragraph that describe evidence
## family deletion-check
defect form: deletion check asserts a match that the live before/after diff does not show, with causes unverified
command: grep -n "NOT verified\|looks like" .dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt
before-output: the reading section lines say "Causes are NOT verified" and "looks like"
coupled sites: the record's deletion-check section (Task 5) must quote the same result
after: family fate-evidence: grep "no file identical" hits now 0 (was 3)
after: family deletion-check: "looks like|NOT verified" lines now 4; verification block appended
