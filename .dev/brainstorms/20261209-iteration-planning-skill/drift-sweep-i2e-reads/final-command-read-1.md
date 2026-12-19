sha256 of the file the reader was given: 43b172fbeb2c5ad8948d995433140f95d8f67abdadac69586c889801187b3f5f
reader prompt: ./artifacts/reader-prompts/final-command-read-1.md

I'll start by reading the command text and the main driver files.
Now the driver. I'll check file sizes first.
**Result: one disagreement (A), one wording note (N), no omissions that read as the whole rule (O). I read `iteration-plan.md` row by row against the driver and library code. Everything else I could check agrees.**

## Disagreements

**A-1. "every built verb with a run prints the absolute run folder as `dir=`"** (the `--resume` row, last clause)

This is false for at least two cases.

1. `intake --run <dir>` on any refusal that happens before the run is reopened or amended.
   - `_intake` sets `res.run = run` at `iterplan.py:610-613`, but its local `run` is still `None` until line 605.
   - `_main` adds `dir=` only when its own `run` is set (`iterplan.py:408-415`). `intake` has `needs_run=False`, so `_main` never opens the run.
   - So these stops print no `run=` or `dir=`:
     - an edited team file without `--amend` (`E-ITER-CONFIG-INVALID`, `iterplan.py:576-585`);
     - `state.hold` refusing the lock (`E-ITER-RUN-LOCKED`, line 563);
     - a failed `config.load`;
     - a failed `config_diff` refusing a key the run cannot take in (`E-ITER-CONFIG-INVALID`, lines 586-590, which the `--amend-config` row itself describes);
     - any error inside `intake.gather` (auth, writer, repository, Project, iteration, review engine).
   - `dir=` appears only when `intake --run` reaches `run = existing` (line 605).
2. `status --run <dir> --stop <code>` for a code that is a wait or prints no block.
   - Both early returns (`iterplan.py:2504-2512`) build their key-value set without `run` or `dir`, and they come before `open_run` and the `kv` at lines 2538-2547.

Every other verb that opens a run prints `dir=`. That includes locked and stopped refusals, because `_main` assigns `run` before `hold`.

## Notes (N)

**N-1. Overview files.** In "(the plan record, the approval brief, the result and the status report are built whole)", the list reads as the complete set of whole-built files.
- The code also builds `overview/<person>.md` whole (`iterplan.py:1612-1635`), the fix maps (`qa.py:213-228`), and `apply-dry.md`, `apply-log.md`, `restricted-writes.md` and `ready-check.md`. No condition a reader would act on changes.

**N-2. Binding file.** The `--take-over` row says it "removes its pointer file".
- `_remove_pointer` also removes the paired `.binding` file (`workers.py:298-301`).

**N-3. Stub status line.** "Edit a worker's stub" is a Will Not, but the checker verbs rewrite the first line of a worker's stub from `Status: incomplete` to `Status: complete`.
- The cases are `cards.flip_when_quiet` (called at `iterplan.py:1085, 1200, 1407`) and `_check_qa` (`iterplan.py:2073-2081`).
- It is the checker verbs that do this, which the text separately states ("Let the checker verbs ... decide"). I count it as wording, not a disagreement.

## What held

**Waves and header**
- "waves 0 to 7 ... Waves 8 and 12 and the refresh are not built": `vocabulary.json` `unbuilt_waves` is [8, 12]. `pull --refresh` is not built (`iterplan.py:673-676`). `prepare qa --target refresh` is not built (`qa.py:55-59`).
- "live check comes first: the review reads the write plan": `prepare qa --target plan` needs a current `plan-writes`, which needs a current `live` (`qa.plan_stale`, `qa.py:62-81`; `iterplan.py:1903-1910`).
- "one judgment card per open issue of an in-scope repository": `_prepare`, `iterplan.py:930-935`.

**`--iteration`**
- Exact, case-sensitive title among active and completed iterations.
- With no flag, the earliest start strictly after today in the team file's `time_zone`.
- Either failure gives `E-ITER-NO-ITERATION` with exit 2 (`intake.py:204-224`, `read_project` 168-185, `gather` 469-470).

**`--resume` row**
- The run id is the folder name, and an unknown run is `E-ITER-RUN-NOT-FOUND` (`state.py:78-116`).
- Default `run_root` is `~/.local/state/superclaude/iteration-plan/runs`.
- A relative `run_root` is taken from the working folder (`config.py:21, 528`; `intake.py:633`; `state.py:119-126`).
- The first stale or unfinished wave is chosen by `next_wave` (`state.py:596-604`).
- A closed run (lock released) gives `E-ITER-RUN-LOCKED` on `hold` and on `take_over` (`state.py:179-201`).
- A stopped run is refused by `refuse_if_stopped` (`state.py:716-723`), and `worker --take-over` applies it too (`iterplan.py:394-396`).
- The install check covers exactly the worker agent, the guard, `scripts/`, `data/`, `templates/` and the team file (`state.py:663-678`).
- It runs at the first start of a wave record (`workers.py:253-263`) and at `end_check` (`workers.py:497-509`).
- A change between two waves is caught at the next first start, because the baseline is re-recorded at each wave start.

**`--take-over`**
- The lock moves first (`iterplan.py:840`).
- `abandon_started` calls `pointer_dir`, so a missing `HOME` raises `E-ITER-WORKER-STALLED` before any state change or stub restore (`workers.py:51-57, 599-616`).
- Only rows still `started` are abandoned, and stubs are restored from the wave backup when it holds them.

**`--amend-config`**
- The path is the recorded pointer, else the recorded path, so a pointer is followed to its current target (`iterplan.py:567-575`).
- The refused keys are exactly the five listed. Repositories may change only `watched` (`vocabulary.json`; `intake.py:654-678`).
- A change-free edit returns early and moves no baseline (`intake.py:688-689`).
- The baseline moves only when `state["install"]` exists (`state.py:708-713`).
- Before any worker wave there is no baseline, and the first `record_install` takes the edited file.
- Without `--amend`, an edited file gives `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).

**`--status`**
- The report is written per call with a stamp (`closeout.py:450-459`).
- The live read happens only when the config and facts both load, `keys.tsv` exists, and `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` exist (`closeout.py:380`; `live.py:149-158`).
- Read failures are caught and written into the report (`closeout.py:392-401`).
- An invalid but readable `config.lock.json` raises `ConfigError`. It is not a `ValueError`, so it passes `Ctx.config` and `_status_inputs` up to `KNOWN_ERRORS`, giving `E-ITER-CONFIG-INVALID` exit 2.
- An unreadable lock file or missing facts gives `(None, None)` and the report is written anyway.
- `status` takes no lock (`needs_run=False`), and `open_run` tightens the folder permissions (`state.py:91-116`).

**Outputs**
- The folder name is `<slug>-<YYYYMMDD-HHMM>` in UTC, and an existing name gives `E-ITER-RUN-LOCKED` (`state.py:125-132`).
- The waits are `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP`, the only exit-5 codes. They print one `DECISION NEEDED:` line and no block (`closeout.py:65-77`; `intake.py:586-592`).
- Usage stops and `E-ITER-NOT-A-PERSON-SESSION` print no block (`closeout.py:42`). That error is raised by no driver code, as the text implies.

**Approval and `apply --approved` bullet**
- `check_approved` (`apply.py:60-95`) gives: no approval row (`E-ITER-NOT-APPROVED`), changed plan hash (`E-ITER-APPROVAL-STALE`), stale live read or write plan, newest live read not later than the approval, unresolved strict review rows (`review.refuse_while_blocking`, exit 5, which includes the unreadable category), account not the writer, and a blocked-by write kind in the plan.
- A Project other than the recorded one is refused in `project_of` (`apply.py:948-959`).
- The guard order matches: account, then the writer's role, then the approval (`gh.py:661-682`).
- The Approved conditions (a) to (g) match the text, as do the extra no-write cases for a closed issue, a restricted row, a required row that failed, and an earlier approved story (`gh.py:683-755`; `apply.py:404-416, 473-558`).
- `ready-check` judges only stories whose `approved` row is last `verified`, and leaves `already-correct` to a person (`readycheck.py:343-358`).
- It judges for an open blocker or an unreadable blocker list through the skip word `blocked` (`readycheck.py:192-194`).

**Write rules**
- The "never overwrite a set value" rule, the Iteration `move` exception, the `assignee-remove` exception and "Status `Backlog` counts as not set" all hold (`writeplan.py:200-217, 252-265, 277-300, 399-410, 483-522`).

**Other**
- Sessions are told apart by `--session`, then `ITERPLAN_SESSION`, then `session` (`iterplan.py:240-242`).
- Rulings are append-only (`rulings.py:224-287`).
- The `E-ITER-RUN-NOT-FOUND` stop rule is consistent with `status --stop` printing a block (`iterplan.py:2513-2524`).

## Not checkable (command-level, no driver code)

- The usage block.
- `--config` refused with `--resume`.
- `--take-over` and `--amend-config` needing `--resume`.
- `--refresh` with `--resume`.
- Finding a run from its id alone when `run_root` differs.
- The Triggers section and the Related Commands table.
- "Name a person, repository, organization or branch in any file of the skill."

## Not verified

- I did not read `templates/` or `refs/`. The "stub with all its headers" wording and the fixed shape of the result and brief templates are unchecked.
- `closeout.live_text` does not catch `workmap.MapError` or `render.RenderError`, which `live.hard_edges` can raise. I did not confirm whether `status` can reach that. The text claims only that read failures are recorded.

## Not read in full

I read in full or in the relevant part:
- `iterplan.py`
- `closeout.py`
- `state.py`
- `config.py`
- `intake.py`
- `workers.py`
- `gh.py`
- `apply.py`
- `readycheck.py`
- `review.py`
- `rulings.py`
- `writeplan.py`
- `live.py`
- `branches.py`
- `qa.py` (lines 1-260)
- `SKILL.md`
- `vocabulary.json`
- `error-codes.json`

I did not read these in full or at all:
- `qa.py` after line 260
- `snapshot.py` (grep only)
- `brief.py`
- `cards.py`
- `links.py`
- `themes.py`
- `selection.py`
- `assignment.py`
- `workmap.py`
- `mapcheck.py`
- `planrecord.py`
- `render.py`
- `tables.py`
- `keys.py`
- `journal.py`
- `cli/review/ledger.py`

None of the unread files back a sentence in the command text beyond what I traced.

Files: `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/commands/iteration-plan.md`, `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`.
