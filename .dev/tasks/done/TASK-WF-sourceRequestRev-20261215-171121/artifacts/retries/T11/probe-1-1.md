9f944466309cadee7d47dbbdd223a1782d98c6aa
# Family probe for review r1-1 (family sentence-coverage)

defect form: a sentence of the command or the guide section that states what the code does has no line in t11-sentences.md
command: `grep -c -E "^[0-9]+\. " .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t11-sentences.md`
before-output: 32 numbered items (the Related row and 11 of 13 Boundaries lines missing)
coupled sites: the guide section repeats the command's Options rows and the Related row; items 31 and 44 cover them
after: 48 numbered items covering every Boundaries line, the Related row and the Options rows
