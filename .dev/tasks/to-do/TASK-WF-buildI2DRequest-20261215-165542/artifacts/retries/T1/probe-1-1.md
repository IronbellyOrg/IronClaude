5d6823030a804edeef0ffde972743adaacba3085
family missing-phrase: a condition added to a ref has no key phrase in the protocol test
command: grep -nF -e "MAP-17" -e "MAP-20" -e "MAP-21" -e "sorts after" -e "counts as open" -- tests/skills/test_iteration_plan_protocol.py
before:
423:    "MAP-20": ["or `2026-12-12T05:56`"],
424:    "MAP-21": [
coupled sites: tests/skills/test_iteration_plan_protocol.py MAP_CONDITIONS and REF_PHRASES["map.md"]; refs/map.md rows MAP-2, MAP-6, MAP-16, MAP-17, MAP-20, MAP-21, MAP-22 and the story-order paragraph
family ledger-form: a held disagreement in the ledger lacks the text line or the old wording
command: grep -nF -e "| read |" -e "| 1 |" -e "| 2 |" -e "| 3 |" -- .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
before:
14:| read | disagreements reported | held | what changed |
16:| 1 | 4 | 4 | MAP-2 state read from `keys.tsv` (`mapcheck.py:59`); MAP-21 forms and the one card field read (`mapchec
17:| 2 | 4 | 4 | MAP-2 board iteration follows the live read (`selection.py:333-347`); MAP-20 also accepts a `T` stamp (
18:| 3 | 3 | 3 | unset or unknown values in the order (`workmap.py:23-31, 103-113`); the largest task never gets a `task
coupled sites: .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md section refs/map.md
