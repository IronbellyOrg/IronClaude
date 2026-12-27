a5d209f9e5408dad3adb8236104455c1026ad29f
family pr-text-overclaim: a finding line claims more than the code does.
search: grep -n -E "code blocks|cannot add" .dev/tasks/to-do/TASK-WF-part2Summary-20261227-183152/artifacts/pr-body.md
before: line 14 (C-0800, "cannot add its own section"), line 15 (C-0801, "outside code blocks"), known note ("inside code blocks")
coupled: none
after: line 14 names level 2 and 3 headings; line 15 names closed backtick and ~~~ blocks
