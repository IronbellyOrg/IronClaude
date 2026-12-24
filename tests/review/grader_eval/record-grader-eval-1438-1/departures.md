# Study grader-eval-1438-1: why it stopped

## Stopped on 2026-12-23 at 17:57 UTC, during stage h2

The owner said in chat on 2026-12-23: "remove glm 5.4 from all testing." (relayed by the coordinator COORD-IronClaude). The coordinator stopped the h2 stage. Taking `glm-5.4` out changes the arms, so the study cannot continue under its freeze: a new study id (`grader-eval-1438-2`) and a new freeze replace it, and gold and h1 run again. No row of this study counts in the new one.

## State when stopped

- Frozen root: `d24cf790a103ab46ea73fc31db49bef7dab27bae66a6383c006ebcf15565202a` (`../freeze.json`); `grader-eval verify` passed on it just before the files below changed.
- `../results.jsonl`: 120 rows (30 gold, 90 h1). Stage h2 wrote no row.
- h2 had run `glm-5.4` calls only: 33 finished calls, 32 with a reply that passed the check and 1 rejected (batch B1, repeat 4: "not a JSON line"); 43 attempt records, 10 of them at the 600 s limit, 355 s on average. Over the first 40 attempts (to 17:41): 338 s on average, 8 at the limit.
- The call files are under `.dev/evals/grader-eval-1438/grader-eval-1438-1/`, which is not committed.

## The record

`../freeze.json` and `../results.jsonl` are left as they were. The frozen files that changed afterwards are copied here as they were frozen:

| Copy | File it was |
|---|---|
| `arms.json` | `tests/review/grader_eval/arms.json` |
| `analysis-plan.md` | `tests/review/grader_eval/analysis-plan.md` |
| `arms.py.txt` | `src/superclaude/cli/review/grader_eval/arms.py` |
| `freeze.py.txt` | `src/superclaude/cli/review/grader_eval/freeze.py` |
