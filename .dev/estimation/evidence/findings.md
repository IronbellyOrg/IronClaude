# Findings of the claim-estimate evidence phase

This file reports what the dataset of snapshot `4ee616f7a807` says about how long finished claims took and how the recorded claim estimates relate to that time. It is evidence for Clay, not a decision. Nothing here chooses an owner value: thresholds, floors, the interruption bound and the allowance are shown as illustrations from `policy.json`, side by side.

Every number in this file was written by `.dev/estimation/tools/findings_figures.py` from the snapshot files and the local scout files, and saved in `.dev/estimation/evidence/findings-figures.json`; this text is filled in from that file by the same script, and a machine check fails on any number that the saved figures do not hold.

```text
uv run python -I .dev/estimation/tools/findings_figures.py figures
uv run python -I .dev/estimation/tools/findings_figures.py render
uv run python -I .dev/estimation/tools/findings_figures.py check
```

## Scope and how to read the figures

- Population: the records of the snapshot, public and non-public. Every class figure in this file uses the public records only. Non-public repositories appear only as counts, listed next with their n.
  - Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
  - Records of non-public repositories, held back so that no per-record figure of them is stored here: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
- The raw pages were captured on 2026-11-30.
- The sample of scout and summary files is local to this checkout. It holds only the issues whose claim or creation ran from this checkout, so it is not a sample of all claims.
- Every figure states n (the number of records behind it), the file or table it was computed from, and its thin status at the illustration floors 5, 10 and 15, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. For a count of a set of records, and for a figure computed over a set (a median, a sum), n is the size of that set. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is 2 or less, and no quantile is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
- Idle thresholds (300, 900, 1800 seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time. Elapsed hours are wall-clock time, an upper bound of effort, never effort.
- p25, p50 and p75 are the quarter point, the median and the three-quarter point of the sorted values, by the nearest-rank rule. UNVERIFIED means that this host could not check the item, with the command tried recorded in the survey. A claim is "completed" when its issue was closed as completed and it carries a claim comment.

Checks that the inputs are the ones the manifest names:

- The raw pages the snapshot was built from (`dataset/4af79006e845/raw/`) match the hash in the manifest: yes.
- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes.
- Rendering `table-report.md` from `table.json` gives the stored file byte for byte: yes.
- The issue list of the snapshot the source survey counted (`4af79006e845`) equals the issue list of this snapshot: yes.

## Records with authoritative active hours

Authoritative active hours exist only where session transcripts cover the whole window from the start to the end of the claim. Coverage is complete when the attributed sessions reach from within the smallest idle threshold of the start to within the same threshold of the end. It is partial when sessions cover only some of the window, and unavailable when there are none. Partial and unavailable records keep no active hours; no elapsed time, zero or session lifetime is put in their place. Transcripts exist only for work done on this host and kept on it, so the records with active hours are a recent, host-specific subset and not a random sample of all claims.

Source: `dataset/4ee616f7a807/dataset.jsonl`, field `active_coverage`, over the public records.

| Transcript coverage | n records | n public records | Percent of public records | Thin status of n records (floors 5, 10 and 15) | Thin status of n public records (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- |
| complete | 7 | 55 | 12.7 | thin at 10, 15 | not thin |
| partial | 16 | 55 | 29.1 | not thin | not thin |
| unavailable | 32 | 55 | 58.2 | not thin | not thin |

- Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
- Public records with elapsed time only (no authoritative active hours): 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
- Public records with elapsed hours at the merge end: 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
- Public records with elapsed hours at the close end: 55. n 55; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
- Non-public repositories, counts only, records with complete coverage: 0 of 7; partial: 1 of 7; unavailable: 6 of 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.

## Recorded complexity against the scout's first guess

The scout is the first lookup worker of a claim. Its first guess of complexity is written before the accuracy worker writes the recorded word in the summary. Equality between the two is consistent with anchoring on the scout's guess, but it does not prove it: the summary worker reads the scout, and the two may agree because the issue is plainly simple or plainly complex.

The sample is local to this checkout.

- Scout files present: 45. n 45; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
- Claim scouts: 24 of 45 scout files. n 45; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
- Claim scouts that carry a first guess of complexity: 24 of 24 claim scouts. n 24; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
- Summary files present: 25. n 25; source .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.
- Issues with both a first guess and a summary word: 24 of 24 claim scouts that carry a first guess. n 24; source .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.

Source: `.dev/issues/*/scout.md` and `.dev/issues/*/issue-summary.md` of this checkout, and `dataset/4ee616f7a807/dataset.jsonl` for the claim comment word.

| Comparison | n | Equal | Percent equal | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| Summary complexity equals scout first guess, all pairs | 24 | 23 | 95.8 | not thin |
| Summary complexity equals scout first guess, throwaway live checks | 14 | 14 | 100.0 | thin at 15 |
| Summary complexity equals scout first guess, other claims | 10 | 9 | 90.0 | thin at 15 |
| Claim comment word (dataset) equals scout first guess | 7 | 6 | 85.7 | thin at 10, 15 |
| Claim comment word (dataset) equals summary word | 7 | 7 | 100.0 | thin at 10, 15 |

- A claim is a throwaway live check when its scout or summary names the test folder of the live checks or the word throwaway: 14 of 24 issues with both files. n 24; source .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.

## Recorded estimates against the claim-to-close wall-clock time

An estimate above the wall-clock window cannot be elapsed working time of that window, but only if these assumptions hold. They are assumptions, not findings:

- There was no unrecorded work before the window starts. The first window starts at the claim comment. The third window starts at the earliest known start (claim comment, first commit of a linked pull request or first attributed session event) and so allows for work before the claim.
- The hours meant elapsed agent working time and not human-equivalent time. If a claim estimate means human-equivalent hours, the comparison is between two different quantities.
- The end of the window (the close of the issue, or the merge of the last linked pull request) marks the end of the work. Close can lag the work, and an issue can be closed long after its pull request merged.
- Parallel agents break the bound only for summed agent-hours, never for the union of active time. The wall-clock window is a union, so it is the right bound for the union.
- The first claim comment holds the estimate. A re-claim or an edit is not followed.

Source: `dataset/4ee616f7a807/dataset.jsonl`, fields `claim_estimate_hours`, `claim_created_at`, `start_at`, `closed_at`, `end_at`, `end_kind`; counted in whole seconds (an estimate is above the window when its seconds are more).

| Window | Recorded complexity | n with a window | Estimate above the window | Percent | Estimate above twice the window | Thin status of n with a window (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- |
| claim comment to the close of the issue | simple | 10 | 4 | 40.0 | 3 | thin at 15 |
| claim comment to the close of the issue | medium | 19 | 10 | 52.6 | 5 | not thin |
| claim comment to the close of the issue | complex | 26 | 15 | 57.7 | 8 | not thin |
| claim comment to the close of the issue | all | 55 | 29 | 52.7 | 16 | not thin |
| claim comment to the merge of the last linked pull request | simple | 5 | 0 | 0.0 | 0 | thin at 10, 15 |
| claim comment to the merge of the last linked pull request | medium | 19 | 9 | 47.4 | 5 | not thin |
| claim comment to the merge of the last linked pull request | complex | 24 | 16 | 66.7 | 11 | not thin |
| claim comment to the merge of the last linked pull request | all | 48 | 25 | 52.1 | 16 | not thin |
| earliest known start to the clock end | simple | 8 | 2 | 25.0 | 1 | thin at 10, 15 |
| earliest known start to the clock end | medium | 19 | 9 | 47.4 | 5 | not thin |
| earliest known start to the clock end | complex | 26 | 17 | 65.4 | 12 | not thin |
| earliest known start to the clock end | all | 53 | 28 | 52.8 | 18 | not thin |

- claim comment to the close of the issue: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 0 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- claim comment to the merge of the last linked pull request: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 7 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- earliest known start to the clock end: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 2 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

- Cross-check: the dataset flag `estimate-exceeds-wallclock` (claim comment to close) is set on 29 of 55 records. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Cross-check: this count of the same window is 29 of 55 records with a window. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Records whose start is before their claim comment (flag `pre-claim`): 20 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Claim comments that were edited: 1 of 55; claims that were claimed again: 1 of 55. The first claim comment is the one read. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

## How recorded estimates cluster

The table shows which hour values were recorded and how often. It shows the clustering only; it does not show why a value was chosen.

- Records that hold a range instead of a number, not in the table: 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Distinct estimate values among the numeric estimates: 17. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

Source: `dataset/4ee616f7a807/dataset.jsonl`, field `claim_estimate_hours`.

| Estimate (hours) | n records | Recorded simple | Recorded medium | Recorded complex | Other or none | Thin status of n records (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- |
| 0.5 | 2 | 2 | 0 | 0 | 0 | n only |
| 2 | 3 | 3 | 0 | 0 | 0 | thin at 5, 10, 15 |
| 3 | 6 | 5 | 0 | 1 | 0 | thin at 10, 15 |
| 6 | 4 | 0 | 4 | 0 | 0 | thin at 5, 10, 15 |
| 8 | 11 | 0 | 11 | 0 | 0 | thin at 15 |
| 10 | 1 | 0 | 0 | 1 | 0 | n only |
| 12 | 7 | 0 | 4 | 3 | 0 | thin at 10, 15 |
| 14 | 1 | 0 | 0 | 1 | 0 | n only |
| 18 | 4 | 0 | 0 | 4 | 0 | thin at 5, 10, 15 |
| 20 | 2 | 0 | 0 | 2 | 0 | n only |
| 24 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
| 30 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
| 32 | 1 | 0 | 0 | 1 | 0 | n only |
| 38 | 1 | 0 | 0 | 1 | 0 | n only |
| 40 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
| 48 | 2 | 0 | 0 | 2 | 0 | n only |
| 56 | 1 | 0 | 0 | 1 | 0 | n only |

- The most common value is 8 hours, 11 of 55 numeric estimates (20.0 percent). n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
- Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Recorded complex: 13 distinct values, 3, 10, 12, 14, 18, 20, 24, 30, 32, 38, 40, 48, 56 hours. n 26; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

## Features at the 16-hour line

The 16-hour line is today's launch rule. It is shown as a fact of that rule, not as a proposal. The cutoff is an owner decision (O-10, the cutoff of the launch rule). Only records whose GitHub issue type is Feature are counted as features. The measured side of the two-sided table is the union of active hours at each idle threshold, which exists only for features with complete coverage; where no feature qualifies the table says that it cannot be filled. Elapsed hours are an upper bound of effort and are shown beside it, labelled so, for the features that have both numbers.

- Records whose issue type is Feature: 19 of 55 public records. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Public records with no issue type, which cannot be told apart as features and are not in these tables: 25 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Features with a numeric estimate: 19 of 19 features. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Features with an estimate at or under 16 hours: 11 of 19 (57.9 percent); over 16 hours: 8 of 19. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

Source: `dataset/4ee616f7a807/dataset.jsonl`, features with a numeric estimate, split by the recorded complexity word.

| Recorded complexity word (features) | Estimate at or under 16 hours | Estimate over 16 hours | n | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| simple | 2 | 0 | 2 | n only |
| medium | 6 | 0 | 6 | thin at 10, 15 |
| complex | 3 | 8 | 11 | thin at 15 |

- The word and the hours disagree when a feature is recorded complex with an estimate at or under 16 hours, or recorded simple or medium with an estimate over 16 hours: 3 of 19 features (15.8 percent). n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Simple or medium features with an estimate over 16 hours: 0 of 8 simple and medium features; the largest estimate of a simple or medium feature is 12 hours. n 8; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

Two-sided tables at the 16-hour line, estimate side against measured side (the union of active hours at each idle threshold).

- Features with authoritative active hours: 3 of 19 features. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 300 s.

| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
| estimate over 16 hours | 2 | 0 | 3 | thin at 5, 10, 15 |

Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 900 s.

| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
| estimate over 16 hours | 2 | 0 | 3 | thin at 5, 10, 15 |

Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 1800 s.

| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
| estimate over 16 hours | 1 | 1 | 3 | thin at 5, 10, 15 |

- The other 16 of the 19 features have no authoritative active hours, so their measured side cannot be filled at any idle threshold and they are not in the two-sided tables above. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

- The features with authoritative active hours, one row each: 3. n 3; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.

Source: `dataset/4ee616f7a807/dataset.jsonl`, the features with authoritative active hours.

| Recorded word | Estimate (hours) | Elapsed hours, start to clock end | Active hours, idle 300 s | Active hours, idle 900 s | Active hours, idle 1800 s | n (features in this table) | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| complex | 40 | 27.947 | 14.372 | 15.566 | 16.419 | 3 | thin at 5, 10, 15 |
| medium | 8 | 4.567 | 3.479 | 4.054 | 4.534 | 3 | thin at 5, 10, 15 |
| complex | 18 | 21.561 | 4.861 | 6.737 | 7.339 | 3 | thin at 5, 10, 15 |

Estimate side against elapsed hours, for the features that have both numbers (elapsed hours are an upper bound):

Source: `dataset/4ee616f7a807/dataset.jsonl`, features that have an estimate and elapsed hours at merge (an upper bound of effort, not effort).

| Estimate side \ elapsed hours at merge | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| estimate at or under 16 hours | 9 | 2 | 18 | not thin |
| estimate over 16 hours | 1 | 6 | 18 | not thin |

Source: `dataset/4ee616f7a807/dataset.jsonl`, features that have an estimate and elapsed hours at close (an upper bound of effort, not effort).

| Estimate side \ elapsed hours at close | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| estimate at or under 16 hours | 9 | 2 | 19 | not thin |
| estimate over 16 hours | 2 | 6 | 19 | not thin |

## Comparison with the figures the debate advocates quoted

The evidence section (the third section) of the merged requirements quotes figures counted on 2026-11-28 by the debate advocates. Each quoted figure that this snapshot can recount is listed with its new value and whether it matches. A difference is listed and not hidden. 82 lines were listed: 19 match, 2 give the same finding on a larger population, 42 differ, 10 have no like-for-like quoted counterpart and 9 could not be recounted. n 82; source .dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md (the quoted figures) and the comparison table below; thin status at the floors 5, 10 and 15: not thin. The new value of each line comes from the file named in the Source column; the quoted values are read from the third section of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (each phrase is searched in that file before it is used).

The recount covers 55 completed claims; the quoted figures count the claims known on the day they were written. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin. The raw pages were captured on 2026-11-30. 7 of the 198 closed issues were closed after the day of the quoted counts (2026-11-28). n 198; source dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json; thin status at the floors 5, 10 and 15: not thin. A larger population explains a larger count. A difference that it cannot explain is a difference of definition or of data, and the Note column names the cause when it is known. The first column is the identifier of the row of the quoted evidence table that the figure comes from (for example E-5 is the row about the scout's guess). The matches column reads: yes (same text), same finding (the counts differ because the population grew, but the statement holds), no (different value), not comparable (the quote and the recount count different things) or not recounted (this step cannot recount it; the reason is given).

Source: the Source column of the table; n is the number of records the new figure counts or takes a share of.

| Quoted figure | What | Quoted value | New value | Matches | n of the new figure | Thin status of n of the new figure (floors 5, 10 and 15) | Source | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-1 | closed issues | 191 | 198 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | completed | 109 | 116 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | not planned | 81 | 81 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | duplicate | 1 | 1 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | issue type Feature | 45 | 46 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | issue type Bug | 13 | 14 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | issue type Task | 3 | 4 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | issue type Test | 3 | 3 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | issue type no type | 127 | 131 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-1 | issue type carry a type | 64 | 67 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-2 | closed issues with the Complexity field set (stored value, any time) | 73 | 79 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json | the dataset keeps the create-time value only when the timeline proves it |
| E-2 | of them completed | 46 | 52 | no | 79 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-2 | completed claims whose create-time field is proven by the timeline | - | 15 | not comparable | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl | no quoted figure of this kind |
| E-3 | closed issues carrying a claim comment | 87 | 79 | not comparable | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/index/index.json | the quoted count is over issues of every state; open issues are not in the raw pages |
| E-3 | date of the first claim comment | 2026-11-04 | 2026-11-04 | yes | 81 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/comments/*.json |  |
| E-4 | completed claims (population) | 51 | 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl | claims closed after the quoted count are included |
| E-4 | first claim comment says complex | 24 | 26 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-4 | first claim comment says medium | 19 | 19 | yes | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-4 | first claim comment says simple | 8 | 10 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-4 | claim comments edited (the quote says one) | 1 | 1 | yes | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-5 | claims where both files parse | 24 | 24 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
| E-5 | summary equals scout | 23 | 23 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
| E-5 | issues where they differ | 512 | 512 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
| E-5 | throwaway live checks | 14 | 14 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
| E-5 | other claims | 10 | 10 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
| E-5 | other claims where summary equals scout | 9 | 9 | yes | 10 | thin at 15 | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
| E-6 | completed claims recorded complex | 24 | 26 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-6 | of them with an estimate at or under 16 hours | 5 | 6 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-6 | issue and hours of those claims | 390 10, 512 12, 571 3, 638 14, 826 12 | 390 10, 512 12, 571 3, 638 14, 826 12, 879 12 | no | 6 | thin at 10, 15 | dataset/4ee616f7a807/dataset.jsonl |  |
| E-7 | completed claims that carry the field (stored value, any time) | 30 | 33 | no | 33 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-7 | field and claim disagree | 8 | 7 | no | 33 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-7 | of those, claim rated higher | 7 | 7 | yes | 7 | thin at 10, 15 | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
| E-7 | same, with the field proven at create by the timeline: carry the field | - | 15 | not comparable | 15 | not thin | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
| E-7 | same, proven: disagree | - | 4 | not comparable | 15 | not thin | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
| E-7 | same, proven: of those, claim rated higher | - | 4 | not comparable | 4 | thin at 5, 10, 15 | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
| E-7 | hours from claim to close of the claim for issue 504 | 4.3 | 4.3 | yes | 1 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
| E-7 | hours from claim to close of the claim for issue 764 | 1.8 | 1.8 | yes | 1 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
| E-8 | simple: claims; smallest to largest estimate (hours) | 26; 0.1 to 4 | 10; 0.5 to 3 | not comparable | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
| E-8 | medium: claims; smallest to largest estimate (hours) | 24; 6 to 16 | 19; 6 to 12 | not comparable | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
| E-8 | complex: claims; smallest to largest estimate (hours) | 35; 3 to 56 | 26; 3 to 56 | not comparable | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
| E-8 | completed simple or medium claims with an estimate above 12 hours | 0 | 0 | yes | 29 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-9 | medium estimates (n) | 18 | 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-9 | distinct medium values | 6, 8, 12 | 6, 8, 12 | yes | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-9 | medium estimates that are exactly 8 | 10 | 11 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-10 | estimate above claim-to-close time, all | 28 of 51 | 29 of 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-10 | same, recorded complex | 14 of 24 | 15 of 26 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-10 | same, recorded medium | 10 of 18 | 10 of 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-10 | same, recorded simple | 4 of 9 | 4 of 10 | no | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl |  |
| E-10 | same, claim to last linked merge | 28 of 46 | 25 of 48 | no | 48 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-10 | estimate above twice the claim-to-close time | 15 of 51 | 16 of 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-10 | the count without two scratch probes | - | - | not recounted | - | - | - | the probes are named by hand in the quote; no rule here selects them |
| E-11 | claim-to-close hours, complex | p50 16.2, p25 8.7, p75 43.8, max 373.1, n 24 | p50 16.2, p25 8.7, p75 43.8, max 373.1, n 26 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-11 | claim-to-close hours, medium | p50 8.0, p25 3.9, p75 13.6, n 18 | p50 8.7, p25 3.9, p75 15.9, n 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-11 | claim-to-close hours, simple | p50 2.0, p25 0.6, p75 10.5, n 9 | p50 6.5, p25 0.6, p75 10.5, n 10 | no | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl |  |
| E-11 | the two issues closed together, long after their claims: seconds apart; days after their claims | 2; 10 | 2; 9.9, 10.0 | no | 2 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
| E-12 | claims linked through a closing reference | 25 | 29 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-12 | claims linked through a branch named for the issue | 40 | 44 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-12 | claims linked through a closing keyword in the body | 24 | 29 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-12 | claims linked by at least one channel | 46 | 50 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-12 | merged pull requests listed in the raw index | 567 | 580 | no | 580 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/index/index.json | the quote counts since a date the raw index does not state |
| E-13 | session transcript files on this host (the quote counts by modification time) | 130 | 311 | no | 311 | not thin | local/4af79006e845/transcript-coverage.json (never committed) | different counting method; not reconciled |
| E-13 | issues with at least one attributed session (quote: attribution unverified) | - | 40 | not comparable | 40 | not thin | local/4af79006e845/transcript-coverage.json (never committed) |  |
| E-13 | claims made on or after the quoted oldest transcript date | 29 | 33 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-14 | summary files in this checkout | 25 or 24 | 25 | same finding | 25 | not thin | .dev/issues/*/issue-summary.md | the quoted counts differ from each other; the new count equals one of them |
| E-16 | linked claims (population) | 46 | 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-16 | claims with two or more top folders, all paths | 46 of 46 | 50 of 50 | same finding | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl | every linked claim in both counts |
| E-16 | same, `.dev/` and `.claude/` excluded | 41 of 46 | 45 of 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-17 | linked claims with a `.dev/` path | 41 of 46 | 45 of 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-17 | `.dev/` paths of all merged paths (paths counted once per claim) | 6826 of 7603 | 7105 of 7916 | no | 7916 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote does not say how paths of shared pull requests are counted |
| E-18 | completed complex claims that map to one entry (draft registry, not the quoted proxy) | 315, 361, 390, 450, 606, 838 | 450 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl | a different registry |
| E-19 | linked pull requests with 100 or more acquired paths | 17 of 58 | 17 of 63 | no | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-19 | most paths of one pull request | 2831 | 2831 | yes | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
| E-19 | linked pull requests flagged as truncated | - | 0 | not comparable | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl | no quoted figure of this kind |
| E-23 | binary floating point sum of 4.4, 5.7, 5.3 and 0.6 | 16.000000000000004 | 16.000000000000004 | yes | 4 | thin at 5, 10, 15 | .dev/estimation/tools/findings_figures.py |  |
| E-12 | merged pull requests that carry a closing-issue reference | - | - | not recounted | - | - | - | needs GitHub's own link records; this step runs no GitHub call |
| E-15 | counts of tracked files under three folders | - | - | not recounted | - | - | - | repository file counts, not claim-time figures |
| E-20 | edit history of one issue | - | - | not recounted | - | - | - | read through GitHub; this step runs no GitHub call |
| E-21 | readers of the hours line in code | - | - | not recounted | - | - | - | a code search, not a dataset figure |
| E-22 | size labels of the repository | - | - | not recounted | - | - | - | the repository label list is not in the raw pages, which hold closed issues only |
| E-24 | subagent documentation | - | - | not recounted | - | - | - | a web page of another product; this step has no network |
| E-25 | a review comment on one open issue | - | - | not recounted | - | - | - | open issues are not in the raw pages |
| E-26 | files that restate the launch rule | - | - | not recounted | - | - | - | a text search of files, not a dataset figure |

## How projected time varies with complexity

This section gives, for each class, the per-class figures and the step ratios of `table-report.md`. Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", and `dataset/4ee616f7a807/table.json`, which is computed from `dataset/4ee616f7a807/dataset.jsonl`. The class tables below are built from `table.json`, and the generator fails if the n, p50, p75, lower class, n of lower class or ratio of any row differs from the same row of `table-report.md`, so the figures and ratios equal the report. Each row has three thin statuses at the floors 5, 10 and 15, each computed from the n beside it: the status of n (the class) covers the p50 and the p75, the status of n of lower class covers that n, and the status of n of ratio, the smaller of the two n, covers the ratio. A ratio is thin at a floor when the smaller of its two n is below it.

A step ratio is the p50 of a class divided by the p50 of the next-lower complexity class of the same issue type. It is a ratio of two small samples, and it is thin when the smaller of the two n is below a floor. The summary of how many step ratios sit at each thin status:

Source: `dataset/4ee616f7a807/table.json` (field `ratios` of each class key), summarised by thin status.

| Class key | Figure | n step ratios | Count n only | Count thin at 5, 10, 15 | Count thin at 10, 15 | Count thin at 15 | Count not thin | Thin status of n step ratios (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| issue type plus recorded complexity word | elapsed hours at merge | 9 | 4 | 1 | 3 | 0 | 1 | thin at 10, 15 |
| issue type plus recorded complexity word | elapsed hours at close | 9 | 3 | 1 | 3 | 1 | 1 | thin at 10, 15 |
| issue type plus recorded complexity word | active hours, idle 300 s | 9 | 8 | 1 | 0 | 0 | 0 | thin at 10, 15 |
| issue type plus recorded complexity word | active hours, idle 900 s | 9 | 8 | 1 | 0 | 0 | 0 | thin at 10, 15 |
| issue type plus recorded complexity word | active hours, idle 1800 s | 9 | 8 | 1 | 0 | 0 | 0 | thin at 10, 15 |
| issue type plus complex or not complex | elapsed hours at merge | 4 | 1 | 1 | 1 | 1 | 0 | thin at 5, 10, 15 |
| issue type plus complex or not complex | elapsed hours at close | 4 | 1 | 1 | 1 | 1 | 0 | thin at 5, 10, 15 |
| issue type plus complex or not complex | active hours, idle 300 s | 4 | 4 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |
| issue type plus complex or not complex | active hours, idle 900 s | 4 | 4 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |
| issue type plus complex or not complex | active hours, idle 1800 s | 4 | 4 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |

Classes with too few records to say anything about the figure (n of 2 or less, printed as n only):

Source: `dataset/4ee616f7a807/table.json`, the n of each class and measure.

| Class key | Class | Measure | n | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| issue type plus recorded complexity word | Bug / simple | active hours (complete coverage) | 0 | n only |
| issue type plus recorded complexity word | Bug / medium | active hours (complete coverage) | 1 | n only |
| issue type plus recorded complexity word | Bug / complex | active hours (complete coverage) | 1 | n only |
| issue type plus recorded complexity word | Feature / simple | active hours (complete coverage) | 0 | n only |
| issue type plus recorded complexity word | Feature / medium | active hours (complete coverage) | 1 | n only |
| issue type plus recorded complexity word | Feature / complex | active hours (complete coverage) | 2 | n only |
| issue type plus recorded complexity word | Task / simple | active hours (complete coverage) | 0 | n only |
| issue type plus recorded complexity word | Task / medium | active hours (complete coverage) | 0 | n only |
| issue type plus recorded complexity word | no type / simple | active hours (complete coverage) | 0 | n only |
| issue type plus recorded complexity word | no type / medium | active hours (complete coverage) | 1 | n only |
| issue type plus recorded complexity word | no type / complex | active hours (complete coverage) | 1 | n only |
| issue type plus recorded complexity word | all types / simple | active hours (complete coverage) | 0 | n only |
| issue type plus recorded complexity word | Bug / simple | elapsed hours at merge | 1 | n only |
| issue type plus recorded complexity word | Feature / simple | elapsed hours at merge | 2 | n only |
| issue type plus recorded complexity word | Task / simple | elapsed hours at merge | 2 | n only |
| issue type plus recorded complexity word | Task / medium | elapsed hours at merge | 1 | n only |
| issue type plus recorded complexity word | no type / simple | elapsed hours at merge | 0 | n only |
| issue type plus recorded complexity word | Bug / simple | elapsed hours at close | 1 | n only |
| issue type plus recorded complexity word | Feature / simple | elapsed hours at close | 2 | n only |
| issue type plus recorded complexity word | Task / simple | elapsed hours at close | 2 | n only |
| issue type plus recorded complexity word | Task / medium | elapsed hours at close | 1 | n only |
| issue type plus complex or not complex | Bug / not-complex | active hours (complete coverage) | 1 | n only |
| issue type plus complex or not complex | Bug / complex | active hours (complete coverage) | 1 | n only |
| issue type plus complex or not complex | Feature / not-complex | active hours (complete coverage) | 0 | n only |
| issue type plus complex or not complex | Feature / no-paths | active hours (complete coverage) | 0 | n only |
| issue type plus complex or not complex | Task / complex | active hours (complete coverage) | 0 | n only |
| issue type plus complex or not complex | no type / not-complex | active hours (complete coverage) | 0 | n only |
| issue type plus complex or not complex | no type / complex | active hours (complete coverage) | 1 | n only |
| issue type plus complex or not complex | no type / no-paths | active hours (complete coverage) | 1 | n only |
| issue type plus complex or not complex | all types / not-complex | active hours (complete coverage) | 1 | n only |
| issue type plus complex or not complex | Feature / not-complex | elapsed hours at merge | 2 | n only |
| issue type plus complex or not complex | Feature / no-paths | elapsed hours at merge | 0 | n only |
| issue type plus complex or not complex | no type / no-paths | elapsed hours at merge | 0 | n only |
| issue type plus complex or not complex | Feature / not-complex | elapsed hours at close | 2 | n only |
| issue type plus complex or not complex | Feature / no-paths | elapsed hours at close | 1 | n only |

The full per-class figures follow. Each row holds n of the class with its thin status at the floors 5, 10 and 15 (the status covers the p50 and p75 beside it), the lower class with its n and thin status, and n of the ratio, the smaller of the two n, with its thin status (the status covers the ratio). A dash means the class has no lower class.

### issue type plus recorded complexity word

#### Bug

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 1 | n only | n only | n only | - | - | - | - | - | - |
| simple | elapsed hours at close | 1 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| medium | elapsed hours at merge | 4 | thin at 5, 10, 15 | 15.928 | 35.773 | simple | 1 | n only | 1 | n only | n only |
| medium | elapsed hours at close | 4 | thin at 5, 10, 15 | 15.929 | 36.931 | simple | 1 | n only | 1 | n only | n only |
| medium | active hours, idle 300 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 900 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 1800 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 10.651 | 10.651 | medium | 4 | thin at 5, 10, 15 | 3 | 0.669 | thin at 5, 10, 15 |
| complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 14.755 | 14.755 | medium | 4 | thin at 5, 10, 15 | 3 | 0.926 | thin at 5, 10, 15 |
| complex | active hours, idle 300 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 900 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 1800 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |

#### Feature

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 2 | n only | n only | n only | - | - | - | - | - | - |
| simple | elapsed hours at close | 2 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| medium | elapsed hours at merge | 6 | thin at 10, 15 | 5.674 | 8.681 | simple | 2 | n only | 2 | n only | n only |
| medium | elapsed hours at close | 6 | thin at 10, 15 | 8.681 | 10.464 | simple | 2 | n only | 2 | n only | n only |
| medium | active hours, idle 300 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 900 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 1800 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| complex | elapsed hours at merge | 10 | thin at 15 | 19.551 | 24.731 | medium | 6 | thin at 10, 15 | 6 | 3.445 | thin at 10, 15 |
| complex | elapsed hours at close | 11 | thin at 15 | 16.378 | 24.261 | medium | 6 | thin at 10, 15 | 6 | 1.887 | thin at 10, 15 |
| complex | active hours, idle 300 s | 2 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 900 s | 2 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 1800 s | 2 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |

#### Task

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 2 | n only | n only | n only | - | - | - | - | - | - |
| simple | elapsed hours at close | 2 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| medium | elapsed hours at merge | 1 | n only | n only | n only | simple | 2 | n only | 1 | n only | n only |
| medium | elapsed hours at close | 1 | n only | n only | n only | simple | 2 | n only | 1 | n only | n only |
| medium | active hours, idle 300 s | 0 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 900 s | 0 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 1800 s | 0 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |

#### no type

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | elapsed hours at close | 5 | thin at 10, 15 | 0.880 | 0.880 | - | - | - | - | - | - |
| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| medium | elapsed hours at merge | 8 | thin at 10, 15 | 8.128 | 11.188 | simple | 0 | n only | 0 | n only | n only |
| medium | elapsed hours at close | 8 | thin at 10, 15 | 8.128 | 13.761 | simple | 5 | thin at 10, 15 | 5 | 9.239 | thin at 10, 15 |
| medium | active hours, idle 300 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 900 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 1800 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
| complex | elapsed hours at merge | 11 | thin at 15 | 12.732 | 21.577 | medium | 8 | thin at 10, 15 | 8 | 1.567 | thin at 10, 15 |
| complex | elapsed hours at close | 12 | thin at 15 | 16.370 | 49.972 | medium | 8 | thin at 10, 15 | 8 | 2.014 | thin at 10, 15 |
| complex | active hours, idle 300 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 900 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 1800 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |

#### all types

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simple | elapsed hours at merge | 5 | thin at 10, 15 | 10.577 | 14.634 | - | - | - | - | - | - |
| simple | elapsed hours at close | 10 | thin at 15 | 6.664 | 10.578 | - | - | - | - | - | - |
| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| medium | elapsed hours at merge | 19 | not thin | 8.681 | 17.784 | simple | 5 | thin at 10, 15 | 5 | 0.821 | thin at 10, 15 |
| medium | elapsed hours at close | 19 | not thin | 10.464 | 17.784 | simple | 10 | thin at 15 | 10 | 1.570 | thin at 15 |
| medium | active hours, idle 300 s | 3 | thin at 5, 10, 15 | 4.284 | 4.284 | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 900 s | 3 | thin at 5, 10, 15 | 5.080 | 5.080 | simple | 0 | n only | 0 | n only | n only |
| medium | active hours, idle 1800 s | 3 | thin at 5, 10, 15 | 5.580 | 5.580 | simple | 0 | n only | 0 | n only | n only |
| complex | elapsed hours at merge | 24 | not thin | 15.301 | 24.772 | medium | 19 | not thin | 19 | 1.763 | not thin |
| complex | elapsed hours at close | 26 | not thin | 16.370 | 43.804 | medium | 19 | not thin | 19 | 1.564 | not thin |
| complex | active hours, idle 300 s | 4 | thin at 5, 10, 15 | 1.442 | 4.861 | medium | 3 | thin at 5, 10, 15 | 3 | 0.337 | thin at 5, 10, 15 |
| complex | active hours, idle 900 s | 4 | thin at 5, 10, 15 | 1.646 | 6.737 | medium | 3 | thin at 5, 10, 15 | 3 | 0.324 | thin at 5, 10, 15 |
| complex | active hours, idle 1800 s | 4 | thin at 5, 10, 15 | 1.854 | 7.339 | medium | 3 | thin at 5, 10, 15 | 3 | 0.332 | thin at 5, 10, 15 |

### issue type plus complex or not complex

#### Bug

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| not-complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 36.930 | 36.930 | - | - | - | - | - | - |
| not-complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 36.931 | 36.931 | - | - | - | - | - | - |
| not-complex | active hours, idle 300 s | 1 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 900 s | 1 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 1800 s | 1 | n only | n only | n only | - | - | - | - | - | - |
| complex | elapsed hours at merge | 5 | thin at 10, 15 | 10.651 | 24.772 | not-complex | 3 | thin at 5, 10, 15 | 3 | 0.288 | thin at 5, 10, 15 |
| complex | elapsed hours at close | 5 | thin at 10, 15 | 14.755 | 24.772 | not-complex | 3 | thin at 5, 10, 15 | 3 | 0.400 | thin at 5, 10, 15 |
| complex | active hours, idle 300 s | 1 | n only | n only | n only | not-complex | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 900 s | 1 | n only | n only | n only | not-complex | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 1800 s | 1 | n only | n only | n only | not-complex | 1 | n only | 1 | n only | n only |

#### Feature

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| not-complex | elapsed hours at merge | 2 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | elapsed hours at close | 2 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| complex | elapsed hours at merge | 16 | not thin | 15.301 | 27.293 | not-complex | 2 | n only | 2 | n only | n only |
| complex | elapsed hours at close | 16 | not thin | 15.487 | 23.191 | not-complex | 2 | n only | 2 | n only | n only |
| complex | active hours, idle 300 s | 3 | thin at 5, 10, 15 | 4.861 | 4.861 | not-complex | 0 | n only | 0 | n only | n only |
| complex | active hours, idle 900 s | 3 | thin at 5, 10, 15 | 6.737 | 6.737 | not-complex | 0 | n only | 0 | n only | n only |
| complex | active hours, idle 1800 s | 3 | thin at 5, 10, 15 | 7.339 | 7.339 | not-complex | 0 | n only | 0 | n only | n only |
| no-paths | elapsed hours at merge | 0 | n only | n only | n only | - | - | - | - | - | - |
| no-paths | elapsed hours at close | 1 | n only | n only | n only | - | - | - | - | - | - |
| no-paths | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| no-paths | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| no-paths | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |

#### Task

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 9.745 | 9.745 | - | - | - | - | - | - |
| complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 9.745 | 9.745 | - | - | - | - | - | - |
| complex | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| complex | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| complex | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |

#### no type

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| not-complex | elapsed hours at merge | 5 | thin at 10, 15 | 17.784 | 18.067 | - | - | - | - | - | - |
| not-complex | elapsed hours at close | 7 | thin at 10, 15 | 8.128 | 17.784 | - | - | - | - | - | - |
| not-complex | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
| complex | elapsed hours at merge | 14 | thin at 15 | 9.267 | 12.732 | not-complex | 5 | thin at 10, 15 | 5 | 0.521 | thin at 10, 15 |
| complex | elapsed hours at close | 14 | thin at 15 | 10.720 | 43.810 | not-complex | 7 | thin at 10, 15 | 7 | 1.319 | thin at 10, 15 |
| complex | active hours, idle 300 s | 1 | n only | n only | n only | not-complex | 0 | n only | 0 | n only | n only |
| complex | active hours, idle 900 s | 1 | n only | n only | n only | not-complex | 0 | n only | 0 | n only | n only |
| complex | active hours, idle 1800 s | 1 | n only | n only | n only | not-complex | 0 | n only | 0 | n only | n only |
| no-paths | elapsed hours at merge | 0 | n only | n only | n only | - | - | - | - | - | - |
| no-paths | elapsed hours at close | 4 | thin at 5, 10, 15 | 0.495 | 8.697 | - | - | - | - | - | - |
| no-paths | active hours, idle 300 s | 1 | n only | n only | n only | - | - | - | - | - | - |
| no-paths | active hours, idle 900 s | 1 | n only | n only | n only | - | - | - | - | - | - |
| no-paths | active hours, idle 1800 s | 1 | n only | n only | n only | - | - | - | - | - | - |

#### all types

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.

| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| not-complex | elapsed hours at merge | 10 | thin at 15 | 15.928 | 18.067 | - | - | - | - | - | - |
| not-complex | elapsed hours at close | 12 | thin at 15 | 10.464 | 27.566 | - | - | - | - | - | - |
| not-complex | active hours, idle 300 s | 1 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 900 s | 1 | n only | n only | n only | - | - | - | - | - | - |
| not-complex | active hours, idle 1800 s | 1 | n only | n only | n only | - | - | - | - | - | - |
| complex | elapsed hours at merge | 38 | not thin | 10.651 | 21.577 | not-complex | 10 | thin at 15 | 10 | 0.669 | thin at 15 |
| complex | elapsed hours at close | 38 | not thin | 13.761 | 24.261 | not-complex | 12 | thin at 15 | 12 | 1.315 | thin at 15 |
| complex | active hours, idle 300 s | 5 | thin at 10, 15 | 4.337 | 4.861 | not-complex | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 900 s | 5 | thin at 10, 15 | 5.080 | 6.737 | not-complex | 1 | n only | 1 | n only | n only |
| complex | active hours, idle 1800 s | 5 | thin at 10, 15 | 5.580 | 7.339 | not-complex | 1 | n only | 1 | n only | n only |

## Overhead on top of working time

Overhead is time outside active time. It has three components: waiting for a human reply, interruptions, and downtime between sessions. A fourth bucket, other idle time, is not overhead and is shown only beside it. Overhead is measured separately and never folded into the active-time figures. The standard allowance that a projection would add for it is an owner value (A-5, the standard allowance); this file computes an illustration and does not choose it. Source: `dataset/4ee616f7a807/table.json` and `dataset/4ee616f7a807/table-report.md` (section "Overhead on top of working time"), computed from `dataset/4ee616f7a807/dataset.jsonl`. The interruption bound used by the split is 7200 seconds, an illustration of owner value A-4.

The overhead is measured only on the public records whose coverage is complete, which are the sample of every overhead figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15. The first table pools them, in whole seconds. A share is the hours of the component divided by the active hours. The result is reported as measured: the shares are above one hundred percent because interruption gaps (gaps longer than the interruption bound) are long next to active time, and it is not smoothed. Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

Source: `dataset/4ee616f7a807/table.json` and `dataset/4ee616f7a807/dataset.jsonl`, pooled over the public records with complete coverage.

| Idle seconds | n records | Active hours (sum) | Human wait (share of active) | Interruption (share of active) | Downtime (share of active) | Overhead (share of active) | Other idle time, not overhead (share of active) | Thin status of n records (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 300 | 7 | 33.008 | 6.662 (20.2 percent) | 46.273 (140.2 percent) | 26.076 (79.0 percent) | 79.012 (239.4 percent) | 0.442 (1.3 percent) | thin at 10, 15 |
| 900 | 7 | 38.637 | 3.142 (8.1 percent) | 45.107 (116.7 percent) | 25.576 (66.2 percent) | 73.825 (191.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |
| 1800 | 7 | 42.420 | 1.701 (4.0 percent) | 43.357 (102.2 percent) | 24.984 (58.9 percent) | 70.042 (165.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |

The spread of the overhead share (overhead hours divided by active hours) over single records:

Source: `dataset/4ee616f7a807/dataset.jsonl`, one share per public record with complete coverage and active hours above zero.

| Idle seconds | n with active hours above zero | p25 | p50 | p75 | min | max | Records with overhead above active hours | Records where interruption is the largest component | Thin status of n with active hours above zero (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 300 | 7 | 0.294 | 1.547 | 3.401 | 0.279 | 36.181 | 4 | 4 | thin at 10, 15 |
| 900 | 7 | 0.127 | 1.196 | 2.184 | 0.118 | 20.710 | 4 | 4 | thin at 10, 15 |
| 1800 | 7 | 0.000 | 0.999 | 1.922 | 0.000 | 12.367 | 3 | 4 | thin at 10, 15 |

Each component per class, as the p50 in hours and, in brackets, the p50 share of active hours (a share of one half means half of the active hours). A class with n of 2 or less is n only.

Source: `dataset/4ee616f7a807/table.json`, over the records with complete coverage.

| Class key | Class | Idle seconds | n records | Human wait: p50 hours (p50 share of active hours) | Interruption: p50 hours (p50 share) | Downtime: p50 hours (p50 share) | Thin status of n records (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| issue type plus recorded complexity word | Bug / medium | 300 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Bug / medium | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Bug / medium | 1800 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Bug / complex | 300 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Bug / complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Bug / complex | 1800 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Feature / medium | 300 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Feature / medium | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Feature / medium | 1800 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Feature / complex | 300 | 2 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Feature / complex | 900 | 2 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Feature / complex | 1800 | 2 | n only | n only | n only | n only |
| issue type plus recorded complexity word | no type / medium | 300 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | no type / medium | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | no type / medium | 1800 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | no type / complex | 300 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | no type / complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | no type / complex | 1800 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | all types / medium | 300 | 3 | 1.233 (0.294) | 4.655 (1.073) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / medium | 900 | 3 | 0.752 (0.146) | 4.488 (0.884) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / medium | 1800 | 3 | 0.363 (0.060) | 4.238 (0.760) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / complex | 300 | 4 | 0.402 (0.043) | 8.462 (0.849) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / complex | 900 | 4 | 0.011 (0.002) | 8.296 (0.763) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / complex | 1800 | 4 | 0.000 (0.000) | 8.046 (0.693) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus complex or not complex | Bug / not-complex | 300 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | Bug / not-complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | Bug / not-complex | 1800 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | Bug / complex | 300 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | Bug / complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | Bug / complex | 1800 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | Feature / complex | 300 | 3 | 1.024 (0.274) | 12.204 (0.849) | 0.259 (0.035) | thin at 5, 10, 15 |
| issue type plus complex or not complex | Feature / complex | 900 | 3 | 0.103 (0.007) | 11.871 (0.763) | 0.092 (0.014) | thin at 5, 10, 15 |
| issue type plus complex or not complex | Feature / complex | 1800 | 3 | 0.000 (0.000) | 11.371 (0.693) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus complex or not complex | no type / complex | 300 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | no type / complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | no type / complex | 1800 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | no type / no-paths | 300 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | no type / no-paths | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | no type / no-paths | 1800 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | all types / not-complex | 300 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | all types / not-complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | all types / not-complex | 1800 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | all types / complex | 300 | 5 | 1.024 (0.279) | 4.655 (0.849) | 0.000 (0.000) | thin at 10, 15 |
| issue type plus complex or not complex | all types / complex | 900 | 5 | 0.208 (0.118) | 4.488 (0.763) | 0.000 (0.000) | thin at 10, 15 |
| issue type plus complex or not complex | all types / complex | 1800 | 5 | 0.000 (0.000) | 4.238 (0.693) | 0.000 (0.000) | thin at 10, 15 |

Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: At idle 900 s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: downtime 0 percent, human wait 10 percent, interruption 90 percent, overhead 120 percent. This is computed, not chosen. n 7; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: thin at 10, 15. Both this illustration and the pooled figures above rest on few records.

### Identity check

Computed from `dataset/4ee616f7a807/dataset.jsonl`: for each public record whose `event_span_hours` is not null, the span is compared with active hours plus the four bucket fields (human wait, interruption, downtime, other idle) at each idle threshold, in whole seconds (`to_seconds`).

- Records checked, which have a stored `event_span_hours`: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
- Records with a null `event_span_hours`, not checked: 48. n 48; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Records with at least one failure, among the records checked: 0 of 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

Source: `dataset/4ee616f7a807/dataset.jsonl`, the records checked above.

| Idle seconds | n records checked | Records where the sum differs from the span | Thin status of n records checked (floors 5, 10 and 15) |
| --- | --- | --- | --- |
| 300 | 7 | 0 | thin at 10, 15 |
| 900 | 7 | 0 | thin at 10, 15 |
| 1800 | 7 | 0 | thin at 10, 15 |

- Non-public repositories, counts only: records checked: 0. n 0; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: n only.
- Non-public repositories, counts only: records with a null `event_span_hours`, not checked: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
- Non-public repositories, counts only: records with at least one failure, among the records checked: 0 of 0. n 0; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: n only.

### Caveats of the overhead figures

- UNVERIFIED: a line of type user can also be a tool result, so a long wait for a tool is counted as a human wait. The two cannot be told apart without reading message content, which is not allowed.
- When sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime). So downtime can be overstated and human wait understated for such records.
- The interruption bound (7200 seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.
- Only records with complete coverage have overhead figures. They are recent and host-specific, and the overhead share is above one hundred percent in the pooled figures, so the figures say how large the measured overhead was on these records and not what a standard allowance should be.

## UNVERIFIED sources, thin classes and owner values

### UNVERIFIED sources

The source survey (`.dev/estimation/evidence/source-survey.md`) lists these sources as UNVERIFIED, each with the command tried and its output:

- Orca servers on other hosts.
- Pull-request monitor logs in `orca-port-evidence` folders: 5 files. n 5; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: thin at 10, 15. And under `.local/state`: 1 file. n 1; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: n only.
- Pull-request monitor logs on other machines.
- Coverage of the non-public snapshot records by plan ledgers and by <non-public repository> monitor logs. Non-public snapshot records counted: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.

Also UNVERIFIED: the label names that carry the security and data-migration flag, in `evidence/registry-per-claim.md`, section "Source of the security and data-migration flag (UNVERIFIED)". The overhead split rests on the UNVERIFIED assumption about tool results given above. The quoted figures that were not recounted are listed in the comparison table with the reason.

Coverage of the other time sources, copied from the survey (its counts were taken from the snapshot the survey names, which holds the same issues as this one):

Source: `.dev/estimation/evidence/source-survey.md`, the coverage table of the survey. Each count in its cells is replaced by a pointer and listed with its n in the figures table below it.

| Time source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
| --- | --- | --- | --- | --- |
| Orca worker records | yes (local runtime) | dispatches 2026-10-26 15:42:07 to 2026-11-20 02:47:17; runs created 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z | see the figures table (by worktree folder or task text), see the figures table | no (a worktree folder name and free task text) |
| Issue-watcher audit records | yes (see the figures table) | 2026-11-25T14:40:04Z, when the first watcher store was created, to 2026-11-30T21:29:10Z, the last line read | see the figures table, see the figures table | yes (`issue` field of audit lines, see the figures table) |
| Pull-request monitor run logs | yes (see the figures table) | folder stamps 20261023 to 20261130 on see the figures table; event timestamps 2026-11-24T18:21:52.834089+00:00 to 2026-11-30T07:52:11.983877+00:00 in the IronClaude files | see the figures table by worktree folder name; see the figures table | no (a pull request number; the folder `issue-<N>` that holds the file names an issue) |
| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | `created:` times 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z | see the figures table and see the figures table by a text mention | no |

Source: `.dev/estimation/evidence/source-survey.md`, the counts of the coverage table, one per row.

| Time source | Column of the survey table | Figure | n | Thin status of n (floors 5, 10 and 15) | Source of the figure |
| --- | --- | --- | --- | --- | --- |
| Orca worker records | Snapshot issues covered | 3 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
| Orca worker records | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
| Issue-watcher audit records | Reachable | 3 state folders | 3 | thin at 5, 10, 15 | .dev/estimation/evidence/source-survey.md |
| Issue-watcher audit records | Snapshot issues covered | 2 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
| Issue-watcher audit records | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
| Issue-watcher audit records | Identifies an issue | 4 issues | 4 | thin at 5, 10, 15 | .dev/estimation/evidence/source-survey.md |
| Pull-request monitor run logs | Reachable | 46 files | 46 | not thin | .dev/estimation/evidence/source-survey.md |
| Pull-request monitor run logs | History depth | 29 of the 46 files | 46 | not thin | .dev/estimation/evidence/source-survey.md |
| Pull-request monitor run logs | Snapshot issues covered | 16 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
| Pull-request monitor run logs | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
| Plan ledgers `progress.md` under `.dev/tasks/done/` | Snapshot issues covered | 41 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
| Plan ledgers `progress.md` under `.dev/tasks/done/` | Snapshot issues covered | 1 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |

### Classes that are thin at each illustration floor

Source: `table-report.md` of the snapshot, section "Sample sizes and thin classes". Each list names the classes whose n is below the floor, by the n of active hours, of elapsed hours at merge and of elapsed hours at close. Classes named n only have n of 2 or less.

#### issue type plus recorded complexity word

Source: `dataset/4ee616f7a807/table-report.md`, section "Sample sizes and thin classes", the class counts of the class key named above.

| Class | n records | n active hours | n elapsed at merge | n elapsed at close | Thin status of n records (floors 5, 10 and 15) | Thin status of n active hours (floors 5, 10 and 15) | Thin status of n elapsed at merge (floors 5, 10 and 15) | Thin status of n elapsed at close (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / simple | 1 | 0 | 1 | 1 | n only | n only | n only | n only |
| Bug / medium | 4 | 1 | 4 | 4 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
| Bug / complex | 3 | 1 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
| Feature / simple | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
| Feature / medium | 6 | 1 | 6 | 6 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
| Feature / complex | 11 | 2 | 10 | 11 | thin at 15 | n only | thin at 15 | thin at 15 |
| Task / simple | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
| Task / medium | 1 | 0 | 1 | 1 | n only | n only | n only | n only |
| no type / simple | 5 | 0 | 0 | 5 | thin at 10, 15 | n only | n only | thin at 10, 15 |
| no type / medium | 8 | 1 | 8 | 8 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
| no type / complex | 12 | 1 | 11 | 12 | thin at 15 | n only | thin at 15 | thin at 15 |
| all types / simple | 10 | 0 | 5 | 10 | thin at 15 | n only | thin at 10, 15 | thin at 15 |
| all types / medium | 19 | 3 | 19 | 19 | not thin | thin at 5, 10, 15 | not thin | not thin |
| all types / complex | 26 | 4 | 24 | 26 | not thin | thin at 5, 10, 15 | not thin | not thin |

- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium; no type / simple
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium
- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium; all types / simple
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple
- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.

#### issue type plus complex or not complex

Source: `dataset/4ee616f7a807/table-report.md`, section "Sample sizes and thin classes", the class counts of the class key named above.

| Class | n records | n active hours | n elapsed at merge | n elapsed at close | Thin status of n records (floors 5, 10 and 15) | Thin status of n active hours (floors 5, 10 and 15) | Thin status of n elapsed at merge (floors 5, 10 and 15) | Thin status of n elapsed at close (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / not-complex | 3 | 1 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
| Bug / complex | 5 | 1 | 5 | 5 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
| Feature / not-complex | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
| Feature / complex | 16 | 3 | 16 | 16 | not thin | thin at 5, 10, 15 | not thin | not thin |
| Feature / no-paths | 1 | 0 | 0 | 1 | n only | n only | n only | n only |
| Task / complex | 3 | 0 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
| no type / not-complex | 7 | 0 | 5 | 7 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
| no type / complex | 14 | 1 | 14 | 14 | thin at 15 | n only | thin at 15 | thin at 15 |
| no type / no-paths | 4 | 1 | 0 | 4 | thin at 5, 10, 15 | n only | n only | thin at 5, 10, 15 |
| all types / not-complex | 12 | 1 | 10 | 12 | thin at 15 | n only | thin at 15 | thin at 15 |
| all types / complex | 38 | 5 | 38 | 38 | not thin | thin at 10, 15 | not thin | not thin |

- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex
  - by n of elapsed hours at merge: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
  - by n of elapsed hours at close: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex; all types / complex
  - by n of elapsed hours at merge: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex; all types / complex
  - by n of elapsed hours at merge: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex
  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex
- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.

### Owner values the figures depend on

None of these is chosen here. Each is read from `policy.json` and shown as an illustration.

| Owner value | Stored as in policy.json | Illustration shown | Figures that depend on it |
| --- | --- | --- | --- |
| O-1 | idle_thresholds_seconds | [300, 900, 1800] | active hours, the overhead split, the two-sided table at the line, the identity check |
| O-2 | clock_end | "merge of the last linked pull request, with the close time recorded beside it" | elapsed hours at merge and at close, and the windows of the wall-clock bound |
| O-6 | range_quantiles | ["p25", "p50", "p75"] | the p25, p50 and p75 columns of every class table |
| O-3 | sample_floor | [5, 10, 15] | every thin status |
| O-5 | simple_medium_band_hours | 4 | no figure here |
| O-18 | acquisition_retry_bound | 3 | no figure here |
| A-4 | interruption_bound_seconds | 7200 | the split of the time over the idle threshold into interruption and human wait |
| A-5 | standard_allowance | none chosen | the computed illustration of the allowance |
| O-9 | acceptance_margin | none chosen | no figure here (no illustration exists) |
| O-9 | confusion_cap | none chosen | no figure here (no illustration exists) |
| O-9 | minimum_evaluable_coverage | none chosen | no figure here (no illustration exists) |
| O-10 | the cutoff of the launch rule (not in policy.json) | 16 hours is today's rule, shown as a fact, not proposed | the two-sided table at the line |
