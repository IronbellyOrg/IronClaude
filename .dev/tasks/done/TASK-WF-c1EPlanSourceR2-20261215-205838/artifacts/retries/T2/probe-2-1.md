45bd336da480c0b2220613740f9fe6b9eec743d4
# probe-1-1
## family worker-stalled-meaning
- defect form: a meaning cell that says it names the causes but does not name each cause word
- command: grep -n -E 'prompt-marker|no-output|guard-not-run|foreign-change' src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
- coupled sites: the meaning cell of E-CLK-WORKER-STALLED; its told cell names install-changed and prompt-marker
- before:
182:      "meaning": "The text step could not finish: the planning skill's worker verb refused or gave no usable answer 
183:      "told": "The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause

## family text-check-meaning (probe-2-1 content, filed with the first probe because the A1 and A2 names of this run are r1-1 and r1-2)
- defect form: a cell that says a stop always names the item
- command: grep -n -E 'item' src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
- coupled sites: the told cell of E-CLK-TEXT-CHECK (already says the item may be none) and its meaning cell
- before:
68:      "meaning": "A planning run file or the previous published handoff has a shape the read contract does not know, one story is on two wanted tasks, or an 
190:      "meaning": "The worker's text failed a check of the texts check twice, naming the item and the rule.",
191:      "told": "The written text failed the rule shown twice (for the item shown, or the whole file when none is shown); run resume to try that step again."
