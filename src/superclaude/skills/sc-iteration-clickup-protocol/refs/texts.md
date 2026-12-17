# S3: the item text

Read when `texts` is next. One guarded worker writes two fields for each item into one stub file; the driver does the rest. Neither `texts` verb makes a ClickUp request, and neither starts the worker: the session does. Never Read the run's `texts.md` or the prompt file.

The request that `texts --prepare` makes to the planning skill's worker verb is tested only against a stand-in driver. The planning skill's own worker verb takes other flags today, so setup stops at the start with `E-CLK-NEEDS-PLAN-SKILL` (`missing=worker-form`) until the planning skill takes this request form.

## 1. texts --prepare

`texts --run <run folder> --prepare` writes the worker's prompt, `<run folder>/prompts/clickup-text.md`, and the stub, then asks the planning skill's driver to guard the step. On success it prints `ITERCLICK texts ok agent=<name>`. The step has not ended.

## 2. Start the worker

Start one worker with `Task` or `Agent`, using exactly the `agent=` name. The spawn prompt only names the file to Read first: `<run folder>/prompts/clickup-text.md` (`prompts/clickup-text-r2.md` for the replacement job). Wait for it to return, then run the check.

## 3. texts --check

`texts --run <run folder> --check` checks that the worker changed nothing but its stub and judges each block of text.

- Pass: `ITERCLICK texts ok result=pass items=<n>`. S3 ends.
- First failure: `ITERCLICK texts ok result=retry failing=<n>` (the line may also end `cause=no-output` or `cause=guard-not-run`). Go to step 4.
- Any other failure of the first job: the block's `stop` is `E-CLK-WORKER-STALLED`. A failure of the replacement job: `E-CLK-TEXT-CHECK`, or `E-CLK-WORKER-STALLED`. Relay the block's `next` to the person.

## 4. One replacement

`texts --run <run folder> --prepare --retry` writes `prompts/clickup-text-r2.md`, which lists each failing block. Start one replacement worker as in step 2, then run `texts --check` once more.

A run that is resumed at S3 starts again at `texts --prepare`, not at `--check`.
