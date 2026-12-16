e23178fe6d737ca0d00585217dd8ffd357cff8ab
family=ac3-per-code-rules
defect: a cell of the Error handling table states a per-code resume, take-over or new-run rule that lives in data/error-codes.json
command: grep -nE -e 'take-over|new run|new .--plan-run.|follows' src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
before:
55:- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the ve
89:| The run id has no folder, or the run is locked | `E-CLK-RUN-NOT-FOUND`, `E-CLK-RUN-LOCKED` | Stop and relay the block; a lock left by a
91:| The plan or the previous iteration cannot be used | `E-CLK-PLAN-NOT-READY`, `E-CLK-PLAN-SHAPE`, `E-CLK-PREVIOUS-MISSING`, `E-CLK-IMPORT
94:| The text step fails | `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK` | Stop and relay; the told sentence says whether `resume` or a new run
96:| Approvals and writes, which this version does not build | `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CL
coupled sites: the rows of the Error handling table (SKILL.md:87-97) that carry a clause after "Stop and relay"
after:
55:- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the ve
