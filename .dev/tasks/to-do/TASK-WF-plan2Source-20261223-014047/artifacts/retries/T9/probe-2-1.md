3199d6aabc31132e3d38dfe631dd6a08995fb9c9
family tool-list (F1.4)
defect form: a permission granted from outside the arm's settings file
search command: grep -rn -E -e "^allowed-tools:" src/superclaude/skills/sc-decide-protocol src/superclaude/commands/decide.md
before-output: SKILL.md:4 decide.md:9
coupled sites: decide_arm.build_profile (the private copy); tests/review/decide/test_decide_permissions.py
after: the shipped files keep the line; the private copy has none (asserted by the refused writes with the skill loaded)
