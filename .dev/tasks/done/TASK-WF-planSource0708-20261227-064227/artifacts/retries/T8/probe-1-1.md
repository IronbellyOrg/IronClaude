8d311b3c8c8924da8e7790d991d41b0ff46a3ce2
family=r6-reply-forms
form: a reply word or number form that one parser normalizes and another does not
command: grep -n -E 'removeprefix\("#"\)|"n/a"' .dev/eval-workspaces/exp-finding-followups/answer.py
206:        row["issue_number"] = row["issue_number"].removeprefix("#")
coupled: tests
family=trial-record
form: a call, diff or hash record missing from the trial evidence
command: grep -n -E 'fix round|batch|t8-passrule|Two calls' .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t8-trial.md
1:# Task 8: answering calls, readers and the fix round of the trial (2026-12-27)
15:No fix round is left.
29:Two calls before the fix rounds, both in trial.json: the first answering call of package 32 (failed:leak tool SendMessage, claude-sonnet-5-6, 36.8 seconds) and the lib search call (passed, claude-sonnet-5-6, 6.9 seconds).
40:- A reader answer `no` or `n/a` in `serious`: fault, fixed in fix round 2 (read as `none`). No trial reply used it. In `secret_text`, `n/a` is stored as `yes` (already a printed limit) and `no` stays `no`.
42:- The form of an issue number: a leading `#` is removed from reader replies and, since fix round 2, from answering replies. No trial reply held an issue number.
52:There were three batches: the three answering calls, the first Qwen call alone, and the other three reader calls. The hashes were recorded before the first (07:25:14Z), after it (07:28:54Z) and after the third (07:35:48Z); none was taken between the lone Qwen call (ended 07:31:02Z) and the third batch (started 07:31:14Z). The three records are equal:
60:All eight are true in trial.json. Counted total after the two fix rounds: 2,103 of 2,200 (the prompt sentences were added to existing lines; readers.py and answer.py one line each). No pass-rule number changed: `./artifacts/t8-passrule.md` holds the diff of pass-rule.json against the development branch, one line, the second reader's model name.
coupled: tests
