# Pull request 951: incumbent rendering compared with the as-merged body (issue 961, Task 8)

## 1 How the incumbent rendering differs from the as-merged body

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The as-merged reference is the unchanged body fetched on 2026-12-17T07:36:07Z, when the pull request was last updated at 2026-12-10T20:06:38Z, and it is saved as `./artifacts/renderings/pr951-as-merged-reference.md` | [SOURCE] | `./artifacts/samples/pr-951-fetch-time.txt`, the field updatedAt of `./artifacts/samples/pr-951-fetch.json`, and `cmp ./artifacts/samples/pr-951-body.md ./artifacts/renderings/pr951-as-merged-reference.md` printed nothing |
| 1.2 | Both documents use the same eight section headings, and only the incumbent rendering has the four group headings under Checklist | [MEASURED] | `grep -n '^#'` over the as-merged body and over the rendering without its header |
| 1.3 | The as-merged checklist has 9 boxes of which 6 are ticked, none of the 19 incumbent checklist lines appears in it word for word, and it holds neither the launch-contexts line nor the real-host line | [MEASURED] | `grep -cE '^- \[[ x]\]'` and `grep -cE '^- \[x\]'` over the as-merged body, and a line-by-line search for each of the 19 template lines |
| 1.4 | The incumbent rendering has 19 checklist boxes of which 2 are ticked | [MEASURED] | `grep -cE '^- \[[ x]\]'` and `grep -cE '^- \[x\]'` over `./artifacts/renderings/pr951-incumbent.md` without its header |
| 1.5 | 25 non-blank lines of the as-merged body are absent from the rendering, 40 non-blank lines of the rendering are absent from the as-merged body, and 10 non-blank lines are identical in both | [MEASURED] | `grep -vxFf` run both ways between the two files, counting non-blank lines |
| 1.6 | The as-merged body has 728 words and the rendering has 678 words | [MEASURED] | `wc -w` over each file, the rendering without its header |
| 1.7 | The as-merged Related Issues line reads `Refs #376. This PR does not establish whole-issue acceptance or authorize closure.` and the rendering writes the same non-closing reference with a shorter bracketed note | [SOURCE] | `./artifacts/samples/pr-951-body.md:16` and the Related Issues section of `./artifacts/renderings/pr951-incumbent.md` |
| 1.8 | The as-merged Notes holds paragraphs on the reflect rejection status, a prepared witness recipe marked NOT RUN and the preserved branches, and the body ends with a generated-by line, while the rendering Notes holds only the three not-known lines because the fact sheet does not carry those paragraphs | [SOURCE] | `./artifacts/samples/pr-951-body.md:43` to `./artifacts/samples/pr-951-body.md:49` |
| 1.9 | The rendering loses the long reasoning of the as-merged Summary and Notes, because a rendering may use only the fact sheet, and it gains the incumbent shape with unticked lines wherever the sheet is silent | [JUDGMENT] | rows 1.3 to 1.8 |
