# Reader report: src/superclaude/commands/iteration-plan.md
Status: complete
## Findings
none
## Checked
Read the whole command file (102 lines) and compared each rule-bearing sentence with code and data.

- Options table.
  - `--config`: default is `DEFAULT_CONFIG_PATH`, `~/.config/superclaude/iteration-plan.json` (lib/config.py:20, load at 123-128). The driver's `intake --config` help calls it "the install default" (iterplan.py:536).
  - `--iteration`: `pick_iteration` (lib/intake.py:204-224) matches the exact title, else takes the earliest start strictly after today. With no match, or no later iteration, it raises `E-ITER-NO-ITERATION` (exit 2).
  - `--resume`: `state.next_wave` (state.py:596-604) gives "first unfinished or stale wave". A closed run has its lock released (`closeout.close`, `state.release_lock`), so `hold` refuses it (state.py:179-192). A run stopped by an installed-file change is refused by `refuse_if_stopped` (state.py:716). The only setter of `stopped` is `check_install` (state.py:687-705), which is the installed-file change. An unknown folder gives `E-ITER-RUN-NOT-FOUND` (`open_run`, state.py:109-112).
  - `--take-over`: `worker --take-over` runs `state.take_over` (iterplan.py:837-847, state.py:195-201). It moves the lock and refuses a run with no lock.
  - `--amend-config`: `intake --run ... --amend`, `intake.config_diff` (intake.py:654-678). A key in `config_amend_refused`, or a repository change beyond the allowed keys, raises `E-ITER-CONFIG-INVALID`. This matches the data code entry.
  - `--refresh`: `pull --refresh` returns not-built, exit 2 (iterplan.py:668-676). SKILL.md Inputs table also lists it as not built.
  - `--status`: `status` is registered with `needs_run=False` (iterplan.py:2551), so it takes no lock (`_main` 390-400). It writes `status/<stamp>.md` (`new_status_path`, closeout.py:450). It prints the block (`block=block`, iterplan.py:2548). Its only GitHub use is the read-only `live.read` (closeout.py:378-401). `--status` without a run id raises `UsageError` (iterplan.py:2513-2517).
- Boundaries and Will Not.
  - Result block: `NO_BLOCK` and `WAIT_CODES` (closeout.py:42, 65-72) match "except a usage stop, a start as a worker and a wait".
  - GitHub writes: the only `set_project_id`/write path is in lib/apply.py. Exceptions to "never over a value already set" are a `move` ruling's Iteration and an `assignee-remove` login (refs/apply.md:3), matching "except as `refs/apply.md` states".
  - Verbs named exist in `ALL_VERBS`: `apply --approved`, `ready-check`, `status`, `worker`, `live`, `plan-writes`, `brief`.
- Waves built (line 16). `NOT_BUILT_WAVE` is 8 and 12 (iterplan.py:110-116). `CLICKUP_LINE` says "ClickUp: not called (not built in this version)" (closeout.py:59). `status --final` is the close (wave 13).
- STOP rules. `E-ITER-NOT-A-PERSON-SESSION` has exit null, and the data says "the command file stops the session, not the driver" (data/error-codes.json). `E-ITER-USAGE` is exit 2 with no block. `E-ITER-RUN-NOT-FOUND` exists.
- Outputs. `approval-brief.md` (brief.py:29 template and its output), `record.md`, `qa/` ledgers and the `DECISION NEEDED:` line (iterplan.py:221-227, `emit`) are all real.
- Related Commands. `closeout-note` is a real carry-over source (snapshot.py:501-567, `needs_status_note`/`source`).
- Frontmatter `argument-hint` matches the three usage forms and the driver's verbs and flags.

I found no sentence that disagrees with the code or data.

Code files read: scripts/iterplan.py (1-450, 500-920, 2330-2555), scripts/lib/state.py (100-215, 575-730), scripts/lib/closeout.py (all), scripts/lib/intake.py (150-240, 625-710), scripts/lib/config.py (118-178), scripts/lib/snapshot.py (500-570), scripts/lib/brief.py (grep), scripts/lib/gh.py and scripts/lib/cards.py (grep). Data and prose read: data/error-codes.json (all codes), data/vocabulary.json (grep), SKILL.md, refs/apply.md (grep), refs/intake.md (grep), refs/cards.md (grep).
## Counts
blocking=0 medium=0 note=0
