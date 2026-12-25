ad55b99fc0b283355b990190928b2187af0a6145

## family=uncaught-valueerror

Defect form: a file read or parsed by the debate command raises a ValueError (bad UTF-8, bad JSON) that no handler turns into a stated exit code.

Command:
grep -n -e 'read_text' src/superclaude/cli/review/decide/pipeline/debate.py tests/review/decide/test_debate_command.py

before:
src/superclaude/cli/review/decide/pipeline/debate.py:232
src/superclaude/cli/review/decide/pipeline/debate.py:235
src/superclaude/cli/review/decide/pipeline/debate.py:480
tests/review/decide/test_debate_command.py:90 :117 :167 :171 :293 :300 (test reads of files the test wrote)

Coupled sites: the except tuple of debate_main (debate.py:547), which decides the exit code of every such error; the exit-code sentence in the debate_main docstring and in refs/stages.md.

## family=exit1-message

Defect form: the text says exit 1 names the refused reply, while the error message names only the kind of reply.

Command:
grep -n -e 'names the refused reply' -e 'names the error' src/superclaude/skills/sc-decide-protocol/refs/stages.md src/superclaude/cli/review/decide/pipeline/debate.py

before:
src/superclaude/skills/sc-decide-protocol/refs/stages.md:62

Coupled sites: the validator calls in _replies (debate.py:483-488), where the reply path is known.

after (uncaught-valueerror):
src/superclaude/cli/review/decide/pipeline/debate.py:232
src/superclaude/cli/review/decide/pipeline/debate.py:235
src/superclaude/cli/review/decide/pipeline/debate.py:480
after (exit1-message):
src/superclaude/skills/sc-decide-protocol/refs/stages.md:62
