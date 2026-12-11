---
spec: observer-v03-real-traffic-validation
issue: 1172 (sub-issue of 1171)
variant: 1
persona: architect (maintainability and extension scaffolding)
written: 2026-12-10
code_base: origin/integration at 8ba750f63 (worktree ironbelly/issue-1172)
codegraph: not used; every code fact below was checked with Read or Grep on 2026-12-10
---

# Requirements specification: Observer v0.3 real-traffic validation (issue 1172)

## 1. Purpose

Issue 1172 asks for evidence, not features. The observer (`superclaude observe`, v0.1 plus the merged v0.2 sweep join) has only been checked on synthetic fixtures and one old read of 41 questions. This work runs the observer on real Orca traffic, measures the coordinator-question read, settles the burst-loss decision, writes the two #409 criterion verdicts, re-checks the sweep join (V-8) and the "could not determine" sweep result, and files every high or medium bug.

The architect's angle: the evidence is built as a small, repeatable pipeline with fixed boundaries (instruments, an isolated test Run, a counts-only evidence file, and publishing surfaces), so that the same run can be repeated for v0.4 and so that #727 release 1.105 (tests that replace the human check) can consume this run's evidence file as its input shape, without this issue building anything for #727.

## 2. Verified code and document facts this spec relies on

| ID | Fact | Source (read 2026-12-10) |
|---|---|---|
| K-1 | The question read is the fixed template `orchestration check --all --types question`, then `--run <id> --json` | `src/superclaude/cli/observe/adapter.py:31-32` |
| K-2 | The adapter refuses `send`, `ask`, `reply`, `run-use`, `run-create`, `inbox`, plain `check`, `--ack`, `--peek` before any call | `src/superclaude/cli/observe/adapter.py:34-50` |
| K-3 | One question read is one call with no paging | `src/superclaude/cli/observe/adapter.py:469-486` |
| K-4 | `WINDOW_ROWS = 100`; retention bound 1,000; a question missing from a later read stays, marked `no longer in source window`; no read marker, nothing is ever closed | `src/superclaude/cli/observe/questions.py:1-12`, `:21-23` |
| K-5 | `window_full` is set only when a read returned exactly 100 rows; it is the only in-product loss signal | `src/superclaude/cli/observe/questions.py:50`, `:140-142` |
| K-6 | Live polling every 15 s, cycle budget 15 s, backoff up to 60 s; 4 worker-list pages plus 1 message call per cycle with questions on | `src/superclaude/cli/observe/collector.py:41-47` |
| K-7 | `--once` supports `--questions`; with `--snapshot` it writes the snapshot once; with `--width` it prints the screen text instead of the record | `src/superclaude/cli/observe/commands.py:259-285` |
| K-8 | With the question link on, question text is shown on screen only, never in the record or snapshot; the link is on | `src/superclaude/cli/observe/commands.py:505-514`, `:70` |
| K-9 | The snapshot's `questions` group holds run id, state, `observedOpen`, `windowFull`, `retained`, `evicted`, and per item only `id`, `createdAt`, `ageSeconds`, `inWindow` | `src/superclaude/cli/observe/export.py:167-189` |
| K-10 | The interactive loop needs a terminal and exits 2 without one | `src/superclaude/cli/observe/commands.py:401-404` |
| K-11 | `NO_SOURCE_TOKEN` "no source: settled, frozen, cost"; the counts line adds `SETTLED`, `POLICY FROZEN` unavailable and `cost unavailable` | `src/superclaude/cli/observe/view.py:127-129`, `:1421-1423` |
| K-12 | `JOIN_ENABLED = True` for the dispatch-id join to the sweep | `src/superclaude/cli/observe/view.py:143-147` |
| K-13 | Fixture mode prints `SYNTHETIC FIXTURE <name>, not Orca data` | `src/superclaude/cli/observe/view.py:1349-1353` |
| K-14 | The session class "could not determine" comes from the fallback rule (no rule 1 to 8 matched) and from forced outcomes; the fallback adds `NOTE_NO_CONTRACT` for a settled row with no contract | `src/superclaude/cli/sweep/classify.py:459-471`, `:488-496`, `:89` |
| K-15 | `classify.py:593-613` is `removable()`, the worktree column of "safe to close"; it never returns "yes" and ends in "could not determine" by design in Phase 1 | `src/superclaude/cli/sweep/classify.py:592-613`, `:616-617` |
| K-16 | Guide: burst disclosure | `docs/user-guide/observer.md:77` |
| K-17 | Guide: "Elapsed time is not progress, and a missing cost is not zero cost" | `docs/user-guide/observer.md:157` |
| K-18 | Guide: nothing installs the sweep crontab; on 2026-12-03 the owner host crontab ran only `superclaude sweep ledger`; the suggested job line | `docs/user-guide/observer.md:139`, `:143` |
| K-19 | `sweep run` options: `--run` (repeatable), `--window`, `--root`, `--output` | `uv run superclaude sweep run --help`, run 2026-12-10 |
| K-20 | V-8 method and result: 36 of 36 ids match; the sweep wrote to a temp output folder | `.dev/issues/706/v8-runtime-check.md:7-26` |
| K-21 | Real rate 2026-11-17: 41 questions over about 66 hours, at most 6 per hour | `.dev/issues/409/bmad/spec-orca-observer/release-gates.md:66` |
| K-22 | `--run` is a fence: a terminal that holds no Run is refused (`consumer_fenced`); whether `check --all` ever consumes is UNVERIFIED; `message.id` identity on real traffic is UNVERIFIED | `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:46-47`, `:50` |
| K-23 | The only tested way to feed questions to a Run the reader holds: `run-create` in the reading terminal, then `send --to run:<id>` with `--type question` | `.dev/tasks/done/TASK-WF-release2OfTheOrc-20261111-203306/artifacts/t17-sample.md:19-20` |
| K-24 | Questions are answered through the coordinator, never the observer | `docs/user-guide/orchestrator-mode.md:106` |

Correction to the seed brief: it names `classify.py:593-613` as the source of the "could not determine" result. That range is the worktree column (K-15), which is "could not determine" for every worktree that has no blocking condition, by design. The session class comes from K-14. The record must say which of the two fields carried the 201-of-201 value before anything is filed (FR-014).

Correction to the observer's capture surface (K-7, K-8): `--once --questions --width <n>` prints the screen text, which carries question text. Redirecting that output to a file would break the #781 rule. Evidence capture therefore uses `--once --questions --run <id> --snapshot <file>` without `--width` (record text, no question text), and never saves screen text from a questions screen.

## 3. Architecture of the validation

Four parts with one-way data flow. No part writes to a production Run, and no part stores question text.

1. **Instruments (read only).** `superclaude observe --once --questions --run <id> --snapshot <tmp>/cycle-<n>.json` repeated at the product interval of 15 s (K-6), plus the interactive screen run by the owner for on-screen checks. `superclaude sweep run` once. `jq` over snapshot files. The adapter's forbidden set (K-2) is the mechanical guarantee that the observer itself cannot write.
2. **Test Run (the only Orca write target).** A plain Orca terminal opened for this test, a Run made in it with `run-create`, and synthetic questions sent with `send --to run:<id> --type question` (K-23). Every body is the fixed canary string `Q1172-SYNTHETIC-CANARY` so leak checks can grep for it.
3. **Evidence store (counts and ids only).** A private temp folder (mode 700) holds raw snapshots during the session and is deleted at the end. Only the derived evidence file (section 6) and the record are kept.
4. **Publishing surfaces.** Committed files under `.dev/issues/1172/evidence/`, and comments on #1172, #706, #726/#727 (same owner), #1171, plus new bug issues, all on `IronbellyOrg/IronClaude`.

Extension points, built only as documents: the runbook (FR-016) parameterises Run ids, durations and burst sizes; the evidence file carries a `schemaVersion` (FR-017). A later version or #727 release 1.105 reuses both without editing this issue's code.

## 4. Settled open questions

| OQ | Decision | Reason |
|---|---|---|
| 1. Where the dated record lives | Both. The full record and the counts file are committed under `.dev/issues/1172/evidence/` in the pull request; a comment on #1172 gives the summary counts and links to the committed files by commit permalink. | REQ-1172001 needs a link on #1172; the pull request needs a carrier; a committed counts file is diffable, survives comment edits, and is the input shape for 1.105. Committing is safe because the file holds counts and ids only (NFR-001). |
| 2. How to make a burst without touching production, and is one enough | Bursts are sent only into the test Run: one burst of 130 questions between two reads (the PR #586 shape) and one control burst of 90. Production traffic is only measured for its peak new questions per read interval. One over-cap burst plus one under-cap control is enough. | The 100-row window is fixed code (K-4, K-5), so one burst over 100 shows the cap loss deterministically. The control burst separates cap loss from any other loss: PR #586 lost 30 of about 415 with only 4 of them from the burst (26 unattributed, `.dev/analysis/20261117-issue-review/drafts/409.md:10`). The iteration-4 rule fires on any repeat, so more bursts add cost, not information. |
| 3. Can the agent act as "the person" | Partly. The agent may run every scripted step on the test Run and every read-only step (sweep, V-8 diff, counting) in the dedicated test terminal. The owner must (a) start the production read from a terminal already bound to a production coordinator Run, (b) do the interactive on-screen checks, and (c) confirm the burst-loss decision in chat. The record names the actor of every step. | A production read needs a terminal that holds that Run (K-22); binding one is a Run write the agent must not make on production. The issue's point is a person using the dashboard, and question text is visible only on screen (K-8), so only a person can check it without storing it. |
| 4. Sweep cron and the meaning of "one real sweep" | Record `crontab -l` on the owner host as a fact. "One real sweep" is one `superclaude sweep run` in the same session as V-8: the scheduled run's `latest.json` if the job exists, else one manual run with the guide's job command line (K-18) and `--run` for each Run in the session. Installing the cron job is out of scope. | The guide says nothing installs it (K-18). The decided block asks for one real sweep, not for a schedule change; the schedule belongs to #706. |
| 5. The 1.105 follow-up: file now or leave to #727 | Leave it to #727. Post one comment on #727 (already required by REQ-1172002) that names the committed evidence file and runbook as the input for 1.105. The done record says so. | #727 already lists 1.105 as its own step; a second issue duplicates tracking. Filing or building it here would edge toward the #727 gate. |
| 6. Token and subtotal sub-claims: "not applicable" or "met by absence" | "Met by absence", with the grep evidence, and not a gap. | The criterion is a prohibition (do not show these as progress); absence satisfies it. "Not applicable" reads as unchecked and leaves #1171 unable to tick the item. A guard test that keeps it absent is a 1.105 input, named in the #727 comment, not built. |

## 5. Functional requirements

Priority: MUST unless marked SHOULD. Actor: O = owner, A = agent, O/A = either.

### Preflight and isolation

- **FR-001 (REQ-1172001), O/A.** Before any read, record: UTC start time, host name, worktree commit SHA, `orca --version` output, `superclaude --version`, the reachability check result, and `crontab -l` output lines that name `superclaude` (no other lines).
- **FR-002 (REQ-1172001, constraint), A.** Open one plain Orca terminal for the test, run `run-create` in it, and record the new Run id. Every Orca write of this work (the `run-create` and the `send` calls) happens in that terminal against that Run. No `run-use`, `send`, `ask` or `reply` is ever run against a production Run. Every write argv is appended to a write log in the temp folder; the record quotes the count of writes and their verbs (never bodies).
- **FR-003 (constraint), A.** The test terminal must not be the terminal of this agent's own session or of any coordinator, because `run-create` binds the Run to the calling terminal (K-23). If no separate terminal can be opened, the test Run steps stop and the record says why.

### Question read on real traffic

- **FR-004 (REQ-1172001), O.** On at least one busy production coordinator Run, from a terminal that already holds it, run the snapshot loop at 15 s for at least 60 minutes. Record: reads attempted, reads ok, reads failed by code, distinct question ids seen, the most new ids seen in one interval, the number of reads with `windowFull` true, and questions per hour.
- **FR-005 (REQ-1172001), A.** Real-traffic counts are stated in the form the source allows: "sent" is not observable on a production Run, so the record states "read" (distinct ids) and "lost": 0 when no read had `windowFull` true, otherwise "unknown, at least one full read" with the count of full reads. The record must not present a production "sent" number.
- **FR-006 (REQ-1172001), A.** On the test Run, steady traffic: send 20 questions, one per 30 s, while the snapshot loop runs. Sent = `send` calls that exited 0; read = distinct ids in the snapshots; lost = sent minus read. The ids `send` returns, if any, are matched against read ids (UNVERIFIED whether `send` prints the message id).

### Fresh question survives a read

- **FR-007 (REQ-1172001), A then O.** On the test Run: read R0 (baseline ids); send one question; read R1 (the new id is present, `inWindow` true); wait at least two intervals; read R2 (the same id still present and `inWindow` true). The record lists the id, the three read times and the three `inWindow` values. In parallel the owner watches the interactive screen on the test terminal and confirms the question showed before and after a read.
- **FR-008 (REQ-1172003 criterion b), A.** If the id is missing at R2 while the Run still has fewer than 100 questions, the read consumed it: record that `check --all` consumes (register K-22, line 47) and file it as a high bug.
- **FR-009 (SHOULD), O.** After R2, answer the test question through the test terminal and read again (R3). Expected by design: still listed open, because no closure source exists (K-4). Recorded as a documented limit, not a bug.

### Burst loss

- **FR-010 (REQ-1172002), A.** On the test Run: read, send 90 questions as fast as the CLI allows, read; then read, send 130, read. Record per burst: sent, send duration, rows returned by the next read, `windowFull`, lost. Expected: control lost 0, burst lost 30 with `windowFull` true.
- **FR-011 (REQ-1172002), A.** Record the decision by the iteration-4 rule: if the 130 burst loses messages (expected), the decision is "file a fix issue". File it with the rule "the fix stores no question text" in its body, and name the measured production peak per interval from FR-004 so the fix issue can weigh urgency. If the control burst loses any message, file that as its own high bug: it is loss below the window and the rule does not cover it.
- **FR-012 (REQ-1172002), O/A.** Post one comment telling the owner of #726 and #727 (same person) the decision, the fix-issue link and the no-question-text rule; the same comment covers OQ 5. The owner confirms the recorded decision in chat; the agent records the confirmation line.

### Criterion verdicts

- **FR-013 (REQ-1172003).** Write two verdicts, each naming every file checked:
  - Criterion (a), "tokens, elapsed time, cost and subtotals are not shown as progress": token and subtotal sub-claims "met by absence" with the grep command and its zero result over `src/superclaude/cli/observe/` (the word "token" there is the `CountsToken` type); cost "met" (K-11); elapsed time "met" if the live screen labels ages as ages and the guide sentence holds (K-17). Cite the guide sentence by text, not by line number.
  - Criterion (b), "uses confirmed source contracts and marks unsupported coverage": a table of each entry in `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md` touched by this run, marked "confirmed by this run" (for example `message.id` identity, non-consuming read), "still unverified" or "refuted", and for each unsupported one, the screen text that marks it. Cite K-1, K-2, K-12 and K-20.
  - Any gap is fixed in this pull request only if it is a document fix; any code gap is filed (FR-019).

### Dashboard use, sweep and V-8

- **FR-014 (REQ-1172004), O/A.** Run the V-8 check by the method of K-20 on the Runs of this session, and one real sweep (OQ 4) in the same session. The sweep writes to the default `.dev/sweeps/` of the checkout the observer runs in, so the observer's join is exercised live. Record matched, observer-only and sweep-only id counts, and the sweep summary bound flags.
- **FR-015 (REQ-1172004), A.** Break down every "could not determine" in that sweep's JSON by field (session class versus the worktree column of "safe to close", K-14, K-15), by rule ("fallback" versus forced) and by note (count of `NOTE_NO_CONTRACT`). Link #954 when the no-contract note dominates. File a new sweep issue only for a cause #954 does not cover; the reason strings are its evidence.
- **FR-016 (REQ-1172004), O/A.** Post V-8 and the sweep result on #706, with the #954 link.
- **FR-017 (REQ-1172004), O.** The owner uses the interactive screen on a production Run for at least 15 minutes and on the test Run during FR-007 and FR-010, checking: the window-full notice appears after the 130 burst; question text shows on screen; the sweep columns join; the no-source token shows; no `SYNTHETIC FIXTURE` banner (K-13). Each finding gets a severity (high, medium, low) with a one-line reason.
- **FR-018 (REQ-1172004), A.** File each high or medium finding as its own issue on `IronbellyOrg/IronClaude` with reproduction commands and counts, never question text; list every filed link on #1172. Low findings are listed in the record only.
- **FR-019 (REQ-1172003), A.** A criterion gap that needs code is filed like FR-018 and linked from the verdict.

### Publishing and scaffolding

- **FR-020 (REQ-1172001..004), A.** Commit to the pull request: `.dev/issues/1172/evidence/<YYYYMMDD>-real-traffic.md` (record and verdicts), `.dev/issues/1172/evidence/<YYYYMMDD>-evidence.json` (FR-021), and `.dev/issues/1172/live-run-guide.md` (FR-022). Post on #1172 one comment with summary counts, the two verdict lines, the decision and every link. Post on #1171 the list of items it can now tick.
- **FR-021 (extension), A.** The evidence file has `schemaVersion: 1` and only these groups: `session` (FR-001 facts), `productionReads`, `testRun` (`steady`, `fresh`, `bursts[]`), `v8`, `sweepUnknowns`, `findings[]` (id, severity, issue link). Every value is a count, an id, a UTC time, a flag or a link.
- **FR-022 (extension), A.** The runbook follows the shape of `.dev/issues/409/live-test-guide.md` (numbered checks with a pass condition) and takes the Run ids, loop duration and burst sizes as named parameters, so a later run changes parameters, not steps.
- **FR-023 (constraint).** The done record states: nothing from #727 was built; 1.105 is left to #727 (OQ 5).

## 6. Non-functional requirements

- **NFR-001 No question text anywhere (#781).** No committed file, issue comment, log or kept temp file holds question text or payload bodies. Checks: `grep -rc Q1172-SYNTHETIC-CANARY` over committed files and posted comment drafts returns 0; the evidence file is checked against the key list of FR-021; no screen text of a questions screen is saved (section 2 correction). PTY session logging is off during interactive checks.
- **NFR-002 Read-only observer.** Only the K-1 template and the worker-list template reach Orca from the observer (K-2). All Orca writes are the FR-002 log, test Run only.
- **NFR-003 Reproducible and dated.** Every command is quoted verbatim with its UTC time and exit code; every verdict names files; every count can be recomputed from the evidence file.
- **NFR-004 Fork only.** Every GitHub write uses `--repo IronbellyOrg/IronClaude` or a `repos/IronbellyOrg/IronClaude/...` path. No Orca `--issue` or `--pr` flag.
- **NFR-005 Temp hygiene.** The temp folder is created with mode 700 under `/tmp`, raw snapshots are mode 600, and the folder is removed at the end; the record states removal.
- **NFR-006 Interruption tolerance.** The session may be cut by an Orca outage (one on 2026-12-09). Each phase writes its counts into the evidence file before the next starts, so a cut session keeps finished phases; a phase is rerun whole, never stitched.
- **NFR-007 No product code change.** The pull request changes only `.dev/issues/1172/` and, if a document gap is fixed, `docs/user-guide/observer.md`.

## 7. Committed versus posted

| Artifact | Committed in the PR | Posted on an issue | Never kept |
|---|---|---|---|
| Record and verdicts | `.dev/issues/1172/evidence/<date>-real-traffic.md` | summary and permalink on #1172 | |
| Counts and ids | `.dev/issues/1172/evidence/<date>-evidence.json` | | |
| Runbook | `.dev/issues/1172/live-run-guide.md` | named on #727 | |
| V-8 and sweep result | inside the record | full result on #706, #954 linked | sweep `latest.json` (gitignored, K-20) |
| Burst decision | inside the record | #1172, #726/#727 comment, fix issue | |
| Bugs | finding list in the record | one issue each, linked on #1172 | |
| #1171 tick list | | comment on #1171 | |
| Raw snapshots, write log | | | deleted with the temp folder |
| Question text, screen text of questions screens | | | never written |

## 8. Acceptance checks

| REQ | Check | Pass condition |
|---|---|---|
| REQ-1172001 | The #1172 comment links a committed record | Link resolves to a dated file at a commit; record has production read counts (FR-004, FR-005), test Run sent/read/lost (FR-006) and the fresh-question id with R0, R1, R2 times and `inWindow` values (FR-007) |
| REQ-1172001 | Counts recompute | Each number in the record equals the same field of the evidence file |
| REQ-1172002 | Decision recorded | Record and #1172 state "file a fix issue" (or "no repeat, accept" if the burst lost 0), with burst counts; fix issue exists and contains the no-question-text rule; #726/#727 comment exists; owner confirmation line recorded |
| REQ-1172003 | Two verdicts | Each verdict names its files; criterion (a) carries the grep command and its result; criterion (b) has the register table; every gap has a fix diff or an issue link |
| REQ-1172004 | Bugs filed | Every high or medium finding in the record has its own issue link, also listed on #1172 |
| REQ-1172004 | #706 updated | #706 comment has V-8 counts, the sweep summary, the "could not determine" breakdown and the #954 link |
| Constraints | Leak and write checks | NFR-001 grep returns 0; FR-002 write log shows only `run-create` and `send` against the test Run id; done record states the #727 gate was not crossed |

## 9. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| `check --all` consumes on read (K-22, unverified) | Fresh question vanishes; real counts undercount | FR-008 detects it on the test Run first; production loop starts only after FR-007 passes |
| `run-create` run in the wrong terminal | A worker or coordinator terminal is rebound | FR-003 forbids it; the record shows the test terminal id |
| Quiet production Run in the window | Real counts near zero, decision weakly grounded | Choose the busiest Run from a worker-list read; extend to 120 minutes; state the observed rate honestly |
| Question text leaks through `--width` output, scrollback logs or comment drafts | #781 broken | Section 2 correction, canary grep, logging off |
| Orca outage mid-session | Partial evidence | NFR-006 phase checkpoints |
| Sweep detail cut (`bound_reached`) | Fewer reason strings | Record the flag; rerun with fewer `--run` values |
| `send` rate limiting stretches the burst past one interval | Burst does not test the window | Record send duration; if over 15 s, read only after all sends finish and say so |
| #954 state unknown (UNVERIFIED) | Wrong link target | Read its state before linking; if closed, cite it and file only a new cause |

## 10. Out of scope

- Any change to observer or sweep code, including a burst-loss fix (filed, not built).
- Anything from #727, including the 1.105 tests (OQ 5) and two-way answering.
- Installing or changing the sweep cron job on the owner host.
- Any write to a production Run, and any use of the observer to answer questions (K-24).
- Load or capacity claims beyond the measured session (guide line on synthetic capacity, `docs/user-guide/observer.md:158`).

## 11. UNVERIFIED items carried into the run

- Whether `send` prints the new message id (FR-006).
- Whether `check --all` consumes for the Run's own terminal (FR-008 settles it).
- The exact field that held the 201-of-201 value in the PR #1151 run (FR-015 settles it for the new run; the old run is not in the repository).
- The current state of #954 and whether 194 of 195 lost contracts is the cause.
- The cause of the 26 unattributed losses in PR #586.

## 12. Traceability

| REQ | Requirements |
|---|---|
| REQ-1172001 | FR-001 to FR-007, FR-009, FR-020, FR-021 |
| REQ-1172002 | FR-010, FR-011, FR-012 |
| REQ-1172003 | FR-008, FR-013, FR-019 |
| REQ-1172004 | FR-014 to FR-018 |
| Constraints | FR-002, FR-003, FR-023, NFR-001 to NFR-007 |
| Extension scaffolding | FR-021, FR-022 |
