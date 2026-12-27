779382b526d32182391135a50fa3e215a5281ad0
family=trial-evidence
form: reply text, a wrong figure or a missing hand-step record in the trial evidence
command: grep -n -E 'cards.py|refused|6\.[89]|sha256' .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts/t7-trial.md
17:| answer, package 32 | decide-seat-claude-sonnet-5-6, started with a session name | failed:leak tool SendMessage | claude-sonnet-5-6 | 14, 401105, 66103, 4670 | 36.8 |
18:| lib search | decide-seat-claude-sonnet-5-6, started without a session name | passed (found `fill_prompt` at `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:235`) | claude-sonnet-5-6 | 6, 67829, 35420, 355 | 6.8 |
29:A helper started with a session name is given a message tool. The answering helper tried it twice (the launch guard refused both). The leak check refuses any tool other than Read, Grep and Glob, so the call is failed. Its file reads and searches were all inside the export and its packet. The search call, started without a name, had no message tool.
31:## sha256
coupled: tests
