# Result of the I-2d build run: iteration planning skill, every ref row and sentence read against the code by a second reader

Status: complete (the run was resumed once after a workspace restart; this file covers both parts).

## Where it is

- Branch `clayphi/iteration-plan-build-i2` in the worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2`. The base head is `2d8b6c667` (I-2c). The work is one new commit (`cd46219d0`) on top of it, pushed with a normal push (no pull request, as the brief says).
- Plan package: `.dev/tasks/to-do/TASK-WF-buildI2DRequest-20261215-165542/` (17 tasks; its ledger is `progress.md`, task notes and review files are under `artifacts/retries/`, the gate logs are `artifacts/t17-*.log`). Request: `.dev/brainstorms/20261209-iteration-planning-skill/build-i2d-request.md`.
- Ledger of the independent reads: `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md` (a section per ref and one for `SKILL.md`, the command and the user guide). Mutation probe: `.dev/brainstorms/20261209-iteration-planning-skill/probe-i2d/` (`probe.py` and `probe-output.log`).
- No code file outside `tests/` changed. No live GitHub or ClickUp call was made. Nothing under `.claude/` is staged.

## What changed per ref, and the independent reads

Each read was a fresh `reflect-reviewer` agent (read only) that was given the file path, the code files and functions to read and one fixed task text, and never saw the edit notes, the verification tables or an earlier read. I re-read every cited code line myself and fixed what held. A count is the number of disagreements the reader reported (its notes are not counted). Detail per ref (text line, code line, what the text said, what the code does, what changed, what was left) is in `drift-sweep-i2d.md`. For `handoffs.md`, `publish.md` and `refresh.md` the earlier session's read 2 covered the three refs together; read 3 of each was a new agent that read one ref alone. For `SKILL.md` the file was split among four readers per round (error rows 1 to 17, rows 18 to 38, the other sentences, and the command with the user guide section); the counts are the sums.

| Ref | Reads (disagreements per read) | What changed |
|---|---|---|
| `refs/map.md` | 4, 4, 3 | row conditions of MAP-2, 6, 7, 10, 16, 17, 20, 21, 22; the "could not read the map" sentence; bare-number rewrite; sort fallbacks; largest task never merged; dependents counted per edge; start-line lane rule; the task id collision stop |
| `refs/select.md` | 5, 1, 3 | rules 3, 7, 12, 15, 16 (include, evidence, vertical bar wording, unknown access, last prerequisite); guarantees limited to issues still in; ruling sentence (approver words, `person`, `dependency` key form, `move` writes, `Backlog` not set) |
| `refs/assign.md` | 6, 3, 4 | `dependency` tag, ordering of rules 2, 4, 5, 6, approver words for `person`, `theme-owner`, the remedy for no owner, both files written only when every story has a candidate, stops |
| `refs/dependencies.md` | 6, 0 | merge-scope pair only without a cycle, self-wait, first source wins, cross-owner start check, what `live` reads, nine compared columns, issues opened since the snapshot |
| `refs/themes.md` | 4, 4, 2 | refusals of `check buckets` (file level and content), quiet and deadline and reset rules, `listed`, `other`, rank and row shape, cycle kinds, failed-check output, rebuild |
| `refs/links.md` | 5, 5, 0 | candidate pair signals and their cuts, slice rule, report failure modes, gate wording, no-pairs behaviour, preflight order, overwrite and rebuild after a review round, one-line adjustment, `E-ITER-GH-READ`, wave 4 stop list |
| `refs/review.md` | 7, 1, 1 | `prepare qa` order and refusals, full `check qa` refusal list, unreadable category, `brief` and `ruling approve` refusals and order, `accept-findings`, wave 9 end condition, staleness only after a PASS |
| `refs/cards.md` | 3, 0 | the whole `check cards` order and every card refusal, batching rule, deadline by key name, replacement and take-over rules, end-check order, preflight causes, input cuts, the empty-scope case |
| `refs/intake.md` | 1, 0 | `--config` wins, the config refusal list, auth, repository, project and identity file rules, approver rule (the writer must be a user) and watcher-ready conditions, run folder permissions, stop block text, default run root (now pinned, M10), `E-ITER-USAGE` causes |
| `refs/snapshot.md` | 0, 2, 2 | head branch rule, board spill rule, same-repository pull requests, `needs_route`, the wave 1 receipt, `E-ITER-RUN-NOT-FOUND` causes, the blocked-by read recorded as `unknown`. (Read 1 counted none; the QA review of the task found two of its notes were disagreements that matter, and they were fixed.) |
| `refs/apply.md` | 1, 1, 1 | `Backlog` as not set, repeat runs (first repeat only, third repeat drift), the guard's clock (waited for by `apply`) and failure naming, 403 and 404, timeouts (the exit codes and transport errors read as a timeout), failed-before-call cases, count rule target, verdict order, `ready-check` after a repeat run |
| `refs/approve.md` | 0 (one read) | unreadable and links rows at the cap, drift message, order of `brief` refusals, map change and plan code |
| `refs/handoffs.md` | 1, 0 (combined), 2 | plan hash covers `handoff/` (fence rule up to the next end line or the end of the file), the qa verbs of an unbuilt target, stopped, missing and lockless runs |
| `refs/publish.md` | 1, 0 (combined), 3 | wave 13 reports `partial` once the wave 12 line is in `record.md`, stopped runs, what gates a publish (the `no-publish` word; no answer step is stated) |
| `refs/refresh.md` | 2, 0 (combined), 4 | `live` and opened issues, the baseline file, what `live` needs, stale and unfinished waves, take-over, `status --final` and a stopped run, the refusals of `prepare qa` and `check qa` |
| `refs/return-contract.md` | 1, 0 | escalation list, board count mapping, `status --stop` exit codes and `next` texts, the ClickUp line, the wait sentence (now pinned, M15) |
| `SKILL.md` and `data/error-codes.json` | 31, 24, 21 (four readers per round) | wave and cause cells of many of the 38 error rows (caller conversions to exit 1 or exit 0, `status`, the `HOME` stop, hash tests for staleness, case-insensitive repository names, block printing), the ends-when cells of waves 0, 1, 3, 9 and 11, the `--at` check, writes outside the run folder, the take-over row, the approval and `apply --approved` refusals |
| command, user guide, design copies | in the three `SKILL.md` rounds | `--take-over`, `--status`, `--amend-config` (also its no-change case), relative `run_root`, the first iteration after today, run folder naming, the approval line parts, `Approved` set only through `apply --approved`, the installed-file stop, the by-wave error list of both design copies (nine rows and the `E-ITER-CYCLE` entry) |

The last read of `dependencies.md`, `links.md`, `cards.md`, `intake.md`, `approve.md` and `return-contract.md` reported no disagreement that matters. Every other ref, and `SKILL.md` with the command and the guide, reached the cap of three reads while the last read still reported disagreements; all of those that held were fixed, no read followed those fixes, and the ledger lists what is left after each last read (notes only).

## Tests strengthened

- The two mutations the verifier found uncaught are pinned: the default run root sentence of `refs/intake.md` (M10) and the "wait codes print no block" sentence of `refs/return-contract.md` (M15). Both are caught by the probe.
- Every condition added to a table cell or rule sentence has a named key phrase: `REF_PHRASES`, `SKILL_PHRASES`, `MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES` in `tests/skills/test_iteration_plan_protocol.py`, and `CORRECTED_SENTENCES`, `COMMAND_ONLY_SENTENCES`, `GUIDE_ONLY_SENTENCES` in `tests/commands/test_iteration_plan_command.py`. Each phrase has a paired negative (a parametrized test removes it from a copy and expects the check to fail).
- The wave cell of ten error rows is pinned by its own phrase (`| `E-ITER-REPO-RENAMED` | 0 |` and the like), because the QA review found that putting such a cell back to its old value in `SKILL.md` and `error-codes.json` together passed every test (the both-ways check only compares the two files).
- The probe (`probe-i2d/probe.py`) removes each added phrase, one per mutation, from a scratch copy of the skill folder in a private temporary folder outside the repository, runs the protocol test file and records the first failing test. Result: see "Test and lint output".

## Test and lint output

Logs are in `.dev/tasks/to-do/TASK-WF-buildI2DRequest-20261215-165542/artifacts/`.

- `make sync-dev` then `make verify-sync`: "All components in sync." (`t17-sync-verify.log`, rc 0).
- `make lint-architecture`: 0 errors, 5 warnings (the known ones), PASS (`t17-lint-architecture.log`).
- `uv run --with ruff==0.15.20 ruff check src/ tests/`: "All checks passed!"; `ruff format --check src/ tests/`: "1335 files already formatted" (`t17-ruff.log`, rc 0).
- Full set (`tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/iteration_plan`, `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py`, `tests/docs`): 3333 passed, 3 skipped (`t17-tests.log`, rc 0).
- The eight names the ClickUp skill's tests import (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) still import from the protocol test (`t17-clickup-names.log`).
- Size-limit sweep: `t17-size-sweep.log` (the skill, the command, the design and the two tests, code included) and `t17-size-sweep-diff.log` (only the lines this run added). The added lines hold no new limit. The only hits are the existing review round count of three (the review engine's `CAP`, a ledger's `cap_reviews`, see the open questions) and the light profile's configured maximum share and number of stories, which are team file values. Code lines that hold limits (`MAX_BYTES`, the theme size limit read from `data/thresholds.json`) were not touched, and the texts name the theme limit by its data key `link_slice_size`.
- Mutation probe (`probe-i2d/probe-output.log`): 446 mutations (every phrase added by this run, plus the two the verifier found uncaught), 446 caught, 0 not caught, including the default run root sentence of `refs/intake.md` (M10) and the wait codes sentence of `refs/return-contract.md` (M15). The first run (433 mutations, before the last fixes) also caught all. The 17 files the probe changed in the scratch copy equal the working tree byte for byte, and no backup file is left in the skill folder.
- `git diff HEAD --name-only` lists no path under `.claude/` and no `.py` file outside `tests/`; `.dev/tasks` is staged.

## Open questions for the design owner

The nine of `result-build-i2c.md`, carried forward (each was checked against the code again; none has changed):

1. **Task id format.** `<feature id>-<person id>` can join two different pairs to one id; the config loader refuses every such config, and `build_tasks` now fails the map build with a problem naming both pairs. Keep, or change the join to a separator no id can hold.
2. **`E-ITER-ROUTE-MISSING` is raised nowhere.** Build the check, or retire the code (`E-ITER-HAND-EDIT` and `E-ITER-HAND-EDIT-UNVERIFIED` are raised nowhere either; the table now says so).
3. **A run closed with `status --final` cannot be resumed.** `--final` releases the run lock and nothing recreates it. Keep, or let `worker --take-over` or a new verb recreate the lock.
4. **`E-ITER-CYCLE` is raised at wave 3 only.** A wave 7 lane cycle fails `build map` with a message and no code. Add the code, or change the design (the by-wave list of both design copies now says wave 3 only).
5. **MAP-13 and MAP-14 skip the light profile's `shared-scope` exclusion.** Pass the real pairs, or accept.
6. **The `ruling add` candidate check for a `person` ruling is dead code.** Fill the candidates, or remove the check.
7. **`record_acceptance` of the review ledger has no caller in `scripts/`.** Call it, or remove it.
8. **The light ceiling has no end check.** Add one, or keep it as a guide.
9. **The design-check script still pins 37 codes** (`design-checks/check_design_vs_requirements.py`, `added-by-design.json`). Update both to 38, or retire them.

From the verification's section 7 (M-3 to M-5), each checked against the code first; all three hold:

10. **M-3: MAP-2 and `select` read the issue state from different files.** `select` takes the state from the last live read (`selection.py:337-348`), MAP-2 from `keys.tsv` (`mapcheck.py:59`). An issue reopened since the snapshot can be selected and then fail MAP-2. Decision: read the same source in both.
11. **M-4: a `person` ruling does not mark wave 5 stale.** `data/vocabulary.json:382-396` lists `person` under wave 6 only, although `select` reads it in rule 15. The ref says so. Decision: list the kind under wave 5 too, or stop `select` reading it.
12. **M-5: `NEXT wave=` is documented and printed nowhere.** `state.py:597, 947` and `qa.py:85` describe a `NEXT wave=<n> reason=<...>` line; the code prints `wave=` and `next=` on the `status` line and "Resume at wave N" in the status report. Decision: correct the three comments, or print the line.

Found by the independent reads of this run (the refs now state what the code does; no code was changed):

13. **A third `apply --approved` turns settled stories into drift.** The first repeat reads a story's `approved` row as `already-correct`; on the next repeat that row is not `verified`, so the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` and wave 11 cannot end (`lib/apply.py:478, 693-719`, `lib/state.py:901`). Should a row an earlier run settled as `already-correct` count like `verified` here?
14. **The review engine's round count of three is stated in the texts** (`refs/review.md`, `SKILL.md`, the guide). The plan says "no size number anywhere as a limit". I read that as the plan's size limits (stories, slices, lengths), not the number of review rounds, and kept "three rounds" (the engine's `CAP`, a ledger's `cap_reviews`). Please confirm, or say how it should be worded.
15. **`pairs` run again after a links review round overwrites the filled link reports with no refusal**, because the review round marks the wave 4 worker rows abandoned (`iterplan.py:1280-1283, 1963-1965`, `lib/state.py:640-659`).
16. **After a links review round has started, a link report cannot be edited at all**: `check links` compares it with the filled, flipped copy that the new wave snapshot saved, byte for byte (`lib/links.py:311`, `lib/cards.py:356-364`).
17. **With no open in-scope issue, `prepare` writes no `manifest.tsv`**, so `check cards` always fails and wave 2 never ends (`iterplan.py:935-936`, `lib/cards.py:375-376`).
18. **An `--at` time with no UTC offset passes `ruling approve` and then crashes `apply --approved`.** The check is `datetime.fromisoformat` (`iterplan.py:2262`), the time is stored as given, and `apply.py:74-79` compares it with a time that has an offset; the uncaught `TypeError` (not in `KNOWN_ERRORS`) ends the verb with no `ITERPLAN` line, after the approval is recorded. Refuse the time at `ruling approve`, or read it as UTC.
19. **A run whose `record.md` lacks the wave 12 line can report `outcome: complete`** while wave 12 never ended (`closeout.py:227, 250-261`, `state.py:596-604`). `intake` writes the line into every run, so only an older run is affected. Decision: treat a missing line as an unfinished wave, or accept.
20. **`pull` and `live` turn a board item cut off after one page into exit 1**, while the same `E-ITER-GH-READ` code carries exit 3 where it is raised (`iterplan.py:685-694, 1750-1756`). Decision: keep exit 1 or return exit 3.
21. **Wave 1 can end after a failed `ongoing`.** `ongoing` writes its file before its row count check can fail (`iterplan.py:757-768`), and the wave 1 end check only tests that the file exists (`state.py:782-789`). Decision: write the file after the check.
22. **Messages that say more than the code does.** The `E-ITER-GH-AUTH` message says "or lacks a scope this skill needs" while only `gh auth status` runs (`intake.py:57`); `config.py:3` says each refusal carries a key path while `_error_result` prints only the message (`iterplan.py:311`); the review wait line (`review.py:410`) says to run a new round while at the cap `prepare qa` refuses one (`qa.py:136-138`). Decision: correct the messages.
23. **`E-ITER-GH-READ` cases, and `E-ITER-REPO-REFUSED` and `E-ITER-WRITER` inside an `apply` row, end the row `failed` with exit 1, not as a stop with exit 3 or 4.** The table now says so; decide whether a refusal of the wrapper should stop the run instead.
24. **`brief` raises `E-ITER-WORKER-STALLED` (exit 4) when no `HOME` is set**, through the model list it reads (`brief.py:99-123`). Decision: catch it there, or accept.

## Deviations, with reasons

- **The run was resumed, not run in one piece.** The first session died after tasks 1 to 8, 12 and 14; tasks 9, 10, 11, 13 and 15 had started. I resumed from the ledger, left the earlier working tree as it was, and ran the QA reviews and the rest from there.
- **Review prompts are saved files read by the reviewer, not pasted text.** Each per-task review used the closed template of `refs/qa.md` with its seven slots filled by a script; the exact prompt is saved as `prompt-<k>-<j>.md` in the task's retries folder, and a byte-identical copy outside the retries folder was given to the reviewer (a reviewer may not read the retries folders). The diff slot holds `git diff <start>` of the task's files plus, for the untracked ledger, the task's section in full (no start copy of the ledger exists any more, because `/tmp` was wiped by the restart). The delta-diff slot was left empty on re-reviews because no reviewed tree was pinned for them (`review-<k>.md` headers say `tree=none`).
- **Family probe written after the fix** for tasks 13 and 15 (`probe-2-1.md` and `probe-1-1.md` say so).
- **One ledger line edited.** I appended the Task 11 complete line with a wrong AC list (`T11.AC5` does not exist) and corrected it in place with `sed` seconds later; the ledger is otherwise append only.
- **Review cap.** Tasks 13 and 15 used three reviews each; the last review of each found no blocking finding. The earlier blocking findings of each were fixed; the minors of the last review were fixed without a fourth review.
- **Ledger sections of Task 13.** The earlier session wrote one combined section for the three refs; the QA review required one section each. I split it and ran a new per-ref read of each ref (read 3). Read 2 of each remains the earlier combined read, as the ledger says.
- **`SKILL.md` was read in four parts per round** (rather than as one file by one agent), because the file holds 38 table rows and about 60 code-behaviour sentences. Each part still had one fresh agent per read.
- **A scratch probe.** The earlier session left `mutation-probe-i2d.sh`, which mutates the real working tree (with a restore trap). The plan asks for a scratch copy, so I wrote `probe-i2d/probe.py` and left the old script in place, unused (not discarded, as the resume brief says).
- **Two files reformatted.** `ruff format` changed only the quote style of the two test files I own.
- **The design copies** were patched by exact-string replacement scripts: each sentence was written by me, none was re-copied from the other file.
- **The package is not archived.** The brief says commit and push; the plan package stays in `.dev/tasks/to-do/` with tasks 16 and 17 recorded in its ledger, and no final whole-package review (`FINAL`) or archive move was run.

## Not verified

- The skill has not been run against live GitHub or ClickUp; no live write was made or attempted.
- The reads compare text with code by reading. A sentence with no pinned phrase has no behaviour test; a phrase proves the sentence is present, not that it is true.
- Fixes made after the last read of a ref (listed per ref in the ledger) were reviewed by the per-task QA reviewer only, not by an independent read.
- The `SKILL.md`, command and user guide reads stopped at the cap of three reads while the last round still reported disagreements (21); all were fixed and what is left is notes, but no fourth read confirmed it.
- The statements "new on `master` after the `v6.1.0` tag" and "second increment" in the user guide were not checked.
- The QA reviewers had no shell: none of them ran the tests; the test results above are mine.
