# Quantitative scores for variants A, B and C (step 3, deterministic text measurement)

## Method

Five metrics were computed per variant by one Python script (in `## Script`) that reads only the seed brief and the three blind variants and writes nothing. RC (0.30) counts the 19 source requirements (the seven numbered items of the seed brief, 6 success-criterion bullets, 6 constraint bullets) that a variant matches, either by a shared run of 3 consecutive words (letters and digits only, case-folded, punctuation stripped, applied exactly as written) or by at least 60 percent of the requirement's content words (4 or more letters, stopwords removed) inside one unit, where a unit is a blank-line paragraph and every list or table line is its own unit. IC (0.25) is 1 minus genuine contradictions over scorable claims (a sentence or table row with a digit, a backtick span, or must, shall, never, always, and no "as appropriate" or "as needed"); candidate pairs need the same file:line cite or the same backticked identifier, a negation mismatch (not, never, no, without) and at least 4 shared content words, and every flagged pair was then read by hand. SR (0.15) is concrete over concrete plus vague, counted after removing the preamble before the first H2, headings, fences, table separator lines and the FR, T, R, Q, NG identifiers; concrete categories (thresholds, dates, backtick entities, bare paths, numbers) are removed from the line one after the other so nothing is counted twice. DC (0.15) is resolved over total internal references: each FR, T, R, Q or NG identifier occurrence outside headings and outside its own defining line (a line beginning with it, a table row beginning with it, or a heading containing it), plus `section X`, `Section X` and `See X` references whose target is a quoted, backticked or capitalised heading name; a section reference that matches no heading but sits in a line that names a file is treated as external and excluded. SC (0.15) is the variant's H2 count (outside code fences) over the largest H2 count of the three. QUANT is the weighted sum, rounded half-up to 3 decimals.

## Requirements extracted

Items 1 to 7 are taken from the seed brief "Known Context" bullets (items 3 and 4 share one bullet and are split at its semicolon); S1 to S6 are the "Success Criteria" bullets; C1 to C6 are the "Constraints" bullets. Backticks removed; texts are cut here for reading, the script uses them in full.

- I1 | item 1 decision comment on issue 721 | the owner decided on 3 Dec 2026 not to wait for shadow data; issue 721 has no comment saying so. Only the coordinator writes to issues, so this worker can draft the text but never post i
- I2 | item 2 spec-route derivation | refs/estimate.md (spec-route ownership table, lines 33 and 40) says spec-route: stays as the worker wrote it; refs/claim.md has no derivation step; templates/launch-prompt.md line 59 reads it to
- I3 | item 3 table header | src/superclaude/cli/estimate/estimate_table.py lines 119-124 hardcode the header policy values
- I4 | item 4 headline rounding |  estimate_lookup.py _headline (about line 1470-1484) prints the median unrounded while the basis line prints p50 5.08.
- I5 | item 5 working hours | class medians are 6.74 h (Feature complex) and 5.08 h (pooled complex) against recorded 24-48 h estimates. No launch level changes.
- I6 | item 6 refused rebuild | estimate rebuild 4af79006e845 --rescan-transcripts refuses because the git-ignored survey-local.json no longer hashes to the first manifest value; the 55 public records did not change; cause not prove
- I7 | item 7 five minor notes | five small notes (docstring fallback cases, a lost overhead is None assertion, rebuild.py docstring, literal command line in the band evidence file, stale fresh-build.py path at dataset-rebuild-20261
- S1 | success criterion 1 | Item 2 has one concrete rule: which complexity words map to which spec-route: value, where the derivation step lives (claim step, lookup script output, or both), and a test or check that fails if it regr
- S2 | success criterion 2 | Items 3 and 4 each have a specific fix (or a stated decline with reason) and a regression test.
- S3 | success criterion 3 | Items 5 and 6 each end as either a stated explanation in refs/estimate.md or a recorded decision to leave as is, with the evidence path.
- S4 | success criterion 4 | Item 7: each of the five notes is fixed or dropped with a one-line reason.
- S5 | success criterion 5 | Item 1 has the exact comment text ready for the coordinator to post, since this worker cannot post it.
- S6 | success criterion 6 | The requirements are small enough to implement in one pull request with a bounded diff and name every file touched.
- C1 | constraint 1 | This stage produces requirements and a design only. No implementation, commit or push at the spec stage.
- C2 | constraint 2 | A worker never posts an issue comment or changes an issue, label or Project field; the coordinator does.
- C3 | constraint 3 | No Orca link flags for this repo; nothing touches SuperClaude upstream.
- C4 | constraint 4 | Installed primitives must not name src/superclaude/... paths (they run in other projects).
- C5 | constraint 5 | Changes to estimate-table.json or the constants block must keep claims reproducible (header must match the values the lookup actually uses).
- C6 | constraint 6 | Items 2, 5 and 6 contain owner decisions; a design may recommend but must mark what needs the owner.

## Scores

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC requirement coverage | 0.30 | 0.684 | 0.579 | 0.474 |
| IC internal consistency | 0.25 | 1.000 | 1.000 | 1.000 |
| SR specificity ratio | 0.15 | 0.999 | 0.999 | 1.000 |
| DC dependency completeness | 0.15 | 1.000 | 1.000 | 1.000 |
| SC section coverage | 0.15 | 0.875 | 1.000 | 1.000 |
| **QUANT** | 1.00 | 0.886 | 0.873 | 0.842 |

QUANT_A=0.886, QUANT_B=0.873, QUANT_C=0.842.

Reading notes, so the numbers are not over-read:
- RC drives the gap. The three variants differ mostly in how many of the 19 source wordings they echo (A 13, B 11, C 9). Variant C writes absolute paths and its own headings, so it quotes the brief less; this measures wording overlap, not whether the design answers the requirement. The informational strict variant (a 3-word run must hold a content word) gave the same counts.
- IC, SR and DC saturate. IC is 1.000 for all three because no flagged pair was a genuine contradiction (see the review below); SR is 0.999, 0.999, 1.000 because the vague terms list occurs once, once and zero times in 600 to 800 concrete indicators; DC is 1.000 for all three because every internal reference resolves. C has only 14 identifier definitions and 1 identifier reference, so its DC rests on one reference.
- SC differs only because A has 7 H2 sections (no "Files touched") against 8 for B and C.

## Intermediate counts

Counts per metric (full printed output follows in the block below).

- RC matched: A 13/19, B 11/19, C 9/19.
- IC scorable claims: A 255, B 214, C 166. Flagged pairs: A 208, B 155, C 32 (395 in total). Genuine contradictions after reading: 0, 0, 0.
- SR concrete indicators: A 795 (12 dates, 681 backtick entities, 5 bare paths, 97 numbers), B 682, C 298; vague terms: A 1, B 1, C 0; thresholds like `<200ms`: none in any variant.
- DC: A 96/96 (93 identifier references, 3 resolved section references, 2 external excluded), B 58/58 (46 identifier references, 12 resolved section references, 1 external excluded), C 1/1.
- SC: A 7 H2, B 8 H2, C 8 H2 (max 8).

### Review of the flagged contradiction pairs

All 395 flagged pairs were read (the pair list is in the printed output below). None is a genuine contradiction; all were dropped, for these reasons:
1. A "No change to X" or "never changes Y" scope line paired with an edit instruction about a different part of the same file or rule (for example A:8-43, A:10-43, B:5-104); the shared file:line cite is the subject of the list, the values are not opposed.
2. A quoted old sentence ("stays as the worker wrote it") paired with the instruction to replace it (B:26-104, A:43-179, A:148-179); the negation is inside the quoted text being removed.
3. Test descriptions with a negated expected value (for example `not-complex`, "not exactly one spec-route line") paired with the rule they test (A:36-170, A:147-168).
4. The "never lowers brainstorm to design" rule paired with the owner alternative that would lower it (A:48-49, A:47-49, B:108-207); the alternative is marked as an owner decision, not stated as the design.
5. The known-gap statement (a worker's own complex plus design pair stays when the estimate job fails) paired with the raise rule (A:130-241, A:149-241, A:152-241); the rule is scoped to a successful apply and the gap is stated openly.
6. In variant C, 32 pairs matched mostly on words from the long absolute path prefix (home, coder, ironclaude) and a list item against its entry in the later "Files touched" index (for example C:36-132, C:122-152); the index repeats the instruction, it does not contradict it.
7. Index versus detail repeats in A and B (a file in "Files touched" against its test row, for example A:167-216, B:118-176).

### Printed output of the script (run 1)

```text
=== REQUIREMENTS EXTRACTED (19) ===
I1 | item 1 decision comment on issue 721 | the owner decided on 3 Dec 2026 not to wait for shadow data; issue 721 has no comment saying so. Only the coordinator writes to issues, so this worker can draft the text but never post it.
I2 | item 2 spec-route derivation | refs/estimate.md (spec-route ownership table, lines 33 and 40) says spec-route: stays as the worker wrote it; refs/claim.md has no derivation step; templates/launch-prompt.md line 59 reads it to pick the stage.
I3 | item 3 table header | src/superclaude/cli/estimate/estimate_table.py lines 119-124 hardcode the header policy values
I4 | item 4 headline rounding |  estimate_lookup.py _headline (about line 1470-1484) prints the median unrounded while the basis line prints p50 5.08.
I5 | item 5 working hours | class medians are 6.74 h (Feature complex) and 5.08 h (pooled complex) against recorded 24-48 h estimates. No launch level changes.
I6 | item 6 refused rebuild | estimate rebuild 4af79006e845 --rescan-transcripts refuses because the git-ignored survey-local.json no longer hashes to the first manifest value; the 55 public records did not change; cause not proven.
I7 | item 7 five minor notes | five small notes (docstring fallback cases, a lost overhead is None assertion, rebuild.py docstring, literal command line in the band evidence file, stale fresh-build.py path at dataset-rebuild-20261203.md:47).
S1 | success criterion 1 | Item 2 has one concrete rule: which complexity words map to which spec-route: value, where the derivation step lives (claim step, lookup script output, or both), and a test or check that fails if it regresses.
S2 | success criterion 2 | Items 3 and 4 each have a specific fix (or a stated decline with reason) and a regression test.
S3 | success criterion 3 | Items 5 and 6 each end as either a stated explanation in refs/estimate.md or a recorded decision to leave as is, with the evidence path.
S4 | success criterion 4 | Item 7: each of the five notes is fixed or dropped with a one-line reason.
S5 | success criterion 5 | Item 1 has the exact comment text ready for the coordinator to post, since this worker cannot post it.
S6 | success criterion 6 | The requirements are small enough to implement in one pull request with a bounded diff and name every file touched.
C1 | constraint 1 | This stage produces requirements and a design only. No implementation, commit or push at the spec stage.
C2 | constraint 2 | A worker never posts an issue comment or changes an issue, label or Project field; the coordinator does.
C3 | constraint 3 | No Orca link flags for this repo; nothing touches SuperClaude upstream.
C4 | constraint 4 | Installed primitives must not name src/superclaude/... paths (they run in other projects).
C5 | constraint 5 | Changes to estimate-table.json or the constants block must keep claims reproducible (header must match the values the lookup actually uses).
C6 | constraint 6 | Items 2, 5 and 6 contain owner decisions; a design may recommend but must mark what needs the owner.

=== RC: requirement coverage ===
-- variant A
  I1 MATCH ngram '2026 not to' (+8 more)
  I2 MATCH ngram 'as the worker' (+9 more)
  I3 MATCH ngram 'cli estimate estimate' (+2 more)
  I4 MATCH ngram 'estimate lookup py' (+2 more)
  I5 MATCH overlap 0.70
  I6 MATCH ngram 'git ignored survey' (+8 more)
  I7 MATCH ngram '20261203 md 47' (+5 more)
  S1 MATCH ngram 'where the derivation' (+0 more)
  S2 MISS  best overlap 0.29
  S3 MATCH ngram 'in refs estimate' (+1 more)
  S4 MISS  best overlap 0.43
  S5 MATCH ngram 'for the coordinator' (+0 more)
  S6 MATCH ngram 'one pull request' (+0 more)
  C1 MISS  best overlap 0.38
  C2 MATCH ngram 'worker never posts' (+0 more)
  C3 MISS  best overlap 0.12
  C4 MISS  best overlap 0.17
  C5 MATCH ngram 'estimate table json' (+1 more)
  C6 MISS  best overlap 0.38
  matched 13 / 19 = 0.684 (informational strict variant, 3-gram must hold a content word: 13 / 19 = 0.684)
-- variant B
  I1 MATCH ngram '3 dec 2026' (+7 more)
  I2 MATCH ngram 'as the worker' (+9 more)
  I3 MATCH ngram 'cli estimate estimate' (+2 more)
  I4 MATCH ngram 'basis line prints' (+3 more)
  I5 MISS  best overlap 0.50
  I6 MATCH ngram 'git ignored survey' (+4 more)
  I7 MATCH ngram '20261203 md 47' (+7 more)
  S1 MATCH ngram 'spec route value' (+1 more)
  S2 MISS  best overlap 0.29
  S3 MATCH ngram 'as is with' (+3 more)
  S4 MISS  best overlap 0.43
  S5 MATCH ngram 'for the coordinator' (+1 more)
  S6 MATCH ngram 'in one pull' (+1 more)
  C1 MISS  best overlap 0.38
  C2 MISS  best overlap 0.56
  C3 MISS  best overlap 0.38
  C4 MISS  best overlap 0.17
  C5 MATCH ngram 'constants block must' (+2 more)
  C6 MISS  best overlap 0.38
  matched 11 / 19 = 0.579 (informational strict variant, 3-gram must hold a content word: 11 / 19 = 0.579)
-- variant C
  I1 MISS  best overlap 0.47
  I2 MATCH ngram 'launch prompt md' (+3 more)
  I3 MATCH ngram 'cli estimate estimate' (+5 more)
  I4 MATCH ngram 'estimate lookup py' (+1 more)
  I5 MATCH ngram 'feature complex and' (+0 more)
  I6 MISS  best overlap 0.42
  I7 MATCH ngram 'dataset rebuild 20261203' (+4 more)
  S1 MISS  best overlap 0.42
  S2 MISS  best overlap 0.29
  S3 MATCH ngram 'refs estimate md' (+0 more)
  S4 MISS  best overlap 0.43
  S5 MATCH overlap 0.70
  S6 MISS  best overlap 0.17
  C1 MISS  best overlap 0.50
  C2 MATCH ngram 'an issue comment' (+1 more)
  C3 MISS  best overlap 0.12
  C4 MISS  best overlap 0.33
  C5 MATCH ngram 'estimate table json' (+0 more)
  C6 MISS  best overlap 0.25
  matched 9 / 19 = 0.474 (informational strict variant, 3-gram must hold a content word: 9 / 19 = 0.474)

=== IC: internal consistency ===
-- variant A: scorable claims 255, flagged pairs 208, genuine contradictions 0, IC 1.000
  PAIR A:8-43 subj=SK/refs/estimate.md:63 shared=['change', 'estimate', 'phase', 'refs']
    L21 neg=['no'] ..plexity:` or `Effort estimate:`; the phase 3 rules of `SK/refs/estimate.md:63` stay...
    L42 neg=- ..w of the ownership table, phase 2 and phase 3 cells), `SK/refs/estimate.md:63` (the sentence "The `spec-route:` line stays as the accuracy worker wrot..
  PAIR A:10-43 subj=spec-route: shared=['accuracy', 'change', 'claim', 'refs', 'route', 'spec']
    L22 neg=['no'] ..No change to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`)...
    L42 neg=- ..ummary lines" intro), `SK/refs/estimate.md:40` (the `- spec-route:` row of the ownership table, phase 2 and phase 3 cells), `SK/refs/estimate.md:63` (..
  PAIR A:10-44 subj=SK/refs/claim.md:61 shared=['claim', 'issue', 'refs', 'rule', 'summary', 'templates']
    L22 neg=['no'] .. to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`)...
    L42 neg=- ..Unchanged on purpose: `SK/refs/claim.md:61` (the worker's own rule), `SK/refs/claim.md:82` (failure rule f still leaves all three lines alone), `SK/te..
  PAIR A:10-52 subj=SK/refs/claim.md:61 shared=['claim', 'issue', 'refs', 'rule', 'summary', 'templates']
    L22 neg=['no'] .. to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`)...
    L44 neg=- ..ays for Complex" (`SK/templates/issue-summary.md:10`, `SK/refs/claim.md:61` "every Complex issue, is `brainstorm`"); the code applies the existing rul..
  PAIR A:10-113 subj=SK/refs/claim.md:61 shared=['claim', 'refs', 'rule', 'worker']
    L22 neg=['no'] .. to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`)...
    L90 neg=- ..rion to `design` and everything else to `brainstorm` (`SK/refs/claim.md:61`)...
  PAIR A:10-148 subj=spec-route: shared=['accuracy', 'refs', 'route', 'spec', 'summary', 'worker']
    L22 neg=['no'] ..No change to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`)...
    L137 neg=- ..`SK/refs/estimate.md:63`, replace "The `spec-route:` line stays as the accuracy worker wrote it." with: "The `spec-route:` line keeps the accuracy wor..
  PAIR A:10-158 subj=spec-route: shared=['claim', 'issue', 'route', 'spec']
    L22 neg=['no'] ..No change to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`)...
    L156 neg=- ..ep 4b text "... `Complexity:` line from the estimate; `spec-route:` stays" | assert the new clause of Docs edit 4, from "and the `Complexity:` line fr..
  PAIR A:10-232 subj=SK/refs/claim.md:61 shared=['claim', 'issue', 'refs', 'route', 'rule', 'worker']
    L22 neg=['no'] .. to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`)...
    L284 neg=- .. low: that pair already breaks the worker's own rule (`SK/refs/claim.md:61`) | the worker's reason stays on the line | owner may overrule FR-005 or th..
  PAIR A:14-71 subj=SK/refs/estimate.md:44 shared=['change', 'estimate', 'fixed', 'grammar', 'headline', 'hours']
    L24 neg=['no'] ..e headline line (`- Effort estimate: <number> hours`, `SK/refs/estimate.md:44`) or of the `Estimate basis:` forms (`SK/refs/estimate.md:46-55`)...
    L57 neg=- ..Rationale: the headline grammar is fixed and parsed (`SK/refs/estimate.md:44`, `SK/refs/claim.md:107` reads the hours), so a relabel is a breaking cha..
  PAIR A:34-37 subj=_finish shared=['complexity', 'finish', 'route', 'written']
    L40 neg=- ..0-1565`) right after `_headline` (`:1552`) and before `_finish` (`:1565`)...
    L40 neg=['no'] ..The summary is then written once by `_finish`, so no reader can see `Complexity: complex` beside `spec-route: design` on disk...
  PAIR A:34-130 subj=_headline shared=['apply', 'estimate', 'headline', 'lookup', 'raise', 'route']
    L40 neg=- ..d once from `_apply` (today `:1510-1565`) right after `_headline` (`:1552`) and before `_finish` (`:1565`)...
    L121 neg=['never', 'not'] ..path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` is not reached; `spec_route` is `null`; all three lines stay byte..
  PAIR A:34-152 subj=SK/scripts/estimate_lookup.py shared=['complexity', 'estimate', 'lookup', 'route', 'scripts']
    L40 neg=- ..**FR-002.** WHERE: `SK/scripts/estimate_lookup.py`, a new pure function `_raise_route(text: str, written_complexity: str | None) -> tuple[str, dict | ..
    L140 neg=['never', 'not'] ..`SK/scripts/estimate_lookup.py` docstring, Phases paragraph (`:247-262`), add after "A line the summary does not have is not added.": "In phases 2 and..
  PAIR A:35-226 subj=_headline shared=['calls', 'estimation', 'headline', 'keeps', 'launch', 'signature']
    L40 neg=- ..`_headline` (`:1470-1501`) keeps its signature, because `.dev/estimation/tools/launch_before_after.py:132` calls it directly...
    L272 neg=['not'] ..ev/estimation/tools/launch_before_after.py` (it calls `_headline`, whose signature FR-002 keeps; its output for class rows changes from six decimals t..
  PAIR A:36-47 subj=complex shared=['complex', 'design', 'route', 'wrote']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L43 neg=['never'] ..tever the estimate says (for example the worker wrote `complex` and `brainstorm`, and the estimate writes `medium`)...
  PAIR A:36-109 subj=complex shared=['complex', 'design', 'route', 'word']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L85 neg=['no', 'not'] ..| `complex` | anything else, or no token | unchanged | `{"changed": false, "cause": "route word is not design or brainstorm"}` |..
  PAIR A:36-110 subj=complex shared=['complex', 'exactly', 'line', 'route', 'spec']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L86 neg=['not'] ..| `complex` | zero lines or two or more lines start `- spec-route:` | unchanged | `{"changed": false, "cause": "not exactly one spec-route line"}` |..
  PAIR A:36-112 subj=Complexity: shared=['complexity', 'line', 'null', 'word', 'written']
    L40 neg=- .., which is non-null only when the same call wrote the `Complexity:` line) is `complex`, and the summary holds exactly one line starting `- spec-route:..
    L88 neg=['no', 'not'] ..ase 1, failure rule f, no structural word, band null, `Complexity:` line count not 1) | any | unchanged | `null` |..
  PAIR A:36-115 subj=design shared=['design', 'line', 'route', 'spec', 'summary']
    L40 neg=- ..arting `- spec-route:`, and that line's route word is `design`, the line is replaced by the raised line defined in `## Item 2 design in detail`...
    L92 neg=['no', 'not'] ..aise: the launch prompt sends every route that is not `design` to `/sc:brainstorm` (`SK/templates/launch-prompt.md:59`, "when `issue-summary.md` has t..
  PAIR A:36-130 subj=_headline shared=['headline', 'null', 'route', 'spec']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L121 neg=['never', 'not'] ..path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` is not reached; `spec_route` is `null`; all three lines stay byte..
  PAIR A:36-132 subj=_headline shared=['complex', 'complexity', 'exactly', 'headline', 'line', 'null']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L122 neg=['no', 'not', 'without'] ..r a summary without exactly one `- Complexity:` line: `_headline` returns `complexity: null` (`:1487-1500`), so no raise...
  PAIR A:36-140 subj=Complexity: shared=['complex', 'complexity', 'design', 'route', 'word']
    L40 neg=- .., which is non-null only when the same call wrote the `Complexity:` line) is `complex`, and the summary holds exactly one line starting `- spec-route:..
    L130 neg=['without'] ..(`SK/refs/claim.md:102`), so they already see the new `Complexity:` word; for a feature of medium or complex complexity the route floor forces `/sc:br..
  PAIR A:36-146 subj=Complexity: shared=['complex', 'complexity', 'design', 'line', 'route', 'spec']
    L40 neg=- .., which is non-null only when the same call wrote the `Complexity:` line) is `complex`, and the summary holds exactly one line starting `- spec-route:..
    L135 neg=['never'] ..ccuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same wr..
  PAIR A:36-149 subj=Complexity: shared=['complex', 'complexity', 'design', 'line', 'route', 'spec']
    L40 neg=- .., which is non-null only when the same call wrote the `Complexity:` line) is `complex`, and the summary holds exactly one line starting `- spec-route:..
    L138 neg=['never'] .. the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/est..
  PAIR A:36-152 subj=complex shared=['call', 'complex', 'complexity', 'design', 'exactly', 'holds']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L140 neg=['never', 'not'] .. 2 and 3, when this call sets the Complexity line to ``complex`` and the summary holds exactly one ``- spec-route:`` line whose route word is ``design..
  PAIR A:36-160 subj=complex shared=['complex', 'design', 'line', 'raised', 'route', 'spec']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L158 neg=['not'] ..it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal at `:527-528` | `e..
  PAIR A:36-164 subj=design shared=['design', 'raised', 'route', 'spec', 'summary']
    L40 neg=- ..arting `- spec-route:`, and that line's route word is `design`, the line is replaced by the raised line defined in `## Item 2 design in detail`...
    L162 neg=['not'] ..writes the route and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not c..
  PAIR A:36-167 subj=complex shared=['complex', 'complexity', 'design', 'line', 'raised', 'route']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L172 neg=['not'] .. `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, parametrized..
  PAIR A:36-168 subj=complex shared=['complex', 'line', 'route', 'spec', 'summary', 'word']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L173 neg=['not'] ..| `test_a_brainstorm_route_is_never_lowered` (summary `complex` plus `- spec-route: brainstorm - x`, word `not-complex`, band 4, phase 3) | the route ..
  PAIR A:36-170 subj=complex shared=['complex', 'exactly', 'line', 'route', 'spec', 'word']
    L40 neg=- ..WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Compl..
    L175 neg=['no', 'not'] .._alone_with_a_cause` (two `- spec-route:` lines, word `complex`) | both lines byte-equal; `result["spec_route"]["cause"] == "not exactly one spec-rout..
  PAIR A:36-180 subj=design shared=['design', 'route', 'spec', 'wrote']
    L40 neg=- ..arting `- spec-route:`, and that line's route word is `design`, the line is replaced by the raised line defined in `## Item 2 design in detail`...
    L185 neg=['no'] ..route:` row of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no..
  PAIR A:38-146 subj=Complexity: shared=['complexity', 'line', 'lookup', 'script', 'write']
    L40 neg=- ..: the lookup script is already the only writer of the `Complexity:` line in phases 2 and 3 (`SK/refs/estimate.md:38`); making the same writer update t..
    L135 neg=['never'] ..ccuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same wr..
  PAIR A:38-149 subj=Complexity: shared=['complexity', 'estimate', 'line', 'refs']
    L40 neg=- ..: the lookup script is already the only writer of the `Complexity:` line in phases 2 and 3 (`SK/refs/estimate.md:38`); making the same writer update t..
    L138 neg=['never'] .. the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/est..
  PAIR A:39-152 subj=SK/scripts/estimate_lookup.py shared=['docstring', 'estimate', 'list', 'lookup', 'output', 'scripts']
    L41 neg=- ..**FR-003.** WHERE: `SK/scripts/estimate_lookup.py`, `_outcome` (`:1322-1338`) and the module docstring output list (`:266-274`)...
    L140 neg=['never', 'not'] ..`SK/scripts/estimate_lookup.py` docstring, Phases paragraph (`:247-262`), add after "A line the summary does not have is not added.": "In phases 2 and..
  PAIR A:40-120 subj=_raise_route shared=['output', 'raise', 'returns', 'route', 'value']
    L41 neg=- .. key `spec_route`, null by default, holding the value `_raise_route` returns (shapes in `## Item 2 design in detail`)...
    L100 neg=['without'] ..Pure function: `_raise_route` takes text and returns text plus the output value, so it is unit-tested without a table, a registry or a run folder, and..
  PAIR A:40-130 subj=_raise_route shared=['apply', 'null', 'raise', 'route', 'spec']
    L41 neg=- .. key `spec_route`, null by default, holding the value `_raise_route` returns (shapes in `## Item 2 design in detail`)...
    L121 neg=['never', 'not'] ..lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` is not reached; `spec_route` is `null`; all three lines stay byte-equal...
  PAIR A:40-152 subj=spec_route shared=['design', 'output', 'route', 'spec']
    L41 neg=- ..WHAT: the apply output gains one top-level key `spec_route`, null by default, holding the value `_raise_route` returns (shapes in `## Item 2 design in..
    L140 neg=['never', 'not'] ..`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`` route is never lowered." Add `spec_route` to the output list at..
  PAIR A:40-229 subj=_raise_route shared=['design', 'raise', 'route', 'spec']
    L41 neg=- .. key `spec_route`, null by default, holding the value `_raise_route` returns (shapes in `## Item 2 design in detail`)...
    L281 neg=['never'] ..`, `PKG/core/WORKER-CONTRACT.md:421`) | T-01 | revert `_raise_route`; summaries written before the revert keep their raised line, which every reader t..
  PAIR A:43-145 subj=SK/refs/estimate.md:33 shared=['accuracy', 'claim', 'estimate', 'line', 'refs', 'route']
    L42 neg=- ..tem 2 design in detail`, section "Docs that change"): `SK/refs/estimate.md:33` (last sentence of the "Summary lines" intro), `SK/refs/estimate.md:40` ..
    L135 neg=['no'] ..`SK/refs/estimate.md:33`, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the swit..
  PAIR A:43-149 subj=SK/refs/claim.md:64 shared=['claim', 'design', 'estimate', 'line', 'lines', 'refs']
    L42 neg=- ..oute:` line stays as the accuracy worker wrote it."), `SK/refs/claim.md:64` (Step 4b, the clause "`spec-route:` stays as the worker wrote it"), `SK/SK..
    L138 neg=['never'] ..`SK/refs/claim.md:64`, replace "`spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value." with:..
  PAIR A:43-151 subj=spec-route: shared=['changes', 'claim', 'clause', 'estimate', 'route', 'spec']
    L42 neg=- ..ummary lines" intro), `SK/refs/estimate.md:40` (the `- spec-route:` row of the ownership table, phase 2 and phase 3 cells), `SK/refs/estimate.md:63` (..
    L139 neg=['never'] ..claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" (about a failure) stays...
  PAIR A:43-152 subj=:247-262 shared=['design', 'docstring', 'estimate', 'line', 'lookup', 'paragraph']
    L42 neg=- ..ragraph of the `estimate_lookup.py` module docstring (`:247-262`)...
    L140 neg=['never', 'not'] ..ipts/estimate_lookup.py` docstring, Phases paragraph (`:247-262`), add after "A line the summary does not have is not added.": "In phases 2 and 3, whe..
  PAIR A:43-179 subj=spec-route: shared=['claim', 'docs', 'estimate', 'route', 'spec', 'stays']
    L42 neg=- ..ummary lines" intro), `SK/refs/estimate.md:40` (the `- spec-route:` row of the ownership table, phase 2 and phase 3 cells), `SK/refs/estimate.md:63` (..
    L184 neg=['not'] ..text test | the needle of Docs edit 4 is in Wave 4; `"`spec-route:` stays" not in wave4` |..
  PAIR A:43-180 subj=spec-route: shared=['claim', 'design', 'estimate', 'ownership', 'refs', 'route']
    L42 neg=- ..ummary lines" intro), `SK/refs/estimate.md:40` (the `- spec-route:` row of the ownership table, phase 2 and phase 3 cells), `SK/refs/estimate.md:63` (..
    L185 neg=['no'] .. | `test_the_ownership_table_names_the_raise` | the `- spec-route:` row of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the fi..
  PAIR A:44-115 subj=SK/templates/launch-prompt.md:59 shared=['issue', 'launch', 'prompt', 'summary', 'templates']
    L42 neg=- ..ree lines alone), `SK/templates/issue-summary.md:10`, `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`...
    L92 neg=['no', 'not'] ..every route that is not `design` to `/sc:brainstorm` (`SK/templates/launch-prompt.md:59`, "when `issue-summary.md` has the line `spec-route: design`, ..
  PAIR A:44-119 subj=PKG/core/WORKER-CONTRACT.md:421 shared=['contract', 'core', 'issue', 'launch', 'prompt', 'rule']
    L42 neg=- ..e-summary.md:10`, `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`...
    L99 neg=['not'] .. the same rule in `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421` and the coordinator's reading for `brief.build` (`PKG/cli/issu..
  PAIR A:44-126 subj=PKG/core/WORKER-CONTRACT.md:421 shared=['contract', 'core', 'launch', 'prompt', 'templates', 'worker']
    L42 neg=- ..e-summary.md:10`, `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`...
    L114 neg=['never'] ..st for that text (`SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`) read it as brainstorm...
  PAIR A:44-130 subj=SK/refs/claim.md:82 shared=['claim', 'failure', 'lines', 'refs', 'rule', 'three']
    L42 neg=- ..rpose: `SK/refs/claim.md:61` (the worker's own rule), `SK/refs/claim.md:82` (failure rule f still leaves all three lines alone), `SK/templates/issue-s..
    L121 neg=['never', 'not'] ..Failure rule f (`SK/refs/claim.md:82`): `apply` takes the early path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` i..
  PAIR A:44-229 subj=PKG/core/WORKER-CONTRACT.md:421 shared=['contract', 'core', 'launch', 'prompt', 'templates', 'worker']
    L42 neg=- ..e-summary.md:10`, `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`...
    L281 neg=['never'] ..nce of that text (`SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`) | T-01 | revert `_raise_route`; summaries written before the ..
  PAIR A:47-48 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'estimate', 'medium']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L43 neg=- ..im.md:61`); the estimate supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while..
  PAIR A:47-52 subj=brainstorm shared=['brainstorm', 'code', 'complex', 'says']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L44 neg=- ..d:10`, `SK/refs/claim.md:61` "every Complex issue, is `brainstorm`"); the code applies the existing rule and adds none...
  PAIR A:47-113 subj=brainstorm shared=['brainstorm', 'design', 'medium', 'worker']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L90 neg=- ..ceptance criterion to `design` and everything else to `brainstorm` (`SK/refs/claim.md:61`)...
  PAIR A:47-114 subj=brainstorm shared=['brainstorm', 'code', 'complex', 'estimate']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L90 neg=- .. the half that the estimate changes: `complex` forces `brainstorm`...
  PAIR A:47-147 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'estimate', 'route', 'worker']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L136 neg=- ..accuracy worker; the lookup script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
  PAIR A:47-148 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'estimate', 'route', 'worker']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L137 neg=- ..er's route, except that a `design` route is raised to `brainstorm`, with the worker's reason kept on the line, when the lookup script sets the `Comple..
  PAIR A:47-150 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'route', 'worker', 'wrote']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L139 neg=- .. it)" with "(and raise a `spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)"...
  PAIR A:47-158 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'estimate', 'route']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L156 neg=- ..omplex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:111` |..
  PAIR A:47-232 subj=design shared=['complex', 'design', 'route', 'worker', 'wrote']
    L43 neg=['never'] ..A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and th..
    L284 neg=- ..| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/..
  PAIR A:47-241 subj=complex shared=['complex', 'design', 'estimate', 'worker']
    L43 neg=['never'] ..tever the estimate says (for example the worker wrote `complex` and `brainstorm`, and the estimate writes `medium`)...
    L293 neg=- ..stency.** When the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:48-49 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'estimate', 'medium', 'needs']
    L43 neg=- ..im.md:61`); the estimate supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while..
    L43 neg=['not'] ..Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet;..
  PAIR A:48-140 subj=/sc:design shared=['brainstorm', 'claim', 'complex', 'design', 'medium', 'refs']
    L43 neg=- ..supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while a wrong `design` skips t..
    L130 neg=['without'] ..mplexity the route floor forces `/sc:brainstorm` then `/sc:design` before any build step (`route_floor.py:198-203`, `:225-243`)...
  PAIR A:48-149 subj=brainstorm shared=['brainstorm', 'claim', 'complex', 'design', 'estimate', 'refs']
    L43 neg=- ..im.md:61`); the estimate supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while..
    L138 neg=['never'] ..omplex` it also raises a `spec-route: design` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers a `brainstorm` route, and a li..
  PAIR A:48-152 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'estimate']
    L43 neg=- ..im.md:61`); the estimate supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while..
    L140 neg=['never', 'not'] ..ose route word is ``design``, that line is raised to ``brainstorm`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`..
  PAIR A:48-164 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'estimate', 'refs']
    L43 neg=- ..im.md:61`); the estimate supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while..
    L162 neg=['not'] ..oute and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
  PAIR A:48-180 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'estimate', 'refs', 'step']
    L43 neg=- ..im.md:61`); the estimate supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while..
    L185 neg=['no'] ..of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no longer cont..
  PAIR A:49-113 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'medium', 'refs', 'simple']
    L43 neg=['not'] ..Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet;..
    L90 neg=- ..ceptance criterion to `design` and everything else to `brainstorm` (`SK/refs/claim.md:61`)...
  PAIR A:49-147 subj=brainstorm shared=['brainstorm', 'design', 'estimate', 'refs', 'worker']
    L43 neg=['not'] ..Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet;..
    L136 neg=- ..accuracy worker; the lookup script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
  PAIR A:49-148 subj=brainstorm shared=['brainstorm', 'design', 'estimate', 'refs', 'worker']
    L43 neg=['not'] ..Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet;..
    L137 neg=- ..er's route, except that a `design` route is raised to `brainstorm`, with the worker's reason kept on the line, when the lookup script sets the `Comple..
  PAIR A:49-158 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'estimate', 'step']
    L43 neg=['not'] ..Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet;..
    L156 neg=- ..omplex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:111` |..
  PAIR A:49-232 subj=design shared=['claim', 'design', 'owner', 'refs', 'worker']
    L43 neg=['not'] ..Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet;..
    L284 neg=- ..| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/..
  PAIR A:49-241 subj=design shared=['claim', 'design', 'estimate', 'refs', 'worker']
    L43 neg=['not'] ..Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet;..
    L293 neg=- ..the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:51-146 subj=brainstorm shared=['brainstorm', 'complex', 'goes', 'issue']
    L44 neg=- ..WHAT: a complex result goes to `brainstorm` even when the issue states a "Done when" list or other acceptance criterion...
    L135 neg=['never'] ..o `complex`, it raises a `spec-route: design` line to `brainstorm` in the same write, because every Complex issue goes to brainstorm, and it never low..
  PAIR A:52-146 subj=brainstorm shared=['brainstorm', 'complex', 'every', 'issue']
    L44 neg=- ..d:10`, `SK/refs/claim.md:61` "every Complex issue, is `brainstorm`"); the code applies the existing rule and adds none...
    L135 neg=['never'] ..o `complex`, it raises a `spec-route: design` line to `brainstorm` in the same write, because every Complex issue goes to brainstorm, and it never low..
  PAIR A:52-149 subj=brainstorm shared=['brainstorm', 'claim', 'complex', 'refs', 'summary']
    L44 neg=- ..d:10`, `SK/refs/claim.md:61` "every Complex issue, is `brainstorm`"); the code applies the existing rule and adds none...
    L138 neg=['never'] ..omplex` it also raises a `spec-route: design` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers a `brainstorm` route, and a li..
  PAIR A:52-164 subj=brainstorm shared=['brainstorm', 'claim', 'code', 'issue', 'refs', 'says']
    L44 neg=- ..d:10`, `SK/refs/claim.md:61` "every Complex issue, is `brainstorm`"); the code applies the existing rule and adds none...
    L162 neg=['not'] ..oute and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
  PAIR A:52-180 subj=brainstorm shared=['brainstorm', 'claim', 'issue', 'refs']
    L44 neg=- ..d:10`, `SK/refs/claim.md:61` "every Complex issue, is `brainstorm`"); the code applies the existing rule and adds none...
    L185 neg=['no'] ..of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no longer cont..
  PAIR A:54-187 subj=stored_quantiles shared=['idle', 'keys', 'quantiles', 'stored']
    L48 neg=- ..e_s` and `clock_end`, and rename `range_quantiles` to `stored_quantiles` with the same value (`list(policy["range_quantiles"]["illustration"])`, which..
    L197 neg=['never'] ..ew `policies` shape (`gap_rule`, `idle_thresholds_s`, `stored_quantiles`); all lookup tests must still pass, which proves the lookup never read the dr..
  PAIR A:55-187 subj=gap_rule shared=['header', 'idle', 'policies', 'quantiles', 'rule', 'stored']
    L48 neg=- ..The header `policies` then holds exactly `gap_rule`, `idle_thresholds_s` and `stored_quantiles`...
    L197 neg=['never'] ..| the header fixture | uses the new `policies` shape (`gap_rule`, `idle_thresholds_s`, `stored_quantiles`); all lookup tests must still pass, which pr..
  PAIR A:58-231 subj=estimate_lookup.py:930 shared=['claim', 'estimate', 'idle', 'keys', 'lookup', 'policies']
    L48 neg=['no'] ..ookup reads only `idle_thresholds_s` from `policies` (`estimate_lookup.py:930-943`, `:1414`), so dropping and renaming the other keys changes no claim..
    L283 neg=- .. `PKG/` and `tests/` is `parse_table` and `_look_up` (`estimate_lookup.py:930-943`, `:1414`), which read `idle_thresholds_s` only; the design spec und..
  PAIR A:59-213 subj=SK/data/estimate-table.json shared=['data', 'estimate', 'json', 'table']
    L49 neg=- ..**FR-008.** WHERE: `SK/data/estimate-table.json`...
    L249 neg=['never'] ..| `SK/data/estimate-table.json` | FR-008 (regenerated by the CLI, never hand-edited) |..
  PAIR A:66-189 subj=_show shared=['half', 'headline', 'round', 'show']
    L53 neg=['no'] ..WHAT: format the class p50 with the existing `_show` (`:765-769`, two decimals at most, ROUND_HALF_UP, no trailing zeros) instead of `format_decimal`,..
    L204 neg=- ..rt estimate: 4.29 hours"` (ROUND_HALF_UP, the rule of `_show`) |..
  PAIR A:70-73 subj=Total: shared=['breakdown', 'level', 'owner', 'total']
    L57 neg=['no', 'not'] ..t after the sentence that ends "else as the breakdown `Total:`." WHAT: add the text of `## Item 2 design in detail`, section "Item 5 sentences" (two s..
    L57 neg=- ..e: change the launch level rule to read the breakdown `Total:` instead of the headline; out of this pull request's scope (NG-7)...
  PAIR A:70-154 subj=Total: shared=['breakdown', 'else', 'estimate', 'inserted', 'refs', 'total']
    L57 neg=['no', 'not'] ..t after the sentence that ends "else as the breakdown `Total:`." WHAT: add the text of `## Item 2 design in detail`, section "Item 5 sentences" (two s..
    L146 neg=- ..`SK/refs/estimate.md:63` after "else as the breakdown `Total:`.":..
  PAIR A:70-245 subj=Total: shared=['breakdown', 'level', 'planning', 'total']
    L57 neg=['no', 'not'] ..t after the sentence that ends "else as the breakdown `Total:`." WHAT: add the text of `## Item 2 design in detail`, section "Item 5 sentences" (two s..
    L294 neg=- ..e (change the launch level rule to read the breakdown `Total:`, or add a planning figure beside the headline) is a behaviour change that belongs to it..
  PAIR A:71-230 subj=SK/refs/claim.md:107 shared=['claim', 'hours', 'reader', 'refs']
    L57 neg=- ..rammar is fixed and parsed (`SK/refs/estimate.md:44`, `SK/refs/claim.md:107` reads the hours), so a relabel is a breaking change for every reader; res..
    L282 neg=['no'] ..6.005): it prints `16` and passes `16 hours or less` (`SK/refs/claim.md:107`). No class p50 is above 6.74 at 900 s today | accepted; noted here so a l..
  PAIR A:73-156 subj=Total: shared=['launch', 'level', 'rule', 'total']
    L57 neg=- ..e: change the launch level rule to read the breakdown `Total:` instead of the headline; out of this pull request's scope (NG-7)...
    L148 neg=['no', 'not'] ..that check reads its working-time p50 in place of the `Total:`."..
  PAIR A:80-192 subj=source_hashes shared=['differ', 'hashes', 'rebuild', 'source']
    L62 neg=['without'] .. and append `: ` plus the sorted names of the keys of `source_hashes` (of `manifest.json`, which is committed and public) whose values differ between ..
    L212 neg=- ..ashes"` stays; add `match` on the name of the changed `source_hashes` key (the raw folder key of `REPO`) |..
  PAIR A:80-196 subj=--rescan-transcripts shared=['names', 'rebuild', 'rescan', 'transcripts']
    L62 neg=['without'] ..nscript interval file` when that hash differs without `--rescan-transcripts`, plus the fixed words `non-public raw folders` when the `manifest-local.j..
    L221 neg=- ..string_names_the_rescan` | `rebuild.__doc__` contains `--rescan-transcripts` (FR-015) |..
  PAIR A:85-152 subj=SK/scripts/estimate_lookup.py shared=['docstring', 'estimate', 'lookup', 'scripts']
    L66 neg=- ..(note 7a, fix)** WHERE: `SK/scripts/estimate_lookup.py` module docstring, `:258-260`...
    L140 neg=['never', 'not'] ..`SK/scripts/estimate_lookup.py` docstring, Phases paragraph (`:247-262`), add after "A line the summary does not have is not added.": "In phases 2 and..
  PAIR A:86-154 subj=SK/refs/estimate.md:63 shared=['else', 'estimate', 'refs', 'total']
    L66 neg=['no'] ..o the Total", matching `_headline` (`:1478-1484`) and `SK/refs/estimate.md:63`...
    L146 neg=- ..Inserted in `SK/refs/estimate.md:63` after "else as the breakdown `Total:`.":..
  PAIR A:86-195 subj=adopted_arm shared=['adopted', 'estimate', 'headline', 'null']
    L66 neg=['no'] ..e (no level reaches the floor, or the table header's ``adopted_arm`` is null) to the Total", matching `_headline` (`:1478-1484`) and `SK/refs/estimate..
    L220 neg=- ..es_both_headline_fallbacks` | `el.__doc__` contains "``adopted_arm`` is null" (FR-013) |..
  PAIR A:93-196 subj=--rescan-transcripts shared=['estimate', 'rebuild', 'rescan', 'transcripts']
    L68 neg=['without'] ..rm `uv run <cli> estimate rebuild <first snapshot id> [--rescan-transcripts] [--projects <folder>]` (options at `PKG/cli/estimate/cli.py:67-88`) and o..
    L221 neg=- ..string_names_the_rescan` | `rebuild.__doc__` contains `--rescan-transcripts` (FR-015) |..
  PAIR A:104-130 subj=apply shared=['apply', 'estimate', 'headline', 'lookup', 'route', 'spec']
    L79 neg=- ..Inputs: the complexity word that `apply` wrote in this call (`headline["complexity"]`, `estimate_lookup.py:1496-1500`) and the route word of the one `..
    L121 neg=['never', 'not'] ..Failure rule f (`SK/refs/claim.md:82`): `apply` takes the early path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` i..
  PAIR A:104-149 subj=apply shared=['apply', 'complexity', 'estimate', 'line', 'route', 'spec']
    L79 neg=- ..Inputs: the complexity word that `apply` wrote in this call (`headline["complexity"]`, `estimate_lookup.py:1496-1500`) and the route word of the one `..
    L138 neg=['never'] ..not set keeps the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstor..
  PAIR A:106-149 subj=apply shared=['apply', 'complexity', 'line', 'route', 'spec']
    L81 neg=- ..| Complexity written by this `apply` | Route word on the line | Result line | `spec_route` output |..
    L138 neg=['never'] ..not set keeps the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstor..
  PAIR A:106-152 subj=spec_route shared=['complexity', 'line', 'output', 'route', 'spec', 'word']
    L81 neg=- ..this `apply` | Route word on the line | Result line | `spec_route` output |..
    L140 neg=['never', 'not'] ..`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`` route is never lowered." Add `spec_route` to the output list at..
  PAIR A:107-109 subj=complex shared=['brainstorm', 'changed', 'complex', 'design']
    L83 neg=- ..| `complex` | `design` | raised line (below) | `{"changed": true, "from": "design", "to": "brainstorm"}` |..
    L85 neg=['no', 'not'] ..| `complex` | anything else, or no token | unchanged | `{"changed": false, "cause": "route word is not design or brainstorm"}` |..
  PAIR A:107-146 subj=complex shared=['brainstorm', 'complex', 'design', 'line']
    L83 neg=- ..| `complex` | `design` | raised line (below) | `{"changed": true, "from": "design", "to": "brainstorm"}` |..
    L135 neg=['never'] ..ites it; when the lookup script sets `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same write, because ever..
  PAIR A:107-149 subj=complex shared=['brainstorm', 'complex', 'design', 'line']
    L83 neg=- ..| `complex` | `design` | raised line (below) | `{"changed": true, "from": "design", "to": "brainstorm"}` |..
    L138 neg=['never'] ..ric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/estimate.md`, Summar..
  PAIR A:107-152 subj=complex shared=['brainstorm', 'complex', 'design', 'line', 'raised']
    L83 neg=- ..| `complex` | `design` | raised line (below) | `{"changed": true, "from": "design", "to": "brainstorm"}` |..
    L140 neg=['never', 'not'] .. 2 and 3, when this call sets the Complexity line to ``complex`` and the summary holds exactly one ``- spec-route:`` line whose route word is ``design..
  PAIR A:107-160 subj=complex shared=['brainstorm', 'changed', 'complex', 'design', 'line', 'raised']
    L83 neg=- ..| `complex` | `design` | raised line (below) | `{"changed": true, "from": "design", "to": "brainstorm"}` |..
    L158 neg=['not'] ..it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal at `:527-528` | `e..
  PAIR A:107-167 subj=complex shared=['brainstorm', 'changed', 'complex', 'design', 'line', 'raised']
    L83 neg=- ..| `complex` | `design` | raised line (below) | `{"changed": true, "from": "design", "to": "brainstorm"}` |..
    L172 neg=['not'] .. `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, parametrized..
  PAIR A:108-109 subj=complex shared=['brainstorm', 'cause', 'changed', 'complex', 'false', 'unchanged']
    L84 neg=- ..| `complex` | `brainstorm` | unchanged | `{"changed": false, "cause": "already brainstorm"}` |..
    L85 neg=['no', 'not'] ..| `complex` | anything else, or no token | unchanged | `{"changed": false, "cause": "route word is not design or brainstorm"}` |..
  PAIR A:108-110 subj=complex shared=['cause', 'changed', 'complex', 'false', 'unchanged']
    L84 neg=- ..| `complex` | `brainstorm` | unchanged | `{"changed": false, "cause": "already brainstorm"}` |..
    L86 neg=['not'] ..| `complex` | zero lines or two or more lines start `- spec-route:` | unchanged | `{"changed": false, "cause": "not exactly one spec-route line"}` |..
  PAIR A:109-147 subj=complex shared=['brainstorm', 'complex', 'design', 'route']
    L85 neg=['no', 'not'] ..| `complex` | anything else, or no token | unchanged | `{"changed": false, "cause": "route word is not design or brainstorm"}` |..
    L136 neg=- ..design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
  PAIR A:109-148 subj=complex shared=['brainstorm', 'complex', 'design', 'route']
    L85 neg=['no', 'not'] ..| `complex` | anything else, or no token | unchanged | `{"changed": false, "cause": "route word is not design or brainstorm"}` |..
    L137 neg=- ..when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
  PAIR A:109-150 subj=complex shared=['brainstorm', 'complex', 'design', 'route']
    L85 neg=['no', 'not'] ..| `complex` | anything else, or no token | unchanged | `{"changed": false, "cause": "route word is not design or brainstorm"}` |..
    L139 neg=- ..n` line to `brainstorm` when the new `Complexity:` is `complex`)"...
  PAIR A:109-158 subj=complex shared=['brainstorm', 'complex', 'design', 'route']
    L85 neg=['no', 'not'] ..| `complex` | anything else, or no token | unchanged | `{"changed": false, "cause": "route word is not design or brainstorm"}` |..
    L156 neg=- ..from the estimate; when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:1..
  PAIR A:110-148 subj=complex shared=['complex', 'line', 'lines', 'route', 'spec']
    L86 neg=['not'] ..| `complex` | zero lines or two or more lines start `- spec-route:` | unchanged | `{"changed": false, "cause": "not exactly one spec-route line"}` |..
    L137 neg=- ..when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
  PAIR A:110-150 subj=complex shared=['complex', 'line', 'route', 'spec']
    L86 neg=['not'] ..| `complex` | zero lines or two or more lines start `- spec-route:` | unchanged | `{"changed": false, "cause": "not exactly one spec-route line"}` |..
    L139 neg=- ..n` line to `brainstorm` when the new `Complexity:` is `complex`)"...
  PAIR A:110-158 subj=complex shared=['complex', 'line', 'route', 'spec']
    L86 neg=['not'] ..| `complex` | zero lines or two or more lines start `- spec-route:` | unchanged | `{"changed": false, "cause": "not exactly one spec-route line"}` |..
    L156 neg=- ..from the estimate; when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:1..
  PAIR A:113-149 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'refs', 'worker']
    L90 neg=- ..ceptance criterion to `design` and everything else to `brainstorm` (`SK/refs/claim.md:61`)...
    L138 neg=['never'] ..omplex` it also raises a `spec-route: design` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers a `brainstorm` route, and a li..
  PAIR A:113-164 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'refs', 'worker']
    L90 neg=- ..ceptance criterion to `design` and everything else to `brainstorm` (`SK/refs/claim.md:61`)...
    L162 neg=['not'] ..oute and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
  PAIR A:113-180 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'refs', 'worker']
    L90 neg=- ..ceptance criterion to `design` and everything else to `brainstorm` (`SK/refs/claim.md:61`)...
    L185 neg=['no'] ..of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no longer cont..
  PAIR A:115-138 subj=SK/templates/launch-prompt.md:59 shared=['brainstorm', 'design', 'launch', 'line', 'prompt', 'route']
    L92 neg=['no', 'not'] ..every route that is not `design` to `/sc:brainstorm` (`SK/templates/launch-prompt.md:59`, "when `issue-summary.md` has the line `spec-route: design`, ..
    L129 neg=- ..The launch prompt spec block (`SK/templates/launch-prompt.md:59`) and, at level `none`, the coordinator's brief row `spec-design` or `spec-brainstorm`..
  PAIR A:115-147 subj=design shared=['brainstorm', 'design', 'route', 'spec']
    L92 neg=['no', 'not'] ..aise: the launch prompt sends every route that is not `design` to `/sc:brainstorm` (`SK/templates/launch-prompt.md:59`, "when `issue-summary.md` has t..
    L136 neg=- ..cy worker | accuracy worker; the lookup script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
  PAIR A:115-148 subj=design shared=['brainstorm', 'design', 'line', 'route', 'spec', 'summary']
    L92 neg=['no', 'not'] ..aise: the launch prompt sends every route that is not `design` to `/sc:brainstorm` (`SK/templates/launch-prompt.md:59`, "when `issue-summary.md` has t..
    L137 neg=- ..line keeps the accuracy worker's route, except that a `design` route is raised to `brainstorm`, with the worker's reason kept on the line, when the lo..
  PAIR A:115-232 subj=design shared=['design', 'issue', 'line', 'raise', 'route']
    L92 neg=['no', 'not'] ..aise: the launch prompt sends every route that is not `design` to `/sc:brainstorm` (`SK/templates/launch-prompt.md:59`, "when `issue-summary.md` has t..
    L284 neg=- ..| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/..
  PAIR A:116-120 subj=_raise_route shared=['function', 'pure', 'raise', 'route']
    L96 neg=- ..mate_lookup.py`, inside `apply`, as the pure function `_raise_route` (FR-002)...
    L100 neg=['without'] ..Pure function: `_raise_route` takes text and returns text plus the output value, so it is unit-tested without a table, a registry or a run folder, and..
  PAIR A:116-130 subj=_raise_route shared=['apply', 'estimate', 'lookup', 'raise', 'route']
    L96 neg=- ..mate_lookup.py`, inside `apply`, as the pure function `_raise_route` (FR-002)...
    L121 neg=['never', 'not'] ..lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` is not reached; `spec_route` is `null`; all three lines stay byte-equal...
  PAIR A:117-149 subj=Complexity: shared=['apply', 'complexity', 'estimate', 'line', 'refs']
    L98 neg=- ..One writer: `apply` already owns the `Complexity:` line in phases 2 and 3 (`SK/refs/estimate.md:38`)...
    L138 neg=['never'] .. the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/est..
  PAIR A:119-138 subj=PKG/core/WORKER-CONTRACT.md:421 shared=['brief', 'contract', 'coordinator', 'core', 'launch', 'prompt']
    L99 neg=['not'] .. the same rule in `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421` and the coordinator's reading for `brief.build` (`PKG/cli/issu..
    L129 neg=- ..pec-design` or `spec-brainstorm` (`brief.py:174-176`, `PKG/core/WORKER-CONTRACT.md:421`) are the only route guards, and both read the line...
  PAIR A:126-138 subj=PKG/core/WORKER-CONTRACT.md:421 shared=['brainstorm', 'contract', 'core', 'design', 'launch', 'line']
    L114 neg=['never'] ..st for that text (`SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`) read it as brainstorm...
    L129 neg=- ..pec-design` or `spec-brainstorm` (`brief.py:174-176`, `PKG/core/WORKER-CONTRACT.md:421`) are the only route guards, and both read the line...
  PAIR A:128-152 subj=brainstorm shared=['brainstorm', 'docstring', 'holds', 'raised', 'summary']
    L116 neg=- ..A second `apply` on the raised summary finds `brainstorm` and changes nothing, so the "second run gives the same bytes" rule of the docstring (`:241`)..
    L140 neg=['never', 'not'] ..ose route word is ``design``, that line is raised to ``brainstorm`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`..
  PAIR A:128-164 subj=brainstorm shared=['brainstorm', 'docstring', 'raised', 'summary']
    L116 neg=- ..A second `apply` on the raised summary finds `brainstorm` and changes nothing, so the "second run gives the same bytes" rule of the docstring (`:241`)..
    L162 neg=['not'] ..oute and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
  PAIR A:130-158 subj=apply shared=['apply', 'claim', 'estimate', 'route', 'spec']
    L121 neg=['never', 'not'] ..Failure rule f (`SK/refs/claim.md:82`): `apply` takes the early path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` i..
    L156 neg=- ..m "and the `Complexity:` line from the estimate; when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstor..
  PAIR A:130-175 subj=spec_route shared=['apply', 'estimate', 'route', 'spec']
    L121 neg=['never', 'not'] .. calls `_headline`, so `_raise_route` is not reached; `spec_route` is `null`; all three lines stay byte-equal...
    L180 neg=- ..et(result) == RESULT_KEYS` (`:296`, `:1537`) fails if `spec_route` is dropped |..
  PAIR A:130-233 subj=spec_route shared=['apply', 'estimate', 'route', 'spec']
    L121 neg=['never', 'not'] .. calls `_headline`, so `_raise_route` is not reached; `spec_route` is `null`; all three lines stay byte-equal...
    L285 neg=- ..| R-6. The `spec_route` key breaks a consumer that compares the whole apply output | low: the only whole-key comparisons are `RESULT_KEYS` in tests (`..
  PAIR A:130-241 subj=SK/refs/claim.md:82 shared=['claim', 'estimate', 'failure', 'path', 'refs', 'rule']
    L121 neg=['never', 'not'] ..Failure rule f (`SK/refs/claim.md:82`): `apply` takes the early path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` i..
    L293 neg=- ..n `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:130-242 subj=apply shared=['apply', 'claim', 'failure', 'path', 'rule', 'spec']
    L121 neg=['never', 'not'] ..Failure rule f (`SK/refs/claim.md:82`): `apply` takes the early path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` i..
    L293 neg=- ..Enforcing "complex means brainstorm" on every `apply` call, failure path included, would close it but changes rule f and widens this pull request; thi..
  PAIR A:133-149 subj=apply shared=['apply', 'complexity', 'estimate', 'lines']
    L123 neg=- ..wo `- Complexity:` or two `- Effort estimate:` lines: `apply` refuses before any change (`_refusal`, `:1347-1355`); nothing is written...
    L138 neg=['never'] ..not set keeps the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstor..
  PAIR A:138-229 subj=PKG/core/WORKER-CONTRACT.md:421 shared=['brainstorm', 'contract', 'core', 'design', 'launch', 'line']
    L129 neg=- ..pec-design` or `spec-brainstorm` (`brief.py:174-176`, `PKG/core/WORKER-CONTRACT.md:421`) are the only route guards, and both read the line...
    L281 neg=['never'] ..nce of that text (`SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`) | T-01 | revert `_raise_route`; summaries written before the ..
  PAIR A:140-147 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'design', 'refs', 'route']
    L130 neg=['without'] ..(`SK/refs/claim.md:102`), so they already see the new `Complexity:` word; for a feature of medium or complex complexity the route floor forces `/sc:br..
    L136 neg=- ..p script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
  PAIR A:140-148 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'design', 'refs', 'route']
    L130 neg=['without'] ..(`SK/refs/claim.md:102`), so they already see the new `Complexity:` word; for a feature of medium or complex complexity the route floor forces `/sc:br..
    L137 neg=- ..son kept on the line, when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
  PAIR A:140-150 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'design', 'route']
    L130 neg=['without'] ..(`SK/refs/claim.md:102`), so they already see the new `Complexity:` word; for a feature of medium or complex complexity the route floor forces `/sc:br..
    L139 neg=- ..spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)"...
  PAIR A:140-158 subj=Complexity: shared=['brainstorm', 'claim', 'complex', 'complexity', 'design', 'route']
    L130 neg=['without'] ..(`SK/refs/claim.md:102`), so they already see the new `Complexity:` word; for a feature of medium or complex complexity the route floor forces `/sc:br..
    L156 neg=- ..im_wiring.py:111-121` | asserts the Step 4b text "... `Complexity:` line from the estimate; `spec-route:` stays" | assert the new clause of Docs edit ..
  PAIR A:140-238 subj=/sc:brainstorm shared=['brainstorm', 'complex', 'default', 'medium']
    L130 neg=['without'] ..f medium or complex complexity the route floor forces `/sc:brainstorm` then `/sc:design` before any build step (`route_floor.py:198-203`, `:225-243`)...
    L292 neg=- ..ssue that the estimate calls medium still starts with `/sc:brainstorm`...
  PAIR A:145-148 subj=spec-route: shared=['accuracy', 'complexity', 'estimate', 'line', 'refs', 'replace']
    L135 neg=['no'] ..`SK/refs/estimate.md:33`, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the swit..
    L137 neg=- ..`SK/refs/estimate.md:63`, replace "The `spec-route:` line stays as the accuracy worker wrote it." with: "The `spec-route:` line keeps the accuracy wor..
  PAIR A:145-150 subj=spec-route: shared=['complexity', 'line', 'replace', 'route', 'spec', 'stays']
    L135 neg=['no'] ..`SK/refs/estimate.md:33`, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the swit..
    L139 neg=- ..`SK/SKILL.md:104`, replace "(`spec-route:` stays as the worker wrote it)" with "(and raise a `spec-route: design` line to `brainstorm` when the new `C..
  PAIR A:145-158 subj=spec-route: shared=['claim', 'complexity', 'estimate', 'line', 'route', 'spec']
    L135 neg=['no'] ..`SK/refs/estimate.md:33`, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the swit..
    L156 neg=- ..ep 4b text "... `Complexity:` line from the estimate; `spec-route:` stays" | assert the new clause of Docs edit 4, from "and the `Complexity:` line fr..
  PAIR A:145-165 subj=SK/refs/estimate.md:33 shared=['claim', 'estimate', 'refs', 'stays', 'worker', 'wrote']
    L135 neg=['no'] ..`SK/refs/estimate.md:33`, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the swit..
    L163 neg=- ..| `SK/refs/estimate.md:33`, `:40`, `:63`; `SK/refs/claim.md:64`; `SK/SKILL.md:104`; `estimate_lookup.py:247-274` | "stays as the worker wrote it" | th..
  PAIR A:146-147 subj=Complexity: shared=['accuracy', 'brainstorm', 'complex', 'complexity', 'design', 'lookup']
    L135 neg=['never'] ..ccuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same wr..
    L136 neg=- ..p script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
  PAIR A:146-148 subj=Complexity: shared=['accuracy', 'brainstorm', 'complex', 'complexity', 'design', 'line']
    L135 neg=['never'] ..ccuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same wr..
    L137 neg=- ..son kept on the line, when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
  PAIR A:146-150 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'design', 'line', 'route']
    L135 neg=['never'] ..ccuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same wr..
    L139 neg=- ..spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)"...
  PAIR A:146-158 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'design', 'issue', 'line']
    L135 neg=['never'] ..ccuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same wr..
    L156 neg=- ..im_wiring.py:111-121` | asserts the Step 4b text "... `Complexity:` line from the estimate; `spec-route:` stays" | assert the new clause of Docs edit ..
  PAIR A:146-232 subj=design shared=['complex', 'design', 'issue', 'line', 'route', 'worker']
    L135 neg=['never'] ..s `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same write, because every Complex issue goes to brainstorm,..
    L284 neg=- ..| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/..
  PAIR A:147-149 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'design', 'estimate', 'raises']
    L136 neg=- ..p script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
    L138 neg=['never'] .. the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/est..
  PAIR A:147-151 subj=Complexity: shared=['complexity', 'estimate', 'route', 'spec']
    L136 neg=- ..p script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
    L139 neg=['never'] ..The later clause "never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" (about a failure) stays...
  PAIR A:147-152 subj=brainstorm shared=['brainstorm', 'complex', 'complexity', 'design', 'estimate', 'lookup']
    L136 neg=- ..accuracy worker; the lookup script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
    L140 neg=['never', 'not'] ..ose route word is ``design``, that line is raised to ``brainstorm`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`..
  PAIR A:147-160 subj=complex shared=['brainstorm', 'complex', 'design', 'estimate', 'route', 'spec']
    L136 neg=- ..design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
    L158 neg=['not'] ..it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal at `:527-528` | `e..
  PAIR A:147-164 subj=brainstorm shared=['brainstorm', 'design', 'estimate', 'lookup', 'refs', 'route']
    L136 neg=- ..accuracy worker; the lookup script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
    L162 neg=['not'] ..oute and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
  PAIR A:147-167 subj=complex shared=['accuracy', 'brainstorm', 'complex', 'complexity', 'design', 'estimate']
    L136 neg=- ..design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
    L172 neg=['not'] .. `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, parametrized..
  PAIR A:147-168 subj=complex shared=['brainstorm', 'complex', 'route', 'spec']
    L136 neg=- ..design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
    L173 neg=['not'] ..| `test_a_brainstorm_route_is_never_lowered` (summary `complex` plus `- spec-route: brainstorm - x`, word `not-complex`, band 4, phase 3) | the route ..
  PAIR A:147-180 subj=brainstorm shared=['brainstorm', 'design', 'estimate', 'raises', 'refs', 'route']
    L136 neg=- ..accuracy worker; the lookup script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``...
    L185 neg=['no'] ..of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no longer cont..
  PAIR A:148-149 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'design', 'estimate', 'keeps']
    L137 neg=- ..son kept on the line, when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
    L138 neg=['never'] .. the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/est..
  PAIR A:148-151 subj=Complexity: shared=['complexity', 'estimate', 'route', 'spec', 'stays']
    L137 neg=- ..son kept on the line, when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
    L139 neg=['never'] ..The later clause "never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" (about a failure) stays...
  PAIR A:148-152 subj=brainstorm shared=['brainstorm', 'complex', 'complexity', 'design', 'estimate', 'kept']
    L137 neg=- ..er's route, except that a `design` route is raised to `brainstorm`, with the worker's reason kept on the line, when the lookup script sets the `Comple..
    L140 neg=['never', 'not'] ..ose route word is ``design``, that line is raised to ``brainstorm`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`..
  PAIR A:148-160 subj=complex shared=['brainstorm', 'complex', 'design', 'estimate', 'keeps', 'line']
    L137 neg=- ..when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
    L158 neg=['not'] ..it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal at `:527-528` | `e..
  PAIR A:148-164 subj=brainstorm shared=['brainstorm', 'design', 'estimate', 'lookup', 'raised', 'refs']
    L137 neg=- ..er's route, except that a `design` route is raised to `brainstorm`, with the worker's reason kept on the line, when the lookup script sets the `Comple..
    L162 neg=['not'] ..oute and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
  PAIR A:148-167 subj=complex shared=['accuracy', 'brainstorm', 'complex', 'complexity', 'design', 'estimate']
    L137 neg=- ..when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
    L172 neg=['not'] .. `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, parametrized..
  PAIR A:148-168 subj=complex shared=['brainstorm', 'complex', 'line', 'route', 'spec', 'summary']
    L137 neg=- ..when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
    L173 neg=['not'] ..| `test_a_brainstorm_route_is_never_lowered` (summary `complex` plus `- spec-route: brainstorm - x`, word `not-complex`, band 4, phase 3) | the route ..
  PAIR A:148-170 subj=complex shared=['complex', 'line', 'lines', 'route', 'spec']
    L137 neg=- ..when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."..
    L175 neg=['no', 'not'] .._alone_with_a_cause` (two `- spec-route:` lines, word `complex`) | both lines byte-equal; `result["spec_route"]["cause"] == "not exactly one spec-rout..
  PAIR A:148-179 subj=spec-route: shared=['estimate', 'route', 'spec', 'stays']
    L137 neg=- ..`SK/refs/estimate.md:63`, replace "The `spec-route:` line stays as the accuracy worker wrote it." with: "The `spec-route:` line keeps the accuracy wor..
    L184 neg=['not'] ..text test | the needle of Docs edit 4 is in Wave 4; `"`spec-route:` stays" not in wave4` |..
  PAIR A:148-180 subj=brainstorm shared=['brainstorm', 'design', 'estimate', 'refs', 'route', 'spec']
    L137 neg=- ..er's route, except that a `design` route is raised to `brainstorm`, with the worker's reason kept on the line, when the lookup script sets the `Comple..
    L185 neg=['no'] ..of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no longer cont..
  PAIR A:149-150 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'design', 'line', 'replace']
    L138 neg=['never'] .. the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/est..
    L139 neg=- ..spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)"...
  PAIR A:149-158 subj=Complexity: shared=['apply', 'brainstorm', 'claim', 'complex', 'complexity', 'design']
    L138 neg=['never'] .. the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/est..
    L156 neg=- ..im_wiring.py:111-121` | asserts the Step 4b text "... `Complexity:` line from the estimate; `spec-route:` stays" | assert the new clause of Docs edit ..
  PAIR A:149-165 subj=SK/refs/claim.md:64 shared=['claim', 'estimate', 'refs', 'stays', 'worker', 'wrote']
    L138 neg=['never'] ..`SK/refs/claim.md:64`, replace "`spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value." with:..
    L163 neg=- ..| `SK/refs/estimate.md:33`, `:40`, `:63`; `SK/refs/claim.md:64`; `SK/SKILL.md:104`; `estimate_lookup.py:247-274` | "stays as the worker wrote it" | th..
  PAIR A:149-241 subj=complex shared=['claim', 'complex', 'design', 'estimate', 'refs', 'stays']
    L138 neg=['never'] ..ric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/estimate.md`, Summar..
    L293 neg=- ..stency.** When the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:149-242 subj=apply shared=['apply', 'brainstorm', 'claim', 'complex', 'spec']
    L138 neg=['never'] ..not set keeps the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstor..
    L293 neg=- ..Enforcing "complex means brainstorm" on every `apply` call, failure path included, would close it but changes rule f and widens this pull request; thi..
  PAIR A:150-151 subj=Complexity: shared=['complexity', 'route', 'spec', 'stays']
    L139 neg=- ..spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)"...
    L139 neg=['never'] ..The later clause "never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" (about a failure) stays...
  PAIR A:150-152 subj=brainstorm shared=['brainstorm', 'complex', 'complexity', 'design', 'line', 'route']
    L139 neg=- .. it)" with "(and raise a `spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)"...
    L140 neg=['never', 'not'] ..ose route word is ``design``, that line is raised to ``brainstorm`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`..
  PAIR A:150-160 subj=complex shared=['brainstorm', 'complex', 'design', 'line', 'route', 'spec']
    L139 neg=- ..n` line to `brainstorm` when the new `Complexity:` is `complex`)"...
    L158 neg=['not'] ..it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal at `:527-528` | `e..
  PAIR A:150-164 subj=brainstorm shared=['brainstorm', 'design', 'raise', 'route', 'spec', 'worker']
    L139 neg=- .. it)" with "(and raise a `spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)"...
    L162 neg=['not'] ..oute and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
  PAIR A:150-167 subj=complex shared=['brainstorm', 'complex', 'complexity', 'design', 'line', 'route']
    L139 neg=- ..n` line to `brainstorm` when the new `Complexity:` is `complex`)"...
    L172 neg=['not'] .. `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, parametrized..
  PAIR A:150-168 subj=complex shared=['brainstorm', 'complex', 'line', 'route', 'spec']
    L139 neg=- ..n` line to `brainstorm` when the new `Complexity:` is `complex`)"...
    L173 neg=['not'] ..| `test_a_brainstorm_route_is_never_lowered` (summary `complex` plus `- spec-route: brainstorm - x`, word `not-complex`, band 4, phase 3) | the route ..
  PAIR A:150-170 subj=complex shared=['complex', 'line', 'route', 'spec']
    L139 neg=- ..n` line to `brainstorm` when the new `Complexity:` is `complex`)"...
    L175 neg=['no', 'not'] .._alone_with_a_cause` (two `- spec-route:` lines, word `complex`) | both lines byte-equal; `result["spec_route"]["cause"] == "not exactly one spec-rout..
  PAIR A:150-180 subj=brainstorm shared=['brainstorm', 'design', 'raise', 'route', 'skill', 'spec']
    L139 neg=- .. it)" with "(and raise a `spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)"...
    L185 neg=['no'] ..of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no longer cont..
  PAIR A:151-158 subj=Complexity: shared=['claim', 'clause', 'complexity', 'estimate', 'route', 'spec']
    L139 neg=['never'] ..The later clause "never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" (about a failure) stays...
    L156 neg=- ..im_wiring.py:111-121` | asserts the Step 4b text "... `Complexity:` line from the estimate; `spec-route:` stays" | assert the new clause of Docs edit ..
  PAIR A:152-158 subj=brainstorm shared=['brainstorm', 'complex', 'complexity', 'design', 'estimate', 'line']
    L140 neg=['never', 'not'] ..ose route word is ``design``, that line is raised to ``brainstorm`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`..
    L156 neg=- ..omplex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:111` |..
  PAIR A:152-209 subj=SK/scripts/estimate_lookup.py shared=['docstring', 'estimate', 'lookup', 'scripts']
    L140 neg=['never', 'not'] ..`SK/scripts/estimate_lookup.py` docstring, Phases paragraph (`:247-262`), add after "A line the summary does not have is not added.": "In phases 2 and..
    L245 neg=- ..| `SK/scripts/estimate_lookup.py` | FR-002, FR-003, FR-004 (docstring), FR-009, FR-013 |..
  PAIR A:152-232 subj=design shared=['complex', 'design', 'line', 'raised', 'reason', 'route']
    L140 neg=['never', 'not'] ..actly one ``- spec-route:`` line whose route word is ``design``, that line is raised to ``brainstorm`` and the worker's reason is kept on it (output k..
    L284 neg=- ..| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/..
  PAIR A:152-233 subj=spec_route shared=['estimate', 'output', 'route', 'spec']
    L140 neg=['never', 'not'] ..`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`` route is never lowered." Add `spec_route` to the output list at..
    L285 neg=- ..| R-6. The `spec_route` key breaks a consumer that compares the whole apply output | low: the only whole-key comparisons are `RESULT_KEYS` in tests (`..
  PAIR A:152-241 subj=complex shared=['complex', 'design', 'estimate', 'worker']
    L140 neg=['never', 'not'] .. 2 and 3, when this call sets the Complexity line to ``complex`` and the summary holds exactly one ``- spec-route:`` line whose route word is ``design..
    L293 neg=- ..stency.** When the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:156-245 subj=Total: shared=['launch', 'level', 'rule', 'total']
    L148 neg=['no', 'not'] ..that check reads its working-time p50 in place of the `Total:`."..
    L294 neg=- ..e (change the launch level rule to read the breakdown `Total:`, or add a planning figure beside the headline) is a behaviour change that belongs to it..
  PAIR A:158-160 subj=complex shared=['assert', 'brainstorm', 'claim', 'complex', 'design', 'estimate']
    L156 neg=- ..from the estimate; when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:1..
    L158 neg=['not'] ..it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal at `:527-528` | `e..
  PAIR A:158-164 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'estimate', 'issue', 'route']
    L156 neg=- ..omplex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:111` |..
    L162 neg=['not'] ..oute and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
  PAIR A:158-167 subj=complex shared=['apply', 'brainstorm', 'complex', 'complexity', 'design', 'estimate']
    L156 neg=- ..from the estimate; when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:1..
    L172 neg=['not'] .. `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, parametrized..
  PAIR A:158-168 subj=complex shared=['brainstorm', 'complex', 'line', 'route', 'spec', 'test']
    L156 neg=- ..from the estimate; when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:1..
    L173 neg=['not'] ..| `test_a_brainstorm_route_is_never_lowered` (summary `complex` plus `- spec-route: brainstorm - x`, word `not-complex`, band 4, phase 3) | the route ..
  PAIR A:158-170 subj=complex shared=['complex', 'line', 'route', 'spec', 'test']
    L156 neg=- ..from the estimate; when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:1..
    L175 neg=['no', 'not'] .._alone_with_a_cause` (two `- spec-route:` lines, word `complex`) | both lines byte-equal; `result["spec_route"]["cause"] == "not exactly one spec-rout..
  PAIR A:158-179 subj=tests/skills/test_issue_estimate_claim_wiring.py:111 shared=['claim', 'docs', 'edit', 'estimate', 'issue', 'route']
    L156 neg=- ..| `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | asserts the Step 4b text "... `Complexity:` line from the estimate; `spec-route:` stays..
    L184 neg=['not'] ..| T-13 C | `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | the Step 4b text test | the needle of Docs edit 4 is in Wave 4; `"`spec-route:..
  PAIR A:158-180 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'estimate', 'issue', 'raises']
    L156 neg=- ..omplex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:111` |..
    L185 neg=['no'] ..of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no longer cont..
  PAIR A:160-175 subj=:296 shared=['estimate', 'issue', 'result', 'route', 'skills', 'spec']
    L158 neg=['not'] ..route: design<SEP>it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal ..
    L180 neg=- ..8-62` | `RESULT_KEYS` | `set(result) == RESULT_KEYS` (`:296`, `:1537`) fails if `spec_route` is dropped |..
  PAIR A:160-177 subj=expected shared=['changed', 'claim', 'estimate', 'expected', 'issue', 'line']
    L158 neg=['not'] ..lines change; `spec-route` byte-equal at `:527-528` | `expected` also replaces the route line with the raised line; the loop at `:527` keeps only `Typ..
    L182 neg=- ..ter_agent_output_lookup_and_apply` | `outside_after == expected`, where `expected` now also swaps the route line for the raised line; `result["spec_ro..
  PAIR A:160-241 subj=complex shared=['claim', 'complex', 'design', 'estimate', 'plus']
    L158 neg=['not'] ..it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal at `:527-528` | `e..
    L293 neg=- ..stency.** When the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:164-181 subj=refs/claim.md:61 shared=['assertions', 'brief', 'claim', 'five', 'issue', 'pipeline']
    L162 neg=['not'] ..ainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |..
    L186 neg=- ..fail if the worker's own rule text in the template or `refs/claim.md:61` is lost |..
  PAIR A:164-232 subj=design shared=['claim', 'design', 'issue', 'raise', 'raised', 'refs']
    L162 neg=['not'] ..writes the route and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not c..
    L284 neg=- ..| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/..
  PAIR A:164-241 subj=design shared=['claim', 'design', 'estimate', 'refs', 'worker']
    L162 neg=['not'] ..writes the route and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not c..
    L293 neg=- ..the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:166-167 subj=SUMMARY shared=['apply', 'estimate', 'issue', 'line', 'skills', 'summary']
    L166 neg=- ..already in the file (`_write_env`, `_apply`, `_line`, `SUMMARY`, `OWNERS` in `tests/skills/test_issue_estimate_apply.py`; `_claim`, `_step_d` in `test..
    L172 neg=['not'] ..keeps_the_reason` (phase 3 and phase 2, parametrized; `SUMMARY` has `medium` and `- spec-route: design - a reason`; classify word `complex`) | `_line(..
  PAIR A:166-180 subj=tests/skills/test_issue_estimate_claim_wiring.py shared=['claim', 'estimate', 'file', 'issue', 'skills', 'step']
    L166 neg=- ..test_issue_estimate_apply.py`; `_claim`, `_step_d` in `tests/skills/test_issue_estimate_claim_wiring.py`)...
    L185 neg=['no'] ..| T-14 N | `tests/skills/test_issue_estimate_claim_wiring.py` | `test_the_ownership_table_names_the_raise` | the `- spec-route:` row of `SK/refs/estim..
  PAIR A:167-195 subj=tests/skills/test_issue_estimate_apply.py shared=['apply', 'estimate', 'issue', 'skills', 'test', 'tests']
    L172 neg=['not'] ..| T-01 N | `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, pa..
    L220 neg=- ..| T-29 N | `tests/skills/test_issue_estimate_apply.py` (static checks section, after `:1713`) | `test_docstring_names_both_headline_fallbacks` | `el._..
  PAIR A:167-216 subj=tests/skills/test_issue_estimate_apply.py shared=['apply', 'estimate', 'issue', 'skills', 'test', 'tests']
    L172 neg=['not'] ..| T-01 N | `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, pa..
    L257 neg=- ..| `tests/skills/test_issue_estimate_apply.py` | T-01 to T-10, T-21 to T-25, T-29 |..
  PAIR A:167-241 subj=complex shared=['complex', 'design', 'estimate', 'worker']
    L172 neg=['not'] .. `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, parametrized..
    L293 neg=- ..stency.** When the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:180-217 subj=tests/skills/test_issue_estimate_claim_wiring.py shared=['claim', 'estimate', 'issue', 'skills', 'test', 'tests']
    L185 neg=['no'] ..| T-14 N | `tests/skills/test_issue_estimate_claim_wiring.py` | `test_the_ownership_table_names_the_raise` | the `- spec-route:` row of `SK/refs/estim..
    L258 neg=- ..| `tests/skills/test_issue_estimate_claim_wiring.py` | T-11 to T-14 |..
  PAIR A:180-232 subj=design shared=['claim', 'design', 'issue', 'raise', 'refs', 'route']
    L185 neg=['no'] ..route:` row of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no..
    L284 neg=- ..| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/..
  PAIR A:180-241 subj=design shared=['claim', 'design', 'estimate', 'refs', 'stays', 'worker']
    L185 neg=['no'] ..route:` row of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no..
    L293 neg=- ..the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`)...
  PAIR A:184-220 subj=tests/estimate/test_estimate_table.py shared=['estimate', 'table', 'test', 'tests']
    L194 neg=['no'] ..| T-18 N | `tests/estimate/test_estimate_table.py` | `test_no_header_holds_an_owner_value_of_the_constants_block` (built table and `SHIPPED`) | for ev..
    L261 neg=- ..| `tests/estimate/test_estimate_table.py` | T-16 to T-19 |..
  PAIR A:187-231 subj=idle_thresholds_s shared=['dropped', 'estimate', 'header', 'idle', 'keys', 'lookup']
    L197 neg=['never'] .. fixture | uses the new `policies` shape (`gap_rule`, `idle_thresholds_s`, `stored_quantiles`); all lookup tests must still pass, which proves the loo..
    L283 neg=- ..` (`estimate_lookup.py:930-943`, `:1414`), which read `idle_thresholds_s` only; the design spec under `.dev/brainstorms/20261128-211731-claim-estimate..
  PAIR A:193-196 subj=tests/estimate/test_rebuild.py shared=['contains', 'estimate', 'names', 'rebuild', 'test', 'tests']
    L213 neg=['no'] ..| T-27 N | `tests/estimate/test_rebuild.py` | `test_the_refusal_names_no_non_public_key` (a world where only `manifest-local.json` differs) | the mess..
    L221 neg=- ..| T-30 N | `tests/estimate/test_rebuild.py` | `test_module_docstring_names_the_rescan` | `rebuild.__doc__` contains `--rescan-transcripts` (FR-015) |..
  PAIR A:193-221 subj=tests/estimate/test_rebuild.py shared=['estimate', 'rebuild', 'test', 'tests']
    L213 neg=['no'] ..| T-27 N | `tests/estimate/test_rebuild.py` | `test_the_refusal_names_no_non_public_key` (a world where only `manifest-local.json` differs) | the mess..
    L262 neg=- ..| `tests/estimate/test_rebuild.py` | T-26, T-27 (if FR-012 is kept), T-30 |..
-- variant B: scorable claims 214, flagged pairs 155, genuine contradictions 0, IC 1.000
  PAIR B:5-19 subj=templates/issue-summary.md:10 shared=['claim', 'issue', 'refs', 'summary', 'templates']
    L14 neg=['no'] ..n `spec-route:` rule (`<skill>/refs/claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`, to `<pkg>/cli/issue_pipelin..
    L27 neg=- ..Rationale: `templates/issue-summary.md:10` and `refs/claim.md:61` already say "always for Complex"; the only defect is that the line goes stale when `..
  PAIR B:5-31 subj=templates/launch-prompt.md:59 shared=['brief', 'launch', 'prompt', 'route', 'templates']
    L14 neg=['no'] ..claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`, to `<pkg>/cli/issue_pipeline/brief.py` or to `<pkg>/cli/issue_p..
    L33 neg=- ..very reader unchanged, because `brief.py:173-176` and `templates/launch-prompt.md:59` read the route word only...
  PAIR B:5-76 subj=templates/launch-prompt.md:59 shared=['brief', 'claim', 'launch', 'prompt', 'refs', 'rule']
    L14 neg=['no'] ..claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`, to `<pkg>/cli/issue_pipeline/brief.py` or to `<pkg>/cli/issue_p..
    L61 neg=- ..-point shape; moving the rule into the three readers (`templates/launch-prompt.md:59`, `brief.py:173-176`, the Wave 5 step 2 text at `refs/claim.md:10..
  PAIR B:5-88 subj=templates/issue-summary.md:10 shared=['issue', 'route', 'spec', 'summary', 'templates']
    L14 neg=['no'] ..n `spec-route:` rule (`<skill>/refs/claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`, to `<pkg>/cli/issue_pipelin..
    L84 neg=- ..line keeps the template's `<route> — <reason>` shape (`templates/issue-summary.md:10`), so every reader that takes the first word after `spec-route:` ..
  PAIR B:5-97 subj=templates/launch-prompt.md:59 shared=['brief', 'launch', 'prompt', 'route', 'spec', 'templates']
    L14 neg=['no'] ..claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`, to `<pkg>/cli/issue_pipeline/brief.py` or to `<pkg>/cli/issue_p..
    L96 neg=- ..ame line through the spec block of the launch prompt (`templates/launch-prompt.md:59`); at level `none` the coordinator passes the route word to `brie..
  PAIR B:5-104 subj=spec-route: shared=['route', 'spec', 'summary', 'worker']
    L14 neg=['no'] ..No change to the worker's own `spec-route:` rule (`<skill>/refs/claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`,..
    L104 neg=- ..`:63`, the sentence "The `spec-route:` line stays as the accuracy worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`..
  PAIR B:5-109 subj=spec-route: shared=['route', 'skill', 'spec', 'worker']
    L14 neg=['no'] ..No change to the worker's own `spec-route:` rule (`<skill>/refs/claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`,..
    L110 neg=- ..`SKILL.md:104`: "(`spec-route:` stays as the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)"...
  PAIR B:5-112 subj=spec-route: shared=['claim', 'issue', 'route', 'spec']
    L14 neg=['no'] ..No change to the worker's own `spec-route:` rule (`<skill>/refs/claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`,..
    L118 neg=- .. | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"..
  PAIR B:5-200 subj=templates/launch-prompt.md:59 shared=['brief', 'launch', 'prompt', 'route', 'spec', 'templates']
    L14 neg=['no'] ..claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`, to `<pkg>/cli/issue_pipeline/brief.py` or to `<pkg>/cli/issue_p..
    L226 neg=- ..spec-route:` (`brief.py:173-176` via the coordinator, `templates/launch-prompt.md:59`); the new line starts with `brainstorm`, so none changes...
  PAIR B:9-185 subj=refs/estimate.md shared=['estimate', 'prose', 'refs', 'table']
    L18 neg=- ..8` only because FR-003 and FR-009 change the prose of `refs/estimate.md` (see FR-007)...
    L222 neg=['no', 'without'] ..Any prose edit to `refs/estimate.md` without the FR-007 rebuild makes `check_table` refuse the shipped table (`estimate_lookup.py:973-976`), and every..
  PAIR B:9-203 subj=refs/estimate.md shared=['change', 'estimate', 'refs', 'table']
    L18 neg=- ..8` only because FR-003 and FR-009 change the prose of `refs/estimate.md` (see FR-007)...
    L228 neg=['no'] ..The table file and `refs/estimate.md` revert together, so their hashes stay paired; no data migration, no stored state, no shadow record format change..
  PAIR B:17-27 subj=Complexity: shared=['complexity', 'estimate', 'route', 'spec', 'true']
    L27 neg=- ..ne` (`estimate_lookup.py:1470-1501`): right after the `Complexity:` line is written (`:1493-1495`), when `word_done` is true and `new_word == "complex..
    L31 neg=['not'] ..fs/claim.md:82` (failure rule f: a failed job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone") and `refs/claim.md:86` ("the `spec-r..
  PAIR B:17-98 subj=Complexity: shared=['already', 'brainstorm', 'complex', 'complexity', 'line', 'route']
    L27 neg=- ..ne` (`estimate_lookup.py:1470-1501`): right after the `Complexity:` line is written (`:1493-1495`), when `word_done` is true and `new_word == "complex..
    L97 neg=['no'] ..um or complex (`route_floor.py:198-203`), reading the `Complexity:` line that `apply` wrote...
  PAIR B:17-102 subj=Complexity: shared=['already', 'brainstorm', 'complex', 'complexity', 'line', 'lookup']
    L27 neg=- ..ne` (`estimate_lookup.py:1470-1501`): right after the `Complexity:` line is written (`:1493-1495`), when `word_done` is true and `new_word == "complex..
    L102 neg=['never'] ..ne depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already ..
  PAIR B:17-108 subj=brainstorm shared=['already', 'brainstorm', 'complex', 'complexity', 'estimate', 'line']
    L27 neg=- ..= "complex"`, rewrite the one `- spec-route:` line to `brainstorm` unless its first word is already `brainstorm`...
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
  PAIR B:17-110 subj=brainstorm shared=['brainstorm', 'complex', 'estimate', 'lookup']
    L27 neg=- ..= "complex"`, rewrite the one `- spec-route:` line to `brainstorm` unless its first word is already `brainstorm`...
    L111 neg=['never', 'no'] ..t changes it is the claim's lookup script, which sets `brainstorm` when the estimate makes the issue complex and never sets `design`; no issue text re..
  PAIR B:17-111 subj=brainstorm shared=['already', 'brainstorm', 'complex', 'complexity', 'estimate', 'line']
    L27 neg=- ..= "complex"`, rewrite the one `- spec-route:` line to `brainstorm` unless its first word is already `brainstorm`...
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
  PAIR B:17-127 subj=Complexity: shared=['complexity', 'line', 'route', 'spec']
    L27 neg=- ..ne` (`estimate_lookup.py:1470-1501`): right after the `Complexity:` line is written (`:1493-1495`), when `word_done` is true and `new_word == "complex..
    L135 neg=['no'] .. `ok`), one with two (asserts both are byte-equal and `Complexity:` is still rewritten)...
  PAIR B:17-132 subj=brainstorm shared=['brainstorm', 'complex', 'complexity', 'estimate', 'lookup', 'skill']
    L27 neg=- ..= "complex"`, rewrite the one `- spec-route:` line to `brainstorm` unless its first word is already `brainstorm`...
    L142 neg=['no'] ..rker wrote it.", and contains "the lookup script sets `brainstorm` when it writes `Complexity: complex`"...
  PAIR B:17-213 subj=Complexity: shared=['complexity', 'estimate', 'lookup', 'route', 'spec']
    L27 neg=- ..ne` (`estimate_lookup.py:1470-1501`): right after the `Complexity:` line is written (`:1493-1495`), when `word_done` is true and `new_word == "complex..
    L237 neg=['not'] ..nes is left alone (T-05) rather than refused like two `Complexity:` lines (`estimate_lookup.py:1347-1355`)...
  PAIR B:19-27 subj=Complexity: shared=['claim', 'complexity', 'estimate', 'refs']
    L27 neg=- ..ect is that the line goes stale when `apply` rewrites `Complexity:` (`estimate_lookup.py:1494`)...
    L31 neg=['not'] ..fs/claim.md:82` (failure rule f: a failed job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone") and `refs/claim.md:86` ("the `spec-r..
  PAIR B:19-30 subj=refs/claim.md:61 shared=['claim', 'issue', 'rationale', 'refs', 'summary', 'templates']
    L27 neg=- ..Rationale: `templates/issue-summary.md:10` and `refs/claim.md:61` already say "always for Complex"; the only defect is that the line goes stale when `..
    L33 neg=['not'] ..nale: `design` needs "a stated acceptance criterion" (`refs/claim.md:61`), a judgment the script does not make; `brainstorm` hands off to `/sc:design`..
  PAIR B:19-89 subj=apply shared=['apply', 'claim', 'estimate', 'issue', 'line']
    L27 neg=- ..ex"; the only defect is that the line goes stale when `apply` rewrites `Complexity:` (`estimate_lookup.py:1494`)...
    L84 neg=['never'] ..A second `apply` run sees `brainstorm` and leaves the line, so the existing idempotence test (`tests/skills/test_issue_estimate_claim_wiring.py:551-56..
  PAIR B:19-98 subj=Complexity: shared=['already', 'apply', 'complex', 'complexity', 'line', 'summary']
    L27 neg=- ..ect is that the line goes stale when `apply` rewrites `Complexity:` (`estimate_lookup.py:1494`)...
    L97 neg=['no'] ..um or complex (`route_floor.py:198-203`), reading the `Complexity:` line that `apply` wrote...
  PAIR B:19-102 subj=Complexity: shared=['already', 'complex', 'complexity', 'line', 'lookup']
    L27 neg=- ..ect is that the line goes stale when `apply` rewrites `Complexity:` (`estimate_lookup.py:1494`)...
    L102 neg=['never'] ..ne depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already ..
  PAIR B:19-213 subj=Complexity: shared=['complexity', 'estimate', 'lookup', 'summary']
    L27 neg=- ..ect is that the line goes stale when `apply` rewrites `Complexity:` (`estimate_lookup.py:1494`)...
    L237 neg=['not'] ..nes is left alone (T-05) rather than refused like two `Complexity:` lines (`estimate_lookup.py:1347-1355`)...
  PAIR B:22-75 subj=spec-route: shared=['accuracy', 'complexity', 'line', 'route', 'spec', 'worker']
    L29 neg=['no'] ..s that become false: the last sentence of `:33` ("The `spec-route:` line depends on complexity, but no step of the claim derives it again after the sw..
    L61 neg=- ..ty:`) is rewritten by `apply` while the derived line (`spec-route:`) is written once, earlier, by the accuracy worker...
  PAIR B:22-103 subj=:40 shared=['accuracy', 'complexity', 'route', 'spec', 'worker']
    L29 neg=['no'] ..ase 2 and Phase 3 cells of the `- spec-route:` row at `:40`, and the sentence "The `spec-route:` line stays as the accuracy worker wrote it." in `:63`..
    L103 neg=- ..`:40`, the row becomes: `` | `- spec-route:` | accuracy worker | accuracy worker; the lookup script sets `brainstorm` when it writes `Complexity: comp..
  PAIR B:22-104 subj=:63 shared=['accuracy', 'complexity', 'line', 'route', 'sentence', 'spec']
    L29 neg=['no'] ..ute:` line stays as the accuracy worker wrote it." in `:63`...
    L104 neg=- ..`:63`, the sentence "The `spec-route:` line stays as the accuracy worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`..
  PAIR B:22-109 subj=spec-route: shared=['route', 'skill', 'spec', 'stays', 'worker', 'wrote']
    L29 neg=['no'] ..s that become false: the last sentence of `:33` ("The `spec-route:` line depends on complexity, but no step of the claim derives it again after the sw..
    L110 neg=- ..`SKILL.md:104`: "(`spec-route:` stays as the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)"...
  PAIR B:22-112 subj=spec-route: shared=['claim', 'complexity', 'estimate', 'line', 'route', 'spec']
    L29 neg=['no'] ..s that become false: the last sentence of `:33` ("The `spec-route:` line depends on complexity, but no step of the claim derives it again after the sw..
    L118 neg=- .. | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"..
  PAIR B:22-117 subj=:40 shared=['claim', 'estimate', 'refs', 'skill']
    L29 neg=['no'] ..ase 2 and Phase 3 cells of the `- spec-route:` row at `:40`, and the sentence "The `spec-route:` line stays as the accuracy worker wrote it." in `:63`..
    L123 neg=- ..| `refs/estimate.md:33`, `:40`, `:63`; `refs/claim.md:64`; `SKILL.md:104`; `docs/designs/issue-watcher-status-pipelines.md:77`; `estimate_lookup.py:24..
  PAIR B:26-104 subj=spec-route: shared=['route', 'sentence', 'spec', 'stays', 'worker', 'wrote']
    L31 neg=['no'] ..Replace "`spec-route:` stays as the worker wrote it" in `<skill>/refs/claim.md:64` (Step 4b) and "(`spec-route:` stays as the worker wrote it)" in `<s..
    L104 neg=- ..`:63`, the sentence "The `spec-route:` line stays as the accuracy worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`..
  PAIR B:26-109 subj=spec-route: shared=['route', 'skill', 'spec', 'stays', 'worker', 'wrote']
    L31 neg=['no'] ..Replace "`spec-route:` stays as the worker wrote it" in `<skill>/refs/claim.md:64` (Step 4b) and "(`spec-route:` stays as the worker wrote it)" in `<s..
    L110 neg=- ..`SKILL.md:104`: "(`spec-route:` stays as the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)"...
  PAIR B:26-112 subj=spec-route: shared=['claim', 'estimate', 'issue', 'route', 'spec', 'stays']
    L31 neg=['no'] ..Replace "`spec-route:` stays as the worker wrote it" in `<skill>/refs/claim.md:64` (Step 4b) and "(`spec-route:` stays as the worker wrote it)" in `<s..
    L118 neg=- .. | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"..
  PAIR B:26-117 subj=docs/designs/issue-watcher-status-pipelines.md:77 shared=['claim', 'designs', 'docs', 'estimate', 'issue', 'lookup']
    L31 neg=['no'] ..<skill>/SKILL.md:104`; replace "No code judges it" in `docs/designs/issue-watcher-status-pipelines.md:77`; add one sentence about the route to the Pha..
    L123 neg=- ..3`, `:40`, `:63`; `refs/claim.md:64`; `SKILL.md:104`; `docs/designs/issue-watcher-status-pipelines.md:77`; `estimate_lookup.py:247-262` | state the ol..
  PAIR B:27-75 subj=Complexity: shared=['complexity', 'route', 'spec', 'worker']
    L31 neg=['not'] ..fs/claim.md:82` (failure rule f: a failed job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone") and `refs/claim.md:86` ("the `spec-r..
    L61 neg=- ..one writer: the stale line exists because the source (`Complexity:`) is rewritten by `apply` while the derived line (`spec-route:`) is written once, e..
  PAIR B:27-83 subj=refs/claim.md:82 shared=['claim', 'estimate', 'failed', 'failure', 'refs', 'rule']
    L31 neg=['not'] ..`refs/claim.md:82` (failure rule f: a failed job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone") and `refs/claim.md:86` ("the `spe..
    L72 neg=- ..fore `_headline`) | any | byte-equal (failure rule f, `refs/claim.md:82`, stays true) |..
  PAIR B:27-104 subj=Complexity: shared=['complexity', 'route', 'spec', 'worker']
    L31 neg=['not'] ..fs/claim.md:82` (failure rule f: a failed job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone") and `refs/claim.md:86` ("the `spec-r..
    L104 neg=- .. worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`, it sets the `spec-route:` line to `brainstorm` as described und..
  PAIR B:27-112 subj=Complexity: shared=['claim', 'complexity', 'estimate', 'route', 'spec']
    L31 neg=['not'] ..fs/claim.md:82` (failure rule f: a failed job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone") and `refs/claim.md:86` ("the `spec-r..
    L118 neg=- ..ssue_estimate_claim_wiring.py:111-121` | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text..
  PAIR B:27-113 subj=spec-route shared=['change', 'claim', 'estimate', 'route', 'spec', 'worker']
    L31 neg=['not'] ..led job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone") and `refs/claim.md:86` ("the `spec-route` rule ... do not change", meaning..
    L119 neg=- ..outside the block only the two headline lines change; `spec-route` equal before and after | `expected` also replaces the `spec-route` line (fixture `:..
  PAIR B:29-104 subj=spec-route: shared=['complex', 'line', 'route', 'script', 'spec']
    L33 neg=['never', 'not'] .. not-complex result (`simple` or `medium`) leaves the `spec-route:` line byte-equal, whatever it says...
    L104 neg=- ..`:63`, the sentence "The `spec-route:` line stays as the accuracy worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`..
  PAIR B:29-112 subj=spec-route: shared=['line', 'raises', 'route', 'says', 'spec']
    L33 neg=['never', 'not'] .. not-complex result (`simple` or `medium`) leaves the `spec-route:` line byte-equal, whatever it says...
    L118 neg=- .. | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"..
  PAIR B:30-88 subj=templates/issue-summary.md:10 shared=['brainstorm', 'issue', 'summary', 'templates']
    L33 neg=['not'] ..oes not make; `brainstorm` hands off to `/sc:design` (`templates/issue-summary.md:10`), so it is the safe superset of `design`, and a wrong `brainstor..
    L84 neg=- ..line keeps the template's `<route> — <reason>` shape (`templates/issue-summary.md:10`), so every reader that takes the first word after `spec-route:` ..
  PAIR B:30-112 subj=brainstorm shared=['brainstorm', 'claim', 'issue', 'step']
    L33 neg=['not'] ..s/claim.md:61`), a judgment the script does not make; `brainstorm` hands off to `/sc:design` (`templates/issue-summary.md:10`), so it is the safe supe..
    L118 neg=- .. becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"; comment says apply raises the route |..
  PAIR B:30-113 subj=brainstorm shared=['acceptance', 'brainstorm', 'claim', 'criterion', 'design', 'issue']
    L33 neg=['not'] ..s/claim.md:61`), a judgment the script does not make; `brainstorm` hands off to `/sc:design` (`templates/issue-summary.md:10`), so it is the safe supe..
    L119 neg=- ..gn — it states an acceptance criterion`) with the new `brainstorm` line; the loop at `:527` checks `Type` only; add an assertion that the new line end..
  PAIR B:30-130 subj=brainstorm shared=['acceptance', 'brainstorm', 'criterion', 'design']
    L33 neg=['not'] ..s/claim.md:61`), a judgment the script does not make; `brainstorm` hands off to `/sc:design` (`templates/issue-summary.md:10`), so it is the safe supe..
    L141 neg=- ..o replaces `_line(before, "spec-route")` with the new `brainstorm` line built from the fixture value `design — it states an acceptance criterion`; the..
  PAIR B:30-197 subj=design shared=['brainstorm', 'claim', 'costs', 'design', 'extra', 'step']
    L33 neg=['not'] ..Rationale: `design` needs "a stated acceptance criterion" (`refs/claim.md:61`), a judgment the script does not make; `brainstorm` hands off to `/sc:de..
    L225 neg=- ..ends to brainstorm every claim where the worker wrote `design` and the estimate says `complex`; each costs one extra `/sc:brainstorm` step...
  PAIR B:30-198 subj=refs/claim.md:61 shared=['claim', 'refs', 'requires', 'rule']
    L33 neg=['not'] ..nale: `design` needs "a stated acceptance criterion" (`refs/claim.md:61`), a judgment the script does not make; `brainstorm` hands off to `/sc:design`..
    L225 neg=- .. is the behaviour the existing rule already requires (`refs/claim.md:61`)...
  PAIR B:37-190 subj=estimate_lookup.py:1414 shared=['block', 'claims', 'estimate', 'lookup', 'reads']
    L35 neg=- ..lues the owner sets; the lookup reads the same block (`estimate_lookup.py:1414`, `owner_values`), so after this change the header states the values cl..
    L223 neg=['not'] ..affected either way: the lookup reads only the block (`estimate_lookup.py:1414`)...
  PAIR B:40-56 subj=refs/estimate.md shared=['change', 'definitions', 'estimate', 'refs']
    L37 neg=- ..Because FR-003 and FR-009 change the prose of `refs/estimate.md`, its definitions hash changes, and `check_table` refuses the shipped table with `defi..
    L43 neg=['no', 'not'] ..change to `rebuild.py` behaviour and nothing added to `refs/estimate.md` (a repository-specific dataset event does not belong in an installed definiti..
  PAIR B:40-107 subj=Total: shared=['breakdown', 'claim', 'refs', 'total']
    L37 neg=- ..3-976`): every claim would fall back to the breakdown `Total:`...
    L105 neg=['never'] ..simple versus medium band is applied to the breakdown `Total:`, never to the headline."..
  PAIR B:40-143 subj=refs/estimate.md shared=['changes', 'estimate', 'prose', 'refs']
    L37 neg=- ..Because FR-003 and FR-009 change the prose of `refs/estimate.md`, its definitions hash changes, and `check_table` refuses the shipped table with `defi..
    L156 neg=['without'] ..Both fail if `refs/estimate.md` prose changes without the rebuild...
  PAIR B:40-185 subj=estimate_lookup.py:973 shared=['back', 'changed', 'check', 'claim', 'definitions', 'estimate']
    L37 neg=- ..le with `definitions changed since table 2026-11-30` (`estimate_lookup.py:973-976`): every claim would fall back to the breakdown `Total:`...
    L222 neg=['no', 'without'] ..rebuild makes `check_table` refuse the shipped table (`estimate_lookup.py:973-976`), and every claim silently falls back to the worker's `Total:` with..
  PAIR B:40-203 subj=refs/estimate.md shared=['change', 'estimate', 'refs', 'table']
    L37 neg=- ..Because FR-003 and FR-009 change the prose of `refs/estimate.md`, its definitions hash changes, and `check_table` refuses the shipped table with `defi..
    L228 neg=['no'] ..The table file and `refs/estimate.md` revert together, so their hashes stay paired; no data migration, no stored state, no shadow record format change..
  PAIR B:41-56 subj=refs/estimate.md shared=['dataset', 'estimate', 'refs', 'repository']
    L37 neg=- ..skill>/data/estimate-table.json`, after every edit to `refs/estimate.md` is final, with `uv run <cli> estimate build-table --snapshot .dev/estimation/..
    L43 neg=['no', 'not'] ..change to `rebuild.py` behaviour and nothing added to `refs/estimate.md` (a repository-specific dataset event does not belong in an installed definiti..
  PAIR B:41-169 subj=<skill>/data/estimate-table.json shared=['data', 'estimate', 'json', 'skill', 'table']
    L37 neg=- ..The same commit therefore regenerates `<skill>/data/estimate-table.json`, after every edit to `refs/estimate.md` is final, with `uv run <cli> estimate..
    L197 neg=['never'] ..`<skill>/data/estimate-table.json`: regenerated by the command of FR-007, never edited by hand...
  PAIR B:41-185 subj=refs/estimate.md shared=['edit', 'estimate', 'every', 'refs', 'table']
    L37 neg=- ..skill>/data/estimate-table.json`, after every edit to `refs/estimate.md` is final, with `uv run <cli> estimate build-table --snapshot .dev/estimation/..
    L222 neg=['no', 'without'] ..Any prose edit to `refs/estimate.md` without the FR-007 rebuild makes `check_table` refuse the shipped table (`estimate_lookup.py:973-976`), and every..
  PAIR B:41-203 subj=refs/estimate.md shared=['data', 'estimate', 'refs', 'table']
    L37 neg=- ..skill>/data/estimate-table.json`, after every edit to `refs/estimate.md` is final, with `uv run <cli> estimate build-table --snapshot .dev/estimation/..
    L228 neg=['no'] ..The table file and `refs/estimate.md` revert together, so their hashes stay paired; no data migration, no stored state, no shadow record format change..
  PAIR B:47-107 subj=Total: shared=['breakdown', 'headline', 'refs', 'total']
    L39 neg=- ..hase 2 and fallback headline must equal the breakdown `Total:` exactly (`refs/estimate.md:39`, `:59`)...
    L105 neg=['never'] ..simple versus medium band is applied to the breakdown `Total:`, never to the headline."..
  PAIR B:53-193 subj=refs/claim.md:107 shared=['claim', 'hours', 'launch', 'level', 'refs', 'rule']
    L41 neg=['not'] ..estimate.md:44`) and parsed by the launch level rule (`refs/claim.md:107`) and by tests (`test_issue_estimate_apply.py:1237-1239`)...
    L224 neg=- ..simple or medium feature under the launch level rule (`refs/claim.md:107`)...
  PAIR B:53-210 subj=refs/estimate.md:44 shared=['estimate', 'fixed', 'headline', 'refs']
    L41 neg=['not'] ..ts form `- Effort estimate: <number> hours` is fixed (`refs/estimate.md:44`) and parsed by the launch level rule (`refs/claim.md:107`) and by tests (`..
    L235 neg=- ..lling the headline itself is declined (fixed grammar, `refs/estimate.md:44`)...
  PAIR B:56-186 subj=refs/estimate.md shared=['definitions', 'estimate', 'rebuild', 'refs']
    L43 neg=['no', 'not'] ..change to `rebuild.py` behaviour and nothing added to `refs/estimate.md` (a repository-specific dataset event does not belong in an installed definiti..
    L222 neg=- ..ation: the rebuild runs last, after the final edit to `refs/estimate.md`; `test_shipped_table_hashes_match_the_shipped_definitions` (`test_issue_estim..
  PAIR B:57-173 subj=.dev/estimation/evidence/dataset-rebuild-20261203.md shared=['dataset', 'decision', 'estimation', 'evidence', 'rebuild', 'section']
    L43 neg=['never'] ..Append one section `## Decision` to `.dev/estimation/evidence/dataset-rebuild-20261203.md` stating: the cause cannot be established, because the earli..
    L204 neg=- ..`.dev/estimation/evidence/dataset-rebuild-20261203.md`: `:47` path (FR-015) and a new `## Decision` section (FR-010)...
  PAIR B:62-151 subj=tests/skills/test_issue_estimate_record.py shared=['class', 'estimate', 'issue', 'overhead', 'record', 'skills']
    L47 neg=['not'] ..Add one test to `tests/skills/test_issue_estimate_record.py` that asserts `record["overhead"] is None` (and `result["overhead"] is None`) for a phase ..
    L168 neg=- ..New, `tests/skills/test_issue_estimate_record.py`: `test_the_record_has_no_overhead_when_no_class_figure_is_used`, two cases...
  PAIR B:62-178 subj=tests/skills/test_issue_estimate_record.py shared=['estimate', 'issue', 'record', 'skills', 'test', 'tests']
    L47 neg=['not'] ..Add one test to `tests/skills/test_issue_estimate_record.py` that asserts `record["overhead"] is None` (and `result["overhead"] is None`) for a phase ..
    L212 neg=- ..`tests/skills/test_issue_estimate_record.py`..
  PAIR B:75-98 subj=Complexity: shared=['apply', 'complexity', 'line', 'route']
    L61 neg=- ..one writer: the stale line exists because the source (`Complexity:`) is rewritten by `apply` while the derived line (`spec-route:`) is written once, e..
    L97 neg=['no'] ..um or complex (`route_floor.py:198-203`), reading the `Complexity:` line that `apply` wrote...
  PAIR B:75-102 subj=Complexity: shared=['complexity', 'line', 'route', 'spec', 'worker']
    L61 neg=- ..one writer: the stale line exists because the source (`Complexity:`) is rewritten by `apply` while the derived line (`spec-route:`) is written once, e..
    L102 neg=['never'] ..ne depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already ..
  PAIR B:75-108 subj=spec-route: shared=['complexity', 'line', 'route', 'spec', 'worker']
    L61 neg=- ..ty:`) is rewritten by `apply` while the derived line (`spec-route:`) is written once, earlier, by the accuracy worker...
    L109 neg=['never'] ..`refs/claim.md:64`: "; `spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value" becomes "; when..
  PAIR B:75-127 subj=Complexity: shared=['complexity', 'line', 'rewritten', 'route', 'spec']
    L61 neg=- ..one writer: the stale line exists because the source (`Complexity:`) is rewritten by `apply` while the derived line (`spec-route:`) is written once, e..
    L135 neg=['no'] .. `ok`), one with two (asserts both are byte-equal and `Complexity:` is still rewritten)...
  PAIR B:76-94 subj=refs/claim.md:103 shared=['claim', 'refs', 'step', 'wave']
    L61 neg=- ..md:59`, `brief.py:173-176`, the Wave 5 step 2 text at `refs/claim.md:103`) would copy it three times, into an agent-read template, the coordinator's c..
    L96 neg=['not'] ..en `/sc:design`, or `/sc:design` alone, by this line (`refs/claim.md:103`), and the route floor does not run for a `--stage` claim (`refs/claim.md:104..
  PAIR B:77-108 subj=spec-route: shared=['complexity', 'route', 'spec', 'value']
    L65 neg=- ..| `Complexity:` after `apply` | First word of the `spec-route:` value | Result |..
    L109 neg=['never'] ..`refs/claim.md:64`: "; `spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value" becomes "; when..
  PAIR B:78-98 subj=apply shared=['apply', 'brainstorm', 'complex', 'design', 'line']
    L67 neg=- ..| `complex`, written by `apply` in this call | `design` | rewritten to `brainstorm` (new line below) |..
    L97 neg=['no'] ..oor.py:198-203`), reading the `Complexity:` line that `apply` wrote...
  PAIR B:78-102 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'line']
    L67 neg=- ..ten by `apply` in this call | `design` | rewritten to `brainstorm` (new line below) |..
    L102 neg=['never'] ..plexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the rea..
  PAIR B:78-108 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'line']
    L67 neg=- ..ten by `apply` in this call | `design` | rewritten to `brainstorm` (new line below) |..
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
  PAIR B:79-81 subj=apply shared=['apply', 'byte', 'equal', 'written']
    L68 neg=- ..| `complex`, written by `apply` in this call | `brainstorm` | byte-equal |..
    L70 neg=['never'] ..| `simple` or `medium`, written by `apply` | any | byte-equal (FR-005: never lowered) |..
  PAIR B:84-127 subj=Complexity: shared=['byte', 'complexity', 'equal', 'summary']
    L73 neg=- ..| summary refused for two `Complexity:` or two `Effort estimate:` lines (`_refusal`, `:1347-1355`) | any | byte-equal (nothing is written) |..
    L135 neg=['no'] .. `ok`), one with two (asserts both are byte-equal and `Complexity:` is still rewritten)...
  PAIR B:84-213 subj=Complexity: shared=['complexity', 'estimate', 'lines', 'refused', 'summary']
    L73 neg=- ..| summary refused for two `Complexity:` or two `Effort estimate:` lines (`_refusal`, `:1347-1355`) | any | byte-equal (nothing is written) |..
    L237 neg=['not'] ..nes is left alone (T-05) rather than refused like two `Complexity:` lines (`estimate_lookup.py:1347-1355`)...
  PAIR B:88-89 subj=brainstorm shared=['brainstorm', 'issue', 'keeps', 'line']
    L84 neg=- ..r that takes the first word after `spec-route:` reads `brainstorm`...
    L84 neg=['never'] ..A second `apply` run sees `brainstorm` and leaves the line, so the existing idempotence test (`tests/skills/test_issue_estimate_claim_wiring.py:551-56..
  PAIR B:88-102 subj=brainstorm shared=['brainstorm', 'every', 'keeps', 'line', 'reason', 'route']
    L84 neg=- ..r that takes the first word after `spec-route:` reads `brainstorm`...
    L102 neg=['never'] ..plexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the rea..
  PAIR B:88-108 subj=brainstorm shared=['brainstorm', 'keeps', 'line', 'route', 'spec']
    L84 neg=- ..r that takes the first word after `spec-route:` reads `brainstorm`...
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
  PAIR B:88-111 subj=brainstorm shared=['brainstorm', 'line', 'reason', 'route', 'spec', 'word']
    L84 neg=- ..r that takes the first word after `spec-route:` reads `brainstorm`...
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
  PAIR B:89-112 subj=brainstorm shared=['apply', 'brainstorm', 'claim', 'estimate', 'issue', 'line']
    L84 neg=['never'] ..A second `apply` run sees `brainstorm` and leaves the line, so the existing idempotence test (`tests/skills/test_issue_estimate_claim_wiring.py:551-56..
    L118 neg=- .. becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"; comment says apply raises the route |..
  PAIR B:89-113 subj=brainstorm shared=['brainstorm', 'claim', 'estimate', 'issue', 'line', 'skills']
    L84 neg=['never'] ..A second `apply` run sees `brainstorm` and leaves the line, so the existing idempotence test (`tests/skills/test_issue_estimate_claim_wiring.py:551-56..
    L119 neg=- ..gn — it states an acceptance criterion`) with the new `brainstorm` line; the loop at `:527` checks `Type` only; add an assertion that the new line end..
  PAIR B:89-130 subj=brainstorm shared=['brainstorm', 'keeps', 'line', 'test']
    L84 neg=['never'] ..A second `apply` run sees `brainstorm` and leaves the line, so the existing idempotence test (`tests/skills/test_issue_estimate_claim_wiring.py:551-56..
    L141 neg=- ..o replaces `_line(before, "spec-route")` with the new `brainstorm` line built from the fixture value `design — it states an acceptance criterion`; the..
  PAIR B:94-197 subj=/sc:brainstorm shared=['brainstorm', 'claim', 'design', 'step']
    L96 neg=['not'] ..(the watcher's per-Status claim): Wave 5 step 2 picks `/sc:brainstorm` then `/sc:design`, or `/sc:design` alone, by this line (`refs/claim.md:103`), a..
    L225 neg=- ..and the estimate says `complex`; each costs one extra `/sc:brainstorm` step...
  PAIR B:95-102 subj=complex shared=['alone', 'complex', 'design', 'worker']
    L96 neg=- ..Before: worker `design` plus estimate `complex` gave `/sc:design` alone...
    L102 neg=['never'] .. sentence, becomes: "The `spec-route:` line depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` ..
  PAIR B:95-108 subj=design shared=['complex', 'design', 'estimate', 'worker']
    L96 neg=- ..Before: worker `design` plus estimate `complex` gave `/sc:design` alone...
    L109 neg=['never'] ..s the line already says `brainstorm`; it never writes `design`), and a line the estimate cannot set keeps the worker's rubric value"...
  PAIR B:98-104 subj=Complexity: shared=['brainstorm', 'complex', 'complexity', 'line', 'route', 'summary']
    L97 neg=['no'] ..um or complex (`route_floor.py:198-203`), reading the `Complexity:` line that `apply` wrote...
    L104 neg=- .. worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`, it sets the `spec-route:` line to `brainstorm` as described und..
  PAIR B:98-112 subj=Complexity: shared=['apply', 'brainstorm', 'complexity', 'line', 'route', 'says']
    L97 neg=['no'] ..um or complex (`route_floor.py:198-203`), reading the `Complexity:` line that `apply` wrote...
    L118 neg=- ..ssue_estimate_claim_wiring.py:111-121` | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text..
  PAIR B:98-197 subj=/sc:brainstorm shared=['brainstorm', 'complex', 'design', 'says', 'wrote']
    L97 neg=['no'] ..` picks the chain, and the route floor already forces `/sc:brainstorm` before `/sc:design` for a feature whose summary says medium or complex (`route_..
    L225 neg=- ..and the estimate says `complex`; each costs one extra `/sc:brainstorm` step...
  PAIR B:102-103 subj=brainstorm shared=['becomes', 'brainstorm', 'complex', 'complexity', 'lookup', 'route']
    L102 neg=['never'] ..plexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the rea..
    L103 neg=- ..racy worker | accuracy worker; the lookup script sets `brainstorm` when it writes `Complexity: complex` | same | ``..
  PAIR B:102-104 subj=Complexity: shared=['becomes', 'brainstorm', 'complex', 'complexity', 'line', 'route']
    L102 neg=['never'] ..ne depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already ..
    L104 neg=- .. worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`, it sets the `spec-route:` line to `brainstorm` as described und..
  PAIR B:102-109 subj=brainstorm shared=['becomes', 'brainstorm', 'complex', 'route', 'spec', 'worker']
    L102 neg=['never'] ..plexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the rea..
    L110 neg=- .. the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)"...
  PAIR B:102-112 subj=Complexity: shared=['becomes', 'brainstorm', 'complexity', 'line', 'route', 'says']
    L102 neg=['never'] ..ne depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already ..
    L118 neg=- ..ssue_estimate_claim_wiring.py:111-121` | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text..
  PAIR B:102-113 subj=brainstorm shared=['brainstorm', 'design', 'line', 'route', 'spec', 'worker']
    L102 neg=['never'] ..plexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the rea..
    L119 neg=- ..gn — it states an acceptance criterion`) with the new `brainstorm` line; the loop at `:527` checks `Type` only; add an assertion that the new line end..
  PAIR B:102-120 subj=complex shared=['brainstorm', 'complex', 'design', 'keeps', 'reason', 'route']
    L102 neg=['never'] .. sentence, becomes: "The `spec-route:` line depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` ..
    L131 neg=- ..T-01 `test_a_complex_word_raises_a_design_route_to_brainstorm_and_keeps_the_worker_text`, parametrized on phase 2 and 3, default word `complex`, fixtu..
  PAIR B:102-130 subj=brainstorm shared=['brainstorm', 'design', 'keeps', 'line', 'route', 'spec']
    L102 neg=['never'] ..plexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the rea..
    L141 neg=- ..o replaces `_line(before, "spec-route")` with the new `brainstorm` line built from the fixture value `design — it states an acceptance criterion`; the..
  PAIR B:102-197 subj=complex shared=['brainstorm', 'complex', 'design', 'every', 'says', 'worker']
    L102 neg=['never'] .. sentence, becomes: "The `spec-route:` line depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` ..
    L225 neg=- ..where the worker wrote `design` and the estimate says `complex`; each costs one extra `/sc:brainstorm` step...
  PAIR B:102-200 subj=brainstorm shared=['brainstorm', 'every', 'line', 'route', 'spec']
    L102 neg=['never'] ..plexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the rea..
    L226 neg=- ..lates/launch-prompt.md:59`); the new line starts with `brainstorm`, so none changes...
  PAIR B:102-205 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'lookup', 'script']
    L102 neg=['never'] ..plexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the rea..
    L232 neg=- ..Yes: the lookup script raises `design` to `brainstorm` on a complex result...
  PAIR B:103-108 subj=brainstorm shared=['becomes', 'brainstorm', 'complex', 'complexity', 'route', 'sets']
    L103 neg=- ..racy worker | accuracy worker; the lookup script sets `brainstorm` when it writes `Complexity: complex` | same | ``..
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
  PAIR B:103-110 subj=brainstorm shared=['becomes', 'brainstorm', 'complex', 'lookup', 'script', 'sets']
    L103 neg=- ..racy worker | accuracy worker; the lookup script sets `brainstorm` when it writes `Complexity: complex` | same | ``..
    L111 neg=['never', 'no'] ..t changes it is the claim's lookup script, which sets `brainstorm` when the estimate makes the issue complex and never sets `design`; no issue text re..
  PAIR B:103-111 subj=brainstorm shared=['brainstorm', 'complex', 'complexity', 'lookup', 'route', 'spec']
    L103 neg=- ..racy worker | accuracy worker; the lookup script sets `brainstorm` when it writes `Complexity: complex` | same | ``..
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
  PAIR B:103-132 subj=brainstorm shared=['accuracy', 'brainstorm', 'complex', 'complexity', 'lookup', 'script']
    L103 neg=- ..racy worker | accuracy worker; the lookup script sets `brainstorm` when it writes `Complexity: complex` | same | ``..
    L142 neg=['no'] ..rker wrote it.", and contains "the lookup script sets `brainstorm` when it writes `Complexity: complex`"...
  PAIR B:104-108 subj=brainstorm shared=['becomes', 'brainstorm', 'complex', 'complexity', 'line', 'route']
    L104 neg=- .. line to `complex`, it sets the `spec-route:` line to `brainstorm` as described under Summary lines; otherwise that line stays as the accuracy worker ..
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
  PAIR B:104-110 subj=brainstorm shared=['becomes', 'brainstorm', 'complex', 'script', 'sets']
    L104 neg=- .. line to `complex`, it sets the `spec-route:` line to `brainstorm` as described under Summary lines; otherwise that line stays as the accuracy worker ..
    L111 neg=['never', 'no'] ..t changes it is the claim's lookup script, which sets `brainstorm` when the estimate makes the issue complex and never sets `design`; no issue text re..
  PAIR B:104-111 subj=brainstorm shared=['brainstorm', 'complex', 'complexity', 'line', 'route', 'sentence']
    L104 neg=- .. line to `complex`, it sets the `spec-route:` line to `brainstorm` as described under Summary lines; otherwise that line stays as the accuracy worker ..
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
  PAIR B:104-127 subj=Complexity: shared=['complexity', 'line', 'route', 'spec', 'summary']
    L104 neg=- .. worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`, it sets the `spec-route:` line to `brainstorm` as described und..
    L135 neg=['no'] .. `ok`), one with two (asserts both are byte-equal and `Complexity:` is still rewritten)...
  PAIR B:104-129 subj=spec-route: shared=['route', 'spec', 'stays', 'worker', 'wrote']
    L104 neg=- ..`:63`, the sentence "The `spec-route:` line stays as the accuracy worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`..
    L140 neg=['not'] ..xt (section "Text for the other files"); add `assert "`spec-route:` stays as the worker wrote it" not in wave4`...
  PAIR B:104-132 subj=brainstorm shared=['accuracy', 'brainstorm', 'complex', 'complexity', 'script', 'sets']
    L104 neg=- .. line to `complex`, it sets the `spec-route:` line to `brainstorm` as described under Summary lines; otherwise that line stays as the accuracy worker ..
    L142 neg=['no'] ..rker wrote it.", and contains "the lookup script sets `brainstorm` when it writes `Complexity: complex`"...
  PAIR B:104-213 subj=Complexity: shared=['complexity', 'lines', 'route', 'spec', 'summary']
    L104 neg=- .. worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`, it sets the `spec-route:` line to `brainstorm` as described und..
    L237 neg=['not'] ..nes is left alone (T-05) rather than refused like two `Complexity:` lines (`estimate_lookup.py:1347-1355`)...
  PAIR B:107-193 subj=worktree shared=['claim', 'feature', 'hours', 'launch', 'level', 'medium']
    L105 neg=['never'] .. for a simple or medium feature; a complex feature is `worktree` at any hours, and the simple versus medium band is applied to the breakdown `Total:`,..
    L224 neg=- ..ust over 16 hours (below 16.005) to `16`, which turns `worktree` into `full` for a simple or medium feature under the launch level rule (`refs/claim.m..
  PAIR B:108-109 subj=brainstorm shared=['becomes', 'brainstorm', 'complex', 'route', 'spec', 'stays']
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
    L110 neg=- .. the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)"...
  PAIR B:108-112 subj=brainstorm shared=['becomes', 'brainstorm', 'claim', 'complexity', 'estimate', 'line']
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
    L118 neg=- .. becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"; comment says apply raises the route |..
  PAIR B:108-113 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'estimate', 'line', 'route']
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
    L119 neg=- ..gn — it states an acceptance criterion`) with the new `brainstorm` line; the loop at `:527` checks `Type` only; add an assertion that the new line end..
  PAIR B:108-130 subj=brainstorm shared=['brainstorm', 'design', 'keeps', 'line', 'route', 'spec']
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
    L141 neg=- ..o replaces `_line(before, "spec-route")` with the new `brainstorm` line built from the fixture value `design — it states an acceptance criterion`; the..
  PAIR B:108-197 subj=design shared=['brainstorm', 'claim', 'complex', 'design', 'estimate', 'says']
    L109 neg=['never'] ..s the line already says `brainstorm`; it never writes `design`), and a line the estimate cannot set keeps the worker's rubric value"...
    L225 neg=- ..ends to brainstorm every claim where the worker wrote `design` and the estimate says `complex`; each costs one extra `/sc:brainstorm` step...
  PAIR B:108-200 subj=brainstorm shared=['brainstorm', 'line', 'route', 'spec']
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
    L226 neg=- ..lates/launch-prompt.md:59`); the new line starts with `brainstorm`, so none changes...
  PAIR B:108-207 subj=brainstorm shared=['brainstorm', 'design', 'estimate', 'says']
    L109 neg=['never'] ..s `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line t..
    L233 neg=- ..ction: raise only (FR-005, recommended) or also lower `brainstorm` to `design` when the estimate says simple or medium...
  PAIR B:109-111 subj=brainstorm shared=['brainstorm', 'complex', 'route', 'spec', 'word', 'worker']
    L110 neg=- .. the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)"...
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
  PAIR B:109-129 subj=spec-route: shared=['route', 'spec', 'stays', 'worker', 'wrote']
    L110 neg=- ..`SKILL.md:104`: "(`spec-route:` stays as the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)"...
    L140 neg=['not'] ..xt (section "Text for the other files"); add `assert "`spec-route:` stays as the worker wrote it" not in wave4`...
  PAIR B:109-132 subj=brainstorm shared=['brainstorm', 'complex', 'skill', 'stays', 'worker', 'wrote']
    L110 neg=- .. the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)"...
    L142 neg=['no'] ..rker wrote it.", and contains "the lookup script sets `brainstorm` when it writes `Complexity: complex`"...
  PAIR B:110-112 subj=brainstorm shared=['becomes', 'brainstorm', 'claim', 'estimate', 'issue', 'text']
    L111 neg=['never', 'no'] ..t changes it is the claim's lookup script, which sets `brainstorm` when the estimate makes the issue complex and never sets `design`; no issue text re..
    L118 neg=- .. becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"; comment says apply raises the route |..
  PAIR B:110-113 subj=brainstorm shared=['brainstorm', 'claim', 'design', 'estimate', 'issue']
    L111 neg=['never', 'no'] ..t changes it is the claim's lookup script, which sets `brainstorm` when the estimate makes the issue complex and never sets `design`; no issue text re..
    L119 neg=- ..gn — it states an acceptance criterion`) with the new `brainstorm` line; the loop at `:527` checks `Type` only; add an assertion that the new line end..
  PAIR B:110-117 subj=docs/designs/issue-watcher-status-pipelines.md:77 shared=['claim', 'designs', 'docs', 'estimate', 'issue', 'lookup']
    L111 neg=['never', 'no'] ..`docs/designs/issue-watcher-status-pipelines.md:77`: "No code judges it and no issue text reaches the brief." becomes "The only code that changes it i..
    L123 neg=- ..3`, `:40`, `:63`; `refs/claim.md:64`; `SKILL.md:104`; `docs/designs/issue-watcher-status-pipelines.md:77`; `estimate_lookup.py:247-262` | state the ol..
  PAIR B:110-197 subj=design shared=['brainstorm', 'claim', 'complex', 'design', 'estimate']
    L111 neg=['never', 'no'] ..`docs/designs/issue-watcher-status-pipelines.md:77`: "No code judges it and no issue text reaches the brief." becomes "The only code that changes it i..
    L225 neg=- ..ends to brainstorm every claim where the worker wrote `design` and the estimate says `complex`; each costs one extra `/sc:brainstorm` step...
  PAIR B:110-205 subj=brainstorm shared=['brainstorm', 'complex', 'design', 'lookup', 'script']
    L111 neg=['never', 'no'] ..t changes it is the claim's lookup script, which sets `brainstorm` when the estimate makes the issue complex and never sets `design`; no issue text re..
    L232 neg=- ..Yes: the lookup script raises `design` to `brainstorm` on a complex result...
  PAIR B:111-112 subj=brainstorm shared=['brainstorm', 'complexity', 'estimate', 'line', 'route', 'says']
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
    L118 neg=- .. becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"; comment says apply raises the route |..
  PAIR B:111-113 subj=brainstorm shared=['brainstorm', 'estimate', 'line', 'route', 'spec', 'worker']
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
    L119 neg=- ..gn — it states an acceptance criterion`) with the new `brainstorm` line; the loop at `:527` checks `Type` only; add an assertion that the new line end..
  PAIR B:111-120 subj=complex shared=['brainstorm', 'complex', 'reason', 'route', 'text', 'word']
    L112 neg=['never', 'not'] ..e added sentence: "When the Complexity line is set to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with t..
    L131 neg=- ..T-01 `test_a_complex_word_raises_a_design_route_to_brainstorm_and_keeps_the_worker_text`, parametrized on phase 2 and 3, default word `complex`, fixtu..
  PAIR B:111-125 subj=complex shared=['changes', 'complex', 'line', 'route', 'word']
    L112 neg=['never', 'not'] ..e added sentence: "When the Complexity line is set to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with t..
    L134 neg=- ..se_1_never_changes_the_route`: phase override 1, word `complex`; asserts the route line is byte-equal...
  PAIR B:111-130 subj=brainstorm shared=['brainstorm', 'line', 'route', 'spec']
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
    L141 neg=- ..o replaces `_line(before, "spec-route")` with the new `brainstorm` line built from the fixture value `design — it states an acceptance criterion`; the..
  PAIR B:111-197 subj=complex shared=['brainstorm', 'complex', 'estimate', 'says', 'worker']
    L112 neg=['never', 'not'] ..e added sentence: "When the Complexity line is set to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with t..
    L225 neg=- ..where the worker wrote `design` and the estimate says `complex`; each costs one extra `/sc:brainstorm` step...
  PAIR B:111-200 subj=brainstorm shared=['brainstorm', 'changes', 'line', 'route', 'spec', 'word']
    L112 neg=['never', 'not'] .. to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex..
    L226 neg=- ..lates/launch-prompt.md:59`); the new line starts with `brainstorm`, so none changes...
  PAIR B:112-127 subj=Complexity: shared=['complexity', 'line', 'route', 'spec', 'test']
    L118 neg=- ..ssue_estimate_claim_wiring.py:111-121` | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text..
    L135 neg=['no'] .. `ok`), one with two (asserts both are byte-equal and `Complexity:` is still rewritten)...
  PAIR B:112-129 subj=tests/skills/test_issue_estimate_claim_wiring.py:111 shared=['claim', 'estimate', 'issue', 'needle', 'route', 'skills']
    L118 neg=- ..| `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle become..
    L140 neg=['not'] ..`tests/skills/test_issue_estimate_claim_wiring.py:111-121`: the needle is the new Step 4b text (section "Text for the other files"); add `assert "`spe..
  PAIR B:112-132 subj=brainstorm shared=['brainstorm', 'complexity', 'estimate', 'stays', 'step', 'test']
    L118 neg=- .. becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"; comment says apply raises the route |..
    L142 neg=['no'] ..rker wrote it.", and contains "the lookup script sets `brainstorm` when it writes `Complexity: complex`"...
  PAIR B:112-213 subj=Complexity: shared=['complexity', 'estimate', 'route', 'spec']
    L118 neg=- ..ssue_estimate_claim_wiring.py:111-121` | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text..
    L237 neg=['not'] ..nes is left alone (T-05) rather than refused like two `Complexity:` lines (`estimate_lookup.py:1347-1355`)...
  PAIR B:113-132 subj=brainstorm shared=['brainstorm', 'estimate', 'test', 'worker', 'wrote']
    L119 neg=- ..gn — it states an acceptance criterion`) with the new `brainstorm` line; the loop at `:527` checks `Type` only; add an assertion that the new line end..
    L142 neg=['no'] ..rker wrote it.", and contains "the lookup script sets `brainstorm` when it writes `Complexity: complex`"...
  PAIR B:114-120 subj=SUMMARY shared=['brainstorm', 'design', 'fixture', 'reason', 'route', 'summary']
    L120 neg=['never'] ..).startswith("- spec-route: brainstorm — ")` (fixture `SUMMARY`, `:92`, says `design - a reason`) |..
    L131 neg=- ..zed on phase 2 and 3, default word `complex`, fixture `SUMMARY` (`:86-97`, route `design - a reason`)...
  PAIR B:114-122 subj=SUMMARY shared=['brainstorm', 'line', 'reason', 'route', 'summary', 'test']
    L120 neg=['never'] ..).startswith("- spec-route: brainstorm — ")` (fixture `SUMMARY`, `:92`, says `design - a reason`) |..
    L132 neg=- ..a_complex_word_leaves_a_brainstorm_route_byte_equal`: `SUMMARY` with the route `brainstorm - a reason`; asserts the line is unchanged...
  PAIR B:114-133 subj=tests/skills/test_issue_estimate_apply.py:1242 shared=['apply', 'design', 'estimate', 'issue', 'skills', 'test']
    L120 neg=['never'] ..| `tests/skills/test_issue_estimate_apply.py:1242` | `count("- spec-route:") == 1  # never the lookup script's line` | keep the count; comment becomes..
    L143 neg=- ..`tests/skills/test_issue_estimate_apply.py:1242`: as in the table of section "Item 2 design in detail"...
  PAIR B:115-134 subj=tests/issue_pipeline/test_brief.py:103 shared=['brief', 'docstring', 'issue', 'pipeline', 'rename', 'test']
    L121 neg=['not'] ..| `tests/issue_pipeline/test_brief.py:103-104` | name says the route is "not decided by code" | rename to `test_the_spec_judgment_is_recorded_in_issue..
    L144 neg=- ..`tests/issue_pipeline/test_brief.py:103-112`: rename and docstring only...
  PAIR B:118-140 subj=tests/skills/test_issue_estimate_apply.py shared=['apply', 'estimate', 'issue', 'skills', 'test', 'tests']
    L127 neg=['no'] ..y`, `_summary_with_type`, `_with_pieces`, `_line`) of `tests/skills/test_issue_estimate_apply.py` and `tests/skills/test_issue_estimate_record.py`; no..
    L152 neg=- ..New, `tests/skills/test_issue_estimate_apply.py`, next to `:593-596`: `test_shipped_table_header_policies_match_the_shipped_constants`: `el.load_const..
  PAIR B:118-145 subj=tests/skills/test_issue_estimate_apply.py shared=['apply', 'estimate', 'issue', 'line', 'skills', 'test']
    L127 neg=['no'] ..y`, `_summary_with_type`, `_with_pieces`, `_line`) of `tests/skills/test_issue_estimate_apply.py` and `tests/skills/test_issue_estimate_record.py`; no..
    L161 neg=- ..New, `tests/skills/test_issue_estimate_apply.py`: `test_the_class_p50_headline_is_rounded_like_the_basis_line`, parametrized on class p50 values `5.07..
  PAIR B:118-147 subj=_with_pieces shared=['estimate', 'file', 'pieces', 'summary', 'test', 'type']
    L127 neg=['no'] ..`_write_env`, `_fig`, `_entry`, `_summary_with_type`, `_with_pieces`, `_line`) of `tests/skills/test_issue_estimate_apply.py` and `tests/skills/test_i..
    L162 neg=- ..)` as at `:1327-1330`), pieces summing to `7.125` via `_with_pieces`; asserts `- Effort estimate: 7.125 hours` and `- Total: 7.125 hours`...
  PAIR B:118-151 subj=tests/skills/test_issue_estimate_record.py shared=['estimate', 'issue', 'record', 'skills', 'test', 'tests']
    L127 neg=['no'] ..`) of `tests/skills/test_issue_estimate_apply.py` and `tests/skills/test_issue_estimate_record.py`; no new fixture file...
    L168 neg=- ..New, `tests/skills/test_issue_estimate_record.py`: `test_the_record_has_no_overhead_when_no_class_figure_is_used`, two cases...
  PAIR B:118-176 subj=tests/skills/test_issue_estimate_apply.py shared=['apply', 'estimate', 'issue', 'skills', 'test', 'tests']
    L127 neg=['no'] ..y`, `_summary_with_type`, `_with_pieces`, `_line`) of `tests/skills/test_issue_estimate_apply.py` and `tests/skills/test_issue_estimate_record.py`; no..
    L210 neg=- ..`tests/skills/test_issue_estimate_apply.py`..
  PAIR B:118-178 subj=tests/skills/test_issue_estimate_record.py shared=['estimate', 'issue', 'record', 'skills', 'test', 'tests']
    L127 neg=['no'] ..`) of `tests/skills/test_issue_estimate_apply.py` and `tests/skills/test_issue_estimate_record.py`; no new fixture file...
    L212 neg=- ..`tests/skills/test_issue_estimate_record.py`..
  PAIR B:132-205 subj=brainstorm shared=['brainstorm', 'complex', 'lookup', 'script']
    L142 neg=['no'] ..rker wrote it.", and contains "the lookup script sets `brainstorm` when it writes `Complexity: complex`"...
    L232 neg=- ..Yes: the lookup script raises `design` to `brainstorm` on a complex result...
  PAIR B:143-186 subj=refs/estimate.md shared=['estimate', 'fail', 'rebuild', 'refs']
    L156 neg=['without'] ..Both fail if `refs/estimate.md` prose changes without the rebuild...
    L222 neg=- ..ation: the rebuild runs last, after the final edit to `refs/estimate.md`; `test_shipped_table_hashes_match_the_shipped_definitions` (`test_issue_estim..
  PAIR B:164-183 subj=.dev/estimation/evidence/estimator-status.md shared=['estimation', 'estimator', 'evidence', 'issue', 'status']
    L186 neg=- ..ol skill (section Phases and the constants block) and `.dev/estimation/evidence/estimator-status.md`...
    L218 neg=['not'] ..ine/route_floor.py`, `<pkg>/core/WORKER-CONTRACT.md`, `.dev/estimation/evidence/estimator-status.md`, `.dev/estimation/tools/launch_before_after.py`, ..
  PAIR B:185-186 subj=refs/estimate.md shared=['definitions', 'edit', 'estimate', 'rebuild', 'refs', 'shipped']
    L222 neg=['no', 'without'] ..Any prose edit to `refs/estimate.md` without the FR-007 rebuild makes `check_table` refuse the shipped table (`estimate_lookup.py:973-976`), and every..
    L222 neg=- ..ation: the rebuild runs last, after the final edit to `refs/estimate.md`; `test_shipped_table_hashes_match_the_shipped_definitions` (`test_issue_estim..
  PAIR B:186-203 subj=refs/estimate.md shared=['estimate', 'hashes', 'refs', 'table']
    L222 neg=- ..ation: the rebuild runs last, after the final edit to `refs/estimate.md`; `test_shipped_table_hashes_match_the_shipped_definitions` (`test_issue_estim..
    L228 neg=['no'] ..The table file and `refs/estimate.md` revert together, so their hashes stay paired; no data migration, no stored state, no shadow record format change..
-- variant C: scorable claims 166, flagged pairs 32, genuine contradictions 0, IC 1.000
  PAIR C:6-39 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py shared=['coder', 'estimate', 'home', 'ironclaude', 'issue', 'item']
    L15 neg=- ..onservative route repair in the existing writer.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L31 neg=['no', 'without'] .. fallback docstring.** In the Phases documentation of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
  PAIR C:19-33 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-status.md shared=['coder', 'estimate', 'estimation', 'estimator', 'evidence', 'explanation']
    L21 neg=- ..rotocol/templates/launch-prompt.md`; and section 1 of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-statu..
    L27 neg=['not'] ..sue-protocol/refs/estimate.md` and align section 1 of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-statu..
  PAIR C:19-36 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md shared=['coder', 'estimate', 'estimation', 'evidence', 'home', 'ironclaude']
    L21 neg=- .. Update the Summary lines table and Phases section of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L29 neg=['not'] ..ed evidence.** Add a Rebuild disposition paragraph to `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
  PAIR C:19-80 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md shared=['coder', 'estimate', 'home', 'ironclaude', 'issue', 'phases']
    L21 neg=- .. Update the Summary lines table and Phases section of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L97 neg=['no'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: replace the ownership paragraph, t..
  PAIR C:19-133 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/claim.md shared=['claim', 'coder', 'failure', 'home', 'ironclaude', 'issue']
    L21 neg=- ..fs/estimate.md`; Wave 4 Step 4b and failure rule f of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L183 neg=['no'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/claim.md`: Step 4b and failure-rule ownership; n..
  PAIR C:23-72 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/claim.md:104 shared=['claim', 'coder', 'floor', 'home', 'ironclaude', 'issue']
    L21 neg=['no'] ..prompt.md:59`; no-stage claims alone run the floor at `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L88 neg=- ...py:198`, and the claim skips it for a typed stage at `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
  PAIR C:29-39 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py shared=['adopted', 'class', 'coder', 'estimate', 'home', 'ironclaude']
    L25 neg=- ..resentation-only median rounding.** In `_headline` of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L31 neg=['no', 'without'] .. fallback docstring.** In the Phases documentation of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
  PAIR C:33-83 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-status.md shared=['coder', 'estimation', 'estimator', 'evidence', 'home', 'ironclaude']
    L27 neg=['not'] ..sue-protocol/refs/estimate.md` and align section 1 of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-statu..
    L100 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-status.md`: replace section 1's statement that route remain..
  PAIR C:33-132 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md shared=['coder', 'estimate', 'explanation', 'home', 'hour', 'ironclaude']
    L27 neg=['not'] ..Add a non-defining explanation under Summary lines in `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L182 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: route ownership/mapping, working-h..
  PAIR C:33-145 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-status.md shared=['coder', 'estimation', 'estimator', 'evidence', 'home', 'hour']
    L27 neg=['not'] ..sue-protocol/refs/estimate.md` and align section 1 of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-statu..
    L201 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/estimator-status.md`: current route ownership and limits of the worki..
  PAIR C:36-49 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/dataset-rebuild-20261203.md shared=['coder', 'dataset', 'estimation', 'evidence', 'home', 'ironclaude']
    L29 neg=['not'] ..ocol/refs/estimate.md` and an explicit disposition to `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/dataset-rebuild..
    L39 neg=- ...** Update only the location/invocation annotation at `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/dataset-rebuild..
  PAIR C:36-132 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md shared=['coder', 'disposition', 'estimate', 'home', 'ironclaude', 'issue']
    L29 neg=['not'] ..ed evidence.** Add a Rebuild disposition paragraph to `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L182 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: route ownership/mapping, working-h..
  PAIR C:36-146 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/dataset-rebuild-20261203.md shared=['coder', 'dataset', 'disposition', 'estimation', 'evidence', 'explicit']
    L29 neg=['not'] ..ocol/refs/estimate.md` and an explicit disposition to `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/dataset-rebuild..
    L202 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/dataset-rebuild-20261203.md`: explicit disposition and annotated arch..
  PAIR C:37-117 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py shared=['coder', 'estimate', 'home', 'ironclaude', 'issue', 'local']
    L29 neg=['without'] ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py`, add a local-survey mutation case proving the same refusal ..
    L151 neg=- ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py`, reuse `make_world` to change only the local survey input a..
  PAIR C:37-121 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py shared=['coder', 'estimate', 'home', 'ironclaude', 'issue', 'rebuild']
    L29 neg=['without'] ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py`, add a local-survey mutation case proving the same refusal ..
    L157 neg=- ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py`, check the module documentation names the rescan and states..
  PAIR C:37-143 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py shared=['coder', 'estimate', 'home', 'ironclaude', 'issue', 'local']
    L29 neg=['without'] ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py`, add a local-survey mutation case proving the same refusal ..
    L196 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_rebuild.py`: changed-local-survey refusal and module documentation check...
  PAIR C:39-129 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py shared=['class', 'coder', 'documentation', 'estimate', 'fallback', 'home']
    L31 neg=['no', 'without'] .. fallback docstring.** In the Phases documentation of `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol..
    L179 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`: route normalization, dup..
  PAIR C:42-115 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_record.py shared=['assert', 'coder', 'estimate', 'fixture', 'hermetic', 'home']
    L33 neg=['no'] .. restore the null-overhead regression assertion.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_record...
    L147 neg=- ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_record.py`, assert `record["overhead"] is None` for a herm..
  PAIR C:42-139 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_record.py shared=['coder', 'estimate', 'hermetic', 'home', 'ironclaude', 'issue']
    L33 neg=['no'] .. restore the null-overhead regression assertion.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_record...
    L192 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_record.py`: hermetic and shipped null-overhead assertions plu..
  PAIR C:44-131 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/cli/estimate/rebuild.py shared=['coder', 'documentation', 'estimate', 'home', 'ironclaude', 'issue']
    L35 neg=['no'] .., item 7c, fix the rebuild module documentation.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/cli/estimate/rebuild.py`..
    L181 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/cli/estimate/rebuild.py`: module documentation only...
  PAIR C:49-147 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/launch-before-after.md shared=['archived', 'coder', 'copied', 'estimation', 'evidence', 'home']
    L39 neg=- ..0261203.md`, Fresh build, and its copied paragraph in `/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/launch-before-a..
    L203 neg=['not'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/estimation/evidence/launch-before-after.md`: annotated correction of the copied archived-..
  PAIR C:73-120 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py shared=['apply', 'cases', 'coder', 'estimate', 'home', 'ironclaude']
    L92 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`: replace the comment asserting route ownership by t..
    L157 neg=['no'] ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`, pin the public fallback documentation to the no..
  PAIR C:77-98 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_orca_worktree.py shared=['brainstorm', 'coder', 'design', 'finalized', 'home', 'ironclaude']
    L95 neg=['without'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_orca_worktree.py`: add a rendered spec-stage prompt check that names t..
    L125 neg=- ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_orca_worktree.py`, extend the existing stage rendering tests for bo..
  PAIR C:77-141 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_orca_worktree.py shared=['check', 'coder', 'home', 'ironclaude', 'issue', 'orca']
    L95 neg=['without'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_orca_worktree.py`: add a rendered spec-stage prompt check that names t..
    L194 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_orca_worktree.py`: rendered spec-stage instruction check...
  PAIR C:78-133 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/claim.md shared=['claim', 'coder', 'home', 'ironclaude', 'issue', 'ownership']
    L96 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/claim.md`: Wave 4 initial worker rule remains; r..
    L183 neg=['no'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/claim.md`: Step 4b and failure-rule ownership; n..
  PAIR C:80-132 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md shared=['coder', 'estimate', 'home', 'ironclaude', 'issue', 'mapping']
    L97 neg=['no'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: replace the ownership paragraph, t..
    L182 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: route ownership/mapping, working-h..
  PAIR C:85-120 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py shared=['apply', 'coder', 'estimate', 'home', 'ironclaude', 'issue']
    L108 neg=- ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`, reuse the existing temporary environment and ap..
    L157 neg=['no'] ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`, pin the public fallback documentation to the no..
  PAIR C:101-151 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/issue_pipeline/test_route_floor.py shared=['coder', 'floor', 'home', 'ironclaude', 'issue', 'pipeline']
    L127 neg=- ..Run `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/issue_pipeline/test_route_floor.py` unchanged...
    L211 neg=['no'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/issue_pipeline/test_route_floor.py`: no change; run the feature-medium, feature-complex ..
  PAIR C:110-120 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py shared=['apply', 'coder', 'estimate', 'home', 'ironclaude', 'issue']
    L141 neg=- ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`, change `test_phase_3_with_a_non_integer_p50_pri..
    L157 neg=['no'] ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`, pin the public fallback documentation to the no..
  PAIR C:119-144 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_estimator_status.py shared=['coder', 'estimate', 'estimator', 'explanation', 'home', 'ironclaude']
    L155 neg=['no', 'not', 'without'] ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_estimator_status.py`, add a check that section 1 no longer claims the r..
    L197 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/estimate/test_estimator_status.py`: route/explanation and corrected evidence-reference c..
  PAIR C:120-137 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py shared=['apply', 'coder', 'documentation', 'estimate', 'fallback', 'home']
    L157 neg=['no'] ..In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`, pin the public fallback documentation to the no..
    L190 neg=- ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`: routing matrix, failure/write behavior, rounding a..
  PAIR C:122-152 subj=/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_constants.py shared=['coder', 'constants', 'estimate', 'existing', 'home', 'ironclaude']
    L161 neg=- ..Run all changed test files plus `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_constants.py` and the unchang..
    L212 neg=['no'] ..`/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_constants.py`: no change; run the existing constants regressi..

=== SR: specificity ratio ===
-- variant A: thresholds 0, dates 12, backtick entities 681, bare paths 5, numbers 97 => concrete 795; vague 1; excluded lines 134; SR 0.999
-- variant B: thresholds 0, dates 8, backtick entities 600, bare paths 2, numbers 72 => concrete 682; vague 1; excluded lines 111; SR 0.999
-- variant C: thresholds 0, dates 1, backtick entities 128, bare paths 46, numbers 123 => concrete 298; vague 0; excluded lines 115; SR 1.000

=== DC: dependency completeness ===
-- variant A: defined ids 71; id refs 93 (resolved 93); section/see refs 5 (resolved 3, external-excluded 2, unresolved 0); DC 96/96 = 1.000
   unresolved id refs: none
   unresolved section/see refs: none
   external-excluded section refs: [('L61', '## Decision (issue 1183)'), ('L236', 'Phases')]
-- variant B: defined ids 22; id refs 46 (resolved 46); section/see refs 13 (resolved 12, external-excluded 1, unresolved 0); DC 58/58 = 1.000
   unresolved id refs: none
   unresolved section/see refs: none
   external-excluded section refs: [('L51', 'Reproduction')]
-- variant C: defined ids 14; id refs 1 (resolved 1); section/see refs 0 (resolved 0, external-excluded 0, unresolved 0); DC 1/1 = 1.000
   unresolved id refs: none
   unresolved section/see refs: none
   external-excluded section refs: none

=== SC: section coverage ===
-- variant A: H2 7 / max 8 = 0.875
     ## Scope and non-goals
     ## Decisions
     ## Item 2 design in detail
     ## Tests
     ## Item 1 text
     ## Risks and rollback
     ## Open questions remaining
-- variant B: H2 8 / max 8 = 1.000
     ## Scope and non-goals
     ## Decisions
     ## Item 2 design in detail
     ## Tests
     ## Item 1 text
     ## Files touched
     ## Risks and rollback
     ## Open questions remaining
-- variant C: H2 8 / max 8 = 1.000
     ## Scope and non-goals
     ## Decisions
     ## Item 2 design in detail
     ## Tests
     ## Item 1 text
     ## Files touched
     ## Risks and rollback
     ## Open questions remaining

=== SCORES ===
| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC requirement coverage | 0.30 | 0.684 | 0.579 | 0.474 |
| IC internal consistency | 0.25 | 1.000 | 1.000 | 1.000 |
| SR specificity ratio | 0.15 | 0.999 | 0.999 | 1.000 |
| DC dependency completeness | 0.15 | 1.000 | 1.000 | 1.000 |
| SC section coverage | 0.15 | 0.875 | 1.000 | 1.000 |
| **QUANT** | 1.00 | 0.886 | 0.873 | 0.842 |
QUANT_A=0.886 QUANT_B=0.873 QUANT_C=0.842
```

## Script

Run from the repository root of the worktree with `uv run python -I - < quant.py` (the text below saved as `quant.py`; the script prints to standard output and writes no file).

```python
import re
from decimal import Decimal, ROUND_HALF_UP

BASE = "/home/coder/workspaces/worktrees/IronClaude/issue-1183/.dev/brainstorms/20261204-113924-issue-1183-followups"
SEED = BASE + "/seed-brief.md"
VAR = {k: BASE + "/adversarial/adversarial/blind/variant-%s.md" % k for k in "ABC"}
W = {"RC": Decimal("0.30"), "IC": Decimal("0.25"), "SR": Decimal("0.15"), "DC": Decimal("0.15"), "SC": Decimal("0.15")}

# Pairs the reviewer judged to be genuine contradictions after reading the flagged list.
# Key: "<variant>:<claim index a>-<claim index b>". Filled in after the first review pass.
GENUINE = set()

STOP = set("""
that this with from have will been were they their there which would could should about into than then them when what
where while also only each such more most other some over after before under between because does done both same very
just like must shall never always your here much these those being having doing make made makes many without within
again once further against during until above below onward whose whom itself themselves ourselves yours hers
not none nor off out per via any all can may might its are was had has for and the but nor yet one two
""".split())


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def toks(t):
    return re.findall(r"[a-z0-9]+", t.lower())


def cwords(t):
    return {w for w in re.findall(r"[a-z]+", t.lower()) if len(w) >= 4 and w not in STOP}


def lines_with_fence(text):
    """yield (lineno, line, in_fence); fence marker lines are yielded with in_fence=None"""
    inf = False
    for n, ln in enumerate(text.split("\n"), 1):
        if ln.strip().startswith("```"):
            inf = not inf
            yield n, ln, None
        else:
            yield n, ln, inf


def units(text):
    """paragraph units; each list or table line is its own unit"""
    out, para = [], []
    for n, ln, f in lines_with_fence(text):
        s = ln.strip()
        if f is None or not s:
            if para:
                out.append(" ".join(para)); para = []
            continue
        if re.match(r"^(#|[-*|]|\d+\.)", s):
            if para:
                out.append(" ".join(para)); para = []
            out.append(s)
        else:
            para.append(s)
    if para:
        out.append(" ".join(para))
    return out


# ---------------- requirements ----------------
seed = read(SEED)
seed_lines = seed.split("\n")
reqs = []  # (id, label, text)
kc, _on = [], False
for l in seed_lines:
    if l.startswith("## "):
        _on = l.strip() == "## Known Context"
    elif _on and l.startswith("- Item"):
        kc.append(l)
byitem = {}
for l in kc:
    m = re.match(r"^- (Items? \d+(?: and \d+)?):\s*(.*)$", l)
    if m:
        byitem[m.group(1)] = m.group(2)
clean = lambda s: s.replace("`", "")
reqs.append(("I1", "item 1 decision comment on issue 721", clean(byitem["Item 1"])))
reqs.append(("I2", "item 2 spec-route derivation", clean(byitem["Item 2"])))
a, b = byitem["Items 3 and 4"].split(";", 1)
reqs.append(("I3", "item 3 table header", clean(a)))
reqs.append(("I4", "item 4 headline rounding", clean(b)))
reqs.append(("I5", "item 5 working hours", clean(byitem["Item 5"])))
reqs.append(("I6", "item 6 refused rebuild", clean(byitem["Item 6"])))
reqs.append(("I7", "item 7 five minor notes", clean(byitem["Item 7"])))


def section_bullets(title):
    out, on = [], False
    for l in seed_lines:
        if l.startswith("## "):
            on = l.strip() == "## " + title
            continue
        if on and l.startswith("- "):
            out.append(clean(l[2:]))
    return out


for i, t in enumerate(section_bullets("Success Criteria"), 1):
    reqs.append(("S%d" % i, "success criterion %d" % i, t))
for i, t in enumerate(section_bullets("Constraints"), 1):
    reqs.append(("C%d" % i, "constraint %d" % i, t))

texts = {k: read(p) for k, p in VAR.items()}
VU = {k: units(t) for k, t in texts.items()}
VW = {k: toks(t) for k, t in texts.items()}
VTRI = {k: {tuple(w[i:i + 3]) for i in range(len(w) - 2)} for k, w in VW.items()}

print("=== REQUIREMENTS EXTRACTED (%d) ===" % len(reqs))
for rid, lab, t in reqs:
    print("%s | %s | %s" % (rid, lab, t))

# ---------------- RC ----------------
print("\n=== RC: requirement coverage ===")
RC, RCS = {}, {}
for k in "ABC":
    matched = strict = 0
    print("-- variant %s" % k)
    for rid, lab, t in reqs:
        rw = toks(t)
        tri = [tuple(rw[i:i + 3]) for i in range(len(rw) - 2)]
        hits = sorted({g for g in tri if g in VTRI[k]})
        how = None
        if hits:
            how = "ngram '%s' (+%d more)" % (" ".join(hits[0]), len(hits) - 1)
        else:
            cw = cwords(t)
            best = 0.0
            for u in VU[k]:
                if cw:
                    best = max(best, len(cw & cwords(u)) / len(cw))
            if best >= 0.6:
                how = "overlap %.2f" % best
            else:
                how = None
                bestv = best
        shits = [g for g in hits if any(len(x) >= 4 and x not in STOP and x.isalpha() for x in g)]
        s_ok = bool(shits)
        if not s_ok and not hits and how:
            s_ok = True
        if how:
            matched += 1
        if s_ok:
            strict += 1
        print("  %s %s %s" % (rid, "MATCH" if how else "MISS ", how if how else "best overlap %.2f" % bestv))
    RC[k] = Decimal(matched) / Decimal(len(reqs))
    RCS[k] = Decimal(strict) / Decimal(len(reqs))
    print("  matched %d / %d = %.3f (informational strict variant, 3-gram must hold a content word: %d / %d = %.3f)" % (matched, len(reqs), RC[k], strict, len(reqs), RCS[k]))

# ---------------- IC ----------------
NEG = re.compile(r"\b(not|never|no|without)\b", re.I)
SPEC = re.compile(r"\d|`|\b(must|shall|never|always)\b", re.I)
VAGUE_EX = re.compile(r"as appropriate|as needed", re.I)
FL = re.compile(r"[\w./<>-]+\.(?:py|md|json|yaml|yml|toml|txt|sh):\d+")
IDENT = re.compile(r"`([^`\s]{3,})`")


def claims(text):
    out = []
    for n, ln, f in lines_with_fence(text):
        s = ln.strip()
        if f is None or not s or s.startswith("#") or re.match(r"^\|?[\s:|-]+\|?$", s):
            continue
        s = re.sub(r"^(?:[-*]\s+|\d+\.\s+)", "", s)
        if s.startswith("|"):
            sents = [s]
        else:
            sents = re.split(r"(?<=[.!?])\s+(?=[A-Z\"`(*\[])", s)
        for x in sents:
            x = x.strip()
            if x and SPEC.search(x) and not VAGUE_EX.search(x):
                out.append((n, x))
    return out


print("\n=== IC: internal consistency ===")
IC = {}
FLAGGED = {}
for k in "ABC":
    cl = claims(texts[k])
    info = []
    for i, (n, x) in enumerate(cl):
        info.append((i, n, x, set(FL.findall(x)), set(IDENT.findall(x)), bool(NEG.search(x)), cwords(x)))
    flagged = []
    for p in range(len(info)):
        for q in range(p + 1, len(info)):
            A, B = info[p], info[q]
            if A[5] == B[5]:
                continue
            if not ((A[3] & B[3]) or (A[4] & B[4])):
                continue
            sh = A[6] & B[6]
            if len(sh) >= 4:
                flagged.append((p, q, sorted(A[3] & B[3]) + sorted(A[4] & B[4]), sorted(sh)))
    genuine = [f for f in flagged if "%s:%d-%d" % (k, f[0], f[1]) in GENUINE]
    IC[k] = 1 - Decimal(len(genuine)) / Decimal(len(cl))
    FLAGGED[k] = (cl, flagged, genuine)
    print("-- variant %s: scorable claims %d, flagged pairs %d, genuine contradictions %d, IC %.3f" % (k, len(cl), len(flagged), len(genuine), IC[k]))
    for f in flagged:
        a1, b1 = cl[f[0]], cl[f[1]]
        subj = f[2][0]
        print("  PAIR %s:%d-%d subj=%s shared=%s" % (k, f[0], f[1], subj, f[3][:6]))
        for cc in (a1, b1):
            at = max(cc[1].find(subj), 0)
            lo = max(at - 55, 0)
            neg = sorted({m.group(1).lower() for m in NEG.finditer(cc[1])})
            print("    L%d neg=%s ..%s.." % (cc[0], neg or "-", cc[1][lo:lo + 150].replace("\n", " ")))

# ---------------- SR ----------------
print("\n=== SR: specificity ratio ===")
IDS = re.compile(r"\b(?:FR|NG)-\d+\b|\b(?:T|R|Q)-\d+\b")
THR = re.compile(r"[<>]=?\s*\d+(?:\.\d+)?\s*(?:ms|s|h|%|hours?|seconds?|minutes?|MB|KB)\b")
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}(?:T[\d:]+Z?)?\b|\b\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}\b")
BT = re.compile(r"`[^`]+`")
PATH = re.compile(r"(?:[\w.<>-]+/)+[\w.<>-]*|\b[\w-]+\.(?:py|md|json|yaml|yml|toml|txt)\b(?::\d+(?:-\d+)?)?")
NUM = re.compile(r"\b\d+(?:\.\d+)?\b")
VAG = re.compile(r"\b(appropriate(?:ly)?|as needed|properly|adequate(?:ly)?|should consider|might|various|etc\.?|best practices?)\b", re.I)
SR = {}
for k in "ABC":
    cnt = dict(thr=0, date=0, bt=0, path=0, num=0, vague=0)
    excluded = 0
    seen_h2 = False
    for n, ln, f in lines_with_fence(texts[k]):
        s = ln.strip()
        if f is False and s.startswith("## "):
            seen_h2 = True
        if f is None or not s or s.startswith("#") or re.match(r"^\|?[\s:|-]+\|?$", s) or not seen_h2:
            excluded += 1
            continue
        s = IDS.sub(" ", s)
        s = re.sub(r"^(?:[-*]\s+|\d+\.\s+)", "", s)
        for key, rx in (("thr", THR), ("date", DATE), ("bt", BT), ("path", PATH), ("num", NUM)):
            cnt[key] += len(rx.findall(s))
            s = rx.sub(" ", s)
        cnt["vague"] += len(VAG.findall(ln))
    conc = cnt["thr"] + cnt["date"] + cnt["bt"] + cnt["path"] + cnt["num"]
    SR[k] = Decimal(conc) / Decimal(conc + cnt["vague"])
    print("-- variant %s: thresholds %d, dates %d, backtick entities %d, bare paths %d, numbers %d => concrete %d; vague %d; excluded lines %d; SR %.3f" % (k, cnt["thr"], cnt["date"], cnt["bt"], cnt["path"], cnt["num"], conc, cnt["vague"], excluded, SR[k]))

# ---------------- DC ----------------
print("\n=== DC: dependency completeness ===")
IDRX = re.compile(r"\b(?:FR-\d{1,3}|T-\d{1,3}|NG-\d{1,2}|Q-\d{1,2}|R-\d{1,2})\b")
DEFRX = re.compile(r"^\s*(?:\d+\.\s*|[-*]\s*|\|\s*)?\**\s*(FR-\d{1,3}|T-\d{1,3}|NG-\d{1,2}|Q-\d{1,2}|R-\d{1,2})\b")
SECRX = re.compile(r"\b[Ss]ection\s+(?:\"([^\"]{3,80})\"|`([^`]{3,80})`|([A-Z][a-z]+))")
SEERX = re.compile(r"\b[Ss]ee\s+(?:also\s+)?(?:`#+\s*([^`]+)`|\"([^\"]{3,80})\")")
FILEHINT = re.compile(r"[\w.<>-]+/[\w./<>-]+|\b[\w-]+\.(?:py|md|json|yaml|yml|toml|txt)\b")
DC = {}
for k in "ABC":
    defs, heads, refs, secrefs = set(), [], [], []
    for n, ln, f in lines_with_fence(texts[k]):
        if f is None:
            continue
        hm = re.match(r"^(#{1,6})\s+(.*)$", ln) if f is False else None
        if hm:
            heads.append(hm.group(2).lower())
            defs.update(IDRX.findall(hm.group(2)))
            continue
        dm = DEFRX.match(ln)
        skip_first = None
        if dm:
            defs.add(dm.group(1))
            skip_first = dm.start(1)
        for m in IDRX.finditer(ln):
            if skip_first is not None and m.start() == skip_first:
                continue
            refs.append((n, m.group(0)))
        for m in SECRX.finditer(ln):
            secrefs.append((n, m.group(1) or m.group(2) or m.group(3), ln))
        for m in SEERX.finditer(ln):
            secrefs.append((n, m.group(1) or m.group(2), ln))
    res_id = [r for r in refs if r[1] in defs]
    unres_id = [r for r in refs if r[1] not in defs]
    sec_res, sec_unres, sec_ext = [], [], []
    for n, tgt, ln in secrefs:
        t = tgt.strip().lstrip("#").strip().lower()
        if any(t in h for h in heads):
            sec_res.append((n, tgt))
        elif FILEHINT.search(ln):
            sec_ext.append((n, tgt))
        else:
            sec_unres.append((n, tgt))
    total = len(refs) + len(sec_res) + len(sec_unres)
    resolved = len(res_id) + len(sec_res)
    DC[k] = Decimal(resolved) / Decimal(total) if total else Decimal(1)
    print("-- variant %s: defined ids %d; id refs %d (resolved %d); section/see refs %d (resolved %d, external-excluded %d, unresolved %d); DC %d/%d = %.3f" % (
        k, len(defs), len(refs), len(res_id), len(secrefs), len(sec_res), len(sec_ext), len(sec_unres), resolved, total, DC[k]))
    print("   unresolved id refs: %s" % ([("L%d" % n, r) for n, r in unres_id] or "none"))
    print("   unresolved section/see refs: %s" % ([("L%d" % n, t) for n, t in sec_unres] or "none"))
    print("   external-excluded section refs: %s" % ([("L%d" % n, t) for n, t in sec_ext] or "none"))

# ---------------- SC ----------------
print("\n=== SC: section coverage ===")
h2 = {}
for k in "ABC":
    h2[k] = [ln for n, ln, f in lines_with_fence(texts[k]) if f is False and ln.startswith("## ")]
mx = max(len(v) for v in h2.values())
SC = {}
for k in "ABC":
    SC[k] = Decimal(len(h2[k])) / Decimal(mx)
    print("-- variant %s: H2 %d / max %d = %.3f" % (k, len(h2[k]), mx, SC[k]))
    for h in h2[k]:
        print("     " + h)

# ---------------- scores ----------------
q3 = lambda d: d.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
print("\n=== SCORES ===")
print("| Metric | Weight | A | B | C |")
print("|---|---|---|---|---|")
for name, d in (("RC requirement coverage", RC), ("IC internal consistency", IC), ("SR specificity ratio", SR), ("DC dependency completeness", DC), ("SC section coverage", SC)):
    key = name.split()[0]
    print("| %s | %s | %s | %s | %s |" % (name, W[key], q3(d["A"]), q3(d["B"]), q3(d["C"])))
Q = {k: sum(W[m] * d[k] for m, d in (("RC", RC), ("IC", IC), ("SR", SR), ("DC", DC), ("SC", SC))) for k in "ABC"}
print("| **QUANT** | 1.00 | %s | %s | %s |" % (q3(Q["A"]), q3(Q["B"]), q3(Q["C"])))
print("QUANT_A=%s QUANT_B=%s QUANT_C=%s" % (q3(Q["A"]), q3(Q["B"]), q3(Q["C"])))
```

## Determinism check

The script was run twice in memory (`uv run python -I - < quant.py`). Both runs printed identical output: `cmp` reported no difference and both outputs have SHA-256 `e72b3225344dd6dab8016e52d0f47e9d751cd83350b98d2b7cbc2f8871cb3124`. Both runs ended with QUANT_A=0.886 QUANT_B=0.873 QUANT_C=0.842.
