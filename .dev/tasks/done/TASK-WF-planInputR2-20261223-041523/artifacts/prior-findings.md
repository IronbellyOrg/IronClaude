review: 3 of 4

verdict: PASS (with notes)
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

All six blocking defects from the last review are fixed. I found no new blocking defect, one Medium weakness and one wording note.

## Evidence: changed lines

This comes from the coordinator's whitespace-ignoring comparison, `/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/reflect/pre-planInputR2-20261223040500/rereview/diff-w.txt`.

**BEFORE (baseline)**

```text
< slug: TASK-WF-planInputR2-20261223-035838
< `probe` resolves the panel seats with `superclaude review panel resolve --run-id issue-1104-research` and saves the resolution. For each requested model it makes one call with an agent supplied through `--agents` whose text orders a marker word as the answer, and requires that word in the reply. It makes one synthetic Jev question. It writes `data/probe.json` with pass or fail per arm, the usage fields seen and the served model id per requested id.
< `mine` reads the issues fetched by `prepare`, finds pairs whose newer body says it duplicates, overlaps, is covered by or supersedes another issue, leaves out the 14 pairs and the three pairs 963 dropped ((774, 717), (932, 517), (955, 801)), and prints numbers only. `label` asks two independent readers on `claude-gw-tier1b`, each with the two issues as files, to answer yes or no on whether the two ask for overlapping work; a pair enters the hold-out only when both say yes. It takes candidates in a fixed order until 30 pairs are confirmed or none are left, records every verdict in the manifest, and writes the `holdout` case files over today's issue set.
< For each arm and set give the found count, each miss by issue number, retention, ruling kinds, screen, judge and total time, the input and output counts (with infrastructure-failure attempts also shown apart), retries, failures and served models. Pass, fail and ranking use `s0`, `holdout` and `s1k` only. A set gives no pass or fail when any `baseline` record on it is failed, missing or `unavailable`, or when the baseline found no target on it. A candidate passes a set only if it finds every target the baseline of the same freeze found there and none of its own records there is failed, missing or `unavailable`. It passes overall only if it passes all three sets. Order overall passers by input tokens summed over the three sets, then time. `s10k` is reported and never decides. Add the projected rows for 1,000 and 10,000 issues from the formula of the research report, Finding C (screen input 125,600 per 100 issues, judge input 82,900 per judge, judges equal to flagged divided by 5.5, flagged 47 in the low case and 12.3 percent of issues in the high case), each row marked `projected`.
< `report` writes `.dev/issues/1104/research/report.md` from `results.json` and the manifest. It opens with `## In plain words`, then per-arm and per-pair tables, how the sets were built, model and panel selection, cache treatment, measured and projected numbers in separate tables, and limitations: 14 positive pairs; hold-out labels lean towards what the current check finds; the word-ranking union was chosen after seeing the 14 answers; headless calls differ from the production subagent; distractors from another project are easier than same-project issues; no 10,000-issue run of the full check. It ends with a recommendation taken from the winner rule with its recall and cost trade-off, deploying nothing. An arm that did not run or was blocked, Jev included, is named as a blocker to a complete four-arm comparison. `verify` checks the freeze hashes, record completeness, that report numbers equal `results.json`, that measured and projected rows are never mixed, that no committed research file holds secret-like text or a run of issue body text, and it makes no network or model call.
< Each command has the form `uv run python -I .dev/issues/1104/research/run.py <command>`: `prepare` with the archive folder named in the source, `mine`, `probe`, `label`, `freeze`, `measure` for each arm and set the source says to measure, `score`, `report`, `verify`. Name `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `JEV_API_URL` and `JEV_API_KEY`, never a value. Say which steps make paid calls, that the branch must be updated to `origin/integration` before `probe`, that a rerun of `measure` retries only unfinished records, that any change after `freeze` needs `freeze --replace` and a rerun, and that committing `research/` (never `data/`) needs the coordinator's go.
< - `git diff origin/integration -- src/superclaude` shows no change made by this work.
```

**AFTER (candidate)**

```text
> slug: TASK-WF-planInputR2-20261223-041055
> `probe` resolves the panel seats with `superclaude review panel resolve --run-id issue-1104-research` and saves the resolution. For each requested model it makes one call with an agent supplied through `--agents` whose text orders a marker word as the answer, and requires that word in the reply. It makes one synthetic Jev question. It writes `data/probe.json` with pass or fail per arm, the usage fields seen and the served model id per requested id. It records the `panel` arm as failed when a seat is served by a model other than the one requested (compared after the gateway name is mapped) or two seats share a served model; tier names used by other arms are recorded as served (M-01). It records an arm as failed when a reply lacks the served model or a usage count the arm needs (all four for a Claude call) (M-02).
> - A test shows a substituted seat model, or two seats with one served model, makes `probe` fail the `panel` arm (M-01).
> - A test shows a `probe` reply missing a usage count or the served model makes that arm fail (M-02).
> `mine` reads the issues fetched by `prepare`, finds pairs whose newer body says it duplicates, overlaps, is covered by or supersedes another issue, leaves out the 14 pairs and the three pairs 963 dropped ((774, 717), (932, 517), (955, 801)), and prints numbers only. `label` asks two independent readers on `claude-gw-tier1b`, each with the two issues as files, to answer yes or no on whether the two ask for overlapping work; a pair enters the hold-out only when both say yes. It takes candidates in a fixed order until 30 pairs are confirmed or none are left, records every verdict in the manifest, and writes the `holdout` case files over today's issue set. A network, gateway or timeout failure records no verdict; a rerun of `label` asks that reader again (M-04).
> - A test shows a reader that timed out leaves no verdict and is asked again on a rerun (M-04).
> For each arm and set give the found count, each miss by issue number, retention, ruling kinds, screen, judge and total time, the input and output counts (with infrastructure-failure attempts also shown apart), retries, failures and served models. Pass, fail and ranking use `s0`, `holdout` and `s1k` only. A set gives no pass or fail when any `baseline` record on it is failed, missing or `unavailable`, or when the baseline found no target on it. A candidate passes a set only if it finds every target the baseline of the same freeze found there and none of its own records there is failed, missing or `unavailable`. It passes overall only if it passes all three sets. Order overall passers by input tokens summed over the three sets, then time. `s10k` is reported and never decides. Add the projected rows for 1,000 and 10,000 issues from the formula of the research report, Finding C (screen input 125,600 per 100 issues, judge input 82,900 per judge, judges equal to flagged divided by 5.5, flagged 47 in the low case and 12.3 percent of issues in the high case), each row marked `projected`. Add a `panel` row for 10,000 issues, marked `projected`: the current check's projection times the number of seats (M-03).
> `report` writes `.dev/issues/1104/research/report.md` from `results.json` and the manifest. It opens with `## In plain words`, then per-arm and per-pair tables, how the sets were built, model and panel selection, cache treatment, measured and projected numbers in separate tables, and limitations: 14 positive pairs; hold-out labels lean towards what the current check finds; the word-ranking union was chosen after seeing the 14 answers; headless calls differ from the production subagent; distractors from another project are easier than same-project issues; no 10,000-issue run of the full check; for `baseline` and `panel`, a target in a full part of 100 is read in the same part in `s1k` as in `s0` (one in the last part gains about 19 filler issues), so `s1k` mostly measures added cost, added flags and ranking competition, not a harder screen (M-06). It ends with a recommendation taken from the winner rule with its recall and cost trade-off, deploying nothing. An arm that did not run or was blocked, Jev included, is named as a blocker to a complete four-arm comparison. `verify` checks the freeze hashes, record completeness, that report numbers equal `results.json`, that measured and projected rows are never mixed, that no committed research file holds secret-like text or a run of issue body text, and it makes no network or model call.
> Each command has the form `uv run python -I .dev/issues/1104/research/run.py <command>`: `prepare` with the archive folder named in the source, `mine`, `probe`, `label`, `freeze`, `measure` for each arm and set the source says to measure, `score`, `report`, `verify`. Name `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `JEV_API_URL` and `JEV_API_KEY`, never a value. Say which steps make paid calls, that the branch must be updated to `origin/integration` before `probe`, that a rerun of `measure` retries only unfinished records, that any change after `freeze` needs `freeze --replace` and a rerun, and that committing `research/` (never `data/`) needs the coordinator's go. State the `s1k` limit of Task 10 in the runbook too (M-06).
> - `git status --short -- src/superclaude` and `git diff origin/integration...HEAD -- src/superclaude` both print nothing (M-05).
```

## Prior blocking findings

| Prior finding | Status | What the new text does |
|---|---|---|
| The trial call accepted a substitute model, or one model behind two Review Panel seats (M-01) | Resolved | Task 2 now fails the panel in both cases and requires a test. |
| A trial reply with no token counts or no model name did not fail the arm, meaning that one of the four methods being compared (M-02) | Resolved | Task 2 now fails the arm and requires a test. |
| There was no projected Review Panel figure for 10,000 issues (M-03) | Resolved | Task 9 adds it: the current check's projection times the number of seats, marked as projected. |
| A network failure while labelling new issue pairs could drop a pair for good (M-04) | Resolved | No verdict is recorded and a rerun asks again, with a test. |
| The "production code unchanged" check would fail on correct work once the integration branch moved (M-05) | Resolved | It now checks uncommitted changes, and committed changes since the branch split from integration. |
| Nothing said that the 1,000-issue set barely makes the first screening step harder (M-06) | Resolved | The report and runbook must now say so. The stated fact holds: index parts are sorted by issue number (`/home/coder/workspaces/worktrees/IronClaude/issue-1104/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:155`), and the added outside issues are numbered above 1,000,000, so they sort last. |

## New findings

**F1. Medium. origin=changed. Unanswered pairs can leave the new test set without anyone noticing.**
Task 3 now records no verdict after a network, gateway or timeout failure. Nothing makes `label` print how many pairs are still unanswered, and `freeze` does not refuse when some are. During a gateway outage the coordinator could freeze a smaller set of new pairs without knowing that a rerun would have added more. The text also does not say what happens when a reader is answered by a different model than the trial call recorded. This stays Medium because no named requirement or acceptance check depends on it.

**F2. Note. origin=changed. The scorer's allowed inputs do not include the seat count.**
Task 9 says the scorer reads only the run records and the manifest, then asks it to multiply by the number of seats. The records hold results per seat when the panel runs. If the panel is blocked, neither input clearly holds the count. The panel template has three seats, so this is wording and changes no number.

## Coverage

- **Reviewed:** every changed line, the six prior blocking findings, and the code and research those lines rely on.
- **Self-check:** I ran no commands, so I compared each quoted line by reading both plan files instead of using `grep -nF`. The roles are not swapped.
- **Not checked:** the file hashes, the comparison itself (I used the coordinator's output), the newer integration branch, and any live model or Jev (the outside scoring service) call.
- **Earlier Medium findings:** not rechecked, as the review rules say.
- **Repeat markers:** no `repeat_of` is written, because no blocking finding is open.

## Findings block

```findings-v1
{"prior": "M-01", "status": "resolved"}
{"prior": "M-02", "status": "resolved"}
{"prior": "M-03", "status": "resolved"}
{"prior": "M-04", "status": "resolved"}
{"prior": "M-05", "status": "resolved"}
{"prior": "M-06", "status": "resolved"}
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "A network, gateway or timeout failure records no verdict; a rerun of `label` asks that reader again (M-04).", "refs": ["REQ-1104004", "Task 3"], "claim": "The new test set can be frozen smaller than it should be because nothing reports or stops on pairs still without a verdict."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Add a `panel` row for 10,000 issues, marked `projected`: the current check's projection times the number of seats (M-03).", "anchor2": "It reads only the records and manifest of one freeze", "refs": ["Task 9"], "claim": "The scorer's stated inputs do not clearly hold the seat count when the panel arm is blocked."}
```
