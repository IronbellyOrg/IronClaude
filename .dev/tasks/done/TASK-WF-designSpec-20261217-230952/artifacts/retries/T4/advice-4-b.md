model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

T4.AC1: Attempt 3 cut every tool-input string to 6,000 characters (attempt-3.diff:6142) and cut the T8 text again (attempt-3.diff:6258). The long `Write` of cdd3b4b2 therefore printed 8 of 9 file asks and a total of 53 (attempt-3.diff:6421-6422, review-3.md:8). The same `slim` function also cut user text to 400 characters (attempt-3.diff:6128) and tool results to 1,500 (attempt-3.diff:6147-6149). The second cap matters because the dispatch detector reads result text to decide whether an ask was answered (asks.py:283-291), and no table names either cap. Option loss and incomplete coverage were written as "not measured" in section 4 only (attempt-3.diff:6355, attempt-3.diff:6357), and the column lists of sections 2 and 3 have no place for them (attempt-3.diff:6321, attempt-3.diff:6337). Both are measurable on this tree. `_dispatch_asks` builds each ask from `--question` alone (asks.py:311-324) and `options` defaults to empty (models.py:226). The required-field part is also countable, because AskEvidence has no category, evidence or recommendation field (models.py:223-232). For coverage, the tail record already carries `tail_complete` and `ask_coverage_unknown` (models.py:244-252), driven by `has_human_reply` (asks.py:329-335). The root cause is that summary.py typed these status texts by hand (attempt-3.diff:6699, attempt-3.diff:6701), so nothing forced a measurement before a cell was printed. change: baseline.py drops every character cap and writes a ledger (one row for each miss kind, form and route, holding either a count or a "cannot be measured because ..." reason, plus a list of every text window used). It measures dropped options and fields against the logged command and tool input, and measures coverage by running the sweep probe's own backward read on in-memory frozen prefixes. summary.py builds its columns and cells only from that ledger.

T4.AC2: Attempt 3 met it (review-3.md:5). But its failed-criteria list is typed out by hand (attempt-3.diff:6437-6446), so a newly measured miss, such as the 2 dispatch asks that lose their options (review-3.md:7), would not appear there. change: generate the capture route of each form, and every failed-criteria entry, from the ledger's non-zero miss cells for that form. Keep the no-exemption wording.

T4.AC3: Attempt 3 met it (review-3.md:6). The new probe step must not weaken it. change: keep summary.py's blocked-if-changed rule. Make the hash comparison the ledger's first entry. If any prefix hash changed, baseline.py writes the proof as blocked and measures nothing else. The probe step reads only the in-memory bytes up to the frozen boundary and never opens a log a second time.

differs-by: Measure first, print second. baseline.py, with no character caps, produces one ledger of every miss kind for every form and route (each a count or a stated reason it cannot be measured). It gets the option, field and coverage kinds by running the product's own code (the logged `--options` against AskEvidence, and the probe's `_read_backward`/`_tail_from_bytes` on frozen prefixes). summary.py refuses to write any cell the ledger does not back.

Steps:
1. Restore the four files: `git restore --source=9d274266931b36279db5cb6c6654f0d6dd72b93b --worktree -- .dev/issues/1298/coverage/baseline.py .dev/issues/1298/coverage/baseline-results.json .dev/issues/1298/coverage/summary.py .dev/issues/1298/coverage/summary.md`
2. In baseline.py, remove all three caps in `slim` (the 6,000, 400 and 1,500 cuts) and the `[:6000]` in the `t8_rec` line. Keep only the type and uuid filter. While splitting `data` on newlines, store each record's end byte offset.
3. Run the hash comparison before anything else. If any prefix hash differs, write `{"proof": "blocked", ...}` and stop.
4. T8 source rules:
   - File asks: the full `Write` content. Assert that the measured text length equals the source length for every `Write` ask (cdd3b4b2 is 16,469 characters).
   - Unmarked chat: keep the 2,500-character tail, but record it in the ledger's `windows` list with its reason.
   - Dispatch asks: keep the returned question. Add a ledger row "T8 over the logged `--options` of asks that lost them" with its own count.
5. Dropped option or field, for each reported ask. Compare the source record with the AskEvidence that `detect_asks` returned:
   - Dispatch: parse the command with `shlex.split`. If that fails, fall back to the regex `--options(?:\s+|=)(?:'([^']*)'|"([^"]*)"|(\S+))`. A non-empty `--options` with `a.options == ()` counts as a dropped option. Count every other `--flag` that is not carried, per flag name. Count any shlex `--question` value that differs from `a.question`.
   - Selection: count options with a non-dict entry or non-string label (both skipped at asks.py:190-191), and `header` keys, which are never carried.
   - Marker: options are lines of the body (asks.py:136), so the count is 0 with that reason.
   - New-format fields: search each labelled ask's source text for `^(Category|Evidence|Recommendation)\s*:` (case-insensitive). Every hit counts as dropped, since AskEvidence has no such field. If there are no hits, the ledger states the search that was run.
   - Assert that ffd72d82 and 59b9328f are in the dropped-option set (2 of 8, review-3.md:7). If they are not, stop and report. Do not tune the check.
6. Incomplete coverage. Use `from superclaude.cli.sweep import probes as P`. Simulate at each labelled ask's exchange end (the byte end of the record just before the next person's reply, or the boundary) and at each log's boundary:
   - Set `prefix = data[:end]`.
   - If `len(prefix) > P.TRANSCRIPT_TAIL`, run `buf, complete = P._read_backward(io.BytesIO(prefix), len(prefix))`. Otherwise use `buf, complete = prefix, True`.
   - Run `tail = P._tail_from_bytes(Path(path), buf, complete, datetime.now(timezone.utc))`.
   - Record bytes read, `tail_complete`, `ask_coverage_unknown`, whether the ask's uuid is among the parsed tail records, and whether it is in `tail.asks`.
   - A miss is an ask whose record lies outside the read bytes while `ask_coverage_unknown` is False.
   - Ledger "cannot be measured because" reasons: real sweep run times are not in the logs; the time-budget stop and the re-read of a growing file depend on a live run.
7. Write `ledger` (a list of `{kind, form, route, value | null, reason, source}` for every kind in miss-definition.md, for every form and route) and `windows` (chat tail 2,500, heuristic last 3 lines, TRANSCRIPT_TAIL/CHUNK/SCAN_CAP, none other) into baseline-results.json. Assert full coverage of kind, form and route.
8. summary.py:
   - Build the miss columns of sections 2 and 3, the rows of section 4 and the failed-criteria list from `ledger`. This adds dropped-option, dropped-field and incomplete-coverage columns.
   - A null cell prints `n/m` with a footnote holding the ledger reason.
   - Print a "Cuts and windows" section from `windows`, and state the T8 text source per form from the ledger.
   - Before writing, raise if any cell has no ledger row, or if "not measured", `-` or `n/m` would appear without a reason.
9. Run `uv run --no-project python -I .dev/issues/1298/coverage/baseline.py`, then summary.py. If importing probes fails without the project environment, use `uv run python`.
10. Check the output: hash 50 of 50; T8 file asks 9 of 9 and total 54 of 233 (review-3.md:8); dispatch dropped options 2 of 8; a dispatch failed-criteria entry for them; every "n/m" footnoted. If a number differs from these expectations, report it rather than adjusting the method.

I did not check whether `probes` imports cleanly under `--no-project`, or whether removing the 400- and 1,500-character caps changes any `detect_asks` result. Compare the new results file with attempt 3's before trusting the other numbers.
