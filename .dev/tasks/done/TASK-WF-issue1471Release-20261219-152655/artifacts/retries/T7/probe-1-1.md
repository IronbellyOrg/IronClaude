281ba72fc21b5b3a50e0dbab8aaed0c4bcec52af
## family decision-needed-line
defect: a stop for the owner that does not name the last line DECISION NEEDED:
cmd: grep -n -F -e 'stops for the owner' -e 'waits on the owner' src/superclaude/skills/sc-release-testing-protocol/SKILL.md
before: (lines 86 and 92 of the first review)
after:
86:   - On `VERDICT FAIL`: go back to the fix loop of Wave 3. After the second failed fix round, or on `ESCALATE`, the run stops for the owner with the open Blocking findings and a last line `DECISION
92:The session waits on the owner in one place only, the escalation: `ESCALATE`, a stop after two failed fix rounds, `REFUSE pass_cap`, and a waiver that needs the owner's own words. It then ends that
## family stale-wave-label
cmd: grep -n -F -e 'prep check of wave 1' src/superclaude/skills/sc-release-testing-protocol/SKILL.md
after:
(no hit)
