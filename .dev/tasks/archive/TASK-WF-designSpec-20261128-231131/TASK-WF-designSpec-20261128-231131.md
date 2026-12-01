---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261128-231131
version: "1"
priority: Medium
created_date: "2026-11-28"
---

# Evidence phase (P0) for the evidence-based claim estimate, issue 721

Source: ./source.md
Goal: Deliver the first deliverable the owner asked for, the evidence and a proposal for Clay, and nothing else: a reproducible dataset of how long finished issues took, per-class distributions with sample sizes and thin-evidence lists, a source-coverage report, a draft subsystem registry with a per-claim table, a draft back-test pre-registration, and a plain-English proposal that lists every decision Clay must make. No product code is built; Clay approves the evidence and the proposal in writing before any later plan runs.

## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded, plans P1 to P3.
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) except this package's own artifacts. No file under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`; tests run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them).
- GitHub access is read-only and every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path); no write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd` and `gitBranch` values are used (requirement FR-71).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage) is chosen: each is reported at the research example values or at several values, labelled as illustration.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.

## Phase 1: Policy, layout and the visibility gate

## Task 1: Freeze the measurement policy and create the folder layout

Create `.dev/estimation/policy.json`, `.dev/estimation/README.md`, `.dev/estimation/.gitignore` and the empty package marker `.dev/estimation/tools/__init__.py`. `policy.json` holds, as plain JSON, the rules the source fixes before any figure is computed: the gap rule `min(gap, T)` for active time, the reporting idle thresholds 300, 900 and 1800 seconds (5, 15 and 30 minutes, the research example named in the requirements that ./source.md builds on, labelled "illustration, owner value O-1"), the clock-start event list in precedence order with the rule that the earliest event wins and the order only breaks ties, the clock-end rule (merge of the last linked pull request, with the close time recorded beside it, close-only issues as their own population), the three pull-request link channels (closing reference, a branch named `issue-<N>`, a closing keyword in the body), the class keys (issue type plus recorded complexity word, for evidence only, and issue type plus `complex` or `not-complex` from the draft registry), the range quantiles p25, p50 and p75 with nearest-rank computation, the sample-floor sensitivity values 5, 10 and 15 (illustration, owner value O-3) and the fixed list of exclusion and rejection reasons. `README.md` explains in plain words what lives where and which paths are local only. `.dev/estimation/.gitignore` contains the single line `local/`.

Acceptance criteria:
- `.dev/estimation/policy.json` parses as JSON, contains every item above under named keys, and holds no null except the owner values that the plan does not choose, which are present as explicit `"owner_value": true` markers.
- `.dev/estimation/.gitignore` makes `git check-ignore .dev/estimation/local/x.json` succeed and leaves `.dev/estimation/policy.json` not ignored.
- A later tool that reads the policy records its SHA-256 in the dataset manifest, so the policy is demonstrably fixed before any record is computed.

## Task 2: Build the visibility gate and the output router

Depends on: Task 1

Create `.dev/estimation/tools/visibility.py` and `.dev/estimation/tools/test_visibility.py`. The gate takes `<owner>/<repo>`, calls `gh api repos/<owner>/<repo>` read-only, and returns `public` only when the response says `visibility` is `public` and the repository is not archived for write purposes; every other answer, including an error, returns `non_public`. The router maps `public` to `.dev/estimation/dataset/<snapshot>/` and `non_public` to `.dev/estimation/local/<snapshot>/` and refuses to write a per-record file anywhere else; for a non-public repository it also exposes a function that writes the aggregate-only counts file under the committed path.

Acceptance criteria:
- Tests with recorded `gh` responses show: a public repository routes to the committed path; a private one, an archived one, a 404 and a network error route to the local path; a per-record write to the committed path for a non-public repository raises an error.
- Every `gh` call in the module names the repository explicitly (the test greps the module for any `gh` call without a repository argument and finds none).

## Phase 2: Acquisition of raw data

## Task 3: Survey the organisation for repositories that hold claim data

Depends on: Task 2

Create `.dev/estimation/tools/survey.py` and `.dev/estimation/tools/test_survey.py`. The survey lists the `IronbellyOrg` repositories (`gh repo list IronbellyOrg --limit 200`), and for each repository counts closed issues, closed issues with an issue type, issues with a comment containing the hidden claim marker `sc:issue:claim` that the claim template writes (using `gh search issues` with `--match comments` and the `--repo` scoped form, recording whether a search result reached its 1000-result cap), and, for the repositories that hold claims, how many closed issues carry the Complexity issue field (read through `gh api repos/<owner>/<repo>/issues/<n>/issue-field-values`; the first act of this task is to confirm that this endpoint answers a GET, and the result is recorded as VERIFIED or UNVERIFIED). It writes `.dev/estimation/dataset/<snapshot>/survey.json` for public repositories and counts only for non-public ones.

Acceptance criteria:
- `survey.json` lists every repository returned by `gh repo list`, with `claim_issues`, `closed_issues`, `typed_closed_issues`, `complexity_field_filled`, a `cap_reached` flag and a `visibility` value; a repository that cannot be read is listed with its error, not omitted.
- The survey states which repositories are in the in-scope population for the dataset: those with at least one claim comment. Repositories without claims are named as out of scope with their count of zero (owner decision O-15 stays open).
- Tests with recorded responses cover a cap-reached search, an unreadable repository and a repository with no claims.

## Task 4: Acquire raw issue, comment, pull request and edit-history data

Depends on: Task 3

Create `.dev/estimation/tools/acquire.py` and `.dev/estimation/tools/test_acquire.py`. For each in-scope repository from Task 3, acquire read-only: closed issues with `createdAt`, `closedAt`, `stateReason`, type and labels; every comment of each claimed issue, paginated in full with each comment's `createdAt`, `updatedAt` and body; the merged pull requests with `mergedAt`, head branch name, body and the full changed-file list through `gh api repos/<owner>/<repo>/pulls/<n>/files` with pagination (a plain `gh pr view --json files` stops at 100 files and is not used for paths); the issue timeline for cross-referenced and closing pull requests; and, for claim comments only, the `userContentEdits` history through `gh api graphql` with pagination. Each response is stored under `raw/` of the snapshot folder routed by Task 2 with a `.sha256` file beside it, and the exact query text goes into the manifest. Retries are bounded (the bound is a plan default of three attempts, labelled owner decision O-18); exhaustion or a truncated enumeration aborts the run instead of publishing.

Acceptance criteria:
- Tests with recorded responses show: a pull request with 250 files yields all 250 paths; a truncated enumeration fails the run with a named error; a retry bound of three is enforced; the `.sha256` files match the stored JSON.
- No call writes to GitHub: the test greps `acquire.py` for `-X POST`, `-X PATCH`, `-X PUT`, `-X DELETE`, `gh issue comment`, `gh issue edit`, `gh pr create` and finds none.
- A run against the in-scope repositories produces the `raw/` tree and the manifest query text; the number of files acquired per kind is printed and stored in `.dev/estimation/dataset/<snapshot>/acquire-summary.json` (counts only for non-public repositories).

## Phase 3: Clock, link channels and dataset records

## Task 5: Build dataset records with start, end and link channels

Depends on: Task 4

Create `.dev/estimation/tools/records.py` and `.dev/estimation/tools/test_records.py`. From the raw data it builds one record per closed issue in the field order of section 3.1 of ./source.md: record key, repository, number, completion reason, issue type, the create-time Complexity field and the claim-time complexity, the claim-time effort estimate parsed from the claim comment's `Effort estimate` and `Complexity` lines (and the summary file under `.dev/issues/<N>/issue-summary.md` of this checkout when it exists, as a cross-check only), claim comment `createdAt` and `updatedAt`, the claimant kind, the start event with `start_kind`, the merged pull requests with their link channel and changed paths, `closed_at`, the end event with `end_kind`, `elapsed_hours`, quality flags and sources with content hashes. Rules: the earliest listed event is the start and the list order only names the event on a tie; a start before the claim comment carries the flag `pre-claim`; a claim comment whose `updatedAt` differs from `createdAt` is flagged; an issue with no linked merged pull request goes to the close-only population; an ambiguous link gives a null authoritative end; a record whose claim estimate exceeds its claim-to-close wall clock is flagged `estimate-exceeds-wallclock`; records that break the single-agent, pre-claim or re-claim assumptions are flagged, not dropped. Every exclusion and rejection gets exactly one reason from the policy list and a line in `rejects.jsonl` with its locator.

Acceptance criteria:
- Tests cover: earliest-event start and tie naming; the `pre-claim`, `start=first-commit` and `updatedAt` flags; the three link channels; a close-only issue; an ambiguous link; the wall-clock flag; a claim comment with no parseable hours (rejected with a reason, never silently dropped).
- Included plus excluded records equal the number of closed issues in the in-scope repositories for the run, and the test asserts the sum.
- The schema test fails on a missing field, an unknown `schema_version` or a duplicate record key.

## Task 6: Make the build reproducible and write the manifest

Depends on: Task 5

Create `.dev/estimation/tools/build_dataset.py` and `.dev/estimation/tools/test_build_dataset.py`. The entry point reads `policy.json`, runs the acquisition output through `records.py`, and writes `dataset.jsonl`, `rejects.jsonl` and `manifest.json` into the routed snapshot folder. Serialisation is deterministic: fixed key order, sorted records, numbers printed from `decimal.Decimal`, no run timestamp in any output file, and a snapshot identifier equal to the first 12 hexadecimal characters of the SHA-256 of the policy hash joined with the source hashes. The manifest lists the policy SHA-256, the source file hashes, the query texts, the extractor version, the included and excluded counts and the date the raw data was captured.

Acceptance criteria:
- A test that builds the same recorded inputs twice produces byte-identical `dataset.jsonl`, `rejects.jsonl` and `manifest.json`, and the stored raw JSON matches its stored hash.
- The builder refuses to run when `.dev/estimation/policy.json` is missing and says why.
- Running the builder on the live data writes a snapshot folder under `.dev/estimation/dataset/` (public repositories) or `.dev/estimation/local/` (non-public ones) and prints the snapshot identifier.

## Phase 4: Active working time

## Task 7: Build the transcript adapter

Depends on: Task 2

Create `.dev/estimation/tools/adapters.py`, `.dev/estimation/tools/transcripts.py` and `.dev/estimation/tools/test_transcripts.py`. `adapters.py` defines one interval record (`source`, `issue_key`, `start`, `end`, `session_id`) and a registry of adapters, so a stub adapter added in a test is aggregated without any change to the aggregation code. `transcripts.py` scans `~/.claude/projects/*/*.jsonl`, reads only each line's `timestamp`, `sessionId`, `cwd`, `gitBranch` and `type` keys (never message content), attributes a session to an issue when `cwd` ends in `issue-<N>` or `gitBranch` ends in `issue-<N>` or contains `issue-<N>-`, and emits intervals between consecutive events. The two existing parsers `.dev/tasks/done/TASK-WF-writeTheP0LivePl-20261103-215902/artifacts/lc1-session-analysis-hb.py` and `session-hbcover.py` are read as models and are not modified. Output goes under `.dev/estimation/local/` only, because transcripts are private to the host.

Acceptance criteria:
- Tests with synthetic JSONL lines show: attribution by `cwd`, by branch, and non-attribution of an unrelated session; a line without a timestamp is skipped; a stub adapter is aggregated unchanged.
- A grep of the stored output finds no message text: a fixture transcript containing a marker sentence in a message body leaves that sentence out of every output file.
- A first run prints the coverage figures that answer the open questions of the source: the oldest transcript timestamp found, the number of transcript files, the number of issues with at least one attributed session, and the number of attributed sessions per repository, and writes them to `.dev/estimation/local/<snapshot>/transcript-coverage.json`.

## Task 8: Compute active time at each idle threshold and attach it to the records

Depends on: Task 6, Task 7

Create `.dev/estimation/tools/active_time.py` and `.dev/estimation/tools/test_active_time.py`, and extend `.dev/estimation/tools/build_dataset.py` to call it. For each issue it takes every adapter's intervals between the record's start and end, sorts the events, adds `min(gap, T)` for each gap at each threshold of the policy, and reports both the union of overlapping sessions and the summed agent-hours. Coverage is `complete` only when attributed sessions span the start-to-end window within one threshold at each end, `partial` when they cover some of it, and `unavailable` when there are none. Partial or unavailable coverage leaves the authoritative active hours null; no elapsed time, zero, transcript lifetime or completion heartbeat is substituted.

Acceptance criteria:
- Tests show: two overlapping sessions give the union as active time and the sum as agent-hours; a gap longer than T adds exactly T; a gap equal to T adds T; a record with partial coverage keeps null authoritative hours at every threshold; a record with no sessions is `unavailable`.
- The records written by `build_dataset.py` carry `active_hours_by_threshold` with the three policy thresholds and an `active_coverage` value, and the rebuild-twice test of Task 6 still passes.

## Task 9: Survey the other possible time sources

Depends on: Task 3

Create `.dev/estimation/evidence/source-survey.md` from read-only inspection. For each of the Orca worker records (dispatch and `worker_done` times, found through the read-only `orca` commands listed by `orca --help` and `orca orchestration --help`), the issue-watcher audit records written by `src/superclaude/cli/issue_watch/audit.py` and read by `src/superclaude/cli/issue_watch/cycle.py` (`approved_at`, `launched`, `claimed` events and where the files live), the pull-request monitor log defined in `src/superclaude/pr_submit/models.py`, and the plan ledgers `progress.md` under `.dev/tasks/done/`, state whether the source is reachable from this host, how far back it goes, how many of the issues in the dataset it covers, and whether it identifies an issue directly. Nothing is added to the dataset by this task; anything that cannot be read is marked UNVERIFIED with the command that was tried and its output.

Acceptance criteria:
- `.dev/estimation/evidence/source-survey.md` has one section per source with the fields reachable, history depth, issue coverage count, identifies an issue (yes or no), and the exact commands run; no section is empty.
- The file lists every source it could not read under a heading `UNVERIFIED sources` with the reason.

## Phase 5: Distributions, subsystem proxies and findings

## Task 10: Build the class table with sample sizes and thin-class illustrations

Depends on: Task 8

Create `.dev/estimation/tools/table.py` and `.dev/estimation/tools/test_table.py`. From a snapshot's records it writes `table.json` and `table-report.md` in the snapshot folder: per class key (issue type plus recorded complexity word; the rows keyed by issue type plus `complex` or `not-complex` are added when `.dev/estimation/subsystems.json` exists, and Task 11 re-runs this tool after drafting that registry) and per idle threshold, the sample size n, p25, p50, p75, minimum and maximum by the nearest-rank rule `element floor((n-1)p)` of the sorted list, for elapsed hours and for active hours separately. The table holds no issue number and no stored `thin` field. The report lists, for each of the floors 5, 10 and 15 (illustration only, owner value O-3), which classes would be thin, and names every class with n of 2 or less as `n only`.

Acceptance criteria:
- Tests with a fixed list of numbers check each quantile against a hand-computed value, n of 0, 1 and 2, and a class with all values equal.
- `table.json` contains no issue number (a test greps it for `#` followed by a digit and for any `record_key`).
- The report states n for every class, and states in its first paragraph how many records have authoritative active hours and how many have elapsed time only.

## Task 11: Draft the subsystem registry and the per-claim table

Depends on: Task 10

Create `.dev/estimation/subsystems.json` (a draft for the repository `IronbellyOrg/IronClaude`: entries with a name, a one-line capability, the contract or state boundary it owns and path prefixes, an `ignore` list of `.dev/` and `.claude/`, and `restates` links for documents that restate a source), `.dev/estimation/tools/classify_paths.py`, `.dev/estimation/tools/test_classify_paths.py` and `.dev/estimation/evidence/registry-per-claim.md`. The classifier applies the `ignore` list, matches each path to the longest prefix, counts distinct entries, lists unmatched paths as `unmapped:<top folder>`, and counts a `restates` path as 0 only when the change also touches a listed source and as 1 otherwise. `registry-per-claim.md` lists, for every completed claim in the dataset with a linked merged pull request, its entry count, its recorded complexity word, the complexity word the structural rule would give (complex when two or more entries or a security or data-migration flag, else not complex), the launch level and chain row the recorded word gives today (from `refs/claim.md` Wave 5 step 3 and `refs/chains.md`), and the ones the structural word would give, and a fixed list of the completed complex claims whose paths map to one entry.

Acceptance criteria:
- Tests pass for: one folder under one entry counts 1; a source, its test, its sync copy and its plugin mirror count 1; two entries in one folder count 2; an unmatched path is listed as `unmapped:<top folder>`; a `restates` path counts 0 with a listed source and 1 without; an entry with an empty name, capability, boundary or prefix list fails validation.
- The per-claim table covers every completed claim with a linked merged pull request and states the share of paths that were mapped, ignored or unmapped; it flags, but does not hide, the claims where the structural word differs from the recorded word.
- The draft carries a header saying it is a proposal that Clay reviews and that the granularity of the registry decides routes; no complexity cutoff, band or floor is chosen in it.
- After the registry exists, `.dev/estimation/tools/table.py` is run again and `table.json` and `table-report.md` contain the rows keyed by issue type plus `complex` or `not-complex`, with n for each.

## Task 12: Write the findings with their caveats

Depends on: Task 9, Task 11

Create `.dev/estimation/evidence/findings.md` from the dataset and table. It reports, each with its n, its source and its caveats: the share of claims whose recorded complexity equals the scout's first guess (read from `.dev/issues/*/scout.md` and `issue-summary.md` of this checkout; the sample is local to this checkout and says so), how many recorded estimates exceed the claim-to-close wall-clock time and under which assumptions that bound holds, how recorded estimates cluster (the distinct values and their counts), how many estimates are at or under 16 hours for features and how the recorded complexity word and the hours disagree for features (the two-sided 16-hour table of requirement FR-53, with elapsed and active hours where active hours exist), how many records have authoritative active hours, and how the claim-time figures differ from the figures the debate advocates quoted in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 3 (each difference is listed, none is hidden). A final section lists every UNVERIFIED source, every thin class, and every owner value that the figures depend on.

Acceptance criteria:
- Every figure in `findings.md` states n and the file or table it was computed from; a figure with n under 10 is labelled thin.
- The 16-hour table shows, for features, the estimate side against the measured side at each threshold where active hours exist, and says plainly where it cannot be filled.
- The comparison with the quoted figures lists each figure of the merged requirements' evidence table that was recounted, the new value, and whether it matches.

## Phase 6: Back-test design and the proposal for Clay

## Task 13: Draft the pre-registration and run the baseline arm

Depends on: Task 11

Create `.dev/estimation/preregistration.draft.json`, `.dev/estimation/tools/backtest_baseline.py`, `.dev/estimation/tools/test_backtest_baseline.py` and `.dev/estimation/evidence/baseline-arm0.md`. The draft names: the sample rule and the exclusions with reasons from `rejects.jsonl`; the arms (the recorded claim estimate; the whole shipping rule as one arm; the class median alone as a reported arm only); the measures (median absolute log2 factor error, the share within a factor of 2 and of 4, signed log2 bias, coverage of the p25 to p75 range, launch agreement, and the predicted-versus-actual confusion table on `complex` and `not-complex`); the idle-threshold sensitivity rule (a decision that flips between thresholds is `threshold-sensitive`); the evaluation order (prospective shadow records primary, rolling-origin replay secondary, leave-one-out a sensitivity row); and the acceptance fields margin M, confusion cap, minimum evaluable coverage and primary T, all left null with `"owner_value": true`. The baseline script computes only arm 0, the recorded estimate against measured elapsed and active hours, with n per class and per threshold.

Acceptance criteria:
- The draft is named `preregistration.draft.json` and the baseline script refuses to treat it as a final pre-registration (a test shows that a file with null acceptance fields makes the script print `draft: no verdict` and exit without a pass or fail).
- `baseline-arm0.md` reports each measure for arm 0 with n and threshold, marks every class with n under 10 as thin, and says which comparisons cannot be made yet because there is no prospective data.
- Tests cover the factor-error computation on hand-computed pairs, the within-2x and within-4x shares, the signed bias and the coverage measure.

## Task 14: Write the proposal for Clay

Depends on: Task 12, Task 13

Create `.dev/estimation/evidence/proposal.md` and `.dev/estimation/evidence/README.md`. The proposal is written in plain English for a reader who has seen none of this work. It opens with a table of what is done and what is next. It states what the evidence shows and does not show (with the sample sizes, thin classes and source coverage), how the claim would use the evidence instead of the model's guess (the three phases of the design: today's number until a reviewed switch, the breakdown Total after it, a class median only if a pre-registered rule passes), what P1 to P3 would build and in which order, and what each stays blocked on (#772, #774, #773, #891, #899, #572, #918, #923, #930). It then lists every decision of Clay, O-1 to O-21 of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 13 and the two added by section 10 of ./source.md, one at a time: the question, why it matters in one or two sentences, what each answer does, the recommendation, and the data from this phase that bears on it; decisions the data does not inform are marked as needing Clay without a recommendation. `README.md` in the same folder indexes the evidence files, the snapshot identifier and how to rebuild it.

Acceptance criteria:
- `proposal.md` contains an entry for each of O-1 to O-21 and for the two added decisions, each with the answer lines (what each answer would do), and no entry chooses a value that the plan marks as owned by Clay without labelling it a recommendation.
- Every number in `proposal.md` is copied from `findings.md`, `table-report.md` or `baseline-arm0.md` with its n, and the proposal names the snapshot identifier it was built from.
- `git diff --name-only` against `origin/integration` lists only paths under `.dev/estimation/` and this package, with no path under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/`.
- The proposal ends with the exact next step for Clay (approve the snapshot and the proposal, or reply with changes) and states that a second planning run for P1 to P3 starts only after that approval.
