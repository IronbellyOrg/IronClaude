(implementer claims, not evidence)
Built findings_figures.py (computes every figure into findings-figures.json), findings_template.txt (prose without digits) and findings.md rendered from both; a check mode compares every number token of findings.md with the json.
After review 1 (some figure lines lacked their thin status) I added the n, source and thin status text to those lines in the generator (the helper basis()) and re-rendered.
I believed T12.AC1 to AC5 met. Review 2 shows that the fix put the wrong n on one line (19 instead of 8) and that many other prose lines and tables still state counts without a thin status.
