331b72e45836afd6f6e78bd77420acf2319b4488 tree=e661be4b447e27ea2c7d5a9cd8594a21887a8e0e
- **T16.AC1: met.** The judge's instructions give the four criteria first (`src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:12`). The judge receives objections with only the question id and text (`src/superclaude/cli/review/decide/pipeline/debate.py:186`). Test: `tests/skills/test_decide_debate.py:95`.
- **T16.AC2: met.**
- **T16.AC3: met.** A panel missing one of the four named seats fails with a named error (`debate.py:48`). Test: `tests/skills/test_decide_debate.py:377`.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F2.1 resolved
F2.2 resolved
F3.1 resolved
F3.2 resolved
F3.3 resolved
F3.4 resolved
F4.1 resolved
F4.2 resolved
F4.3 resolved
F5.1 resolved
F5.2 resolved
F5.3 resolved
F6.1 resolved
F7.1 resolved
F7.2 resolved
F8.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:41 anchor=src/superclaude/cli/review/decide/pipeline/sensitivity.py:79 chk=n,y,n,n family=sens-brief fix=Add one rule under Sensitivity first=A1 origin=late: "`premises` lists the ids the row changes, including uncertain dependency ids, and is never empty"; test that the brief says it: The judge is never told that an uncertain dependency's id goes in `premises`, and the reply template shows `"premises": []`. The checker requires every row to name an id there. I gave it a reply with one normal premise row and one dependency row with an empty list. It was rejected with "a row names no premise".
F8.2 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/debate.py:283 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:239 chk=n,n,n,n family=judge-batch fix=Limit the advocate outputs and rebuttals in the judge brief to the ids of the questions passed in, as the rebuttal brief does first=A5 origin=fix-induced: The judge brief does not filter by question. Given one question and outputs covering two, it also showed the other question's option. This matters only if the caller passes all outputs with one batch of questions.
F8.3 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:19 anchor=.dev/issues/917/spec/decide-spec.md:273 chk=n,n,n,n family=option-coverage fix=Log for follow-up and have the coordinator assign it to a task first=A1 origin=late: The design says every workable option needs a named defender, and the judge gives any undefended one to an advocate before comparing. Neither the judge's instructions nor the module does this. This task's text does not list it, and I found no later task in the plan that names it.
F8.1 resolved
