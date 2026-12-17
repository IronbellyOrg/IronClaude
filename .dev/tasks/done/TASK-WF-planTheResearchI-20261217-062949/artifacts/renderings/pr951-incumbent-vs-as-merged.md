# Pull request 951: incumbent rendering compared with the as-merged body (issue 961, Task 8)

## 1 How the incumbent rendering differs from the as-merged body

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The as-merged reference `./artifacts/renderings/pr951-as-merged-reference.md` is a byte copy of `./artifacts/samples/pr-951-body.md`, and the fetch time, the update time and the head commit of that body are in rows 1.2 and 1.3 of the sheet | [SOURCE] | `./artifacts/samples/pr-951-facts.md:8` and `./artifacts/samples/pr-951-facts.md:9` |
| 1.2 | The body has 35 non-blank lines and 14 of them are cited by at least one row of the fact sheet | [MEASURED] | the line numbers after `pr-951-body.md:` in the Evidence column of `./artifacts/samples/pr-951-facts.md`, counted by `./artifacts/renderings/tools/render.py` |
| 1.3 | The body lines that no fact-sheet row cites and that do not appear word for word in the rendering are lines 9, 10, 11, 12, 13, 22, 23, 26, 40, 43, 47, 49 | [MEASURED] | the same count as row 1.2, each such line searched in the rendering without its header |
| 1.4 | The body lines that no fact-sheet row cites but that the rendering repeats word for word, because they are lines of the template, are lines 1, 3, 8, 15, 18, 21, 32, 39, 42 | [MEASURED] | the same count as row 1.2, each such line searched in the rendering without its header |
| 1.5 | The as-merged body has 9 headings and the incumbent rendering has 13 headings, and the rendering has the four group headings of the Checklist that the body lacks | [MEASURED] | `grep -c '^#'` over each text, the rendering without its header |
| 1.6 | The as-merged body has 9 checkbox lines with 6 ticked, and the incumbent rendering has 19 checkbox lines with 1 ticked | [MEASURED] | `grep -cE '^- \[[ x]\]'` and `grep -cE '^- \[x\]'` over each text |
| 1.7 | 9 distinct non-blank lines are identical in the body and in the rendering, 26 distinct non-blank lines of the body are absent from the rendering, and 52 distinct non-blank lines of the rendering are absent from the body | [MEASURED] | a set comparison of the distinct non-blank lines of the two texts, run by `./artifacts/renderings/tools/render.py` |
| 1.8 | The as-merged body has 728 words and the rendering has 860 words | [MEASURED] | a word count of each text split on white space, the rendering without its header |
| 1.9 | The rendering loses the body lines of row 1.3, and it gains the template shape with the unticked checklist lines and the inline row marks, because a rendering may use only the fact sheet | [JUDGMENT] | rows 1.2 to 1.8 |
