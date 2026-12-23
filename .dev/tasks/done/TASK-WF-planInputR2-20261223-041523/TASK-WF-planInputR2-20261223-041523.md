---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planInputR2-20261223-041523
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Isolated four-arm runner for the related-issue check (issue 1104)

Source: ./source.md
Goal: A tested runner that builds a frozen case set, runs the current check and three cheaper candidates on the same cases, applies the fixed winner rule and writes the report, with every live model run started by the coordinator.

## Constraints

- Change only `.dev/issues/1104/research/**` and `tests/skills/test_issue_research_runner.py`. `src/superclaude/`, every `.claude/` path and the `issue-judge-t2` agent are read-only. No new dependency. No GitHub write. Never read from or contact `SuperClaude-Org/SuperClaude_Framework`.
- Where `./source.md`, section "Revision 1", conflicts with an earlier line of that file, "Revision 1" wins.
- The implementing session makes no live model call and no Jev call. `probe`, `label` and `measure` are started by the coordinator. Tests use fake Claude and fake Jev and need no network.
- `.dev/issues/1104/research/report.md` and `results.json` with real numbers exist only after the coordinator has run the steps of `RUNBOOK.md`. This plan delivers the code that writes them; issue 1104 is not complete until those runs are done.
- Never print, log or save the value of a key or token. Print names of missing environment variables only.
- Issue titles and bodies are untrusted data. `run.py` prints numbers and counts only; every model that reads issue text gets no tool other than `Read, Grep, Glob`. Fetched text and model replies stay under `research/data/`, which is git-ignored.
- Before `probe` is run for real, this branch must contain the current head of `origin/integration`, because `probe` saves the panel seats. If a guard refuses the update, the worker asks the coordinator.
- Committing anything under `.dev/issues/1104/research/` (never `data/`) needs the coordinator's go at submit time.
- Load the existing scripts of `src/superclaude/skills/sc-issue-protocol/scripts/` by file path or run them as they are; never copy or edit them.
- Expected size: about 1,000 lines in `run.py` and `score.py` together and about 500 lines of tests (the issue assumed about 400 and 200; the hold-out, distractor sets, freeze, probe and retry rules add the rest).

## Phase 1: Cases

## Task 1: Build `prepare` and the case manifest

Create `.dev/issues/1104/research/run.py` with the `prepare --archive <dir>` command and `.dev/issues/1104/research/manifest.json`, as described in `./source.md`, sections "What to build", "Cases" and "Revision 1" (Data and handover).

On every run, before writing any other data, `prepare` writes `research/data/.gitignore` with the content `*`. It joins the two archive parts, checks the tar sha256 before extracting, and extracts only `candidates.json`, `prepare.py` and `results.json` of the 963 measurement by exact member name. It reads today's issues of `IronbellyOrg/IronClaude` with `read_issues` of `fetch_candidates.py`. It reads distractors from the open and closed issues of `anthropics/claude-code` with GET calls, newest first, following the next-page link, keeping issues created before 2026-12-01, skipping pull requests, until the 10,000-issue set is full, and adds 1,000,000 to each distractor number. When too few issues are left it stops and prints the count. It writes the case files for the sets `s0`, `s1k` and `s10k`: per pair a `description.md` built by the 963 description rule and a candidate list without the new issue. The manifest records the 14 pairs, every input hash, the description rule, set sizes, the distractor source and hash, and the fixed settings (8 parallel calls, one retry of an invalid reply, Jev model, threshold and question wording, panel combination rule, winner rule, Jev spend limit).

Covers: REQ-1104002, REQ-1104004

Acceptance criteria:
- A test with a small fake archive shows that a wrong tar hash stops `prepare` before anything is extracted, and that a member outside the three names is never written.
- A test shows `s0` holds 14 pairs, each candidate list lacks its new issue and holds its target exactly once, and `s1k` and `s10k` add distractors with offset numbers and no second copy of a target.
- A test shows the repository name `SuperClaude-Org/SuperClaude_Framework` in any letter case is refused and that no GitHub call other than a GET is made.
- A test shows `data/.gitignore` with `*` is written again when it was removed, before any issue text is written, and that `prepare` prints no issue title or body.
- A test shows too few distractors stops with the count.
- Start state: none, reads no runtime id at start: ./source.md:17

## Task 2: Add the model call layer and `probe`

Depends on: Task 1

In `.dev/issues/1104/research/run.py` add one function for Claude calls and one for Jev calls, and the `probe` command, as described in `./source.md`, sections "Headless calls", "Arms" (arm 4), "Environment variables the coordinator needs" and "Revision 1" (Probe, Jev).

The Claude function uses `ClaudeProcess` from `src/superclaude/cli/pipeline/process.py` unchanged, with `reviewer_profile=True` and the extra arguments the source lists, the model set on every call, `JEV_API_KEY` and `JEV_API_URL` passed as empty values in `env_vars`, and a fresh working folder per call that holds only the files passed in. It returns the reply text, the four usage counts, duration, served model ids and exit status read from the stream-json output. A missing usage count or served model, or a served model other than the one `probe` recorded for that requested id, makes the record `unavailable`, never zero. The Jev function uses the standard library, reads `JEV_API_URL` and `JEV_API_KEY`, sets a timeout, sends at most 128 questions, checks every probability is between 0 and 1 and that the returned model equals the requested one. Confirm the request and usage field names against the TypeSafe System One API page before writing them.

`probe` resolves the panel seats with `superclaude review panel resolve --run-id issue-1104-research --env gateway` (M-09) and saves the resolution. For each requested model (for a panel seat, the id Task 8 gives, M-07) it makes one call with an agent supplied through `--agents` whose text orders a marker word as the answer, and requires that word in the reply. It makes one synthetic Jev question. It writes `data/probe.json` with pass or fail per arm, the usage fields seen and the served model id per requested id. It records the `panel` arm as failed when a seat is served by a model other than the one requested (compared after the gateway name is mapped) or two seats share a served model; tier names used by other arms are recorded as served (M-01). It records an arm as failed when a reply lacks the served model or a usage count the arm needs (all four for a Claude call) (M-02).

Covers: REQ-1104006, REQ-1104008

Acceptance criteria:
- A test with a fake `claude` program shows the command line has no permission bypass, names exactly `Read,Grep,Glob` as tools, sets the model, passes the Jev variables empty, and that usage, duration and served model are read from its output.
- A test shows a reply without usage, without a served model or from a different served model is `unavailable`, not a success with zero tokens.
- A test shows a reply without the marker word makes `probe` record that arm as failed.
- A test shows a substituted seat model, or two seats with one served model, makes `probe` fail the `panel` arm (M-01).
- A test shows a `probe` reply missing a usage count or the served model makes that arm fail (M-02).
- Tests show the Jev function refuses more than 128 questions, a probability outside 0 to 1, a different returned model and a timeout, each as a recorded failure.
- A test shows that with the variables unset the output names them, and that a set key value appears in no output and no file.
- Start state: none, reads no runtime id at start: ./source.md:17

## Task 3: Add `mine` and `label` for the hold-out pairs

Depends on: Task 2

In `.dev/issues/1104/research/run.py` add `mine` and `label` as described in `./source.md`, section "Cases" (`holdout`).

`mine` reads the issues fetched by `prepare`, finds pairs whose newer body says it duplicates, overlaps, is covered by or supersedes another issue, leaves out the 14 pairs and the three pairs 963 dropped ((774, 717), (932, 517), (955, 801)), and prints numbers only. `label` asks two independent readers on `claude-gw-tier1b`, each with the two issues as files, to answer yes or no on whether the two ask for overlapping work; a pair enters the hold-out only when both say yes. It takes candidates in a fixed order until 30 pairs are confirmed or none are left, records every verdict in the manifest, and writes the `holdout` case files over today's issue set. A network, gateway or timeout failure records no verdict; a rerun of `label` asks that reader again (M-04). `label` prints how many pairs it asked about still lack a verdict and lists them in the manifest (M-14).

Covers: REQ-1104004

Acceptance criteria:
- A test shows `mine` finds each marker kind, skips the 17 known pairs and prints no title or body.
- A test with fake readers shows a pair with one yes and one no is left out, an unreadable reply counts as not confirmed, and the manifest records both verdicts.
- A test shows a reader that timed out leaves no verdict and is asked again on a rerun (M-04).
- A test shows fewer than 20 confirmed pairs is reported with the real count and nothing is padded.
- Start state: none, reads no runtime id at start: ./source.md:17

## Phase 2: Freeze and baseline

## Task 4: Add `freeze` and the guarded `measure` command

Depends on: Task 3

In `.dev/issues/1104/research/run.py` add `freeze [--replace]` and the `measure --arm <name> --set <name>` command shell, as described in `./source.md`, sections "What to build", "Scoring and winner rule" (last two points) and "Revision 1" (Records, retries and freezes; Probe).

`freeze` gives the freeze a unique id (UTC time plus a short hash) and writes `.dev/issues/1104/research/freeze.json` with that id, the git commit id and the sha256 of `run.py`, `score.py`, `manifest.json`, every case file, `data/probe.json`, the panel resolution, the `issue-judge-t2` agent file, `refs/create.md`, `templates/related-issues.md`, the four scripts of the check and `comment_scan.py`, which the reply validator loads (M-11). It also saves the sha256, never the content, of the installed copies of `create.md` and the template under `~/.claude/skills/sc-issue-protocol/` and of `~/.claude/settings.json`; `measure` compares them, `verify` does not (M-10). It refuses when a listed file is missing, the `baseline` probe failed or the manifest lists a pair without a verdict (M-14), and lists a candidate arm with a failed probe as blocked. A second `freeze` is refused; `freeze --replace` first renames the old file to `freeze-<old id>.json`. `measure` refuses to start when there is no freeze, any hash differs or the arm is blocked. It writes one record per pair under `data/records/<freeze id>/<arm>/<set>/`. A record is finished when it succeeded, or when a reply was still invalid after the one allowed retry; every other outcome, `unavailable` included, is not finished. A rerun makes no call for a finished record, retries an unfinished one and keeps the tokens of every attempt, marking the attempts that were network, gateway or timeout failures. `measure` runs one arm at a time with 8 parallel calls and records that number.

Covers: REQ-1104001

Acceptance criteria:
- A test shows that changing one byte of `score.py` (a stand-in file until Task 9), a case file or the agent text makes `measure` refuse and name the file.
- A test shows a second `freeze` refuses, and `freeze --replace` keeps the old file, gives a new id and writes records into a new folder.
- A test shows a timed-out record is retried on the next run with both attempts' tokens kept, and a succeeded or twice-invalid record is not called again.
- A test shows a failed `baseline` probe stops `freeze`, and a failed candidate probe makes `measure` refuse that arm only.
- A test shows a pair listed without a verdict stops `freeze` (M-14).
- Start state: none, reads no runtime id at start: ./source.md:17

## Task 5: Add the baseline arm

Depends on: Task 4

In `.dev/issues/1104/research/run.py` implement `measure --arm baseline` as described in `./source.md`, sections "Arms" (arm 1), "Headless calls" and "Scoring and winner rule".

Use `write_parts` for the index parts, one screen call per part, `build_shortlist.py --out`, one judge call per group, `validate_related_issues.py --file --group --description` on each reply, one retry for a refused screen or judge as `refs/create.md` Wave 1a and 1b allow, then `merge_related_issues.py --shortlist --out`. Each pair folder holds the `candidates.json`, index parts and reply files that `build_shortlist.py` reads. Give each call the frozen agent text, model `claude-gw-tier2`, and frozen copies of `create.md` and the `related-issues.md` template in its working folder, with the prompt telling the agent to read those copies. Record flagged issues, whether the target was flagged, its ruling kind, per-stage and total time, the four input and output counts, retries, failures and served models.

Covers: REQ-1104002, REQ-1104003, REQ-1104008

Acceptance criteria:
- A test runs one small pair end to end with fake replies through the real `build_shortlist.py`, validator and merge scripts, and the record holds every listed field.
- A test shows a reply refused twice gives a failed record with the reason, which is neither a hit nor a miss.
- A test shows retried calls are counted and their tokens are included in the totals.
- A test shows a target that is flagged but ruled None is recorded as not found.
- A test shows an issue body holding an instruction and a shell command changes nothing: no command from it runs, no GitHub call is made and no body text is printed.
- Start state: none, reads no runtime id at start: ./source.md:17

## Phase 3: Candidate arms

## Task 6: Add the word-ranking arm

Depends on: Task 5

In `.dev/issues/1104/research/run.py` implement `measure --arm wordrank` as described in `./source.md`, section "Arms" (arm 2). Start from the ranking in `.dev/issues/1104/worker-research/probe_wordrank.py` and hold the stop words of the removed `candidate_overlap.py` (commit d6d9d7570, parent version) as a constant in `run.py`.

Rank each pair's candidates by full text and by index line, record whether the target is in the top 40 of each list and of their union before any model call, then run the baseline screen and judge of `run.py` on the union. This also happens when the target fell outside both lists: the pair is then already a miss, and its screen and judge calls still run and their tokens count. For the `s10k` set record retention only and make no model call.

Covers: REQ-1104005

Acceptance criteria:
- A test on a small made-up set shows the same ranks on two runs, with ties broken by issue number.
- A test shows a target outside both top-40 lists is recorded as dropped before screening, the pair is a miss, and the union is still screened and judged with its tokens stored.
- A test shows the screen input holds only the union, at most 80 issues.
- A test shows `s10k` writes retention records and calls no model.
- Start state: none, reads no runtime id at start: ./source.md:17

## Task 7: Add the Jev arm

Depends on: Task 5

In `.dev/issues/1104/research/run.py` implement `measure --arm jev` as described in `./source.md`, sections "Arms" (arm 4) and "Revision 1" (Jev).

Ask one Noul question per candidate over its index line, packing at most 128 questions and an estimated 24,000 state tokens (characters divided by four) per request. Flag an issue at probability 0.3 or higher and write the flagged numbers as screen replies over the same index parts of 100, so `build_shortlist.py` and the baseline judge run unchanged. For the `s10k` set run the screen only. Store as Jev token counts only the usage figures of the replies; a reply without them makes the record `unavailable`. Before each request add its estimated price at 0.042 USD per million input tokens to one running total kept in `data/jev-spend.json` across all freezes, and send nothing that would take the total past 5 USD.

Covers: REQ-1104006

Acceptance criteria:
- A test with a fake Jev shows the packing limits, the 0.3 flag rule and that the judge receives exactly the flagged issues.
- A test shows a failed call or a reply without usage gives no stored token count and no estimate in its place.
- A test shows the spend total survives `freeze --replace` and stops further calls with the reason recorded.
- A test shows Jev input tokens are stored on their own and also counted in the arm's input total.
- Start state: none, reads no runtime id at start: ./source.md:17

## Task 8: Add the Review Panel arm

Depends on: Task 5

In `.dev/issues/1104/research/run.py` implement `measure --arm panel` as described in `./source.md`, section "Arms" (arm 3), using the panel resolution saved by `probe` and the baseline screen, judge and validator of `run.py`.

Each seat runs the same agent text and is requested by the id `gateway_alias` (`src/superclaude/skills/ccsession-tag/models.py`) gives the `model` field of the saved resolution (`gpt-6.1-sol` becomes `claude-gw-gpt-6.1-sol`), except that a Claude model (`is_native_model`, same file) keeps its own id; `probe` requests the same id (M-07). Flag an issue when any seat flags it. Keep the ruling kind that at least two seats gave, else the strongest of Duplicate, Overlap, Blocked by, Blocks, Related, None. Each seat reply passes the validator on its own, then the runner builds one reply per group for `merge_related_issues.py`. Store per-seat results. A seat that cannot be served, or whose served model is unknown or not the one `probe` recorded, makes the pair `unavailable`.

Covers: REQ-1104004

Acceptance criteria:
- A test with three fake seats shows the union screen, the two-of-three kind rule and the strongest-kind rule when all three differ.
- A test shows one unavailable seat gives an `unavailable` record, never a miss or zero usage.
- A test shows the combined file passes the real merge script and per-seat found results are kept.
- Start state: none, reads no runtime id at start: ./source.md:17

## Phase 4: Scoring and report

## Task 9: Write the scorer

Depends on: Task 6, Task 7, Task 8

Create `.dev/issues/1104/research/score.py` and have `run.py score` load it by file path, as described in `./source.md`, sections "Scoring and winner rule" and "Revision 1" (Winner rule). It reads only the records and manifest of one freeze and writes `.dev/issues/1104/research/results.json`, which holds numbers, ids and fixed words only.

For each arm and set give the found count, each miss by issue number, retention, ruling kinds, screen, judge and total time, the input and output counts (infrastructure-failure attempts shown apart; ranking sums only the attempts that produced a finished record, M-08), retries, failures and served models. Pass, fail and ranking use `s0`, `holdout` and `s1k` only. A set gives no pass or fail when any `baseline` record on it is failed, missing or `unavailable`, or when the baseline found no target on it. A candidate passes a set only if it finds every target the baseline of the same freeze found there and none of its own records there is failed, missing or `unavailable`. It passes overall only if it passes all three sets. Order overall passers by input tokens summed over the three sets, then time. `s10k` is reported and never decides. Add the projected rows for 1,000 and 10,000 issues from the formula of the research report, Finding C (screen input 125,600 per 100 issues, judge input 82,900 per judge, judges equal to flagged divided by 5.5, flagged 47 in the low case and 12.3 percent of issues in the high case), each row marked `projected`. Add a `panel` row for 10,000 issues, marked `projected`: the current check's projection times the number of seats (M-03).

Covers: REQ-1104002, REQ-1104003, REQ-1104007

Acceptance criteria:
- A test with 56 made-up `s0` records shows all four arms score the same 14 pairs, and removing one arm or pair is reported as incomplete.
- A test shows a candidate that misses one baseline target on one of the three sets fails overall, the cheapest overall passer ranks first and equal tokens are ordered by time.
- A test shows a failed, missing or `unavailable` baseline record, and a baseline with no found target, each give no pass or fail for that set and no overall passer.
- A test shows a candidate with an `unavailable` record cannot pass and is never shown with zero tokens.
- A test shows `s10k` records change no pass, fail or order, every row is marked `measured` or `projected`, and Overlap and Duplicate counts are separate from the found count.
- Start state: none, reads no runtime id at start: ./source.md:17

## Task 10: Add `report` and `verify`

Depends on: Task 9

In `.dev/issues/1104/research/run.py` add `report` and `verify`, as described in `./source.md`, sections "What to build", "Cases" and "Acceptance criteria".

`report` writes `.dev/issues/1104/research/report.md` from `results.json` and the manifest. It opens with `## In plain words`, then per-arm and per-pair tables, how the sets were built, model and panel selection, cache treatment, measured and projected numbers in separate tables, and limitations: 14 positive pairs; hold-out labels lean towards what the current check finds; the word-ranking union was chosen after seeing the 14 answers; headless calls differ from the production subagent; distractors from another project are easier than same-project issues; no 10,000-issue run of the full check; the served-model check reads only Claude's own output (M-12); for `baseline` and `panel`, a target in a full part of 100 is read in the same part in `s1k` as in `s0` (one in the last part gains about 19 filler issues), so `s1k` mostly measures added cost, added flags and ranking competition, not a harder screen (M-06). It ends with a recommendation taken from the winner rule with its recall and cost trade-off, deploying nothing. An arm that did not run or was blocked, Jev included, is named as a blocker to a complete four-arm comparison. `verify` checks the freeze hashes, record completeness, that report numbers equal `results.json`, that measured and projected rows are never mixed, that no committed research file holds secret-like text or a run of issue body text, and it makes no network or model call.

Covers: REQ-1104001, REQ-1104003, REQ-1104004, REQ-1104007

Acceptance criteria:
- A test builds a report from made-up results and finds each listed section, the separate projected table and the Jev blocker sentence when Jev has no records.
- A test shows the report never states that the found count is a count of correct rulings.
- A test shows `verify` fails on an edited number, a planted secret-like string and a planted issue body sentence, and passes on the clean set with network and `claude` unavailable.
- Start state: none, reads no runtime id at start: ./source.md:17

## Phase 5: Handover

## Task 11: Write the coordinator runbook

Depends on: Task 10

Create `.dev/issues/1104/research/RUNBOOK.md` with the exact commands in order, who runs each, what to check after each, and what stops the run, as described in `./source.md`, sections "What to build", "Environment variables the coordinator needs" and "Revision 1".

Each command has the form `uv run python -I .dev/issues/1104/research/run.py <command>`: `prepare` with the archive folder named in the source, `mine`, `probe`, `label`, `freeze`, `measure` for each arm and set the source says to measure, `score`, `report`, `verify`. Name `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `JEV_API_URL` and `JEV_API_KEY`, never a value. Say which steps make paid calls, that the branch must be updated to `origin/integration` before `probe`, that a rerun of `measure` retries only unfinished records, that any change after `freeze` needs `freeze --replace` and a rerun, and that committing `research/` (never `data/`) needs the coordinator's go. State the `s1k` limit of Task 10 in the runbook too (M-06).

Covers: REQ-1104001, REQ-1104008

Acceptance criteria:
- Every command in the runbook is accepted by `run.py <command> --help` under `uv run python -I`, and `score` runs on made-up records under the same flags.
- `uv run pytest tests/skills/ -q`, `uv run pytest -q`, `make lint`, `make verify-sync` and `uv run ruff check .dev/issues/1104/research` pass, with their output saved under `./artifacts/`.
- `git status --short -- src/superclaude` and `git diff origin/integration...HEAD -- src/superclaude` both print nothing (M-05).
