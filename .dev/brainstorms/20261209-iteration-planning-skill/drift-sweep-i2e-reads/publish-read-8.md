sha256 of the file the reader was given: 5180ef2f57ee6e49a04366632d15237b0dfc3e45bdd2e3d7b5dccc2c1223e493
reader prompt: ./artifacts/reader-prompts/publish-read-8.md

I found one omission in `publish.md` (O) and no statement the code contradicts (A). The one O is in line 8, and I also list two wording-only notes. The Read tool showed the file's line 11 as one long line, so my line numbers refer to that numbering.

## Disagreements

**O (COMPLETE-CLAIMING), line 8:** "Without `--amend`, the team file must be the file the run was made with."
- Code: `iterplan.py:576-585`. With `--run` and without `--amend`, the call refuses with `E-ITER-CONFIG-INVALID` when `state.sha256_file(existing.p("config.lock.json")) != loaded["sha256"]`.
- `config.py:147` computes `loaded["sha256"]` as the SHA-256 of the bytes of the resolved team file.
- So the rule is "the bytes of the team file equal `config.lock.json`", not "it is the same file".
- The same path with edited contents is refused. A different path with identical bytes passes.
- A run with no `config.lock.json` also fails this check, because `sha256_file` returns `"absent"` (`state.py:215-217`).
- The text reads as the whole rule and leaves out the content comparison. `error-codes.json:34` words it as "the team file changed since the run was made".

## Notes (N)

1. Line 8, "`intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's". Both paths write every unbuilt-wave line, which means wave 8 as well as wave 12. This is `intake.py:604` in `record_stub` and `intake.py:643-646` in `ensure_unbuilt_lines`, with `vocabulary.json:299-302` listing `[8, 12]`. The text names only the wave 12 line. This changes nothing a reader would act on.
2. Line 8, "A `facts.json` that has content but lacks the `config` entry...". The missing-key failure is a raw `KeyError`, and a `facts.json` that does not parse is a raw `ValueError`. Neither is in `KNOWN_ERRORS` (`iterplan.py:61-71`), so there is no `ITERPLAN` error line. The call still ends before the line, as the text says.

## What held

**Line 7**
- `publish-prep` is in `ALL_VERBS` and has no registered module. `_main` sends it to `not_built` (`iterplan.py:382-384`).
- `not_built` emits a `not-built` line and returns 2 (`iterplan.py:337-338`).
- The verb writes no file content. The append happens only when `--run` is given and the wave is not `None`. Wave is 12 for this verb (`iterplan.py:113`).
- `state.open_run` runs first and calls `tighten`. That takes group and other bits off every folder and file under the run and skips links (`state.py:91-116`).
- `state.hold` requires the lock to exist, to belong to this session, and the run not to be stopped (`state.py:179-192`). A `StateError` there is swallowed, so a stopped run or another session's run gets no line.
- The line is appended only if `has_unbuilt_line` is false. The line text is `"wave 12 not built in this version"` (`vocabulary.json:303`).

**Line 8, intake order for `--run`**
- Step order (`iterplan.py:561-609`):
  - `open_run`
  - `hold`, which includes the stopped check
  - `facts.json` parse
  - team file name read, `pointer` then `path`
  - `config.load`
  - the hash check, only without `--amend`
  - `config_diff`, only with `--amend`
  - the iteration title read
  - `load_rulings`
  - `gather`
  - `amend`, only with `--amend`
  - `write_facts`
  - `ensure_unbuilt_lines`
- The team file name comes from `recorded["config"]["pointer"] or recorded["config"]["path"]`. The `path` key is read only when `pointer` is empty. `--config` short-circuits it (`iterplan.py:567-574`).
- An absent `facts.json` or an empty object `{}` is falsy, so the install default team file is used. An empty pointer and an empty path also give the default.
- The iteration title is `recorded["iteration"]["title"]`, read only when `--iteration` is absent and `facts.json` has content (`iterplan.py:591`).
- `config_diff` reads `config.lock.json` and the team file as JSON. It refuses keys a run cannot take in with `E-ITER-CONFIG-INVALID` (`intake.py:654-678`).
- `load_rulings` goes through `tables.read`, which raises `TablesError` for a bad table (`tables.py:63-86`).
- `amend` writes one `config-change` ruling per changed key (`intake.py:691-701`).
- A branch role wait does not prevent the line. `ensure_unbuilt_lines` runs at `iterplan.py:609`, before the wait result at 631-639.
- `ends_12` is `_unbuilt(run, 12)` (`state.py:916-917`). The end-check table in `closeout.py:347` shows "not built in this version".

**Line 9**
- `published()` returns `None` when `run.p("publish")` has no sub-folder (`closeout.py:110-117`).
- The only mention of `publish/` in the scripts is that read (checked by grep).

**Line 10**
- `publish_skill` is `none` or must match `RE_SKILL`. The default is `pr-submit`. Anything else raises `E-ITER-CONFIG-INVALID` (`config.py:534-547`).
- `RE_SKILL` is `^[a-z][a-z0-9-]{0,63}$` (`config.py:42`).
- The token and placeholder scans cover every string value, not dictionary keys, and raise the same code (`config.py:224-229`).
- `RE_PLACEHOLDER` matches angle-bracket text, `CHANGE[-_ ]?ME`, `REPLACE[-_ ]?ME` and `\bTODO\b`, ignoring case. `todo` and `change-me` therefore match `RE_SKILL` and are still refused (`config.py:47-49`).
- `publish_monitor` must be an integer from 0 to 3 (booleans refused), default 3 (`config.py:548-550`).
- Nothing outside `config.py` reads `publish_skill` or `publish_monitor` (grep).

**Line 11**
- `parse_line` accepts `no-publish` after any `without` part and before any `accept-findings` part (`brief.py:482-513`).
- `_ruling_approve` writes `"no_publish": "yes" if parsed["no_publish"] else "no"` (`iterplan.py:2336`).
- The only code mentions of `no_publish` are `brief.py` (the parser), `iterplan.py:2336,2348` (the write and the result line) and the `tsv-schemas.json` schema, so nothing reads the value.

**Line 12**
- `escalations()` emits `f"wave {n} is not built: ..."` for each wave in `unbuilt_waves(run)` (`closeout.py:250-256`).
- `outcome_of` returns `stopped` if a stop is set, else `partial` if there are items, else `complete` (`closeout.py:260-261`).
- With a stop, items are `[]` (`closeout.py:280`).
- A stop comes from `--stop <code>` (`forced`) or from the stopped state of the run (`closeout.py:132-136`).
- `_status` handles the wait codes and the no-block codes first (`iterplan.py:2503-2512`). Other codes reach `values_for`.

## Not verified

- Line 9, "The fourth wait (the publication hand-off)". `error-codes.json` has three `exit: 5` codes, and the approval wait is a separate `DECISION NEEDED` line (`iterplan.py:2203`). The count of four comes from `SKILL.md`, which is not on my list.
- Line 11, the design sentences "calls, with the `Skill` tool, only the skill..." and "With `publish_skill` set to `none` it calls nothing". There is no code to compare against.
- Line 10, "nothing uses them yet". The two keys are mapped to wave 12 in `vocabulary.json:435-436` and so enter the wave 12 and 13 config slices (`state.py:296-314`). I found no receipt that carries those waves, so I found no effect, but I did not trace every path.
- I did not read `rulings.py`, `planrecord.py`, `render.py`, `keys.py` or `gh.py` in full. This means I did not check whether `rulings.add` can refuse a `config-change` row, which would end the call before the line in the amend step.
- I did not read `tsv-schemas.json` beyond the grep hit.

Files read: `refs/publish.md`, `scripts/iterplan.py`, `scripts/lib/closeout.py`, `state.py`, `config.py`, `intake.py`, `tables.py`, `brief.py`, `data/vocabulary.json`, `data/error-codes.json` (by grep only), `templates/record.md`.
