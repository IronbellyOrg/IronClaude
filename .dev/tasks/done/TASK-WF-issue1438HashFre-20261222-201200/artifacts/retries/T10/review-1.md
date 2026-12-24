9ebdffe5e8a948995d1cc788077ecdf04578dcb8 aa1fbed2cad4f4fdc1e53ecc215b320da9c7e070

Parent note: the Q0 snapshot of this task was taken after its text was already written (a loop-order slip of the implementer), so the text is treated as this task's own (origin=new) and the inherited cap is not applied.

- T10.AC1: met. T10.AC1@tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl:1, T10.AC1@tests/review/grader_eval/studies/grader-eval-1438-2/freeze.json:1, T10.AC1@tests/review/grader_eval/results.jsonl:1
- T10.AC2: met. T10.AC2@.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t9-t13-verify.log:2
- T10.AC3: met. T10.AC3@.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md:34, :38, :41

F1.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md:53 anchor=.dev/evals/grader-eval-1438/grader-eval-1438-2/calls/gold/claude-opus-5-6/B3/r3/attempt-1/stdout.jsonl:7 chk=n,y,n,n family=claude-token-cause fix=Say that Claude counts the prompt as cache creation or cache read, and that the frozen measure reads neither first=start origin=new: The summary says the recorded input is 2 tokens "because the prompt is counted as cache creation". In 15 of the 30 Opus gold calls about 3,100 to 3,200 input tokens are counted as cache read.
F1.2 sev=note trigger=none ac=T10.AC1 at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/gold-summary.md:32 anchor=none chk=n,n,n,n family=study-folder fix=none required first=start origin=new: The rows the summary reports are in the second study's own folder, not in the file T10.AC1 names.
