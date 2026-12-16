sha256 of the file the reader was given: 0b71efeefe949bdce8d99be5d9b5f6f5ad83957fb5f28d1a123d80106b3d478a
reader prompt: ./artifacts/reader-prompts/publish-read-2.md

**Disagreements (A and O)**

I found none. Every condition and value in `publish.md` that I could check against the named code matched. I read whole functions, not only the cited lines.

**Notes (N, wording only)**

N1. Line 7, "opening the run only takes the group and other permission bits off the run folder".
- Code: `state.py:91-106` (`tighten`), called from `state.py:113` (`open_run`).
- `tighten` walks the run folder and removes the group and other bits from every folder and every file under it, not only the top folder. It skips links and keeps the owner's bits.
- It changes no condition a reader would act on, since the effect is the same kind of change.

N2. Line 10, "a whole number".
- Code: `config.py:186-196` (`_int`) and `config.py:548-550`.
- `_int` accepts only a Python `int` and refuses booleans and floats. A JSON `3.0` is therefore refused, though it is arguably a whole number.
- The text also says anything else is refused with `E-ITER-CONFIG-INVALID`, which holds.

N3. Line 10, the `RE_SKILL` gloss.
- Code: `config.py:42` (`^[a-z][a-z0-9-]{0,63}$`), applied through `_pat` at `config.py:213-217`.
- The text defers to the constant, so it is consistent with it. The gloss "goes on with lower-case letters, digits and hyphens" would miss one case: Python's `$` also matches before a final newline, so a value ending in `\n` would pass.
- This comes from my reading of Python regex semantics. I did not run it.

**What held (compared and equal)**

Line 7, the `publish-prep` verb:
- `publish-prep` is in `ALL_VERBS` (`iterplan.py:103`) and is never registered (no `register("publish-prep"` anywhere). `_main` (`iterplan.py:382-384`) therefore sends it to `not_built`.
- `not_built` (`iterplan.py:320-338`) prints one `not-built` line with the message `wave 12 not built in this version`, and returns 2. `NOT_BUILT_WAVE` maps `publish-prep` to 12 (`iterplan.py:113`).
- The append happens only when `--run` is given and the wave is not None. It runs `open_run`, then `hold`, then appends only if `has_unbuilt_line` is false, so the line is not added twice.
- A stopped run gets no line. `hold` calls `refuse_if_stopped` (`state.py:179-192`), and `KNOWN_ERRORS` is swallowed, so the exit is still 2.
- A run held by another session, or with no lock, also gets no line, which matches "a run this session holds".
- The verb writes no receipt and no record log line (`_finish` is never reached). The only write is the one appended line.

Line 8, how the wave ends:
- The wave ends when `record.md` holds the exact line. `ends_12` calls `_unbuilt(run, 12)`, which calls `has_unbuilt_line`: an exact match against `UNBUILT_LINE` (`"wave {n} not built in this version"`) in `record.md`'s split lines (`state.py:618-619`, `916-917`; `vocabulary.json:299-303`).
- A new run gets the line from `record_stub` through the `unbuilt_lines` placeholder of `templates/record.md` (`intake.py:602-616`, `write_new_run` at `625-640`). This happens before any wait is returned.
- `intake --run` calls `ensure_unbuilt_lines` (`iterplan.py:609`, `intake.py:643-646`).
- The conditions listed in the text match the code in `_intake` (`iterplan.py:552-640`):
  - The run is held and not stopped: `open_run`, then `hold` (`562-563`).
  - The team file loads and either matches the run's `config.lock.json` hash or comes in through `--amend` (`575-590`, with `config_diff` and `amend`).
  - `gather` has not raised (`593`).
- Branch-role waits come back as a returned list, not as a raise (`intake.py:494-497`). The line is appended at `iterplan.py:609`, before the wait result is built at `631-639`. "A branch role wait does not prevent it" and "added before the wait is reported" both hold.
- Wave 13 reports the line without any `publish-prep` call, because `unbuilt_waves` reads only the record (`closeout.py:102-103`).

Line 9, the fourth wait and `published`:
- `published()` (`closeout.py:110-117`) returns null unless a directory exists inside `run/publish`. A plain file inside, or no `publish` folder at all, also gives null.
- Nothing under `scripts/` creates a `publish/` folder. A grep for "publish" finds no `mkdir` or write for it.
- The result block renders `published` from `values_for` (`closeout.py:296`, `324`).
- No code path waits for a publication hand-off.

Line 10, the config fields:
- `publish_skill` defaults to `pr-submit` when absent (`config.py:24`, `535-539`). It accepts `none` or an `RE_SKILL` match, and `_pat` refuses anything else through `_bad` with `E-ITER-CONFIG-INVALID` (`config.py:101-102`, `540-547`).
- `publish_monitor` is an integer from 0 to 3 with default 3 (`config.py:25`, `548-550`), and other values are refused with the same code.
- Both keys are in `TOP_KEYS` (`config.py:72-73`), and `config_first_wave` assigns both to wave 12 (`vocabulary.json:435-436`).
- Nothing outside `config.py` and the config-slice rules reads them. The validated values are only returned (`config.py:573-574`).

Line 11, the approval line and `no_publish`:
- `parse_line` (`brief.py:454-520`) takes the parts in the order `without`, then `no-publish`, then `accept-findings`. Any other trailing words are refused.
- `_approve` writes `"no_publish": "yes" if parsed["no_publish"] else "no"` into the approval row (`iterplan.py:2336`). The `approvals.tsv` schema has that column (`tsv-schemas.json:217`, `225`).
- The only other hit is the same value echoed in the verb's result at `iterplan.py:2348`. No gate or decision reads it. The only reader is table validation of the closed column.
- Nothing in the code calls a publish skill.

Line 12, wave 13:
- `escalations()` appends `"wave {n} is not built: this version of the skill ends before it, ..."` for each unbuilt wave found in the record (`closeout.py:250-256`). This matches the vocabulary key `unbuilt_wave_escalation` and the text "starts `wave 12 is not built`".
- `outcome_of` returns `partial` when items exist and no stop is set (`closeout.py:260-261`).
- When a stop is set, `values_for` sets `items = []` and the outcome is `stopped` (`closeout.py:278-293`). That matches "a stopped run reports `stopped` and lists no escalation".

Line 3 and line 14 are scaffolding statements. No code contradicts them.

**Not verified**

- The words "fourth wait" cannot be checked against the code. I found no enumeration of waits in the scripts. The only count I found is in `SKILL.md`, which I did not read in full.
- I did not read the rest of `iterplan.py`, `render.py`, `planrecord.py` or `keys.py` beyond a keyword search. They hold nothing about `publish-prep`.
- Line 11's "the design is that..." (the `Skill` tool call and the `none` behaviour) is a statement about a later build. There is no code to compare it with, and I found none that contradicts it.
- I read `templates/build/result.md` and `data/error-codes.json` only for the `outcome` key and the `E-ITER-CONFIG-INVALID` entry.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/publish.md`
- `scripts/iterplan.py`
- `scripts/lib/closeout.py`
- `scripts/lib/state.py`
- `scripts/lib/config.py`
- `scripts/lib/intake.py`
- `scripts/lib/brief.py`
- `data/vocabulary.json`
- `data/error-codes.json`
- `data/tsv-schemas.json` (by search only)
- `templates/record.md`
- `templates/build/result.md`
