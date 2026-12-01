a29511cdfe18d8494d1206bb856731c9daa9ddd6
## Family framework-claims (from review r1-1, findings F1.1, F1.2)
defect form: a sentence of part two that says the framework document reports, names or does something that it does not.
command: grep -n -i -E 'hand-scored|framework document (names|reports)|the 5 items' -- docs/reference/complexity-evaluator-evaluation.md
before:
106:3. **The labels are one agent's.** The reference bands were written by one agent and nobody else has checked them. Before a margin means anything,
129:- **Arm 0 is kept by default; it is the bar.** It runs first because it costs nothing. If arm 0 already equals or beats the agreement the framewor
coupled sites: the 'What was read' row for the framework document, gate 3, the arm 0 keep rule, and the Clay list.
## Family arm0-inputs (from review r1-1, finding F1.3)
defect form: an arm input described as a field the script does not return, or a missing gate on outcome fields.
command: grep -n -E 'Facts from|the kind|script facts|outcome' -- docs/reference/complexity-evaluator-evaluation.md
before:
119:| 0. Scripts baseline | Facts from `scripts/complexity_facts.py`: the areas the text names, the referenced issues, the size of the text and the ki
123:| 3b. LLM only | The text of the item and the factor definitions, with no script facts | Fixed questions, as arm 1 | A small model, as arm 1 | Com
133:- **Arm 3b is kept only if it beats arm 0 by the margin and arm 1 does not beat it by the margin.** If arm 1 does beat it, the script facts help a
153:1. **"Complexity evaluator: build the scripts baseline (arm 0) and measure it on the labelled set"** Build the bucket rules that turn the script f
coupled sites: the arm table inputs column, gates list, follow-up 1.
after:
130:- **Arm 0 is kept by default; it is the bar.** It runs first because it costs nothing. If arm 0 already equals or beats the agreement on the holdo
147:| Which 5 items to re-score, and the re-scoring itself by Clay or a reviewer, blind | all | The labels are one agent's, and the framework document
112:9. **No arm sees the outcome.** The inputs of every arm are the fields of `issue-inputs.json` of the framework work (number, title, kind, labels, 
120:| 0. Scripts baseline | The input fields only (gate 9): `areas_named`, `referenced_issues` and `body_chars` as `scripts/complexity_facts.py` gives
124:| 3b. LLM only | The text of the item and the factor definitions, with no script facts | Fixed questions, as arm 1 | A small model, as arm 1 | Com
134:- **Arm 3b is kept only if it beats arm 0 by the margin.** It is then compared with arm 1 on the same items: if arm 1 is within the margin of arm 
155:1. **"Complexity evaluator: build the scripts baseline (arm 0) and measure it on the labelled set"** Build the bucket rules that turn the script f
audit: every sentence of part two that names the framework document was re-read (lines with 'framework'); the claims now match: fresh-subagent table, holdout items, 5 items not named, outcome fields excluded (gate 9).
