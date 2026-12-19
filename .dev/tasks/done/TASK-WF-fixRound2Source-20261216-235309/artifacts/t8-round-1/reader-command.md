# Reader report: src/superclaude/commands/iteration-plan.md
Status: complete
## Findings
none
## Checked
I read the whole command file (99 lines) and compared each rule-bearing sentence with the code and data below. Paths are under `src/superclaude/skills/sc-iteration-plan-protocol/`.

- Options table and Usage:
  - `--config` default: `scripts/lib/config.py:20` (`DEFAULT_CONFIG_PATH`), and `scripts/iterplan.py` `_intake` (the path is the flag, else the one recorded in the run, else the install default).
  - `--iteration` default: `scripts/lib/intake.py` `pick_iteration` (`start > today`, exact title match, list sorted by start, `E-ITER-NO-ITERATION`).
  - `--resume`, `--status` and the first driver call: `SKILL.md` Inputs table, `scripts/iterplan.py` `_status` (`needs_run=False`, so no run lock without `--final`), and `state.hold` and `state.refuse_if_stopped` (a stopped run is refused; a closed run has no lock).
  - `--take-over`: `iterplan.py` `_worker` and the `lock_skip` flag, `state.take_over`, and `workers.abandon_started` (abandons every worker in state `started` and restores its stub from the backup).
  - `--amend-config`: `iterplan.py` `_intake_args` and `_intake`, `intake.config_diff` (refuses keys in `vocabulary.json` `config_amend_refused` and any repository change other than the watched switch), `intake.amend`, and `workers.start_wave` and `workers.end_check`, which call `state.check_install`; that call sets `stopped` and refuses every later verb.
  - `--refresh`: only `pull --refresh` exists, and it exits 2 with "not built in this version" (`iterplan.py` `_pull`).
- Outputs, Boundaries and STOP rules:
  - Result block and no-block cases: `scripts/lib/closeout.py` `NO_BLOCK`, `WAIT_CODES` and `prints_block`; `iterplan.py` `emit` and `_status`; `data/error-codes.json` entries for E-ITER-NOT-A-PERSON-SESSION (exit null, the command file stops the session), E-ITER-RUN-NOT-FOUND and E-ITER-USAGE.
  - The wait line: `closeout.wait_line` and `Result.wait`.
  - "Write over a value already set" exceptions: `scripts/lib/writeplan.py` (`move_rows` for the Iteration, the `assignee-remove` rows, and `writable=("", "Backlog")` for Status only).
  - `apply --approved` and `ready-check`: `iterplan.py` `_apply` and `_ready_check`.
  - Link application and the ClickUp line write nothing outside the run: `links.py` docstring and `_apply_links`, and `closeout.CLICKUP_LINE`.
  - "Orca, git write, pull request" refusal: the `gh` wrapper entry in `error-codes.json` (E-ITER-REPO-REFUSED, any argument that holds `orca`).
  - Lock sharing: `iterplan.session_id` (default `session`) and `state.hold`.
  - `publish_skill` and `clickup_skill` config fields: `config.py:23-24` and `:536-537`.
- Description and Related Commands:
  - Cards per open in-scope issue, themes and features, selection, assignment, the plan review, and the brief: `cards.py`, `themes.py`, `selection.py` and `brief.py` docstrings.
  - Closeout not-done note read as carry-over: `snapshot.py` `closeout_note` and `carryover_rows`.
  - `/sc:coordinator`, `/sc:issue` and `/sc:closeout` all exist under `src/superclaude/commands/`, and their front matter matches the one-line differences given.
- Files and refs named: `SKILL.md` exists at the stated installed path. The only refs the command mentions are the skill itself and "each ref" in general.

I found no sentence that disagrees with the code or data. Three statements rest on the command file alone, with no driver code to check them: the "usage block" that the command prints, the flag-combination STOP rules, and the stop on a worker start. `error-codes.json` says so for the worker start. Other command files use the same "usage block" wording. I did not treat these as findings.

## Counts
blocking=0 medium=0 note=0
