# Baseline of arm zero of the back-test

This file reports arm zero of the back-test design for snapshot `4ee616f7a807`. Arm zero is the recorded claim estimate: the effort hours that the claim comment states. Here it is set against the time the work measurably took. Every other arm has to beat arm zero, so this file is the baseline and nothing more. It computes no other arm and gives no verdict: arm zero is the reference, so there is nothing here to judge it against, and the last section says what state the pre-registration is in. It is evidence for Clay, not a decision. It chooses no owner value: the idle thresholds and the sample floors are shown as illustrations, side by side.

Every number in this file was written by `.dev/estimation/tools/backtest_baseline.py` from the snapshot files. The text is filled in from the computed figures by the same script, and a machine check fails on any number the script did not produce and on any figure that lacks its n, its source file or its thin status.

```text
uv run python -I .dev/estimation/tools/backtest_baseline.py draft
uv run python -I .dev/estimation/tools/backtest_baseline.py report
uv run python -I .dev/estimation/tools/backtest_baseline.py check
```

## Scope and how to read the figures

- Population: the records of the snapshot that belong to public repositories. Records of non-public repositories are never in a figure and appear only as a count, next with its n.
  - Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
  - Records of non-public repositories, held back so that no figure of them is stored here: 7. n 7; source dataset/4ee616f7a807/manifest.json; thin status at the floors 5, 10 and 15: thin at 10, 15.
- Every figure states n (the number of records or rows behind it), the file or table it was computed from, and its thin status at the illustration floors 5, 10 and 15, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is 2 or less, and no figure of the measures is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
- Idle thresholds (300, 900, 1800 seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time, from session transcripts, and exist only for records whose transcript coverage is complete. Elapsed hours are wall-clock time, an upper bound of effort and never effort. They do not depend on an idle threshold, so their rows name none.
- The error of one record is log2 of the estimate divided by the measured hours. It is zero for a perfect estimate, one when the estimate is double the measured hours, and minus one when it is half. The median absolute error and the bias are nearest-rank medians (the lower middle value when n is even). The share within a factor of two, or of four, counts the records whose estimate and measured hours differ by at most that factor, the factor itself included. A bias above zero means estimates run high, below zero that they run low.
- The overhead components are the human wait, the interruptions and the downtime between sessions, as the dataset defines them. Other idle time is not overhead and is not added. Overhead exists only for records with complete coverage. UNVERIFIED: a long wait for a tool can be counted as a human wait, because the content of messages may not be read.
- A record whose measured hours are zero has no logarithm and is left out of the measures:
  - Pairs of a record and a basis left out for measured hours of zero: 0 of 145. n 145; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

Checks that the inputs are the ones the manifest names:

- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes.
- The manifest holds the hash of the `policy.json` in force: yes.

## Arm zero against elapsed hours

Elapsed hours run from the resolved start of the claim to the merge of the last linked pull request, or to the close of the issue. They are an upper bound of effort, so an estimate below them is not an error of the estimate. A record with no merge end (a close-only issue, or an ambiguous link) has no row at the merge end.

### By issue type plus recorded complexity word

Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.

| Class | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All records | elapsed hours at merge | 48 | not thin | 1.149 | 43.8 | 75.0 | 0.199 |
| All records | elapsed hours at close | 55 | not thin | 1.153 | 41.8 | 70.9 | 0.014 |
| Bug / simple | elapsed hours at merge | 1 | n only | n only | n only | n only | n only |
| Bug / simple | elapsed hours at close | 1 | n only | n only | n only | n only | n only |
| Bug / medium | elapsed hours at merge | 4 | thin at 5, 10, 15 | 2.161 | 25.0 | 25.0 | -2.161 |
| Bug / medium | elapsed hours at close | 4 | thin at 5, 10, 15 | 2.207 | 25.0 | 25.0 | -2.207 |
| Bug / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 1.172 | 33.3 | 66.7 | 1.172 |
| Bug / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 0.702 | 66.7 | 66.7 | 0.702 |
| Feature / simple | elapsed hours at merge | 2 | n only | n only | n only | n only | n only |
| Feature / simple | elapsed hours at close | 2 | n only | n only | n only | n only | n only |
| Feature / medium | elapsed hours at merge | 6 | thin at 10, 15 | 1.020 | 33.3 | 83.3 | 0.467 |
| Feature / medium | elapsed hours at close | 6 | thin at 10, 15 | 0.467 | 66.7 | 100.0 | 0.198 |
| Feature / complex | elapsed hours at merge | 10 | thin at 15 | 0.517 | 80.0 | 90.0 | 0.517 |
| Feature / complex | elapsed hours at close | 11 | thin at 15 | 0.873 | 63.6 | 90.9 | 0.516 |
| Task / simple | elapsed hours at merge | 2 | n only | n only | n only | n only | n only |
| Task / simple | elapsed hours at close | 2 | n only | n only | n only | n only | n only |
| Task / medium | elapsed hours at merge | 1 | n only | n only | n only | n only | n only |
| Task / medium | elapsed hours at close | 1 | n only | n only | n only | n only | n only |
| no type / simple | elapsed hours at close | 5 | thin at 10, 15 | 1.185 | 20.0 | 60.0 | 1.185 |
| no type / medium | elapsed hours at merge | 8 | thin at 10, 15 | 0.484 | 75.0 | 87.5 | -0.419 |
| no type / medium | elapsed hours at close | 8 | thin at 10, 15 | 0.572 | 62.5 | 87.5 | -0.422 |
| no type / complex | elapsed hours at merge | 11 | thin at 15 | 1.643 | 27.3 | 81.8 | 1.643 |
| no type / complex | elapsed hours at close | 12 | thin at 15 | 1.536 | 25.0 | 58.3 | -0.868 |
| all types / simple | elapsed hours at merge | 5 | thin at 10, 15 | 2.286 | 0.0 | 40.0 | -2.286 |
| all types / simple | elapsed hours at close | 10 | thin at 15 | 1.700 | 10.0 | 50.0 | -1.700 |
| all types / medium | elapsed hours at merge | 19 | not thin | 1.020 | 47.4 | 73.7 | -0.023 |
| all types / medium | elapsed hours at close | 19 | not thin | 0.994 | 52.6 | 78.9 | -0.023 |
| all types / complex | elapsed hours at merge | 24 | not thin | 0.957 | 50.0 | 83.3 | 0.618 |
| all types / complex | elapsed hours at close | 26 | not thin | 1.031 | 46.2 | 73.1 | 0.354 |

Rows with no record that has a measured value, so no row is printed: no type / simple on elapsed hours at merge. n 5; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

### By issue type plus complex or not complex

Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.

| Class | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / not-complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 2.207 | 33.3 | 33.3 | -2.207 |
| Bug / not-complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 2.207 | 33.3 | 33.3 | -2.207 |
| Bug / complex | elapsed hours at merge | 5 | thin at 10, 15 | 2.161 | 20.0 | 40.0 | 1.172 |
| Bug / complex | elapsed hours at close | 5 | thin at 10, 15 | 2.263 | 40.0 | 40.0 | 0.702 |
| Feature / not-complex | elapsed hours at merge | 2 | n only | n only | n only | n only | n only |
| Feature / not-complex | elapsed hours at close | 2 | n only | n only | n only | n only | n only |
| Feature / complex | elapsed hours at merge | 16 | not thin | 0.618 | 62.5 | 81.3 | 0.199 |
| Feature / complex | elapsed hours at close | 16 | not thin | 0.690 | 62.5 | 87.5 | 0.199 |
| Feature / no-paths | elapsed hours at close | 1 | n only | n only | n only | n only | n only |
| Task / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 1.700 | 0.0 | 66.7 | -1.700 |
| Task / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 1.700 | 0.0 | 66.7 | -1.700 |
| no type / not-complex | elapsed hours at merge | 5 | thin at 10, 15 | 0.590 | 80.0 | 100.0 | -0.590 |
| no type / not-complex | elapsed hours at close | 7 | thin at 10, 15 | 1.185 | 28.6 | 85.7 | -0.023 |
| no type / complex | elapsed hours at merge | 14 | thin at 15 | 1.544 | 35.7 | 78.6 | 1.544 |
| no type / complex | elapsed hours at close | 14 | thin at 15 | 1.031 | 42.9 | 64.3 | -0.312 |
| no type / no-paths | elapsed hours at close | 4 | thin at 5, 10, 15 | 1.536 | 25.0 | 50.0 | -1.536 |
| all types / not-complex | elapsed hours at merge | 10 | thin at 15 | 0.994 | 50.0 | 80.0 | -0.596 |
| all types / not-complex | elapsed hours at close | 12 | thin at 15 | 1.153 | 33.3 | 75.0 | -0.994 |
| all types / complex | elapsed hours at merge | 38 | not thin | 1.172 | 42.1 | 73.7 | 0.467 |
| all types / complex | elapsed hours at close | 38 | not thin | 1.031 | 47.4 | 71.1 | 0.199 |

Rows with no record that has a measured value, so no row is printed: Feature / no-paths on elapsed hours at merge; no type / no-paths on elapsed hours at merge. n 5; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

## Arm zero against active hours, and against active hours plus overhead

For each class and idle threshold the two bases are printed on adjacent rows: active hours, and active hours plus the three overhead components. Both rest on the same records, those with complete transcript coverage, so n is the same on both rows.

### By issue type plus recorded complexity word

Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.

| Class | Idle seconds | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All records | 300 | active hours | 7 | thin at 10, 15 | 1.477 | 28.6 | 71.4 | 1.477 |
| All records | 300 | active hours plus overhead | 7 | thin at 10, 15 | 0.829 | 57.1 | 71.4 | -0.249 |
| All records | 900 | active hours | 7 | thin at 10, 15 | 1.362 | 42.9 | 71.4 | 1.362 |
| All records | 900 | active hours plus overhead | 7 | thin at 10, 15 | 0.819 | 57.1 | 71.4 | -0.253 |
| All records | 1800 | active hours | 7 | thin at 10, 15 | 1.285 | 42.9 | 71.4 | 1.285 |
| All records | 1800 | active hours plus overhead | 7 | thin at 10, 15 | 0.819 | 57.1 | 71.4 | -0.253 |
| Bug / medium | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / medium | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / medium | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / medium | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / medium | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / medium | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Feature / medium | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| Feature / medium | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Feature / medium | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| Feature / medium | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Feature / medium | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| Feature / medium | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Feature / complex | 300 | active hours | 2 | n only | n only | n only | n only | n only |
| Feature / complex | 300 | active hours plus overhead | 2 | n only | n only | n only | n only | n only |
| Feature / complex | 900 | active hours | 2 | n only | n only | n only | n only | n only |
| Feature / complex | 900 | active hours plus overhead | 2 | n only | n only | n only | n only | n only |
| Feature / complex | 1800 | active hours | 2 | n only | n only | n only | n only | n only |
| Feature / complex | 1800 | active hours plus overhead | 2 | n only | n only | n only | n only | n only |
| no type / medium | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / medium | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / medium | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / medium | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / medium | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / medium | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| all types / medium | 300 | active hours | 3 | thin at 5, 10, 15 | 0.901 | 66.7 | 100.0 | 0.901 |
| all types / medium | 300 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.829 | 66.7 | 66.7 | -0.466 |
| all types / medium | 900 | active hours | 3 | thin at 5, 10, 15 | 0.655 | 100.0 | 100.0 | 0.655 |
| all types / medium | 900 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.819 | 66.7 | 66.7 | -0.480 |
| all types / medium | 1800 | active hours | 3 | thin at 5, 10, 15 | 0.520 | 100.0 | 100.0 | 0.520 |
| all types / medium | 1800 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.819 | 66.7 | 66.7 | -0.480 |
| all types / complex | 300 | active hours | 4 | thin at 5, 10, 15 | 1.889 | 0.0 | 50.0 | 1.889 |
| all types / complex | 300 | active hours plus overhead | 4 | thin at 5, 10, 15 | 0.530 | 50.0 | 75.0 | -0.249 |
| all types / complex | 900 | active hours | 4 | thin at 5, 10, 15 | 1.418 | 0.0 | 50.0 | 1.418 |
| all types / complex | 900 | active hours plus overhead | 4 | thin at 5, 10, 15 | 0.521 | 50.0 | 75.0 | -0.253 |
| all types / complex | 1800 | active hours | 4 | thin at 5, 10, 15 | 1.294 | 0.0 | 50.0 | 1.294 |
| all types / complex | 1800 | active hours plus overhead | 4 | thin at 5, 10, 15 | 0.521 | 50.0 | 75.0 | -0.253 |

Rows with no record that has a measured value, so no row is printed: Bug / simple on active hours; Bug / simple on active hours plus overhead; Feature / simple on active hours; Feature / simple on active hours plus overhead; Task / simple on active hours; Task / simple on active hours plus overhead; Task / medium on active hours; Task / medium on active hours plus overhead; no type / simple on active hours; no type / simple on active hours plus overhead; all types / simple on active hours; all types / simple on active hours plus overhead. n 11; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.

### By issue type plus complex or not complex

Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.

| Class | Idle seconds | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / not-complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / not-complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / not-complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / not-complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / not-complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / not-complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| Bug / complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| Feature / complex | 300 | active hours | 3 | thin at 5, 10, 15 | 1.477 | 0.0 | 100.0 | 1.477 |
| Feature / complex | 300 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.530 | 100.0 | 100.0 | 0.530 |
| Feature / complex | 900 | active hours | 3 | thin at 5, 10, 15 | 1.362 | 33.3 | 100.0 | 1.362 |
| Feature / complex | 900 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.521 | 100.0 | 100.0 | 0.521 |
| Feature / complex | 1800 | active hours | 3 | thin at 5, 10, 15 | 1.285 | 33.3 | 100.0 | 1.285 |
| Feature / complex | 1800 | active hours plus overhead | 3 | thin at 5, 10, 15 | 0.521 | 100.0 | 100.0 | 0.521 |
| no type / complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / no-paths | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / no-paths | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / no-paths | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / no-paths | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| no type / no-paths | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| no type / no-paths | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| all types / not-complex | 300 | active hours | 1 | n only | n only | n only | n only | n only |
| all types / not-complex | 300 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| all types / not-complex | 900 | active hours | 1 | n only | n only | n only | n only | n only |
| all types / not-complex | 900 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| all types / not-complex | 1800 | active hours | 1 | n only | n only | n only | n only | n only |
| all types / not-complex | 1800 | active hours plus overhead | 1 | n only | n only | n only | n only | n only |
| all types / complex | 300 | active hours | 5 | thin at 10, 15 | 1.477 | 20.0 | 80.0 | 1.477 |
| all types / complex | 300 | active hours plus overhead | 5 | thin at 10, 15 | 0.530 | 80.0 | 80.0 | 0.530 |
| all types / complex | 900 | active hours | 5 | thin at 10, 15 | 1.362 | 40.0 | 80.0 | 1.362 |
| all types / complex | 900 | active hours plus overhead | 5 | thin at 10, 15 | 0.521 | 80.0 | 80.0 | 0.521 |
| all types / complex | 1800 | active hours | 5 | thin at 10, 15 | 1.285 | 40.0 | 80.0 | 1.285 |
| all types / complex | 1800 | active hours plus overhead | 5 | thin at 10, 15 | 0.521 | 80.0 | 80.0 | 0.521 |

Rows with no record that has a measured value, so no row is printed: Feature / not-complex on active hours; Feature / not-complex on active hours plus overhead; Feature / no-paths on active hours; Feature / no-paths on active hours plus overhead; Task / complex on active hours; Task / complex on active hours plus overhead; no type / not-complex on active hours; no type / not-complex on active hours plus overhead. n 13; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.

## Launch agreement for features

The launch level follows today's rule: a complex feature gets `worktree`; a simple or medium feature gets `full` at or under the 16-hour line and `worktree` above it. The level from the estimate uses the claim estimate. The level computed from actual time uses the same recorded complexity word with the measured hours in place of the estimate. The two levels can therefore differ only for a simple or medium feature whose estimate and measured hours lie on different sides of the line. The line is a fact of today's rule, not a value proposed here; the cutoff is an owner decision (O-10). Only records whose issue type is Feature are counted.

Source: `dataset/4ee616f7a807/dataset.jsonl`, the fields `issue_type`, `claim_complexity` and `claim_estimate_hours` against the measured hours of the same records.

| Class | Basis | Idle seconds | n | Thin status of n (floors 5, 10 and 15) | Agreement (percent) | Estimate full, actual worktree | Estimate worktree, actual full |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Feature / all words | elapsed hours at merge | none | 18 | not thin | 88.9 | 2 | 0 |
| Feature / all words | elapsed hours at close | none | 19 | not thin | 89.5 | 2 | 0 |
| Feature / all words | active hours | 300 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
| Feature / all words | active hours plus overhead | 300 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
| Feature / all words | active hours | 900 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
| Feature / all words | active hours plus overhead | 900 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
| Feature / all words | active hours | 1800 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
| Feature / all words | active hours plus overhead | 1800 | 3 | thin at 5, 10, 15 | 100.0 | 0 | 0 |
| Feature / simple | elapsed hours at merge | none | 2 | n only | n only | 0 | 0 |
| Feature / simple | elapsed hours at close | none | 2 | n only | n only | 0 | 0 |
| Feature / medium | elapsed hours at merge | none | 6 | thin at 10, 15 | 66.7 | 2 | 0 |
| Feature / medium | elapsed hours at close | none | 6 | thin at 10, 15 | 66.7 | 2 | 0 |
| Feature / medium | active hours | 300 | 1 | n only | n only | 0 | 0 |
| Feature / medium | active hours plus overhead | 300 | 1 | n only | n only | 0 | 0 |
| Feature / medium | active hours | 900 | 1 | n only | n only | 0 | 0 |
| Feature / medium | active hours plus overhead | 900 | 1 | n only | n only | 0 | 0 |
| Feature / medium | active hours | 1800 | 1 | n only | n only | 0 | 0 |
| Feature / medium | active hours plus overhead | 1800 | 1 | n only | n only | 0 | 0 |
| Feature / complex | elapsed hours at merge | none | 10 | thin at 15 | 100.0 | 0 | 0 |
| Feature / complex | elapsed hours at close | none | 11 | thin at 15 | 100.0 | 0 | 0 |
| Feature / complex | active hours | 300 | 2 | n only | n only | 0 | 0 |
| Feature / complex | active hours plus overhead | 300 | 2 | n only | n only | 0 | 0 |
| Feature / complex | active hours | 900 | 2 | n only | n only | 0 | 0 |
| Feature / complex | active hours plus overhead | 900 | 2 | n only | n only | 0 | 0 |
| Feature / complex | active hours | 1800 | 2 | n only | n only | 0 | 0 |
| Feature / complex | active hours plus overhead | 1800 | 2 | n only | n only | 0 | 0 |

## Recorded complexity against complexity at merge

Arm zero also predicts a complexity: the recorded word complex predicts complex, and simple or medium predicts not-complex. The actual is the structural word that the path classifier gives from the paths of the merged pull requests. This table is a replay row and a sensitivity row only. The design computes the confusion table and its cap on prospective records, which hold the paths predicted at claim time, and none exist yet. A record with no linked merged pull request and no flag label has no structural word and is left out.

Source: `dataset/4ee616f7a807/dataset.jsonl`, the fields `claim_complexity` and `subsystems` of the same records.

| Issue type | n | Thin status of n (floors 5, 10 and 15) | Predicted complex, actual complex | Predicted complex, actual not-complex | Predicted not-complex, actual complex | Predicted not-complex, actual not-complex | Disagreement (percent) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All issue types | 50 | not thin | 23 | 1 | 15 | 11 | 32.0 |
| Bug | 8 | thin at 10, 15 | 3 | 0 | 2 | 3 | 25.0 |
| Feature | 18 | not thin | 10 | 0 | 6 | 2 | 33.3 |
| Task | 3 | thin at 5, 10, 15 | 0 | 0 | 3 | 0 | 100.0 |
| no type | 21 | not thin | 10 | 1 | 4 | 6 | 23.8 |

Records left out because they have no structural word: 5 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

## Coverage of the p25 to p75 range

Coverage is the share of records whose measured hours lie inside the stated range. The recorded claim estimate is one number and states no range, so coverage cannot be computed for arm zero; the measure is written and tested, and waits for an arm that states a range.

Records whose recorded claim estimate is one number, so that no p25 to p75 range is stated: 55 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

## Where only a few records exist

- Public records with complete coverage, the whole sample behind every active hours row: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
- Public records of features with complete coverage, the sample behind the launch rows on active hours: 3. n 3; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.

Every class row against active hours rests on a part of that sample, so most are thin at every floor. The rows below have n of two or less, so no figure is printed for them in the tables above. For the active bases n is the smallest n over the idle thresholds.

Source: `dataset/4ee616f7a807/dataset.jsonl`, the rows of the tables above with n of 2 or less.

| Family | Class | Basis | n | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| issue type plus recorded complexity word | Bug / simple | elapsed hours at merge | 1 | n only |
| issue type plus recorded complexity word | Bug / simple | elapsed hours at close | 1 | n only |
| issue type plus recorded complexity word | Feature / simple | elapsed hours at merge | 2 | n only |
| issue type plus recorded complexity word | Feature / simple | elapsed hours at close | 2 | n only |
| issue type plus recorded complexity word | Task / simple | elapsed hours at merge | 2 | n only |
| issue type plus recorded complexity word | Task / simple | elapsed hours at close | 2 | n only |
| issue type plus recorded complexity word | Task / medium | elapsed hours at merge | 1 | n only |
| issue type plus recorded complexity word | Task / medium | elapsed hours at close | 1 | n only |
| issue type plus recorded complexity word | Bug / medium | active hours | 1 | n only |
| issue type plus recorded complexity word | Bug / medium | active hours plus overhead | 1 | n only |
| issue type plus recorded complexity word | Bug / complex | active hours | 1 | n only |
| issue type plus recorded complexity word | Bug / complex | active hours plus overhead | 1 | n only |
| issue type plus recorded complexity word | Feature / medium | active hours | 1 | n only |
| issue type plus recorded complexity word | Feature / medium | active hours plus overhead | 1 | n only |
| issue type plus recorded complexity word | Feature / complex | active hours | 2 | n only |
| issue type plus recorded complexity word | Feature / complex | active hours plus overhead | 2 | n only |
| issue type plus recorded complexity word | no type / medium | active hours | 1 | n only |
| issue type plus recorded complexity word | no type / medium | active hours plus overhead | 1 | n only |
| issue type plus recorded complexity word | no type / complex | active hours | 1 | n only |
| issue type plus recorded complexity word | no type / complex | active hours plus overhead | 1 | n only |
| issue type plus complex or not complex | Feature / not-complex | elapsed hours at merge | 2 | n only |
| issue type plus complex or not complex | Feature / not-complex | elapsed hours at close | 2 | n only |
| issue type plus complex or not complex | Feature / no-paths | elapsed hours at close | 1 | n only |
| issue type plus complex or not complex | Bug / not-complex | active hours | 1 | n only |
| issue type plus complex or not complex | Bug / not-complex | active hours plus overhead | 1 | n only |
| issue type plus complex or not complex | Bug / complex | active hours | 1 | n only |
| issue type plus complex or not complex | Bug / complex | active hours plus overhead | 1 | n only |
| issue type plus complex or not complex | no type / complex | active hours | 1 | n only |
| issue type plus complex or not complex | no type / complex | active hours plus overhead | 1 | n only |
| issue type plus complex or not complex | no type / no-paths | active hours | 1 | n only |
| issue type plus complex or not complex | no type / no-paths | active hours plus overhead | 1 | n only |
| issue type plus complex or not complex | all types / not-complex | active hours | 1 | n only |
| issue type plus complex or not complex | all types / not-complex | active hours plus overhead | 1 | n only |

## What cannot be compared yet

There are no prospective shadow records: no claim has yet written the shadow lines that the design makes the primary evaluation. So these comparisons cannot be made:

- The primary evaluation of any arm. It needs prospective shadow records, and none exist.
- The whole shipping rule and the class median alone against arm zero. They need class tables built only from issues that ended before each tested claim, and a shipped rule that does not exist yet. This script computes arm zero only; a rolling-origin replay of the other arms is the secondary evaluation and is not computed here.
- The breakdown total, which needs the estimate agent that has not been built.
- The confusion cap. The table above is a replay row; the cap is applied to prospective records.
- Coverage of the p25 to p75 range for any arm. Arm zero states no range, and the other arms do not exist yet.
- Any acceptance decision. The margin M, the confusion cap, the minimum evaluable coverage and the primary T are owner values that Clay has not set.

## State of the pre-registration

The pre-registration `preregistration.draft.json` is a draft: its acceptance fields without a value are margin M, confusion cap, minimum evaluable coverage, primary T. Its sample rule, arms, measures, threshold rule and evaluation order are named, and its owner values carry no chosen value. While it is a draft, `backtest_baseline.py report` and `backtest_baseline.py verdict` print `draft: no verdict` and give neither a pass nor a fail. Arm zero is the reference arm; no arm is judged against it in this file.
