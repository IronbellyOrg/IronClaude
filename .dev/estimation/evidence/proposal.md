# Proposal for Clay: an evidence-based claim estimate (issue #721), evidence phase

version: 1
snapshot: 4ee616f7a807

This is the proposal that closes the evidence phase of the work on issue #721. It is written for a reader who has seen none of that work. It says what was built, what the data shows and does not show, what would be built next and what each next step waits for, and it lists every decision that is yours. It changes nothing about how a claim works today, and nothing has been built under `src/`. You approve the evidence and this proposal in writing before any later plan runs. The last section says where and how.

## What is done and what is next

The work has four phases. P0 is the evidence phase, which this file closes. P1 is the shadow phase, P2 is the switch and P3 is the adoption of a class median. The table says where each item stands.

| Item | State | What it means |
| --- | --- | --- |
| Dataset of finished claims | DONE | A frozen, rebuildable table of how long finished claims took, built from issues, comments, pull requests and session timestamps. It is snapshot `4ee616f7a807`. |
| Class table with sample sizes | DONE | Figures per class of issue, each with the number of records behind it and a note where the evidence is thin. |
| Findings with their caveats | DONE | `findings.md` reports what the dataset says about today's recorded estimates and about overhead on top of working time. |
| Survey of other time sources | DONE | `source-survey.md` lists which other sources could give time data and what each covers. |
| Draft registry of subsystems and per-claim table | DONE, a draft for you to review | `subsystems.json` and `registry-per-claim.md`; the granularity of the registry decides routes. |
| Baseline of today's recorded estimate | DONE | `baseline-arm0.md` measures today's number against the measured time. It judges nothing. |
| Draft pre-registration of the back-test | DONE, a draft | `preregistration.draft.json`; its acceptance values are empty because they are yours. |
| This proposal | DONE | Version 1, naming the snapshot and the hashes of its files. |
| Your answers to the decisions O-1 to O-21 and A-1 to A-6 | NEXT, yours | One entry each, below. |
| Your written approval of this snapshot and this version | NEXT, yours | The last section says where to record it. |
| Second planning run for P1 to P3 | NEXT, after the approval | It does not start before the approval is on record. |
| P1 shadow build, P2 switch commit, P3 adoption | LATER, each blocked | The section on P1 to P3 says what each waits for. |

## How to read this proposal

- n is the number of records behind a figure. Every figure carries its n, the file it was copied from and its thin status. A figure is thin at a floor when its n is below that floor. The floors are 5, 10 and 15; they are an illustration of owner value O-3, and no single floor is applied. "n only" means n is 2 or less, and no quantile is printed for it.
- An owner value is a value that only Clay may set: an idle threshold, a thin-evidence floor, a band, a margin and similar. The policy file `policy.json` stores each with an illustration or with none. No owner value is chosen in this proposal. Where a number appears beside one, it is an illustration or a measurement.
- Idle thresholds (300, 900 and 1800 seconds) are an illustration of owner value O-1. Active hours are working time, rebuilt from session timestamps. Elapsed hours are wall-clock time and only an upper bound of effort, never effort.
- UNVERIFIED means that this phase could not check the item. A recommendation is labelled as one and is never a decision.
- The decision labels O-1 to O-21 are the owner decisions in the section headed "Decisions for Clay" of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. The labels A-1 to A-6 are six decisions added by the design and by the owner revision of 2026-11-29. The plan names A-1 to A-3 without numbering them; this proposal numbers them in the order of the plan text. A-1 and A-2 are the two decisions that the design adds in its section headed "What still needs Clay", and A-3 is the departure from the test folder named in the design. A-4, A-5 and A-6 are named in the owner revision.

## The snapshot and the files this approval names

Snapshot identifier: `4ee616f7a807`. Proposal version: 1. The raw pages behind it were captured on 2026-11-30. The hashes below were computed by `uv run python -I .dev/estimation/tools/proposal_figures.py hashes` from the files, not typed; `sha256sum` on the files gives the same values. An approval that names the identifier and the version names these bytes.

| File of the snapshot | SHA-256 |
| --- | --- |
| `dataset/4ee616f7a807/dataset.jsonl` | 816b71584fd58c5f742a8d2c7efe9f9ebc2b8ecb5ee4a3ebbd27cccab1e75a10 |
| `dataset/4ee616f7a807/table.json` | 79c311319cc72d9f833dbf3e486ba5907a2da069d8d7aebfbf481a3530eb2471 |
| `dataset/4ee616f7a807/table-report.md` | fbc0169add506c4ae4704d351e5ccda3d7378db4e67205d925b276be366dea87 |
| `dataset/4ee616f7a807/manifest.json` | 07b6d6bc927163c503f75f73856fe2962f562e2c1fd74391edf6e41a5aea49fb |

The proposal also quotes two evidence documents. Their hashes are listed too, so that a changed quote is noticed:

| Evidence document | SHA-256 |
| --- | --- |
| `evidence/findings.md` | 3e67a6cfc6898c6dd3d3b2b5f12455f8f044761f1871ce4eb0d6c50b288d60f9 |
| `evidence/baseline-arm0.md` | a7d43d4380e92658bc5647fde56104f4a54e6e3ab9298c1ffe6c1bf7eebab0b6 |

## What the evidence shows and does not show

### Sample sizes

The dataset holds the finished claims of the repositories that were read, public and non-public. Every class figure in this proposal uses the public records only. Non-public repositories appear only as counts.

- Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Records of non-public repositories, held back so that no per-record figure of them is stored here: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
- Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
- Public records with elapsed time only (no authoritative active hours): 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
- Public records with elapsed hours at the merge end: 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
- Public records with elapsed hours at the close end: 55. n 55; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.

Working time can be rebuilt only where session transcripts cover the whole window of a claim. The coverage of the public records:

Source: `dataset/4ee616f7a807/dataset.jsonl`, field `active_coverage`, over the public records.

| Transcript coverage | n records | n public records | Percent of public records | Thin status of n records (floors 5, 10 and 15) | Thin status of n public records (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- |
| complete | 7 | 55 | 12.7 | thin at 10, 15 | not thin |
| partial | 16 | 55 | 29.1 | not thin | not thin |
| unavailable | 32 | 55 | 58.2 | not thin | not thin |

- Non-public repositories, counts only, records with complete coverage: 0 of 7; partial: 1 of 7; unavailable: 6 of 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.

### Where the evidence is thin

A class is a kind of issue (its GitHub issue type) together with a complexity word. Two ways of forming the class are shown: the complexity word the claim recorded (simple, medium or complex), and the structural word of the draft registry (complex or not-complex). The tables give each class its n for working time, for elapsed time to the merge and for elapsed time to the close, and the thin status of each n at the floors 5, 10 and 15.

The key issue type plus recorded complexity word:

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

The classes that are thin at each floor, for working time and for elapsed hours at close (the lists for elapsed hours at merge are in `table-report.md`):

- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium
- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple; all types / medium; all types / complex
  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex; all types / simple

The key issue type plus complex or not complex:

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
  - by n of elapsed hours at close: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex; all types / complex
  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex; all types / complex
  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths; all types / not-complex

In plain words: Working time exists for few records; the tables show which classes reach each floor. Elapsed time exists for more records; the tables show where it is still thin.

- The class with the most records that have measured working time is all types / complex of the key issue type plus complex or not complex. n 5; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: thin at 10, 15.

### Source coverage

Working time comes from session transcripts. Other sources could add time data; this phase surveyed them read only and added nothing from them to the dataset. The coverage of each source over the records of the snapshot:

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

What this phase could not read, and where a figure stays UNVERIFIED:

- Orca servers on other hosts.
- Pull-request monitor logs in `orca-port-evidence` folders: 5 files. n 5; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: thin at 10, 15. And under `.local/state`: 1 file. n 1; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: n only.
- Pull-request monitor logs on other machines.
- Coverage of the non-public snapshot records by plan ledgers and by <non-public repository> monitor logs. Non-public snapshot records counted: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.

Also UNVERIFIED: the label names that carry the security and data-migration flag, in `evidence/registry-per-claim.md`, section "Source of the security and data-migration flag (UNVERIFIED)". The overhead split rests on the UNVERIFIED assumption about tool results given above. The quoted figures that were not recounted are listed in the comparison table with the reason.

### What today's recorded estimates look like

The claim comment records an estimate in hours and a complexity word. The findings compare them with each other and with the measured time.

The recorded complexity word against the scout's first guess. The scout is the first lookup worker of a claim, and its first guess is written before the accuracy worker writes the recorded word. Agreement is consistent with anchoring on the scout's guess, but it does not prove it.

Source: `.dev/issues/*/scout.md` and `.dev/issues/*/issue-summary.md` of this checkout, and `dataset/4ee616f7a807/dataset.jsonl` for the claim comment word.

| Comparison | n | Equal | Percent equal | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- |
| Summary complexity equals scout first guess, all pairs | 24 | 23 | 95.8 | not thin |
| Summary complexity equals scout first guess, throwaway live checks | 14 | 14 | 100.0 | thin at 15 |
| Summary complexity equals scout first guess, other claims | 10 | 9 | 90.0 | thin at 15 |
| Claim comment word (dataset) equals scout first guess | 7 | 6 | 85.7 | thin at 10, 15 |
| Claim comment word (dataset) equals summary word | 7 | 7 | 100.0 | thin at 10, 15 |

- Cross-check: the dataset flag `estimate-exceeds-wallclock` (claim comment to close) is set on 29 of 55 records. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Records whose start is before their claim comment (flag `pre-claim`): 20 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
- Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Recorded complex: 13 distinct values, 3, 10, 12, 14, 18, 20, 24, 30, 32, 38, 40, 48, 56 hours. n 26; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- The most common value is 8 hours, 11 of 55 numeric estimates (20.0 percent). n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- Features with an estimate at or under 16 hours: 11 of 19 (57.9 percent); over 16 hours: 8 of 19. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
- The word and the hours disagree when a feature is recorded complex with an estimate at or under 16 hours, or recorded simple or medium with an estimate over 16 hours: 3 of 19 features (15.8 percent). n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

The error of today's recorded estimate against measured time, for all records (arm zero of the back-test). The error of one record is log2 of the estimate divided by the measured hours. It is zero for a perfect estimate, one when the estimate is double the measured hours, and minus one when it is half. The median absolute error and the bias are nearest-rank medians (the lower middle value when n is even). The share within a factor of two, or of four, counts the records whose estimate and measured hours differ by at most that factor, the factor itself included. A bias above zero means estimates run high, below zero that they run low.

Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.

| Class | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All records | elapsed hours at merge | 48 | not thin | 1.149 | 43.8 | 75.0 | 0.199 |
| All records | elapsed hours at close | 55 | not thin | 1.153 | 41.8 | 70.9 | 0.014 |

Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.

| Class | Idle seconds | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All records | 300 | active hours | 7 | thin at 10, 15 | 1.477 | 28.6 | 71.4 | 1.477 |
| All records | 300 | active hours plus overhead | 7 | thin at 10, 15 | 0.829 | 57.1 | 71.4 | -0.249 |
| All records | 900 | active hours | 7 | thin at 10, 15 | 1.362 | 42.9 | 71.4 | 1.362 |
| All records | 900 | active hours plus overhead | 7 | thin at 10, 15 | 0.819 | 57.1 | 71.4 | -0.253 |
| All records | 1800 | active hours | 7 | thin at 10, 15 | 1.285 | 42.9 | 71.4 | 1.285 |
| All records | 1800 | active hours plus overhead | 7 | thin at 10, 15 | 0.819 | 57.1 | 71.4 | -0.253 |

### What the evidence does not show

- There are no prospective records yet, so these comparisons cannot be made. The list is copied from `baseline-arm0.md`:

  - The primary evaluation of any arm. It needs prospective shadow records, and none exist.
  - The whole shipping rule and the class median alone against arm zero. They need class tables built only from issues that ended before each tested claim, and a shipped rule that does not exist yet. This script computes arm zero only; a rolling-origin replay of the other arms is the secondary evaluation and is not computed here.
  - The breakdown total, which needs the estimate agent that has not been built.
  - The confusion cap. The table above is a replay row; the cap is applied to prospective records.
  - Coverage of the p25 to p75 range for any arm. Arm zero states no range, and the other arms do not exist yet.
  - Any acceptance decision. The margin M, the confusion cap, the minimum evaluable coverage and the primary T are owner values that Clay has not set.

- On this data at least one class reaches the lowest floor by n of working time; the tables show which. The records that have working time are recent and from this host, not a random sample of all claims.
- Elapsed hours are an upper bound of effort. They include waiting, and the close of an issue can lag the work.
- The overhead split rests on an assumption that cannot be checked without reading message content, which is not allowed. The caveats are listed in the section on the standard allowance.
- The label names that carry the security and data-migration flag are UNVERIFIED, so the structural word of the draft registry rests on an assumption about them.
- The figures that the debate quoted in the requirements are not reproduced exactly. 82 lines were listed: 19 match, 2 give the same finding on a larger population, 42 differ, 10 have no like-for-like quoted counterpart and 9 could not be recounted. n 82; source .dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md (the quoted figures) and the comparison table below; thin status at the floors 5, 10 and 15: not thin.
- The pre-registration `preregistration.draft.json` is a draft: its acceptance fields without a value are margin M, confusion cap, minimum evaluable coverage, primary T. Its sample rule, arms, measures, threshold rule and evaluation order are named, and its owner values carry no chosen value. While it is a draft, `backtest_baseline.py report` and `backtest_baseline.py verdict` print `draft: no verdict` and give neither a pass nor a fail. Arm zero is the reference arm; no arm is judged against it in this file.

## How the claim would use the evidence instead of the model's guess

The design has these steps, in this order. Each step is a separate approval.

- Shadow (P1). The headline `Effort estimate:` stays today's number, written by the accuracy worker under today's rules. New lines appear beside it: a per-piece breakdown with its total, a class line and a basis line. No rule reads them, so they cannot change a recommendation, a tier, a chain or a launch level. A failure in the new lines is recorded and never stops a claim. Each claim leaves a record that later evaluation can use.
- The switch (P2). One commit, made only after #772 has said what the launch level Full means. In that commit the new definitions become launch inputs, the headline becomes the breakdown total, the first complexity guess leaves the accuracy worker, the cutoff of the 16-hour line is decided with its time basis named, and every restated copy of the rule changes together. Before it, you approve a before-and-after route table computed over the shadow records.
- Adoption (P3). A class median becomes the headline only if a pre-registered acceptance rule passes. The rule compares each arm with today's recorded estimate at the primary idle threshold, and a class that is thin stays out. If no arm passes, the breakdown total and the class line ship, and the launch rule stays as switched.

Until the shadow step is built and shows data, the claim uses today's number and nothing in this proposal changes it.

## What P1 to P3 would build, in what order, and what each waits for

| Phase | What it would build, in order | Gate to leave it | Blocked on |
| --- | --- | --- | --- |
| P1 shadow | First, the lookup script (checks the estimate agent's breakdown, finds the class, writes the summary lines), the filter that prepares facts for the estimate agent, the definitions file, the registry and an empty table. Second, the estimate agent and its tool guard. Third, the claim edits: the new step after the accuracy job, the summary template lines, the shadow records and the `estimate collect` command. Fourth, the promotion of the evidence tools into the package under `src/superclaude/cli/estimate/`. | The unit tests pass, and you approve each registry with its per-claim table. | Your written approval of this proposal; the merge order of the shared claim file (#774, then this work, then #773 and #891); #899 and #572, which touch the same files and run in sequence; #918, which needs its lines kept in place; #923, whose definition of complexity is read first. |
| P2 switch | The switch commit described above, with the tests. | Your written approval of the before-and-after route table. | #772 (what Full means), #774 merged, and your answers to O-4, O-5 and O-10. |
| P3 adoption | The back-test run against the pre-registration, and the adoption of an arm only if the acceptance rule passes. | The acceptance rule passes. | Prospective shadow records (none exist yet), your acceptance values (O-9) and primary idle threshold (O-1), and the hours-number decision (O-17, with #930 and #923). |

What each blocking item is, in a few plain words, as the story file and the design state it:

- #772: says what the launch level Full means; three descriptions exist today. The 16-hour line chooses between them, so this work edits that line last, after #772.
- #774: fixes the sentence "Full implements" in the claim file and its test. In the merge order of the claim file it comes before this work.
- #773: its setup command writes the Pipeline field, so its default must come from this work's launch rule, kept in one named place in the claim file that #773 calls. It comes after this work.
- #891: next steps and status moves per stage in the claim file. It comes after this work. The story file lists it as closed or already in an earlier iteration, so its current status must be read first.
- #899 (with #898): the claim summary template and the workflow depth. A change it makes to the summary template must keep this work's per-piece breakdown field, and the other way round. Its follow-up build is sequenced with this work.
- #572: records "keep" for the three issue workers, so this work can edit them. The two run in sequence, and its user map must point to the issue protocol skill, not to a frozen copy of the workers.
- #918: needs the `Stage:` and `Level:` lines to keep their place in the next-steps template. If this work changes how a level is recommended, only the copy changes.
- #923: the complexity engine. It shares one definition of complexity, of "subsystem" and of time with this work. This work reads #923's list of factors first; if #923 has none, this work defines it and #923 adopts it.
- #930: must not parse the hours line. Until O-17 is decided it uses the plan task count.

The current state of #772, #774, #773, #891, #899 and #572 is UNVERIFIED here, because this phase made no read of them. The design says to check each before the first build step of P1.

## How projected time varies with complexity

A projection is the working time of the class plus an allowance. The working time comes from this section; the allowance, for waiting for a human reply, interruptions and downtime, comes from the next section. Both are measured apart and added only at projection time.

The class figures below are copied from `table-report.md` (section "How time varies with complexity") and checked against `findings.md`. Classes with no record are left out. Elapsed hours are an upper bound; working time is shown at the middle idle threshold, 900 seconds, and the other thresholds follow in a separate table. A class with n of 2 or less shows "n only" and no figure.

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", key issue type plus recorded complexity word.

| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 |
| --- | --- | --- | --- | --- | --- |
| Bug / simple | elapsed hours at merge | 1 | n only | n only | n only |
| Bug / simple | elapsed hours at close | 1 | n only | n only | n only |
| Bug / medium | elapsed hours at merge | 4 | thin at 5, 10, 15 | 15.928 | 35.773 |
| Bug / medium | elapsed hours at close | 4 | thin at 5, 10, 15 | 15.929 | 36.931 |
| Bug / medium | active hours, idle 900 s | 1 | n only | n only | n only |
| Bug / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 10.651 | 10.651 |
| Bug / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 14.755 | 14.755 |
| Bug / complex | active hours, idle 900 s | 1 | n only | n only | n only |
| Feature / simple | elapsed hours at merge | 2 | n only | n only | n only |
| Feature / simple | elapsed hours at close | 2 | n only | n only | n only |
| Feature / medium | elapsed hours at merge | 6 | thin at 10, 15 | 5.674 | 8.681 |
| Feature / medium | elapsed hours at close | 6 | thin at 10, 15 | 8.681 | 10.464 |
| Feature / medium | active hours, idle 900 s | 1 | n only | n only | n only |
| Feature / complex | elapsed hours at merge | 10 | thin at 15 | 19.551 | 24.731 |
| Feature / complex | elapsed hours at close | 11 | thin at 15 | 16.378 | 24.261 |
| Feature / complex | active hours, idle 900 s | 2 | n only | n only | n only |
| Task / simple | elapsed hours at merge | 2 | n only | n only | n only |
| Task / simple | elapsed hours at close | 2 | n only | n only | n only |
| Task / medium | elapsed hours at merge | 1 | n only | n only | n only |
| Task / medium | elapsed hours at close | 1 | n only | n only | n only |
| no type / simple | elapsed hours at close | 5 | thin at 10, 15 | 0.880 | 0.880 |
| no type / medium | elapsed hours at merge | 8 | thin at 10, 15 | 8.128 | 11.188 |
| no type / medium | elapsed hours at close | 8 | thin at 10, 15 | 8.128 | 13.761 |
| no type / medium | active hours, idle 900 s | 1 | n only | n only | n only |
| no type / complex | elapsed hours at merge | 11 | thin at 15 | 12.732 | 21.577 |
| no type / complex | elapsed hours at close | 12 | thin at 15 | 16.370 | 49.972 |
| no type / complex | active hours, idle 900 s | 1 | n only | n only | n only |
| all types / simple | elapsed hours at merge | 5 | thin at 10, 15 | 10.577 | 14.634 |
| all types / simple | elapsed hours at close | 10 | thin at 15 | 6.664 | 10.578 |
| all types / medium | elapsed hours at merge | 19 | not thin | 8.681 | 17.784 |
| all types / medium | elapsed hours at close | 19 | not thin | 10.464 | 17.784 |
| all types / medium | active hours, idle 900 s | 3 | thin at 5, 10, 15 | 5.080 | 5.080 |
| all types / complex | elapsed hours at merge | 24 | not thin | 15.301 | 24.772 |
| all types / complex | elapsed hours at close | 26 | not thin | 16.370 | 43.804 |
| all types / complex | active hours, idle 900 s | 4 | thin at 5, 10, 15 | 1.646 | 6.737 |

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", key issue type plus complex or not complex.

| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 |
| --- | --- | --- | --- | --- | --- |
| Bug / not-complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 36.930 | 36.930 |
| Bug / not-complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 36.931 | 36.931 |
| Bug / not-complex | active hours, idle 900 s | 1 | n only | n only | n only |
| Bug / complex | elapsed hours at merge | 5 | thin at 10, 15 | 10.651 | 24.772 |
| Bug / complex | elapsed hours at close | 5 | thin at 10, 15 | 14.755 | 24.772 |
| Bug / complex | active hours, idle 900 s | 1 | n only | n only | n only |
| Feature / not-complex | elapsed hours at merge | 2 | n only | n only | n only |
| Feature / not-complex | elapsed hours at close | 2 | n only | n only | n only |
| Feature / complex | elapsed hours at merge | 16 | not thin | 15.301 | 27.293 |
| Feature / complex | elapsed hours at close | 16 | not thin | 15.487 | 23.191 |
| Feature / complex | active hours, idle 900 s | 3 | thin at 5, 10, 15 | 6.737 | 6.737 |
| Feature / no-paths | elapsed hours at close | 1 | n only | n only | n only |
| Task / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 9.745 | 9.745 |
| Task / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 9.745 | 9.745 |
| no type / not-complex | elapsed hours at merge | 5 | thin at 10, 15 | 17.784 | 18.067 |
| no type / not-complex | elapsed hours at close | 7 | thin at 10, 15 | 8.128 | 17.784 |
| no type / complex | elapsed hours at merge | 14 | thin at 15 | 9.267 | 12.732 |
| no type / complex | elapsed hours at close | 14 | thin at 15 | 10.720 | 43.810 |
| no type / complex | active hours, idle 900 s | 1 | n only | n only | n only |
| no type / no-paths | elapsed hours at close | 4 | thin at 5, 10, 15 | 0.495 | 8.697 |
| no type / no-paths | active hours, idle 900 s | 1 | n only | n only | n only |
| all types / not-complex | elapsed hours at merge | 10 | thin at 15 | 15.928 | 18.067 |
| all types / not-complex | elapsed hours at close | 12 | thin at 15 | 10.464 | 27.566 |
| all types / not-complex | active hours, idle 900 s | 1 | n only | n only | n only |
| all types / complex | elapsed hours at merge | 38 | not thin | 10.651 | 21.577 |
| all types / complex | elapsed hours at close | 38 | not thin | 13.761 | 24.261 |
| all types / complex | active hours, idle 900 s | 5 | thin at 10, 15 | 5.080 | 6.737 |

Working time at every idle threshold, for the classes that are not n only (the key issue type plus recorded complexity word has none; the other key has the rows below):

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity".

| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 |
| --- | --- | --- | --- | --- | --- |
| Feature / complex | active hours, idle 300 s | 3 | thin at 5, 10, 15 | 4.861 | 4.861 |
| Feature / complex | active hours, idle 900 s | 3 | thin at 5, 10, 15 | 6.737 | 6.737 |
| Feature / complex | active hours, idle 1800 s | 3 | thin at 5, 10, 15 | 7.339 | 7.339 |
| all types / complex | active hours, idle 300 s | 5 | thin at 10, 15 | 4.337 | 4.861 |
| all types / complex | active hours, idle 900 s | 5 | thin at 10, 15 | 5.080 | 6.737 |
| all types / complex | active hours, idle 1800 s | 5 | thin at 10, 15 | 5.580 | 7.339 |

The step ratio is the median of a class divided by the median of the next-lower complexity class of the same issue type. It is a ratio of two small samples and is thin when the smaller n is below a floor. These are all the ratios that can be printed, with both n:

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", key issue type plus recorded complexity word.

| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | medium | 4 | thin at 5, 10, 15 | 3 | 0.669 | thin at 5, 10, 15 |
| Bug / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | medium | 4 | thin at 5, 10, 15 | 3 | 0.926 | thin at 5, 10, 15 |
| Feature / complex | elapsed hours at merge | 10 | thin at 15 | medium | 6 | thin at 10, 15 | 6 | 3.445 | thin at 10, 15 |
| Feature / complex | elapsed hours at close | 11 | thin at 15 | medium | 6 | thin at 10, 15 | 6 | 1.887 | thin at 10, 15 |
| no type / medium | elapsed hours at close | 8 | thin at 10, 15 | simple | 5 | thin at 10, 15 | 5 | 9.239 | thin at 10, 15 |
| no type / complex | elapsed hours at merge | 11 | thin at 15 | medium | 8 | thin at 10, 15 | 8 | 1.567 | thin at 10, 15 |
| no type / complex | elapsed hours at close | 12 | thin at 15 | medium | 8 | thin at 10, 15 | 8 | 2.014 | thin at 10, 15 |
| all types / medium | elapsed hours at merge | 19 | not thin | simple | 5 | thin at 10, 15 | 5 | 0.821 | thin at 10, 15 |
| all types / medium | elapsed hours at close | 19 | not thin | simple | 10 | thin at 15 | 10 | 1.570 | thin at 15 |
| all types / complex | elapsed hours at merge | 24 | not thin | medium | 19 | not thin | 19 | 1.763 | not thin |
| all types / complex | elapsed hours at close | 26 | not thin | medium | 19 | not thin | 19 | 1.564 | not thin |
| all types / complex | active hours, idle 300 s | 4 | thin at 5, 10, 15 | medium | 3 | thin at 5, 10, 15 | 3 | 0.337 | thin at 5, 10, 15 |
| all types / complex | active hours, idle 900 s | 4 | thin at 5, 10, 15 | medium | 3 | thin at 5, 10, 15 | 3 | 0.324 | thin at 5, 10, 15 |
| all types / complex | active hours, idle 1800 s | 4 | thin at 5, 10, 15 | medium | 3 | thin at 5, 10, 15 | 3 | 0.332 | thin at 5, 10, 15 |

Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", key issue type plus complex or not complex.

| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bug / complex | elapsed hours at merge | 5 | thin at 10, 15 | not-complex | 3 | thin at 5, 10, 15 | 3 | 0.288 | thin at 5, 10, 15 |
| Bug / complex | elapsed hours at close | 5 | thin at 10, 15 | not-complex | 3 | thin at 5, 10, 15 | 3 | 0.400 | thin at 5, 10, 15 |
| no type / complex | elapsed hours at merge | 14 | thin at 15 | not-complex | 5 | thin at 10, 15 | 5 | 0.521 | thin at 10, 15 |
| no type / complex | elapsed hours at close | 14 | thin at 15 | not-complex | 7 | thin at 10, 15 | 7 | 1.319 | thin at 10, 15 |
| all types / complex | elapsed hours at merge | 38 | not thin | not-complex | 10 | thin at 15 | 10 | 0.669 | thin at 15 |
| all types / complex | elapsed hours at close | 38 | not thin | not-complex | 12 | thin at 15 | 12 | 1.315 | thin at 15 |

Some step ratios are below one: in those classes the next higher complexity word has a shorter median time than the word below it, so a higher word does not reliably mean a longer time on this data. Some ratios reach the highest floor.

In plain words:

- The claim would project the working time of the class of the claim plus the standard allowance. On this data at least one class reaches the lowest floor by n of working time; the tables show which. The class with the most records that have measured working time is all types / complex of the key issue type plus complex or not complex. n 5; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: thin at 10, 15.
- Elapsed hours exist for more classes and show the spread, but they include waiting, so they overstate effort.
- A step ratio is printed only where both classes have more than the n-only number of records; where one of them is n only, no ratio is printed.
- The full per-class tables, with the other idle thresholds and every figure kind, are in `findings.md` and `table-report.md`.

## Standard allowance for human replies, interruptions and downtime

The evidence phase measures, from session timestamps only, three kinds of time that are not working time:

- Human wait: time spent waiting for a human reply, counted when a long gap follows an assistant event and ends at a user event.
- Interruption: a gap longer than the interruption bound, which this proposal shows as 7200 seconds, an illustration of owner value A-4.
- Downtime: the time between two different sessions.

A fourth bucket, other idle time, is not overhead and is shown only beside it. Overhead is measured only for records with complete transcript coverage and is never folded into working time. A projection is the working time of the class plus an allowance for these three components. The allowance is Clay's owner value (A-5). This proposal shows the measured components with their n and the illustration that the policy rule computes, and it chooses no value.

The measured components, pooled over the records with complete coverage, at each idle threshold:

Source: `dataset/4ee616f7a807/table.json` and `dataset/4ee616f7a807/dataset.jsonl`, pooled over the public records with complete coverage.

| Idle seconds | n records | Active hours (sum) | Human wait (share of active) | Interruption (share of active) | Downtime (share of active) | Overhead (share of active) | Other idle time, not overhead (share of active) | Thin status of n records (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 300 | 7 | 33.008 | 6.662 (20.2 percent) | 46.273 (140.2 percent) | 26.076 (79.0 percent) | 79.012 (239.4 percent) | 0.442 (1.3 percent) | thin at 10, 15 |
| 900 | 7 | 38.637 | 3.142 (8.1 percent) | 45.107 (116.7 percent) | 25.576 (66.2 percent) | 73.825 (191.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |
| 1800 | 7 | 42.420 | 1.701 (4.0 percent) | 43.357 (102.2 percent) | 24.984 (58.9 percent) | 70.042 (165.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |

- Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

The spread of the overhead share over single records (overhead hours divided by active hours):

Source: `dataset/4ee616f7a807/dataset.jsonl`, one share per public record with complete coverage and active hours above zero.

| Idle seconds | n with active hours above zero | p25 | p50 | p75 | min | max | Records with overhead above active hours | Records where interruption is the largest component | Thin status of n with active hours above zero (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 300 | 7 | 0.294 | 1.547 | 3.401 | 0.279 | 36.181 | 4 | 4 | thin at 10, 15 |
| 900 | 7 | 0.127 | 1.196 | 2.184 | 0.118 | 20.710 | 4 | 4 | thin at 10, 15 |
| 1800 | 7 | 0.000 | 0.999 | 1.922 | 0.000 | 12.367 | 3 | 4 | thin at 10, 15 |

The components per class, as the p50 in hours and, in brackets, the p50 share of active hours. The table shows the middle idle threshold for every class and every threshold for a class that is not n only:

Source: `dataset/4ee616f7a807/table.json`, over the records with complete coverage.

| Class key | Class | Idle seconds | n records | Human wait: p50 hours (p50 share of active hours) | Interruption: p50 hours (p50 share) | Downtime: p50 hours (p50 share) | Thin status of n records (floors 5, 10 and 15) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| issue type plus recorded complexity word | Bug / medium | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Bug / complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Feature / medium | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | Feature / complex | 900 | 2 | n only | n only | n only | n only |
| issue type plus recorded complexity word | no type / medium | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | no type / complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus recorded complexity word | all types / medium | 300 | 3 | 1.233 (0.294) | 4.655 (1.073) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / medium | 900 | 3 | 0.752 (0.146) | 4.488 (0.884) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / medium | 1800 | 3 | 0.363 (0.060) | 4.238 (0.760) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / complex | 300 | 4 | 0.402 (0.043) | 8.462 (0.849) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / complex | 900 | 4 | 0.011 (0.002) | 8.296 (0.763) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus recorded complexity word | all types / complex | 1800 | 4 | 0.000 (0.000) | 8.046 (0.693) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus complex or not complex | Bug / not-complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | Bug / complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | Feature / complex | 300 | 3 | 1.024 (0.274) | 12.204 (0.849) | 0.259 (0.035) | thin at 5, 10, 15 |
| issue type plus complex or not complex | Feature / complex | 900 | 3 | 0.103 (0.007) | 11.871 (0.763) | 0.092 (0.014) | thin at 5, 10, 15 |
| issue type plus complex or not complex | Feature / complex | 1800 | 3 | 0.000 (0.000) | 11.371 (0.693) | 0.000 (0.000) | thin at 5, 10, 15 |
| issue type plus complex or not complex | no type / complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | no type / no-paths | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | all types / not-complex | 900 | 1 | n only | n only | n only | n only |
| issue type plus complex or not complex | all types / complex | 300 | 5 | 1.024 (0.279) | 4.655 (0.849) | 0.000 (0.000) | thin at 10, 15 |
| issue type plus complex or not complex | all types / complex | 900 | 5 | 0.208 (0.118) | 4.488 (0.763) | 0.000 (0.000) | thin at 10, 15 |
| issue type plus complex or not complex | all types / complex | 1800 | 5 | 0.000 (0.000) | 4.238 (0.693) | 0.000 (0.000) | thin at 10, 15 |

The computed illustration of the allowance, by the rule stored in `policy.json`:

- Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: At idle 900 s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: downtime 0 percent, human wait 10 percent, interruption 90 percent, overhead 120 percent. This is computed, not chosen. n 7; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: thin at 10, 15. Both this illustration and the pooled figures above rest on few records.

The checks and caveats of these figures:

- Records with at least one failure, among the records checked: 0 of 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
- UNVERIFIED: a line of type user can also be a tool result, so a long wait for a tool is counted as a human wait. The two cannot be told apart without reading message content, which is not allowed.
- When sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime). So downtime can be overstated and human wait understated for such records.
- The interruption bound (7200 seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.
- Only records with complete coverage have overhead figures. They are recent and host-specific, and the overhead share is above one hundred percent in the pooled figures, so the figures say how large the measured overhead was on these records and not what a standard allowance should be.

What the figures say: On these records the measured overhead is larger than the working time itself at every idle threshold, and the largest component is interruption. Each figure carries its own thin status, and none of them says what a standard allowance should be.

The form of the allowance is a decision (A-5). The answers and the recommendation are in the entry for A-5 below.

## Decisions for Clay

Each entry has the question, why it matters, what each answer does, a recommendation and the data of this phase that bears on it. A recommendation is not a decision. Where the data of this phase does not inform a choice, the entry says "Needs Clay" and gives no recommendation; the debate's own recommendation is then named for reference only. No value that belongs to Clay is chosen anywhere in this file. A number shown beside a decision is an illustration or a measurement.

### O-1: Which idle threshold is primary, and which thresholds are reported?

- Question: Active working time adds up the gaps between the events of a session, but counts each gap at no more than an idle threshold. Which threshold is the primary one, and which others are reported beside it?
- Why it matters: The threshold decides how many hours a record has. The acceptance check for any estimate method is made at the primary threshold, and the time basis of the launch cutoff is the active time at it.
- What each answer does:
  - Name one primary threshold and a list to report: active hours at the primary threshold become the time basis of the acceptance check and of the cutoff, and the others stay shown beside it. The policy file holds 300, 900 and 1800 seconds as an illustration only.
  - Name no primary threshold: every figure stays shown side by side, but the back-test cannot reach a pass, because its acceptance rule is made at one primary threshold and a missing threshold forbids a pass.
- Recommendation: Needs Clay. The data of this phase shows how much the figures move with the threshold, but it does not say which threshold is right, so none is given.
- Data from this phase:
  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
  - Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
  - The working time of the one class that is not n only is printed at each threshold in the section "How projected time varies with complexity".

### O-2: Which clock end is primary?

- Question: Is the end of the clock the merge of the last linked pull request, or the close time of the issue?
- Why it matters: Every elapsed and active figure runs from a start to an end, and the end decides which records are used. An issue closed with no merged pull request has no merge end.
- What each answer does:
  - Merge primary, the close time recorded beside it: figures use the records with a merged pull request; the issues with none are their own population and are reported apart.
  - Close primary: every record has an end, but the close can lag the work, so figures run longer than the work took.
- Recommendation: Recommended (not a decision): merge primary, with the close time beside it and close-only issues as their own population. This is the debate's recommendation. The data of this phase is consistent with it: the merge end exists for fewer records than the close end, so the two ends describe different populations and both need to be shown.
- Data from this phase:
  - Public records with elapsed hours at the merge end: 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
  - Public records with elapsed hours at the close end: 55. n 55; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
  - Claim comment to the merge of the last linked pull request: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 7 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

### O-3: What is the thin-evidence floor?

- Question: How many records must a class have before its figure may be used as more than an illustration?
- Why it matters: A class below the floor is thin and is not used as a headline. With the floor unset, every class is thin.
- What each answer does:
  - A low floor: more classes count, but a median of few records is a weak anchor. The research cited in the requirements says that few records give an order of magnitude and not a precise percentile (F1).
  - A high floor: fewer classes count and most stay on the model's number, but each class that counts rests on more records.
  - No floor set: every class is thin and no class figure can become a headline.
- Recommendation: Needs Clay. The data of this phase shows what each floor would leave, but it does not say which floor is right. The floors 5, 10 and 15 are an illustration, and an earlier fixed value was withdrawn as hard-coded.
- Data from this phase:
  - The class with the most records that have measured working time is all types / complex of the key issue type plus complex or not complex. n 5; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: thin at 10, 15.
  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
  - all types / medium of the key issue type plus recorded complexity word has records with elapsed hours at close at the floor 15 or above. n 19; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: not thin.
  - all types / complex of the key issue type plus recorded complexity word has records with elapsed hours at close at the floor 15 or above. n 26; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: not thin.
  - Feature / complex of the key issue type plus complex or not complex has records with elapsed hours at close at the floor 15 or above. n 16; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: not thin.
  - all types / complex of the key issue type plus complex or not complex has records with elapsed hours at close at the floor 15 or above. n 38; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: not thin.
  - The thin status of every class at each floor is in the tables of the section "What the evidence shows and does not show".

### O-4: Does complexity lose its hour bands, with Complex becoming structural?

- Question: Today the word complex is set partly by hours and partly by an undefined "more than one subsystem". Should the hour bands go, so that Complex means two or more registry entries touched or a security or data-migration flag?
- Why it matters: It decides what the Complexity word means at the switch, which single-entry work is routed as complex, and what the class key is.
- What each answer does:
  - (a) Yes, Complex is structural: the word no longer depends on hours; it depends on the registry you review. The routes of single-entry work can change.
  - (b) A structural size fact split at a fitted cut: the word follows a measured size and a cut that must be fitted and approved.
  - (c) Two words, with every consumer remapped: the claim keeps two classes, and every place that reads the word is changed in the same commit.
- Recommendation: Recommended (not a decision): (a), as all three advocates of the debate recommended. The data of this phase is consistent with it and cannot confirm it, because it has not been back-tested and the structural word depends on a draft registry that you have not reviewed. The per-claim table of that draft is in `registry-per-claim.md`.
- Data from this phase:
  - The word and the hours disagree when a feature is recorded complex with an estimate at or under 16 hours, or recorded simple or medium with an estimate over 16 hours: 3 of 19 features (15.8 percent). n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
  - Simple or medium features with an estimate over 16 hours: 0 of 8 simple and medium features; the largest estimate of a simple or medium feature is 12 hours. n 8; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

### O-5: Where is the simple-medium band on the breakdown total?

- Question: On the active-time basis, at how many hours does simple end and medium begin for work that is not complex?
- Why it matters: It decides the chain row, the tier line and the route of not-complex work after the switch.
- What each answer does:
  - A band at a stated number of hours: the word follows the breakdown total. One advocate recommended a band, shown as an illustration in `policy.json`.
  - Decide it together with the cutoff of the 16-hour line (O-10): the band and the cutoff are chosen in one approval, as another advocate recommended, since a band only restates past labelling.
- Recommendation: Needs Clay. The data of this phase shows where the recorded values lie, below, but it does not favour one band value over another.
- Data from this phase:
  - Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
  - Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
  - The most common value is 8 hours, 11 of 55 numeric estimates (20.0 percent). n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
  - The largest recorded simple estimate is smaller than the smallest recorded medium estimate, so the two sets of values do not overlap and any band between them reproduces today's words for these records.

### O-6: Which range quantiles does the class line show?

- Question: Does the class line show the range from the p25 to the p75, or a higher quantile?
- Why it matters: It decides the class range, the trigger of the `Estimate check:` line and the coverage measure of the back-test.
- What each answer does:
  - p25 to p75: a range around the median; it is what every table in this proposal prints.
  - A higher quantile, as in the planning practice the research cites (F2): a more cautious upper end, which changes the trigger and the coverage measure.
- Recommendation: Needs Clay. The data of this phase does not inform the choice, so none is given.
- Data from this phase:
  - None bears on this choice. The tables print p25, p50 and p75 only because the policy file names them as the illustration.

### O-7: Do claims with no adopted class, or a thin class, get their own launch clause?

- Question: When a claim has no class that can be used, or a thin one, does it get its own clause in the launch rule?
- Why it matters: It decides whether the `Estimate basis:` line becomes a launch input.
- What each answer does:
  - (a) No clause: the breakdown total routes like any other number.
  - (b) A conservative clause, with its own case for bugs: a claim with no usable class is routed by that clause.
- Recommendation: Needs Clay. The data of this phase only shows how often such a clause would apply, below; it does not say whether to have one. For reference, the debate requires such a clause, if wanted, to be its own Launch level rule clause that you approve.
- Data from this phase:
  - On the data of this phase at least one class reaches the lowest floor by n of working time, so a clause for thin classes would not apply to that class.
  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

### O-8: Which evaluation is primary?

- Question: Is the primary evaluation of an estimate method the prospective shadow records, or a rolling-origin replay of past claims?
- Why it matters: It decides how long it takes until an arm can pass the acceptance rule and how much hindsight can leak into the result.
- What each answer does:
  - (a) Prospective shadow records are primary, with the replay as a sensitivity row: no hindsight, but records accumulate slowly.
  - (b) The replay is primary: a result can come at once, but it rests on a registry and definitions written with knowledge of later paths.
- Recommendation: Recommended (not a decision): (a) primary and (b) as a sensitivity row, as all three advocates of the debate recommended. The data of this phase supports it: no prospective record exists yet, and a replay would rest on the few records that have working time.
- Data from this phase:
  - Not yet possible: the primary evaluation of any arm. It needs prospective shadow records, and none exist.
  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

### O-9: What are the acceptance values?

- Question: What are the margin M, the confusion cap (the largest share of predicted-versus-actual disagreement) and the minimum evaluable coverage, fixed before the first run?
- Why it matters: An arm can be adopted only if it passes the acceptance rule, which needs all three. Below the minimum coverage the class arm is "not evaluable".
- What each answer does:
  - Values set before the first run: the back-test can reach a pass or a fail.
  - Any value left empty: the measurement script refuses to give a verdict, and no arm can pass.
- Recommendation: Needs Clay. No source proposes a value, and the policy file holds none. The measured error of today's number is shown below to give a scale for the margin, not to set it.
- Data from this phase:
  - Arm zero, all records, against elapsed hours at merge: median absolute log2 error 1.149, within a factor of two 43.8 percent, within a factor of four 75.0 percent, median signed log2 0.199. n 48; source evidence/baseline-arm0.md; thin status at the floors 5, 10 and 15: not thin.
  - Arm zero, all records, against elapsed hours at close: median absolute log2 error 1.153, within a factor of two 41.8 percent, within a factor of four 70.9 percent, median signed log2 0.014. n 55; source evidence/baseline-arm0.md; thin status at the floors 5, 10 and 15: not thin.
  - Arm zero, all records, against active hours, idle 900 s: median absolute log2 error 1.362, within a factor of two 42.9 percent, within a factor of four 71.4 percent, median signed log2 1.362. n 7; source evidence/baseline-arm0.md; thin status at the floors 5, 10 and 15: thin at 10, 15.
  - Arm zero, all records, against active hours plus overhead, idle 900 s: median absolute log2 error 0.819, within a factor of two 57.1 percent, within a factor of four 71.4 percent, median signed log2 -0.253. n 7; source evidence/baseline-arm0.md; thin status at the floors 5, 10 and 15: thin at 10, 15.

### O-10: Does the 16-hour line stay or move?

- Question: After #772 says what Full means, does the 16-hour line (a feature over it only plans, at or under it also builds) stay, or move to a tested value, and on which time basis? Which candidate cutoffs are listed beforehand?
- Why it matters: It is the cutoff in the switch commit and in every restated copy of the rule.
- What each answer does:
  - Stay: the line keeps its value, with the time basis named beside it.
  - Move to a tested value: the line changes in the switch commit, with its time basis named; the back-test first reports, for features, a two-sided table of estimated side against measured side at the line and at each listed candidate.
  - A probability form ("worktree when the class share above the line exceeds p"): a reported arm only, never a launch input.
- Recommendation: Needs Clay. The data of this phase cannot test the line yet, because the measured side exists for only a few features. The debate recommended deciding it in the same approval as O-5; that is named for reference only.
- Data from this phase:
  - Features with an estimate at or under 16 hours: 11 of 19 (57.9 percent); over 16 hours: 8 of 19. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
  - Features with authoritative active hours: 3 of 19 features. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
  - The other 16 of the 19 features have no authoritative active hours, so their measured side cannot be filled at any idle threshold and they are not in the two-sided tables of findings.md. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.

### O-11: How is the estimate agent's path ban enforced?

- Question: The estimate agent must not read the claim summaries and other files that hold earlier estimates. Is that enforced by an instruction plus an audit of its tool calls in transcripts, or by a hook that blocks the call?
- Why it matters: It decides whether the isolation is mechanical, and what one hook script costs to build.
- What each answer does:
  - (a) Instruction plus audit: no new code, but the audit depends on transcripts being kept, which is UNVERIFIED, and the rest is an accepted risk.
  - (b) A per-agent hook that blocks the call before it runs: isolation is mechanical, at the cost of one hook script.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, two of the three advocates adopted (b), and the third preferred (a) while shadow-only and (b) before the switch if the audit finds a read of the `.dev/` folder.
- Data from this phase:
  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

### O-12: Which tier runs the estimate agent?

- Question: Does the estimate agent run on the tier served to Member users, which is the tier of `issue-worker-t2`, or on another tier with a fallback?
- Why it matters: It decides the quality of the estimate and which output the back-test validates.
- What each answer does:
  - The Member-user tier: no fallback is needed and one model's output is back-tested.
  - Another tier with a fallback: estimates may come from different models for different users, and the back-test then validates a mix.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocate who addressed it recommended the Member-user tier.
- Data from this phase:
  - None bears on this choice.

### O-13: After the switch, what happens on an invalid breakdown?

- Question: When the estimate agent's breakdown is invalid after the switch, does the claim retry once and then stop with the error `E-WORKER-NO-OUTPUT`, or follow another policy?
- Why it matters: It decides whether a bad estimate can stop a claim.
- What each answer does:
  - Retry once, then stop: a claim never goes on with a bad breakdown, at the cost that a bad estimate can stop it.
  - A separately approved policy: the claim goes on in some defined way; the policy must be approved on its own.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, two advocates recommended retry once then stop, and one asked for a separately approved policy.
- Data from this phase:
  - None bears on this choice.

### O-14: Does create mode's depth-to-Complexity map change?

- Question: The mode that files issues maps a depth to a Complexity value. Should that map point at the same definition of complexity, or should its value be relabelled "filing depth" or "documentation depth"?
- Why it matters: It decides one line of the create reference and the meaning of the Complexity issue field.
- What each answer does:
  - Point it at the same definition: the Complexity field means one thing everywhere, at the cost of changing how issues are filed.
  - Relabel its value: filing keeps its own scale under another name, and the Complexity field is no longer read as claim complexity.
- Recommendation: Needs Clay. The data of this phase does not inform the choice, and no source recommends one.
- Data from this phase:
  - None bears on this choice.

### O-15: Which IronbellyOrg repositories are in scope?

- Question: Is only the repository `IronbellyOrg/IronClaude` in scope, or are others named by you?
- Why it matters: It decides the population, which repositories the table covers and which need a registry.
- What each answer does:
  - IronClaude only: the class figures describe one repository, and a claim in another repository gets today's behaviour.
  - Other repositories named by you: they join the population, and each needs its own registry before its structural word can be used.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. The survey treats a repository as in scope when it holds at least one claim comment, and it left the decision open.
- Data from this phase:
  - Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
  - Records of non-public repositories, held back so that no per-record figure of them is stored here: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.

### O-16: Is a later, audited Jev yes-or-no question worth running?

- Question: Jev is the model service of the earlier experiments that the story file treats as precedent only. Is a later, audited question to it, for example "more than one subsystem?", worth running under a #611 grant?
- Why it matters: Nothing in this work depends on it, since no live call was made and none is planned here.
- What each answer does:
  - Yes, later: a separate piece of work, with the data-sharing permission and the cost approval decided then.
  - No: the question is dropped.
- Recommendation: Needs Clay. The data of this phase does not inform the choice.
- Data from this phase:
  - None bears on this choice.

### O-17: Does the claim keep a separate hours number, or adopt the band of #923?

- Question: Does the claim keep its own hours number, or adopt the band that #923 produces?
- Why it matters: It decides the source of #930 and the format of the summary.
- What each answer does:
  - Keep the hours number: the headline stays a number of hours, and #930 keeps using the plan task count until another source exists.
  - Adopt the band: the headline becomes a band, and the summary format and #930's source change.
- Recommendation: Needs Clay. The data of this phase does not inform the choice.
- Data from this phase:
  - None bears on this choice.

### O-18: Who rebuilds the table and the registry, how often, and with which retry bound?

- Question: Who rebuilds the table and the registry, how often, and how many times may an acquisition retry before it stops?
- Why it matters: It decides how stale the table can become, whether the registry-hash test fails, and what happens when a publication fails.
- What each answer does:
  - A named owner and a cadence: the table stays fresh and the test that compares hashes passes after each rebuild.
  - No owner or cadence: the table goes stale, and the test fails when the registry changes.
  - The retry bound: a larger bound survives a flaky network for longer; a smaller one stops sooner. Exhausting the bound aborts the run instead of publishing. The policy file holds the plan default as an illustration.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. The rebuild commands are in `README.md` of the evidence folder.
- Data from this phase:
  - None bears on this choice.

### O-19: Is a git archive export in a temporary folder outside the worktree rule?

- Question: The replay reads old code from an export of an earlier commit in a temporary folder. Does the rule that every working copy is a worktree cover such an export?
- Why it matters: It decides how the replay may read historical code.
- What each answer does:
  - Confirm the export is outside the rule: the replay reads code from the export.
  - Refuse: the replay reads only through `git show`.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocate who addressed it asked you to confirm.
- Data from this phase:
  - None bears on this choice.

### O-20: Which issue was the original "one folder rated complex" case?

- Question: Can you name the issue that was the original case of one folder being rated complex?
- Why it matters: It becomes the regression fixture for the registry.
- What each answer does:
  - Name it: the fixture uses that issue.
  - Leave it: the fixture uses the cases that the per-claim table already identifies.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. The fixed list of completed complex claims that map to one entry is in `registry-per-claim.md`.
- Data from this phase:
  - None bears on this choice.

### O-21: Which residual risks are accepted?

- Question: The risks section of the requirements marks some risks "accepted residual": R-9, R-12, R-17 and R-18, and R-10 in part. Do you accept each, with the detection stated there?
- Why it matters: It decides what the design does not claim to prevent.
- What each answer does:
  - Accept a risk: the design ships with it, and its detection is the only guard.
  - Do not accept a risk: a mitigation must be added before the build.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocates accepted them with the detection stated.
- Data from this phase:
  - None bears on this choice.

### A-1: What happens when the estimate agent runs where its guard cannot?

- Question: The design says that if the estimate agent runs where the tool guard cannot work (a plugin install, or an untrusted project folder), the claim records `isolation: instruction-only` on the shadow record and the run is excluded from the primary evaluation. Do you confirm that rule (design decision DD-3), together with O-11?
- Why it matters: A record made without the guard is not comparable with one made with it.
- What each answer does:
  - Confirm the rule: unguarded runs stay out of the primary evaluation but are still recorded.
  - Change the rule: the design names no other rule, so you would name one and the design would be revised.
- Recommendation: Needs Clay. The data of this phase does not inform the choice.
- Data from this phase:
  - None bears on this choice.

### A-2: Where are the shadow records kept, and are they tracked in git?

- Question: The design proposes keeping shadow records in `.dev/estimation/shadow/` of the repository. The rule of the repository stages `.dev/tasks/` always and never `.dev/issues/`, and `.dev/estimation/` is neither. Are the shadow records tracked in git, kept local only, or kept elsewhere?
- Why it matters: It decides whether the evaluation can read the records from a clean checkout.
- What each answer does:
  - Tracked in git under that path: every checkout and the pull requests see them.
  - Local only: the records stay private to the host, and the back-test can read only what one host holds.
  - Another place: you name it.
- Recommendation: Needs Clay. The data of this phase does not inform the choice. It shows only that none exist yet.
- Data from this phase:
  - Not yet possible: the primary evaluation of any arm. It needs prospective shadow records, and none exist.

### A-3: Where do the evidence tools and their tests live in P0?

- Question: The design names `tests/estimate/` for the tests of the evidence tools. The plan put the tools and their tests under `.dev/estimation/tools/` instead, because no file under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` may change before you approve, and the project's test run does not collect `.dev/`. Do you accept the departure?
- Why it matters: The tests run with their own command and not with the project's test run, until they move.
- What each answer does:
  - Accept it for the evidence phase, and move the tools and their tests with the code into the package in P1, as the design does.
  - Ask for the tests in `tests/estimate/` now: that is a change under `tests/` before the approval, so it needs your explicit word.
- Recommendation: Needs Clay. The data of this phase does not inform the choice.
- Data from this phase:
  - None bears on this choice.

### A-4: What is the interruption bound?

- Question: A gap in working time longer than a bound is an interruption, and a shorter wait for a human reply is human wait. What is the bound?
- Why it matters: The bound moves time between the interruption and human-wait components, and so changes the allowance in each.
- What each answer does:
  - A larger bound: more long gaps count as human wait, fewer as interruptions.
  - A smaller bound: more long gaps count as interruptions, fewer as human wait.
  - The policy file holds 7200 seconds as an illustration only.
- Recommendation: Needs Clay. The data of this phase shows how the split moves, but it does not say which bound is right, so none is given.
- Data from this phase:
  - Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
  - The interruption bound (7200 seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.

### A-5: What is the standard allowance, in what form and with what value?

- Question: A projection is the working time of the class plus an allowance for waiting for a human reply, interruptions and downtime. What form does the allowance take, and what is its value?
- Why it matters: Overhead is measured apart from working time, but a projection needs one number. The form decides what the number depends on, and the value decides how large it is.
- What each answer does:
  - A share of working time per component: each of human wait, interruption and downtime has its own share, so the allowance grows with the size of the work and each part can be reviewed alone.
  - Fixed hours per day per component: the allowance follows elapsed days and not the size of the work.
  - One total share of working time: the simplest form, but it hides which part moves.
  - The value, in any form, is yours. The policy file stores it with no illustration chosen, and the computed illustration is printed below.
- Recommendation: Recommended (not a decision), for the form only: a share of working time per component, per complexity class only where n reaches the floor, otherwise the pooled figure. The value needs Clay.
- Data from this phase:
  - Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: At idle 900 s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: downtime 0 percent, human wait 10 percent, interruption 90 percent, overhead 120 percent. This is computed, not chosen. n 7; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: thin at 10, 15. Both this illustration and the pooled figures above rest on few records.
  - Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.

### A-6: How does the claim estimate scale with complexity?

- Question: Once the evidence is used, how does the projected time vary with the complexity class of the claim?
- Why it matters: It decides whether the class figure replaces the model's number, scales from the simplest class, or only sits beside it.
- What each answer does:
  - One class median per complexity class: the projection of a class is the median working time of that class plus the allowance. It needs enough records in each class.
  - The class median scaled by the step ratio from the simplest class: the projection starts from the simplest class and multiplies by the step ratios. It needs the simplest class and each step ratio to rest on enough records.
  - Keep the model's number and show the class figure beside it: the headline stays the model's, and the class figure is information only.
- Recommendation: Recommended (not a decision): one class median per complexity class where n reaches the floor, else show the class figure beside the model's number. On the data of this phase at least one class reaches the lowest floor by n of working time, so the first branch of the recommended rule would apply to it.
- Data from this phase:
  - The class with the most records that have measured working time is all types / complex of the key issue type plus complex or not complex. n 5; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: thin at 10, 15.
  - Some step ratios are below one: in those classes the next higher complexity word has a shorter median time than the word below it, so a higher word does not reliably mean a longer time on this data. Some ratios reach the highest floor.

## How to approve

You record the approval in two places: the pull request that carries this work, and the story file `.dev/iterations/iteration-3/stories/721.md`. The pull request is opened with `/sc:pr-submit --monitor 3` from the branch `clayphi/issue-721` into `integration` of `IronbellyOrg/IronClaude`; its number does not exist yet when this file is written. A reply in either place names the snapshot identifier and the proposal version, for example: "Approved: snapshot 4ee616f7a807, proposal version 1." To ask for changes instead, name the decisions to change and say so in the same places.

A second planning run for P1 to P3 starts only after that approval is on record. Any change to a file listed above, the four files of the snapshot or the two evidence documents, after the approval needs a new version of this proposal and a new approval. The approvals at later gates (each registry with its per-claim table, the before-and-after route table, and the cost of re-running estimates on past issues) are separate and are not given by this one.
