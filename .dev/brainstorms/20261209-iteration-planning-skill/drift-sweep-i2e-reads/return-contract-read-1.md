sha256 of the file the reader was given: fe5f78c04f0455540724203ffa2f74786b6efdd5b1c4e5e4b14c917ac08c8022
reader prompt: ./artifacts/reader-prompts/return-contract-read-1.md

**Disagreements (A and O)**

**A1. "so a run of this version ends `partial`"** (The block section, after "an unbuilt wave adds an escalation sentence that starts `wave <n> is not built`")
- The text states this as a fact about every run. The code adds that sentence only for a wave in `state.UNBUILT_WAVES` (8 and 12) that has its record line. That is `closeout.py:250-256` through `unbuilt_waves` at `closeout.py:102-103` and `state.has_unbuilt_line` at `state.py:618-619`.
- Wave 8 and wave 12 end only through that record line (`state.py:842-843`, `state.py:916-917`). A run that never called an unbuilt verb has no such line.
- In that case `state.next_wave` (`state.py:596-604`) stops at the first unended wave, wave 8. `escalations` skips an unbuilt wave (`closeout.py:227`), and no unbuilt sentence is added. `outcome_of` (`closeout.py:260-261`) then gives `complete`, with `wave` 7, if nothing else is listed.
- So "ends partial" holds only once the record line exists. This is complete-claiming. Close step 1 states the "has its record line" condition. The block section drops it.

**A2. "The block never names an agent or a model"**
- Nothing in the code enforces this. `render.problems` and `render.check_text` (`render.py:111-134`) check only wide dashes and bare issue or pull request numbers. A search of `render.py` for agent and model found no filter.
- The escalation sentences embed text from outside: the journal `detail` and the `ready-check.md` line rest. Both go through `render.untrusted_title`, which strips markup and control characters but not words (`closeout.py:163`, `closeout.py:210`, `render.py:58-65`).
- The fixed strings in `closeout.py` name neither. The claim holds by how the fixed strings are written, not by a check. Only "no bare issue number" has a check (`closeout.clean` at `closeout.py:334-338`, then `check_text` at `closeout.py:331`).

**O1. "The report holds one live read of GitHub when the plan files it compares with exist"** (the first paragraph)
- This reads as the whole condition. `live_text` (`closeout.py:380`) makes no read when any of three things holds:
  - `cfg is None`, which happens when `config.lock.json` or the facts cannot be read (`iterplan.py:2478-2484`).
  - `keys.tsv` is missing.
  - `live.missing_plan_files` is non-empty. That is `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` (`live.py:149-158`).
- The text names none of these files and omits the config condition. When the config is unreadable, the report still prints "the plan files it compares with are not built yet" (`closeout.py:381`).

**Notes (N)**

- **Line 3, "unless the run is stopped".** The lock refusal looks only at a stop recorded in `state.json` (`closeout.py:469`). A stop passed as `--stop` does not lift it, and `--stop` with `--final` still hits `check_lock` first (`iterplan.py:2527`). Close step 1 separates "recorded" from "given with --stop", but line 3 does not, so a reader could take it either way.
- **Step 2, "`record.md` gets `Status: complete` as its first line".** The code replaces the existing first line and does not insert a new one (`closeout.py:486-489`). The template's first line is `Status: incomplete` (`templates/record.md:1`), so the result is the same.
- **Result line.** A null `wave`, `plan` or `next` prints as `none` (`iterplan.py:2542-2546`). The text lists the keys but not this value.
- **Close step 1, "When no stop is recorded".** In the code, a stop removes every entry, not only the wave entry (`closeout.py:280`). The sentence "(a stop lists no entry)" covers this.

**What I compared and found equal**

- **Line 3**
  - The `--final` lock refusal: `E-ITER-RUN-LOCKED` exit 4, raised by `check_lock` before any write (`closeout.py:463-475`, `iterplan.py:2527`, `state.py:35-40`). Status report and `result.md` are not written.
  - Only `status` passes `block=` to the output (`iterplan.py:2523` and `2548`). The other verbs print their `ITERPLAN` line, plus a wait line where they wait.
  - `status` takes no lock (`iterplan.py:2551`, `needs_run=False`), writes a new report per call, and `--final` writes the report as well.
- **Line 5**
  - With no run, `--stop` without `--final` gives `run`, `wave` and `plan` null, board counts zero, no escalation, `published` null, `outcome` stopped and `stop` set to the code (`closeout.py:266-277`, `iterplan.py:2513-2524`). The `next` text matches.
  - With a run, the `next` text and the `E-ITER-OVERWRITE-REFUSED` exception match (`closeout.py:282-287`). `--stop` gives no escalation, also with `--final`.
  - The result-line keys and their order match (`iterplan.py:2538-2547`). With no run, only `outcome` and `stop` are carried.
- **Line 7**
  - The exit-5 codes are `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP` only (`error-codes.json:88-93`, `158-162`).
  - A wait or a no-block code is answered before `open_run`, so nothing is closed (`iterplan.py:2503-2512`). The exit codes are 5 and 2.
- **Close step 1**
  - The entry order is: wave entry, review rows (targets `links` and `plan`, rows of the categories safety, data-loss, missing-requirement and unreadable, not `resolved`), then the apply-journal entries, the watcher skips and the board counts. After those come the unbuilt-wave sentences (`closeout.py:222-257`, `review.py:24-30`, `390-396`).
  - Waves 8 and 12 are not listed, and wave 10 is listed as the approval wait (`closeout.py:227-238`, `vocabulary.json:299-302`).
  - The board-count condition (closed, restricted or mismatches non-zero) matches (`closeout.py:215`).
  - The journal entries match, and `left-alone` and `intent` count nowhere.
  - The outcome rule matches (`closeout.py:260`).
- **Step 2**
  - The order of writes matches. The lock check comes first. `result.md` is written before any change (`iterplan.py:2527-2531`). `close` returns early when no lock exists, so there is no flip and no ClickUp line (`closeout.py:480-482`). Then comes the ClickUp line, the flip and the lock release, and then the block, `result.md` and the report, in that order.
  - A missing lock makes `state.hold` refuse (`state.py:179-185`). `worker --take-over` needs a lock to take (`state.py:195-198`).
- **Step 3**
  - `RE_SKILL` is `^[a-z][a-z0-9-]{0,63}$` (`config.py:42`). `none` is accepted. The default is `iteration-clickup`. A bad value raises `E-ITER-CONFIG-INVALID` (`config.py:535-547`, `config.py:101-102`, `213-217`).
  - No code looks for a ClickUp skill file or calls the skill.
  - The `ClickUp: not called (not built in this version)` line is added once, whatever `clickup_skill` holds, and only when the lock exists (`closeout.py:59`, `484-485`). It affects no outcome and no gate (`ends_13`, `state.py:920-924`).
- **Block table and the lines after it**
  - Nine keys in order, matching the template (`templates/build/result.md`) and `BLOCK_KEYS`.
  - `wave` is the unbroken run of held end checks from 0, over waves 0 to 13.
  - `plan` is `plan_hash[:12]`, null until `plan/map.json` exists.
  - `board` follows `JOURNAL_COUNT`.
  - `published` is the first sorted sub-folder of `publish/`, and no code creates that folder.
  - `escalations` holds one sentence each.
  - `next` is the first non-unbuilt entry's step, else the first entry's step, else null, and the stop text for a stop.
  - `stopped` means `stop` is set and `escalations` is empty.
  - The block is one fenced yaml block, printed last.

**Not verified**

- **Skill file paths.** The design statement that a later version looks for `~/.claude/commands/sc/<value>.md` and then `.claude/commands/sc/<value>.md`. No code exists for it, so there is nothing to compare.
- **"wave 11: see refs/apply.md".** The wave 11 end check (`state.py:858-913`) was read. The other file was not.
- **The no-record-line path.** I did not run it. I traced the outcome in A1 by reading `next_wave` and `escalations`, and I did not read the receipt and `ends_*` paths for every wave 9 to 13 state.
- **Unread files.** `planrecord.py`, `tables.py` and `keys.py` bear on the status report text, not on the sentences here, so I did not read them in full.
- **Files outside your list that I read.** `review.py`, `live.py` and `journal.py` (only the functions named above) and `templates/build/result.md`.
