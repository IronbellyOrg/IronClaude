# Allowed-files eval: notes on the paid runs (Tasks 8 to 10)

`results.md` is written by the frozen script and is not edited. These notes add what the table does not show.

## Who ran the calls

The coordinator ran every paid call; this worker ran none. Gold: 7 calls on 2026-12-23 (proxy log lines from 00:51:38 to 01:07:12 UTC), all `served`, `check` ok. Candidates, first attempt: 56 calls (proxy log lines from 01:08:43 to 06:29:47 UTC). Retries, `claude-gw-glm-5.4` only: round 1, 5 calls (proxy log lines from 06:41:49 to 09:04:04 UTC); round 2, 4 calls (09:04:24 to 10:51:32 UTC). Output of the runs: `.dev/issues/1616/gold-run-output.txt`, `candidate-run-output.txt`, `glm-retry-1.txt` and `glm-retry-2.txt` (not committed); the records are `calls.jsonl`, `proxy-logs/` and `replies/`.

## How many models have a full result

Seven of the eight candidate models have every one of the 7 cases valid. The owner asked for at least six models compared against the Opus gold list, and the frozen rule (`rule.json`, `min_models` 6) is met.

## Independent log check

Every `served` candidate row's own isolated log holds answers of the expected native model only; no log holds an answer of another model; every gold log holds `claude-opus-5-5` answers only.

## glm-5.4 is reported as unserved

The plan allows two retry rounds for a pair that is not `served`; both were run, and no further glm-5.4 call is made. It ends with 4 served cases of 7 and 3 `unserved`:

- Served: 1301 (`ok`, attempt 1); 1276 (`refused:bad-row:15`, attempt 1); 1270 (`refused:duplicate-path`, attempt 2); 1319 (`refused:missing-path`, attempt 3). A refused reply is an accuracy result and is not retried.
- Unserved after three attempts: 1454, 1452 and 1436. Both retries of each hit the 1800 second limit of one call, as did the first attempts of 1454 and 1436. The first attempt of 1452 ended after 0.003 seconds with no request reaching its proxy (no proxy log was written; the cause is not known, because a scored call saves no error output).

The `results.md` figures for glm-5.4 cover only the served cases, so they are not comparable with the other rows.

They are also too high. The scoring gave points to the refused answer on case 1319: a refused answer is read again without the path check, so this one, which names a file that does not exist, was scored as a usable list. With every refused answer counted as zero, glm-5.4's recall is 0.28 (30 of 106 gold files), not 0.62, and its copy and byte-copy-pin recall is 0.05 (1 of 21), not 0.90. No other model had a refused answer, and no row of `calls.jsonl` came from a shared log.

## What the choice rests on

Two models meet both recall floors: qwen4-max (0.89, copy and byte-copy-pin 1.00, 3.31 USD) and gpt-6.1-sol (0.85, 1.00, 5.63 USD). The rule takes the cheaper one: `claude-gw-qwen4-max`. Speed counts only for a cost tie, so it did not count here.

qwen4-max is slow: median 545 seconds per case (about 9 minutes), against 200 for gpt-6.1-sol and 49 to 71 for the fastest models. The claim waits for the finder, so this is added claim time whenever it exceeds the other claim work. The rule was frozen before the run and is not changed here; changing the model is an owner decision.

## Which code these results belong to

The results belong to the merge commit of pull request 1693: `refs/allowed-files.md`, `scripts/issue_allowed_files.py` and `scripts/eval_allowed_files.py` of the issue skill are, at that commit, the bytes `manifest.json` hashes. A later change of these files needs a new lock (a new freeze) and a rerun of every scored call. Four faults found in review of these scripts are tracked in issue 1694 and are left in place for that reason.

## Limits of the comparison

The gold list is what Opus produced; nobody re-derived it, so "missed" and "wrongly added" mean differences from Opus, not proven errors. Seven issues, one scored reply per model and case. Cost is computed by the script from token counts and `prices.json`; a call that hit the time limit records no tokens, so what it cost is not in any total. The known limit in `results.md` (headless main session in the eval, agent-file subagent in production) applies.
