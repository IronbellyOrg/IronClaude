249114b074d03a1540e6132e111cea4a0461f0e0
family map-row-wider-than-code
defect form: a MAP row states a wider rule than its map_<n> body tests
command: grep -n -F -- 'capacity' src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
before:
46:| `MAP-21` | No time or capacity figure is used as a reason (selection, assignment, rulings, cards, answers). |
coupled sites: the MAP-21 row only; the sentence in refs/select.md about time or capacity figures describes the selection rules and is not a MAP row
after:
46:| `MAP-21` | No duration (minutes, hours, days, weeks or months) is used as a reason (selection, assignment, rulings, cards, answers). |
