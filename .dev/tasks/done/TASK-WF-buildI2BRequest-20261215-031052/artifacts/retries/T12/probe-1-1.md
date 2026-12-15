a25316549241b092ab59f9fcd336264f28389557
family file-table-header
defect form: the file table header differs from the header the task names
command: grep -n -F -- 'Used by' src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md tests/skills/test_iteration_plan_protocol.py
before:
src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:58:| Files | Used by |
tests/skills/test_iteration_plan_protocol.py:258:    body = _table_of(text, "## Files of this skill", ["Files", "Used by"], 2)
coupled sites: the header row of the file table in SKILL.md and the header list in check_file_table
family term-table-accuracy
defect form: a Term table row says --root also locates the guard
command: grep -n -F -- 'the guard' src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
before:
39:| `<checkout>` | The git checkout this session works in. `--root <checkout>` tells the driver where to look for the agent copy and the guard; it defaults to 
50:- This version writes the run folder and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, 
145:| `E-ITER-WORKER-STALLED` | 2-4, 9, R | a replacement worker also failed, or the guard preflight refused | stop | 4 |
161:| `E-ITER-WRITE-FAILED` | 11 | a write, a read-back or the count rule failed, or the guard refused `approved` | not a stop; outcome partial | 1 |
coupled sites: the checkout row of the Term table; the run dir row's guard refusal sentence is correct and stays
family purpose-paragraph-accuracy
defect form: a sentence says the run never writes over a set value without the two exceptions
command: grep -n -F -- 'already set' src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
before:
15:This skill plans the next iteration of a team from its GitHub issues. Five actors take part in one run: this session, which runs the driver, starts the worke
50:- This version writes the run folder and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, 
178:- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `a
coupled sites: the purpose paragraph; the Rules bullet and Will Not Do already carry the exceptions
after:
src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:58:| Path (skill-relative) | Loaded or used |
tests/skills/test_iteration_plan_protocol.py:258:    body = _table_of(text, "## Files of this skill", ["Path (skill-relative)", "Loaded or u
39:| `<checkout>` | The git checkout this session works in. `--root <checkout>` 
15:This skill plans the next iteration of a team from its Gi
