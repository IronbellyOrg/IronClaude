sha256 of the file the reader was given: b69cfa5a2f251767db0794f84204e06ea54fd0e49c66eb316fca4355bc9d3e76
reader prompt: ./artifacts/reader-prompts/publish-read-5.md

**Disagreements (A and O)**

1. **O, low. COMPLETE-CLAIMING.** Line 10: "The config loader accepts `publish_skill` only as `none` or a skill name that matches `RE_SKILL` of `lib/config.py` ... and refuses anything else with `E-ITER-CONFIG-INVALID`."
   - `validate` (`config.py:224-229`) runs two whole-file scans on every string before it reaches the `publish_skill` check at `config.py:534-547`. One refuses token-shaped strings (`RE_TOKEN`, `config.py:44-46`). The other refuses placeholder words (`RE_PLACEHOLDER`, `config.py:47-49`: `CHANGE[-_ ]?ME`, `REPLACE[-_ ]?ME`, `\bTODO\b`, case-insensitive).
   - So `todo`, `change-me` and `sk-` followed by 20 or more letters or digits all match `RE_SKILL` (`config.py:42`) but are refused. All three refusals use `E-ITER-CONFIG-INVALID` (`_bad`, `config.py:101-102`).
   - The text's "only" is a true necessary condition, but "a skill name that matches `RE_SKILL`" reads as the whole acceptance rule, and it is not.

I found no A-type disagreement: no sentence states a condition, value, order, exit code, wave or file that the code contradicts.

**Notes (N)**

1. Line 8: "Without `--config`, it must also name the team file". The code does not require a name. `iterplan.py:567-574` takes `recorded["config"]["pointer"] or recorded["config"]["path"]` and falls back to `None`. `config.load(None)` then uses the install default (`config.py:128`). A KeyError ends the call only when the `config`, `pointer` or `path` key is absent. If both values are null or empty, the call loads the default team file instead of refusing. This applies only when a `facts.json` exists. The text does not say what happens without one (the default is used).
2. Line 8: "Without `--amend`, the team file must be the file the run was made with." The code compares the SHA-256 of `config.lock.json` with the SHA-256 of the loaded team file's bytes (`iterplan.py:576-585`). It is a content match, not a path match. A copy with identical bytes passes, and the same path with edited content is refused with `E-ITER-CONFIG-INVALID`.
3. Line 7: "opening the run only takes the group and other permission bits off the run folder". `state.tighten` (`state.py:91-106`, called from `open_run` at `state.py:113`) does this for every folder and file under the run folder, not only the folder itself. Links are skipped.
4. Line 8: a `facts.json` that does not parse raises `JSONDecodeError`, which is a `ValueError`. It is not in `KNOWN_ERRORS` (`iterplan.py:61-71`), so it is not turned into an `ITERPLAN` error line. The call still ends before the wave 12 line, as the text says ("Any other error ... also ends the call before the line"). The text makes no claim about how the failure is reported.

**What held**

Line 7:
- `publish-prep` is in `ALL_VERBS` (`iterplan.py:103`), has no `register` call, and maps to wave 12 in `NOT_BUILT_WAVE` (`iterplan.py:113`).
- `_main` sends an unregistered verb to `not_built` (`iterplan.py:382-384`).
- The verb prints `ITERPLAN publish-prep not-built message=...` and returns 2 (`iterplan.py:337-338`).
- It writes no receipt and no record log line (`_finish` is never reached).
- It appends the line only when `--run` or `--run=` is given and wave is not None (`iterplan.py:330`). The call goes through `open_run`, then `hold` (lock owned by this session, then not stopped), then `has_unbuilt_line`, then `append_record` (`iterplan.py:331-334`).
- A refusal on any of those is swallowed (`iterplan.py:335-336`), so a stopped run gets no line.
- The line text is `wave 12 not built in this version` (`vocabulary.json:303`).

Line 8, wave end and writing the line:
- `ends_12` is only `has_unbuilt_line(run, 12)` (`state.py:916-917`), an exact whole-line match (`state.py:618-619`).
- A new run gets the line from the `record.md` template placeholder `unbuilt_lines`, filled from `UNBUILT_WAVES = [8, 12]` (`intake.py:602-616`, `templates/record.md:10-11`).
- `intake --run` adds it through `ensure_unbuilt_lines` (`intake.py:643-646`).
- That call is the last statement of the `else` branch, after `write_facts` (`iterplan.py:608-609`).
- A branch-role wait is returned after the try block (`iterplan.py:631-639`), so the line is already written. Waits are collected, not raised (`intake.py:497`).

Line 8, step order for `intake --run`, checked against `iterplan.py:552-613`:
- `open_run`, `hold` (lock, then stopped).
- `facts.json` parse.
- Config path read from `facts.json` when `--config` is absent.
- `config.load`.
- Content-hash check when not amending.
- `config_diff` (both files parsed as JSON, then the refusal of changes a run cannot take in) when amending.
- `facts.json` iteration title read only when `--iteration` is absent.
- `rulings.tsv` read through `tables.read`.
- `gather` (every live read).
- `amend`, which writes one `config-change` ruling per changed key (`intake.py:691-701`), and `rulings.add` accepts that kind (`rulings.py:204-221`).
- `write_facts`, then the line.

Line 9:
- `closeout.published` (`closeout.py:110-117`) returns `publish/<first sub-folder>` or None. It counts only directories.
- Nothing under `scripts/` creates a `publish/` folder. I grepped for "publish" in the scripts folder.

Line 10:
- `publish_skill` defaults to `pr-submit` and is checked against `RE_SKILL`, which is `^[a-z][a-z0-9-]{0,63}$` (`config.py:24`, `config.py:42`, `config.py:535-547`).
- `none` is allowed.
- `publish_monitor` is an int from 0 to 3, defaults to 3, and refuses bool and non-int (`config.py:186-196`, `config.py:548-550`).
- All refusals use `E-ITER-CONFIG-INVALID`.
- Nothing in `scripts/` outside `config.py` reads `publish_skill` or `publish_monitor`, so "nothing uses them yet" holds. Both keys only appear in the `vocabulary.json` first-wave table, mapped to wave 12 (`vocabulary.json:435-436`).

Line 11:
- `parse_line` puts `no-publish` after `without` and before `accept-findings` (`brief.py:482-513`).
- The approvals row stores `no_publish` as `yes` or `no` (`iterplan.py:2336`).
- Nothing else in the skill folder reads it. The only other hits are `tsv-schemas.json` and the wait text.

Line 12:
- `escalations` adds `wave {n} is not built: ...` for each unbuilt wave whose line is present (`closeout.py:250-256`).
- `outcome_of` gives `stopped` if there is a stop code, `partial` if there are items, else `complete` (`closeout.py:260-261`).
- `values_for` empties the items when there is a stop (`closeout.py:280`).
- `stop_of` takes the forced `--stop` code first, then the run's `stopped` state (`closeout.py:132-136`).
- `status` is registered with `needs_run=False` (`iterplan.py:2551`), so it runs on a stopped run without the lock check.
- `status --stop <code>` for a wait code returns exit 5 with no block. For `E-ITER-USAGE` and `E-ITER-NOT-A-PERSON-SESSION` it returns exit 2 with no block (`iterplan.py:2503-2512`, `closeout.py:70-72`). Other codes print the block as `stopped`.
- The wave 8 line gives a second escalation that this file does not mention. Nothing in the text claims otherwise.

**Not verified or not read**

- "The fourth wait (the publication hand-off)": I found no code or data in `scripts/`, `data/` or `templates/` that names or counts waits this way, so I could not verify it.
- Line 11's "The design is that ... calls, with the `Skill` tool, only the skill that ... `publish_skill` names" is design intent, with no code to read against.
- I did not read `planrecord.py`, `render.py`, `tables.py` or `keys.py` beyond the calls above. I read `error-codes.json` only at the usage, config-invalid and exit-5 rows. I did not read `approvals.tsv` in `tsv-schemas.json` beyond its grep hit.
- I did not open `.dev/`, `tests/` or any design document.
