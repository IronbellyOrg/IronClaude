sha256 of the file the reader was given: 69b9a7075bf2d813b2a60e7ec7e25729bb51a2717274adef3efdc717852d8fee
reader prompt: ./artifacts/reader-prompts/apply-read-5.md

**Disagreements (A and O)**

1. **A, line 31: "`apply` writes it on every approved run."**
   - Code: `approved_run` calls `write_restricted` at apply.py:1093, after `reader.board()` (apply.py:1079) and after `count_rule` (apply.py:1092). `count_rule` calls `reader.board(fresh=True)` at apply.py:998.
   - Neither board read is inside a catch. `Reader.board` goes through `snapshot.read_board` (snapshot.py:104-122), then `g.graphql`, then `Gh.read`, which raises `GhError` `E-ITER-GH-READ` with exit 3 after three failed tries (gh.py:311-315).
   - `_apply` catches only `BriefError` and `QaRefused` (iterplan.py:2392). The error falls through to `_main`'s `KNOWN_ERRORS` handler (iterplan.py:406-407) and the run exits 3.
   - In that case `restricted-writes.md` is not written. When the failing read is `count_rule`'s, rows have already been written to GitHub.
   - The text lists only exit 0 and exit 1 for `apply`, and step 3 puts the exit 3 only on the account and Project reads before any write. This is also an omission in "Counts and exit codes".

2. **O, COMPLETE-CLAIMING, line 19 (step 4): "Two checks come before this one: a closed issue gives `skipped-closed`, and an issue approved since planning gives `drift` for a watcher piece and for the approved row."**
   - Omitted: a watcher piece also gets `drift` when the Approved value cannot be read (`unknown`), with the detail "the approval cannot be read, so the issue counts as approved" (apply.py:713-719, via `approved_since_planning` at apply.py:702).
   - The text states the unreadable-approval case only for the `approved` row (line 11 and line 25), not for the three watcher pieces.
   - Omitted in this sentence: the exception for a story whose own `approved` row is `verified`. Its watcher pieces skip the drift check (apply.py:708-709, `approved_here`), and its `approved` row is read again instead (apply.py:477-488). Line 10 states this separately, so it is covered elsewhere. The unreadable-approval case for watcher pieces is not.

**Notes (N)**

- **N, line 25, timeout wording.** The text lists "a deadline", "an unexpected end of file", "an unknown host" and "an unreachable network". The pattern at apply.py:298-301 matches only the literal strings "deadline exceeded", "unexpected eof", "no such host" and "network is unreachable". "A timeout" matches `time[sd]? ?out`, and the connection words match as written. The wording is looser than the match.
- **N, line 25, "for `assignee-add` the read-back alone then counts".** Code: only when the timed-out call also left no answer to read (apply.py:823-829, `timed_out and told is None`). A timed-out call whose answer lacks the login ends `failed`.
- **N, line 10.** The quoted detail "an earlier run settled this row and the value has changed since" is the first part of the real detail, which continues "; it is not written again" (apply.py:447).
- **N, line 11, "at least one whole second has passed".** The guard compares whole-second counts: `int(clock) - int(label_time) >= 1` (gh.py:702). A label added at x.9 s passes at (x+1).0 s. The parenthetical "wait for the next whole second" matches this. Only the opening phrase is loose.
- **N, line 9, "any other value that is not the planned one is `drift`".** For `board-add`, `trigger-label` and `assignee-remove`, `Reader.current` returns only the planned or plan-time value (apply.py:172-189). No third value exists for those kinds, so the sentence is true but empty for them.

**What I compared and found equal**

- **Line 7.** The eight kinds equal `EXECUTED` (apply.py:284-294). The blocked-by refusal is `E-ITER-KIND-NOT-APPROVED`, raised only in `check_approved` (apply.py:88-94).
- **Line 8.** The live-read checks match: `live.stale_reason`, `qa.plan_stale` and `read_at > approval time`, all `E-ITER-LIVE-STALE` exit 4 (apply.py:69-84). The dry run makes none of them.
- **Line 8.** Each row's issue and value are read fresh before the write (apply.py:405, 423). A repeat apply changes none of the inputs `stale_reason` and `plan_stale` hash.
- **Line 9.** `decide` writes only when the current value equals `observed before` (apply.py:208-216).
- **Line 9.** The write-over exceptions match writeplan.py: the Status `("", "Backlog")` at writeplan.py:409, the `move` ruling's iteration row (writeplan.py:483-522) and the one-login `assignee-remove` ruling (writeplan.py:277-300, rulings.py:138-143).
- **Line 10, repeat runs.**
  - A previously settled row at another value gives `drift`, with the plan-time detail at apply.py:434-448 and the usual detail at apply.py:459-466.
  - The `approved` row read-again rule matches apply.py:477-488.
  - The watcher-piece rule matches `approved_here` (apply.py:693-700) and apply.py:449-458.
  - The third-run drift matches: `approved` already-correct is not `verified`, so `approved_here` is false and `approved_since_planning` returns drift. The verdict is `E-ITER-WRITE-DRIFT` exit 1 (apply.py:1050-1055), and `ends_11` fails (state.py:858-913).
  - The `approved` row after `already-correct` can be written again: it falls to `value != ""` and then the guard (apply.py:489-515).
- **Line 11, guard conditions.** Each condition matches `approved_refusals` (gh.py:661-755):
  - writer account and role, and the approval (current, not dropping `approved`);
  - the (a) rows, with `left-alone` accepted only when `blocks approved == "no"`;
  - (b) whole second; (c) not approved or unreadable; (d) approver rule `yes` and owner is not the writer;
  - (e) kind on; (f) blockers, hard prerequisites and the blocker read; (g) assignees exactly the owner.
- **Line 11, other `approved` row details.**
  - The 6 tries and 0.5 s wait are at apply.py:312-315, 569-581.
  - The guarded-function-only rule is at gh.py:557-564.
  - The refusal is journaled `failed` with the first refusal (apply.py:509-513).
  - The closed, inherited and restricted states match apply.py:407-415, 500-508 and `requires` (apply.py:384-393).
- **Line 12.** Journal `detail` goes through `untrusted_title` (journal.py:39). The apply log, dry run, restricted-writes and ready-check texts do the same. Observed and desired values are whitespace-folded by `_v` (apply.py:318-320, snapshot.py:57-59).
- **Line 16.** `stale_reason` digests the whole `rulings.tsv` and `map.json` (live.py:349-355, 416-428). `plan_stale` checks the cases listed: no ok receipt, changed inputs, the newest live read not among them, and a hand-changed plan file (qa.py:62-81).
- **Line 17.** The dry run's reads and its single output `apply-dry.md` match apply.py:231-271. The missing-plan stop is exit 1, status `failed`, with no code (iterplan.py:2372-2378).
- **Line 18.** The check order matches `check_approved` (apply.py:60-95), then `project_of` (apply.py:948-959). The error codes and exits match intake.py:147-193 and gh.py:311. The log is written only after `project_of` (apply.py:1066-1070).
- **Line 19.**
  - Rows dropped by the approval or switched off by the config are listed as "not run" (apply.py:103-114, 1072-1073).
  - The required-row rule and its states match `requires` (apply.py:384-393).
  - The exit-1 outcome matches `verdict`.
- **Line 20.**
  - The `judge` order (readycheck.py:146-194) matches the text, with `blocked` last (`own_skip_word` is "blocked").
  - The three left-to-a-person reasons match readycheck.py:345-357.
  - Only a `verified` row is judged.
- **Line 21.** The `ends_11` conditions match: a newest ok apply with an approval id, journal states, a newest ok ready-check, ready-check file mtime strictly newer than the journal, and a plan that is not stale. `status --final` has no `ends_11` requirement (closeout.py:478-490, 260-261, 222-257).
- **Line 25.**
  - The state definitions match `decide` and the `note` calls.
  - The 403/404 match uses `REFUSED`.
  - The four before-call `failed` cases match `_build` (apply.py:739-798).
  - The wrapper-refusal path is `execute` catching `GhError` (apply.py:395-402).
  - The after-call `failed` and `drift` rules, and the `assignee-add` and `assignee-remove` special cases, match `_landed` (apply.py:800-851).
  - The interrupted-run settling matches `resume` (apply.py:647-691), including `unknown` as `drift` for the `approved` row.
  - The journal is written by one module (journal.py, with the single caller at apply.py:361).
- **Line 29.** `count_rule` subtracts the cases listed, uses `selection.iteration_moves` for targets (selection.py:80-89), and lists each subtraction in the log (apply.py:972-1034).
- **Line 30.**
  - The exit rules and the `E-ITER-WRITE-FAILED` / `E-ITER-WRITE-DRIFT` logic match `verdict`.
  - The `ready-check` exit 1 and its message match iterplan.py:2416-2445. A `blocked` story is in the skipped list.
- **Line 35.**
  - `build handoffs`, `check handoffs` (wave 8), `publish-prep` (wave 12), `prepare place` and `prs` (no wave) are in `ALL_VERBS` and not registered; `not_built` prints `not-built` and returns 2 (iterplan.py:110-116, 320-338).
  - `pull --refresh` exits 2 (iterplan.py:674-676), and so does `pairs --new` (iterplan.py:1237-1243).
  - The `handoffs` and `refresh` targets of `prepare qa` and `check qa` come back `not-built` with exit 2 (qa.py:55-59, vocabulary.json `review_targets_unbuilt`).
  - The blocked-by kinds are off (vocabulary.json `write_kinds_default_off`).

**Not verified or not read**

- I did not verify "publication and messages" as the description of wave 12, or "wave R". The code gives only the wave numbers and `pairs --new`'s own message.
- I could not verify the watcher's or the claim's own behaviour that `readycheck.py` says it reproduces. I read only the code's side.
- I did not open tables.py, keys.py, planrecord.py, thresholds.json or the `write_calls` part of release-pieces.json. I grepped only the skip words, statuses and write order in release-pieces.json. I read only parts of state.py (plan hash inputs, `ends_11`, `next_wave`), closeout.py, qa.py, intake.py, review.py, snapshot.py and render.py, the sections the text names.
- I did not open `.dev/` or `tests/`.
