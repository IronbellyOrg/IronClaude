model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified spawn path for a GPT T1 model on this install (refs/retry.md, "GPT spawn path: none verified")
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | Not missed. The reviewer marked it met in attempt 2 (review-2.md:3). The attempt failed on the scope sentence instead (review-2.md:5). The header is a hand-written line too, so it can break the same rule. Nothing ran a lint, type or test check over these files (extras-2.log:1), so a hand-written header was never checked. | Build the header from fixed labels plus copied values only. Those values are: the commit recorded in baseline.md:8; the variant file path and its sha256; and the body-version part of row 1.2 of the sample's sheet (pr-951-facts.md:8, small-facts.md:8, large-facts.md:8), copied word for word with its row tag at the end. It stays one line. |
| T8.AC2 | Not missed (review-2.md:3). But the test results and not-run text were rewritten by hand, and that is where the review found invented text: "needs separate authorization" sits next to sheet row 4.8, which says only that the checks were marked not run (review-2.md:5, pr-951-facts.md:39). The templates also contain `Closes` text that is not a fill: the pre-filled line (.github/PULL_REQUEST_TEMPLATE.md:15, variant-a-minimal.md:41, variant-b-size-aware.md:75, variant-c-reviewer-first.md:86) and the prompt comments that mention `Closes #N` (variant-a-minimal.md:40, variant-b-size-aware.md:74, variant-c-reviewer-first.md:85). | Copy every sheet row that says not run or not known whole into every rendering of that sample, with its row id: pr-951-facts.md:37-39 and :54-56; small-facts.md:38 and :53-55; large-facts.md:44, :52 and :58-60. Write `Closes #1423` only for the large sample, built from rows 5.1 and 5.2 (large-facts.md:50-51). For PR 951 and the small sample, delete the pre-filled `Closes #` line and its comment. The issue number in each `Refs #N` must appear in the cited row (pr-951-facts.md:46, small-facts.md:47, large-facts.md:52). |
| T8.AC3 | Not missed (review-2.md:3). | Copy the body-version part of row 1.2 (pr-951-facts.md:8) into the header of all four PR 951 renderings, with the tag `[SOURCE: pr-951-facts.md 1.2]`. The checker fails if any of the four lacks it. |

differs-by: The generator holds no sentences written by hand. Every filled piece of text is a pair of (sheet row id, piece of that row's claim cell). At run time the generator reads that claim cell from the live fact sheet and refuses to write a piece that is not found in it. The checker works as an allow-list, not as searches for known bad phrases: after the header, every line that is not unchanged template text must be fully made of tagged pieces of rows plus a short fixed list of allowed words. Anything a template field asks for that no row answers gets exactly `not known` (the plan's rule for unknown facts, TASK-WF-planTheResearchI-20261217-062949.md:116), or the checklist line stays unticked with no note.

Why this differs: attempts 1 and 2, and the one repair, kept hand-written fill sentences per sample, and each review then found one more kind of off-sheet text (review-2.md:5, "same problem as F1.2 and F2.1"). Removing free text stops that from happening again.

How the comparison note and the README are protected: they are not renderings, but they get the same allow-list check in a second mode.
- **Comparison note** (how the incumbent rendering differs from the as-merged PR 951 body): every row is either `[MEASURED]`, with the exact command run from the package root and its printed result, or `[SOURCE]`, with a word-for-word quote in backticks plus `path:line` into pr-951-body.md or into a rendering. The checker finds each quote at the cited line. No paraphrase of the body is allowed, and judgment rows cite only rows of the note itself.
- **README**: it states fill rules only. Each rule is a `[SOURCE]` quote of the plan's Task 8 text (TASK-WF-planTheResearchI-20261217-062949.md:116) or a `[MEASURED]` checker result. It holds no PR facts written by hand; counts such as additions plus deletions cite row 1.4 of each sheet (pr-951-facts.md:10, small-facts.md:10, large-facts.md:10).

steps:
1. Re-read the live inputs before writing anything:
   - Task 8 and the Constraints section of TASK-WF-planTheResearchI-20261217-062949.md.
   - The three fact sheets and the three body files under artifacts/samples/.
   - artifacts/baseline.md:8, which records the baseline commit.
   - .github/PULL_REQUEST_TEMPLATE.md. Assert that it is byte-equal to `git show acc38359bd2cfb771bddab09a445ef3c9061fb70:.github/PULL_REQUEST_TEMPLATE.md` and has 72 lines. Read the template from the repository, not from any /tmp copy.
   - The template text after the marker line in variant-a-minimal.md, variant-b-size-aware.md and variant-c-reviewer-first.md.
2. Write artifacts/renderings/tools/render.py. It parses every `| id | claim | tag | evidence |` table row of a sheet into a map from row id to (claim, tag).
   - The fill data is a map per sample and template field. Each entry is a list of (row id, start text, end text) or one of these allowed words: `not known`, `not run`, `ran`, `Refs #N`, `Closes #N`.
   - The generator takes each piece from the live claim cell. A piece is the whole cell. It may also be cut only at these points: after a leading "The body says " (only when the rest stands as a full clause), or before ", and ", ", which " or "; ". A cut never drops a "not" or "does not". Only the case of the first letter may change.
   - It adds ` [SOURCE: <sheet> <id>]` or ` [NOT KNOWN: <sheet> <id>]` after each piece. The tag word must match the row's tag column. In a table, the tag goes in the last cell.
   - `Refs #N` and `Closes #N` need a cited row that contains N. `Closes` is accepted only with large-facts.md rows 5.1 and 5.2.
   - `ran` or `not run` in a verification-table Result cell needs a word in the cited row that supports it. Otherwise the cell is `not known`. The Label column of variant C (variant-c-reviewer-first.md:78) is `not known` in every row, because no row gives VERIFIED, INFERRED or UNVERIFIED.
3. Fill each field from these rows:
   - **Summary or scope:** section 2 rows.
   - **Changes and the change-map tables:** section 3 rows.
   - **Testing Methods:** every section 4 row, whole, one paragraph each.
   - **Related Issues:** section 5 rows.
   - **Notes:** every section 6 row, and large-facts.md row 5.3, whole.
   - **Look-first fields** (variant-a-minimal.md:31, variant-b-size-aware.md:65, variant-c-reviewer-first.md:67): no row answers them, so write `not known` for that part.
   - **Screenshots, Risk and Rollout** (.github/PULL_REQUEST_TEMPLATE.md:68, variant-b-size-aware.md:89 and :93): `not known`.
   - **Incumbent line 21** (.github/PULL_REQUEST_TEMPLATE.md:21), which asserts that no skill changed: for PR 951 and the large sample, replace it with the row 3.1 piece (and, for PR 951, the whole of row 4.9). For the small sample, keep it and tag it with rows 3.1, 3.2 and 4.5.
   - **Checklist:** tick a line only when one cited row states what the line says (for PR 951, CI from row 4.4). The tick carries that piece and its tag. Leave every other line unticked with no note.
   - **Prompt comments:** each fill replaces its prompt comment. Delete unused `Closes #` lines and the comments that mention it.
4. For variant B, compute only additions plus deletions from row 1.4. Write a line such as "1504 lines of difference (1401 additions plus 103 deletions)" with a row 1.4 tag. Apply the rule at variant-b-size-aware.md:58: tick one path box, and for the small sample delete the "Expanded path only" section.
5. Write the twelve renderings with the one-line header described in the table, row T8.AC1.
6. Write pr951-as-merged-reference.md as a byte copy of samples/pr-951-body.md, and check it with `cmp`. Write the comparison note under the rules in the differs-by section.
7. Write the README: the fill rules, the allowed-word list, and the tag pattern `\[(SOURCE|NOT KNOWN): [^]]+\]`, so that Task 9 can strip tags with a stated rule.
8. Write artifacts/renderings/tools/check.py as a check that does not reuse the generator's data.
   - For each rendering, drop the header. Drop lines identical to a line of that variant's template text (comparing `- [x]` as `- [ ]`). Every remaining line must break down fully into tagged pieces, each found at an allowed cut in its cited live row with the right tag, plus allowed words and Markdown punctuation. Any leftover character fails the check and prints the line.
   - Also assert:
     - every ticked line has a tag;
     - no `<!--` remains after the header;
     - `Closes` appears only in the large renderings;
     - every not-run and not-known row of the sample appears whole;
     - all four PR 951 headers carry row 1.2.
   - Run the notes mode over the comparison note and the README.
9. Run the checker. Fix any failure only by changing a fill map entry to a row piece or to `not known`, never by adding words. Run it again until it prints zero failures for all fourteen files. Record the command and its output in the README as `[MEASURED]`.

I did not check whether the reviewer will accept `not known` in the variant C Label column. If the reviewer reads that column as a field the plan requires to be filled, the plan's rule for unknown facts (TASK-WF-planTheResearchI-20261217-062949.md:116) is the defence.
