observation-kind: string

The observation is a wording claim in source text (two comments), not a categorical runtime value (enum, status word, exit code). There is no producer menu to enumerate: no emitter produces the observed datum.

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| (none: static text claim) | - | - | - | - | - | - | - |

producer-count=0 (not unknown: the claim is two fixed strings, grep hits listed below)

Grep hits for the claim text (`never passes|never does`, branch-landed.sh, sc-closeout.md, plugin copy):
- src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:34 "never does"
- plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:34 "never does"
- docs/designs/sc-closeout.md:282 "never passes" (twice)
(docs/designs/sc-closeout.md:247 "never does" is an unrelated sentence about the write surface.)
