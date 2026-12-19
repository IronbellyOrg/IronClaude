# Task 8 notes: the "Constrains order" cell for `completion`

The old kind table said `completion` constrains order: yes. Read against the code (scripts/lib/themes.py, selection.py, workmap.py):
- `themes.py` lists `completion` in `ORDER_KINDS` (hard, partial, completion, planned-order), and the cycle check (`find_cycle`) is the only user of that set: yes, for the cycle check.
- `selection.py` builds the wave 5 hard edges from `hard` only (five sources); a `completion` link never puts a story out.
- `workmap.py` lanes use `LANE_KINDS` = hard, partial, planned-order; a `completion` edge only appends the note "Finish after <prerequisite>" to the start line.
So the single yes/no cell was wrong for `completion`. The table now has two columns (In the cycle check, In lanes at wave 7); `completion` is yes and no, `conditional` and `after-state` are no and no, the others yes and yes.

Code lines read: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py:34-39 (ORDER_KINDS) and :177 (the one use, the cycle check); src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:353-383 (the five hard-edge sources) and :229-231 (only these edges reach rule 16); src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:32 (LANE_KINDS) and :215-216 (the completion note).
