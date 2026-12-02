122b87d5314fdf11be0804307d0485352100391b
# Probe for review r1-1 (Task 21)

## family cite-line-offset (F1.1)
defect form: the warning block of cli.py is cited as lines 215 to 224 while the first quoted comment line is line 214
command: grep -n -F -e 'cli.py:215' .dev/issues/761/gap-coverage-761.draft.md
before:
1688:- Built items re-read (acceptance): the opt-in exclusio
1730:| PR #707 (S-210), merge `2ea524514154bde03258a7d7d8a02
1762:**re-check when**: the owner answers #722 or slot S17, 
coupled sites: the three lines above only (premise bullet, cover items row, re-check when); other cli.py citations (cli.py:214 in S-61) are already right
after:
command: grep -n -F -e 'cli.py:215' .dev/issues/761/gap-coverage-761.draft.md
(no hits above means none left)
command: grep -n -F -e 'cli.py:214' .dev/issues/761/gap-coverage-761.draft.md
1688:- Built items re-read (acceptance): the opt-in exclusio
1727:| #753 (S-61) | neighbour: pulls the other way (K-4 sid
1730:| PR #707 (S-210), merge `2ea524514154bde03258a7d7d8a02
1762:**re-check when**: the owner answers #722 or slot S17, 
