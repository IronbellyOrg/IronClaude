sha256 of the file the reader was given: eb35125a5535c8fbe2ba3642a54a933ecf0468b1f24d0c6699914e6bd27c8068
reader prompt: ./artifacts/reader-prompts/refresh-read-2.md

No A or O disagreement changes what a reader would do, except one omission (O1) that I'd call real. I read the whole of `iterplan.py`'s driver path (`_main`, `_finish`, `_record`, `not_built`, `_pull`, `_pairs`, `_worker`, `_live`, `_prepare_qa`, `_qa_round`, `_check_qa`, `_status`). I also read `state.py`, `workers.py` and `closeout.py` in full, and the relevant parts of `qa.py`, `vocabulary.json` and `error-codes.json`. I also read `live.py` and parts of `snapshot.py` and `tables.py`, which you didn't list, because the text makes claims about them.

## Disagreements (A and O)

**O1. The fifth refusal can't fire through any driver verb.** It reads as a real, reachable case and says nothing about that.
- Text: "A fifth refusal belongs to `pairs --new` alone ... `E-ITER-OVERWRITE-REFUSED`, exit 4, when `plan/pairs.tsv` exists, a worker that is started or filled holds it as its stub, and the call has no `--rebuild` (with `--rebuild` the file is copied to `backup/` first and a backup line is added to `record.md`)".
- Code:
  - The condition itself is enforced as stated. `iterplan.py:401-402` calls `state.check_overwrite`, which tests `file exists and worker_started` (`state.py:650-659`). `worker_started` looks for a `workers.tsv` row with that stub and state `started` or `filled` (`state.py:640-647`).
  - No driver path can create such a row. `register_worker` refuses any stub whose first line is not `Status: incomplete` (`workers.py:347-353`).
  - The first line of `plan/pairs.tsv` is a TSV header row (`tables.py:63-74`, `tsv-schemas.json:348`).
  - `_pairs` registers only `plan/links/links-*.md` as stubs (`iterplan.py:1279`, `1354-1364`).
- So the refusal and the `--rebuild` backup branch could only happen after a hand-edit of `workers.tsv`. I did not test that.
- Grade: Medium, `consumer-unknown`. No acceptance check or named later step is visible in what I read.

**No A found.** Every stated order, exit code, error code, file name and set below matched the code.

## Notes (N)

- **N1.** Line 11: "(a verb that is not built in this version only prints its not-built line)".
  - `not_built()` (`iterplan.py:320-338`) also does this for `build handoffs`, `check handoffs` and `publish-prep` when `--run` is given and this session holds a run that isn't stopped. It appends the "wave N not built in this version" line to `record.md` if that line is missing.
  - `intake.py:643-646` normally writes those lines already, so in practice it is a no-op.
  - `prepare place` and `prs` never touch the run. No receipt is written in any case.
- **N2.** Line 10: "a refused or not-built call leaves a receipt with no wave". A call refused by the lock or stop check leaves no receipt at all (`iterplan.py:288`, `held` is false). The text says so itself in line 8. The claim is true for calls refused after the lock is held.
- **N3.** Line 12: "With no `HOME` set". `home_dir()` treats an empty `HOME` the same as an unset one (`workers.py:52-53`, `if not home`).
- **N4.** Line 10: "`--resume <run-id>`". The driver has no `--resume` flag; `intake --run` is the driver form. `--resume` is a command-file flag (`commands/iteration-plan.md:26`, `48-50`).

## What held (compared and found equal)

**Line 7**
- The driver has no verb or `ALL_VERBS` entry for `--refresh`. A leading dash gives `E-ITER-USAGE` and exit 2 (`iterplan.py:233-234`, `366-374`).
- `pull --refresh` and `pairs --new` each check their flag first, before config or any other work. Each returns `not-built` with exit 2 (`iterplan.py:673-676`, `1237-1244`).
- A not-refused call writes one ordinary record line (`_record`, `iterplan.py:269-275`). It writes one receipt, and `wave` is None because exit 2 is not in (0, 1) (`iterplan.py:291`).
- No plan file is touched.

**Line 8, the four checks and their order**
- Parser errors raise `UsageError`, giving `E-ITER-USAGE` and exit 2. A missing `--run` does the same (`iterplan.py:388-392`).
- `open_run` gives `E-ITER-RUN-NOT-FOUND` and exit 2 for a missing folder or missing `state.json` (`state.py:109-112`).
- `hold` gives `E-ITER-RUN-LOCKED` and exit 4 when there is no lock or another session holds it, whether or not the run is stopped. Only then does `refuse_if_stopped` give the stop code and exit 4 (`state.py:179-192`, `716-723`).
- `check_install` is the only code that sets `state["stopped"]`, with `E-ITER-OVERWRITE-REFUSED` (`state.py:696`; grep of all `stopped` uses).
- None of the four refusals writes a record line or a receipt, because `held` is still false (`iterplan.py:288`).
- `--target` is `required=True` for both review verbs. `pull` has no `--rebuild`, so `pull --rebuild` is a parser refusal.
- The fifth refusal is raised after `held = True` (`iterplan.py:399-402`), so it writes a record line and a receipt. `check_overwrite` and `backup_before` match the `--rebuild` description: copy to `backup/` plus the "backup: ..." record line (`state.py:622-637`).

**Line 9**
- `ENDS` and `WAVES` cover 0-13 only (`state.py:32`, `927-942`).
- `UNBUILT_WAVES` is `[8, 12]`.
- The ordinary record line is never an exact match for the wave line, because `has_unbuilt_line` compares whole lines (`state.py:618-619`).

**Line 10**
- Receipts carry a wave only for exit 0 or 1 (`iterplan.py:291`), and `rebuild_state` skips receipts with wave None (`state.py:549-550`).
- `stale_waves` marks the first wave whose recorded hash differs, plus every later wave that has a record (`state.py:578-593`).
- `next_wave` takes the first stale or unfinished wave (`state.py:596-604`).

**Line 11**
- `status` has `needs_run=False` and takes no lock (`iterplan.py:2551`).
- `worker --take-over` calls `refuse_if_stopped` regardless of who holds the lock and moves nothing (`iterplan.py:394-396`).
- A stopped run gives the stop code to the lock-holding session only. Any other session, and a run with no lock, gets `RUN-LOCKED`.

**Line 12**
- `abandon_started` removes the pointer and binding files, restores the stub from the wave backup only when that backup file exists, and sets the state to `abandoned` (`workers.py:599-616`).
- Without `HOME`, `take_over` has already moved the lock. `pointer_dir` then raises `E-ITER-WORKER-STALLED`, exit 4, before the loop starts (`workers.py:51-57`, `599-605`).
- No lock gives `RUN-LOCKED` and exit 4 (`state.py:197-198`).
- A stopped run gives its stop code first.

**Line 13**
- `closeout.check_lock` refuses `status --final` with `E-ITER-RUN-LOCKED` only when a holder exists, it is another session, and the run is not stopped (`closeout.py:463-475`).
- A closed run has no lock, because `release_lock` runs in `close`.
- `error-codes.json` agrees (lines 104, 132).

**Line 14**
- `--require-fresh` reads nothing and returns `E-ITER-LIVE-STALE` with exit 4 when there is no read or the map or rulings digest changed. Otherwise it exits 0 (`iterplan.py:1720-1729`, `live.py:416-428`).
- Without the flag, `live` checks in this order: `ctx.config()` and `_facts` (both give `E-ITER-RUN-NOT-FOUND`, exit 2), then `keys.tsv` (`E-ITER-SNAPSHOT-COUNT`, exit 1, "run pull first"), then `live.missing_plan_files`.
- That list is `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv`. It does not include `plan/map.json`. It fails with exit 1, a message, and no code (`live.py:149-158`).
- The baseline is `live/plan-facts.tsv`, and the fallback is the wave 1 projection (`iterplan.py:1758-1764`). A difference exits 1 with `E-ITER-LIVE-DRIFT`.

**Line 15**
- `live.write` is the only writer of `plan-facts.tsv`. `status` (`closeout.py:383-384`) and `pull` only read.
- The write happens before the drift result is returned, so an exit-1 `live` still updates the baseline (`iterplan.py:1765-1780`).
- Errors during `live.read` return before any write.
- Keys that left the plan keep their last row (`live.py:384-391`).
- New in-scope open issues are compared against `keys.tsv` on every read (`live.py:255-263`). `write_pull` rewrites `keys.tsv` (`snapshot.py:369`).

**Line 16**
- `prepare qa` and `check qa` return `not-built` with exit 2 for `refresh`. `unbuilt_message` gives "wave R not built in this version" (`qa.py:55-59`, `vocabulary.json:373-376`).
- This happens before `ctx.config()`. It is subject to the same four checks, and a held run gets one record line and one receipt with wave None.

**Line 17**
- `closeout.escalations` and `end_check_table` only cover waves 0-13 and the unbuilt waves 8 and 12.

**Error codes and exits**
- The codes and exit numbers for `E-ITER-USAGE`, `RUN-NOT-FOUND`, `RUN-LOCKED`, `OVERWRITE-REFUSED`, `WORKER-STALLED`, `LIVE-STALE`, `SNAPSHOT-COUNT` and `LIVE-DRIFT` match `error-codes.json`.

## Not verified or not read

- Line 3: "so that the wave table and the result block stay complete". This is a purpose claim, and no code checks it.
- Line 7: "answered by the session with a not-built message". That is a command-file behaviour. The command file shows a "not built in this version" entry (`commands/iteration-plan.md:39`), but I did not read how the session answers.
- Line 7, a possible edge: `open_run` runs `tighten()`, which chmods files in the run folder, even on calls refused by the lock check. That changes no content, so I did not count it as a defect against "changes no plan file".
- I opened `config.py`, `review.py`, `keys.py` and `tables.py` only for the specific points above. The text makes no claim that rests on `config.py`, `review.py` or `keys.py`.
- I did not test any of this by running the code, as instructed.
