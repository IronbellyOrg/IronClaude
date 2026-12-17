sha256 of the file the reader was given: SKILL.md b796ef986b4b9e1860404a98e326555f8f294f13ddabe9971793991b2b399321; error-codes.json 92aa3c375f113afad7eb5e3ca37a92e2416553f1a024a67a310994213f26e42d
reader prompt: ./artifacts/reader-prompts/final-skill-C-read-1.md

Region C read of SKILL.md (everything outside the 38-row error table): one omission found, no wrong statement found.

All paths below are under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/.

DISAGREEMENTS (A and O)

O1 (COMPLETE-CLAIMING, low to medium). Rules, the `ruling approve` bullet, text: "a plan that is stale (`E-ITER-LIVE-STALE`: a later live read or ruling made it so, or there is no live read, or the write plan is missing, was edited by hand or is no longer what the last `plan-writes` made)".
Code: scripts/lib/live.py:416-428 (`stale_reason` compares a digest of `plan/map.json` AND `rulings.tsv` with the newest live read, live.py:349-355). It is called by `ruling approve` at scripts/iterplan.py:2281-2286 as `live.stale_reason(run) or qa.plan_stale(run)`. scripts/lib/qa.py:62-81 (`plan_stale`) adds: a changed input file of the last ok `plan-writes`, a newer live read that `plan-writes` did not read, and a changed `apply-plan.tsv`.
Wrong: the list after the colon names the live read and the rulings but never the map. A `build map` rerun after the newest live read makes the plan stale with "map changed after the last live read: run live again" (live.py:424-425), and the sentence does not say so. The same cause appears in `brief` (iterplan.py:2134) and `check_approved` (apply.py:69).

NOTES (N, wording only)

N1. Rules bullet 2: "Run every step as ... `<verb> --run <run dir> --session <id>`". `intake` for a new run and `status --stop <code>` without a run take no `--run` (iterplan.py:643 `needs_run=False`, iterplan.py:2513-2523, iterplan.py:2551). The Inputs table already shows `intake` without `--run`, so no condition changes for a reader.
N2. Intro, "five actors": the "fresh reviewer" is started as an `iterplan-worker` like the others (iterplan.py:1942-1975, worker id `qa-<target>-r<n>`). The text lists "a review report" among the worker outputs and also names the reviewer as a separate actor. The count of five is the text's own grouping.
N3. Term `<checkout>`: `--root` also feeds `brief` (iterplan.py:2101-2106, `brief.Read(... ctx.args.root)`), which reads the worker agent's model line. The text says it only tells the driver where to look for the project copy of the agent.
N4. Term `<run dir>`: "(a path with a space, a quote or an equals sign is printed in double quotes)". `fmt_value` (iterplan.py:208-212) also quotes an empty value and any whitespace character, and the message values it quotes are not paths. This is accurate for the verbs it names.

WHAT HELD (compared with the code and equal)

Frontmatter and intro
- The waves the version runs (0 to 7, the review, live check, brief, `apply --approved`, `ready-check`, close).
- "never writes over a value already set": exceptions are the `move` Iteration (writeplan.py:483-522) and the `assignee-remove` login (writeplan.py:277-300); `Backlog` counts as not set only for Status (writeplan.py:409).
- `Approved` is written only by `set_approved` after the account and role check (gh.py:758-774, 661-671).
- Run folder, run root and pointer folder writes (state.py:119-151, workers.py:60-68).
- Publish and ClickUp skills come only from config fields, each with a default in config.py (lines 23-24, 528-575).

Inputs table and Terms
- `status --run` result line carries `wave=` and `next=` and writes `status/<stamp>.md` that says where the run resumes (iterplan.py:2538-2548, closeout.py:408-459).
- `worker --take-over`: moves the lock, abandons `started` jobs, restores stubs from the wave backup, and with no HOME stops with `E-ITER-WORKER-STALLED` after the lock has moved (iterplan.py:839-847, state.py:195-201, workers.py:51-57, 599-616).
- `intake --run --amend` (iterplan.py:533-641).
- `DEFAULT_RUN_ROOT` value (config.py:21).
- `--session` default order (iterplan.py:240-242).
- `--root` defaults to the current folder; project copy used only if byte-identical to the user copy or the shipped copy; any other project copy stops the wave; the guard is always the user's own hooks folder (workers.py:131-213).
- The five verbs with no handler are exactly `prepare place`, `build handoffs`, `check handoffs`, `publish-prep`, `prs` (ALL_VERBS against the `register` calls), and they print only `message=` (iterplan.py:320-338).
- The not-built forms of built verbs get `run=` and `dir=` after the message: `pull --refresh` (iterplan.py:672-676), `pairs --new` (1237-1244), `--target handoffs` or `refresh` of `prepare qa` and `check qa` (1876-1880, 2013-2017, qa.py:55-59).
- Every built verb with a run prints `dir=` (iterplan.py:410-416).
- The `apply --approved` line puts a row count in `run=` after the rows are reached, and the run name on a refused call (apply.py:1095-1104, iterplan.py:2394-2401, 2109-2120).
- `<run-id>` is the folder name (state.py:81-82).
- `Run` expands a leading `~` (state.py:79-82).

Rules
- Exit codes 0 to 5 as used by the verbs; one `ITERPLAN` line, `DECISION NEEDED:` line, result block after it, `ruling list` rows before it (iterplan.py:215-227, 494-503).
- The two-test rule for a second worker failure: `failed_jobs_stall` (workers.py:589-596), `register_worker` (workers.py:371-374), and `check_qa` with `worker_ids_for` counted in any state (iterplan.py:2055-2060, workers.py:636-642). `prepare qa` rerun and `reset_wave` create the second id (iterplan.py:1942-1943, 1963-1964, workers.py:619-633). `workers.stalled` marks no stop (workers.py:47-48; only `check_install` sets `stopped`, state.py:696).
- Stub first line `Status: incomplete`, only checker verbs flip it, `status --final` flips `record.md` (closeout.py:478-490). Built-whole templates carry no `Status:` line (grep of templates: only the five class A files have one).
- `ruling approve` refusals: NOT-APPROVER, relay without name, `--relayed-by` on chat, `--at` through `fromisoformat` with `Z` mapped to UTC, exact line, other run, `accept-findings` token, old plan code, missing or old brief, stale plan, unresolved strict row (REVIEW-CAP wait), review not passed with the accept-all-open-Decision-rows exception (iterplan.py:2242-2338, brief.py:454-519, review.py:365-412).
- A naive `--at` passes that check and then `apply --approved` compares it with an aware time: `_time(row["time"])` against the live read time at apply.py:74-79; `_apply` catches only `BriefError` and `QaRefused` and `KNOWN_ERRORS` has no `TypeError` (iterplan.py:61-71, 2392). So the uncaught error with no `ITERPLAN` line is real.
- The resume bullet: receipts exist for waves 0 to 7, 10 and 11 only (no verb has wave 8, 9, 12 or 13: `prepare qa`, `check qa`, `status` register with `None`); `ends_8`, `ends_12` by record line, `ends_9` by ledger gate, `ends_13` by `record.md` and `result.md` (state.py:842-924). `close` releases the lock; `hold` needs it; `status` needs no run (iterplan.py:2551).

Files table (compared both ways with the folder)
- 16 refs, 29 lib files with `__init__.py`, `iterplan.py`, 6 data files, 18 template files: all named, none missing (the `__pycache__` folders are not files of the skill).
- Class A files are the five with `Status: incomplete`; prompts use `@@NAME@@` (cards.py:149-152).
- `journal.py` is the only writer of `apply-journal.tsv` (journal.py:3, 42); `ReadOnly` limits `ready-check` to reads (readycheck.py:93-99).
- Wave 11 run files and their writers (apply.py:270, 275-280, 945; iterplan.py:2410-2411; readycheck.py:386).
- Status report written for each `status` call that exits 0 with a run (iterplan.py:2503-2537).
- "38 error codes": 38 entries in error-codes.json.

Waves table
- Wave 0 cell matches `gather` (intake.py:454-583).
- Wave 1 cell matches `ends_1` (state.py:782-789) and `pull` (iterplan.py:672-710).
- Waves 2, 3 (themes.py:205-305: all the listed rules; edge ends are checked against the keys of the run, `known`, and theme rows against the manifest), 4 (state.py:809-827), 5, 6, 7 match their `ends_n`.
- Wave 9: `loop_hash` is config slice at wave 10 plus `live/plan-facts.tsv` plus `keys.tsv` (qa.py:89-99); PASS, no unresolved strict row, subject unchanged, deferred rows give accepted-at-cap (review.py:294-326).
- Wave 10 (state.py:850-855).
- Wave 11 (state.py:858-913: newest `apply` receipt with an approval, journal states, config-off and `without` kinds, `ready-check` ok and strictly newer than the journal, no journal only when no rows run, plan not stale).
- Wave 13 (state.py:920-924).
- Waves 8 and 12 end on the record line (vocabulary.json `unbuilt_waves` is [8, 12]).
- "The code defines no G4": only G5, G8, G10 and G12 appear, all in docstrings (iterplan.py:1656, review.py:324, brief.py:207).
- `live` and `plan-writes` before the review: the candidate is PLAN.md plus apply-plan.tsv and `plan_stale` needs an ok `plan-writes` (qa.py:62-81, 144-155).
- The unbuilt-wave line makes wave 13 report `partial` (closeout.py:222-257, 260-261).

Four waits
- Branch role wait with one explanation line per role (intake.py:586-592, branches.py:45-54).
- Review cap wait raised by `prepare qa` at the cap (default 3, ledger.py:63-64) or ESCALATE, and by `brief`, `ruling approve` and `apply --approved` through `refuse_while_blocking` (qa.py:120-140, review.py:399-411).
- Approval wait line (iterplan.py:2194-2205).
- No other verb exits 5 (grep), except `status --stop <wait code>` which re-prints the same two codes (iterplan.py:2504-2506).

Return contract
- Nine keys in order, `outcome` values, no block for USAGE, NOT-A-PERSON-SESSION and the two exit-5 codes (closeout.py:30-72, iterplan.py:2503-2548).

Will Do and Will Not Do
- `apply --approved` refusals in the parenthesis: no approval row, blocked-by kinds, plan changed, unresolved strict row as a wait, writer account, Project not the intake one (apply.py:60-95, 948-959).
- A live read strictly later than the approval (apply.py:79).
- `ready-check` judges only `verified` `approved` rows, leaves `already-correct` to a person, flags an open or unreadable blocker (readycheck.py:146-194, 342-365).
- The Approved conditions (a) to (g) plus account, role and approval order are exactly gh.py:661-755, and the "not complete" extras (closed issue apply.py:407-415, restricted 502-508, required row 500-501, earlier run 477-488) are in apply.py.
- No Orca, git or pull-request call in the scripts (gh.py:122, 407 refuse `orca`; grep found no `git` call).
- Result block on every stop except usage, worker start and wait (closeout.py:70-72).

NOT VERIFIED
- The worker guard script and the `iterplan-worker` agent file (the "guard refuses any path that starts with ~" claim rests on the code comment at state.py:80).
- Whether a `Task` call may carry a `model` parameter and what the prompt `Read <run dir>/prompts/<worker id>.md` does (agent behaviour, not code in scope).
- The `refs/*.md` pointers (`refs/cards.md` "cards path", `refs/review.md` "review path") and the existence of the comparing test (not opened, as instructed).
- The command file's relative `run_root` rule and the `--config` with `--resume` refusal exist only as command text (iteration-plan.md:36, 92); the driver does not check them.
- I did not read themes of `selection.py`, `assignment.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `snapshot.py` in full, `keys.py`, `tables.py`, `links.py`, `cards.py` beyond the greps above, because the region's wave cells for waves 1, 2, 5, 6 and 7 are stated as "ended ok" of the named verb and I compared them with the `ends_n` and verb result code, not with each internal rule.

| Status | Result |
|---|---|
| DONE | Read the region against the code; one omission (O1), four wording notes, the rest held. |
| NEXT | None from me. |
