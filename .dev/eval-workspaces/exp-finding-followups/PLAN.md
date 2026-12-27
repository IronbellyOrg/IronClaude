# Finding follow-ups experiment (issue 1674): plan of the run

## In plain words

Background: reviews save small findings that nobody answers. This experiment asks whether a script plus one answering model can give each saved finding one answer, and turn the put-off ones into issue drafts worth filing.
What each answer does: PASS means the method met every pass line; nothing is adopted by it. FAIL means it did not, or the run was not complete.
Risks: model readers stand in for people; a change to a frozen file after the freeze voids every scored call.

## Method and the two arms

A script gathers the findings, today's code around each, the commits since it was saved and a shortlist of issues. One answering helper answers each package: `fixed`, `refuted`, `put off` or `needs a decision`. A script checks every quoted proof; a failed proof becomes `needs a decision`, with no second try. A serious finding is never dismissed by the model alone. Findings about one problem are joined, and one draft is written per put-off problem. Two blind readers, who never see the answer, rate the drafts, the decision items and the mixed-in controls.

- **Arm B** is the script's list and drafts.
- **Arm A** is a count over the same checked answers, with no second judgment pass: `fixed` (a checked commit), filed (points to a recorded issue with a checked quote), lost (put off or needs a decision, no recorded issue, both readers call it real), open and not confirmed (every other such item with no recorded issue), and not a problem (`refuted`). The gain of arm B over arm A is the number of lost findings.

The pass rule, every number, the model names, the seed and the pool commit are in `pass-rule.json`. The verdict is PASS or FAIL as that file says.

A put-off finding already recorded in an issue gets a pointer to that issue and no draft: this is this experiment's reading of "existing issues are looked up first".

## Who starts the calls

The worker session starts every helper by name with the Agent tool, one packet per call, at most 5 at a time. No script starts a model. Start every helper without a session name: a named session is given a message tool, and a call that uses it fails the leak check.

starter confirmed: 2026-12-27, call `answer-answer-TASK-WF-designSpec-20261212-030419` (made and collected end to end; its status was `failed:leak tool SendMessage`, see the trial record)

| Role | Helper name |
|---|---|
| answer | `decide-seat-claude-sonnet-5-6` |
| reader-1 | `decide-seat-gpt-6-1-sol` |
| reader-2 | `decide-seat-qwen4-max` |

The prompt of a call is one sentence: `Read <absolute packet path>; that file is your whole input, and reply exactly in the form it asks.` The record path of a call is the helper's saved session record, `~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl`. No reply is typed or edited by hand.

Rules of the hand steps:

- `collect` commands are run one at a time, never two at once.
- `check_answers` is run only after every call of the stage has its usage row.
- `reader_packets` is run only after `check_answers`.
- `check_packets` is run only after every reader call of the stage has its usage row.
- A helper call that has ended and left no session record is collected with the word `none` in place of the record path, and is named in the report to the coordinator: `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect <stage> <role> <packet> none`
- No call is sent again after it failed; a failed call counts as failed.
- A batch is the calls started together (at most 5).

## Paths

- The code export: `<system temporary directory>/exp-1674-export/` (on the machine of this run, `/tmp/exp-1674-export/`). The helpers search this folder and read their own packet, nothing else.
- Every `local/...` path in this file is below the experiment folder `.dev/eval-workspaces/exp-finding-followups/`. Every command is run from the repository root.
- `<packet>` in a command and in a helper prompt is the absolute path that the building step printed (packets are in `local/packets/`). A relative path there records a good call as failed, and the call is not sent again.
- `<record>` is the absolute path of the helper's session record.
- The three helper definition files: `.claude/agents/<helper name>.md` in the checkout when it exists, else `~/.claude/agents/<helper name>.md`.

## Hand steps of the trial

The trial uses the three pilot packages of `cases.json`; they are never scored. It runs before any freeze.

1. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py cases`
2. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py snapshot` (one read-only issue list)
3. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py export`
4. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py answer_packets trial`, then record the sha256 of the three helper definition files with `sha256sum`. Record it again after every batch of calls of the trial and before the next one (`steps.py verify` cannot pass before a freeze).
5. Note the time. Start the answering helper on `local/packets/answer-TASK-WF-designSpec-20261212-030419.md` alone and wait for it.
6. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect trial answer <packet> <record>`
7. Search check: write `local/packets/lib-search.md` that asks the helper to find the function `fill_prompt` below a `lib/` folder, from the export root, with its own search tool, and to report path and line. Start the answering helper on it. Its record must show no read or search outside the export and that packet; list its reads and searches in the trial evidence.
8. Known-match check: write `local/known-match.json`, a list of at least 5 pairs `[finding, issue number]`, each finding a made-up paraphrase of an issue of the snapshot that does not name its path, with the keys `id`, `text`, `path` and `path_raw`. Then run this one line; it must report `passed: True`.

```
uv run python -c "import sys,json; d='.dev/eval-workspaces/exp-finding-followups/'; sys.path.insert(0,d); import issues; print(issues.known_match(json.load(open(d+'local/known-match.json')), issues.load_snapshot(d+'local/issues')))"
```

9. Check that the sha256 of the three definition files is still the one of step 4.
10. Start the answering helper on the packets of the other two pilot packages; collect each with the command of step 6.
11. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py check_answers trial`
12. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py reader_packets trial`
13. Start both readers on every `local/packets/reader-trial-<n>.md`; collect each: `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect trial reader-1 <packet> <record>` and the same with `reader-2`.
14. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py check_packets trial`
15. For every `local/packets/check-trial-<n>.md`, start the reader of entry `<n>` (counted from 1) of the list in `local/rows/checks-trial.json`, then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect trial check <packet> <record>`
16. Record in `trial.json`: every call (helper, packet, record path, status, served model, tokens, seconds), the served model seen for each role under `served_models`, and the eight gates. Fill the line `starter confirmed:` above with the date and the call id. When a served model is spelled differently from `pass-rule.json`, correct the spelling there; no number changes.

A gate is set to true only when:

| Gate in `trial.json` | True when |
|---|---|
| `starter confirmed` | one real helper call was made and collected end to end, and the line above is filled |
| `lib search` | the search of step 7 found the function below a `lib/` folder of the export |
| `known match` | the line of step 8 printed `passed: True` |
| `helper runs` | each of the three helpers showed one run that read and searched only the export and its own packet |
| `replies parse` | every trial reply of the last round parses |
| `served models` | the served models are the named ones |
| `no leak` | no leak was found |
| `proof failures` | at most 20 percent of the trial answers failed their proof |

If a gate is still not met after the two fix rounds, stop and report the cause.

A fault found in the trial is fixed test first, in at most two rounds. A round starts with `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py void` and builds the packets again. A call whose packet did not change is collected again from its saved record; a new helper call is started only for a changed packet. A fix that changes the export deletes it, runs `export` again and repeats step 7.

## Freeze

Before the first command: replace the words under `## Projection` with the measured tokens and seconds per answering call and per reader call, the measured items per finding, and the projected number of calls and run time of stage 1 and of stage 2, with at most 5 calls at a time. This file is frozen, so this cannot be done later without a void.

1. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py answer_packets 1`
2. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py answer_packets 2`
3. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py freeze`
4. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py verify`

## Hand steps of stage 1

1. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py verify`
2. Start the answering helper on each stage 1 packet `local/packets/answer-<package>.md`, in batches of at most 5. Before and after every batch: `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py verify <served model> <served model>` with the served models seen.
3. For each call: `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect 1 answer <packet> <record>`
4. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py check_answers 1`
5. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py reader_packets 1`
6. Both readers on every `local/packets/reader-1-<n>.md`, with `verify` around every batch; then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect 1 reader-1 <packet> <record>` and the same with `reader-2`.
7. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py check_packets 1`
8. One check per packet `local/packets/check-1-<n>.md`, by the reader of entry `<n>` (counted from 1) of the list in `local/rows/checks-1.json`, with `verify` around every batch; then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect 1 check <packet> <record>`
9. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py decide`. Exit 0: run stage 2. Exit 1: make no stage 2 call, record the reason it printed, and go on with step 9 of the next list.

## Hand steps of stage 2 and the result

1. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py verify`
2. Start the answering helper `decide-seat-claude-sonnet-5-6` on each stage 2 packet `local/packets/answer-<package>.md`, in batches of at most 5. Before and after every batch: `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py verify <served model> <served model>`
3. For each call: `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect 2 answer <packet> <record>`
4. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py check_answers 2`
5. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py reader_packets 2`
6. Both readers, `decide-seat-gpt-6-1-sol` and `decide-seat-qwen4-max`, on every `local/packets/reader-2-<n>.md`, with `verify` around every batch; then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect 2 reader-1 <packet> <record>` and the same with `reader-2`.
7. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py check_packets 2`
8. One check per packet `local/packets/check-2-<n>.md`, by the reader of entry `<n>` of the list in `local/rows/checks-2.json`, with `verify` around every batch; then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect 2 check <packet> <record>`
9. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py score`, then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py verify`, then `score` once more. Both runs give one verdict.

## The check of the helpers during a run

`steps.py verify` with the served models seen runs before and after every batch. It names any changed frozen file, tracked file outside `.dev/`, export file or helper definition file. A served model that differs from the frozen one is recorded by `collect` as a failed call and never voids a run. If it keeps happening, that is at a second call of a stage served by another model, stop and report to the coordinator.

## After a change to a frozen file

One sequence serves both cases, a fault in the scored run and a fix that the review of part 07 asks for before the first scored call:

1. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py void`
2. The fix, with its test.
3. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py answer_packets 1`
4. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py answer_packets 2`
5. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py freeze`
6. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py verify`
7. Then every scored call again.

The one exception: when `verify` names a removed export file (the system temporary directory lost files), no frozen file changed and no helper call has run since a `verify` that exited 0 or named only a served model, delete the export folder and run `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py export`; `verify` must then exit 0. This is no void and no call is sent again.

The branch takes in no newer commit of the development branch between the freeze and the last scored call.

## Limits

- Reading R1: the freeze check compares the tracked files outside `.dev/` with the tree of the freeze commit, not with the pool commit.
- Reading R2: the cited path is shown to the readers as it is, also when it holds a package name.
- Reading R7: the text a reader wrote as concern or trigger goes unmasked into a check packet; packets never leave `local/`.
- Reading R11: the list of voided runs is a second edit of the scorer.
- Reading R12: the public `result.json` is one long line.
- Reading R13: a batch voided by a leak is the one call that leaked.
- Reading R14: after a void in the scored run, the fix, its test and the new `freeze.json` are committed with part 08.
- Cut d: no resume after a failed model call and no second send.
- Cut f: no single runner; each step is run by hand.
- Cut g: only `result.md` and `result.json` are committed by part 08.
- Not taken up from the earlier reviews: `wall_seconds` on Python 3.10 with a time ending in `Z`; a lone surrogate character in a reply; `load_reply` on a missing file; a field over 131,072 characters; only the count of findings not assessed is printed; the result does not say which control counts are errors; a stopped run does not print the unparsed count of each stage 2 package.
- a stage 2 finding joined to a stage 1 group is shown only by its `group_id` in `answers.csv`; the stage 1 draft does not list it
- a void folder marked `no scored call` is a trial fix round or a review fix before the first scored call, or a scored run voided before any of its calls was collected; the report to the coordinator names that case
- a 'batch' voided by a leak is the one call that leaked, because each call gets one packet
- one `collect` at a time is a rule for the session, not a guard in the code; a rating row lost when two run at once is named by no step and counts as not rated
- the public `result.json` is one long line; `result.md` is the file for people
- a scan that cannot run at the second public write, or an interruption between the two writes, can still leave `result.md` of one run beside `result.json` of another
- the three CSV files in `local/` are masked but not scanned
- a `collect` of a reader call that is interrupted and run again can leave its rating rows twice in `ratings.csv`; no count changes, because the scorer takes one row per item and reader
- The freeze keeps a tree that no commit points to. A repository clean-up can remove it after about two weeks; `verify` then fails with an error instead of passing.
- Model readers stand in for people; the findings are at most about three and a half weeks old; `minutes` is a model's guess; arm A depends on the answering model; one repository only.

## Projection

Measured in the trial (final round), per call:

| Call | Seconds | Input | Cache read | Cache write | Output |
|---|---|---|---|---|---|
| answering (3 calls) | 16 to 128, mean 58 | 10 to 20 | 0.17 to 1.69 million | 43,000 to 248,000 | 2,000 to 21,000 |
| reader-1 (2 calls) | 49 to 111 | 40,000 to 60,000 | 0.30 to 1.04 million | 0 | 1,200 to 3,000 |
| reader-2 (2 calls) | 123 to 235 | 45,000 to 79,000 | 0.34 to 1.17 million | 0 | 7,500 to 15,000 |

The trial had 23 findings and 12 items sent to readers (0.52 items per finding), 10 of them controls, and no check call.

Projection, with at most 5 calls at a time. It rests on 3 packages, so it can be wrong by a wide margin.

| Stage | Answering calls | Items (estimate) | Reader calls | Check calls | Run time (estimate) |
|---|---|---|---|---|---|
| 1 (15 packages, 161 findings) | 15 | 30 to 85 | 6 to 18 | 0 to 10 | 20 to 35 minutes |
| 2 (15 packages, 169 findings) | 15 | 30 to 90 | 6 to 18 | 0 to 10 | 20 to 35 minutes |

Both stages together: about 42 to 86 calls, at most about 100, and about 40 to 70 minutes of helper time plus the hand steps between the batches.
