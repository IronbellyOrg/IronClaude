# Reviewer brief 1 (persona: analyzer, model class: haiku)

You are reviewer 1 of the Tier 2 ensemble for a UC-1 (pre-execution) review. You are read-only: you return your card as your final reply and write nothing; the orchestrator saves it to `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-cards/reviewer-1-card.md`.

What is reviewed: the plan `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md` (14 tasks, phase P0 only) against its driving spec `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md` (the design for issue 721 in sections 1 to 11, plus section 12, the revision list). Both files are on disk; Read them in full as needed. The plan defers phases P1 to P3 on purpose (plan line 19); judge P1 to P3 content only for whether the statement of the deferral is sound, not as a missing deliverable.

This plan REPLACES an earlier plan whose review (`/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md`) found 9 Blocking, 9 Medium and 6 HIGH invariant findings; section 12 of the spec lists them. Check that each Blocking finding of section 12.1 is fixed in the plan text, that the findings of section 12.2 are not repeated, and above all look for NEW defects that the repair introduced (a regenerated plan often fixes the listed findings and reintroduces the same classes elsewhere).

Independence: do not assume the Tier 1 card below is right. Verify each claim of it by Reading the cited lines, then look for defects it missed. Ground every finding at a `path:line` that you have Read. Rules for this job:
- Grade each finding by the Review severity rule in your agent file: start the description with `Blocking (Decision):`, `Blocking (Missing):`, `Blocking (Safety):`, `Medium:` or `Note:`, name the affected action for a Blocking grade, and say which limb applies. HIGH, MEDIUM and LOW labels are information only.
- Persona lens: analyzer.
- Defect classes worth checking in plans of this kind: an acceptance line that cannot fail or cannot be run as written; a field, flag or file that one task writes and no task reads (or the reverse); a task that needs a module, file or value that a later task creates; a global Constraint that a later task contradicts; a verification step that cannot see untracked files, tags or refs, or that fails on state that already existed; a number, name or line in the plan that differs from the spec; a spec requirement for phase P0 that no task delivers; an owner value fixed by an acceptance line.
- Reply format (Markdown, nothing else). Keep the whole reply under 3500 characters if you can, because a longer reply is cut off by the harness: use short cells and repository-relative paths, no repeated absolute prefixes, and put detail in the Evidence cell only where needed.
  1. `# Reviewer 1 card` with lines `Persona: analyzer`, `Model class: haiku`.
  2. `## Findings`: a table with columns `#`, `Grade`, `Location (path:line)`, `What is wrong and the affected action`, `Evidence (path:line, quoted)`, `Fix`. Escape any pipe character inside a cell as `\|`.
  3. `## Coverage verdict`: for the spec items in your coverage slice, one line each for those you disagree with the matrix on, with the plan line that proves it.
  4. `## Confirmed T1 findings`: one line each for G1 to G5 of the T1 card (confirmed, changed grade, or not confirmed with the reason).
  5. `## Notes`: anything you could not verify and why.

## T1 card excerpt


- G1, Medium: the scope baseline of Task 1 holds only untracked and ignored lists and the commit hash (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:37`), but `scope_check.py` lists tracked changes against that commit (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:192`). A tracked file that is already modified when Task 1 runs shows in that list and the check fails unless its path lies under an allowed prefix. At review time `git status --porcelain` showed ` M docs/memory/reflect/deviation-patterns-IronClaude.md` (an allowed prefix), but any other session's tracked edit would fail the check. Fix: also save `git diff --name-only HEAD` with a hash of each listed file as a fourth baseline file, and subtract it.
- G2, Medium: "this package" in the allowed prefixes of `scope_check.py` (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:192`) is not tied to a name. `/sc:implement` moves the package to `.dev/tasks/done/` after its final review, so a later run of the check would flag the package folder. Fix: take the package name from the `slug` of the plan's frontmatter and allow both `to-do` and `done` locations.
- G3, Medium: Task 11 (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:155`) now creates the registry, the classifier and the per-claim table, extends `table.py` (Task 10) and `build_dataset.py` (Tasks 6 and 8), rebuilds the dataset under a new identifier, adds a dataset-wide test and re-runs the table, in one task with five acceptance bullets. A change to two earlier tools and the rebuild belong in their own task so that the executor's per-task review sees one change at a time. Fix: split the extension and rebuild into a task after the classifier task.
- G4, Note: the first snapshot (no registry) stays on disk next to the second (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:155`), and Task 9 names the first (line 131) while Tasks 12 to 14 read the second; the proposal must say which identifier each figure comes from. Fix: Task 14 acceptance requires that every figure names its snapshot identifier.
- G5, Note: the edit history of claim comments is acquired and not read by any task (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:71`); the first review settled this as required acquisition (R:169), so it is not a defect.

Risks that remain by design: active hours stay null for most records older than the 30-day transcript retention; the plan reports the count (Tasks 8, 10 and 12).


## Grounding hunks

codegraph run state: index_state=unlisted checked_at=2026-11-29T00:25:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-721 projectPath=not-used (codegraph unavailable; use Read, Grep and Glob only)

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:17-29

```text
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
```

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:33-42

```text
## Task 1: Freeze the measurement policy, create the layout and save the scope baseline

Create `.dev/estimation/policy.json`, `.dev/estimation/README.md`, `.dev/estimation/.gitignore` and the empty package marker `.dev/estimation/tools/__init__.py`. `policy.json` holds, as plain JSON, the rules the source fixes before any figure is computed: the gap rule `min(gap, T)` for active time; the reporting idle thresholds 300, 900 and 1800 seconds as the illustration of owner value O-1 (5, 15 and 30 minutes, the research example named in the requirements that ./source.md builds on); the clock-start event list in precedence order with the rule that the earliest event wins and the order only breaks ties (claim comment, first commit of a linked pull request, first attributed transcript event, watcher and worker events where a source exists); the clock-end rule as the illustration "merge of the last linked pull request, with the close time recorded beside it" under owner value O-2, with close-only issues as their own population; the three pull-request link channels (closing reference, a branch named `issue-<N>`, a closing keyword in the body); the class keys (issue type plus recorded complexity word, for evidence only, and issue type plus `complex` or `not-complex` from the draft registry); the range quantiles p25, p50 and p75 with nearest-rank computation; the sample-floor illustration values 5, 10 and 15 under owner value O-3; the acquisition retry bound with plan default 3 under owner value O-18; and the fixed list of exclusion and rejection reasons. Each owner value is an object with an `illustration` field and `"owner_value": true`. `README.md` explains in plain words what lives where and which paths are local only. `.dev/estimation/.gitignore` contains the single line `local/`.

The same task saves the scope baseline for the final check of Task 14 first, before it creates any other file and before any other task changes one: `./artifacts/base-commit.txt` holds the output of `git rev-parse HEAD`; `./artifacts/untracked-baseline.txt` holds the output of `git ls-files --others --exclude-standard`; `./artifacts/ignored-baseline.txt` holds the output of `git ls-files --others --ignored --exclude-standard -- .claude`.

Acceptance criteria:
- `.dev/estimation/policy.json` parses as JSON, contains every item above under named keys, and every owner value (O-1, O-2, O-3, O-18 and the others named in the Constraints) is an object that holds an `illustration` value and `"owner_value": true`; no owner value is null.
- `.dev/estimation/.gitignore` makes `git check-ignore .dev/estimation/local/x.json` succeed and leaves `.dev/estimation/policy.json` not ignored.
- The three baseline files exist in `./artifacts/`, `base-commit.txt` holds a 40-character commit hash that equals `git rev-parse HEAD` at the time of the task, and the untracked baseline lists the folders that already existed before this plan ran.
```

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:56-76

```text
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
```

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:80-101

```text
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
```

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:105-135

```text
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
```

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:151-162

```text
## Task 11: Draft the subsystem registry, the classifier and the per-claim table

Depends on: Task 10

Create `.dev/estimation/subsystems.json` (a draft for the repository `IronbellyOrg/IronClaude`: entries with a name, a one-line capability, the contract or state boundary it owns and path prefixes, an `ignore` list of `.dev/` and `.claude/`, and `restates` links for documents that restate a source), `.dev/estimation/tools/classify_paths.py`, `.dev/estimation/tools/test_classify_paths.py` and `.dev/estimation/evidence/registry-per-claim.md`. `classify_paths.py` is the one and only path classifier. It applies the `ignore` list, matches each path to the longest prefix, counts distinct entries, lists unmatched paths as `unmapped:<top folder>`, and counts a `restates` path as 0 only when the change also touches a listed source and as 1 otherwise. The structural word is `complex` when two or more entries are touched or the security or data-migration flag is set, else `not-complex`; the flag is read from the issue labels `security` and `data-migration` acquired in Task 4, a record with neither label is not flagged, and the source of the flag is listed in the per-claim file as UNVERIFIED until the label names are confirmed. The task then extends `table.py` to call `classify_paths.py` for the rows keyed by issue type plus `complex` or `not-complex`, rebuilds the dataset with the registry so that every record carries `subsystems` (a new snapshot identifier, because the registry hash is an input; the first snapshot is kept), and re-runs the table on the new snapshot. `registry-per-claim.md` lists, for every completed claim in the dataset with a linked merged pull request, its entry count, its recorded complexity word, the complexity word the structural rule would give, the launch level and chain row the recorded word gives today (from `refs/claim.md` Wave 5 step 3 and `refs/chains.md` of the issue protocol skill), and the ones the structural word would give, and a fixed list of the completed complex claims whose paths map to one entry.

Acceptance criteria:
- Tests pass for: one folder under one entry counts 1; a source, its test, its sync copy and its plugin mirror count 1; two entries in one folder count 2; an unmatched path is listed as `unmapped:<top folder>`; a `restates` path counts 0 with a listed source and 1 without; an entry with an empty name, capability, boundary or prefix list fails validation; a record with the label `security` is `complex` with one entry.
- A dataset-wide test fails when any path of any dataset pull request is neither mapped, ignored nor listed as unmapped, and a planted unmapped path makes it fail.
- After the rebuild, every record of the new snapshot carries `subsystems`, `table.json` and `table-report.md` contain the rows keyed by issue type plus `complex` or `not-complex` with n for each, and two builds of the two files are byte-identical.
- The per-claim table covers every completed claim with a linked merged pull request and states the share of paths that were mapped, ignored or unmapped; it flags, but does not hide, the claims where the structural word differs from the recorded word.
- The draft carries a header saying it is a proposal that Clay reviews and that the granularity of the registry decides routes; no complexity cutoff, band or floor is chosen in it.
```

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:188-198

```text
## Task 14: Write the proposal for Clay and check the scope

Depends on: Task 12, Task 13

Create `.dev/estimation/tools/scope_check.py`, `.dev/estimation/tools/test_scope_check.py`, `.dev/estimation/evidence/proposal.md` and `.dev/estimation/evidence/README.md`. `scope_check.py` reads the three baseline files saved in `./artifacts/` by Task 1, then lists the tracked changes against the saved commit (`git diff --name-only <saved commit>`), the files that are untracked now (`git ls-files --others --exclude-standard`) minus the untracked baseline, and the ignored files under `.claude/` now minus the ignored baseline; it passes only when every listed path lies under `.dev/estimation/`, this package, `.dev/reflect/` or `docs/memory/reflect/`, and prints each path outside them. The proposal is written in plain English for a reader who has seen none of this work. It opens with a table of what is done and what is next, and carries a version line (`version: 1`). It states what the evidence shows and does not show (with the sample sizes, thin classes at each illustration floor, and source coverage), how the claim would use the evidence instead of the model's guess (the three phases of the design: today's number until a reviewed switch, the breakdown Total after it, a class median only if a pre-registered rule passes), what P1 to P3 would build and in which order, and what each stays blocked on (#772, #774, #773, #891, #899, #572, #918, #923, #930). It then lists every decision of Clay, O-1 to O-21 of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 13 and the three added decisions (the two of section 10 of ./source.md, and the departure from `tests/estimate/` named in the Constraints), one at a time: the question, why it matters in one or two sentences, what each answer does, the recommendation, and the data from this phase that bears on it; decisions the data does not inform are marked as needing Clay without a recommendation. The proposal names the snapshot identifier it was built from and lists the SHA-256 of `dataset.jsonl`, `table.json`, `table-report.md` and `manifest.json` of that snapshot, so that an approval that names the identifier and the version names these bytes. It ends by asking Clay to reply in the pull request and in the story file, naming the snapshot identifier and the proposal version, to approve or to ask for changes, and states that a second planning run for P1 to P3 starts only after that approval and that any change to a listed file after approval needs a new version. `README.md` in the same folder indexes the evidence files, the snapshot identifier and how to rebuild it.

Acceptance criteria:
- `proposal.md` contains a `version:` line and an entry for each of O-1 to O-21 and for the three added decisions, each with the answer lines (what each answer would do), and no entry chooses a value that the plan marks as owned by Clay without labelling it a recommendation.
- Every number in `proposal.md` is copied from `findings.md`, `table-report.md` or `baseline-arm0.md` with its n, the proposal names the snapshot identifier it was built from, and the listed SHA-256 values equal the hashes of the files at that identifier.
- The last section of `proposal.md` names the pull request and the story file as the places where Clay records the approval, with the identifier and the version.
- `scope_check.py` passes on the finished work, and a test that creates a throwaway file under `src/` shows that it fails and names the file (the file is removed afterwards).
```

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:246-281

```text
## 12. Revision 1: findings of the pre-execution review that the P0 plan must fix

The first P0 plan (package `TASK-WF-designSpec-20261128-231131`, now archived) was reviewed by `/sc:reflect --mode pre`. The review report is `.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md`. The regenerated plan covers phase P0 only, as before, and must fix the nine blocking findings below and must not repeat the HIGH-labelled and Medium findings that follow them. This section changes no design decision of sections 1 to 11; it states what the P0 plan must do to meet them.

### 12.1 Blocking findings to fix

- Scope check blind to new files (M-01, Blocking Decision). The final check that nothing under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` changed must see newly created untracked files, not only tracked changes. Save the list of files already untracked, and the commit hash of HEAD, at the start; at the end compare the tracked diff against the saved commit (never against a remote ref that another session can move) plus the untracked list, minus the saved list. Allowed paths: `.dev/estimation/`, this package, `.dev/reflect/` and `docs/memory/reflect/` (the memory file that `/sc:reflect` itself writes). Prove the check works with a throwaway file under `src/` that must make it fail.
- Table reproducibility (M-02, Blocking Missing). Two builds of the table from the same snapshot and registry give byte-identical `table.json` and `table-report.md` (fixed row and key order, Decimal printing, no run timestamp), at the first table run and again after the registry rows are added.
- Approval record (M-03, Blocking Missing). The proposal carries a version line and ends by asking Clay to reply in the pull request and the story file naming the snapshot identifier and the proposal version; it lists the content hashes of the files that the identifier names, so approval ties to content. A change to any listed file after approval needs a new version.
- Clock-start inputs (M-04, Blocking Missing). First-commit times of the linked pull requests are acquired. The start of a record is resolved after the transcript intervals exist: the earliest listed event wins, including the first attributed transcript event, and elapsed time and the `pre-claim` flag are recomputed.
- Task 1 acceptance that only a later task can meet (M-05, Blocking Decision). The check that the manifest holds the policy SHA-256 belongs to the task that builds the manifest, not to the task that freezes the policy.
- Hard-coded thin floor (M-06, Blocking Decision). No acceptance line may fix the thin-evidence floor at 10 (owner decision O-3 withdrew that value). Thin status is shown at the illustration floors 5, 10 and 15, labelled owner value O-3, in every place a thin list is asked for.
- Gap rule and thresholds in the manifest (M-07, Blocking Missing). `manifest.json` holds the gap rule and every idle threshold, and each record's thresholds equal that list.
- Constraint on naming repositories (M-08, Blocking Decision). The Constraint that every `gh` call names its repository must allow the two calls the plan needs: `gh repo list IronbellyOrg` and `gh api graphql` with the owner and repository named inside the query.
- Producer of the complex and not-complex rows (M-09, Blocking Missing). Say which module classifies paths: the table builder calls the one path classifier; the dataset is rebuilt after the registry exists so that records carry `subsystems`; a dataset-wide test fails when a pull request path is neither mapped, ignored nor listed as unmapped (FR-11); the security or data-migration flag is read from the issue labels acquired earlier, and a record with neither label is not flagged.

### 12.2 HIGH-labelled and Medium findings that counted toward the route (do not repeat)

- A fix that saves the untracked list is insufficient alone: a remote ref moves after a fetch (the scope check must use the saved commit), a modified tracked file is invisible to an untracked list (allow the reflect memory file path explicitly), and new files under the ignored `.claude/` folder are invisible (INV-001).
- A fixture rebuild test passes while the live transcript scan changes with retention (default 30 days): store the transcript interval file once, and hash it into the snapshot sources (INV-002, M-14).
- An approval that names an identifier is empty unless the identifier changes when the files under it change: the identifier inputs include the policy, the raw sources, the transcript interval file and the registry hash (INV-003, INV-010).
- Task 5 fixes the start before Task 7 builds transcripts (INV-004); resolve the start after the intervals exist.
- A manifest hash is no proof of order (INV-005); the thin labels need a floor in every place (INV-006); each record's thresholds must equal the manifest list (INV-007); the explicit repository grep must cover every module that calls `gh` (INV-008); the security or data-migration flag needs a defined source (INV-009).
- An empty or unexpectedly small population must fail the run, not pass vacuously (INV-011).
- Subagent transcripts sit one level deeper (`<project>/<session>/subagents/`) and must be read, or active hours are undercounted (INV-012).
- GitHub caps the pull request files endpoint at 3000 files and pagination ends normally; compare the number of paths with the changed-file count of the pull request and flag a mismatch (INV-013).
- Owner values written as nulls must keep their illustration value next to the marker, or the tools have nothing to read (INV-014); a retry bound of three is a plan default and must be a configured value, not a fixed number in an acceptance line (INV-015).
- Session attribution must derive the repository (from the worktree folder name or the transcript project folder name), read sessions started in a subfolder of a worktree, and be tested with two repositories that share an issue number (M-10).
- The claim-marker search needs a known positive: issue 721's own claim comment must be found and the result recorded (M-11).
- Task 9 depends on the task that builds the dataset (M-12).
- Tasks that write before the identifier exists write to a provisional folder under the routed root; the build task renames it to the identifier (M-13).
- The clock end (O-2) carries the owner-value marker with merge as the illustration, and the table reports elapsed hours at both ends (M-15).
- Every `gh api repos/...` call carries `--method GET`, and no GraphQL text contains `mutation`, checked by test (M-16).
- Stored raw files end with exactly one newline and have no trailing spaces, and each page is under 1000 KB, so repository hooks do not change a file after its hash is written (M-17).
- The departure from the `tests/estimate/` location is listed as a decision for Clay (M-18).
- The review found these points settled or not required, and the plan must not add them: resume support for acquisition (not required), reading the edit history of claim comments (acquired, not read), a fuller coverage walk of the matrix.
```

## Coverage slice

| Requirement | Scope | Spec citation | Best plan item | Ratio | Status | Quote |
|---|---|---|---|---|---|---|
| INF-001 | P0 | source.md:14 | Constraints | 0.7778 | matched (containment) | Nothing under `src/` is built before Clay approves the evidence and this design (FR-66) |
| INF-002 | P0 | source.md:22 | Task 14 | 0.7692 | matched (containment) | The dataset snapshot, per-class distributions with n, the thin-class list, the coverage report, a back-test design and a proposal for Clay |
| INF-003 | P0 | source.md:22 | Constraints | 1.0 | matched (containment) | Clay's written approval of the snapshot and the proposal (FR-66) |
| INF-007 | P0 | source.md:27 | Constraints | 0.6667 | matched (containment) | executing P1 starts only after the P0 approval is on record |
| INF-009 | P0 | source.md:59 | Constraints | 0.4545 | unmapped | the installed scripts are stdlib-only and the package supports Python 3.10 (`pyproject.toml:16`) |
| INF-010 | P0 | source.md:63 | Task 5 | 0.6429 | matched (containment) | One line of `dataset.jsonl` per issue, keys in a fixed order, no key omitted, null for unknown (FR-1, FR-7) |
| INF-011 | P0 | source.md:67 | Task 6 | 0.6364 | matched (containment) | keys sorted by a fixed list, numbers printed with `repr` of a `Decimal`, no timestamps of the run in any file |
| INF-012 | P0 | source.md:67 | Task 4 | 1.0 | matched (containment) | Raw `gh` JSON is stored under `raw/` with a `.sha256` beside each file, and the query text under `manifest.json` |
| INF-013 | P0 | source.md:87 | Constraints | 0.6667 | matched (containment) | No issue number appears (FR-14). There is no stored `thin` field: thin is computed from the floor at lookup (FR-23). |
| INF-014 | P0 | source.md:98 | Task 11 | 0.75 | matched (containment) | a restating path counts 0 only when the change also touches a listed source, else 1 (FR-28) |
| INF-031 | P0 | source.md:195 | Task 13 | 1.0 | matched (containment) | The pre-registration file (`preregistration.json`) names: the sample rule, exclusions, thresholds, arms, measures, margin M, confusion cap, minimum evaluable coverage and primary T |
| INF-034 | P0 | source.md:195 | Task 13 | 0.8571 | matched (containment) | Replay is the secondary evaluation; prospective records are primary (O-8). |
| INF-035 | P0 | source.md:201 | Constraints | 0.4706 | unmapped | dataset builder (adapters for issues, PRs, claim comments, transcripts), clock, active time at the thresholds, rejects ledger; run it on the IronbellyOrg repositories |
| INF-036 | P0 | source.md:202 | Task 14 | 0.75 | matched (containment) | Distribution table with n, thin list, source coverage; the evidence report; the back-test design; the proposal |
| INF-037 | P0 | source.md:202 | Task 11 | 0.6364 | matched (containment) | Rebuild twice, byte-identical (FR-9); report names every UNVERIFIED source (FR-13) |
| INF-038 | P0 | source.md:203 | Task 14 | 1.0 | matched (containment) | Clay's decision on the snapshot, the proposal and O-1..O-21 |
| INF-046 | P0 | source.md:217 | Constraints | 0.8182 | matched (containment) | P0 tools stay under `.dev/estimation/tools/` and are promoted to `src/superclaude/cli/estimate/` in P1 |
| INF-047 | P0 | source.md:218 | Task 11 | 0.75 | matched (containment) | JSON for registry, table and constants |
| INF-053 | P0 | source.md:229 | Constraints | 0.3333 | unmapped | DD-3 (what happens without the guard) needs Clay's confirmation with O-11. |
| INF-054 | P0 | source.md:230 | Task 11 | 0.4615 | unmapped | Where shadow records are kept: this design proposes `.dev/estimation/shadow/` in the repository and says whether it is tracked is Clay's call |
| INF-055 | P0 | source.md:232 | Constraints | 0.5833 | unmapped | transcript retention and issue-to-session attribution (step 1); the Complexity issue field fill on closed issues (step 1) |
| INF-057 | P0 | source.md:252 | Task 14 | 0.625 | matched (containment) | Scope check blind to new files (M-01, Blocking Decision). |
| INF-058 | P0 | source.md:253 | Task 11 | 0.9091 | matched (containment) | Two builds of the table from the same snapshot and registry give byte-identical `table.json` and `table-report.md` |
| INF-059 | P0 | source.md:254 | Task 14 | 1.0 | matched (containment) | The proposal carries a version line and ends by asking Clay to reply in the pull request and the story file naming the snapshot identifier and the proposal version |
| INF-060 | P0 | source.md:255 | Task 4 | 0.8571 | matched (containment) | First-commit times of the linked pull requests are acquired. |
| INF-061 | P0 | source.md:256 | Task 6 | 0.7 | matched (containment) | The check that the manifest holds the policy SHA-256 belongs to the task that builds the manifest, not to the task that freezes the policy. |
| INF-062 | P0 | source.md:257 | Constraints | 0.8571 | matched (containment) | No acceptance line may fix the thin-evidence floor at 10 |
| INF-063 | P0 | source.md:258 | Task 8 | 0.8182 | matched (containment) | `manifest.json` holds the gap rule and every idle threshold, and each record's thresholds equal that list. |
| INF-064 | P0 | source.md:259 | Constraints | 0.7 | matched (containment) | must allow the two calls the plan needs: `gh repo list IronbellyOrg` and `gh api graphql` |
| INF-065 | P0 | source.md:260 | Task 5 | 0.5714 | unmapped | the dataset is rebuilt after the registry exists so that records carry `subsystems` |
| INF-066 | P0 | source.md:264 | Task 14 | 0.5556 | unmapped | a remote ref moves after a fetch (the scope check must use the saved commit) |
| INF-067 | P0 | source.md:265 | Task 7 | 0.875 | matched (containment) | store the transcript interval file once, and hash it into the snapshot sources |
| INF-068 | P0 | source.md:266 | Task 6 | 0.8182 | matched (containment) | the identifier inputs include the policy, the raw sources, the transcript interval file and the registry hash |
| INF-069 | P0 | source.md:267 | Task 5 | 0.75 | matched (containment) | resolve the start after the intervals exist |
| INF-070 | P0 | source.md:269 | Task 5 | 0.3 | unmapped | An empty or unexpectedly small population must fail the run, not pass vacuously (INV-011). |
| INF-071 | P0 | source.md:270 | Task 7 | 0.8 | matched (containment) | Subagent transcripts sit one level deeper |
| INF-072 | P0 | source.md:271 | Task 5 | 0.75 | matched (containment) | compare the number of paths with the changed-file count of the pull request and flag a mismatch (INV-013) |
| INF-073 | P0 | source.md:272 | Constraints | 0.6667 | matched (containment) | Owner values written as nulls must keep their illustration value next to the marker |
| INF-074 | P0 | source.md:273 | Task 7 | 0.75 | matched (containment) | Session attribution must derive the repository |
| INF-075 | P0 | source.md:274 | Task 3 | 0.7778 | matched (containment) | issue 721's own claim comment must be found and the result recorded (M-11) |
| INF-076 | P0 | source.md:275 | Task 6 | 0.8333 | matched (containment) | Task 9 depends on the task that builds the dataset (M-12). |
| INF-077 | P0 | source.md:276 | Task 2 | 0.6 | matched (containment) | write to a provisional folder under the routed root; the build task renames it to the identifier (M-13) |
| INF-078 | P0 | source.md:277 | Task 10 | 1.0 | matched (containment) | the table reports elapsed hours at both ends (M-15) |
| INF-079 | P0 | source.md:278 | Constraints | 0.8571 | matched (containment) | Every `gh api repos/...` call carries `--method GET`, and no GraphQL text contains `mutation`, checked by test (M-16). |
| INF-080 | P0 | source.md:279 | Constraints | 0.875 | matched (containment) | Stored raw files end with exactly one newline and have no trailing spaces |
| INF-081 | P0 | source.md:280 | Task 14 | 0.75 | matched (containment) | The departure from the `tests/estimate/` location is listed as a decision for Clay (M-18). |
