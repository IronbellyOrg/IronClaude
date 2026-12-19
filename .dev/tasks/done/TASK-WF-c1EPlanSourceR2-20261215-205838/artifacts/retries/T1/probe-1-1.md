de9fe3f4aef0ea7e055e1b59210fb0bf3bd1e495
# probe-1-1 (family probes for the blocking findings of review r1-1)

## family previous-missing-meaning
- defect form: a meaning cell that says it names every cause but leaves one out
- command: grep -n -E 'PREVIOUS-MISSING' src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
- coupled sites: the meaning and told cells of E-CLK-PREVIOUS-MISSING in the data, and the told cell in refs/errors.md
- before: 1 hits in the data

## family plan-shape-told
- defect form: a told sentence that says "fix the file shown" for a cause that shows no file
- command: grep -n -E 'file shown' src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
- coupled sites: the told cell of E-CLK-PLAN-SHAPE in the data and refs/errors.md
- before:
src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json:69:      "told": "A planning file or the previous published handoff has a shape this skill does not know, or one story sits o
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:14:| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2, S3, every resume | A planning file or the previous published handoff has a shape this s
