b8a9da5a079ac1b7b69d0610d98e8a433dece927
family: citation-range (a cited line range of today's command that runs past, or stops short of, the text it names)
command: grep -n -E -e '\[today\]:[0-9]+-[0-9]+' .dev/research/spec-panel-variants-877/findings.md
coupled sites: every other `[today]:a-b` range in findings.md (field 2: 258-264; field 4: 266-268, 453-466) and the table cells 'Today lines'.
before:
line 21
line 25
line 32
line 37
before-hit 21:[today]:258-264
before-hit 25:[today]:266-268
before-hit 32:[today]:266-268
before-hit 37:[today]:453-466
after-hit lines (same command re-run after the fix):
after-hit 21:[today]:258-264
after-hit 25:[today]:266-268
after-hit 32:[today]:266-268
after-hit 37:[today]:453-463
