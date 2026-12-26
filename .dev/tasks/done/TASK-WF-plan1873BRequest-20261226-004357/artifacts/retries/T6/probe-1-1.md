80d102c2dec32ea3faef1d2550e8ebcee6fadebb
family: part-naming
defect form: a part of issue 1671 named by the short words part NN, without the words issue 1671 in front
command: grep -n -F -e 'part 0' -- .dev/eval-workspaces/exp-find-then-disprove/README.md
before (the same search over the file of the reviewed tree r1-1):
3:This folder holds the experiment of issue 1671; these files are its part 01. It compares today's
13:  design's `ftd/numbered_diff.py`, which part 02 builds.
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/README.md:3 (its part 01) is a sibling of the flagged line 13 and gets the full form too; the same search over ftd/, tests/ and check_cases.py of the folder finds one hit, .dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py:4, which already has the full form
after (family part-naming):
3:This folder holds the experiment of issue 1671; these files are issue 1671, part 01. It compares today's
13:  design's `ftd/numbered_diff.py`, which issue 1671, part 02 builds.
