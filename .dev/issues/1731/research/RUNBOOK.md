# Run steps of the issue 1731 study

## In plain words

Background: these commands try five ways (letters B to F) of asking Jev about duplicate issues, and compare them with the present way (letter A), whose results are already saved.
What each answer does: No answer needed. The coordinator runs the paid commands below; nobody else does.
Risks: each `send` without `--dry-run` spends Jev tokens. A stopped send can pay again for the unsaved check when it is run again.

## Before the first command

- Run from the root of the checkout of issue 1731 (`/home/coder/workspaces/worktrees/IronClaude/issue-1731`).
- Set the two environment variables `JEV_API_URL` and `JEV_API_KEY`. Never print or write their values.
- The study's data folder, used by every command:
  `DATA=/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/issues/1104/research/data`
- The inputs are frozen in `freeze.json` next to this file. A `send` or `score` refuses when a frozen file has changed.

Sizes below are dry-run estimates (request bytes divided by 3.5), not reported usage. A *check* is one new issue against one issue list; there are 31.

## Task 5: one check first, then the sample step

1. One check, all five forms (12 requests, about 214,000 tokens):

   ```bash
   uv run python -I .dev/issues/1731/research/jevrun.py send --step sample --forms BCDEF --first 1 --data "$DATA"
   uv run python -I .dev/issues/1731/research/jevrun.py score --data "$DATA"
   ```

   This can change which forms are worth sampling, and whether one or two forms can fit on the full list inside 40 million tokens. In the output, `sample <letter>: ... tokens=` is the measured figure and `projected <letter>:` is the projection for the whole sample step and the full list. Leave out of step 2 any form whose projected sample passes 5,000,000.

2. The other 30 checks (at most 396 requests, about 6.7 million tokens in all; the largest form, D, about 1.8 million):

   ```bash
   uv run python -I .dev/issues/1731/research/jevrun.py send --step sample --forms BCDEF --data "$DATA"
   uv run python -I .dev/issues/1731/research/jevrun.py score --data "$DATA"
   ```

   `advance=[...]` names the one or two forms that go to the full list. An empty list with `winner=A` means the present form stays and nothing more is sent. Read `advance=` from this run: a `score` after a full-list send counts that send as spent and can print a shorter list.

## Task 6: the full list

Send only the letters that `advance=` named (at most two; per form about 9.5 to 15.2 million tokens, about 525 requests, D twice as many):

```bash
uv run python -I .dev/issues/1731/research/jevrun.py send --step full --forms <letters> --data "$DATA"
uv run python -I .dev/issues/1731/research/jevrun.py score --data "$DATA"
```

This decides which form, if any, replaces the present one: `winner=` in the output.

Add `--dry-run` to any `send` to see its size; a dry run sends nothing.

## On a stop

- A line starting `STOP:` ends the run. Report it as written. Do not run the command again unless a person decides to.
- Exit code 2: nothing was sent. Exit code 1: the run stopped part way; the checks already saved are kept.
- A rerun sends every check that is not saved, and sends an unsaved check again from its first request.
- Limits: 5 million tokens per form in the sample step, 40 million in all. The runner refuses a send, or stops before a wave of 8 requests, that would pass one.
- The runner also refuses a whole send when a new issue's text looks like it holds a secret. None of the 31 does today.
- A fault in the runner: report it. Only the coordinator may order `freeze --again --data "$DATA"`, which keeps the old freeze file under a numbered name and the spent total; checks saved before it are sent again.

## If form E wins

Form E reads code fences with the `markdown-it-py` package. The trial script of issue 1728 uses the standard library only and cannot copy that rule, so say so in the result.
