sha256 of the file the reader was given: 2569283b8287b2b66dec3b417c13a900c689054b72558528b3809e4e166818f9
reader prompt: ./artifacts/reader-prompts/final-select-read-1.md

Result: no disagreement of type A or O found. Four wording points (N).

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. "a row that breaks one of these fails the accounting" (line 33). One of the three listed conditions is "a second pass changes nothing"; the code checks that against the whole selection, not against any row (selection.py:277, `decide(inp) != rows`). The other two are per-row checks (selection.py:270-276). No reader would act differently.
2. "`dependency` (the session)" and "the session with a cited source" (line 39). The code takes `session` only when `--by` is absent (rulings.py:247). Any configured person is accepted for a kind that is not approver-only (rulings.py:248-249). A "cited source" only has to be non-empty, except when the approver records it, which needs quoted words (rulings.py:243-259). Matches `ruling_kinds_session` and `ruling_kinds_approver_or_cited` in data/vocabulary.json.
3. "has the form of a story key such as `ABC-12`" (line 5). The filter is `KEY = [A-Z][A-Z0-9]{1,7}-[1-9][0-9]*` (selection.py:31); `keys.RE_KEY` caps the number at 9 digits (keys.py:13). A 10-digit token passes the filter but is not a display key; it matches no selection row, so rule 16 ignores it (selection.py:246). No behaviour change.
4. "exited 2 or 4" (line 3). `select` can only exit 0, 1, 2 or 4. A receipt for exit 3 or 5 would also carry no wave (iterplan.py:291), but `select` cannot produce those.

## What held (shortened by the worker)

Opening paragraph and Ends when; facts and prerequisites; reason lists (select_reasons_in 5, select_reasons_out 15); rules 1 to 16 against first_rules and the rule 15 and 16 passes (selection.py:113-257); guarantees; rulings paragraph (vocabulary lists, exit 4 without approver quote, person under wave 6 only, answer under wave 5 and unread, iteration_moves, writeplan.py move rows, Status over Backlog); Stops: E-ITER-RUN-LOCKED, E-ITER-OVERWRITE-REFUSED, E-ITER-RUN-NOT-FOUND (missing run or state.json, config.lock.json missing or invalid JSON or invalid UTF-8, missing facts.json, safe_join), E-ITER-CONFIG-INVALID, E-ITER-USAGE (missing or empty --run, unknown option incl. --rebuild, option without value, extra word, unique-prefix abbreviation), usage stops before open_run, --help exit 0, TablesError and KeysError reported as E-ITER-USAGE exit 1, key parsing of ongoing.tsv only with a snapshot and of manifest.tsv always, the uncaught Python errors (missing manifest.tsv or keys.tsv, invalid JSON facts.json state.json run.lock, bad snapshot JSON files, KeyError on a bad iteration-fit, a bad receipt file read first by ends_4 before any output, with the no-pairs exception reading receipts first in write_receipt through rebuild_state after the ITERPLAN line and record line), the could-not-log line covers KNOWN_ERRORS + OSError and returns exit_code or 1, files found by glob and the three snapshot JSON files are not path-checked.

## Not verified (by the reader)

- themes.parse_dependencies EDGE_KINDS (whether `hard` is a valid buckets.md edge kind); only the emitting code (themes.py:131-171) was read.
- How snapshot.ongoing_rows builds the pull_requests column beyond the `closes:N` and `names:N` format (snapshot.py:480-481).
- The live/plan-facts.tsv writer beyond two board constants (live.py:33-34).
- The ends_4 helpers (links_repeat_safe, ledger_gate); the wave-4 end condition beyond the no-pairs shortcut.
- mapcheck.py beyond map_2 (it reads a story missing from keys.tsv as open, agreeing with the text's MAP-2 remark); cards.py beyond parse_cards; planrecord.py.
- The gate label G6 (SKILL.md:95 consistent); the gate definitions.
