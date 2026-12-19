541080c72f3dc45907cf31cc8c3d9fca4e25e06d
family stops-shared-opening
defect form: a Stops paragraph that reads as the complete list of stops of the shared run opening but omits some
command: grep -n "E-ITER-RUN-NOT-FOUND" src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md src/superclaude/skills/sc-iteration-plan-protocol/refs/dependencies.md src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md
before-output: (re-run the command to see it; recorded by the fixer)
coupled sites: refs/map.md lines 65 to 73 (states the path-outside-run-folder case), the Stops lines of the other refs that name the shared opening
src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md:47:`E-ITER-RUN-LOCKED` (exit 4: the run has n
src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md:69:- `E-ITER-RUN-NOT-FOUND` (exit 2): no run fol
src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md:67:`E-ITER-NO-OWNER` (exit 1, not a stop) and
