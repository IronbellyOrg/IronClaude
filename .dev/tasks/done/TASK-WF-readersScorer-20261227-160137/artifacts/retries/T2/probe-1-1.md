72ae7a235fb5e74f28680b15ff420dfcc2334e3d
family=coverage-overstated
form: a coverage text claims more than the check reads
search: grep -rn '"coverage"' .dev/eval-workspaces/exp-proof-checks/rules
before: rules/weaker_tests.json, rules/hook_replay.json
coupled: weaker_tests/check.py flag_change and _relevant; weaker_tests/PLAN.md:11
after: the weaker_tests text names the skipped folders and the other files read
