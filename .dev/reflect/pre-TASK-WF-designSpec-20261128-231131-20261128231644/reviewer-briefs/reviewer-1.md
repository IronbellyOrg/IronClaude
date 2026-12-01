# Reviewer brief 1 (persona: analyzer, model class: haiku)

You are reviewer 1 of the Tier 2 ensemble for a UC-1 (pre-execution) review. You are read-only: you return your card as your final reply and write nothing; the orchestrator saves it to `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-cards/reviewer-1-card.md`.

What is reviewed: the plan `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md` (14 tasks, phase P0 only) against its driving spec `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md` (design for issue 721; phases P0 to P3). Both files are on disk; Read them in full as needed. The plan defers phases P1 to P3 on purpose (plan line 19); judge P1 to P3 content only for whether the plan's statement of the deferral is sound, not as a missing deliverable.

Independence: do not assume the Tier 1 card below is right. Verify each claim of it by Reading the cited lines, then look for defects it missed. Ground every finding at a `path:line` that you have Read. Rules for this job:
- Grade each finding by the Review severity rule in your agent file: start the description with `Blocking (Decision):`, `Blocking (Missing):`, `Blocking (Safety):`, `Medium:` or `Note:`, name the affected action for a Blocking grade, and say which limb applies. HIGH, MEDIUM and LOW labels are information only.
- Persona lens: analyzer.
- Defect classes worth checking in plans of this kind: an acceptance line that cannot fail or cannot be run as written; a field, flag or file that one task writes and no task reads (or the reverse); a task that needs a module or file that a later task creates; a global Constraint that a later task contradicts; a verification step that cannot see untracked files, tags or refs; a number or name in the plan that differs from the spec; a spec requirement for phase P0 that no task delivers.
- Reply format (Markdown, nothing else):
  1. `# Reviewer 1 card` with lines `Persona: analyzer`, `Model class: haiku`, `Plan: <path>`, `Spec: <path>`.
  2. `## Findings`: a table with columns `#`, `Grade`, `Location (path:line)`, `What is wrong and the affected action`, `Evidence (path:line, quoted)`, `Fix`. Escape any pipe character inside a cell as `\|`.
  3. `## Coverage verdict`: for the spec items in your coverage slice, one line each for those you disagree with the matrix on (matched in the matrix but not delivered, or unmapped in the matrix but delivered in substance), with the plan line that proves it.
  4. `## Confirmed T1 findings`: for each of F1 to F7 of the T1 card, one line: confirmed, confirmed with a changed grade (say which), or not confirmed (say why).
  5. `## Notes`: anything you could not verify and why.

## T1 card excerpt


- F1, Blocking (Missing): the check in Task 14 (line 189) is blind to new files, so nothing verifies the Constraint that no file under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` changes (line 20), which carries requirement FR-66 of the spec (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:14`). Affected action: the owner's approval step that rests on that statement. Fix: replace the check by one that unions `git diff --name-only origin/integration` with `git ls-files --others --exclude-standard` (or `git status --porcelain=v1 -uall`) and rejects any path outside the allowed prefixes.
- F2, Medium (calibrator corrected my first grade of Blocking): Task 10 says `table.py` adds the `complex` or `not-complex` rows when the registry exists (line 137), so a producer is named, but the classifier it needs, `classify_paths.py`, is created only in Task 11 (line 148), which depends on Task 10. Task 5 builds records in the field order of section 3.1 of the spec (line 80), and that order includes a `subsystems` field (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:65`) that no task fills. Task 11 acceptance (line 154) requires the re-run table to hold the new rows. An implementer must guess whether `table.py` imports a module that does not exist yet or classifies paths itself. Fix: say in Task 10 or Task 11 which module classifies, and whether the `subsystems` field is filled by a rebuild.
- F3, Medium: Task 7 attributes a session to an issue by the last part of `cwd` or the branch name (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:104`) but the acceptance asks for attributed sessions "per repository" (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:109`) and the interval record carries an `issue_key` (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:104`). Nothing says how the repository is derived. This session's own folder shows the shape `/home/coder/workspaces/worktrees/IronClaude/issue-721`, and transcript project folders encode the same path, so the repository is recoverable, but the plan does not use it. On this host only 3 repositories (IronClaude 49, <non-public repository> 2, <non-public repository> 1) have issue worktrees and no issue number repeats across them, so the risk is latent.
- F4, Medium: Task 3 selects the in-scope repositories by searching comments for the hidden marker `sc:issue:claim` (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:56`). Whether GitHub search indexes an HTML comment is not verified, and no acceptance line uses a known positive (issue 721's own claim comment) to check recall (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:59-61`). A repository missed here is silently out of scope.
- F5, Medium [INFERRED]: Task 4 aborts the whole run when a retry bound of three is exhausted (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:67`) and has no resume or skip-if-present rule. A rate-limit stop late in a long acquisition would force a full re-fetch. No call volume was measured.
- F6, Medium: the spec lists tests at `tests/estimate/` for build step 1 (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:201`); the plan places them under `.dev/estimation/tools/` and also bars any change under `tests/` (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:20-21`). The reason (the project's `testpaths` is `tests`, so `make test` would not collect them) is given, but the departure from the spec is not listed as a decision for Clay.
- F7, Medium (calibrator: a wrong Depends-on line is a defect in substance): Task 9 depends only on Task 3 (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:123`) but its body needs "how many of the issues in the dataset it covers" (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:125`), which needs the Task 6 dataset. Numeric order hides it.

Risks not caught by any task: a closed issue older than transcript retention has no sessions, so many records will have null active hours; the plan handles this openly (Tasks 8, 10 and 12 report the count and the gaps).


## Grounding hunks

codegraph run state: index_state=unlisted checked_at=2026-11-28T23:12:37Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-721 projectPath=not-used (codegraph unavailable; use Read, Grep and Glob only)

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:17-27

```text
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
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:52-61

```text
## Task 3: Survey the organisation for repositories that hold claim data

Depends on: Task 2

Create `.dev/estimation/tools/survey.py` and `.dev/estimation/tools/test_survey.py`. The survey lists the `IronbellyOrg` repositories (`gh repo list IronbellyOrg --limit 200`), and for each repository counts closed issues, closed issues with an issue type, issues with a comment containing the hidden claim marker `sc:issue:claim` that the claim template writes (using `gh search issues` with `--match comments` and the `--repo` scoped form, recording whether a search result reached its 1000-result cap), and, for the repositories that hold claims, how many closed issues carry the Complexity issue field (read through `gh api repos/<owner>/<repo>/issues/<n>/issue-field-values`; the first act of this task is to confirm that this endpoint answers a GET, and the result is recorded as VERIFIED or UNVERIFIED). It writes `.dev/estimation/dataset/<snapshot>/survey.json` for public repositories and counts only for non-public ones.

Acceptance criteria:
- `survey.json` lists every repository returned by `gh repo list`, with `claim_issues`, `closed_issues`, `typed_closed_issues`, `complexity_field_filled`, a `cap_reached` flag and a `visibility` value; a repository that cannot be read is listed with its error, not omitted.
- The survey states which repositories are in the in-scope population for the dataset: those with at least one claim comment. Repositories without claims are named as out of scope with their count of zero (owner decision O-15 stays open).
- Tests with recorded responses cover a cap-reached search, an unreadable repository and a repository with no claims.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:63-72

```text
## Task 4: Acquire raw issue, comment, pull request and edit-history data

Depends on: Task 3

Create `.dev/estimation/tools/acquire.py` and `.dev/estimation/tools/test_acquire.py`. For each in-scope repository from Task 3, acquire read-only: closed issues with `createdAt`, `closedAt`, `stateReason`, type and labels; every comment of each claimed issue, paginated in full with each comment's `createdAt`, `updatedAt` and body; the merged pull requests with `mergedAt`, head branch name, body and the full changed-file list through `gh api repos/<owner>/<repo>/pulls/<n>/files` with pagination (a plain `gh pr view --json files` stops at 100 files and is not used for paths); the issue timeline for cross-referenced and closing pull requests; and, for claim comments only, the `userContentEdits` history through `gh api graphql` with pagination. Each response is stored under `raw/` of the snapshot folder routed by Task 2 with a `.sha256` file beside it, and the exact query text goes into the manifest. Retries are bounded (the bound is a plan default of three attempts, labelled owner decision O-18); exhaustion or a truncated enumeration aborts the run instead of publishing.

Acceptance criteria:
- Tests with recorded responses show: a pull request with 250 files yields all 250 paths; a truncated enumeration fails the run with a named error; a retry bound of three is enforced; the `.sha256` files match the stored JSON.
- No call writes to GitHub: the test greps `acquire.py` for `-X POST`, `-X PATCH`, `-X PUT`, `-X DELETE`, `gh issue comment`, `gh issue edit`, `gh pr create` and finds none.
- A run against the in-scope repositories produces the `raw/` tree and the manifest query text; the number of files acquired per kind is printed and stored in `.dev/estimation/dataset/<snapshot>/acquire-summary.json` (counts only for non-public repositories).
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:76-85

```text
## Task 5: Build dataset records with start, end and link channels

Depends on: Task 4

Create `.dev/estimation/tools/records.py` and `.dev/estimation/tools/test_records.py`. From the raw data it builds one record per closed issue in the field order of section 3.1 of ./source.md: record key, repository, number, completion reason, issue type, the create-time Complexity field and the claim-time complexity, the claim-time effort estimate parsed from the claim comment's `Effort estimate` and `Complexity` lines (and the summary file under `.dev/issues/<N>/issue-summary.md` of this checkout when it exists, as a cross-check only), claim comment `createdAt` and `updatedAt`, the claimant kind, the start event with `start_kind`, the merged pull requests with their link channel and changed paths, `closed_at`, the end event with `end_kind`, `elapsed_hours`, quality flags and sources with content hashes. Rules: the earliest listed event is the start and the list order only names the event on a tie; a start before the claim comment carries the flag `pre-claim`; a claim comment whose `updatedAt` differs from `createdAt` is flagged; an issue with no linked merged pull request goes to the close-only population; an ambiguous link gives a null authoritative end; a record whose claim estimate exceeds its claim-to-close wall clock is flagged `estimate-exceeds-wallclock`; records that break the single-agent, pre-claim or re-claim assumptions are flagged, not dropped. Every exclusion and rejection gets exactly one reason from the policy list and a line in `rejects.jsonl` with its locator.

Acceptance criteria:
- Tests cover: earliest-event start and tie naming; the `pre-claim`, `start=first-commit` and `updatedAt` flags; the three link channels; a close-only issue; an ambiguous link; the wall-clock flag; a claim comment with no parseable hours (rejected with a reason, never silently dropped).
- Included plus excluded records equal the number of closed issues in the in-scope repositories for the run, and the test asserts the sum.
- The schema test fails on a missing field, an unknown `schema_version` or a duplicate record key.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:100-109

```text
## Task 7: Build the transcript adapter

Depends on: Task 2

Create `.dev/estimation/tools/adapters.py`, `.dev/estimation/tools/transcripts.py` and `.dev/estimation/tools/test_transcripts.py`. `adapters.py` defines one interval record (`source`, `issue_key`, `start`, `end`, `session_id`) and a registry of adapters, so a stub adapter added in a test is aggregated without any change to the aggregation code. `transcripts.py` scans `~/.claude/projects/*/*.jsonl`, reads only each line's `timestamp`, `sessionId`, `cwd`, `gitBranch` and `type` keys (never message content), attributes a session to an issue when `cwd` ends in `issue-<N>` or `gitBranch` ends in `issue-<N>` or contains `issue-<N>-`, and emits intervals between consecutive events. The two existing parsers `.dev/tasks/done/TASK-WF-writeTheP0LivePl-20261103-215902/artifacts/lc1-session-analysis-hb.py` and `session-hbcover.py` are read as models and are not modified. Output goes under `.dev/estimation/local/` only, because transcripts are private to the host.

Acceptance criteria:
- Tests with synthetic JSONL lines show: attribution by `cwd`, by branch, and non-attribution of an unrelated session; a line without a timestamp is skipped; a stub adapter is aggregated unchanged.
- A grep of the stored output finds no message text: a fixture transcript containing a marker sentence in a message body leaves that sentence out of every output file.
- A first run prints the coverage figures that answer the open questions of the source: the oldest transcript timestamp found, the number of transcript files, the number of issues with at least one attributed session, and the number of attributed sessions per repository, and writes them to `.dev/estimation/local/<snapshot>/transcript-coverage.json`.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:121-129

```text
## Task 9: Survey the other possible time sources

Depends on: Task 3

Create `.dev/estimation/evidence/source-survey.md` from read-only inspection. For each of the Orca worker records (dispatch and `worker_done` times, found through the read-only `orca` commands listed by `orca --help` and `orca orchestration --help`), the issue-watcher audit records written by `src/superclaude/cli/issue_watch/audit.py` and read by `src/superclaude/cli/issue_watch/cycle.py` (`approved_at`, `launched`, `claimed` events and where the files live), the pull-request monitor log defined in `src/superclaude/pr_submit/models.py`, and the plan ledgers `progress.md` under `.dev/tasks/done/`, state whether the source is reachable from this host, how far back it goes, how many of the issues in the dataset it covers, and whether it identifies an issue directly. Nothing is added to the dataset by this task; anything that cannot be read is marked UNVERIFIED with the command that was tried and its output.

Acceptance criteria:
- `.dev/estimation/evidence/source-survey.md` has one section per source with the fields reachable, history depth, issue coverage count, identifies an issue (yes or no), and the exact commands run; no section is empty.
- The file lists every source it could not read under a heading `UNVERIFIED sources` with the reason.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:133-142

```text
## Task 10: Build the class table with sample sizes and thin-class illustrations

Depends on: Task 8

Create `.dev/estimation/tools/table.py` and `.dev/estimation/tools/test_table.py`. From a snapshot's records it writes `table.json` and `table-report.md` in the snapshot folder: per class key (issue type plus recorded complexity word; the rows keyed by issue type plus `complex` or `not-complex` are added when `.dev/estimation/subsystems.json` exists, and Task 11 re-runs this tool after drafting that registry) and per idle threshold, the sample size n, p25, p50, p75, minimum and maximum by the nearest-rank rule `element floor((n-1)p)` of the sorted list, for elapsed hours and for active hours separately. The table holds no issue number and no stored `thin` field. The report lists, for each of the floors 5, 10 and 15 (illustration only, owner value O-3), which classes would be thin, and names every class with n of 2 or less as `n only`.

Acceptance criteria:
- Tests with a fixed list of numbers check each quantile against a hand-computed value, n of 0, 1 and 2, and a class with all values equal.
- `table.json` contains no issue number (a test greps it for `#` followed by a digit and for any `record_key`).
- The report states n for every class, and states in its first paragraph how many records have authoritative active hours and how many have elapsed time only.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:144-154

```text
## Task 11: Draft the subsystem registry and the per-claim table

Depends on: Task 10

Create `.dev/estimation/subsystems.json` (a draft for the repository `IronbellyOrg/IronClaude`: entries with a name, a one-line capability, the contract or state boundary it owns and path prefixes, an `ignore` list of `.dev/` and `.claude/`, and `restates` links for documents that restate a source), `.dev/estimation/tools/classify_paths.py`, `.dev/estimation/tools/test_classify_paths.py` and `.dev/estimation/evidence/registry-per-claim.md`. The classifier applies the `ignore` list, matches each path to the longest prefix, counts distinct entries, lists unmatched paths as `unmapped:<top folder>`, and counts a `restates` path as 0 only when the change also touches a listed source and as 1 otherwise. `registry-per-claim.md` lists, for every completed claim in the dataset with a linked merged pull request, its entry count, its recorded complexity word, the complexity word the structural rule would give (complex when two or more entries or a security or data-migration flag, else not complex), the launch level and chain row the recorded word gives today (from `refs/claim.md` Wave 5 step 3 and `refs/chains.md`), and the ones the structural word would give, and a fixed list of the completed complex claims whose paths map to one entry.

Acceptance criteria:
- Tests pass for: one folder under one entry counts 1; a source, its test, its sync copy and its plugin mirror count 1; two entries in one folder count 2; an unmatched path is listed as `unmapped:<top folder>`; a `restates` path counts 0 with a listed source and 1 without; an entry with an empty name, capability, boundary or prefix list fails validation.
- The per-claim table covers every completed claim with a linked merged pull request and states the share of paths that were mapped, ignored or unmapped; it flags, but does not hide, the claims where the structural word differs from the recorded word.
- The draft carries a header saying it is a proposal that Clay reviews and that the granularity of the registry decides routes; no complexity cutoff, band or floor is chosen in it.
- After the registry exists, `.dev/estimation/tools/table.py` is run again and `table.json` and `table-report.md` contain the rows keyed by issue type plus `complex` or `not-complex`, with n for each.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:180-191

```text
## Task 14: Write the proposal for Clay

Depends on: Task 12, Task 13

Create `.dev/estimation/evidence/proposal.md` and `.dev/estimation/evidence/README.md`. The proposal is written in plain English for a reader who has seen none of this work. It opens with a table of what is done and what is next. It states what the evidence shows and does not show (with the sample sizes, thin classes and source coverage), how the claim would use the evidence instead of the model's guess (the three phases of the design: today's number until a reviewed switch, the breakdown Total after it, a class median only if a pre-registered rule passes), what P1 to P3 would build and in which order, and what each stays blocked on (#772, #774, #773, #891, #899, #572, #918, #923, #930). It then lists every decision of Clay, O-1 to O-21 of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 13 and the two added by section 10 of ./source.md, one at a time: the question, why it matters in one or two sentences, what each answer does, the recommendation, and the data from this phase that bears on it; decisions the data does not inform are marked as needing Clay without a recommendation. `README.md` in the same folder indexes the evidence files, the snapshot identifier and how to rebuild it.

Acceptance criteria:
- `proposal.md` contains an entry for each of O-1 to O-21 and for the two added decisions, each with the answer lines (what each answer would do), and no entry chooses a value that the plan marks as owned by Clay without labelling it a recommendation.
- Every number in `proposal.md` is copied from `findings.md`, `table-report.md` or `baseline-arm0.md` with its n, and the proposal names the snapshot identifier it was built from.
- `git diff --name-only` against `origin/integration` lists only paths under `.dev/estimation/` and this package, with no path under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/`.
- The proposal ends with the exact next step for Clay (approve the snapshot and the proposal, or reply with changes) and states that a second planning run for P1 to P3 starts only after that approval.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:61-67

```text
### 3.1 Dataset record (P0 and `build-dataset`)

One line of `dataset.jsonl` per issue, keys in a fixed order, no key omitted, null for unknown (FR-1, FR-7):

`schema_version`, `record_key` (`<owner>/<repo>#<n>`, lower case), `repo`, `issue_number`, `issue_url`, `completion_reason`, `issue_type`, `create_time_complexity`, `claim_complexity`, `claim_estimate_hours`, `claim_estimate_source`, `claim_created_at`, `claim_updated_at`, `claimant_kind`, `start_at`, `start_kind`, `merged_prs` (each `number`, `url`, `merged_at`, `link_channel`, `changed_paths`), `closed_at`, `end_at`, `end_kind`, `elapsed_hours`, `active_hours_by_threshold` (list of `idle_seconds`, `union_hours`, `summed_hours`), `active_coverage`, `subsystems` (from the registry, or null with no registry), `quality_flags`, `sources` (each `kind`, `locator`, `content_hash`).

Rules that make the file reproducible (FR-9): keys sorted by a fixed list, numbers printed with `repr` of a `Decimal`, no timestamps of the run in any file, snapshot id = first 12 hex characters of the SHA-256 of the manifest's policy and source hashes. Raw `gh` JSON is stored under `raw/` with a `.sha256` beside each file, and the query text under `manifest.json`.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:195-211

```text
The pre-registration file (`preregistration.json`) names: the sample rule, exclusions, thresholds, arms, measures, margin M, confusion cap, minimum evaluable coverage and primary T; `backtest` refuses to run when it is missing or any acceptance field is empty (FR-54). Replay runs in a `git archive <claim commit>` export under a temporary directory with `--until=<claim time>` on any `git log`, a pull request search bounded `merged:<created>..<claim time>`, issue text rebuilt from `userContentEdits` under the `includesCreatedEdit` rule, and commit facts built outside the estimator (FR-56, FR-57). Replay is the secondary evaluation; prospective records are primary (O-8). O-19 asks Clay to confirm that an export is not covered by the worktree rule.

## 8. Build order and tests

| Step | Phase | Deliverable | Tests |
|---|---|---|---|
| 1 | P0 | `.dev/estimation/tools/`: dataset builder (adapters for issues, PRs, claim comments, transcripts), clock, active time at the thresholds, rejects ledger; run it on the IronbellyOrg repositories | `tests/estimate/` fixtures for FR-3..FR-12 run against the tools in place |
| 2 | P0 | Distribution table with n, thin list, source coverage; the evidence report; the back-test design; the proposal | Rebuild twice, byte-identical (FR-9); report names every UNVERIFIED source (FR-13) |
| 3 | P0 stop | Clay's decision on the snapshot, the proposal and O-1..O-21 | recorded in the pull request and the story file |
| 4 | P1 | `estimate_lookup.py`, `estimate_filter.py`, `refs/estimate.md`, registry, empty table | FR-15..FR-23, FR-27..FR-31 unit tests under `tests/skills/test_issue_estimate_*.py` |
| 5 | P1 | `issue-estimator.md`, the guard hook, hook install entry | FR-37..FR-44 including one real spawn |
| 6 | P1 | Wave 4 step 4b, summary template, shadow records, `estimate collect` | FR-25, FR-26, FR-46 fixtures; `test_issue_protocol.py` unchanged and green |
| 7 | P1 | Promote the P0 tools into `src/superclaude/cli/estimate/` and register the group | the P0 tests move with the code |
| 8 | P2 | The switch commit | FR-47..FR-53; the before-and-after route table |
| 9 | P3 | Back-test, adoption | FR-54..FR-63 |

Every P1 and P2 step ends with `make sync-dev` and `make verify-sync`, and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` is checked against the allowed list (FR-70).
```

Observed state used by finding F1 (the orchestrator ran these read-only commands; you cannot): HEAD and origin/integration are both 44e877319; `git diff --name-only origin/integration` lists 0 files; `git status --porcelain=v1` lists four untracked folders (`.dev/brainstorms/...`, `.dev/issues/721/`, `.dev/reflect/...`, `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/`).

## Coverage slice

| Requirement | Scope | Spec citation | Best plan item | Ratio | Status | Quote |
|---|---|---|---|---|---|---|
| INF-001 | P0 | source.md:14 | Constraints | 0.7778 | matched (containment) | Nothing under `src/` is built before Clay approves the evidence and this design (FR-66) |
| INF-002 | P0 | source.md:22 | Constraints | 0.6154 | matched (containment) | The dataset snapshot, per-class distributions with n, the thin-class list, the coverage report, a back-test design and a proposal for Clay |
| INF-003 | P0 | source.md:22 | Constraints | 1.0 | matched (containment) | Clay's written approval of the snapshot and the proposal (FR-66) |
| INF-007 | P0 | source.md:27 | Constraints | 0.6667 | matched (containment) | executing P1 starts only after the P0 approval is on record |
| INF-009 | P0 | source.md:59 | Constraints | 0.4545 | unmapped | the installed scripts are stdlib-only and the package supports Python 3.10 (`pyproject.toml:16`) |
| INF-010 | P0 | source.md:63 | Task 5 | 0.6429 | matched (containment) | One line of `dataset.jsonl` per issue, keys in a fixed order, no key omitted, null for unknown (FR-1, FR-7) |
| INF-011 | P0 | source.md:67 | Task 6 | 0.6364 | matched (containment) | keys sorted by a fixed list, numbers printed with `repr` of a `Decimal`, no timestamps of the run in any file |
| INF-012 | P0 | source.md:67 | Task 4 | 1.0 | matched (containment) | Raw `gh` JSON is stored under `raw/` with a `.sha256` beside each file, and the query text under `manifest.json` |
| INF-013 | P0 | source.md:87 | Constraints | 0.5833 | unmapped | No issue number appears (FR-14). There is no stored `thin` field: thin is computed from the floor at lookup (FR-23). |
| INF-014 | P0 | source.md:98 | Task 11 | 0.75 | matched (containment) | a restating path counts 0 only when the change also touches a listed source, else 1 (FR-28) |
| INF-031 | P0 | source.md:195 | Task 13 | 1.0 | matched (containment) | The pre-registration file (`preregistration.json`) names: the sample rule, exclusions, thresholds, arms, measures, margin M, confusion cap, minimum evaluable coverage and primary T |
| INF-034 | P0 | source.md:195 | Task 13 | 0.8571 | matched (containment) | Replay is the secondary evaluation; prospective records are primary (O-8). |
| INF-035 | P0 | source.md:201 | Constraints | 0.4706 | unmapped | dataset builder (adapters for issues, PRs, claim comments, transcripts), clock, active time at the thresholds, rejects ledger; run it on the IronbellyOrg repositories |
| INF-036 | P0 | source.md:202 | Task 14 | 0.6667 | matched (containment) | Distribution table with n, thin list, source coverage; the evidence report; the back-test design; the proposal |
| INF-037 | P0 | source.md:202 | Task 14 | 0.4545 | unmapped | Rebuild twice, byte-identical (FR-9); report names every UNVERIFIED source (FR-13) |
| INF-038 | P0 | source.md:203 | Task 14 | 1.0 | matched (containment) | Clay's decision on the snapshot, the proposal and O-1..O-21 |
| INF-046 | P0 | source.md:217 | Constraints | 0.8182 | matched (containment) | P0 tools stay under `.dev/estimation/tools/` and are promoted to `src/superclaude/cli/estimate/` in P1 |
| INF-047 | P0 | source.md:218 | Task 10 | 0.75 | matched (containment) | JSON for registry, table and constants |
| INF-053 | P0 | source.md:229 | Constraints | 0.3333 | unmapped | DD-3 (what happens without the guard) needs Clay's confirmation with O-11. |
| INF-054 | P0 | source.md:230 | Constraints | 0.3846 | unmapped | Where shadow records are kept: this design proposes `.dev/estimation/shadow/` in the repository and says whether it is tracked is Clay's call |
| INF-055 | P0 | source.md:232 | Constraints | 0.5833 | unmapped | transcript retention and issue-to-session attribution (step 1); the Complexity issue field fill on closed issues (step 1) |
