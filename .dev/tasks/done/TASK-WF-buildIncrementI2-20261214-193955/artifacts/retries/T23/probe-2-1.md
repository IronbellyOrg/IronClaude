94453ef09358fba39a674be04e335e96c3972267
family: changelog-claim
defect form: a sentence says every action gets an intent row and a result row, but a row settled without a call gets only a result row.
command: grep -rn "intent row\|every action with an intent" CHANGELOG.md docs refs SKILL.md command
before: one hit (CHANGELOG.md:9)
coupled sites: none (refs/apply.md says "journal intent, make one write", which is true for a row that writes).
after (changelog-claim): the sentence says an intent row stands before each real call and a result row ends every action.
