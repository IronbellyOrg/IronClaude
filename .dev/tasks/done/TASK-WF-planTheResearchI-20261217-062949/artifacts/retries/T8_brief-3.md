pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 8: Render the incumbent and the three variants on each sample
Acceptance criteria:
T8.AC1: Twelve files exist in `./artifacts/renderings/` with the names above, and each one begins with a one-line header naming the sample, the variant, and the template or variant version used.
T8.AC2: In every rendering, a grep for an inserted `Closes` keyword matches only for a sample whose fact sheet says the work finished the issue, and every `not run` or `not known` in a fact sheet appears in the rendering.
T8.AC3: The renderings of PR 951 state which fetched body version they were drawn from.
Steps:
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
differs-by: no sentence is written by hand any more. Every filled piece of text is a contiguous quote taken from the Claim cell of a cited fact-sheet row, parsed from the sheet when the generator runs and marked inline with `[fact N.M]`. A validator with a built-in negative test fails the run on any word, name, path or number outside a quote or a short fixed list of connecting words. Template lines with no sheet row are handled like this: checklist lines stay unticked and unchanged, and prompt fields become the single line `not known`.
