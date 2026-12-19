b94118398038781167fa7701b1c901c715493f1f
family: unused-constant-left
defect form: a module constant that only the removed tests read stays defined
command: grep -n "SKILL_MD" tests/release_prep/test_parity.py
before:
28:SKILL_MD = ROOT / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
coupled sites: tests/release_prep/test_parity.py only (the other removed constants were checked by Grep: none left)
family: package-not-fully-staged
defect form: a file of this package is untracked
command: none (git status is not a grep; this family has no probe, so it is a re-check item)
after:
(no match)
