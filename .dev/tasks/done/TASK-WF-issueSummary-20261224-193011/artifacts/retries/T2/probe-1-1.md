85fad6633d375ecf5983258fb0695bba5d079399

## Family header-limit-overstated

Defect form: a sentence says every missing or wrong summary header is refused, or states a narrower limit than the code has.

Search: grep -n -F -e 'missing or wrong' -- src/superclaude/cli/evidence/cli.py src/superclaude/skills/sc-implement-protocol/refs/evidence.md plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md src/superclaude/skills/sc-implement-protocol/SKILL.md src/superclaude/skills/sc-implement-protocol/refs/commit-step.md tests/skills/test_implement_evidence.py

before:
src/superclaude/cli/evidence/cli.py:543
src/superclaude/skills/sc-implement-protocol/refs/evidence.md:21
plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md:21

Coupled sites: the sign list and the file names are fixed in src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py (_CAPTURE_ONLY, _HEADER_SIGNS, _needs_header), which does not change.

after:
src/superclaude/cli/evidence/cli.py:543 (help text now says which files count as a summary)
src/superclaude/skills/sc-implement-protocol/refs/evidence.md:21 (same limit)
plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md:21 (byte-identical copy)
