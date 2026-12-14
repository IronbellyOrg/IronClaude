cd4c87a92506ece35949e18ea023cc8f943ab7b9
family: toc-blank-line
defect form: a deletion of lines also removes the blank line that separated the surrounding blocks
command: grep -n -E -e '^(- \[Workstream C|---$)' -- src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md
before:
11:- [Workstream C — Install & deploy (with real e2e)](#workstream-c)
12:---
26:---
41:---
coupled sites: the tail deletion (the file ends after the C section; checked: last line is the C Done-when paragraph and one newline) and the earlier edits of this task (lines 3 and 37)
after:
11:- [Workstream C — Install & deploy (with real e2e)](#workstream-c)
13:---
27:---
42:---
