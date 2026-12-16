sha256 of the file the reader was given: 6d6aa8164a26ca93b01267bacd38163b996ff889e7a057fefeae4eb42270e1a7 (SKILL.md); d43190ef026a37a292321580e926424779d9943f3e286924472f9124af4b9875 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-6.md

I found no A-type disagreement (text states something the code contradicts) and one small O-type omission. The notes are wording only.

## Disagreements (A and O)

**O-1. The status report is written on every `status` call with a run except one exception, but a second case also writes none.**
- Text (file table, `templates/build/status.md` row): "the status report (every `status` call with a run, at any wave, except a `--stop` call for a code that prints no block)".
- Code: `status --final` that another session's lock refuses writes no report. `_status` calls `closeout.check_lock` at `iterplan.py:2527` before `_write_status` at `iterplan.py:2537`. `check_lock` raises `E-ITER-RUN-LOCKED` (exit 4) at `closeout.py:463-475`.
- What is wrong: the exception reads as the full list, and it leaves this refused-`--final` case out. This is COMPLETE-CLAIMING, but its effect is small.

## Notes (N)

- **N-1.** The Rules line says "Run every step as ... `<verb> --run <run dir> --session <id>`". `intake` for a new run has no `--run` (`iterplan.py:643`, `needs_run=False`). `status --stop <code>` without a run is also legal (`iterplan.py:2513-2524`). The Inputs table shows `intake` with no `--run`, so the table and the Rules line disagree in wording only.
- **N-2.** The sentence above the error table says "none" means "the command stops and prints no result block". In `error-codes.json:8` "none" is a null exit, and only `E-ITER-NOT-A-PERSON-SESSION` has it. `E-ITER-USAGE` also prints no block but has exit 2 (`closeout.py:42`, `iterplan.py:405`). "None" does not mean "no block" in general.
- **N-3.** The `<run dir>` term says a `message=` value is double-quoted when it holds "a space, a quote or an equals sign". `fmt_value` (`iterplan.py:208-212`) also quotes an empty value and any whitespace character, such as a tab or newline. This does not change what a reader would do.
- **N-4.** Rules line 44 says exit 1 means "a check failed or a write did not read back". `quiet` also exits 1 for the labels `changing` and `deadline` (`state.py:747-762`, `iterplan.py:523-524`). That is neither a failed check nor a failed write.
- **N-5.** The Will Do bullet for `apply --approved` lists what the verb "also refuses". The list omits two refusals that the same bullet states earlier as requirements: a live read later than the approval (`apply.py:79-84`) and a current write plan (`apply.py:69-72`). It is not presented as complete, so this is wording only.

## What held

- **File table:** it matches the folder in both directions. Excluding `__pycache__`, the 29 files under `scripts/lib` match the table's 6+4+5+5+2+4+3 (`__init__.py` plus the named modules). The 16 refs, 6 data files, 5 class-A templates, 4 prompts, 2 qa-check lists, 6 build templates and `team.example.json` are all present.
  - `data/error-codes.json` holds 38 codes.
  - Class A first lines are `Status: incomplete` in `record.md`, `card-file.md`, `buckets.md`, `links-report.md` and `qa-report.md`. No build template has a `Status:` line.
  - The `@@NAME@@` markers are used in `cards.py:149-152`. The qa-check line format is `Q-<target>-N:` (`qa.py:239`).
  - `apply-journal.tsv` has one writer, `journal.py:24-43`. The wave 11 file names and their writer verbs match `apply.py` and `iterplan.py:2448-2461`.
  - The `status/<stamp>.md` writer and its exceptions match `iterplan.py:2503-2508` and `iterplan.py:2513-2524`.
- **Waves and unbuilt waves:**
  - `vocabulary.json` has `waves` 0 to 13 and `unbuilt_waves` [8, 12].
  - The unbuilt-line text, the "wave 13 then reports partial" rule (`closeout.py:260-261`) and the Gate-label statement all hold. The only G labels in code are G5/G10 (`review.py:324`), G8 (`iterplan.py:1656`) and G12 (`brief.py:207`), and there is no G4.
  - Ends-when cells for waves 0 to 7, 9, 10, 11 and 13 match `state.ends_*` (`state.py:775-924`). Wave 11 matches in detail: newest apply receipt with an approval, a refused attempt has no wave in its receipt, `without` and config-off kinds are excluded, no journal state may be none, `intent`, `failed` or `drift`, `ready-check.md` must be strictly newer than the journal, and the write plan must not be stale.
  - Wave 9: the loop hash is the config slice at wave 10 plus `live/plan-facts.tsv` and `keys.tsv` (`qa.py:89-99`). `deferred` counts as `accepted-at-cap` (`review.py:294-320`).
  - Wave 3: the rules in `themes.py:205-305` match, including the 24-issue limit, evidence, scope, condition, cycle, self-wait, theme rows in this run's cards and edge ends in this run.
- **Inputs table:**
  - The command forms and first driver calls match.
  - `--take-over` moves the lock first, then restubs `started` workers, and an unset `HOME` stops it after the lock move (`iterplan.py:839-847`, `workers.py:599-616`, `workers.py:51-57`).
  - The default run root and pointer folder match (`config.py:21`, `workers.py:60-68`).
  - The five verbs with no handler are exactly `ALL_VERBS` minus the registered ones. Their not-built output has only `message=`. The not-built forms of built verbs (`pull --refresh`, `pairs --new`, `--target handoffs` or `refresh`) print `run=` and `dir=`.
  - `<run-id>` and the `run=` count on the `apply --approved` line match `iterplan.py:2394-2401`.
- **Rules:**
  - The exit codes 0 to 5 match the `RECEIPT_STATUS` and `Result` usage, and only two codes in the JSON have exit 5, `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP`.
  - **Replacement worker rules (`workers.py`):**
    - `worker --end-check` and starting a worker on a replaced stub both give `E-ITER-WORKER-STALLED` (`workers.py:371-374`, `589-596`).
    - `check qa` gives it when two worker ids have ever held the stub, in any state (`iterplan.py:2055-2060`, `workers.py:636-642`).
    - Neither call marks the run stopped.
  - **Approval refusals:**
    - `ruling approve` requires all four of `--message`, `--at`, `--by` and `--channel`, and its refusals and codes match `iterplan.py:2242-2308` and `brief.py:454-520`. That covers the `Z` rule and the naive-time path.
    - The naive time passes `_approve` and then fails in `apply.check_approved` (`apply.py:74-79`) as an uncaught `TypeError` with no `ITERPLAN` line.
    - The "never write over a set value" rule holds, with its exceptions for `move` and `assignee-remove` and `Backlog` Status writable (`writeplan.py:247-272`, `398-410`, `483-522`).
  - **Writes and stubs:**
    - `Approved` is written only by `set_approved` after the account and role checks (`gh.py:556-567`, `661-775`).
    - The orca, host and placeholder refusals match `gh.py`.
    - The `status --final` flip of `record.md` matches `closeout.py:478-490`.
    - Resume, `status` taking no lock, and `--final` releasing it match `state.py:179-207` and `closeout.py`.
- **Waits:** the four waits match.
  - The role wait prints one explanation line per role, then one `DECISION NEEDED:` line (`intake.py:586-592`, `branches.py:45-54`).
  - The review-cap wait fires on cap reached or last decision ESCALATE (`qa.py:120-140`). The engine sets ESCALATE exactly when the verdict is not PASS and the round number is at least the cap (`ledger.py:119-122`).
  - `brief`, `ruling approve` and `apply --approved` raise the cap wait through `refuse_while_blocking` (`review.py:399-411`).
  - The approval wait is exit 5 from `brief` (`iterplan.py:2194-2204`).
- **Return contract:** the nine keys, their order and the root key match `closeout.py:30-40` and `templates/build/result.md`. The no-block set is the usage code, the not-a-person code and the waits (`closeout.py:42`, `65-73`). `status --stop` handling matches `iterplan.py:2503-2524`.
- **Will Do and Will Not Do:** the list of `apply --approved` refusals matches `check_approved` and `project_of`. The `ready-check` description matches `readycheck.py`: it reads only through `ReadOnly` and does not read the watcher's own settings.
- **Command file:** the sentences that state what the command does (waves built, `--resume` and `--status`, STOP rules, `E-ITER-NOT-A-PERSON-SESSION` raised by the command file only) match `commands/iteration-plan.md:14-16`, `36-40` and `91-93`.

## Not read or not verified

- **Not read:** `.dev/`, `tests/`, design documents and the `refs/` files, as instructed.
- **Test claim:** "A test compares this table with the folder in both directions" could not be checked. The folder holds `__pycache__/*.pyc` files that the table does not name. Whether the test ignores them cannot be seen without reading `tests/`.
- **Not opened:** `tsv-schemas.json`, the agent and guard files, and the prompt and template bodies beyond their first line or placeholder style. Nothing in the region depends on them beyond existence and placeholder style.
- **Skimmed only, not read whole:** `cards.py`, `links.py`, `selection.py`, `assignment.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py`, `keys.py` and `snapshot.py`. I read them only where a sentence named a behaviour they hold (`flip_when_quiet`, `fill_prompt`, `snapshot.pull`, `check_report`). Nothing outside the lines I cite is covered.
- **Not verifiable from code:** the sentence that the `Task` tool starts the `iterplan-worker` agent and nothing else, and the "once built it ends with its own `DECISION NEEDED:` line" sentence for the unbuilt publication wait.

Files read were under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`. The main ones:
- `skills/sc-iteration-plan-protocol/SKILL.md`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/closeout.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/state.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/workers.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/apply.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/qa.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/review.py`
- `skills/sc-iteration-plan-protocol/data/error-codes.json`
- `skills/sc-iteration-plan-protocol/data/vocabulary.json`
- `commands/iteration-plan.md`
- `cli/review/ledger.py`
