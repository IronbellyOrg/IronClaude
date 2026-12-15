# S3: the item text

Read when `texts` is next. One guarded worker writes two fields for each item into one stub file; scripts do the rest. Neither `texts` verb makes a ClickUp request, and neither starts the worker: the session does. Never Read the run's `texts.md` or the prompt file.

UNVERIFIED: the real worker verb of the planning skill takes a wave number and works only inside a planning run (module docstring of `lib/texts.py`), so it does not take the arguments below. They are this skill's request to the planning side, and the call is tested only against a stand-in driver that records its arguments. The check against the real planning driver has not been made, so a real run can stop here with `E-CLK-WORKER-STALLED`.

## 1. texts --prepare

`texts --run <run folder> --prepare` needs `desired.json`. Among its files:

- `prompts/clickup-text.md`: the worker's prompt, filled from the prompt template. It holds the stub path, the input files, the rules (from `data/jargon.json`) and every issue title inside a marked data block. A filled prompt with an `@@` left stops with cause `prompt-marker` and starts no worker.
- `texts.md` (the stub): first line `Status: incomplete`, then one block per item with the item key, a comment line with its name and two fill markers. `texts-stub.md` is its byte copy.

It then runs the planning skill's driver, found through the team file's `planning_scripts` (`~/.claude/skills/` first, then the project `.claude/skills/`), as a child process: `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeated) --root <dir> --caller-run <run folder> --caller-base <skill base> --caller-config <team file copy>`. The inputs are `desired.json` and the planning run's `handoff/features/<feature id>.md` files that exist. The driver must print one line, `ok` or a short cause word. A cause word, any other answer, a missing or failing driver or a timeout stops with `E-CLK-WORKER-STALLED` and a `cause=`.

On success: `ITERCLICK texts ok agent=<name>`. The step has not ended.

## 2. Start the worker

Start one worker with `Task` or `Agent`, using exactly the `agent=` name. The spawn prompt only names the file to Read first: `<run folder>/prompts/clickup-text.md` (`prompts/clickup-text-r2.md` for the replacement job). Wait for it to return, then run the check.

## 3. texts --check

`texts --run <run folder> --check`. It runs the planning driver's end check (`worker --step S3 --end-check --caller-run <run folder>`) and compares the run folder (outside `guard/` and the verbs' own bookkeeping files) and the iteration's records with what `--prepare` saw. A change is `E-CLK-WORKER-STALLED` with cause `foreign-change`, and the files are named in `record.md`. Cause `install-changed` blocks the run: every later verb of that run refuses it, so start a new run. An end check that fails for any other cause than `guard-not-run` (for example `driver-missing`, `driver-failed`, `driver-timeout` or `bad-answer`) stops this first `--check` at once with `E-CLK-WORKER-STALLED` and that cause; only a failed text check, `no-output` and `guard-not-run` are given back once. Then each block is judged by six rules: `stub-changed`, `form`, `jargon`, `links`, `counts` and `names`.

- Pass: `ITERCLICK texts ok result=pass items=<n>`. The first line of `texts.md` becomes `Status: complete` and S3 ends.
- First failure: `ITERCLICK texts ok result=retry failing=<n>` (with `cause=no-output` or `cause=guard-not-run` when that was the reason). Go to step 4.
- Failure of the replacement job: `E-CLK-TEXT-CHECK` naming the rule (and the item, when the failure belongs to one), or `E-CLK-WORKER-STALLED` with the cause. Both relay the block's `next` to the person.

## 4. One replacement

`texts --run <run folder> --prepare --retry` writes `prompts/clickup-text-r2.md` (it lists each failing block and its rule), puts the fill markers back in the failing blocks (in every block after `guard-not-run`), and runs the driver for worker id `clickup-text-2`. Start one replacement worker as in step 2, then run `texts --check` once more.

A run that is resumed at S3 starts again at `texts --prepare`, not at `--check`. The same holds after `preview`: its files (`preview.md`, `preview.json`, `changes.json`, `rollover.md`, `handmade.md`) are new in the run folder, so `texts --check` would read them as foreign changes. A stale S3 restarts at `texts --prepare` (`refs/preview.md`).
