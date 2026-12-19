model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | The reviewer marked it met (review-2.md:3). The attempt still failed because the header was the only line a script checked; nothing checked the body lines under it. Both helper scripts had no test of any kind (extras-2.log:1). The header's facts come from sheet rows 1.2 and 1.3 (pr-951-facts.md:8-9), and the incumbent version comes from the baseline commit (baseline.md:8). | The generator builds the header only from those rows and from the commit or the variant file's checksum. The validator re-reads the sheet and checks that each header value is equal to its source. |
| T8.AC2 | It was marked met (review-2.md:3), but the line the reviewer used as AC2 evidence is one of the lines F3.1 names for the added clause "(needs separate authorization)" (review-2.md:5). The not-run lines were hand-written rewordings of rows 4.6 to 4.8 (pr-951-facts.md:37-39) with extra clauses added, and coverage was checked against phrases chosen by hand, not against row ids. The same gap let in the body's Screenshots and authorization sentences (pr-951-body.md:19, pr-951-body.md:40, pr-951-body.md:45), which no row holds (pr-951-facts.md:39-40). This is the third breach of the plan's only-sheet-facts rule (plan :116), because each repair re-checked only the kind of text the last finding named (review-2.md:5). | Coverage is worked out from the sheets themselves: every row whose Claim contains "not run" or "not known", or whose tag is `[NOT KNOWN]` (pr-951-facts.md:37-39, pr-951-facts.md:54-56, small-facts.md:38, small-facts.md:53-55, large-facts.md:44, large-facts.md:52, large-facts.md:58-60), must be cited by its id in every rendering of that sample. `Closes` may appear only in the large renderings, and only on a line that cites row 5.1 or 5.2 (large-facts.md:50-51). For PR 951 and the small sample, the pre-filled `Closes #` (.github/PULL_REQUEST_TEMPLATE.md:15) is replaced by a cited non-closing reference (pr-951-facts.md:46-48, small-facts.md:47). |
| T8.AC3 | Marked met (review-2.md:3). The body version is row 1.2 (pr-951-facts.md:8). It was not at risk; it is covered again only because the files are rebuilt from scratch. | The header and the difference note both take the fetch time from row 1.2, and the validator checks the string is equal to it in all four PR 951 renderings and the note. |

differs-by: no sentence is written by hand any more. Every filled piece of text is a contiguous quote taken from the Claim cell of a cited fact-sheet row, parsed from the sheet when the generator runs and marked inline with `[fact N.M]`. A validator with a built-in negative test fails the run on any word, name, path or number outside a quote or a short fixed list of connecting words. Template lines with no sheet row are handled like this: checklist lines stay unticked and unchanged, and prompt fields become the single line `not known`.

steps:
1. Re-read the live inputs before writing anything:
   - Task 8 and the Constraints in the plan (plan :17-25 and :112-121).
   - The three fact sheets.
   - The incumbent template. Read it with `git show acc38359bd2cfb771bddab09a445ef3c9061fb70:.github/PULL_REQUEST_TEMPLATE.md`; the commit comes from baseline.md:8. Do not use a copy in /tmp.
   - The template text of each variant after its marker line (variant-a-minimal.md:26, variant-b-size-aware.md:53, variant-c-reviewer-first.md:58).
   
   Do not open or reuse any earlier rendering, script or fill string. The fact sheets are fixed inputs: never add rows to them. That rules out the review's first fix option.
2. Write `artifacts/renderings/tools/render.py`:
   - Parse each sheet's table rows with `^\| (\d+\.\d+) \| (.*?) \| \[(SOURCE|NOT KNOWN)\] \|` into id → (claim, tag).
   - Hold fill data only as lists of (row id, quote). The generator asserts that each quote, after normalising, is a substring of that row's claim. Normalising means removing backticks, collapsing spaces, allowing a lowercase or uppercase first letter, and ignoring a final full stop.
   - Each quote is printed followed by ` [fact N.M]`.
   - Text outside quotes may only come from this fixed list of connecting words: `Ran:`, `Not run:`, `Not known:`, `not known`, `- `, table pipes, `Refs #<n>` or `Closes #<n>` (where n appears in the cited row), the result words `ran` and `not run`, the variant-c label words, and the variant-b arithmetic in step 5.
3. Fill rules:
   - A prompt comment is replaced by its fill, or by the single line `not known` when no row fits. This covers Screenshots, Risk, Rollout, Look at first and any similar field.
   - Checklist lines stay byte-identical and unticked, except those named in a short tick map (template line → row id), where the row states the line's claim in full. Example: the CI line for PR 951 from row 4.4 (pr-951-facts.md:35). A ticked line carries its `[fact N.M]`.
   - The only deletions allowed: prompt comments; empty `-` and `| |` placeholders; unused `Closes #` and `Refs #` placeholders; the skill "Not applicable" line (.github/PULL_REQUEST_TEMPLATE.md:21) when a row shows skill files changed (pr-951-facts.md:25, large-facts.md:27); and, on the small path, the Expanded path only section (variant-b-size-aware.md:58, variant-b-size-aware.md:78-100).
4. Every row found by the coverage rule in the T8.AC2 row of the table is placed as `Not run: <quote> [fact N.M]` or `Not known: <quote> [fact N.M]` in all four renderings of its sample.
5. Variant B: tick exactly one path box (variant-b-size-aware.md:60-61) and append `<a> + <b> = <c> lines of difference [fact 1.4]`, where a and b are taken from row 1.4. Apply the 180-line rule at variant-b-size-aware.md:58.
6. Variant C labels (variant-c-reviewer-first.md:78) follow one fixed rule, written in the README: a `not run` row gets UNVERIFIED, and a `ran` row gets INFERRED, because every ran row on the sheets is a "The body says" report.
7. Header, the first line of each file: sample, variant, version (the commit, or `sha256` of the variant file), the sheet path, and for PR 951 the fetch time and head commit from rows 1.2 and 1.3, then a `---` line.
8. Write the twelve renderings. Then write `pr951-as-merged-reference.md` as a byte copy of `samples/pr-951-body.md`. Then write `pr951-incumbent-vs-as-merged.md`, which the generator builds from the Evidence column of pr-951-facts.md:
   - Each body line is marked carried `[MEASURED]` when a row cites it, partly carried when the row holds only part of the line (lines 19 and 45), or omitted when no row cites it (for example line 40).
   - Each claim in the note carries one tag.
9. Write `artifacts/renderings/tools/validate.py`, separate from the generator. It re-parses the sheets and templates, matches each rendering against its template text line by line, and fails on:
   - a changed line whose text, outside its `[fact]` quotes, holds anything not on the connecting-word list;
   - a quote that is not a substring of its cited row's claim;
   - a tag whose row is missing from that sample's sheet;
   - a deleted template line that is not on the allowed list;
   - header values that differ from their sources;
   - the coverage rule and the `Closes` rule;
   - the base-branch phrase, the Launch contexts line or the real-host line not appearing exactly once with their required words (Constraints :23);
   - wrong arithmetic or the wrong path box.
10. Add `--selftest` to the validator. It injects each of these into one filled line in memory and must report every one as caught:
    - "This is an explicitly authorized existing bug-fix PR. [fact 4.9]"
    - "(needs separate authorization)" on a `[fact 4.8]` line
    - an untagged "Not applicable: protocol and CLI changes only."
    - a per-file number such as "773 lines [fact 3.1]"
    - a name that is not in its row
11. Write `artifacts/renderings/README.md` with the file list, the quote rule, the connecting-word list, the tick map with row ids, the label rule, the run commands, the strip pattern `\[fact [0-9.]+\]` that Task 9 can apply before counting, and the last validator and self-test output tagged `[MEASURED]`.
12. Run `uv run python .../tools/render.py`, then `uv run python .../tools/validate.py` and `uv run python .../tools/validate.py --selftest`. On any failure, change the fill data, never the sheets or the validator's rules, and run all three again until the validator passes all twelve files and the self-test catches every injected defect. If a field cannot be filled with quotes, it becomes `not known`. Write nothing outside `artifacts/renderings/`.

Not checked: whether the README note about stripping the tags is enough for Task 9's word counts. Risk: the inline `[fact N.M]` tags make the renderings longer than a real pull request body, so Task 9 must strip them the same way for all twelve files.
