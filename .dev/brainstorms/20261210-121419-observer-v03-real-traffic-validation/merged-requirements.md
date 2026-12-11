---
spec: observer-v03-real-traffic-validation
issue: 1172 (sub-issue of 1171)
variant: 1
persona: architect (maintainability and extension scaffolding)
written: 2026-12-10
code_base: origin/integration at 8ba750f63 (worktree ironbelly/issue-1172)
codegraph: not used; every code fact below was checked with Read or Grep on 2026-12-10
---
<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A -->
<!-- Merge date: 2026-12-10T13:25:56Z -->

# Requirements specification: Observer v0.3 real-traffic validation (issue 1172)

## 1. Purpose

<!-- Source: Base (original, modified) — second paragraph aligned with Change #7 (record and extract file, no evidence-file input shape) during post-merge validation -->
Issue 1172 asks for evidence, not features. The observer (`superclaude observe`, v0.1 plus the merged v0.2 sweep join) has only been checked on synthetic fixtures and one old read of 41 questions. This work runs the observer on real Orca traffic, measures the coordinator-question read, settles the burst-loss decision, writes the two #409 criterion verdicts, re-checks the sweep join (V-8) and the "could not determine" sweep result, and files every high or medium bug.

The architect's angle: the evidence is built as a small, repeatable pipeline with fixed boundaries (instruments, isolated test Runs, a counts-only record and extract file, and publishing surfaces), so that the same run can be repeated for v0.4 and so that #727 release 1.105 (tests that replace the human check) can reuse this run's record and procedure as its input, without this issue building anything for #727.

## 2. Verified code and document facts this spec relies on

<!-- Source: Base (original, modified) — row K-8 corrected per Change #5 -->
| ID | Fact | Source (read 2026-12-10) |
|---|---|---|
| K-1 | The question read is the fixed template `orchestration check --all --types question`, then `--run <id> --json` | `src/superclaude/cli/observe/adapter.py:31-32` |
| K-2 | The adapter refuses `send`, `ask`, `reply`, `run-use`, `run-create`, `inbox`, plain `check`, `--ack`, `--peek` before any call | `src/superclaude/cli/observe/adapter.py:34-50` |
| K-3 | One question read is one call with no paging | `src/superclaude/cli/observe/adapter.py:469-486` |
| K-4 | `WINDOW_ROWS = 100`; retention bound 1,000; a question missing from a later read stays, marked `no longer in source window`; no read marker, nothing is ever closed | `src/superclaude/cli/observe/questions.py:1-12`, `:21-23` |
| K-5 | `window_full` is set only when a read returned exactly 100 rows; it is the only in-product loss signal | `src/superclaude/cli/observe/questions.py:50`, `:140-142` |
| K-6 | Live polling every 15 s, cycle budget 15 s, backoff up to 60 s; 4 worker-list pages plus 1 message call per cycle with questions on | `src/superclaude/cli/observe/collector.py:41-47` |
| K-7 | `--once` supports `--questions`; with `--snapshot` it writes the snapshot once; with `--width` it prints the screen text instead of the record | `src/superclaude/cli/observe/commands.py:259-285` |
| K-8 | With the question link on, the question payload text is shown on screen only, never in the record or snapshot; the plain-text record still carries each question's subject (K-28); the link is on | `src/superclaude/cli/observe/commands.py:505-514`, `:70` |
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
| K-25 | With no `--run`, `sweep run` calls `run-current` and reads only the Run bound to the calling terminal; the ledger is used only when no Run is bound | `src/superclaude/cli/sweep/commands.py:548-566`, `src/superclaude/cli/sweep/probes.py:472-482`; `sweep run --help`: "Default: the Run bound to this terminal" |
| K-26 | `sweep run` prints its whole JSON payload to stdout | `src/superclaude/cli/sweep/commands.py:612` (`click.echo(payload)`) |
| K-27 | The sweep JSON `asks` group holds each question (sanitized, never cut) and its option labels; the Markdown report can hold blocked-question text; the observer drops `asks` when it reads the file, which does not undo what the sweep wrote | `src/superclaude/cli/sweep/report.py:8-11`, `:450`, `:1001-1007`; `src/superclaude/cli/observe/sweepfile.py:1-5` |
| K-28 | Each plain-text record line of a questions read is `f"{q.qid} \| {q.text}"`, and `text` carries the question subject; `--once` prints the record whenever `--width` is not set | `src/superclaude/cli/observe/export.py:110-111`, `src/superclaude/cli/observe/view.py:1164`, `src/superclaude/cli/observe/commands.py:273-279` |
| K-29 | `superclaude` on PATH is a separate uv tool install (`/usr/local/bin/superclaude` -> `/opt/uv/tools/superclaude/bin/superclaude`, pinned to rev `51f0c9a13` on 2026-12-10); it and `uv run superclaude` both print version 6.1.0 | `/opt/uv/tools/superclaude/uv-receipt.toml`; `pyproject.toml:7` |
| K-30 | The observer reads the `latest.json` of the nearest `.dev/sweeps` above its working directory unless `--sweep-dir` is given | `src/superclaude/cli/observe/sweepfile.py:120-137` |
<!-- Source: Variant B, Sections 4 and 11, and invariant-probe INV-001 to INV-003 — merged per Change #5 (rows K-25 to K-30; row K-8 corrected per Change #5) -->

<!-- Source: Base (original, modified) — stale reference (FR-014) corrected to FR-015 per Change #47 -->
Correction to the seed brief: it names `classify.py:593-613` as the source of the "could not determine" result. That range is the worktree column (K-15), which is "could not determine" for every worktree that has no blocking condition, by design. The session class comes from K-14. The record must say which of the two fields carried the 201-of-201 value before anything is filed (FR-015).

<!-- Source: Variant B, Section 4 (FR-002) — merged per Change #6 -->
Correction to the observer's capture surface (K-7, K-8, K-28): `--once --questions` without `--width` prints the plain-text record, and every record line carries the question subject; with `--width` it prints the screen text, which carries question text too. Evidence capture therefore always discards stdout: `uv run --project <checkout> superclaude observe --once --questions --run <id> --snapshot <private file> > /dev/null`, and only the snapshot's `questions` group is extracted with `jq`. No stdout of a questions read and no screen text of a questions screen is ever saved.

## 3. Architecture of the validation

<!-- Source: Base (original, modified) — part 1 per Change #6, part 2 per Changes #8 and #9, part 3 per Change #7, part 4 per Change #18 -->
Four parts with one-way data flow. No part writes to a production Run, and no part stores question text.

1. **Instruments (read only).** `uv run --project <checkout> superclaude observe --once --questions --run <id> --snapshot <tmp>/cycle-<n>.json > /dev/null`, repeated every 15 s (K-6) during the test-Run phases, plus the interactive screen run by the owner for on-screen checks. Stdout of every questions read is discarded because each record line carries the question subject (K-28); only the snapshot's `questions` group is used, extracted with `jq`. `uv run --project <checkout> superclaude sweep run` once, with stdout to `/dev/null` (FR-014). `jq` over snapshot files and over named keys of `latest.json`. The adapter's forbidden set (K-2) is the mechanical guarantee that the observer itself cannot write.
2. **Test Runs (the only Orca write target).** A plain Orca terminal opened for this test and, after the owner's go (FR-002), one Run made in it with `run-create` for the steady phase and the fresh question and one for each burst; synthetic questions are sent with `send --to run:<id> --type question` (K-23). Every body is `Q1172-SYNTHETIC-CANARY-<n>`, where n is the message counter in its phase, so leak checks can grep for it and each message is distinct.
3. **Evidence store (counts and ids only).** A private temp folder (mode 700) holds the raw snapshots, the write log, the sender id lists, production Run and message ids, and sweep stderr during the session, and is deleted at the end. Only the record and the extract file (FR-020, FR-021) are kept.
4. **Publishing surfaces.** Committed files under `.dev/issues/1172/evidence/`, and comments on #1172, #706, #726, #727 and, when FR-015 says so, #954, plus new bug issues, all on `IronbellyOrg/IronClaude`.

<!-- Source: Variant B, Sections 2 and 6 — merged per Change #7 -->
Reuse: the record's numbered procedure (FR-022) names the Run ids, the read gap, the burst sizes and the message total as parameters, so v0.4 or #727 release 1.105 can repeat the run by changing parameters, not steps. No schema and no second file are built for reuse.

<!-- Source: Variant B, Section 3 — merged per Change #23 -->
### Evidence classes and counting rules

| Class | Source | Orca writes | Used for |
|---|---|---|---|
| E1 production reads (FR-004, FR-005) | Two `--once --questions` reads of one busy production Run, from the terminal that holds it | None | Real rate, peak per interval, whether the read window fills |
| E2 test-Run steady phase and bursts (FR-006, FR-010) | Throwaway test Runs, synthetic canary messages, `--once` reads | Yes, test Runs only | Sent, read and lost under steady and burst load |
| E3 fresh question (FR-007 to FR-009) | The steady Run, one message, reads R0 to R2 (R3 optional) | Yes, one message, plus an optional `reply` | Survival across a read |

Counting rules (by id, never by text):

- Peak rate: bucket the snapshot `createdAt` values into 15 s intervals and into hours; one read holds the Run's history up to 100 rows.
- E1 has no sender list, so production sent and lost are "unknown" (FR-005).
<!-- Source: Variant C, Section 4 (FR-002) — merged per Change #28 -->
- Accounting for E2 and E3 is keyed by (Run id, message id). S is the set of accepted sends with a confirmed message id (or the FR-006 fallback); R is the set of distinct ids in the phase's snapshots, including its drain reads; read is the size of S ∩ R; lost is the number of ids in S missing from R after the stated drain reads.
- Attempted, accepted, failed and unresolved sends, duplicate observations and unmatched source ids are recorded separately. A send without an accepted id is unresolved: it is neither sent nor lost.
- Sent = read + lost is enforced only for phases with complete reconciliation (NFR-006).

## 4. Settled open questions

<!-- Source: Base (original, modified) — OQ 1 per Change #7, OQ 2 per Change #11, OQ 3 per Change #8, OQ 4 per Change #1, OQ 5 per Change #19; OQ 6 reason aligned with Change #19 during post-merge validation -->
| OQ | Decision | Reason |
|---|---|---|
| 1. Where the dated record lives | Both. The record and the extract file (FR-020, FR-021) are committed under `.dev/issues/1172/evidence/` in the pull request; a comment on #1172 gives the summary counts and links to the committed record by commit permalink. | REQ-1172001 needs a link on #1172; the pull request needs a carrier; a committed counts file is diffable and survives comment edits. Committing is safe because the file holds counts and ids only (NFR-001). |
| 2. How to make a burst without touching production, and is one enough | Bursts are sent only into throwaway test Runs, one fresh Run per burst: 60, 100 and 130 messages, each read once after its sends finish (FR-010). Production traffic is only measured for its rate and peak (FR-004). One over-cap burst is enough to trigger the iteration-4 rule; the 60 and 100 bursts show the boundary below and at the cap. | The 100-row window is fixed code (K-4, K-5), so one burst over 100 shows the cap loss deterministically. The 60 burst separates cap loss from other loss: PR #586 lost 30 of about 415 with only 4 of them from the burst (26 unattributed, `.dev/analysis/20261117-issue-review/drafts/409.md:10`). The 100 burst shows `windowFull` firing with nothing lost. A second 130 burst adds cost, not information, and a fresh Run per burst keeps older messages from crowding the window. |
| 3. Can the agent act as "the person" | Partly. After the owner's go in chat (FR-002), the agent may run every scripted step on the test Runs in the dedicated test terminal, and every read-only step (sweep, V-8 diff, counting), the sweep never from that terminal (FR-014). The owner must (a) give that go, (b) take the production reads from a terminal already bound to a production coordinator Run, (c) do the interactive on-screen checks, and (d) confirm the burst-loss decision in chat. The record names the actor of every step. | A production read needs a terminal that holds that Run (K-22); binding one is a Run write the agent must not make on production. The issue's point is a person using the dashboard, and question text is visible only on screen (K-8), so only a person can check it without storing it. |
| 4. Sweep cron and the meaning of "one real sweep" | Record `crontab -l` on the owner host as a fact. "One real sweep" is one `superclaude sweep run` in the same session as V-8: the scheduled run's `latest.json` if the job exists, else one manual run as FR-014 step 2 gives it (one `--run` per production Run of the step-1 snapshot, never a test Run, stdout to `/dev/null`). Installing the cron job is out of scope. | The guide says nothing installs it (K-18). The decided block asks for one real sweep, not for a schedule change; the schedule belongs to #706. |
| 5. The 1.105 follow-up: file now or leave to #727 | Leave it to #727. The done section (FR-023) names release 1.105 as #727's own step and lists each step of this run that a test could replace; no ticket is filed and no 1.105 comment is posted. | #727 already lists 1.105 as its own step; a second issue duplicates tracking. Filing or building it here would edge toward the #727 gate. |
| 6. Token and subtotal sub-claims: "not applicable" or "met by absence" | "Met by absence", with the grep evidence, and not a gap. | The criterion is a prohibition (do not show these as progress); absence satisfies it. "Not applicable" reads as unchecked and leaves #1171 unable to tick the item. A guard test that keeps it absent is a 1.105 input, named in the done section (FR-023), not built. |

## 5. Functional requirements

Priority: MUST unless marked SHOULD. Actor: O = owner, A = agent, O/A = either.

### Preflight and isolation

<!-- Source: Base (original, modified) — FR-001 replaced per Change #2 to close INV-002 (wording merged from Variants A, B and C) -->
- **FR-001 (REQ-1172001), O/A.** Before any read, record: UTC start time, host name, worktree commit SHA (`git rev-parse HEAD`), `orca --version` output, the reachability check result, and the `crontab -l` output lines that name `superclaude` (no other lines). Build identity (INV-002): every observer and sweep step the agent runs uses `uv run --project <checkout> superclaude ...`, so that the code that runs is this checkout at the recorded SHA. Before the first step, `uv run --project <checkout> python -c 'import superclaude; print(superclaude.__file__)'` must print a path inside the checkout, and the record holds that path. The record lists the exact command prefix, `command -v superclaude` and the `superclaude --version` string, and states that the version string alone does not identify the build: the checkout and the PATH tool install both printed 6.1.0 on 2026-12-10 (K-29). Any step run with the PATH `superclaude` instead, such as the owner's interactive screen or a scheduled sweep, is named in the record as a separate build, with the `rev` from `/opt/uv/tools/superclaude/uv-receipt.toml`. If `git log <rev>..HEAD -- src/superclaude/cli/observe src/superclaude/cli/sweep` is not empty, the step is marked as run on a different build, and its verdict cites files at that revision.
<!-- Source: Variant B, Section 4 (FR-001, FR-006) — merged per Change #8 -->
- **FR-002 (REQ-1172001, constraint), O then A.** Before the first Orca write, the owner gives a go in chat that names: the number of throwaway test Runs (one steady Run plus one per burst, four with the default sizes), the burst sizes, the fresh message, the total synthetic-message count, and whether the optional FR-009 `reply` is allowed. The agent quotes the go, with its date, in the record. Then, in one plain Orca terminal opened for the test (FR-003), the agent runs `run-create` for each Run of the go when that Run's phase starts, and records each new Run id. Every Orca write of this work (the `run-create` calls, the `send` calls and, only if the go allows it, one `reply`) happens in that terminal against those Runs. No `run-use`, `send`, `ask` or `reply` is ever run against a production Run. Every write argv is appended to a write log in the temp folder, with message bodies shown as `<canary body>`; the record quotes the count of writes and their verbs, never bodies. The record carries an action ledger, built from the write log, that groups every action into four classes: source reads, local evidence writes, issue writes, and test-Run-only Orca writes. Any unexpected production write stops the session and is a high finding. The total in the go is the sum of the planned phases plus a reserve: with the default sizes, 1 smoke send, 20 steady, 1 fresh and bursts of 60, 100 and 130 make 312, and the go names a total of at most 350; a send beyond the total in the go is a write outside the go, which stops the session, and a rerun that would pass it needs a new go.
<!-- Source: Base (original, modified) — sentence appended per Change #36 (INV-007) -->
- **FR-003 (constraint), A.** The test terminal must not be the terminal of this agent's own session or of any coordinator, because `run-create` binds the Run to the calling terminal (K-23). If no separate terminal can be opened, the test Run steps stop and the record says why. Every read of a Run, including drain and rerun reads, is finished before the next `run-create` in the test terminal, because each `run-create` moves the terminal's binding and earlier Runs are then refused (`consumer_fenced`, K-22); a phase whose Run is no longer bound is rerun in a new Run, not read again.

### Question read on real traffic

<!-- Source: Variant B, Sections 3 and 4 (FR-003) — merged per Change #10 -->
- **FR-004 (REQ-1172001), O.** After FR-007 and FR-008 have passed, on at least one busy production coordinator Run, from a terminal that already holds it, the owner takes two snapshot reads at least 60 minutes apart: `uv run --project <checkout> superclaude observe --once --questions --run <id> --snapshot <tmp>/prod-<n>.json > /dev/null`. Record per read: UTC time, read ok or failed with its code, row count, `windowFull`, the peak per 15 s interval and per hour from bucketing the snapshot `createdAt` values, and the number of new ids between the two reads (a count only). If no new question arrives in the gap, say so; the whole-history peak (up to 100 rows) still stands as the rate evidence, labelled "observed-sample peak" with the times it covers. State the 2026-11-17 reference (K-21) beside the new figures. Production Run ids and message ids stay in the private temp folder and are never committed or posted (FR-021).
<!-- Source: Variant C, Section 4 (FR-002) — merged per Change #26 -->
- **FR-005 (REQ-1172001), A.** Production "sent" and "lost" are recorded as "unknown": there is no sender-side id count on a production Run, and `windowFull` false rules out truncation inside one read but not a consuming read or a missed read. The record states production "read" as a count of distinct ids, together with the number of reads with `windowFull` true, and never presents a production sent or lost number. The record says in one line that the sent, read and lost figures that meet REQ-1172001 come from the test-Run phases (FR-006, FR-007, FR-010), while production sent and lost are "unknown", and the owner's chat confirmation in FR-012 also confirms that reading.
<!-- Source: Variant C, Section 4 (FR-003) — merged per Change #27 -->
- **FR-006 (REQ-1172001), A.** Steady phase, in the steady Run (the first test Run): send 20 questions, one every 30 s, while the snapshot loop of section 3 runs every 15 s, so that at least one successful read falls between consecutive sends. A send with no successful read since the previous send is recorded, and the phase's completeness status says so (NFR-006). Sent, read and lost follow the counting rules of section 3, keyed by Run id and message id. Before the steady phase, one smoke send into the steady Run decides the counting method and is not counted in any measured phase (the extract keeps it as its own smoke phase, FR-021): if `send` prints the new message id, S is the set of returned ids; if it does not, S is the count of `send` calls that exited 0 in that dedicated Run, matched against the distinct read ids, and the record names the method used for every phase.

### Fresh question survives a read

<!-- Source: Base (original, modified) — Run named per Change #47; screen schedule per Change #35 (INV-006) -->
- **FR-007 (REQ-1172001), A then O.** On the steady Run, after the steady phase and while it holds fewer than 100 questions: read R0 (baseline ids); send one question; read R1 (the new id is present, `inWindow` true); wait at least two intervals; read R2 (the same id still present and `inWindow` true). The record lists the id, the three read times and the three `inWindow` values. The owner watches the interactive screen on the test terminal and confirms that the question showed before and after a read, but the screen and the agent's `--once` reads never run at the same time: the owner opens the screen after R1, closes it before R2 and opens it again after R2 (and in FR-010 opens it only after each post-burst read), and the record gives this schedule with times.
<!-- Source: Base (original, modified) — sentence appended per Change #34 (INV-005) -->
- **FR-008 (REQ-1172003 criterion b), A.** If the id is missing at R2 while the Run still has fewer than 100 questions, the read consumed it: record that `check --all` consumes (register K-22, line 47) and file it as a high bug. At R0, R1 and R2 the agent also takes `delivered_at` for the fresh id from a read-only `orca orchestration check --all --types question --run <steady Run> --json` in the test terminal, using `jq` on that one field (no text printed); a value that turns non-null after an observer read is filed as a high bug, and because `delivered_at` stayed null even after a consuming read on probe Runs (`unverified-register.md:51`), the record states that the guard covers what `check --all` returns and does not prove that the coordinator's own delivery path is undisturbed.
<!-- Source: Base (original, modified) — reply gated by the owner's go per Change #8 -->
- **FR-009 (SHOULD), O.** After R2, answer the test question through the test terminal, only if the owner's go allowed it (FR-002), and read again (R3). Expected by design: still listed open, because no closure source exists (K-4). Recorded as a documented limit, not a bug.

### Burst loss

<!-- Source: Variant B, Sections 2, 4 (FR-004) and 9 — merged per Change #11 -->
- **FR-010 (REQ-1172002), A.** Three bursts, B1 = 60, B2 = 100 and B3 = 130, each in its own fresh test Run made by `run-create` in the test terminal (FR-002). Per burst: one `--once` read of the empty Run (expecting an empty OK state, not `consumer_fenced`); send the burst as fast as the CLI allows; one `--once` read after all sends have finished. Record per burst: Run id, attempted, accepted, failed and unresolved sends, S, R and L (section 3 counting rules), send start and end times, rows returned, and `windowFull`. Expected from the code (a check on understanding, not a pass condition): B1 L = 0 with the flag off; B2 L = 0 with the flag on (a known false alarm, K-5); B3 L = 30 with the flag on. The result is labelled "post-burst worst case" (a source-window probe) and is kept apart from "live loop observed" (what the owner's screen showed, FR-017); a reproduction at the normal 15 s interval is not claimed when the sends took longer than 15 s. Before a burst's L is put down to the 100-row cap, the row count of a read-only `orca orchestration check --all --types question --run <burst Run> --json`, taken right after the post-burst read and counted with `jq length` (no text printed), is compared with the snapshot item count, and any difference is recorded as "rows skipped by the parser", not as cap loss.
<!-- Source: Variant B, Section 4 (FR-008), with Variant C, Section 4 (FR-005) read-only rule and no-loss phrase — merged per Change #14 -->
- **FR-011 (REQ-1172002), A.** Record the decision by the iteration-4 rule. If B3 loses messages (L greater than 0), the decision is "file a fix issue": file one issue on `IronbellyOrg/IronClaude` whose body states that the fix stores no question text (ids and counts only, the #781 rule) and keeps the observer read-only, and gives the measured L, the production peak from FR-004, the longest gap between reads the observer can have (backoff up to 60 s, K-6, and longer during an Orca outage), and the fact that the read is one call with no paging (K-3), so a fix is likely an Orca-side or read-cadence change; `orca orchestration check --help` is re-read when filing. If B3 loses nothing, the decision is "no loss observed at the measured rates", the owner's explicit acceptance is recorded (FR-012), and the earlier burst-loss evidence is not repealed. If B1 or B2 loses any message, that is filed as its own high bug: loss at or below the window, which the rule does not cover. If no over-cap burst completes (unresolved sends, an Orca outage or the message total of FR-002), the decision recorded is "not decided: burst check incomplete", with the reason, the done status is "blocked" (FR-023), and the owner is asked in chat whether to rerun.
<!-- Source: Variant B, Section 4 (FR-008) — merged per Change #15 -->
- **FR-012 (REQ-1172002), O/A.** Post one comment on #726 and one on #727 (same owner), each with the decision, the burst counts, the fix-issue link and the no-question-text rule; #726 needs it because a vote keyed by (Run id, message id) can be complete only if the retained list is complete. The owner confirms the recorded decision in chat, on either branch of FR-011, and the agent records the confirmation line. The release 1.105 handoff is not posted; it lives in the done section (FR-023).

### Criterion verdicts

<!-- Source: Base (original) -->
- **FR-013 (REQ-1172003).** Write two verdicts, each naming every file checked:
  <!-- Source: Variant B, Sections 2 (OQ-6) and 4 (FR-009) — merged per Change #16 -->
  - Criterion (a), "tokens, elapsed time, cost and subtotals are not shown as progress": one verdict per sub-claim, each naming the files read.

    | Sub-claim | Verdict | Evidence and files |
    |---|---|---|
    | Tokens | Met by absence: no token figure exists | the grep command and its zero result over `src/superclaude/cli/observe/view.py`, `render.py`, `export.py` and `parse.py` (the word "token" there is the `CountsToken` type and argv tokens) |
    | Subtotals and total spend | Met by absence | the same grep; the guide sentence of K-17 |
    | Cost, settled, policy frozen | Met: shown as unavailable (K-11) | `view.py:127-128`, `:1421-1423`, `:1427`; `tests/observe/test_view.py`, `tests/observe/test_render.py`, `tests/observe/golden_release1_surface.json` |
    | Elapsed time is not progress | Met if the live screen labels ages as ages (the owner's look, FR-017) and the code agrees | ages are shown only as ages of data or questions at `view.py:282,296,1176,1299`; a search for progress, percent, ETA and remaining in the same files finds no figure shown as progress; the guide sentence of K-17 |

    The guide sentence ("Elapsed time is not progress, and a missing cost is not zero cost") is cited by its words, not by line number alone: the issue points at line 138, and the sentence was at line 157 on 2026-12-10. The same holds for `view.py` line 128 (`NO_SOURCE_TOKEN`).

    <!-- Source: invariant-probe INV-016 — merged per Change #45 -->
    The token, subtotal and progress-word searches also cover `src/superclaude/cli/observe/sweepfile.py` and the files under `src/superclaude/cli/sweep/` that produce the summary, recommendation and evidence text shown in a row's detail when `JOIN_ENABLED` is true (K-12), and the verdict names them.
  <!-- Source: Variant B, Section 4 (FR-010) — merged per Change #17 -->
  - Criterion (b), "uses confirmed source contracts and marks unsupported coverage", in three parts. (1) Read paths are fixed templates (K-1), and every other argv is refused before any call (K-2). (2) Walk every row of the UNVERIFIED table at `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:41-67` and the "Seen on probe Runs and the coordinator's own Run only" list (`:29-37`), and give each row one outcome: "confirmed by this run" (with the evidence line), "still unconfirmed and marked on screen" (with the on-screen wording, taken from the snapshot or the guide, never question text), or "unconfirmed and not marked" (a gap, FR-019). Items this run can confirm include `message.id` form and stability on real traffic, the non-consuming read (FR-007, FR-008), `--types question` server filtering, and the 100-row cap after the filter (FR-010). (3) The dispatch-id join: K-12, K-20, and this session's V-8 (FR-014).
  <!-- Source: Base (original) -->
  - Any gap is fixed in this pull request only if it is a document fix; any code gap is filed (FR-019).

### Dashboard use, sweep and V-8

<!-- Source: Variant B, Section 4 (FR-012) — merged per Change #12, amended with Variant C's conflicting-id count and --sweep-dir -->
- **FR-014 (REQ-1172004), O/A.** V-8 and one real sweep, in one session, in this order:
  1. Whole-host observer read: `uv run --project <checkout> superclaude observe --once --snapshot <tmp>/v8-before.json --sweep-dir <checkout>/.dev/sweeps > /dev/null` (no `--questions`, so no Run binding is needed). The production Runs whose workers appear in it are the sweep's Run list.
  2. The sweep (OQ 4): the scheduled run's `latest.json` if the job exists and meets the conditions below, otherwise one manual `uv run --project <checkout> superclaude sweep run --root <checkout> --run <id> [--run <id> ...] > /dev/null 2> <tmp>/sweep-stderr.txt`, with a 10-minute limit; a cut run is recorded as partial.
  3. A second observer read that joins the new `latest.json`: the command of step 1 with `<tmp>/v8-after.json`.
  4. Record, in the record and on #706: observer rows, sweep rows, matched, observer-only, sweep-only and conflicting dispatch ids, the count (not a list) of ids not of the form `ctx_` plus 12 hex digits, the number of snapshot rows that carry `sweepLifecycle` against the total, `bound_reached` from the sweep summary, and the collection times of steps 1 to 3. `--sweep-dir <checkout>/.dev/sweeps` is passed on every observer read that joins, so that the observer reads this checkout's sweep file (K-30).

  <!-- Source: invariant-probe INV-001 (wording merged from Variants A, B and C) — merged per Change #1 -->
  Sweep scope (INV-001). The V-8 and "could not determine" sweep runs with one `--run <id>` per production Run whose workers appear in the step-1 observer snapshot. It never names a throwaway test Run, is never run from the isolated test terminal (which `run-create` binds), and never relies on the default binding: with no `--run`, `sweep run` calls `run-current` and reads only the Run bound to the calling terminal, and it uses the ledger only when no Run is bound (K-25). The record compares `scope.runs` from the sweep JSON with the observer's Run set, and gives the number of Runs in each set and in both; the Run ids themselves stay in the private temp folder (FR-021). Matched and one-sided id counts are taken only over workers of Runs that are in both sets. A "matched 0 of 0" row is not a V-8 result: at least one shared id must join. A "not reproduced" verdict against the original 201-of-201 run is allowed only when the two Run populations are shown to be comparable; otherwise the comparison is recorded as "not comparable (limited in scope)".

  <!-- Source: invariant-probe INV-003 (wording merged from Variants A, B and C) — merged per Change #3 -->
  Sweep output (INV-003). Stdout of every `sweep run` goes to `/dev/null`, because the command prints its whole JSON payload (K-26) and the payload's `asks` group holds question text and option labels (K-27). The command writes its report and `latest.json` itself. Stderr goes to a mode-600 file in the private temp folder and is never printed; only its line count and the sweep exit code are reported. Counts are taken only with `jq` on named keys of `latest.json`: `scope`, `counts`, `summary`, the row ids, and the worktree `removable` and `removable_reason` fields. The `asks` key is never projected, printed or copied, and no tool transcript, record or comment holds the sweep's raw JSON or report.

  <!-- Source: Variant C, Section 5 (NFR-002), remedy as settled in debate — merged per Change #29 -->
  Sweep privacy (disclose and contain). The sweep's `latest.json` and report hold question text (K-27). Before the first sweep, the agent records the output of `git check-ignore <checkout>/.dev/sweeps/latest.json` and the names (only) of the files that `sweep run` writes under `<checkout>/.dev/sweeps/`; the files stay local and gitignored, are read only through the `jq` keys of the sweep-output paragraph, and the record states the hazard. The sweep is not blocked for this reason.

  <!-- Source: invariant-probe INV-012 — merged per Change #41 -->
  A scheduled sweep's `latest.json` counts as the session's sweep only if its report time (from the JSON, else the file modification time) falls after the step-1 snapshot of this session, it was written to `<checkout>/.dev/sweeps/`, and its `scope.runs` covers every production Run of step 1; otherwise the manual sweep of step 2 runs.
<!-- Source: Variant B, Section 4 (FR-013) — merged per Change #13 -->
- **FR-015 (REQ-1172004), A.** From the session's `latest.json`, using only the `jq` keys of FR-014, count rows per session class and, separately, worktrees by `removable` and `removable_reason`, and the `safe_to_close` values. The verdict keeps three meanings apart, because the same words appear in three fields: the session class "could not determine" (K-14), broken down by rule ("fallback" versus forced) and by the count of `NOTE_NO_CONTRACT`; the worktree `removable` field, which ends in "could not determine" for any worktree with no blocking condition and never returns "yes" (K-15), so 201 of 201 there is by design; and the `safe_to_close` values (`src/superclaude/cli/sweep/classify.py:616-634`). The record selects one row of this outcome table:

  | Finding | Action |
  |---|---|
  | Session class is not 201 of 201 any more (changed by #1207 and #1211), and the populations are comparable (FR-014) | Record "not reproduced", with counts per class; no new issue |
  | Reproduced, and the notes are "no contract read" (`NOTE_NO_CONTRACT`, `classify.py:89`) | Comment on #954 with the counts and reason strings; no new issue |
  | Reproduced with another cause | File one sweep issue (FR-018), linking #954, #766 and #939 |
  | Only the `removable` field is all "could not determine" | Record "by design (`classify.py:613`)"; if the guide or report wording lets a reader take it for a failure, that wording is a document gap (FR-019) |

  The current state of #954 is read before any comment or link is posted. In every row, #706 links #954 (FR-016).
<!-- Source: Base (original, modified) — FR-016 replaced per Change #4 to close INV-004 -->
- **FR-016 (REQ-1172004), O/A.** Post on #706 one comment that records both the V-8 result and the sweep result (FR-014, FR-015) and links #954 in every outcome row of FR-015, including "not reproduced" and "by design (`classify.py:613`)", each time with the per-class counts. Only a comment on #954 itself, or a new sweep issue, depends on the outcome row. The phrase "where it applies" is not used for the #954 link anywhere in this spec.
<!-- Source: Base (original, modified) — production session per Change #42 (INV-013); severity definitions from Variant C, Section 4 (FR-009) per Change #30 -->
- **FR-017 (REQ-1172004), O.** The owner uses the interactive screen on a production Run for at least 15 minutes and on the test Runs during FR-007 and FR-010, checking: the window-full notice appears after the 130 burst; question text shows on screen; the sweep columns join; the no-source token shows; no `SYNTHETIC FIXTURE` banner (K-13). On the production Run the interactive session runs without `--questions` (worker list and sweep join only, no Run binding needed, so the coordinator's terminal is not occupied), and only after FR-007 and FR-008 have passed; the question-screen checks (the window-full notice and question text on screen) are made on the test Runs. Each finding gets a severity with a one-line reason: high is a production safety violation or a disclosure; medium is lost questions or a misleading reading that affects supervision; low is anything else, which stays in the record and is never hidden inside a passing verdict.
<!-- Source: Base (original, modified) — defect-issue content from Variant C, Section 4 (FR-009) per Change #30 -->
- **FR-018 (REQ-1172004), A.** File each high or medium finding as its own issue on `IronbellyOrg/IronClaude` with reproduction commands and counts, never question text; list every filed link on #1172. Low findings are listed in the record only. Each issue holds the revision, the UTC time, safe reproduction commands, the expected and observed result, the affected requirement, text-free evidence (counts and ids), a concrete regression expectation, and whether the defect was seen once or repeated; when an issue for the same defect already exists, it is linked instead of filing a duplicate.
<!-- Source: Base (original) -->
- **FR-019 (REQ-1172003), A.** A criterion gap that needs code is filed like FR-018 and linked from the verdict.

### Publishing and scaffolding

<!-- Source: Variant B, Sections 4 (FR-003, FR-007) and 6 — merged per Change #7 -->
- **FR-020 (REQ-1172001..004), A.** Commit to the pull request exactly two new evidence files: `.dev/issues/1172/evidence/real-traffic-record-<YYYYMMDD>.md` (the record: every step with its UTC time, command, exit code and build, the counts, the two verdicts, the burst-loss decision, the V-8 and sweep section, the finding list, the procedure of FR-022 and the done section of FR-023) and `.dev/issues/1172/evidence/questions-extract-<YYYYMMDD>.json` (FR-021). Post on #1172 one comment with the summary counts, the two verdict lines, the decision and every link, with the record linked by commit permalink.
- **FR-021 (REQ-1172001), A.** The extract file holds, for each test-Run phase only (smoke, steady, fresh, B1, B2, B3, and any rerun as its own phase), the Run id, the phase name, the accepted sent id set S, the unresolved send count, and the `questions` group of each snapshot of that phase (per item `id`, `createdAt`, `ageSeconds`, `inWindow`, plus the group's counts, K-9). Production Runs appear only in the record, as counts and peak figures; no production Run id or message id is committed or posted. Every value is a count, an id, a UTC time, a flag or a phase name, and `jq 'keys'` on every object returns only `runId`, `phase`, `sent`, `unresolved`, `questions`, or a key that the snapshot `questions` group already has (K-9).
- **FR-022 (REQ-1172001), A.** The record includes the procedure as numbered steps, each with its command as run, its pass condition and its actor, shaped like `.dev/issues/409/live-test-guide.md`. The production Run ids, the read gap, the burst sizes and the message total are named parameters, so a later run changes parameters, not steps. There is no separate runbook file and no schema version.
<!-- Source: Variant C, Section 6 — merged per Change #33; appended sentences from Variant B, Section 4 (FR-015) per Changes #18 and #19 -->
- **FR-023 (constraint), A.** The record ends with a done section that states: the done status, which is one of "completed", "completed with filed defects" or "blocked" (a filed blocker never stands in for a missing measurement or a missing sweep); which acceptance lines of section 8 are met, and where; and that nothing from #727 was built. The done section lists the #1171 carried-over items that can now be ticked, each with the record line that supports it; no comment is posted on #1171. The done section names release 1.105 of #727 as the owner of tests that replace the person-run check and lists each step of this run that a test could replace, as input for #727; no 1.105 ticket is filed and no separate 1.105 comment is posted (OQ 5).

## 6. Non-functional requirements

<!-- Source: Variant B, Section 5 — merged per Change #21 (table form); rows also carry Changes #2, #3, #9, #20, #29, #31, #33, #39 and #46 -->
| ID | Requirement | Maps to |
|---|---|---|
| NFR-001 | No question text anywhere (#781). No committed file, issue comment, log, tool transcript or kept temp file holds question text, subjects, option labels or payload bodies. Stdout of every questions read (section 2 correction, K-28) and of every `sweep run` (FR-014, K-26) goes to `/dev/null`. Leak checks: `grep -rc Q1172-SYNTHETIC-CANARY` over `.dev/issues/1172/evidence/` and over the comment and issue drafts returns 0 (the spec and brainstorm files name the canary by design and are not searched); `jq 'keys'` on the extract passes the FR-021 whitelist; send commands are quoted with the body shown as `<canary body>`. No screen text of a questions screen is saved, and PTY session logging is off during interactive checks. The sweep's `latest.json` and report hold question text (K-27): they stay local in the gitignored `<checkout>/.dev/sweeps/`, are read only with `jq` on named keys, and the record states this hazard (disclose and contain, not block). | REQ-1172001 to REQ-1172004 |
| NFR-002 | Read-only observer. Only the K-1 template and the worker-list template reach Orca from the observer (K-2). All Orca writes are in the FR-002 write log, against test Runs only. | REQ-1172001, REQ-1172002 |
| NFR-003 | Reproducible and dated. Every command is quoted verbatim, with send bodies shown as `<canary body>`, its UTC time, its exit code and its build (FR-001); every verdict names files; every count can be recomputed from the extract file or the record. | REQ-1172001, REQ-1172003 |
| NFR-004 | Fork only. Every GitHub write uses `--repo IronbellyOrg/IronClaude` or a `repos/IronbellyOrg/IronClaude/...` path. No Orca `--issue` or `--pr` flag. The pull request is opened with `/sc:pr-submit --monitor 3`. | REQ-1172002, REQ-1172004 |
| NFR-005 | Temp hygiene. The temp folder is created with mode 700 under `/tmp`, raw snapshots and sweep stderr are mode 600, and the folder is removed at the end; the record states the removal. | all |
| NFR-006 | Interruption tolerance and completeness. The session may be cut by an Orca outage (one happened on 2026-12-09). Each phase writes its counts into the record before the next starts. Every table carries a completeness status (complete, partial, or SOURCE UNAVAILABLE from the snapshot `source.status`) and a reason. An observer restart starts a new retention epoch, and counts from different epochs are not added as one store. A partial attempt is kept, and its rerun is recorded as a separate phase, never stitched to it. Missing send ids, fenced calls and failed reads make a count incomplete, not zero. | REQ-1172001, REQ-1172003, REQ-1172004 |
| NFR-007 | No product code change. The pull request changes only `.dev/issues/1172/`, `.dev/tasks/` (any task package for this work, always staged by the project rule), `.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/`, and, if a document gap is fixed, `docs/user-guide/observer.md`; `git diff --name-only origin/integration...HEAD` lists no other path. | REQ-1172003, constraints |
| NFR-008 | Bounded load. At most the synthetic-message total named in the owner's go (FR-002), and never more than 350; one observer process at a time on any terminal (`docs/user-guide/observer.md:170`); per-call limits as built (`src/superclaude/cli/observe/adapter.py:57-63`). | REQ-1172001, REQ-1172002 |
| NFR-009 | Checkout build for reads only. `uv run --project <checkout>` is used only for the `observe` and `sweep` subcommands; `install`, `update` or any other command that writes to `~/.claude` is never run through it. Reason: a dev-checkout install into `~/.claude` survives a restart until the next template release, because the workspace installer forces a reinstall only when the image commit changes (`/catalogue/ironclaude/install.sh:43`, `:99-108`). | constraints |

<!-- Source: owner ruling in chat 2026-12-10 — NFR-009 added after the merge (guard on the checkout-build prefix) -->

## 7. Committed versus posted

<!-- Source: Variant B, Section 6 — merged per Change #7 (table form and "Never kept" column kept from Base) -->
| Artifact | Committed in the PR | Posted on an issue | Never kept |
|---|---|---|---|
| Record, verdicts, procedure and done section | `.dev/issues/1172/evidence/real-traffic-record-<date>.md` | summary and permalink on #1172 | |
| Test-Run ids and counts | `.dev/issues/1172/evidence/questions-extract-<date>.json` | | |
| Production reads | counts and peaks inside the record | | production Run ids and message ids (temp folder only) |
| V-8 and sweep result | counts inside the record | full result on #706 with #954 linked in every outcome; a #954 comment when the no-contract note reproduces | sweep `latest.json` and report (local, gitignored, hold question text, K-27); sweep stdout |
| Burst decision | inside the record | #1172; one comment on #726 and one on #727; fix issue | |
| Bugs | finding list in the record | one issue each, linked on #1172 | |
| #1171 tick list and the #727 release 1.105 handoff | done section of the record | not posted | |
| Raw snapshots, write log, sender id lists, sweep stderr | | | deleted with the temp folder |
| Question text, subjects, stdout of questions reads and of `sweep run`, screen text of questions screens | | | never written |

## 8. Acceptance checks

<!-- Source: Variant B, Section 7 — merged per Change #22 -->
| Req | Check | Pass when | Maps to |
|---|---|---|---|
| FR-001 | Read the record header | Start facts present; command prefix `uv run --project <checkout>`; import path inside the checkout; `command -v`, the version string and the line that the version does not identify the build; any PATH-build step named with its `rev` | REQ-1172001 |
| FR-002 | Read the quoted go, the write-log summary and the action ledger | The go is quoted with its date and names the Run count, burst sizes, fresh message, message total and whether `reply` is allowed; every write is `run-create`, `send` or (if allowed) one `reply` against a test Run id; the ledger has four classes and no production write | REQ-1172001, constraints |
| FR-003 | Read the terminal line and the read times | The test terminal id differs from the agent's and every coordinator's; every read of a Run ends before the next `run-create` | constraints |
| FR-004 | Open the production section | Two dated reads at least 60 minutes apart, taken after FR-007 and FR-008; row counts, `windowFull`, peaks per 15 s and per hour, the new-id count (or "none arrived"); no production id in any committed file | REQ-1172001 |
| FR-005 | Read the production counts | Sent and lost are "unknown"; read is a count; the line saying which counts meet REQ-1172001 | REQ-1172001 |
| FR-006 | Open the steady table | The smoke-send method is named; 20 sends; a successful read between consecutive sends, or the gap recorded; attempted, accepted, failed and unresolved sends, S, R, read and lost; a completeness status | REQ-1172001 |
| FR-007 | Open the fresh-question section | The id, the R0, R1 and R2 times and `inWindow` values; the owner's witness lines with the screen schedule | REQ-1172001 |
| FR-008 | Read the consumption line | The id is present at R2, or a high bug is filed; `delivered_at` values at R0 to R2 and the stated limit of the guard | REQ-1172003 |
| FR-009 | Look for R3 or a SKIPPED line | R3 recorded as "still listed open" (a documented limit), or skipped with a reason; `reply` used only if the go allowed it | REQ-1172001 (SHOULD) |
| FR-010 | Open the burst table | Three bursts in three Runs; per burst S, R, L, unresolved sends, send times, `windowFull` and the parser-skip comparison; the label "post-burst worst case" | REQ-1172001, REQ-1172002 |
| FR-011 | Compare the decision with B1 to B3 | The decision matches the rule ("file a fix issue", "no loss observed at the measured rates", or "not decided: burst check incomplete"); the fix issue holds the no-question-text and read-only rules, L, the peak, the 60 s gap and the no-paging fact | REQ-1172002 |
| FR-012 | Open the #726 and #727 comments and the confirmation line | One comment on each issue; the owner's confirmation line recorded | REQ-1172002 |
| FR-013 | Read the two verdicts | Four sub-claim rows, each with a verdict word, files, the grep command and its result, and the sweep producer files; a register walk that gives every row of `:41-67` and `:29-37` one outcome; every gap has a fix diff or an issue link | REQ-1172003 |
| FR-014 | Read the #706 comment and the record's V-8 section | All step-4 counts present; Run counts of `scope.runs`, of the observer set and of both; at least one shared id joined; `--sweep-dir` on every joining read; sweep stdout sent to `/dev/null`; the scheduled-file conditions met, or the manual run used | REQ-1172004 |
| FR-015 | Read the outcome table | One row selected; three field meanings kept apart; the rule and `NOTE_NO_CONTRACT` counts | REQ-1172004 |
| FR-016 | Read the #706 comment | V-8 and sweep result present; #954 linked, whatever the row | REQ-1172004 |
| FR-017 | Read the owner's check list | Durations, the five checks, the production session without `--questions`, and a severity with a reason for each finding | REQ-1172004 |
| FR-018 | List the bug entries | Each high or medium finding has its own issue with the content FR-018 lists, and is listed on #1172 | REQ-1172004 |
| FR-019 | Read the gap list | Each gap is fixed (diff shown) or linked to an issue | REQ-1172003 |
| FR-020 | `ls .dev/issues/1172/evidence/`; open the #1172 comment | Exactly the two files; the comment has counts, verdicts, the decision, links and the permalink | REQ-1172001 to REQ-1172004 |
| FR-021 | `jq 'keys'` on every object of the extract | Only whitelisted keys; no production id | REQ-1172001 |
| FR-022 | Read the procedure | Numbered steps with commands, pass conditions, actors and named parameters | REQ-1172001 |
| FR-023 | Read the done section | The done status, the met lines, the #1171 tick list, the 1.105 handoff list, and "nothing from #727 was built" | constraints |
| NFR-001 | Run the leak checks | grep returns 0; keys pass; no raw sweep JSON or report in any record, comment or transcript | all |
| NFR-002 | Read the write log | Only test Run ids appear | REQ-1172001, REQ-1172002 |
| NFR-003 | Recompute the counts | Each number equals its source in the extract or the record | REQ-1172001 |
| NFR-004 | The URLs of every issue, comment and PR | Each starts with `https://github.com/IronbellyOrg/IronClaude/`; the PR was opened by `/sc:pr-submit --monitor 3` | REQ-1172002, REQ-1172004 |
| NFR-005 | Read the end of the record | The removal of the temp folder is stated | all |
| NFR-006 | Scan every table | Each has a completeness status and a reason; reruns are separate phases | REQ-1172001 |
| NFR-007 | `git diff --name-only origin/integration...HEAD` | Only the allowed paths | constraints |
| NFR-008 | Count the sends in the write log | Sends are at most the total in the go, and at most 350; the screen schedule shows one observer process at a time | REQ-1172001 |
| NFR-009 | Read the commands quoted in the record | Every `uv run --project <checkout> superclaude` command names `observe` or `sweep`; none names `install` or `update` | constraints |

<!-- Source: Variant B, Section 8 — merged per Change #24 -->
## 9. Debt found while specifying

| Item | Disposition |
|---|---|
| The issue cites a guide line by number, and that number moved (138 to 157) | The verdict cites the sentence, not the number (FR-013) |
| "Could not determine" is one phrase for three sweep fields | Kept apart in the verdict (FR-015); a wording gap, if found, is a document fix (FR-019) |
| No test asserts that no token or spend figure exists | Not added here; the goldens already pin the three unavailable tokens; named in the done section as input for #727 release 1.105 |
| `windowFull` also fires when exactly 100 rows come back with none lost (K-5) | Shown by burst B2; recorded as a known false alarm, not a bug |
| The plain-text record lists a subject per question while the snapshot does not (K-28) | Record stdout is never kept (section 2 correction); whether the record should drop the subject is a note for the #781 owner in the done section, not filed |
| `view.py` and `render.py` are large | No change; out of scope |

## 10. Risks

<!-- Source: Variant B, Section 9 — merged per Change #25 (base rows kept with updated mitigations; R-11 and R-12 from invariant-probe INV-002 and INV-001) -->
| ID | Risk | Effect | Mitigation |
|---|---|---|---|
| R-1 | `check --all` consumes on read (K-22, unverified) | The fresh question vanishes; real counts undercount | FR-008 detects it on the steady Run first; production reads start only after FR-007 and FR-008 pass |
| R-2 | `run-create` is run in the wrong terminal | A worker or coordinator terminal is rebound | FR-003 forbids it; the record shows the test terminal id |
| R-3 | The test terminal cannot both send to and read its Run, or `run-create` does not bind (one sample, 2026-11-11, K-23) | Test phases cannot read their Run | The first read of every new Run expects an empty OK state, not `consumer_fenced` (FR-010); the finding is recorded either way |
| R-4 | `send --type question` is accepted, but the message shape differs from a worker question | The burst result might not match real questions | The burst result depends on the read cap, not the shape; the record states this limit |
| R-5 | The production Run is quiet in the 60-minute gap | Real counts near zero; the decision is weakly grounded | Choose the busiest Run from a worker-list read; the whole-history peak stands as "observed-sample peak"; state the observed rate honestly |
| R-6 | Question text leaks through record or screen output, sweep stdout, scrollback logs or comment drafts | The #781 rule is broken | The section 2 capture and the FR-014 sweep output go to `/dev/null`; canary grep; `jq` on named keys; logging off (NFR-001) |
| R-7 | An Orca outage mid-session | Partial evidence | NFR-006 completeness status and separate rerun phases |
| R-8 | Sweep detail is cut (`bound_reached`) | Fewer reason strings | Record the flag; rerun with fewer `--run` values |
| R-9 | `send` rate limiting stretches a burst past one interval | The burst does not test the live 15 s window | Read only after all sends finish; record the send times; label "post-burst worst case" (FR-010) |
| R-10 | The state of #954 is unknown (UNVERIFIED) | Wrong link target | Read its state before linking; if it is closed, cite it and file only a new cause |
| R-11 | The PATH `superclaude` differs from the checkout build (K-29) | Verdicts cite files at a SHA that did not run | FR-001 build identity |
| R-12 | The sweep reads a different Run population than the observer (K-25) | A false join failure or a false "not reproduced" | FR-014 sweep scope |
| R-13 | A gap fix grows beyond a document line | A product code change | FR-019 and the NFR-007 limit; otherwise filed |

## 11. Out of scope

<!-- Source: Base (original) -->

- Any change to observer or sweep code, including a burst-loss fix (filed, not built).
- Anything from #727, including the 1.105 tests (OQ 5) and two-way answering.
- Installing or changing the sweep cron job on the owner host.
- Any write to a production Run, and any use of the observer to answer questions (K-24).
- Load or capacity claims beyond the measured session (guide line on synthetic capacity, `docs/user-guide/observer.md:158`).

## 12. UNVERIFIED items carried into the run

<!-- Source: Base (original, modified) — first bullet reference updated per Change #47 -->

- Whether `send` prints the new message id (the FR-006 smoke send settles it).
- Whether `check --all` consumes for the Run's own terminal (FR-008 settles it).
- The exact field that held the 201-of-201 value in the PR #1151 run (FR-015 settles it for the new run; the old run is not in the repository).
- The current state of #954 and whether 194 of 195 lost contracts is the cause.
- The cause of the 26 unattributed losses in PR #586.
<!-- Source: invariant-probe INV-005 — merged per Change #47 -->
- Whether a `check --all` read ever sets `delivered_at`, and what `delivered_at` means (FR-008; `unverified-register.md:51`).

## 13. Traceability

<!-- Source: Base (original, modified) — table content updated per Change #48 for the new FR-021, FR-022 and NFR-008 -->
| REQ | Requirements |
|---|---|
| REQ-1172001 | FR-001 to FR-007, FR-009, FR-010, FR-020 to FR-022, NFR-001, NFR-003, NFR-005, NFR-006, NFR-008 |
| REQ-1172002 | FR-010, FR-011, FR-012, NFR-002, NFR-004, NFR-008 |
| REQ-1172003 | FR-008, FR-013, FR-019, NFR-003, NFR-006 |
| REQ-1172004 | FR-014 to FR-018, NFR-004, NFR-006 |
| Constraints | FR-002, FR-003, FR-023, NFR-001 to NFR-009 |
| Reuse | FR-022 (procedure with named parameters) |
