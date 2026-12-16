364a6181b3f9d835cd6284914e30e828a16460b2
family held-items-unpinned
defect form: a held and changed item of a per-text ledger section with no pinned phrase
command: grep -c HOLDS .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
before-output: see the fixer (the held count of every section against the pinned phrases)
coupled sites: every per-text ledger section; the phrase lists REF_PHRASES, MAP_CONDITIONS, SELECT_CONDITIONS, SKILL_PHRASES, CORRECTED_SENTENCES, COMMAND_ONLY_SENTENCES, GUIDE_ONLY_SENTENCES
364a6181b3f9d835cd6284914e30e828a16460b2
family held-items-unpinned-command-guide
defect form: a held cell with no phrase
command: grep -n "as abandoned" tests/commands/test_iteration_plan_command.py
before-output: no hit
coupled sites: command line 37, guide line 488
family probe-compare-scope
defect form: probe compares only mutated files
command: grep -n "files the probe changed" .dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t10-pin-probe.log
before-output: 15 of the 15
coupled sites: probe.py footer
