4517009d33b1ae7aac5ecc1abfb9b8ff00330828
family: fence-tracking
defect form: the code-block switch of the claim-comment test flips on every line that starts with three backticks or tildes, whatever fence opened the block
command: grep -n -E -e 'startswith\(\(|fenced' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
349:    fenced = False
352:        if line.startswith(("```", "~~~")):
353:            fenced = not fenced
354:        elif not fenced and line == CLAIM_MARKER:
coupled sites: collect.py:345 (the description line of the function); test_collect.py:492 (the parametrized test of claim-comment bodies, which gets the new cases). No other code tracks code blocks.
after:
(no hit: the switch is gone; the block state is now the variable fence at collect.py:356-369)
