afd96378fb07ff41e5ea9a5d6c7c02f3e57c294f

## Family interrupted-capture-overclaim

Defect form: a sentence says every interrupted capture fails a later named run, but only one stopped between saving the raw copy and writing the summary does.

Search: grep -n -F -o -e 'was interrupted' -- src/superclaude/skills/sc-implement-protocol/refs/retry.md plugins/superclaude/skills/sc-implement-protocol/refs/retry.md

before:
src/superclaude/skills/sc-implement-protocol/refs/retry.md:81:was interrupted
plugins/superclaude/skills/sc-implement-protocol/refs/retry.md:81:was interrupted

Coupled sites: the rule is in src/superclaude/cli/evidence/spool.py (_recover, lines 329-337), which does not change. The sentence "Reuse does not come back after such a failure" on the same line depends on it.

after:
src/superclaude/skills/sc-implement-protocol/refs/retry.md:81:was interrupted after its raw copy was saved
plugins/superclaude/skills/sc-implement-protocol/refs/retry.md:81:was interrupted after its raw copy was saved
