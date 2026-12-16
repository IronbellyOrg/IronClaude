# Reader report: src/superclaude/commands/iteration-plan.md
Status: complete
## Findings
none
## Checked
I read the whole command file (100 lines) and compared each sentence the code or data decides against the code. Files read:
- `skills/sc-iteration-plan-protocol/SKILL.md` (whole), `data/error-codes.json` (whole), `data/release-pieces.json` (whole).
- `scripts/iterplan.py`: lines 1-450 (verb registry, exit codes, parser, `main`), 500-920 (intake args and run, `pull --refresh`, `worker` including `--take-over`), 2340-2555 (`apply`, `ready-check`, `status`).
- `scripts/lib/state.py` (`hold`, `take_over`, `open_run`, `refuse_if_stopped`), `workers.py` (`abandon_started`, `start_wave` refusal), `intake.py` (`pick_iteration`, board iterations sorted by start, `config_diff`, `amend`), `config.py` (default team file path, `publish_skill`, `clickup_skill`), `closeout.py` (`NO_BLOCK`, `WAIT_CODES`, `prints_block`, `CLICKUP_LINE`, `check_lock`, `close`), `writeplan.py` (iteration never overwritten except by a `move` row, `assignee-remove` ruling rows, Status writable over empty or `Backlog`), `apply.py` (journal and `decide`), `snapshot.py` (`closeout_note`), `brief.py` (plan code), `gh.py` (refuses any call naming Orca), `themes.py` and `cards.py` (themes with features; cards per open in-scope issue).
- Other commands: `commands/coordinator.md`, `commands/issue.md`, `commands/closeout.md` (all exist; their descriptions match the Related Commands table; the closeout not-done note is read as carry-over by `snapshot.closeout_note` with source `closeout-note`).

Why no other sentence disagrees:
- Options table: `--config` default is the install default team file (`DEFAULT_CONFIG_PATH`); `--iteration` matches by exact title and defaults to the earliest start after today (`pick_iteration`, iterations sorted by start); `--take-over` moves the lock and abandons every `started` worker and restores its stub from the wave backup; `--amend-config` maps to `intake --amend` and refuses keys in `config_amend_refused` and repository changes other than `watched` with `E-ITER-CONFIG-INVALID`; `--refresh` is `pull --refresh`, which exits 2 "not built in this version"; `--status` maps to `status`, which writes `status/<stamp>.md` and prints the block.
- Outputs and STOP rules: `NO_BLOCK` is exactly `E-ITER-NOT-A-PERSON-SESSION` and `E-ITER-USAGE`; waits (exit 5) print no block and end in one `DECISION NEEDED:` line; every other stop, including `E-ITER-RUN-NOT-FOUND`, prints the block. The usage-stop and run-lock claims (`--status` takes no lock, other verbs raise `E-ITER-RUN-LOCKED` without `--take-over`) match `needs_run=False` for `status` and `state.hold`.
- Will / Will Not: GitHub writes occur only in `apply --approved`; the only overwrite exceptions are the `move` ruling Iteration row and `assignee-remove` rulings, and Status `Backlog` is writable (`writable=("", "Backlog")`); `Approved` is written only by `apply --approved`; ClickUp is not called (`CLICKUP_LINE`); the gh wrapper refuses any argument naming Orca; skill names come from the `publish_skill` and `clickup_skill` config fields.
- The flag-combination rules (`--resume` with `--config`, `--take-over` or `--amend-config` without `--resume`, `--refresh` or `--status` without a run id) are decided by this command file, not by the driver, so no code disagrees with them.
## Counts
blocking=0 medium=0 note=0
