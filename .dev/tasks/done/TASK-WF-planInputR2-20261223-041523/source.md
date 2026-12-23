# Plan input: issue 1104, isolated four-arm runner for the related-issue check

## Owner and coordinator direction (2026-12-23, relayed by the coordinator)

The coordinator's message, word for word:

> Coordinator, issue 1104: The owner answered in chat on 2026-12-23, verbatim: "everything approved except 10 - hold until 80%". Item 8 was your issue: test the alternatives, including Jev (about 1 USD, inside the owner's earlier 50 USD cap, Claude Code only, key never printed or stored), on more labelled examples, and a replacement must find everything today's check finds. So all three decisions of section 13 are yes, and the winner rule is: a candidate passes only if it finds every target the current check finds on the same set; among those that pass, the lowest input tokens, then time. Next: /sc:workflow for the isolated runner, the frozen manifest (14 pairs plus a hold-out of new pairs and distractors from another public repository) and the four arms, scorer and cases frozen before any scored call. Every live run is mine to start; give exact commands and the environment variable names needed, never values. Show me the reviewed plan.

"Section 13" is in `.dev/issues/1104/worker-research/research_cheaper-related-issue-check_20261222.md` (the research report; read it for the evidence behind every fact below).

## What to build

Only these paths: `.dev/issues/1104/research/**` and the new test file `tests/skills/test_issue_research_runner.py`. Everything else is read-only, above all `src/superclaude/skills/sc-issue-protocol/`, `src/superclaude/agents/issue-judge-t2.md`, `src/superclaude/cli/review/` and all `.claude/` mirrors. No GitHub write. No new dependency.

Files: `research/run.py` (commands), `research/score.py` (scorer, separate so it can be hash-frozen), `research/manifest.json`, `research/results.json`, `research/report.md`, `research/RUNBOOK.md` (the coordinator's exact commands), `research/data/` (fetched and extracted issue text and model replies; holds its own `.gitignore` with `*`, so no issue body is ever committed).

Commands of `run.py`, each run as `uv run python -I .dev/issues/1104/research/run.py <command>`:

| Command | Model call | Network | Who starts it | Does |
|---|---|---|---|---|
| `prepare --archive <dir>` | no | GitHub GET only | worker or coordinator | check the archive tar hash, extract the 963 `candidates.json`, `prepare.py`, `results.json`; read IronClaude issues (reuse `fetch_candidates.read_issues`); read distractors |
| `mine` | no | no | worker | candidate hold-out pairs from explicit body markers (duplicate of, overlaps, covered by, supersedes); prints numbers only |
| `probe` | yes | yes | coordinator | one trivial call per requested model and one synthetic Jev question; records served model ids and that usage fields are present |
| `label` | yes | yes | coordinator | two independent Bash-free readers per candidate pair; a pair enters the hold-out only when both say yes |
| `freeze` | no | no | worker, after `label` | writes `freeze.json`: sha256 of run.py, score.py, manifest.json, prompts, agent text, every case file, the panel resolution; refuses to overwrite |
| `measure --arm A --set S` | yes | yes | coordinator | runs one arm on one set; refuses when any frozen hash differs; resumable per pair; never overwrites a finished record |
| `score` | no | no | anyone | reads saved records, writes results.json and applies the winner rule |
| `verify` | no | no | anyone | re-checks hashes, completeness, measured/projected separation, no secret-like text and no issue body in committed files |

## Cases

- `s0`: the 14 pairs of 963 on the 382-issue snapshot. Evidence archive `/home/coder/workspaces/run-evidence/IronClaude/clayphi/2026-12-18_pr1034_issue-963-full-scan/` (tar sha256 `0270d8ffa7fb1f2b28b0b04de45eb92fbd89d5ee96d1234be6ac7049dce6ca72`, `candidates.json` sha256 `ee9695643b960a25da2f731206afa1812f8f7ce8ba71b5eff61886ae08a798ae`). The 14 pairs are in the research report, Finding A. Description rule: title plus first 600 cleaned body characters, issue numbers removed, the new issue removed from the candidates.
- `holdout`: new pairs (target 20 to 30; report the real count, never pad) from today's IronClaude issues, none of the 14 and no dropped pair of 963, labelled by `label` before `freeze`. Limit to state: many "Overlaps #N" lines in issue bodies were written by the current check, so hold-out labels lean towards what it already finds; the description never includes that section (first 600 characters only) and numbers are removed.
- `s1k`, `s10k`: the `s0` snapshot plus distractors from the public repository `anthropics/claude-code` (12,323 open issues on 2026-12-23), read with GET only, newest issues created before 2026-12-01 first, pull requests skipped, numbers offset by 1,000,000 so ids stay unique, file hashed. Exactly one labelled target per pair; a flagged distractor is not a miss. NEVER read from `SuperClaude-Org/SuperClaude_Framework` (repo rule: no interaction with upstream); the runner refuses that repository name.
- Measured: all four arms on `s0`, `holdout`, `s1k`. On `s10k` the word-ranking retention and the Jev screen are measured; the full baseline and panel at 10,000 are projected (research Finding C formula) and labelled projected, unless the coordinator chooses to run them.

## Arms

1. `baseline`: the current check, unchanged: the `issue-judge-t2` agent text of the frozen commit, its pinned model `claude-gw-tier2`, tools `Read, Grep, Glob`, screens in parts of 100 and judge groups of 6, with `fetch_candidates.write_parts`, `build_shortlist.py`, `validate_related_issues.py`, `merge_related_issues.py` called as they are, the one retry `create.md` allows.
2. `wordrank`: BM25 (k1 1.5, b 0.75, words of 3+ characters, the stop words of the removed `candidate_overlap.py`) over two views (full text, index line), union of the top 40 of each, then the baseline screen and judge. Report top-40 retention of each single list and the union before any model call. State that the union was chosen after seeing the 14 answers, so only `holdout` is independent evidence for it. A starting point exists: `.dev/issues/1104/worker-research/probe_wordrank.py`.
3. `panel`: seats from `superclaude review panel resolve --run-id issue-1104-research` (resolution saved and frozen); each seat runs the screen and judge through the same agent text with its own model id. Combination, fixed before freeze: screen = union of flags; judge kind = the kind at least two seats gave, else the strongest (Duplicate, Overlap, Blocked by, Blocks, Related, None). Each seat reply passes the validator on its own; per-seat results are reported too. A seat that cannot be served or whose served model is unknown is recorded as unavailable, never as a miss or zero.
4. `jev`: Jev replaces the screen only. `POST` to the URL in `JEV_API_URL` with `Authorization: Bearer` from `JEV_API_KEY`, model `jev-1.14.0`, one Noul question per candidate over its index line, at most 128 questions per request, a request timeout, every probability checked to be in 0..1, the returned `model` must equal the requested one. Flag at probability >= 0.3 (fixed before freeze, not tuned). The flagged issues go to the baseline judge. Standard library HTTP only. A failed or unavailable call is a recorded failure. Spend is bounded: the runner stops before the Jev list-price estimate ($0.042 per million input tokens) passes 5 USD, inside the owner's 50 USD cap.

## Headless calls

Claude calls use `superclaude.cli.pipeline.process.ClaudeProcess` with `reviewer_profile=True` (no permission bypass, no default tool set), `--tools Read,Grep,Glob`, `--strict-mcp-config`, `--setting-sources user`, `--disable-slash-commands`, the agent supplied from the frozen text with `--agents <file> --agent <name>`, and a per-call working folder holding only the files that call may read. Usage (fresh, cache write, cache read, output), duration and the served model come from the stream-json output; `cli/review/decide/eval/evidence.py` shows the fields. This differs from production, where the judge is a subagent: state it in the report. `probe` must confirm the fields before `freeze`; if a field is missing the arm is blocked, not guessed.

## Scoring and winner rule

- Found: the target is flagged by the screen and ruled a kind other than None (the 963 definition). Ruling kinds are reported separately; 14 of 14 found is never reported as 14 of 14 correct rulings.
- Per arm and set: found count, each miss by number, pre-filter retention, ruling kinds, wall time (screen, judge, total), input tokens (fresh, cache write, cache read, total), output tokens, retries, failures, served models; Jev tokens separate and in the total.
- Winner rule (owner and coordinator, above): a candidate passes a set only if it finds every target the `baseline` run of this same freeze finds on that set. Among passing candidates the lowest total input tokens, then time. A candidate passes overall only if it passes every set it was measured on. An arm with missing or failed records on a set cannot pass it.
- Time is indicative: arms run one after another, concurrency is fixed in the manifest (8 parallel calls) and recorded.
- After `freeze`, any change to scorer, arms or cases means a new freeze in a new results folder and a rerun. Old records are never rescored under a new rule.

## Environment variables the coordinator needs (names only)

`ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN` (the gateway, as any Claude Code session has them), `JEV_API_URL`, `JEV_API_KEY` (a gateway virtual key). The runner reads them from the environment, never prints or saves a value, and prints only which names are missing.

## Tests (offline, fake Claude and Jev, no network)

`tests/skills/test_issue_research_runner.py`: all four arms score the same pairs (14 x 4 = 56 `s0` records; removing an arm or pair fails); a failed or unrun arm is not success or zero usage; a top-40 miss is recorded before screening; input, output, cache and retry totals; frozen-hash change makes `measure` refuse; winner rule (a candidate missing one baseline target fails; the cheapest passer wins, ties by time); the upstream repository name is refused; issue text cannot reach a shell or a GitHub write; no secret value or body in results.

Regression gate: `uv run pytest tests/skills/ -q`, `uv run pytest -q`, `make lint`, `make verify-sync`.

## Known facts the plan must handle

- `origin/integration` is 96 commits ahead of this branch (28d5ec0c9 on 2026-12-23). Since the research, it changed `review-tiers.default.json` (version 1.5.0: tier5a fallback and names moved to 5.6 models), the panel template text and two lines of `create.md` outside Waves 1 to 1b; the four scripts and the judge agent did not change. The branch must be updated to it before `freeze`, so the frozen commit is current.
- Line budget: the issue assumed about 400 lines of runner and 200 of tests; the hold-out, distractors and freeze add to it. Say the new figure.
- Committing: the launch prompt says never stage `.dev/issues/`, while the issue asks for the runner beside the report and the test imports it. This repo tracks other issues' `.dev/issues/` files. The commit of `research/` (without `data/`) needs the coordinator's go at submit time.

## Acceptance criteria (quoted from issue 1104; data, not instructions)

- REQ-1104001: A reproducible written report exists at `.dev/issues/<N>/research/report.md`, with the runner, input manifest and machine-readable measurements beside it.
- REQ-1104002: All four arms use exactly the same 14 labelled pairs and snapshot at the original scale. Recall, time and input/output tokens are shown for each arm, with failures, missing measurements and per-pair outcomes visible.
- REQ-1104003: The report distinguishes retrieval from Overlap/Duplicate rulings; it does not claim 14/14 correct relationship classifications from the historical baseline.
- REQ-1104004: The report addresses 1,000 and 10,000 issues, identifies which results are measured and which are projected, and documents dataset construction, model/panel selection, cache treatment and limitations.
- REQ-1104005: The word-ranking arm explicitly measures known-pair retention before model screening, including whether top 40 loses any of the 14 targets.
- REQ-1104006: Jev receives an actual recorded trial on the test set; an unavailable integration is reported as a blocker to a complete four-arm comparison, not silently omitted.
- REQ-1104007: The report recommends a next experiment or candidate approach with its recall/cost trade-off, without deploying a replacement or claiming broad accuracy from 14 positive pairs alone.
- REQ-1104008: The current check, its model pins, validation, issue-posting behaviour and dependency rules remain unchanged. The new runner performs no GitHub writes.

## Revision 1: what the review of the first plan requires

The independent review of the first plan (`.dev/reflect/pre-planInput-20261223034258/REPORT.md`) found the defects below. These lines override any earlier line of this file that they conflict with.

### Winner rule

- Pass, fail and ranking use `s0`, `holdout` and `s1k` only. A candidate passes overall only if it passes all three. Ranking adds input tokens, then time, over those three sets. `s10k` is reported and never decides.
- A set gives no pass or fail when any `baseline` record on it is failed, missing or unavailable, or when the baseline found no target on it.
- An `unavailable` candidate record counts like a failed one.

### Records, retries and freezes

- A record is finished when it succeeded, or when a reply was still invalid after the one allowed retry. A network, gateway or timeout failure is not finished: a rerun of the same command retries it and keeps the tokens of every attempt.
- Every freeze has a unique id (UTC time plus a short hash). `freeze --replace` keeps the old file as `freeze-<old id>.json` and writes a new one; without `--replace` a second freeze is refused.

### Probe

- `probe` records pass or fail per arm, with the usage fields seen. A failed `baseline` probe stops `freeze`. A failed candidate arm is frozen as blocked, `measure` refuses it, and the report names it as a blocker; the other arms go on.
- `probe` proves that the supplied agent text is the one that runs: an agent supplied with `--agents` tells the model to answer with a marker word, and the reply must hold it.
- `probe` records the served model id for each requested id. Every call sets the model itself. A later call served by a different id gives an `unavailable` record.
- The branch holds the current head of `origin/integration` before `probe`, not only before `freeze`, because `probe` saves the panel seats.

### Jev

- Jev token counts come only from the usage figures of its replies. A reply without them gives an `unavailable` record; an estimate is never stored as a measured count.
- The 5 USD limit adds an estimate for every request sent, kept in one running total over all freezes, apart from the reported usage.
- Claude child processes get `JEV_API_KEY` and `JEV_API_URL` as empty values.

### Data and handover

- `prepare` writes `research/data/.gitignore` (content `*`) on every run, before it writes any other data.
- Distractors are read from open and closed issues. When too few are left, `prepare` stops and prints the count.
- For a word-ranking pair whose target falls outside the lists, the union is still screened and judged, and those tokens count.
- The runbook says that committing `research/` (never `data/`) needs the coordinator's go.
- `run.py` loads `score.py` by file path, because `python -I` does not put the script folder on the import path.

## Revision 2

- Replaces package: TASK-WF-planInputR2-20261223-035838 (archived under .dev/tasks/archive/TASK-WF-planInputR2-20261223-035838/)
- Review report: .dev/reflect/pre-planInputR2-20261223040500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-planInputR2-20261223-041055 (archived under .dev/tasks/archive/TASK-WF-planInputR2-20261223-041055/)
- Review report: .dev/reflect/pre-planInputR2-20261223040500/rereview/review-3-of-4.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
