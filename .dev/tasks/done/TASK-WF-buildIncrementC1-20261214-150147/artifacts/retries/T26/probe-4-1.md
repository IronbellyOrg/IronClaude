2084c3ab240a63d5443c1ad47fe5b662e7b91e4f
# family probe for Task 26 attempt 4 (read-only search of the eleven refs; no ref edited)

## family: broad-claim

defect form: a ref sentence about `next` that is false for one case. Two different things are called `next` in the refs: (1) the `next=<verb|none>` word on the `ITERCLICK resume` line, a bare verb name (iterclick.py:3029, `_STEP_VERB`, so S0 gives `intake`); and (2) the `next` key of the result block, a whole command (iterclick.py:884-887: the `--resume <run id>` command for a resumable stop, else the `--plan-run` start command; iterclick.py:927: for the iteration-key stop it is prose, `<command> with the line "<ruling>"`). The defects are (a) return-contract.md:20 says to run the verb `next` names with `--run <run folder>`, but `next=intake` takes `--plan-run` and has no `--run` (intake.md:3 says so), and (b) return-contract.md:8 says to send `next` as printed, but for the iteration-key stop `next` is a command plus a line the approver gives in their own words (intake.md:14-20), so it is not sendable as printed.

search command: grep -rnE '\bnext\b|--run\b|as printed|\bnames\b' src/superclaude/skills/sc-iteration-clickup-protocol/refs   (run from the worktree root; the output below has the folder prefix cut off each line for width; `--run\b` also matches `--run-id`)

before-output: (run now, 32 lines)
```
rollover.md:15:1. A `handled` ruling names it: `handled-elsewhere`, with its how.
rollover.md:34:| any story `unclear` or `unknown`, or a `keep` ruling | `leave` | the review names the story and what would settle it |
rollover.md:37:| a task a mapping lists as made twice and not yet closed | `close-duplicate` | a comment that names the task that tracks the work, then the closed status |
rollover.md:43:`changes.json` lists the changes in the order a later version would work them: updates to items of this iteration, old tasks, tasks made twice, then parents. A comment that names a new task's link depends on that task's create row. Nothing in this version sends them: `changes.json` rows are a report.
preview.md:3:Read when `preview` is next. `preview --run <run folder>` makes no request to ClickUp or GitHub. Never Read the run's `preview.md`, `rollover.md` or `handmade.md`: the person reads them, and the session only relays their paths. Build each path from the run folder.
preview.md:5:It reads `desired.json`, `rollover.json`, `handmade.json`, the read snapshot `desired.json` names and a `texts.md` whose first line is `Status: complete`. A missing or unreadable input, or a `texts.md` that is not complete, is `E-CLK-STATE-INVALID`, and no file below is written.
preview.md:32:A `texts --check` run now would read the files of S4 as foreign changes, so a stale S3 restarts at `texts --prepare` (`refs/texts.md`), and `resume` sends it there. The next verb is `finish`.
texts.md:3:Read when `texts` is next. One guarded worker writes two fields for each item into one stub file; scripts do the rest. Neither `texts` verb makes a ClickUp request, and neither starts the worker: the session does. Never Read the run's `texts.md` or the prompt file.
texts.md:9:`texts --run <run folder> --prepare` needs `desired.json`. Among its files:
texts.md:20:Start one worker with `Task` or `Agent`, using exactly the `agent=` name. The spawn prompt only names the file to Read first: `<run folder>/prompts/clickup-text.md` (`prompts/clickup-text-r2.md` for the replacement job). Wait for it to return, then run the check.
texts.md:24:`texts --run <run folder> --check`. It runs the planning driver's end check (`worker --step S3 --end-check --caller-run <run folder>`) and compares the run folder (outside `guard/` and the verbs' own bookkeeping files) and the iteration's records with what `--prepare` saw. A change is `E-CLK-WORKER-STALLED` with cause `foreign-change`, and the files are named in `record.md`. Cause `install-changed` blocks the run: every later verb of that run refuses it, so start a new run. Then each block is judged by six rules: `stub-changed`, `form`, `jargon`, `links`, `counts` and `names`.
texts.md:28:- Failure of the replacement job: `E-CLK-TEXT-CHECK` naming the item and the rule, or `E-CLK-WORKER-STALLED` with the cause. Both continue with the block's `next`.
texts.md:32:`texts --run <run folder> --prepare --retry` writes `prompts/clickup-text-r2.md` (it lists each failing block and its rule), puts the fill markers back in the failing blocks (in every block after `guard-not-run`), and runs the driver for worker id `clickup-text-2`. Start one replacement worker as in step 2, then run `texts --check` once more.
read.md:3:Read when `read` is next. `read --run <run folder>`. It writes `live/github-<n>.json` and `live/clickup-<n>.json`.
read.md:7:The target list, then every list that a mapping under the state root names (for an iteration whose mapping is not rebuilt yet, the lists of its journal events). It comes from the records and is not typed.
read.md:30:`live/github-<n>.json` and then `live/clickup-<n>.json` are written whole, `<n>` being the next free number. An earlier generation stays. `derive` reads the highest generation that has both files, so a half-written one is passed over. When S0 has finished, `resume --refresh` marks S1 and the later steps unfinished, so `read` runs again and writes a new generation.
read.md:35:- `E-CLK-RATE-LIMITED`: ClickUp answered 429 and the helper's wait and one retry did not get past it. The line carries `retry_after`. Continue with the block's `next`.
read.md:36:- `E-CLK-READ`: another failed ClickUp read (a network failure, an HTTP error or an answer that is not JSON). Continue with the block's `next`.
derive.md:3:Read when `derive` is next. `derive --run <run folder>`. It needs a complete read generation (`refs/read.md`), else `E-CLK-STATE-INVALID`.
derive.md:29:- In a run that continues with `--resume` it is a wait: `derive` stops with `ITERCLICK derive wait code=E-CLK-AMBIGUOUS items=<n>` and the block's `escalations` name the tasks that carry one recovery line. Those sentences say to answer with `adopt`. This version cannot record that answer. The person settles the tasks in ClickUp by hand, and the session sends the block's `next`. Say that, and do not send an `adopt` line.
intake.md:3:Read when the person starts a run. `intake` takes the start flags and never `--run`. A usage error prints usage and writes nothing.
intake.md:25:The `ok` line prints `run=` and `key=` and no path. Build the folder by the router's rule: `<state root>/<key>/runs/<run id>`. When `resume` prints `next=intake`, S0 did not finish in that run: start again with `--plan-run`.
intake.md:33:3. The agent file `text_worker` names exists (project `.claude/agents/` first, then `~/.claude/agents/`) and so does the planning driver `planning_scripts` names (`~/.claude/skills/` first, then the project `.claude/skills/`): else `E-CLK-NEEDS-PLAN-SKILL`.
intake.md:36:6. The run folder and its first files are made: `state.json`, the `record.md` stub, `run.lock`, `config.lock.json` (the verbs with `--run` read this copy of the team file) and `facts.json`.
intake.md:41:11. The previous iteration is resolved: the `--previous` folder, else the index entry with the latest end date before this start; `--previous none` records none. A named folder no record names, or a previous iteration with no `mapping.json` or no handoff folder on record, is `E-CLK-PREVIOUS-MISSING`. With no flag and no earlier entry the line says `previous=not-named` and part 4 of the preview holds the sentence that gives both commands to start again.
import.md:5:`import --run <run folder>` repeats the step. It reads the run's own team file copy (`config.lock.json`), so an entry added to the team file after the start is imported by a new `--plan-run` start, not by this verb. It prints `ITERCLICK import ok imported=<n> skipped=<n> unmatched=0`.
import.md:17:- Items are joined by ClickUp id and issue set, never by name. A person is matched from the receipt's assignee names through the planning names and the team file's `aliases`, then checked against the live assignee ids.
return-contract.md:8:- On a stop or wait, relay the block's `stop`, `escalations` and `next` to the person, and send `next` as printed.
return-contract.md:12:`finish --run <run folder>` ends a run. It takes one fresh listing of the search scope (a listing that stops at the page cap is a note in `result.md`, not a stop), writes `receipt.json`, sets the first line of `record.md` (`Status: complete` for the outcome `complete`, else `Status: incomplete`) and runs the planning driver's cleanup form once.
return-contract.md:20:`resume --run-id <run id>` finds the run under the state root (the team file must be the run's own, else `E-CLK-CONFIG-INVALID`; no run is `E-CLK-RUN-NOT-FOUND`), takes `run.lock` (a held lock is `E-CLK-RUN-LOCKED`; `--take-over` with the person's quoted words moves it) and refuses a changed planning plan with `E-CLK-PLAN-NOT-READY` (start a new `--plan-run`). It marks the first unfinished or stale step and the later recorded ones unfinished, and makes no request: `ITERCLICK resume ok run=<id> next=<verb|none> stale=<steps|none> refresh=<true|false>`, plus `mode=prepare` when `next=texts`. Run the verb `next` names with `--run <run folder>` (with `--prepare` for `next=texts`), then the later verbs in table order, ending with `finish`.
return-contract.md:22:`status --run-id <run id>` reads live ClickUp again, writes one new `status/<stamp>.md` and prints the block. It makes no GitHub call and records no step.
return-contract.md:28:`run`; `step` (the last step recorded as ended, or null); `outcome`; `preview` (absolute path of `preview.md`, or null); `codes` (`push`, `rollover`, `handmade`: 12 hex characters or null); `counts` (nine counts: `create`, `unchanged`, `update`, `close`, `comment`, `reassign`, `leave`, `handmade`, `unknown`; `reassign` and `leave` stay 0 in this version); `waits`; `escalations` (plain sentences for the person); `stop` (a code or null); `next`.
```

coupled sites: (every other line of the eleven refs that states or depends on how to use `next`, on `--run` for a verb, or on one verb being run after another; the two defect lines return-contract.md:8 and return-contract.md:20 are excluded; read in full: apply, approve, derive, handmade, import, intake, preview, read, return-contract, rollover, texts)
1. return-contract.md:12: `finish --run <run folder>` ends a run (the last verb that `resume` tells the session to run).
2. return-contract.md:22: `status --run-id <run id>` takes `--run-id`, not `--run`, and prints the block (its `next` is the resume command, iterclick.py:3199).
3. return-contract.md:28: lists `next` as the last key of the block, with no word on its form (command, or prose for the iteration-key stop).
4. return-contract.md:34: `report_path` is "null for the iteration-key stop" (that stop has no run folder, so `--run` cannot apply to it).
5. return-contract.md:42: table row `stopped` / `E-CLK-ITERATION-KEY` / `partial` (the same special stop as defect (b)).
6. derive.md:3: "Read when `derive` is next. `derive --run <run folder>`" (a verb with `--run`, entered through `next`).
7. derive.md:29: "the session sends the block's `next`" for the `E-CLK-AMBIGUOUS` wait in a `--resume` run (the same "send next" wording as defect (b)).
8. read.md:3: "Read when `read` is next. `read --run <run folder>`".
9. read.md:12: after `E-CLK-PAGE-CAP` "start a new `--plan-run`: a resume needs the team file the run started with" (a stop whose follow-up is a start, not `next`).
10. read.md:30: "`resume --refresh` marks S1 and the later steps unfinished, so `read` runs again" (a verb run after another through `resume`).
11. read.md:35: `E-CLK-RATE-LIMITED` "Continue with the block's `next`".
12. read.md:36: `E-CLK-READ` "Continue with the block's `next`".
13. import.md:3: "`intake` runs this step itself (its step 10), so in a normal start the session never calls it" (a verb run inside another).
14. import.md:5: `import --run <run folder>` repeats the step; a changed team file needs "a new `--plan-run` start, not this verb".
15. import.md:25: an earlier iteration's key "can meet the wait `E-CLK-ITERATION-KEY`" (the same special stop as defect (b)).
16. intake.md:3: "`intake` takes the start flags and never `--run`" (the true statement that defect (a) contradicts).
17. intake.md:14: for `E-CLK-ITERATION-KEY` "the approver answers with the ruling line ... Run the same start command again with that line and the person's words" (the true form that defect (b) contradicts).
18. intake.md:25: "When `resume` prints `next=intake`, S0 did not finish in that run: start again with `--plan-run`" (the true form that defect (a) contradicts).
19. intake.md:35: a key or dates of another iteration are the wait `E-CLK-ITERATION-KEY` "and no run folder is made" (so no `--run` exists for that stop).
20. intake.md:36: `config.lock.json` is "the verbs with `--run` read this copy of the team file" (which verbs take `--run`).
21. approve.md:8: "The iteration-key ruling is answered by running `intake` again" (what to run after the iteration-key stop).
22. apply.md:7: "After `preview` a run goes to `finish`" (one verb after another).
23. preview.md:3: "Read when `preview` is next. `preview --run <run folder>`".
24. preview.md:32: "`resume` sends it there. The next verb is `finish`" (resume-driven order, and a stale S3 restarts at `texts --prepare`).
25. texts.md:3: "Read when `texts` is next" (a verb entered through `next`).
26. texts.md:9: `texts --run <run folder> --prepare` (the `--prepare` form that return-contract.md:20 names for `next=texts`).
27. texts.md:20: "Wait for it to return, then run the check" (a verb run after the worker).
28. texts.md:24: `texts --run <run folder> --check`; cause `install-changed` blocks the run so "start a new run" (a stop whose `next` is the start command, iterclick.py:826-834).
29. texts.md:28: `E-CLK-TEXT-CHECK` or `E-CLK-WORKER-STALLED` "Both continue with the block's `next`".
30. texts.md:32: `texts --run <run folder> --prepare --retry`, "then run `texts --check` once more" (order of two verb forms).
31. texts.md:34: "A run that is resumed at S3 starts again at `texts --prepare`, not at `--check`" (which form `resume` leads to).
32. handmade.md:3: "Read at S2 when `derive` has run" (a ref read after a verb; names no flag).
33. rollover.md:3: "Read at S2 when `derive` has run, and again at S4" (the same order words as handmade.md:3; names no flag).

coupled sites count: 33
