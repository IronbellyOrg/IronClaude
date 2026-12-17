# How the twelve renderings were filled (issue 961, Task 8)

## 1 The rules and the checks

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The rule for every rendering is `Each rendering uses only the facts in that sample's fact sheet.` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
| 1.2 | The rule for a closing keyword is `a closing keyword is used only when the fact sheet says the work finished the issue, otherwise a non-closing reference is used` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
| 1.3 | The rule for ticks is `a checklist line is ticked only when the fact sheet supports it` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
| 1.4 | The rule for a missing fact is that it is `never an invented result` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
| 2.1 | Every filled piece of text in a rendering is a quote of the claim cell of one cited fact-sheet row, parsed from the sheet when the generator runs, followed by the mark [fact N.M] | [SOURCE] | `./artifacts/renderings/tools/render.py` |
| 2.2 | The only words outside quotes are Ran:, Not run:, Not known:, Look at first:, not known, ran, not run, INFERRED, UNVERIFIED, VERIFIED, Refs #N, Closes #N and the arithmetic of variant B | [SOURCE] | `./artifacts/renderings/tools/validate.py` |
| 2.3 | A prompt field that no sheet row answers is written as the single line not known, which covers Look at first, Screenshots, Risk and Rollout or rollback | [SOURCE] | `./artifacts/renderings/tools/render.py` |
| 2.4 | Checklist lines stay unticked and unchanged, except the CI line of pull request 951, which is ticked with the mark of row 4.4 | [SOURCE] | `./artifacts/renderings/tools/render.py` |
| 2.5 | In variant C a row of the verification table gets the result not run and the label UNVERIFIED when its sheet row says marked not run, the result ran and the label INFERRED when its sheet row reports a check as done, and not known for both otherwise | [SOURCE] | `./artifacts/renderings/tools/render.py` and `./artifacts/renderings/tools/validate.py` |
| 2.6 | Every sheet row whose claim holds not run or not known, or whose tag is NOT KNOWN, is placed in every rendering of its sample | [SOURCE] | `./artifacts/renderings/tools/validate.py` |
| 2.7 | The marks can be removed for counting with the pattern `\[fact [0-9.]+\]` | [SOURCE] | `./artifacts/renderings/tools/render.py` |
| 2.8 | The files of this folder are the twelve renderings named sample-variant.md, the byte copy pr951-as-merged-reference.md, the note pr951-incumbent-vs-as-merged.md, this README and the three scripts under tools | [SOURCE] | `./artifacts/renderings/tools/render.py` |
| 3.1 | The validator printed: checked 12 renderings plus the reference and the notes; FAILURES: 0 | [MEASURED] | `uv run python ./artifacts/renderings/tools/validate.py` run from the repository root |
| 3.2 | The self-test printed: SELFTEST OK missed=0 | [MEASURED] | `uv run python ./artifacts/renderings/tools/validate.py --selftest` run from the repository root |
| 3.3 | No human or model other than the author filled a rendering, so no rendering shows how an independent author would fill a template | [NOT KNOWN] | no independent fill was run |
