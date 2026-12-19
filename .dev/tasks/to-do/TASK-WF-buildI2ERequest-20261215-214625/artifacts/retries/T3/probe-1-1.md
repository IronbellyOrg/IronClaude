61a16bc848b00c1514a444fa2e7136de66075a9a
family copied-constant
defect form: a retry count or other code constant written as a number in a ref
command: grep -nE "three (tries|times)|[0-9]+ tries" src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md
before-output: see the fixer
coupled sites: refs/cards.md lines 5 and 25; untouched refs say three times at SKILL.md:142, refs/intake.md:28, refs/snapshot.md:19 (not edited in this task)
family f4-pin-missing
defect form: a corrected sentence with no pinned phrase
command: grep -n "worker ids" tests/skills/test_iteration_plan_protocol.py
before-output: no hit
coupled sites: REF_PHRASES review.md and cards.md lists
family ledger-form
defect form: a ledger read line gives only a changed summary
command: grep -c "^- read" .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
before-output: see the fixer
coupled sites: sections review.md and cards.md of the ledger
