pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 4: Report the coverage numbers and the verdict on the bounded file scan

Acceptance criteria:
- `summary.md` holds the per-form and per-route table, the precision and recall figures, the T8 flag share, the hash comparison result and the verdict line.
- Every observed form has a named capture route or an entry in a "failed criteria" list; there is no exemption list.
- The proof is reported as blocked (not passed) if a prefix hash changed.

Steps:
1. Restore the four files: `git restore --source=9d274266931b36279db5cb6c6654f0d6dd72b93b --worktree -- .dev/issues/1298/coverage/baseline.py .dev/issues/1298/coverage/baseline-results.json .dev/issues/1298/coverage/summary.py .dev/issues/1298/coverage/summary.md`.
2. In /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/issues/1298/coverage/baseline.py, change `slim` to return the parsed record unchanged when it is an assistant or user record with a uuid, and `None` otherwise. That drops the 400, 6,000 and 1,500 character cuts and the input-key whitelist. In the T8 line (file line 174), drop both `[-2500:]` and `[:6000]`.
3. In baseline.py, store a full source text for T8 on each labelled ask, and run T8 on that text instead of what `detect_asks` returned:
   - marker: the whole text of the record;
   - selection: every question, option label and option description;
   - dispatch: the whole command (the `--question` value and the `--options` value);
   - file ask: the full `Write` content (or the Edit `new_string`);
   - unmarked chat: the full message text.
   Write one sentence in summary.md section 6 that says this text rule.
4. In baseline.py, count dropped options per returned ask, keyed by record uuid and form:
   - selection: the number of source options that have a string label, against `len(a.options)`;
   - dispatch: an option is lost when the command holds a non-empty `--options` value (read with `shlex.split`, falling back to a regex when that fails) and `a.options` is empty. The review expects 2 of 8 (ffd72d82 and 59b9328f).
   - marker: options written in the marker body are carried whole (asks.py:136). Count the marker asks whose record has more non-empty text blocks after the block that holds the marker. Print that count in the cell with the reason "text outside the body, no option shape", and do not count it as dropped.
   - Required fields: count the reported asks whose source text has a `Category:`, `Evidence:` or `Recommend:` line. `AskEvidence` has no field for any of these (models.py:223-232), so each such ask has dropped them. A measured 0 is a valid result.
5. In baseline.py, for each log, open it read-only. Import `_read_backward`, `_tail_from_bytes` and `TRANSCRIPT_TAIL` from `superclaude.cli.sweep.probes`. If the boundary is larger than `TRANSCRIPT_TAIL`, call `_read_backward(handle, boundary)`; otherwise read the first `boundary` bytes and set complete to True. Then call `_tail_from_bytes(Path(path), data, complete, mtime)`. Record `tail_complete`, `ask_coverage_unknown`, the uuids in the tail and the record uuids of `tail.asks`. Count a miss for each settled-open ask of the marker, selection or dispatch form whose record lies before the tail start while `ask_coverage_unknown` is False. List separately the logs that hit the 32 MiB scan cap. Things that cannot be measured from logs go into the reason table: the sweep's time budget stop, retries when a log grows during a read, and the Orca join and stale-row exclusion (`ask_coverage_excluded`).
6. In /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/issues/1298/coverage/summary.py:
   - Add the columns "dropped option or field" and "coverage claimed complete but incomplete" to the section 2 and section 3 tables. Change the two section 4 rows from "not measured" to their counts. Add the failed-criteria lines from the T4.AC2 row above.
   - Add a `REASONS` dict. Print every "-", "not measured" or "not measurable" cell, and every 0 that is 0 because of a rule rather than a count, through a helper that adds a reason code, for example "- (r3)". Examples: no reported ask, so no merge can occur; the heuristic skips messages that have a marker.
   - Generate section 9 (limits) and a new section 10 (measurement audit) from the same table. Section 10 lists three things: each miss kind of miss-definition.md and of plan line 36 (not reported, dropped option, dropped field, both merge directions, invented, both settle directions, incomplete coverage, grouping lost), marked measured or not measurable with its reason; each cut left in baseline.py or summary.py (only the `[:8]` id display should remain); and each 0, "-" or "not measured" cell with its reason code.
   - Replace the assert at the old line 6849 with these checks: every "-", "not measured" or "not measurable" table cell carries a reason code that is in `REASONS`; no `[:<digits>]` or `[-<digits>:]` cut appears in baseline.py other than the `[:8]` id display (summary.py reads its own source and baseline.py's to check this).
7. Run `uv run --no-project python -I .dev/issues/1298/coverage/baseline.py`, then the same for summary.py. Check five things: the dispatch dropped-option count is 2 (ffd72d82 and 59b9328f); file-ask T8 is 9 of 9; section 1 still reads PASSED with `prefix_changed=0`; every section 10 entry is either measured or carries a reason; and a Grep of both scripts for `\[:\d|\[-\d` finds only the `[:8]` id display.

differs-by: Remove the `slim` cutting layer entirely and compute every miss kind with the sweep's own code on whole records: `detect_asks`, plus the probe's own tail reader for coverage. Then summary.py generates an audit section and asserts that every 0, "-" or "not measured" cell carries a reason code. Earlier attempts each added one more hand-picked column on top of cut records.
