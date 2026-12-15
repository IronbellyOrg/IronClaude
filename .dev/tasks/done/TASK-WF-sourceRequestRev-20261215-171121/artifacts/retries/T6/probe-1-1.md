be19806c547d849d2835f4827801379c28b9497a
# Family probe for review r1-1 (family reads-record and intake-status)

defect form: a ref sentence or lookup that the task names is missing or not recorded as read against code
command: `grep -n -F -e "--status" src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md`
before-output: no line (intake.md never named --status)
coupled sites: SKILL.md:31 (already names --status), refs/return-contract.md (a status verb ref, no lookup text needed); no other ref explains the run-folder lookup
after: intake.md names --status once, next to the --resume lookup
