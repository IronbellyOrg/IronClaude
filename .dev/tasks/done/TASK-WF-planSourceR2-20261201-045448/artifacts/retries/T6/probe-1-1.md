26afcc986704aed15608783b960a740d6908f92c
## Family agreement-group-definition (from review r1-1, finding F1.1)
defect form: an agreement group whose definition does not match the facts field it is counted from, or whose member count differs from the plan's basis without a stated reason.
command: grep -n -F -e 'closing pull request' -e 'work pull request' -- docs/reference/complexity-framework.md
before:
280:| with a closing pull request | 14 | 8 | 13 |
281:| without a closing pull request | 22 | 10 | 22 |
coupled sites: the agreement table rows, the explanatory sentence above it, and the framework Labelled set statement list.
## Family m02-referenced-issues-disclosure (from review r1-1, finding F1.2)
defect form: a disclosure sentence that says the opposite of, or less than, the one the task requires.
command: grep -n -F -e 'referenced issues' -e 'Referenced issues' -- docs/reference/complexity-framework.md
before:
221:2. The main agent wrote `artifacts/issue-inputs.json` from the facts: number, title, kind, labels, body size, referenced issues, the are
331:- The referenced issues feed the scores (Coupling) and are listed as evidence for the items that have no pull request; no band criterion
coupled sites: Bands step 2 (inputs file) and Labelled set intro; reference-bands.md line 3 (frozen, not edited).
after:
273:Agreement means the computed band equals the reference band. A computed Trivial counts as agreeing with a 
280:| with a closing pull request (listed by the issue) | 15 | 9 | 14 |
281:| without a closing pull request | 21 | 9 | 21 |
282:| with a work pull request (pr block of the facts) | 14 | 8 | 13 |
283:| without a work pull request | 22 | 10 | 22 |
221:2. The main agent wrote `artifacts/issue-inputs.json` from the facts: number, title, kind, labels, body si
333:- The referenced issues feed both sides: the reference-band writer listed them as part of the evidence (fo
