50ff8ef45489ca96806c2ceaca1886a698a98d1f
family dv15-incomplete
defect form: a difference between the requirements file and the code that refs/select.md now states (rules 7, 9, 10) is missing from the DV15 paragraph of the design
command: grep -n -o -F -- 'rule 13 (written in the code as the answer' .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md docs/designs/sc-iteration-plan.md
before:
.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md:79:rule 13 (written in the code as the answer
docs/designs/sc-iteration-plan.md:77:rule 13 (written in the code as the answer
coupled sites: the DV15 paragraph of .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md and the same paragraph of docs/designs/sc-iteration-plan.md (same wording in both)
after:
.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md:79:rule 7 (the code reads the picked-up mark from
docs/designs/sc-iteration-plan.md:77:rule 7 (the code reads the picked-up mark from
