# caller_eval: measure `/sc:spec-panel` and `/sc:reflect`

Fixed documents with known defects are reviewed by each command, one headless run at a time, and a blind judge
compares each report with the answer key. It gives quality, cost, speed and reliability per case and command.
`superclaude review replay` (`replay.py`) is separate: it recounts recorded runs and calls no model.

## Folders (under `.dev/eval-workspaces/review-callers/`)

| Folder or file | Holds |
|---|---|
| `authored/<id>/` | hand-made cases: `input/`, `case.json`, `key.json` |
| `cases/<id>/` | built case: `input/` and `case.json` (arguments, base commit, masked paths, answer sources) |
| `keys/<id>.json` | answer keys; no run may read them |
| `cases.json`, `freeze.json` | sha256 of everything built; what a scored study is fixed to |
| `runs/` | copied run records and saved judge replies, the data a figure is rebuilt from |

## Commands, in order

```
superclaude review caller-eval cases  --dev .dev --out <dir>
superclaude review caller-eval freeze --dir <dir>            # --check writes nothing
superclaude review caller-eval run    --dir <dir> --caller <c> --case <id> --rep <n> --out <dir>/runs
superclaude review caller-eval score  --dir <dir> --runs <dir>/runs --judge-model <id> --second-judge-model <id> --out <dir>/runs
```

`run` and `score` call models. The case `CL-2` needs a live check before the freeze: two graders find no
blocking defect in it.

## Rebuild a reported figure

```
superclaude review caller-eval score --dir <dir> --runs <dir>/runs --judge-model <id> --second-judge-model <id> \
  --out <new dir> --replies <dir>/runs/judge-replies
```

It reads the copied runs and the saved replies and calls no model.

The model reflect uses for its debate varies between runs (Opus in the first trial, Sonnet in the second, which
moved one run's cost from 12.70 to 5.57 USD), so cost needs the repeats. The second run was invalid: its merge was
not adversarial.

## Known limits

- `--out`, `--dir`, `--runs`, `--replies` and everything inside them must be changeable by you (or root) only,
  and so must `--dev` and every level above each of them. A sticky folder like `/tmp` may be above them, not
  be one of them. Access lists are not read, and your primary group counts as you.
- A request without an agent id counts as the main session's: a background helper call on another model
  would mark the run invalid. None appeared in the trial runs.
- At most three runs at once: each needs its own proxy slot. A fourth waits a minute and then stops.
- A run that skips a required step is invalid, and that is a result of the command, not a harness fault. In the
  fifth trial `reflect` on `post-large-diff-mixed` skipped its required debate "because of token cost".
- `spec-panel` on `SD-1` reached the highest score in both repeats, so this case cannot show an improvement.
  SPEC-44 has to show it.
