d71ef6f6f2e75087ea8a3d0b4027912161595728
family: refusal-code-placement
defect form: the literal refusal code appears in a skill file other than the loader and the Wave 0 reference
command: grep -rn -F -e E-COORD-NO-GUIDE -- src/superclaude/skills/sc-coordinator-protocol/SKILL.md
before: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:22:- Exit 3 or 4: stop here. Do not start any worker. Report `E-COORD-NO-GUIDE` and the reason to the person.
coupled sites: none (the code in refs/wave-0-load-guide.md and scripts/load-guide.sh is permitted)
after: (no hits; SKILL.md now points at the reference for the refusal code)
