331b72e45836afd6f6e78bd77420acf2319b4488
family vote-count (F1.1,F1.2)
defect form: a count claim or a brief that goes unchecked
search command: grep -n -E -e "COUNTING|refuse_counting" src/superclaude/cli/review/decide/pipeline/debate.py src/superclaude/cli/review/decide/pipeline/sensitivity.py
before-output: 28 58 61 68 90 180 216 
family rebuttal-context (F1.3)
defect form: a brief without the material it says it holds
search command: grep -n -E -e "def rebuttal_brief|_block" src/superclaude/cli/review/decide/pipeline/debate.py
before-output: 108 136 137 176 181 220 221 222 223 224 
family combine (F1.4)
defect form: a combination passing as a proposed option
search command: grep -n -E -e "combines|proposed" src/superclaude/cli/review/decide/pipeline/debate.py
before-output: 229 238 240 242 247 262 268 
family option-id (F1.5)
defect form: ids chosen by advocates who cannot see each other
search command: grep -n -E -e "option..id|\"id\"" src/superclaude/cli/review/decide/pipeline/debate.py
before-output: 25 26 130 149 234 235 247 249 252 263 
family sens-empty (F1.6)
defect form: a card that can never pass
search command: grep -n -F -e "no flip rows" src/superclaude/cli/review/decide/pipeline/sensitivity.py
before-output: 61 
coupled sites: refs/roles/advocate.md, refs/roles/judge.md, tests/skills/test_decide_debate.py
after: 35 69 72 79 101 153 211 256 45 
after: 119 155 156 201 217 218 260 261 262 263 264 
after: 270 280 282 284 288 290 292 297 312 318 
after: 25 26 150 177 276 277 284 289 297 299 302 313 
after: 63 
