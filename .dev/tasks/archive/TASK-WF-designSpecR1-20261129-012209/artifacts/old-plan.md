---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpecR1-20261129-002528
version: "1"
priority: Medium
created_date: "2026-11-29"
---

# Evidence phase (P0) for the evidence-based claim estimate, issue 721 (revision 1)

Source: ./source.md
Goal: Deliver the first deliverable the owner asked for, the evidence and a proposal for Clay, and nothing else: a reproducible dataset of how long finished issues took, per-class distributions with sample sizes and thin-evidence lists, a source-coverage report, a draft subsystem registry with a per-claim table, a draft back-test pre-registration, and a plain-English proposal that lists every decision Clay must make. No product code is built; Clay approves the evidence and the proposal in writing before any later plan runs. This revision repairs the nine blocking findings of section 12 of ./source.md and does not repeat the findings listed there.

## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded, plans P1 to P3.
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd` and `gitBranch` values are used (requirement FR-71).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds.
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration. No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.

## Phase 1: Policy, layout, baseline and the visibility gate

## Task 1: Freeze the measurement policy, create the layout and save the scope baseline

Create `.dev/estimation/policy.json`, `.dev/estimation/README.md`, `.dev/estimation/.gitignore` and the empty package marker `.dev/estimation/tools/__init__.py`. `policy.json` holds, as plain JSON, the rules the source fixes before any figure is computed: the gap rule `min(gap, T)` for active time; the reporting idle thresholds 300, 900 and 1800 seconds as the illustration of owner value O-1 (5, 15 and 30 minutes, the research example named in the requirements that ./source.md builds on); the clock-start event list in precedence order with the rule that the earliest event wins and the order only breaks ties (claim comment, first commit of a linked pull request, first attributed transcript event, watcher and worker events where a source exists); the clock-end rule as the illustration "merge of the last linked pull request, with the close time recorded beside it" under owner value O-2, with close-only issues as their own population; the three pull-request link channels (closing reference, a branch named `issue-<N>`, a closing keyword in the body); the class keys (issue type plus recorded complexity word, for evidence only, and issue type plus `complex` or `not-complex` from the draft registry); the range quantiles p25, p50 and p75 with nearest-rank computation; the sample-floor illustration values 5, 10 and 15 under owner value O-3; the acquisition retry bound with plan default 3 under owner value O-18; and the fixed list of exclusion and rejection reasons. Each owner value is an object with an `illustration` field and `"owner_value": true`. `README.md` explains in plain words what lives where and which paths are local only. `.dev/estimation/.gitignore` contains the single line `local/`.

The same task saves the scope baseline for the final check of Task 14 first, before it creates any other file and before any other task changes one: `./artifacts/base-commit.txt` holds the output of `git rev-parse HEAD`; `./artifacts/untracked-baseline.txt` holds the output of `git ls-files --others --exclude-standard`; `./artifacts/ignored-baseline.txt` holds the output of `git ls-files --others --ignored --exclude-standard -- .claude`.

Acceptance criteria:
- `.dev/estimation/policy.json` parses as JSON, contains every item above under named keys, and every owner value (O-1, O-2, O-3, O-18 and the others named in the Constraints) is an object that holds an `illustration` value and `"owner_value": true`; no owner value is null.
- `.dev/estimation/.gitignore` makes `git check-ignore .dev/estimation/local/x.json` succeed and leaves `.dev/estimation/policy.json` not ignored.
- The three baseline files exist in `./artifacts/`, `base-commit.txt` holds a 40-character commit hash that equals `git rev-parse HEAD` at the time of the task, and the untracked baseline lists the folders that already existed before this plan ran.

## Task 2: Build the visibility gate and the output router

Depends on: Task 1

Create `.dev/estimation/tools/visibility.py` and `.dev/estimation/tools/test_visibility.py`. The gate takes `<owner>/<repo>`, calls `gh api repos/<owner>/<repo> --method GET`, and returns `public` only when the response says `visibility` is `public` and the repository is not archived; every other answer, including an error, returns `non_public`. The router maps `public` to `.dev/estimation/dataset/pending/` and `non_public` to `.dev/estimation/local/pending/` while a snapshot is being built, and exposes a `finalize(snapshot_id)` function that renames the `pending` folder to the snapshot identifier (Task 6 and Task 8 call it); it refuses to write a per-record file anywhere else; for a non-public repository it also exposes a function that writes the aggregate-only counts file under the committed path.

Acceptance criteria:
- Tests with recorded `gh` responses show: a public repository routes to the committed pending path; a private one, an archived one, a 404 and a network error route to the local pending path; a per-record write to the committed path for a non-public repository raises an error; `finalize` renames `pending` to the given identifier and refuses to overwrite an existing identifier folder.
- A test shows that every `gh api repos/...` call in the module carries `--method GET` and names its repository explicitly, and that no query text in the module contains `mutation`.

## Phase 2: Acquisition of raw data

## Task 3: Survey the organisation for repositories that hold claim data

Depends on: Task 2

Create `.dev/estimation/tools/survey.py` and `.dev/estimation/tools/test_survey.py`. The survey lists the `IronbellyOrg` repositories (`gh repo list IronbellyOrg --limit 200`), and for each repository counts closed issues, closed issues with an issue type, issues with a comment containing the hidden claim marker `sc:issue:claim` that the claim template writes, counted as `claim_issues` (all states) and `claim_issues_closed` (using `gh search issues` with `--match comments` and the `--repo` scoped form, recording whether a search result reached its 1000-result cap), and, for the repositories that hold claims, how many closed issues carry the Complexity issue field (read through `gh api repos/<owner>/<repo>/issues/<n>/issue-field-values --method GET`; the first act of this task is to confirm that this endpoint answers a GET, and the result is recorded as VERIFIED or UNVERIFIED). It runs a recall check before it trusts a zero: the search must find the claim comment of issue 721 in `IronbellyOrg/IronClaude`, a known positive, and the result is recorded as `recall_check` (`found` or `not_found`); on `not_found` the survey stops with a named error and does not treat any repository with zero hits as having no claims. It writes `.dev/estimation/dataset/pending/survey.json` for public repositories and counts only for non-public ones.

Acceptance criteria:
- `survey.json` lists every repository returned by `gh repo list`, with `claim_issues`, `claim_issues_closed`, `closed_issues`, `typed_closed_issues`, `complexity_field_filled`, a `cap_reached` flag, a `visibility` value and the `recall_check` result; a repository that cannot be read is listed with its error, not omitted.
- The survey states which repositories are in the in-scope population for the dataset: those with at least one claim comment. Repositories without claims are named as out of scope with their count of zero (owner decision O-15 stays open). An in-scope population of zero repositories stops the run with a named error.
- Tests with recorded responses cover a cap-reached search, an unreadable repository, a repository with no claims, a recall check that finds the known positive and a recall check that does not (the run stops).

## Task 4: Acquire raw issue, comment, pull request, commit and edit-history data

Depends on: Task 3

Create `.dev/estimation/tools/acquire.py` and `.dev/estimation/tools/test_acquire.py`. For each in-scope repository from Task 3, acquire read-only: closed issues with `createdAt`, `closedAt`, `stateReason`, type and labels; every comment of each claimed issue, paginated in full with each comment's `createdAt`, `updatedAt` and body; the merged pull requests with `mergedAt`, head branch name, body, the `changed_files` count and the full changed-file list through `gh api repos/<owner>/<repo>/pulls/<n>/files --method GET` with pagination (a plain `gh pr view --json files` stops at 100 files and is not used for paths); the commit times of each merged pull request through `gh api repos/<owner>/<repo>/pulls/<n>/commits --method GET` with pagination, so that the first-commit start event exists; the issue timeline for cross-referenced and closing pull requests; and, for claim comments only, the `userContentEdits` history through `gh api graphql` with pagination (stored for later phases; no P0 task reads it). Each response page is stored under `raw/` of the pending folder routed by Task 2, split so that no stored page exceeds 1000 KB, written with exactly one final newline and no trailing spaces, with a `.sha256` file beside it that hashes the stored bytes; the exact query text goes into the manifest. The retry bound is read from `policy.json` (illustration 3, owner value O-18); exhaustion or a truncated enumeration aborts the run instead of publishing. A pull request whose acquired path count is lower than its `changed_files` count, or whose `changed_files` is 3000 or more (the endpoint's cap), gets the quality flag `files_truncated` and is not silently complete.

Acceptance criteria:
- Tests with recorded responses show: a pull request with 250 files yields all 250 paths; a pull request whose `changed_files` is 3000 or whose path count falls short gets `files_truncated`; a truncated enumeration fails the run with a named error; the retry bound is read from `policy.json` and enforced at a configured value other than the illustration; the `.sha256` files match the stored bytes; a stored page ends with one newline, has no trailing spaces and is under 1000 KB (an oversize page is split).
- No call writes to GitHub: a test greps `acquire.py` for `-X POST`, `-X PATCH`, `-X PUT`, `-X DELETE`, `gh issue comment`, `gh issue edit`, `gh pr create` and `mutation` and finds none, and checks that every `gh api repos/...` call carries `--method GET`.
- A run against the in-scope repositories produces the `raw/` tree and the manifest query text in the pending folder; the number of files acquired per kind is printed and stored in `acquire-summary.json` (counts only for non-public repositories).

## Phase 3: Clock, link channels and dataset records

## Task 5: Build dataset records with start candidates, end and link channels

Depends on: Task 4

Create `.dev/estimation/tools/records.py` and `.dev/estimation/tools/test_records.py`. From the raw data it builds one record per closed issue in the field order of section 3.1 of ./source.md: schema version, record key, repository, number, URL, completion reason, issue type, the create-time Complexity field and the claim-time complexity, the claim-time effort estimate parsed from the claim comment's `Effort estimate` and `Complexity` lines with its source (and the summary file under `.dev/issues/<N>/issue-summary.md` of this checkout when it exists, as a cross-check only), claim comment `createdAt` and `updatedAt`, the claimant kind, the provisional start event with `start_kind` (claim comment or first commit of a linked pull request; Task 8 resolves the final start once transcript intervals exist), the merged pull requests with their link channel and changed paths, `closed_at`, the end event with `end_kind`, `elapsed_hours` from the provisional start, `subsystems` (null here; Task 11 fills it), quality flags and sources with content hashes. Rules: the earliest listed event is the start and the list order only names the event on a tie; a start before the claim comment carries the flag `pre-claim`; a claim comment whose `updatedAt` differs from `createdAt` is flagged; an issue with no linked merged pull request goes to the close-only population; an ambiguous link gives a null authoritative end; a record whose claim estimate exceeds its claim-to-close wall clock is flagged `estimate-exceeds-wallclock`; records that break the single-agent, pre-claim or re-claim assumptions are flagged, not dropped. Every exclusion and rejection gets exactly one reason from the policy list and a line in `rejects.jsonl` with its locator. A population guard fails the run with a named error when included plus excluded records are zero, or when, for any in-scope repository, the number of closed issues acquired with a claim comment differs from the `claim_issues_closed` count of the survey.

Acceptance criteria:
- Tests cover: earliest-event start and tie naming; the `pre-claim`, `start=first-commit` and `updatedAt` flags; the three link channels; a close-only issue; an ambiguous link; the wall-clock flag; a claim comment with no parseable hours (rejected with a reason, never silently dropped); the population guard on an empty population and on a survey count mismatch.
- Included plus excluded records equal the number of closed issues in the in-scope repositories for the run, and the test asserts the sum.
- The schema test fails on a missing field, an unknown `schema_version` or a duplicate record key.

## Task 6: Make the build reproducible and write the manifest

Depends on: Task 5

Create `.dev/estimation/tools/build_dataset.py` and `.dev/estimation/tools/test_build_dataset.py`. The entry point reads `policy.json`, runs the acquisition output through `records.py`, and writes `dataset.jsonl`, `rejects.jsonl` and `manifest.json` into the pending folder. Serialisation is deterministic: fixed key order, sorted records, numbers printed from `decimal.Decimal`, no run timestamp in any output file, one final newline and no trailing spaces. The manifest lists the policy SHA-256, the gap rule and every idle threshold copied from the policy, the source file hashes, the query texts, the extractor version, the included and excluded counts and the date the raw data was captured, and has a `snapshot_id` field that stays null until a task finalizes the snapshot. The snapshot identifier is the first 12 hexadecimal characters of the SHA-256 of the policy hash joined with the source hashes, the hash of the transcript interval file when it exists, and the registry hash (or the word `none`); `finalize` (Task 2) renames the pending folder to it. This task builds records only; Task 8 adds the transcript intervals and finalizes the first snapshot.

Acceptance criteria:
- A test that builds the same recorded inputs twice produces byte-identical `dataset.jsonl`, `rejects.jsonl` and `manifest.json`, and the stored raw JSON matches its stored hash.
- `manifest.json` holds the SHA-256 of `policy.json`, the gap rule and the idle thresholds, and the builder refuses to run when `.dev/estimation/policy.json` is missing and says why.
- A test shows that a changed registry hash gives a different snapshot identifier and that a changed transcript interval file gives a different one.
- Running the builder on the live data writes a pending folder under `.dev/estimation/dataset/` (public repositories) or `.dev/estimation/local/` (non-public ones).

## Phase 4: Active working time

## Task 7: Build the transcript adapter

Depends on: Task 3

Create `.dev/estimation/tools/adapters.py`, `.dev/estimation/tools/transcripts.py` and `.dev/estimation/tools/test_transcripts.py`. `adapters.py` defines one interval record (`source`, `issue_key`, `start`, `end`, `session_id`, `agent_kind`) and a registry of adapters, so a stub adapter added in a test is aggregated without any change to the aggregation code. `transcripts.py` scans `~/.claude/projects/*/*.jsonl` and the subagent transcripts one level deeper, `~/.claude/projects/*/*/subagents/*.jsonl`, reads only each line's `timestamp`, `sessionId`, `cwd`, `gitBranch` and `type` keys (never message content), and emits intervals between consecutive events; subagent intervals carry `agent_kind: subagent` and count towards summed agent-hours. It attributes a session to an issue when a path component of `cwd` is `issue-<N>` (so a session started in a subfolder of the worktree counts) or `gitBranch` ends in `issue-<N>` or contains `issue-<N>-`, and derives the repository from the worktree folder name (the component before `issue-<N>`, for example `IronClaude` in `.../worktrees/IronClaude/issue-721`) or, when `cwd` is absent, from the transcript project folder name; the repository name is mapped to `<owner>/<repo>` through the in-scope list of Task 3, and a name that maps to zero or to two repositories is recorded as `ambiguous` and not attributed. The two existing parsers `.dev/tasks/done/TASK-WF-writeTheP0LivePl-20261103-215902/artifacts/lc1-session-analysis-hb.py` and `session-hbcover.py` are read as models and are not modified. The scan runs once and writes one interval file, `.dev/estimation/local/pending/transcript-intervals.jsonl`; Task 8 reads only that file, and its hash is one of the snapshot sources. Output goes under `.dev/estimation/local/` only, because transcripts are private to the host.

Acceptance criteria:
- Tests with synthetic JSONL lines show: attribution by `cwd` component, by branch, and non-attribution of an unrelated session; a session started in a subfolder of the worktree is attributed; two repositories that share an issue number are kept apart by the derived repository; an ambiguous repository name is not attributed; a subagent transcript is read and marked `agent_kind: subagent`; a line without a timestamp is skipped; a stub adapter is aggregated unchanged.
- A grep of the stored output finds no message text: a fixture transcript containing a marker sentence in a message body leaves that sentence out of every output file.
- A first run prints the coverage figures that answer the open questions of the source: the oldest transcript timestamp found, the number of transcript files and of subagent files, the number of issues with at least one attributed session, and the number of attributed sessions per repository, and writes them to `.dev/estimation/local/pending/transcript-coverage.json`.

## Task 8: Resolve the start, compute active time at each idle threshold and finalize the snapshot

Depends on: Task 6, Task 7

Create `.dev/estimation/tools/active_time.py` and `.dev/estimation/tools/test_active_time.py`, and extend `.dev/estimation/tools/build_dataset.py` to call it. For each record it first resolves the final start: the earliest of the listed events, now including the first attributed transcript event, and recomputes `start_kind`, `elapsed_hours` and the `pre-claim` flag. It then takes every adapter's intervals between the resolved start and the end, sorts the events, adds `min(gap, T)` for each gap at each threshold of the policy, and reports both the union of overlapping sessions and the summed agent-hours. Coverage is `complete` only when attributed sessions span the start-to-end window within one threshold at each end, `partial` when they cover some of it, and `unavailable` when there are none. Partial or unavailable coverage leaves the authoritative active hours null; no elapsed time, zero, transcript lifetime or completion heartbeat is substituted. The task then finalizes the snapshot: it computes the identifier of Task 6 from the policy hash, the source hashes, the transcript interval file hash and the registry hash (`none` at this stage), writes `snapshot_id` into the manifest and calls `finalize`.

Acceptance criteria:
- Tests show: two overlapping sessions give the union as active time and the sum as agent-hours; a gap longer than T adds exactly T; a gap equal to T adds T; a record with partial coverage keeps null authoritative hours at every threshold; a record with no sessions is `unavailable`; a record whose first transcript event precedes its claim comment gets that event as its start, `start_kind` naming it, a recomputed `elapsed_hours` and the `pre-claim` flag; a record with no transcript but a first commit before the claim comment gets `start=first-commit`.
- The records written by `build_dataset.py` carry `active_hours_by_threshold` with the thresholds of the policy and an `active_coverage` value; a test asserts that every record's set of `idle_seconds` equals the threshold list in the manifest; the rebuild-twice test of Task 6 still passes with the interval file in place.
- The pending folder is renamed to the computed identifier and the manifest holds it.

## Task 9: Survey the other possible time sources

Depends on: Task 3, Task 8

Create `.dev/estimation/evidence/source-survey.md` from read-only inspection. For each of the Orca worker records (dispatch and `worker_done` times, found through the read-only `orca` commands listed by `orca --help` and `orca orchestration --help`), the issue-watcher audit records written by `src/superclaude/cli/issue_watch/audit.py` and read by `src/superclaude/cli/issue_watch/cycle.py` (`approved_at`, `launched`, `claimed` events and where the files live), the pull-request monitor log defined in `src/superclaude/pr_submit/models.py`, and the plan ledgers `progress.md` under `.dev/tasks/done/`, state whether the source is reachable from this host, how far back it goes, how many of the issues in the finalized Task 8 snapshot it covers (the snapshot identifier is named in the file), and whether it identifies an issue directly. Nothing is added to the dataset by this task; anything that cannot be read is marked UNVERIFIED with the command that was tried and its output.

Acceptance criteria:
- `.dev/estimation/evidence/source-survey.md` has one section per source with the fields reachable, history depth, issue coverage count, identifies an issue (yes or no), and the exact commands run; no section is empty.
- The file lists every source it could not read under a heading `UNVERIFIED sources` with the reason, and names the snapshot identifier its coverage counts were taken from.

## Phase 5: Distributions, subsystem proxies and findings

## Task 10: Build the class table with sample sizes and thin-class illustrations

Depends on: Task 8

Create `.dev/estimation/tools/table.py` and `.dev/estimation/tools/test_table.py`. From a snapshot's records it writes `table.json` and `table-report.md` in the snapshot folder: per class key (issue type plus recorded complexity word) and per idle threshold, the sample size n, p25, p50, p75, minimum and maximum by the nearest-rank rule `element floor((n-1)p)` of the sorted list, for elapsed hours at both clock ends (merge, and close) and for active hours separately. The rows keyed by issue type plus `complex` or `not-complex` are added by Task 11, which extends this tool. The table holds no issue number and no stored `thin` field. The report lists, for each of the floors 5, 10 and 15 (illustration of owner value O-3), which classes would be thin, and names every class with n of 2 or less as `n only`.

Acceptance criteria:
- Tests with a fixed list of numbers check each quantile against a hand-computed value, n of 0, 1 and 2, and a class with all values equal.
- `table.json` contains no issue number (a test greps it for `#` followed by a digit and for any `record_key`).
- The report states n for every class, states in its first paragraph how many records have authoritative active hours and how many have elapsed time only, and reports elapsed hours at both clock ends.
- Two builds of `table.json` and `table-report.md` from the same snapshot are byte-identical (fixed row and key order, Decimal printing, no run timestamp), checked by comparing the two outputs.

## Task 11: Draft the subsystem registry, the classifier and the per-claim table

Depends on: Task 10

Create `.dev/estimation/subsystems.json` (a draft for the repository `IronbellyOrg/IronClaude`: entries with a name, a one-line capability, the contract or state boundary it owns and path prefixes, an `ignore` list of `.dev/` and `.claude/`, and `restates` links for documents that restate a source), `.dev/estimation/tools/classify_paths.py`, `.dev/estimation/tools/test_classify_paths.py` and `.dev/estimation/evidence/registry-per-claim.md`. `classify_paths.py` is the one and only path classifier. It applies the `ignore` list, matches each path to the longest prefix, counts distinct entries, lists unmatched paths as `unmapped:<top folder>`, and counts a `restates` path as 0 only when the change also touches a listed source and as 1 otherwise. The structural word is `complex` when two or more entries are touched or the security or data-migration flag is set, else `not-complex`; the flag is read from the issue labels `security` and `data-migration` acquired in Task 4, a record with neither label is not flagged, and the source of the flag is listed in the per-claim file as UNVERIFIED until the label names are confirmed. The task then extends `table.py` to call `classify_paths.py` for the rows keyed by issue type plus `complex` or `not-complex`, rebuilds the dataset with the registry so that every record carries `subsystems` (a new snapshot identifier, because the registry hash is an input; the first snapshot is kept), and re-runs the table on the new snapshot. `registry-per-claim.md` lists, for every completed claim in the dataset with a linked merged pull request, its entry count, its recorded complexity word, the complexity word the structural rule would give, the launch level and chain row the recorded word gives today (from `refs/claim.md` Wave 5 step 3 and `refs/chains.md` of the issue protocol skill), and the ones the structural word would give, and a fixed list of the completed complex claims whose paths map to one entry.

Acceptance criteria:
- Tests pass for: one folder under one entry counts 1; a source, its test, its sync copy and its plugin mirror count 1; two entries in one folder count 2; an unmatched path is listed as `unmapped:<top folder>`; a `restates` path counts 0 with a listed source and 1 without; an entry with an empty name, capability, boundary or prefix list fails validation; a record with the label `security` is `complex` with one entry.
- A dataset-wide test fails when any path of any dataset pull request is neither mapped, ignored nor listed as unmapped, and a planted unmapped path makes it fail.
- After the rebuild, every record of the new snapshot carries `subsystems`, `table.json` and `table-report.md` contain the rows keyed by issue type plus `complex` or `not-complex` with n for each, and two builds of the two files are byte-identical.
- The per-claim table covers every completed claim with a linked merged pull request and states the share of paths that were mapped, ignored or unmapped; it flags, but does not hide, the claims where the structural word differs from the recorded word.
- The draft carries a header saying it is a proposal that Clay reviews and that the granularity of the registry decides routes; no complexity cutoff, band or floor is chosen in it.

## Task 12: Write the findings with their caveats

Depends on: Task 9, Task 11

Create `.dev/estimation/evidence/findings.md` from the dataset and table of the snapshot built in Task 11. It reports, each with its n, its source and its caveats: the share of claims whose recorded complexity equals the scout's first guess (read from `.dev/issues/*/scout.md` and `issue-summary.md` of this checkout; the sample is local to this checkout and says so), how many recorded estimates exceed the claim-to-close wall-clock time and under which assumptions that bound holds, how recorded estimates cluster (the distinct values and their counts), how many estimates are at or under 16 hours for features and how the recorded complexity word and the hours disagree for features (the two-sided 16-hour table of requirement FR-53, with elapsed and active hours where active hours exist), how many records have authoritative active hours, and how the claim-time figures differ from the figures the debate advocates quoted in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 3 (each difference is listed, none is hidden). A final section lists every UNVERIFIED source, every class that is thin at each illustration floor, and every owner value that the figures depend on.

Acceptance criteria:
- Every figure in `findings.md` states n and the file or table it was computed from, and states its thin status at the illustration floors 5, 10 and 15 (owner value O-3); no single floor is applied.
- The 16-hour table shows, for features, the estimate side against the measured side at each threshold where active hours exist, and says plainly where it cannot be filled.
- The comparison with the quoted figures lists each figure of the merged requirements' evidence table that was recounted, the new value, and whether it matches.

## Phase 6: Back-test design and the proposal for Clay

## Task 13: Draft the pre-registration and run the baseline arm

Depends on: Task 11

Create `.dev/estimation/preregistration.draft.json`, `.dev/estimation/tools/backtest_baseline.py`, `.dev/estimation/tools/test_backtest_baseline.py` and `.dev/estimation/evidence/baseline-arm0.md`. The draft names: the sample rule and the exclusions with reasons from `rejects.jsonl`; the arms (the recorded claim estimate; the whole shipping rule as one arm; the class median alone as a reported arm only); the measures (median absolute log2 factor error, the share within a factor of 2 and of 4, signed log2 bias, coverage of the p25 to p75 range, launch agreement, and the predicted-versus-actual confusion table on `complex` and `not-complex`); the idle-threshold sensitivity rule (a decision that flips between thresholds is `threshold-sensitive`); the evaluation order (prospective shadow records primary, rolling-origin replay secondary, leave-one-out a sensitivity row); and the acceptance fields margin M, confusion cap, minimum evaluable coverage and primary T, each stored as an object with `"owner_value": true` and no illustration chosen. The baseline script computes only arm 0, the recorded estimate against measured elapsed and active hours, with n per class and per threshold, using the latest snapshot.

Acceptance criteria:
- The draft is named `preregistration.draft.json` and the baseline script refuses to treat it as a final pre-registration (a test shows that a file with unset acceptance fields makes the script print `draft: no verdict` and exit without a pass or fail).
- `baseline-arm0.md` reports each measure for arm 0 with n and threshold, shows thin status at the illustration floors 5, 10 and 15 (owner value O-3), and says which comparisons cannot be made yet because there is no prospective data.
- Tests cover the factor-error computation on hand-computed pairs, the within-2x and within-4x shares, the signed bias and the coverage measure.

## Task 14: Write the proposal for Clay and check the scope

Depends on: Task 12, Task 13

Create `.dev/estimation/tools/scope_check.py`, `.dev/estimation/tools/test_scope_check.py`, `.dev/estimation/evidence/proposal.md` and `.dev/estimation/evidence/README.md`. `scope_check.py` reads the three baseline files saved in `./artifacts/` by Task 1, then lists the tracked changes against the saved commit (`git diff --name-only <saved commit>`), the files that are untracked now (`git ls-files --others --exclude-standard`) minus the untracked baseline, and the ignored files under `.claude/` now minus the ignored baseline; it passes only when every listed path lies under `.dev/estimation/`, this package, `.dev/reflect/` or `docs/memory/reflect/`, and prints each path outside them. The proposal is written in plain English for a reader who has seen none of this work. It opens with a table of what is done and what is next, and carries a version line (`version: 1`). It states what the evidence shows and does not show (with the sample sizes, thin classes at each illustration floor, and source coverage), how the claim would use the evidence instead of the model's guess (the three phases of the design: today's number until a reviewed switch, the breakdown Total after it, a class median only if a pre-registered rule passes), what P1 to P3 would build and in which order, and what each stays blocked on (#772, #774, #773, #891, #899, #572, #918, #923, #930). It then lists every decision of Clay, O-1 to O-21 of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 13 and the three added decisions (the two of section 10 of ./source.md, and the departure from `tests/estimate/` named in the Constraints), one at a time: the question, why it matters in one or two sentences, what each answer does, the recommendation, and the data from this phase that bears on it; decisions the data does not inform are marked as needing Clay without a recommendation. The proposal names the snapshot identifier it was built from and lists the SHA-256 of `dataset.jsonl`, `table.json`, `table-report.md` and `manifest.json` of that snapshot, so that an approval that names the identifier and the version names these bytes. It ends by asking Clay to reply in the pull request and in the story file, naming the snapshot identifier and the proposal version, to approve or to ask for changes, and states that a second planning run for P1 to P3 starts only after that approval and that any change to a listed file after approval needs a new version. `README.md` in the same folder indexes the evidence files, the snapshot identifier and how to rebuild it.

Acceptance criteria:
- `proposal.md` contains a `version:` line and an entry for each of O-1 to O-21 and for the three added decisions, each with the answer lines (what each answer would do), and no entry chooses a value that the plan marks as owned by Clay without labelling it a recommendation.
- Every number in `proposal.md` is copied from `findings.md`, `table-report.md` or `baseline-arm0.md` with its n, the proposal names the snapshot identifier it was built from, and the listed SHA-256 values equal the hashes of the files at that identifier.
- The last section of `proposal.md` names the pull request and the story file as the places where Clay records the approval, with the identifier and the version.
- `scope_check.py` passes on the finished work, and a test that creates a throwaway file under `src/` shows that it fails and names the file (the file is removed afterwards).
