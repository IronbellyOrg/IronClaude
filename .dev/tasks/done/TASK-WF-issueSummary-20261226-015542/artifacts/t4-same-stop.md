# Task 4, attempt 5: reverse check for same stops

## 1. Every entry against the coverage row of each folder whose file it cites

```
gaps 0 | skill rows 38 | command rows 46
```

## 2. Every sentence of an entry (Command line left out) that names another entry

- P-46 names P-49 (Cost): comparison only (a cost)
- P-60 names P-49 (Cost): comparison only (a cost)
- P-73 names P-12 (What is asked): says what comes before; not the same stop
- P-96 names P-18 (What is asked): same stop: entry P-18 names the file, the shared-stop row of P-18 names line 89 (added in this attempt), the coverage row lists P-18
- P-102 names P-24 (What is asked): same file: the shared-stop row of P-24 names `refs/interview.md`, the coverage row lists P-24
- P-106 names P-26 (Cost): comparison only (a cost)
- P-110 names P-29 (What is asked): same stop: the shared-stop row of P-29 names `refs/report-template.md`, line 177, the coverage row lists P-29
- P-111 names P-62 (What is asked): same stop: entry P-62 names `refs/remediation.md`, line 124 (added in this attempt), the coverage row lists P-62 (added in this attempt)
- P-111 names P-21 (Gain): comparison only (a gain)
- P-118 names P-125 (What is asked): same file and folder; the coverage row lists P-125
- P-128 names P-88 (Gain): comparison only (a gain)

Check of the coverage rows for these pairs (a pair judged a comparison may print here; only a same-stop pair must not):

```
P-46 names P-49 | row of sc-issue-protocol lacks it | - Cost: a Decide answer cannot be the approval: line 34 of t
P-60 names P-49 | row of sc-implement-protocol lacks it | - Cost: line 34 of the watch file (entry P-49) keeps a rulin
P-60 names P-49 | row of sc-issue-protocol lacks it | - Cost: line 34 of the watch file (entry P-49) keeps a rulin
P-111 names P-21 | row of sc-workflow-protocol lacks it | - Gain: high. This is a set of open findings with evidence, 
P-128 names P-88 | row of sc-troubleshoot-protocol lacks it | - Gain: this is a set of open decisions with a stated effect
gaps 5
```

## 3. Search of the 19 folders for stops under other spellings, before the new ledger rows

The 17 hits without a ledger row are the 17 rows of `t4-dispositions-r5.tsv`, each ruled out from its own line.

```
hits 75 without ledger row 0
```
