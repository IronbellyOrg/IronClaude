efd7db1e7ea0845ab1445925a8d9cba9c08b046b
# Family probe for review r1-1 (family ruling-kinds)

defect form: a ref lists a ruling kind as read but does not say what it changes in a rule condition
command: `grep -n -F -e "ruling replaces" src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md`
before-output: no line (count in the reviewed tree: 0)
coupled sites: the other rulings of the rules (include, exclude, move, umbrella-real-work, dependency, person) already state their effect in the table (rules 2, 3, 8, 15, 16 and the hard-prerequisite paragraph); no other ruling kind feeds a rule condition
after: the sentence on card and gate rulings is in the ref
