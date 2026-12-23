053aad92156423345a44a4b69305577aa74039c2

## family wave3-shape-code

defect form: the wave 3 end check lists the topic `Shape` among the required headings, so a spec with no `## Shape` section fails the topic check as `E-SKC-STEP-FAILED spec_topics_missing missing=Shape` instead of reaching the `Shape: pair` check that prints `E-SKC-NOT-A-PAIR`.

command: grep -nE 'Shape|NOT-A-PAIR|no_shape_pair' src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log

before:
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:828:    "In plain words" "Shape" "Name" "Command" "Files of the new skill" "Waves" "Nesting"
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:885:# the line Shape: pair.
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:936:    sh=$(section_of "$s" Shape)
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:937:    if ! grep -Eq '^Shape: pair[[:space:]]*$' <<<"$sh"; then
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:938:        WC_CODE=E-SKC-NOT-A-PAIR
src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:939:        wc_fail no_shape_pair "" "$s"
.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:100:wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-nopair/design/x-spec.md

after (same command, run after the fix; the script comment at line 827 now says Shape is judged last, line 828 no longer lists Shape, and the smoke log gained the addendum lines 231-243):
after: src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:827:# fifteenth, Shape, is judged last: no Shape heading or no line Shape: pair is E-SKC-NOT-A-PAIR.
after: src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:886:# the line Shape: pair.
after: src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:937:    sh=$(section_of "$s" Shape)
after: src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:938:    if ! grep -Eq '^Shape: pair[[:space:]]*$' <<<"$sh"; then
after: src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:939:        WC_CODE=E-SKC-NOT-A-PAIR
after: src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh:940:        wc_fail no_shape_pair "" "$s"
after: .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:100:wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-nopair/design/x-spec.md
after: .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:231:# Addendum: wave 3 re-run after the fix to F1.1 (a spec with no Shape heading must give E-SKC-NOT-A-PAIR)
after: .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:232:# run on 2026-12-22T21:03:47Z with: bash /tmp/t5fix/rerun.sh (only the wave 3 Shape cases and their neighbours; the 52 results above are from the first run and are unchanged)
after: .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:233:=== wave 3 re-run after the fix to the Shape check
after: .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:239:wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-noshapesec/design/x-spec.md
after: .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t5-smoke.log:243:wave-check: refused 3 E-SKC-NOT-A-PAIR no_shape_pair .dev/skill-creator/w3-nopair/design/x-spec.md

coupled sites:
- creator.sh:826-831 the comment and array `SPEC_TOPICS` (the fifteen topics; line 828 holds "Shape"); the comment says "fifteen" and must say fourteen after the fix.
- creator.sh:916-923 the loop over SPEC_TOPICS that prints `spec_topics_missing`.
- creator.sh:884-885 the comment above wc_wave3 (names the line Shape: pair; stays true).
- creator.sh:936-941 the Shape: pair check itself (stays, but must also take an absent heading).
- t5-smoke.log:99-102 the case w3-nopair (a Shape heading without the line). The log holds NO line for a spec with no Shape heading, so the old behaviour is not recorded there; new cases are appended after the fix as an addendum.
