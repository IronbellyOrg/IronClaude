# Verification, round 3: Skill A, planning (`/sc:iteration-plan`), increment I-2d

Status: complete. Verifier: supervised verifier for the general IronFlow coordinator, 15 Dec 2026. Subject: commit `5459518ef955bd14454f0b9e060e09eb2abd8a45` (I-2d, the pushed head; `git ls-remote` agrees) on `2d8b6c667` (I-2c), branch `clayphi/iteration-plan-build-i2`, worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2`. Read-only on every worktree, branch, GitHub and `~/.claude`: every command ran against exports and a clone under `/tmp/verify-planning-i2d/` (`head` is a frozen, write-protected export the readers used; `probe-work/w0..w5` are scratch copies the mutation probe changed; `checks` is a clone used for the repo checks). No pull request was looked for or touched.

## Verdict: FAIL

In plain words: every one of the 16 round-2 findings in table B and every row of table U is now fixed, the caps are still gone, every repo check passes, and the builder's numbers (3333 passed, 3 skipped) reproduce exactly. What fails is Clay's bar, "any rule table or told sentence that misstates or omits what the code enforces is Blocking". Eight fresh readers who never saw the edit notes read every ref, `SKILL.md`, the 38-row error table, the command and the user-guide section against the code. They reported 39 disagreements (plus 41 wording notes). I re-read the code and the text for 19 of the 39: 14 hold (13 distinct sentences, section 2 table F), 2 are false alarms, 3 are real but small enough that I count them as Medium or Note. 20 are reader-reported and I did not re-read them. Round 2 had 95 reported and 24 of 24 re-read holding, so the drift is falling (about 60 percent fewer reported), but it is not zero. The sentences that still drift are in the refs the builder says reached the cap of three reads with the last read still finding disagreements (map, select, review, cards, links, intake, handoffs, refresh, return-contract, the error table, the command and the guide), and the builder says no read followed the fixes made after each last read.

Two groups of text came back clean: `refs/assign.md`, `refs/dependencies.md` and `refs/themes.md` (0 disagreements, 3 wording notes), and all 38 error rows equal `data/error-codes.json` field by field (two readers, by eye).

Coordinator decision, one only. Yes: run a short I-2e that fixes the 13 verified sentences in table F and the 20 reader-reported ones (text only; the code questions in section 8 go to the owner), then verify again with the same fresh-reader method on every ref that had a finding. No: accept the text as it stands and record that the Blocking rule was not met; nothing else in the commit needs changing. I recommend yes: the list is finite and small, and each round so far has removed most of what was left, though I cannot promise a round with zero findings.

Corrections to my own earlier work: none this round. Round 2's mutation-probe correction (backups kept outside the tree) was followed, and after the probe I compared every touched file in all six scratch copies with the frozen export: 0 differences.

## 1. Per finding of tables B and U (round 2)

Method. Three fresh checkers (reflect-reviewer agents, read only, on the frozen export) were given only the round-2 claim rows (not my verdict, not the builder's notes). For each row they decided from the code whether the claim was true, then read the current text. I then re-grepped the quoted sentences of every table B row in the export to confirm the quoted words exist where the checker said (all 16 found; two needed looser patterns because of backticks). Agent reports were delivered as messages; their full text is not copied here.

Table B (16 rows): all 16 FIXED. The checker found the code claim true for all 16 (B4 only on its core: round 2 said "rules 15 and 16 can still put an include out"; the code lets only rule 15 do it, rule 16 keeps an owner-added issue in, `selection.py:240, 251-256`, and the current text says exactly that).

| id | Where the current text is | What it now says (short) | Result |
|---|---|---|---|
| B1 | `refs/return-contract.md:7` | lists the first stale or unended wave (wave 10 as the approval wait, waves 8 and 12 not listed), unbuilt waves, unresolved `safety`, `data-loss`, `missing-requirement` and unreadable review rows, each failed, interrupted, drifted or restricted write, each story the watcher would skip, and the board counts when `closed`, `restricted` or `mismatches` is not zero; matches `closeout.py:155-257` (I read this range myself) | fixed |
| B2 | `refs/approve.md:10` | an unresolved strict or unreadable row of the plan or links review gives `E-ITER-REVIEW-CAP`; a row counts as unresolved in any status but `resolved` | fixed |
| B3 | `refs/apply.md:10` | a row an earlier run settled is never written again; a verified or already-correct row is read again (already-correct at the planned value, drift at any other value); the approved row and the watcher-piece cases | fixed |
| B4 | `refs/select.md:15` | an include returns at once and skips rules 4 to 14; only rule 15 can still put it out | fixed |
| B5 | `refs/map.md:37` | the gate test runs only when the story's gate is not `none`; the start-now test runs for every story | fixed |
| B6 | `refs/select.md:39`, `refs/assign.md:59` | when the approver records an `exclude`, `umbrella-real-work`, `gate`, `card`, `person` or `answer` ruling, the approver's quoted words are required too (exit 4 without) | fixed |
| B7 | `refs/review.md:10` | every `check qa` refusal listed (heading, line not a JSON object, id, severity, `blocking`, claim and anchor bounds, `prior`, hashes, loop hash); the three numeric bounds are given by naming the function, not as numbers (true, Note) | fixed |
| B8 | `refs/links.md:19` | `E-ITER-NO-REVIEW-ENGINE` is raised at intake (wave 0), never in wave 4 | fixed |
| B9 | `refs/assign.md:16` | any state but `closed` counts as unmet, a prerequisite with no known state included | fixed |
| B10 | `refs/dependencies.md:38` | a `merge-scope` pair orders two stories only when that closes no cycle, otherwise it is skipped without a message | fixed |
| B11 | `refs/themes.md:12` | a config-listed theme is never placed in another feature and carries the reason `listed`; `listed` is refused for an unlisted theme | fixed |
| B12 | `SKILL.md:129, 132, 136, 137` and `data/error-codes.json` | `E-ITER-REPO-RENAMED` wave 0; `E-ITER-PROJECT-FIELD` waves 0 and 11 with the Project and Iteration-field cause (a missing Status, Pipeline or Approved name only makes a repository not watcher-ready); `E-ITER-GH-AUTH` "no token scope is checked"; `E-ITER-USAGE` "a key or table refusal prints this code too, with exit 1" | fixed |
| B13 | `SKILL.md:15, 50, 179`, `commands/iteration-plan.md:71`, `refs/apply.md:9` | "a Status of `Backlog` counts as not set" in every place named; `docs/user-guide/commands.md` has no such sentence for this command, so nothing to fix there | fixed |
| B14 | `refs/intake.md:3, 28` | `intake` prints only its `ITERPLAN` line for a stop and never the block (call `status --stop <code>`); a `--config` on the command line wins over the recorded file | fixed |
| B15 | `refs/approve.md:7` | the printed line carries the count and the first difference; the full list is in the receipt and `live/<stamp>.json` | fixed |
| B16 | `SKILL.md:28, 119` | the result line carries `wave=` and `next=`; the report `status/<stamp>.md` says where the run resumes; the block is printed for `status --final`, `status --stop` and a plain `status --run` | fixed |

The checker also found, outside the text files: code comments at `state.py:597, 947`, `qa.py:85` and the docstring at `iterplan.py:2500` still describe a `NEXT wave=<n> reason=` line that no code prints, and docstrings at `review.py:6, 400` say publish-prep calls `refuse_while_blocking` (only `brief`, `ruling approve` and `apply --approved` do). Form only; code comments, not skill text (Note).

Table U (every row of the table; ids are round 2's): all FIXED. Two sub-items are only named, not given as numbers (Note each).

| Round-2 row | Result |
|---|---|
| MS-D1, MS-D2, MS-D5, MS-D13 (`refs/map.md:22, 34, 49`, `refs/select.md:34-35`) | fixed: the "could not read the map" sentence and its five error kinds; every `PLAN.md` line holding the reference; substring match and no allowed place in overviews; rules 15 and 16 act only on issues still in |
| AL-D2, D3, D4 (`refs/assign.md:30, 31, 59`) | fixed: sweep in file order and "partner already placed", largest-first themes with ties by name, a part folds into its theme, `theme-owner` needs an active person and the unsuffixed theme name |
| AL-D9, D10 (`refs/dependencies.md:39`, `refs/themes.md:5-6, 10-11`) | fixed: nine compared columns, only `evidence` excluded, issues opened since the snapshot; `check buckets` file and content refusals. The checker noted round 2's "one each of feature, feature_reason, evidence" was too strong: `evidence` is at most one line and needed only for the reason `meaning`; the text is right |
| AL-D13, D14 (`refs/links.md:5, 11`) | fixed: all signals, full verb and noun lists and the ten past-tense words by naming `GATE_DECIDES`; the 5-character and 4-character minimums are given by naming `IDENT` and `title_words`, not as numbers (Note) |
| AL-D16 to D21 (`refs/cards.md:5, 7, 17`) | fixed: machine lines, repository check, answered link, gate answers, overlap items, the 20-minute deadline by its key `worker_deadline_minutes`, batches by repository (size named through `card_batch_size`), replacement id form, every preflight cause. Numbers 14 and 64 are named through their code, not written (Note) |
| AL-D25, D26, D27 (`refs/review.md:7, 13, 19`) | fixed: unreadable covers a missing round or reviewer entry; `accept-findings <target>:<id>` rules and the plan-review escalate rule; the cap trips on three rounds or ESCALATE and the cap check runs before the staleness check |
| IA-D2 (`SKILL.md:51`) | fixed in substance (the loader gives each field a default); the two default names `iteration-clickup` and `pr-submit` are not written (Note) |
| IA-D4, D7 (`SKILL.md:119`, command `:40`, guide `:491`) | fixed: `--status` writes `status/<stamp>.md`, takes group and other permission bits off the folder, writes nothing to GitHub |
| IA-D11 to D23 (the error rows and `SKILL.md:49, 113`) | fixed: `E-ITER-REPO-REFUSED`, `RUN-NOT-FOUND`, `SNAPSHOT-COUNT`, `OVERWRITE-REFUSED`, `LIVE-STALE`, `REVIEW-STALE`, `APPROVAL-REFUSED`, `APPROVAL-STALE`, `RUN-LOCKED`, `GH-READ` waves and causes; the review-cap wait bullet names `apply --approved`; the `ruling approve` bullet lists the twelve refusals in order |
| IA-D25, D26 (`refs/return-contract.md:3, 21`) | fixed: the `board` count mapping (`drift` and `failed` both count as `mismatches`; `left-alone` and `intent` count nowhere), `status --stop` exit codes and fixed `next` texts |
| IA-D27 to D32 (`refs/intake.md:5, 10, 11, 12, 19`) | fixed, with one gap: the config size limit (`config.py:19`, 64 KiB) is written as "a file larger than the loader accepts" (Note) |
| IA-D33 to D35 (`refs/apply.md:11, 25, 29, 30`) | fixed: label event time and GitHub's clock, 403 and 404 read as `restricted`, a timed-out write is re-read and never repeated, the four failed-before-call cases, the target iteration, `E-ITER-WRITE-FAILED` wins over `-DRIFT` |
| IA-D36 to D40 (`SKILL.md:39`, command `:34-37`, `refs/intake.md:20`, `refs/approve.md:10`, `refs/handoffs.md:9`) | fixed: project copy of the worker agent, `--iteration`, `--resume` baseline hashes, `--take-over` order, relative `run_root`, links rows at the cap, `handoff/` files join the plan hash |

Round-2 Medium items M-1 to M-5: M-1 (two unpinned sentences, `refs/intake.md` default run root and `refs/return-contract.md` "wait codes print no block") is fixed: I removed each from a scratch copy and `test_the_sentences_the_drift_sweep_corrected_are_still_in_their_refs` fails for both. M-2 to M-5 are code questions; they are open questions 1, 10, 11 and 12 in the builder's report (section 8), and the checker re-confirmed the code side of 12 (the `NEXT wave=` comments); 1, 10 and 11 I did not re-read this round.

## 2. Fresh three-reader sample of every ref and SKILL.md and the error table against the code

Method. Eight fresh `reflect-reviewer` agents (read only, no edit notes, no tables B or U, told not to open `.dev/`, `tests/` or the design docs; the code is the only authority) on the frozen export. Round 2 used three; I split the same work finer so each reader had less to hold. Each read every sentence and cell of its text against the whole function it names and reported wrong statements (A), omissions (O, marked COMPLETE-CLAIMING when the text reads as the whole rule) and wording notes (N). This is a reduced form of `/sc:reflect` (no adversarial merge, no blind per-card calibration, no evidence-validator agent). Promotion and remediation were not run.

| Reader | Text read | A | O | Notes | No-disagreement list |
|---|---|---|---|---|---|
| 1 | `refs/map.md`, `refs/select.md` | 1 | 5 | 4 | map lines 3, 5, 6, 10-16, 18, 20, 22, 59-61; all 26 MAP rows except MAP-17; select lines 3, 5, 9, rules 1-16, 32-35, 39, 43 |
| 2 | `refs/assign.md`, `dependencies.md`, `themes.md` | 0 | 0 | 3 | every sentence of the three refs |
| 3 | `refs/links.md`, `review.md`, `cards.md` | 2 | 5 | 6 | most sentences; list in its report |
| 4 | `refs/intake.md`, `snapshot.md`, `apply.md`, `approve.md` | 2 | 6 | 8 | most sentences; list in its report |
| 5 | `refs/handoffs.md`, `publish.md`, `refresh.md`, `return-contract.md` | 1 | 3 | 5 | most sentences |
| 6 | `SKILL.md` error rows 1 to 19 (+ `error-codes.json`) | 2 | 4 | 4 | 9 rows with no disagreement; JSON equals the table |
| 7 | `SKILL.md` error rows 20 to 38 (+ `error-codes.json`) | 2 | 4 | 4 | 13 rows with no disagreement; JSON equals the table |
| 8 | `SKILL.md` outside the table, the command, the guide section | 2 | 0 | 7 | `SKILL.md` lines 3-123 except those noted, 166-185; command lines 2-101 except noted |
| | Total | 12 | 27 | 41 | |

The A and O columns are as each reader labelled them (reader 4 labelled one finding "narrower condition" and I count it under A). 12 A plus 27 O is the 39. The "not read" lists were short (engine internals, templates, `tsv-schemas.json`, a few `lib` bodies); they are summarised in section 9.

### Table F: findings I re-read myself (code and text, in the clean export)

Each was re-read by me in the export: the ref or `SKILL.md` line, then the code. Each is a rule sentence, a table cell or a told sentence that misstates or omits something the code enforces, so each is Blocking under Clay's bar. Where the consequence for a session is small I say so; the grade does not change.

| id | Text | Code | What is wrong | Reader id |
|---|---|---|---|---|
| F1 | `refs/map.md:57`: "a session `dependency` ruling adds a hard edge that lanes and start lines use" | `workmap.py:665-667`, `:33` | the edge is added only when the ruling value fully matches a key (`[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*`); any other value is silently ignored. `refs/select.md:5` says so, `map.md` does not | reader 1, O (COMPLETE-CLAIMING) |
| F2 | `refs/map.md:65` Stops: three codes, then "no code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`" | `iterplan.py:190-204` (`Ctx.config`) and the shared run opening | `build map` and `check map` can also stop with `E-ITER-RUN-NOT-FOUND` (no `config.lock.json`, exit 2); the reader adds `E-ITER-CONFIG-INVALID`, `E-ITER-USAGE` for a missing `--run`, and exit 1 with `E-ITER-USAGE` for a table refusal. `refs/select.md:47` lists them, `map.md` does not | reader 1, O (COMPLETE-CLAIMING). I re-read the first case; the others are the reader's |
| F3 | `refs/map.md:44` MAP-17: "a text the build shortened on purpose is exempt" | `mapcheck.py:362-402` | the exemption is a fixed set of exact strings (issue references with a long title, the iteration name, the carry-over `remaining` and `why` notes, the left-out `detail`), plus the fenced `...` before its closing sign. Another text the build shortens (for example a branch-role name over 100 characters in `PLAN.md`) is not exempt. Consequence: small | reader 1, A |
| F4 | `refs/review.md:9`: "A report that fails `check qa` gets one replacement reviewer; a second failure is `E-ITER-WORKER-STALLED`"; `refs/cards.md:17`: "A restart after `--take-over` does not use up the one replacement" | `iterplan.py:2055-2060`, `workers.py:636-642` | `check qa` stalls whenever two worker ids have ever held the stub (`len(worker_ids_for(...)) >= 2`); it does not look for a `replaced` row. After `prepare qa --rebuild` or `worker --take-over` (the earlier id is `abandoned`, still counted) the first failed `check qa` stalls at once with no replacement. The cards path (`failed_jobs_stall`, `workers.py:588-595`) does use the `replaced` row, so the take-over sentence is true for cards and false for the review path | reader 3, A |
| F5 | `SKILL.md:161` and `data/error-codes.json` (`E-ITER-KIND-NOT-APPROVED`): "inside an `apply` row the guard can also give it when the approval line drops `approved`, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`" | `apply.py:103-114` (`filtered`), `:1065-1085` | rows of a kind the approval dropped are taken out before any row runs, so no `approved` row reaches the guard; the sentence describes a case `apply --approved` cannot produce. The same row's cause "the plan holds a write kind this version does not run (a blocked-by kind)" is also unreachable from a plan this version builds (reader 7: the plan builder emits no such kind), and the row does not say so, unlike the three rows that say no code raises it | reader 7, A (and O) |
| F6 | `refs/return-contract.md:7-9` Close steps 2 and 3: the ClickUp line, then `result.md` written, then `record.md` flipped, then `result.md` written again | `iterplan.py:2527-2536`, `closeout.py:478-490` | the first `result.md` is written before `closeout.close()` appends the ClickUp line and flips `record.md`. The final files are the same; only the order differs. Consequence: none for the result | reader 5, A |
| F7 | `refs/handoffs.md:7` (and, by the reader, `refs/refresh.md:9`): "a stopped run gives the code of its stop, exit 4" | `state.py:179-192` (`hold`) | `hold` checks the lock first and the stopped state last: a stopped run that another session holds, or that has no lock, gives `E-ITER-RUN-LOCKED`. The stop code is given only when this session holds the lock. I read `handoffs.md`; `refresh.md:9` is the reader's | reader 5, O |
| F8 | `commands/iteration-plan.md:38` and `docs/user-guide/commands.md:489`: an `--amend-config` edit that changes no value "loads nothing and moves no baseline, so the next worker wave stops the run" | `state.py:687-691` (`check_install` returns at once when no baseline exists), `workers.py:256-263` | the baseline is first recorded when the first worker wave starts. If the team file is edited and amended before wave 2, nothing stops and the first worker wave records the edited file as the baseline. True only after an earlier worker wave | reader 8, A (also noted by checker U2) |
| F9 | `docs/user-guide/commands.md:469`: "`accept-findings <target>:<ledger id>` (only an open Decision row of a links or plan review that is at its cap; at the cap the line must name every open Decision row)" | `iterplan.py:2294-2308`, `review.py:365-386` | "must name every open Decision row" is enforced for the plan review only; for a links row at its cap only the tokens named are checked. `SKILL.md:49` and the error table do not make the wider claim | reader 8, A |
| F10 | `refs/intake.md:11`: `unknown` "when there is no daily branch, no list file exists there, or a list could not be read and the id is on none of the others"; `no` "when the writer's account is not a user, or every list was read and the id is on none" | `intake.py:366-372` | a writer who is not a `User` is `no` before the daily branch is looked at, so "no daily branch" with a non-user writer is `no`, not `unknown`. The reader adds that a failed folder listing (not a 404) stops intake with `E-ITER-GH-READ` (exit 3) rather than `unknown`; I read the code and the listing call is not wrapped | reader 4, O (COMPLETE-CLAIMING) |
| F11 | `SKILL.md:128, 146`: `E-ITER-RUN-NOT-FOUND` "a worker or `quiet` call is refused for its arguments (not a worker wave, ...)"; `E-ITER-WORKER-STALLED` waves "2-4, 9, 10 (`brief`), and any wave for `worker --take-over`" | `workers.py:478-481`, `iterplan.py:849-852` | `worker --end-check --wave N` has no wave check: for any N with no start record (5, 7, 11 and so on) it raises `E-ITER-WORKER-STALLED` (exit 4), not `E-ITER-RUN-NOT-FOUND` (exit 2), and the wave cell does not list those waves for the end check | reader 6 (A) and reader 7 (O) |
| F12 | `refs/cards.md:25` Stops | `cards.py:62-75`, `iterplan.py:969` | wave 2 `prepare` reads every issue's comments from GitHub; a failed read (three tries) is `E-ITER-GH-READ`, exit 3. `refs/links.md:19` lists it for the wave 4 reads, `cards.md` leaves it out. I read the call path; the `GH-READ` raise inside `gh.py` I did not re-read | reader 3, O (COMPLETE-CLAIMING) |
| F13 | `SKILL.md:145`: `E-ITER-OVERWRITE-REFUSED` "an installed file hash changed" | `state.py:663-678` (`install_hashes`) | the hashes also include the team file, which is not an installed file; `refs/cards.md:25` and command `:36` say so, the table cell does not | reader 6, O (COMPLETE-CLAIMING) |

### Checked and not defects (false alarms or too small to count)

| Reader item | What I found | Grade |
|---|---|---|
| reader 4 A1: `refs/intake.md:20` "`--resume <run-id>` finds the run folder `<run root>/<run-id>`" has no code | the driver has no `--resume`; the command layer resolves it to `--run <dir>` (`SKILL.md:28, 37`: "The command takes it after `--resume` ...; the driver takes the folder in `--run`"). The reader itself says it may be command behaviour. An unknown id then fails in `state.open_run` with `E-ITER-RUN-NOT-FOUND`, as the text says | false alarm |
| reader 6 A1: `E-ITER-NOT-A-PERSON-SESSION` "the command is started as a worker" is checked nowhere in the scripts | it is raised by the command file (`commands/iteration-plan.md:91`, "Started as a worker: stop with `E-ITER-NOT-A-PERSON-SESSION`"), and `SKILL.md:43` says "the command file tells the session to stop". The row could say where it is raised | false alarm; Note |
| reader 3 A2: `refs/review.md:19` "`brief` ... the approver names each open Decision row as `accept-findings plan:<id>` (`links:<id>` for a row of the links review)" | `brief` lists only plan rows (`brief.py:272-281`); a `links:<id>` token is accepted by `ruling approve` (`review.py:365-386`). The sentence does not say `brief` lists links rows | Note |
| reader 7 O1: `E-ITER-WRITE-DRIFT` cell omits the repeat-run and watcher-piece drift cases | `apply.py:434-458, 476-488`: real, but `refs/apply.md:10` states every one of them, and the cell's "a value changed since planning" covers most | Medium |
| reader 3 O2: `refs/cards.md:5` "a project copy of the worker agent that differs from both the user-level and the shipped copy" | `workers.py:177-188`: a project copy is also refused when neither of the other two files exists. Edge case | Medium |

### Reader-reported, not re-read by me (each Blocking by Clay's bar if it holds)

20 items. Reader id, text line, what the reader says the code does. Grades are the readers' COMPLETE-CLAIMING or ILLUSTRATIVE label.

| Reader item | Text | Claim | Label |
|---|---|---|---|
| 1 O2 | `refs/select.md:47` | a `config.lock.json` that parses but fails validation is `E-ITER-CONFIG-INVALID` (exit 2), not `RUN-NOT-FOUND`; a run table with a wrong header gives exit 1 with `E-ITER-USAGE` | COMPLETE-CLAIMING |
| 1 O4 | `refs/select.md:20` rule 8 | a sub-issue counts only when its state is exactly `open`; a child unknown to `keys.tsv` and the live read is not counted, while MAP-2 treats unknown as open | COMPLETE-CLAIMING (low) |
| 1 O5 | `refs/map.md:57` | the approver-only list omits `include`, `move` and `theme-owner` (the sentence is wave 7 scoped) | ILLUSTRATIVE |
| 3 O3 | `refs/links.md:5` | boundary rules for the key and `#<n>` signals (not after a word character, not before a digit) are not given | COMPLETE-CLAIMING (low) |
| 3 O4 | `refs/review.md:5` | `prepare qa` is also stale when no ok `plan-writes` receipt exists though `apply-plan.tsv` is present, or when there is no live read | COMPLETE-CLAIMING (low) |
| 3 O5 | `refs/review.md:19` | the rows named in the wait line include `resolved_check` rows | ILLUSTRATIVE |
| 4 A2 | `refs/approve.md:7` | "An issue opened since the snapshot also counts as a difference": only issues of in-scope repositories (`live.py:253-257`) | A (narrower) |
| 4 O1 | `refs/intake.md:5` | more config refusals than listed (not a regular file, invalid JSON, writer not a person id, capability no person holds, area owner not active, feature id `other` reserved, theme in two features, task-id collisions, handoff roles, ranges); the text ends "The rest are in `lib/config.py`" | ILLUSTRATIVE |
| 4 O3 | `refs/apply.md:20, 30` | a story with an open or unreadable blocker list gets the word `blocked` and is listed as skipped by the watcher; `ready-check` exits 1 for it (`readycheck.py:192-193`) | COMPLETE-CLAIMING |
| 4 O4 | `refs/approve.md:7` | a planned key missing from the earlier read is also a difference (unless a `move` ruling added it) | ILLUSTRATIVE |
| 4 O5 | `refs/apply.md:35` | the not-written list omits the unbuilt verbs `prs` and `prepare place` | ILLUSTRATIVE |
| 4 O6 | `refs/intake.md:28` | `E-ITER-RULING-INVALID` can stop `intake --amend` (through `rulings.add`) | COMPLETE-CLAIMING (low) |
| 5 O2 | `refs/publish.md:10` (and `return-contract.md:8`) | the accepted skill name is `none` or `^[a-z][a-z0-9-]{0,63}$`; anything else is `E-ITER-CONFIG-INVALID` | COMPLETE-CLAIMING (low) |
| 5 O3 | `refs/return-contract.md:3` | a stop before any run also has `outcome: stopped`, `published` null and `stop` set | ILLUSTRATIVE |
| 6 O2 | `SKILL.md:134` | `E-ITER-REPO-REFUSED` is also raised for the `{owner}/{repo}` placeholder, a host name, any argument with "orca", `gh api` field flags, a GraphQL mutation, a missing or duplicate `--repo`, a write input file outside the run's `tmp/`, and an Approved write not made by `set_approved()` | ILLUSTRATIVE |
| 6 O3 | `SKILL.md:142` | the board-item spill is also raised by `apply`'s own board reads: inside a row it is journaled `failed`; outside a row it stops the verb with exit 3; `status` writes it into the report and exits 0 | ILLUSTRATIVE |
| 6 O4 | `SKILL.md:131` | two internal-argument guards in `gh.py:108` and `branches.py:86` also raise `E-ITER-CONFIG-INVALID`; no verb reaches them with user input | ILLUSTRATIVE (negligible) |
| 7 A2 | `SKILL.md:160` | `E-ITER-NOT-APPROVED` "inside an `apply` row the guard can also give it": `check_approved` already ran, so the guard cannot give it today (same kind as F5) | A (weak) |
| 7 O2 | `SKILL.md:162-163` | a drifted `iteration` row also trips the count rule, so the commonest drift ends as `E-ITER-WRITE-FAILED`, never `-DRIFT`; the `-DRIFT` row does not say the count rule can take over | ILLUSTRATIVE (low) |
| 7 O3 | `SKILL.md:161` | no plan this version builds can raise `E-ITER-KIND-NOT-APPROVED` for a blocked-by kind; the row does not say so (see F5) | ILLUSTRATIVE (low) |

Wording notes (41, from all readers) change no condition a reader would act on; they are not repeated here. Examples worth the builder's eye: `refs/themes.md:6` says the content checks are "above" while they are below it; `refs/dependencies.md:38` says an edge to another owner's story "never shares a lane" for every kind while only hard, planned-order and partial edges become a start check; `SKILL.md:36` quoting also covers empty values and any whitespace and escapes non-ASCII; `SKILL.md:49` does not name the `--message` flag that carries the approval line; `commands/iteration-plan.md:56` "One result block is printed last, also after a stop" is overstated for usage stops and waits (lines 68 and 175 of the same files say so).

## 3. Mutation probe of the tests

Why my own probe. The builder's probe (`probe-i2d/probe.py`, log `probe-output.log`, 446 of 446 caught) removes only phrases that the test file itself lists, so every catch is true by construction. It cannot say whether a sentence the builder added has no pin. Mine starts from the text, not from the test lists.

Method. Script `/tmp/verify-planning-i2d/probe.py`, scratch copies `probe-work/w0..w5` (outside the repository, the worktree untouched), six in parallel. Control: the three doc test files (`tests/skills/test_iteration_plan_protocol.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/test_iteration_plan_return_contract.py`) pass, 855 tests, in each copy. Four classes, 398 mutations, each restored from the frozen export afterwards:

- S (284): every sentence or table-cell sentence that this commit added or changed in `SKILL.md`, the 16 refs and the command (found by comparing the head and the I-2c export), deleted on its own.
- W (38), X (38), T (38): for each of the 38 error codes, the wave cell, the exit cell, and the "when" cell cut to its first 25 characters, changed consistently in `SKILL.md` and `data/error-codes.json` together (so the both-ways table-equals-data test cannot notice).

Result (a mutation is "caught" when at least one of the three files fails):

| Class | Caught | Not caught |
|---|---|---|
| S, a sentence deleted | 273 of 284 (96 percent) | 11 |
| W, wave cell changed to add a nonexistent wave 14 | 15 of 38 | 23 |
| X, exit cell changed to 4 (or 3) | 3 of 38 | 35 |
| T, "when" cell cut | 30 of 37 (one mutation did not apply: the cell is shorter than 25 characters) | 7 |

After the run: 0 differences between every touched file in all six copies and the frozen export. I also re-ran the two round-2 gaps by hand (M10: the default run root sentence of `refs/intake.md`; M15: "prints one `DECISION NEEDED:` line and no block" in `refs/return-contract.md`): both now fail `test_the_sentences_the_drift_sweep_corrected_are_still_in_their_refs`, so the gaps are closed.

Which tests catch the S class: `test_the_sentences_the_drift_sweep_corrected_are_still_in_their_refs` 168; `test_every_error_code_is_in_the_skill_table_and_the_data_and_the_reverse` 35 (a catch by table-equals-data, not by a pinned phrase); `test_the_assign_rules_of_the_ref_are_the_assign_rules_of_the_data` 18; `test_the_map_checks_of_the_ref_are_the_checks_of_the_code` 13; `test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code` 13; boundaries, argument-hint, wave-table, command and user-guide tests for the rest.

The 11 sentences nothing pins (each could be deleted and every test still passes):

1. `SKILL.md`: "`live` and `plan-writes` of wave 10 run before the wave 9 plan review, because the reviewed candidate includes `apply-plan.tsv` ..."
2. `refs/assign.md`: "A story with no candidate is `E-ITER-NO-OWNER` (exit 1, not a stop): the result line names the first story"
3. `refs/assign.md`: "`E-ITER-NO-OWNER` (exit 1, not a stop) and `E-ITER-RUN-LOCKED`" (the Stops line)
4. `refs/cards.md`: "Only when every file passes does the checker flip a file's first line to `Status: complete`, and only once that file has been unchanged for the quiet time ..."
5. `refs/cards.md`: "Then it compares each stub with what the driver wrote (a marker left, or text outside the markers changed, fails the job; a worker with no line in its guard log fails too) and removes the worker pointers"
6. `refs/intake.md`: "The rest are in `lib/config.py`."
7. `refs/links.md`: "A gate is only ever lifted by a ruling."
8. `refs/map.md`: "Owner-facing text goes through `lib/render.py`: every issue and pull request is named as repository, number and title, never as a bare number, and no wide dash is used"
9. command: "This version builds waves 0 to 7, the live check and the plan review ..., the approval brief, the board write ... and the close"
10. command: "Every run file that a worker or the session fills in place starts as a stub with all its headers ..."
11. command: "One result block is printed last, also after a stop; a wait prints one `DECISION NEEDED:` line instead."

Error table cells: a consistent change of a code's exit cell is caught for 3 of 38 codes (the exit-5 wait codes and one more); a consistent change of a wave cell for 15 of 38; a cut of the "when" cell for 30 of 37. The 7 "when" cells not caught are `E-ITER-NOT-A-PERSON-SESSION`, `-CONFIG-MISSING`, `-REPO-UNREADABLE`, `-NO-ITERATION`, `-RULING-INVALID`, `-REVIEW-CAP`, `-NOT-APPROVER`. No test compares a code's wave or exit in the JSON with the code that raises it (`KNOWN_ERRORS`, the `exit_code` attributes), so a wave or exit that is wrong in both files together passes. Graded Medium (section 7): a weakness of the test net, not a statement that misstates the code.

The builder's claim that "the wave cell of ten error rows is pinned by its own phrase" is consistent with my W class (15 of 38 caught; I did not split which of them the ten phrases caught). The claim that "every condition added to a table cell or rule sentence has a named key phrase" does not hold for the 11 sentences above. I did not run the builder's `probe.py`.

## 4. Cap sweep

Commands (read-only, `git grep -n -I -i -E` over the tracked files of the clone at `5459518ef`, so the untracked `.dev/brainstorms` history is not read):

1. The brief's exact pattern, `at most 127|127 lines|127-line|at most 60 lines|each ref.{0,20}60|refs? (at most|under|within) 60|command (at most|about) 100|at most 100 lines|MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD|MAX_LINES|size ceiling|size cap|size limit`: 1,816 raw hits (`/tmp/verify-planning-i2d/sweep1-raw.txt`), 1,769 under `.dev/` (finished plan packages, brainstorms, research, reflect and eval history) and 47 elsewhere.
2. A supplementary pass over the skill folder, the command, the two protocol test files, the return-contract test, `tests/skills/iteration_plan`, the design and the user guide: `\b127\b`, `87-line`, `200-line`, `60-line`, "N lines at most", "line cap", "line limit", "fits the", `MAX_UNBUILT`, a `len(...splitlines())` comparison.
3. A file-count pass over the same set: "at most N files|refs|scripts|templates", `MAX_FILES`, "file count", "N refs", `len(refs)` comparisons, "exactly N refs|files".
4. A pass for generic ceilings in the skill's own tests and text: `splitlines()` or `len(lines)` compared with a number, `MAX_x = n`, "ceiling", "too long", "line count".

Result: 0 violations. No test asserts a line-count ceiling or a file-count ceiling for this skill (pass 4 found no length comparison in the three test files; the `splitlines()` uses are parsing). The hits that remain for this skill:

| Hit | What it is | Grade |
|---|---|---|
| `docs/designs/sc-iteration-plan.md:43` (D13), `:76` (DV14), `:96` | state that no line limit applies and withdraw the invented one | fine (no limit) |
| `scripts/lib/themes.py:70` | the theme size limit (24 issues, `link_slice_size` in `data/thresholds.json`): a limit on data the skill processes | fine (a product rule, not a skill size cap) |
| `scripts/lib/gh.py:69` | exit code 127, "gh is not installed" | not a limit |
| `refs/assign.md:18, 31, 32, 38, 63`, `tests/skills/test_iteration_plan_protocol.py:530, 537, 1089` | the light person's ceiling (the team file's maximum share and number of stories) | fine (a configured rule on data) |
| `refs/map.md:40`, `refs/themes.md:11` | "at most one `evidence` line" | fine (a content rule on a worker file) |
| `SKILL.md:99, 113, 149, 156`, `data/error-codes.json:158-160`, `docs/user-guide/commands.md:469` | "three rounds" of the review loop | the review engine's own `CAP` and the ledger's `cap_reviews` (`qa.py:123-125`), a real behaviour of the code, not a size cap. This answers the builder's open question 14: keep it |
| `tests/skills/test_coordinator_protocol.py:26, 30, 163, 341` | the coordinator skill's own structure test | another skill's real test; leave |
| `Makefile:435` (`make lint-architecture`, check 3 and 4: warn above 200 lines, error above 500) | repository-wide command lint | not specific to this skill; the iteration command is 101 lines and passes check 3 and 4; none of the 5 warnings is this command |
| `.dev/` history (design reviews, plan packages including the I-2d package, research) | history; some of it states the old caps in order to withdraw them | leave |
| other skills and `cli/` code (`escalation.py`, `observe/render.py`, `pr_submit/fsm.py`, git and implement refs, `SECURITY.md`) | their own real limits | leave |

No `src/superclaude/` path in the installed skill, its refs or the command (`git grep` over those paths: none).

## 5. Repo checks

Run in the clone of the commit (`/tmp/verify-planning-i2d/checks`, `uv sync --extra dev`, HOME redirected, `git checkout 5459518ef`). Script `/tmp/verify-planning-i2d/run-checks.sh`, logs `/tmp/verify-planning-i2d/logs-head/`.

| Check | Result |
|---|---|
| `make sync-dev` then `make verify-sync` | pass ("All components in sync") |
| `make lint-architecture` | pass, 0 errors, 5 warnings (none is a file this commit changes); the iteration command is 101 lines |
| `uvx ruff@0.15.20 check` and `format --check` on `src/ tests/` (what CI runs) | pass, "1335 files already formatted" |
| the same two on the changed and skill python files | the skill and the two test files pass. My file list also took in `.dev/brainstorms/20261209-iteration-planning-skill/probe-i2d/probe.py` (the builder's probe, committed): `check` gives F541 (f-string without a placeholder, line 111) and `format --check` says it would reformat it. It is outside `src/ tests/` and outside CI, new in this commit (the base has no such file), so no base comparison is needed (Note) |
| `tests/skills/test_worker_contract.py` | 1252 passed |
| `tests/skills/test_turn_end_marker.py` | 11 passed |
| `tests/skills/test_iteration_plan_protocol.py` | 728 passed |
| `tests/skills/test_iteration_plan_return_contract.py` | 35 passed |
| `tests/commands/test_iteration_plan_command.py` | 92 passed |
| `tests/skills/iteration_plan` (whole folder) | 1091 passed, 2 skipped (4 min 11 s) |
| `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py` | 3 and 19 passed |
| `tests/docs` | 102 passed, 1 skipped |
| the eight names the ClickUp tests import (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) | all eight defined in `tests/skills/test_iteration_plan_protocol.py` (checked by name) |

Nothing failed in the repo's own scope, so there was nothing to compare with the base. The sum 1252 + 11 + 728 + 35 + 92 + 1091 + 3 + 19 + 102 = 3333 passed, 2 + 1 = 3 skipped, exactly the builder's figure. I did not run `tests/cli/test_install_hooks.py` (it installs hooks) or the ClickUp skill's own tests.

## 6. Builder report claims

Report: `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2d.md` (115 lines) and the ledger `drift-sweep-i2d.md` (430 lines, first line `Status: complete`, one section per ref and one for `SKILL.md` with the command and guide), in the worktree.

| Claim | Evidence | Supported |
|---|---|---|
| Base `2d8b6c667`, "one new commit (`cd46219d0`)", pushed, no pull request | `git log 2d8b6c667..5459518ef` shows two commits: `cd46219d0` (the work) and `5459518ef` ("I-2d result file names its commit", a change to the result file only). `git ls-remote origin` gives `5459518ef` for the branch. A pull request was not looked for | yes, with a small difference: two commits, the second is docs only (Note) |
| Plan package `TASK-WF-buildI2DRequest-20261215-165542`, 17 tasks, in `to-do/`, ledger `progress.md` | the folder is under `.dev/tasks/to-do/` (not archived, as the report says in its deviations); `progress.md` holds 17 lines with `complete` and ends with the `T16` and `T17` complete lines | yes (per-task reviews were not read; I did not check for a `FINAL` entry) |
| No code file outside `tests/` changed | `git diff --name-only 2d8b6c667 5459518ef` outside `.dev/`: only `docs/designs/sc-iteration-plan.md`, `docs/user-guide/commands.md`, the command, `SKILL.md`, `data/error-codes.json`, the 16 refs and two test files; no `.py` under `src/` | yes |
| Nothing under `.claude/` is staged or committed | 0 `.claude/` paths in the commit | yes |
| No live GitHub or ClickUp call was made | not checkable from files | not verified |
| Ledger reads per ref (for example `map.md` 4, 4, 3; `select.md` 5, 1, 3; `assign.md` 6, 3, 4; `snapshot.md` 0, 2, 2) and "reads were fresh agents that never saw edit notes" | the ledger's own section counts match the report table for the section I read (`map.md`: 4, 4, 3, "all 11 held", "fixes made after read 3 have no read after them"); the fresh-agent claim is not checkable | counts yes (one section read; the rest not recounted), method not verified |
| "The last read of `dependencies.md`, `links.md`, `cards.md`, `intake.md`, `approve.md` and `return-contract.md` reported no disagreement that matters" | my readers found no disagreement in `dependencies.md`, but did find some in `links.md` (O3, low), `cards.md` (O1, O2), `intake.md` (O1, O2, O6), `approve.md` (A2, O4) and `return-contract.md` (A1, O2, O3); the claim is about what the builder's last reader reported | true of what its reader reported; five of the six refs are not clean |
| "Every other ref and `SKILL.md` reached the cap of three reads with the last read still reporting disagreements; no read followed those fixes" | an honest statement of exactly where my readers found most of table F (map, review, handoffs, return-contract, `SKILL.md` rows, command, guide) | yes |
| Tests: every added condition has a named key phrase with a paired negative | section 3: 273 of 284 added or changed sentences are pinned; 11 are not (listed) | partly |
| The two round-2 uncaught mutations (M10, M15) are pinned and caught | I re-ran both: caught | yes |
| The wave cell of ten error rows is pinned by its own phrase | consistent with my W class (15 of 38 caught); the other 23 wave cells and 35 of 38 exit cells are not pinned against a consistent edit | yes for the ten; the net is thin for the rest (Medium) |
| `make sync-dev`, `make verify-sync`, `make lint-architecture` (0 errors, 5 warnings), ruff on 1335 files | rerun, same numbers | yes |
| Full set 3333 passed, 3 skipped | rerun: 1252 + 11 + 728 + 35 + 92 + 1091 + 3 + 19 + 102 = 3333; skipped 2 + 1 = 3 | yes |
| The eight names the ClickUp tests import still import | all eight defined in the protocol test (checked by name) | yes |
| Size sweep: no new limit; only the review round count of three and the light profile's configured values | section 4 | yes |
| Mutation probe: 446 of 446 caught, files equal the working tree | `probe-output.log` exists in the worktree (`*.log` is gitignored, so it is not in the commit; the plan package's `artifacts/t16-probe-output.log` copy is committed) and its last lines say `total=446 caught=446 not_caught=0` and "the 17 files ... equal the working tree byte for byte". I did not run `probe.py`. By construction it cannot miss a pinned phrase | log lines yes; the figure proves little (section 3) |
| Open questions 1 to 12 carried forward and "each was checked against the code again" | a checker re-confirmed the code side of 12; I did not re-read 1, 10 and 11. A sample of the new ones, 13 to 24, against the code: 17 (`iterplan.py:935-936` returns ok with no `manifest.tsv`; `cards.py:370-376` then refuses), 18 (`iterplan.py:2262` `fromisoformat` against `apply.py:74-79`; reader 8 and checker U2 also confirm), 21 (`iterplan.py:757-768`, `state.py:782-789`) and 24 (`brief.py:99-123`, `workers.py:51-57`) all hold | yes for the sample |
| `E-ITER-CYCLE` entry, task-id collision, `E-ITER-USAGE` were I-2c items already accepted | not part of this commit | n/a |

Not supported by the files: none of the report's claims is false. The one claim that overreaches is the sweep's completeness ("every ref row and sentence read against the code by a second reader"): the fresh readers found 13 more verified sentences, which the report's own "Not verified" section half-concedes ("the last round still reported disagreements (21); all were fixed ... no fourth read confirmed it").

## 7. Findings graded

Grading rule used: Clay's bar for this round ("any rule table or told sentence that misstates or omits what the code enforces is Blocking"), and the round-2 rule for the rest (Medium is a real weakness nothing named rests on; Note is form only).

Blocking, re-read by me (table F in section 2). Each is a text edit; what changes if corrected is the one sentence, row or cell named, and for F5, F11, F13 also the matching `data/error-codes.json` cell (the both-ways test needs the same edit in the table). No code change. Consequence for a session that follows the text is small for F3, F6, F7, F10 and F13, and a visible wrong expectation for F4 (a replacement reviewer that does not come), F5 (a case that cannot happen is described as possible), F8 (a stop that does not happen when the file is amended before the first worker wave) and F1 and F2 (a ruling ignored without a word; a stop code the list does not know).

| id | File and line | One line |
|---|---|---|
| F1 | `refs/map.md:57` | `dependency` ruling value must be a full key or it is ignored |
| F2 | `refs/map.md:65` | Stops list omits `E-ITER-RUN-NOT-FOUND` and the other shared-driver stops that `refs/select.md:47` lists |
| F3 | `refs/map.md:44` | MAP-17 exemption is four fixed kinds of text, not "a text the build shortened" |
| F4 | `refs/review.md:9`, `refs/cards.md:17` | `check qa` counts any earlier worker id, so after a rebuild or take-over it stalls with no replacement |
| F5 | `SKILL.md:161`, `data/error-codes.json` | `E-ITER-KIND-NOT-APPROVED` inside an `apply` row "when the approval line drops `approved`" cannot happen |
| F6 | `refs/return-contract.md:7-9` | the first `result.md` is written before the ClickUp line and the record flip |
| F7 | `refs/handoffs.md:7`, `refs/refresh.md:9` | a stopped run another session holds, or with no lock, gives `E-ITER-RUN-LOCKED`, not the stop code |
| F8 | `commands/iteration-plan.md:38`, `docs/user-guide/commands.md:489` | "the next worker wave stops the run" only after a worker wave recorded the baseline |
| F9 | `docs/user-guide/commands.md:469` | "the line must name every open Decision row" is true for the plan review only |
| F10 | `refs/intake.md:11` | a non-user writer is `no` before "no daily branch" can make it `unknown`; a failed folder listing stops intake with `E-ITER-GH-READ` |
| F11 | `SKILL.md:128, 146` and JSON | `worker --end-check --wave <not worker wave>` gives `E-ITER-WORKER-STALLED` (exit 4), not `RUN-NOT-FOUND` |
| F12 | `refs/cards.md:25` | Stops omits `E-ITER-GH-READ` (exit 3) for the comment reads of `prepare` |
| F13 | `SKILL.md:145` and JSON | "an installed file hash changed" omits the team file |

Blocking if they hold, reader-reported and not re-read by me (every row of the last table of section 2; `consumer-unknown` for the ILLUSTRATIVE ones, because I did not establish who acts on the omitted case): 20 items. Of these, the COMPLETE-CLAIMING ones are the ones I would put first in an I-2e: 1 O2, 1 O4, 3 O3, 3 O4, 4 O3, 4 O6, 5 O2.

Medium:
- M1. 11 sentences added or changed by this commit have no pin; deleting any of them passes every test (section 3 list). The round-2 gap (M-1) was two sentences; the builder fixed those two and the class is still open.
- M2. The error table's wave, exit and "when" cells are not tied to the code and mostly not pinned: a consistent edit of `SKILL.md` and `error-codes.json` together passes for 23 of 38 wave cells, 35 of 38 exit cells and 7 of 37 "when" cells. A test that compares each code's wave and exit with `KNOWN_ERRORS` and the raise sites would close the whole class.
- M3. The builder's report offers 446 of 446 caught as evidence of the pin strength; the probe removes only phrases the test lists, so it cannot find an unpinned sentence (M1 shows 11). The figure is true and proves little.
- M4. Two items I downgraded after reading the code (a third, reader 3's A2, is a Note): `SKILL.md:163` (`E-ITER-WRITE-DRIFT` cell, partly covered by `refs/apply.md:10`) and `refs/cards.md:5` (project copy when neither other copy exists).
- M5. Round 2's code questions M-3 and M-4 (MAP-2 and `select` read the issue state from different files; a `person` ruling does not mark wave 5 stale) are still open with the owner (builder's questions 10 and 11).

Note:
- N1. `.dev/brainstorms/20261209-iteration-planning-skill/probe-i2d/probe.py` has a ruff F541 and a format difference (outside `src/ tests/`, outside CI).
- N2. The report says "one new commit"; there are two (`cd46219d0` and the docs-only `5459518ef`). `*.log` is gitignored, so `probe-output.log` is only in the worktree; the plan package keeps a committed copy (`artifacts/t16-probe-output.log`).
- N3. Code comments still describe a `NEXT wave=` line that no code prints (`state.py:597, 947`, `qa.py:85`, `iterplan.py:2500`) and say publish-prep calls `refuse_while_blocking` (`review.py:6, 400`).
- N4. Numbers given by the name of the code that holds them, not as numbers: 64 KiB config limit, batch size 14, worker id 64 characters, 5 and 4 character minimums, 20-minute deadline, the default skill names `iteration-clickup` and `pr-submit`.
- N5. `SKILL.md:127` could say that `E-ITER-NOT-A-PERSON-SESSION` is raised by the command file, not the driver (reader 6's false alarm).
- N6. 41 wording notes from the readers; examples in section 2.

## 8. Open code questions

For the owner. None is a text edit.

The builder's 24 (`result-build-i2d.md`, "Open questions for the design owner"), carried forward. I spot-checked 12, 17, 18, 21 and 24 against the code and they hold; the rest I did not re-read. Two of them have a new answer from my reading: question 14 (the review round count of three) is the review engine's own cap (`qa.py:123-125`, a ledger's `cap_reviews`), not a skill size cap, so keep it. Question 2 (`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT` and `-UNVERIFIED` are raised nowhere) was confirmed by reader 7, and the three rows say so.

New from this round:
1. `check qa` counts every worker id that ever held the stub and does not look for a `replaced` row (`iterplan.py:2055-2060`), while the cards path does (`workers.py:588-595`). After `prepare qa --rebuild` or `worker --take-over`, the first failed `check qa` stalls with no replacement. Decision: count only `replaced` rows (as cards does), or keep and say so.
2. The guard branches for `E-ITER-NOT-APPROVED` and `E-ITER-KIND-NOT-APPROVED` inside an `apply` row (`gh.py:673-681`) cannot be reached from `apply --approved`, because `filtered` removes dropped kinds first and `check_approved` runs before (`apply.py:60-68, 103-114`). Keep as defence in depth and stop describing them as reachable, or remove.
3. `worker --end-check --wave N` has no wave check (`iterplan.py:849-852`, `workers.py:478-481`): a wave with no start record is `E-ITER-WORKER-STALLED` (exit 4). Decision: refuse a non-worker wave with a usage error as `worker` start does, or keep.
4. `--amend-config` before the first worker wave: the edited file simply becomes the install baseline (`state.py:687-691`, `workers.py:256-263`). Probably intended; say so in the command.
5. A stopped run another session holds gives `E-ITER-RUN-LOCKED`, not the stop code (`state.py:179-192`). Probably intended; a text edit only.
6. A failed listing of the approvers folder (not a 404) stops intake with `E-ITER-GH-READ` (exit 3) rather than recording `unknown` (`intake.py:366-407`, the listing call is not in a `try`). Decision: record `unknown`, or keep.

## 9. What I could not verify

- The reflect run is a reduced form (section 2): no adversarial merge, no per-card calibration, no evidence-validator agent; executor class of the readers unknown beyond "reflect-reviewer". The readers' "no disagreement" lists are their word, not re-checked by me. Two readers compared `error-codes.json` with the table by eye, not by script (the both-ways test compares them by script and passes).
- 20 of the 39 reader findings were not re-read by me (last table of section 2); I re-read 19.
- The readers' not-read lists: the review engine's own code (reader 8 could not confirm that the engine sets `ESCALATE` at the third round, which `SKILL.md:113` and the guide `:469` rest on; reader 3 checked the engine's flags and exit codes only), the prompt and report templates (`prompt-qa.md`, `qa-report.md`, `links-report.md`, `card-file.md`), `data/tsv-schemas.json`, most of `lib/config.py` lines 420-540 (greps only), the write-execution body of `lib/apply.py`, `lib/gh.py` apart from the `Approved` guard and the refusals, the worker guard script and agent file, the gate ids G1 to G14 in `SKILL.md`, `snapshot.ongoing_rows`, `themes.parse_dependencies`, `links.check_slices`, `keys.parse_key`, `tables._cell`, `render.one_line`. Command-level behaviour that has no driver code (printing the usage block, `--config` refused with `--resume`, `--refresh`) is not checkable against code.
- The builder's per-task reviews, the fresh-agent method behind its reads, the part of the run the first session did before the restart, and "no live GitHub or ClickUp call was made". The user-guide statements "new on `master` after the `v6.1.0` tag" and "second increment" (the builder says it did not check them) I did not check either.
- `tests/cli/test_install_hooks.py` and the ClickUp skill's tests were not run; the builder's `probe.py` was not run (I wrote my own probe).
- Whether a pull request exists: not looked for.
- The readers' raw reports came to me as messages and are summarised in section 2, not copied; the 41 wording notes are not listed one by one.
- Whether the three mutation windows changed anything a reader read: the readers used the frozen, write-protected export `head`; the probe and the checks used other copies. I compared the touched files in the six probe copies with `head` after the run (0 differences).

